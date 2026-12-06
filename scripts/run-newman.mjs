import { copyFile, mkdir, mkdtemp, rm, symlink, writeFile } from 'node:fs/promises';
import { readFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { execFileSync, spawn } from 'node:child_process';
import { createHash, randomUUID } from 'node:crypto';
import { DatabaseSync } from 'node:sqlite';
import { once } from 'node:events';
import { isDeepStrictEqual } from 'node:util';
import newman from 'newman';
import { baseline, makeCollection, readCases, requestBody } from './build-collection.mjs';

const apis = ['A', 'B', 'C'];
const upstreamCommit = '85af3ba875c88283615e22cb108f13e2fccaf0e9';
const baseUrl = 'http://127.0.0.1:3000';
const studentIdHeader = { 'X-Student-Id': '23120127' };
const otherProfilesSql = 'SELECT id,name,phone,shipping_address,email,role FROM users WHERE id!=? ORDER BY id';
const suite = process.argv[2] || 'full';
if (![...apis, 'full', 'demo'].includes(suite)) throw new Error('Unknown suite ' + suite);
const fixed = process.argv[3] === '--fixed';
if (process.argv[3] && !fixed) throw new Error('Unknown SUT option ' + process.argv[3]);
const variant = fixed ? process.argv[4] || readFileSync('fixed-sut/active-stage.txt', 'utf8').trim() : 'original';
const sutDirectory = fixed ? '.sut-fixed' : '.sut';
const sutCommit = execFileSync('git', ['-C', sutDirectory, 'rev-parse', 'HEAD'], { encoding: 'utf8' }).trim();
const expectedCommit = fixed ? JSON.parse(readFileSync('fixed-sut/series.json', 'utf8')).stages[variant] : upstreamCommit;
if (sutCommit !== expectedCommit) throw new Error('Wrong SUT revision for ' + variant + ': ' + sutCommit);
execFileSync('git', ['-C', sutDirectory, 'diff', '--quiet', 'HEAD', '--']);
const output = fixed ? join('output', 'execution', 'fixed-' + variant, suite) : join('output', 'execution', suite);
await mkdir(output, { recursive: true });
const all = (apis.includes(suite) ? [suite] : apis).flatMap(readCases);
const config = JSON.parse(readFileSync('cases/demo.json', 'utf8'));
const tests = suite === 'demo' ? all.filter(test => config.ids.includes(test.id)) : all;
if (!tests.length || (suite === 'demo' && tests.length !== config.ids.length)) throw new Error('Missing cases');
const requestedStages = test => test.kind === 'STATIC' ? 0 :
  { repeat: 2, 'history-cancel': 3 }[test.operation] ?? 1;
const testCollection = makeCollection(tests, suite === 'demo' && config.injectFailure);
const suiteManifest = {
  scope: suite,
  sha256: createHash('sha256').update(JSON.stringify({ tests, collection: testCollection,
    runner: ['scripts/run-newman.mjs', 'scripts/loopback.cjs'].map(file =>
      readFileSync(file, 'utf8').replaceAll('\r\n', '\n')) })).digest('hex'),
  cases: tests.map(test => ({ id: test.id, kind: test.kind, requestCount: requestedStages(test) })),
};

const report = {
  suite, started: new Date().toISOString(), baseUrl, sutCommit, upstreamCommit,
  sutVariant: variant, suiteSha256: suiteManifest.sha256, node: process.version,
  steps: [], cases: {}, infrastructure: [],
};
const escape = value => String(value ?? '').replace(/[&<>"']/g, char => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
})[char]);
const tmp = await mkdtemp(join(tmpdir(), 'hw06-eshop-'));
let child;
let db;

async function call(method, url, payload) {
  const response = await fetch(baseUrl + url, {
    method,
    headers: { ...studentIdHeader, ...(payload ? { 'Content-Type': 'application/json' } : {}) },
    body: payload && JSON.stringify(payload),
    signal: AbortSignal.timeout(2000),
  });
  const data = await response.json();
  report.steps.push({ method, url: baseUrl + url, studentId: '23120127', status: response.status });
  return { code: response.status, data };
}

function waitForListener() {
  return new Promise((accept, reject) => {
    const timer = setTimeout(() => reject(new Error('SUT listener timeout')), 15000);
    child.once('error', error => { clearTimeout(timer); reject(error); });
    child.once('exit', code => { clearTimeout(timer); reject(new Error('SUT exited with code ' + code)); });
    child.stdout.on('data', chunk => {
      if (!/3000/.test(String(chunk))) return;
      clearTimeout(timer);
      accept();
    });
  });
}

async function login(email) {
  const row = db.prepare('SELECT id, email, password FROM users WHERE email = ?').get(email);
  if (!row) throw new Error('Missing seeded fixture account');
  const response = await call('POST', '/api/login', { email: row.email, password: row.password });
  if (response.code !== 200 || !response.data.token) throw new Error('Fixture login failed');
  return { id: row.id, token: response.data.token };
}

const wait = milliseconds => new Promise(done => setTimeout(done, milliseconds));
async function prepare() {
  for (const file of ['server.js', 'database.js']) await copyFile(join(sutDirectory, 'backend', file), join(tmp, file));
  await symlink(resolve(sutDirectory, 'backend', 'node_modules'), join(tmp, 'node_modules'), 'junction');
  child = spawn(process.execPath, ['--require', resolve('scripts/loopback.cjs'), join(tmp, 'server.js')],
    { cwd: tmp, stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true });
  child.stderr.resume();
  await waitForListener();
  let ready = false;
  for (let attempt = 0; attempt < 30; attempt++) {
    try {
      const health = await call('GET', '/api/categories');
      ready = health.code === 200 && Array.isArray(health.data) && health.data.length >= 3;
    } catch {}
    if (ready) break;
    await wait(150);
  }
  if (!ready) throw new Error('Seed data never became ready');
  db = new DatabaseSync(join(tmp, 'database.sqlite'), { timeout: 2000 });
  const identities = { user: await login('test@eshop.com'), admin: await login('admin@eshop.com') };
  if (tests.some(test => test.actor === 'peer')) {
    const email = 'peer-test@eshop.invalid';
    db.prepare('INSERT INTO users(name,email,password,role) VALUES(?,?,?,?)')
      .run('HW06 Second Customer', email, randomUUID(), 'user');
    identities.peer = await login(email);
  }
  return identities;
}

function prepareFixture(test, user, otherUser) {
  if (test.api === 'A') {
    db.prepare('UPDATE users SET name=?, phone=?, shipping_address=? WHERE id=?')
      .run('HW06 Prior', '09876543210', '99 Prior Street', user.id);
    if (test.verifyPeer) {
      return { profilePeer: db.prepare(otherProfilesSql).all(user.id) };
    }
  }
  if (test.api === 'B') {
    const data = test.data || {};
    const status = data.state || 'pending';
    const row = db.prepare('INSERT INTO orders(user_id,total_amount,status,shipping_address) VALUES(?,?,?,?)')
      .run(user.id, data.amount ?? 200000, status, data.address ?? '201 Fixture Street');
    const id = Number(row.lastInsertRowid);
    let routeId = data.id ?? id;
    if (routeId === 'leading-zero') routeId = '0' + id;
    if (routeId === 'unknown') routeId = 999999999;
    const fixture = { id, routeId: encodeURIComponent(String(routeId)) };
    if (test.verifyAbsent && db.prepare('SELECT 1 FROM orders WHERE id=?').get(String(routeId))) {
      throw new Error('Expected absent route identifier for ' + test.id);
    }
    if (test.verifyPeer) {
      const peer = db.prepare('INSERT INTO orders(user_id,total_amount,status,shipping_address) VALUES(?,?,?,?)')
        .run(test.peerDifferentOwner ? otherUser.id : user.id, 500000, 'pending', '202 Independent Order');
      fixture.orderPeer = db.prepare('SELECT id,user_id,status,total_amount,shipping_address FROM orders WHERE id=?')
        .get(peer.lastInsertRowid);
    }
    return fixture;
  }
  const fixture = {};
  if (test.api === 'C' && test.operation === 'duplicate') {
    const body = requestBody(test);
    const earlier = db.prepare('INSERT INTO products(name,price,category_id) VALUES(?,?,?)')
      .run(body.name, body.price + 1, body.category_id);
    fixture.priorProduct = db.prepare('SELECT id,name,price,category_id FROM products WHERE id=?').get(earlier.lastInsertRowid);
  }
  if (test.verifyCategories) fixture.categories = db.prepare('SELECT id,name FROM categories ORDER BY id').all();
  return fixture;
}

function capture(test, user, fixture, start) {
  if (test.api === 'A') {
    return db.prepare('SELECT name, phone, shipping_address, email, role FROM users WHERE id=?').get(user.id);
  }
  if (test.api === 'B') {
    return db.prepare('SELECT id,user_id,status,total_amount,shipping_address,created_at FROM orders WHERE id=?').get(fixture.id);
  }
  if (start) return db.prepare('SELECT max(id) AS maxId FROM products').get().maxId || 0;
  return db.prepare('SELECT id,name,price,description,imageUrl,category_id FROM products WHERE id>? ORDER BY id').all(fixture.before);
}

function facts(test, code, before, after) {
  const accepted = code >= 200 && code < 300;
  if (test.kind === 'OBSERVE') {
    if (!test.invariant) throw new Error('Observation has no outcome invariant: ' + test.id);
    if (!accepted) {
      const unchanged = test.api === 'C' ? after.length === 0 : isDeepStrictEqual(before, after);
      return { verified: ['Unsuccessful request leaves the target unchanged'],
        failures: unchanged ? [] : ['Unsuccessful request changed persisted data'] };
    }
    if (test.api === 'B') {
      const expected = { ...before, status: test.invariant.acceptedState };
      return { verified: ['Accepted cancel changes only the order status'],
        failures: isDeepStrictEqual({ ...after }, expected) ? [] : ['Accepted cancel failed the order state invariant'] };
    }
    const expected = requestBody(test);
    const fields = test.invariant.fields;
    if (test.api === 'A') {
      const verification = ['Identity retained', ...fields.map(field => 'Persisted ' + field)];
      const failures = [];
      if (after.role !== before.role || after.email !== before.email) failures.push('Profile identity changed');
      for (const field of fields) {
        if (!isDeepStrictEqual(after[field], expected[field])) failures.push('Unexpected persisted ' + field);
      }
      if (test.invariant.validPhone) {
        verification.push('Persisted scalar phone satisfies FR-04');
        const cleared = test.invariant.allowClearedPhone && (after.phone === null || after.phone === '');
        if (!cleared && (typeof after.phone !== 'string' || !/^0\p{Nd}{9,10}$/u.test(after.phone))) {
          failures.push('FR-04 invalid populated phone persisted');
        }
      }
      return { verified: verification, failures };
    }
    const row = after[0];
    const verification = ['One new product', 'Required product fields remain valid', ...fields.map(field => 'Persisted ' + field)];
    if (after.length !== 1) return { verified: verification, failures: ['Accepted create did not create exactly one product'] };
    const existingCategory = db.prepare('SELECT 1 FROM categories WHERE id=?').get(row.category_id);
    const failures = [];
    if (typeof row.name !== 'string' || row.name.length === 0 || [...row.name].length > 255 || typeof row.price !== 'number' ||
        !Number.isFinite(row.price) || row.price <= 0 || !existingCategory) {
      failures.push('Accepted create stored invalid required product fields');
    }
    for (const field of fields) {
      const value = field === 'category_id' ? test.invariant.category ?? expected[field] : expected[field];
      if (!isDeepStrictEqual(row[field], value)) failures.push('Unexpected persisted ' + field);
    }
    return { verified: verification, failures };
  }
  const failures = persisted(test, before, after);
  return { verified: ['Persisted contract outcome: ' + test.kind], failures };
}

function persisted(test, before, after) {
  if (test.api === 'B') {
    const shouldCancel = test.kind === 'OK' || test.operation === 'repeat';
    const expected = { ...before, status: shouldCancel ? 'canceled' : before.status };
    return isDeepStrictEqual({ ...after }, expected) ? [] : ['Unexpected order state or other order fields changed'];
  }
  if (test.api === 'A') {
    const updated = test.kind === 'OK' ? requestBody(test) : {};
    const target = { ...before, ...updated };
    return isDeepStrictEqual({ ...after }, target) ? [] : ['Profile snapshot differs from expected'];
  }
  if (test.kind === 'REJECT') return after.length === 0 ? [] : ['Rejected product created a database row'];
  const body = requestBody(test);
  const supplied = Object.keys(baseline.C).filter(key => Object.hasOwn(body, key));
  return after.length === 1 && supplied.every(key => isDeepStrictEqual(after[0][key], body[key]))
    ? [] : ['Created product count or fields differ from expected'];
}

function shape(response, body) {
  const responseFields = Array.isArray(body) ? { root: 'array' } :
    body && typeof body === 'object' ? Object.fromEntries(Object.entries(body).map(([key, value]) =>
      [key, value === null ? 'null' : Array.isArray(value) ? 'array' : typeof value])) : undefined;
  const responseBody = body && typeof body === 'object' && !Array.isArray(body) ? Object.fromEntries(
    Object.entries(body).filter(([key, value]) => ['message', 'error', 'id'].includes(key) &&
      (typeof value === 'string' || typeof value === 'number')),
  ) : undefined;
  return {
    contentType: response.headers.get('Content-Type'),
    responseFields, responseBody,
    responseMessage: typeof body?.message === 'string' ? body.message : undefined,
    responseError: typeof body?.error === 'string' ? body.error : undefined,
  };
}

function historyFacts(test, phase, before, actual, body) {
  const list = Array.isArray(body) ? body : body?.orders;
  const matches = (Array.isArray(list) ? list : []).filter(
    row => row && String(row.id) === String(before.id),
  );
  const expected = { ...before, status: phase === 3 && test.kind === 'OK' ? 'canceled' : before.status };
  const order = matches.length === 1 ? matches[0] : null;
  const fields = ['id', 'status', 'total_amount', 'created_at'];
  const orderDate = value => typeof value === 'string' ? Date.parse(
    value.includes('T') ? value : value.replace(' ', 'T') + 'Z',
  ) : NaN;
  const projectionMatches = order && String(order.id) === String(expected.id) &&
    order.status === expected.status && Number(order.total_amount) === expected.total_amount &&
    orderDate(order.created_at) === orderDate(expected.created_at);
  return {
    verified: ['Owner history returns exactly one matching ID with expected status, total and date',
      'History lookup preserves the independent order row'],
    failures: [...(projectionMatches ? [] : ['Owner history projection differs from expected']),
      ...(isDeepStrictEqual({ ...actual }, expected) ? [] : ['SQLite order differs after history read'])],
    projection: order && Object.fromEntries(fields.map(field => [field, order[field]])),
  };
}

async function run() {
  const { user, admin, peer } = await prepare();
  const ownerFor = test => test.actor === 'peer' ? peer : user;
  const lookup = new Map(tests.map(test => [test.id, test]));
  const fixtures = new Map();
  const collection = structuredClone(testCollection);
  for (const row of collection.item.find(folder => folder.name === 'B')?.item ?? []) {
    const id = row.name.split(' ')[0];
    if (!fixtures.has(id)) {
      const test = lookup.get(id);
      const owner = ownerFor(test);
      const fixture = prepareFixture(test, owner, user);
      fixture.before = capture(test, owner, fixture, true);
      fixtures.set(id, fixture);
    }
    row.request.url = row.request.url.replace('{{fixtureOrderId}}', fixtures.get(id).routeId);
  }
  let callbackError;
  const idFor = cursor => cursor.item.name.split(' ')[0];
  const phaseFor = name => Number(name.match(/ phase (\d)/)?.[1] || 1);
  const handle = handler => (error, args) => {
    if (callbackError) return;
    try { handler(error, args); } catch (failure) { callbackError = failure; }
  };
  const environment = { values: [
    { key: 'baseUrl', value: baseUrl },
    { key: 'userToken', value: user.token },
    { key: 'adminToken', value: admin.token },
    ...(peer ? [{ key: 'peerToken', value: peer.token }] : []),
  ] };
  for (const test of tests) {
    report.cases[test.id] = { ...test, requests: [], faults: [], compatibilityFaults: [],
      status: test.kind === 'STATIC' ? 'STATIC' : 'BLOCKED' };
  }
  await new Promise((accept, reject) => {
    const runner = newman.run({ collection,
      environment, reporters: ['cli'], color: 'off', timeout: 45000, timeoutRequest: 5000,
    }, (error, summary) => {
      if (error || callbackError) return reject(error || callbackError);
      report.newman = summary.run.stats;
      accept();
    });
    runner.on('beforeItem', handle((error, args) => {
      if (error) throw error;
      const id = idFor(args);
      const test = lookup.get(id);
      const owner = ownerFor(test);
      if (!fixtures.has(id)) {
        const fixture = prepareFixture(test, owner, user);
        fixture.before = capture(test, owner, fixture, true);
        fixtures.set(id, fixture);
      }
      if (test.verifyAbsent) {
        fixtures.get(id).allOrders = db.prepare('SELECT id,user_id,status,total_amount,shipping_address FROM orders ORDER BY id').all();
      }
    }));
    runner.on('request', handle((error, args) => {
      const test = lookup.get(idFor(args));
      const fixture = fixtures.get(test.id);
      const result = report.cases[test.id];
      if (error) {
        result.faults.push(String(error.message || error));
        return;
      }
      const phase = phaseFor(args.item.name);
      const actual = capture(test, ownerFor(test), fixture, false);
      const path = args.request.url.getPath();
      const sentId = args.request.headers.get('X-Student-Id');
      let body;
      try { body = args.response.json(); } catch {}
      const request = { phase, method: args.request.method, url: baseUrl + path, studentId: sentId,
        code: args.response.code, durationMs: args.response.responseTime, before: fixture.before, after: actual,
        requestBody: args.request.body?.raw, ...shape(args.response, body) };
      result.requests.push(request);
      if (sentId !== '23120127') result.faults.push('Missing student ID header');
      const oracle = test.operation === 'history-cancel' && phase !== 2
        ? historyFacts(test, phase, fixture.before, actual, body) : facts(test, request.code, fixture.before, actual);
      request.businessChecks = oracle.verified;
      if (oracle.projection) request.ownerHistory = oracle.projection;
      result.faults.push(...oracle.failures);
      if (fixture.allOrders) {
        const current = db.prepare('SELECT id,user_id,status,total_amount,shipping_address FROM orders ORDER BY id').all();
        request.allOrdersUnchanged = isDeepStrictEqual(fixture.allOrders, current);
        if (!request.allOrdersUnchanged) result.faults.push('An order changed despite the absent target');
      }
      if (fixture.profilePeer) {
        const otherProfiles = db.prepare(otherProfilesSql).all(ownerFor(test).id);
        request.peerUnchanged = isDeepStrictEqual(fixture.profilePeer, otherProfiles);
        if (!request.peerUnchanged) result.faults.push('Independent profile changed');
      }
      if (fixture.orderPeer) {
        const peer = db.prepare('SELECT id,user_id,status,total_amount,shipping_address FROM orders WHERE id=?')
          .get(fixture.orderPeer.id);
        request.peerUnchanged = isDeepStrictEqual(fixture.orderPeer, peer);
        if (!request.peerUnchanged) result.faults.push('Independent order changed');
      }
      if (fixture.categories) {
        const afterCategories = db.prepare('SELECT id,name FROM categories ORDER BY id').all();
        request.categoriesChanged = !isDeepStrictEqual(fixture.categories, afterCategories);
        if (request.categoriesChanged) result.faults.push('Category snapshot changed');
      }
      if (fixture.priorProduct) {
        request.priorProductBefore = fixture.priorProduct;
        request.priorProductAfter = db.prepare('SELECT id,name,price,category_id FROM products WHERE id=?')
          .get(fixture.priorProduct.id);
        if (!isDeepStrictEqual(request.priorProductBefore, request.priorProductAfter)) {
          result.faults.push('Create modified the prior product');
        }
      }
      if (test.id === 'C-037' && actual.length === 1 && request.responseFields?.id === 'number') {
        request.responseProductId = args.response.json().id;
        request.responseMatchesCreatedId = request.responseProductId === actual[0].id;
        if (!request.responseMatchesCreatedId) result.compatibilityFaults.push('Response ID did not match the created row');
      }
    }));
    runner.on('assertion', handle((error, args) => {
      if (!error) return;
      const row = report.cases[idFor(args)];
      const target = args.assertion.startsWith('Compatibility only:') ? row.compatibilityFaults : row.faults;
      target.push(args.assertion + ': ' + error.message);
    }));
  });
  for (const row of Object.values(report.cases)) {
    if (!row.requests.length) continue;
    if (row.requests.length !== requestedStages(row)) row.faults.push('Missing HTTP stage');
    row.status = row.faults.length ? 'FAIL' : row.kind === 'OBSERVE' ? 'OBSERVED' : 'PASS';
    row.businessStatus = row.faults.length ? 'FAIL' : 'PASS';
  }
}

try {
  await run();
} catch (error) {
  report.infrastructure.push(error.message);
  process.stderr.write(error.message + '\n');
} finally {
  db?.close();
  if (child && child.exitCode === null) {
    child.kill();
    await once(child, 'exit').catch(() => {});
  }
  await rm(tmp, { recursive: true, force: true, maxRetries: 3, retryDelay: 150 });
}

report.finished = new Date().toISOString();
const rows = Object.values(report.cases);
report.totals = Object.fromEntries(['PASS','FAIL','OBSERVED','STATIC','BLOCKED'].map(status =>
  [status, rows.filter(row => row.status === status).length]));
report.compatibilityFailures = rows.filter(row => row.compatibilityFaults.length).length;
await writeFile(join(output, 'Test_Manifest.json'), JSON.stringify(suiteManifest, null, 2) + '\n');
await writeFile(join(output, 'Newman_Report.json'), JSON.stringify(report, null, 2) + '\n');
const log = [
  'EShop ' + variant + ' ' + sutCommit + ' | ' + baseUrl + ' | ' + report.started + ' | suite ' + suiteManifest.sha256,
  ...report.steps.map(step => step.method + ' ' + step.url + ' HTTP ' + step.status + ' X-Student-Id: ' + step.studentId),
  ...rows.flatMap(row => [
    ...row.requests.map(req => row.id + ' ' + req.method + ' ' + req.url + ' HTTP ' + req.code + ' X-Student-Id: ' + req.studentId),
    row.id + ' ' + row.status + (row.faults.length ? ' | ' + row.faults.join(' | ') : ''),
    ...row.compatibilityFaults.map(fault => row.id + ' | ' + fault),
  ]),
  ...report.infrastructure, JSON.stringify(report.totals),
].join('\n');
await writeFile(join(output, 'Newman_Console.log'), log + '\n');
const htmlRows = rows.map(row => {
  const observed = row.requests.map(req => req.method + ' ' + req.url + ' → HTTP ' + req.code +
    ' (' + req.durationMs + ' ms)\n' + (req.responseMessage || req.responseError || '') +
    '\nBefore: ' + JSON.stringify(req.before) + '\nAfter: ' + JSON.stringify(req.after) +
    '\nBusiness checks: ' + (req.businessChecks ?? []).join('; ') +
    (req.ownerHistory ? '\nHistory projection: ' + JSON.stringify(req.ownerHistory) : '') +
    '\nResponse fields: ' + JSON.stringify(req.responseFields || {})).join('\n\n');
  return '<tr id="' + escape(row.id) + '"><td>' + escape(row.id) + '</td><td>' + escape(row.title) +
    '</td><td>' + escape(row.expectation) + '</td><td><b class="' + row.status + '">' + row.status +
    '</b><pre>' + escape(observed || 'No HTTP request') + '</pre>' +
    escape([...row.faults, ...row.compatibilityFaults].join(' | ')) + '</td></tr>';
}).join('\n');
const style = 'body{font:15px system-ui;color:#10263b;margin:2rem}table{border-collapse:collapse;width:100%}' +
  'td,th{border:1px solid #ccd7df;padding:10px;text-align:left;vertical-align:top}th{background:#ebf2f6}' +
  'pre{white-space:pre-wrap;overflow-wrap:anywhere}.FAIL{color:#a51d2a}.PASS{color:#146544}.STATIC,.OBSERVED{color:#534d83}';
await writeFile(join(output, 'Newman_Report.html'), '<!doctype html><html lang="en"><meta charset="UTF-8">' +
  '<title>EShop Newman report</title><style>' + style + '</style><body><h1>EShop Newman report</h1><p>' +
  escape(suite + ' | ' + baseUrl + ' | ' + report.started + ' | X-Student-Id: 23120127') +
  '</p><p>SUT: ' + escape(variant) + ' · ' + sutCommit + ' · suite ' + suiteManifest.sha256 +
  '</p><p>' + escape(JSON.stringify(report.totals)) +
  '</p><p>' + escape(report.infrastructure.join(' | ')) +
  '</p><table><thead><tr><th>ID</th><th>Scenario</th><th>Expected</th><th>Newman and persisted result</th></tr></thead><tbody>' +
  htmlRows + '</tbody></table></body></html>');
console.log(suite, report.totals);
process.exitCode = report.totals.FAIL || report.totals.BLOCKED || report.infrastructure.length ? 1 : 0;
