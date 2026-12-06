import { readFileSync, writeFileSync, mkdirSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export const baseline = {
  A: { name: 'HW06 Fixture', phone: '0912345678', shipping_address: '101 Test Street' },
  C: { name: 'HW06 Fixture Product', price: 100000, description: 'Fictional QA product',
    imageUrl: 'https://example.com/product.png', category_id: 1 },
};

export function readCases(api) {
  return JSON.parse(readFileSync('cases/' + api + '.json', 'utf8'));
}

export function requestBody(test) {
  if (test.api === 'B') return test.data?.body;
  if (test.operation === 'raw') return test.data;
  return { ...baseline[test.api], ...test.data };
}

const paths = { A: '/api/users/me', B: '/api/orders/{{fixtureOrderId}}/cancel', C: '/api/products' };
const headerScript = [
  "pm.request.headers.upsert({key: 'X-Student-Id', value: '23120127'});",
  "console.log('X-Student-Id: ' + pm.request.headers.get('X-Student-Id'));",
];
const fixtureScript = [
  "const row = pm.iterationData.get('fixtureOrderId');",
  "if (row !== undefined) pm.variables.set('fixtureOrderId', row);",
];
const observedSchemas = {
  'A-037': { message: 'string' },
  'B-030': { message: 'string' },
  'B-031': { error: 'string' },
  'B-032': { error: 'string' },
  'B-033': { error: 'string' },
  'C-037': { message: 'string', id: 'integer' },
};

function assertionScript(test, expected, injectFailure) {
  const statusAssertions = {
    OK: "pm.expect(code).to.be.within(200, 299);",
    REJECT: "pm.expect(code).to.be.within(400, 499);",
    AUTH: "pm.expect(code).to.be.oneOf([401, 403]);",
    OBSERVE: "pm.expect(Math.floor(code / 100)).to.be.oneOf([2, 4]);",
  };
  const script = [
    'const code = pm.response.code;',
    "pm.test('HTTP outcome " + expected + "', () => {" + statusAssertions[expected] + "});",
  ];
  const fields = observedSchemas[test.id];
  if (fields) {
    const schema = {
      type: 'object',
      required: Object.keys(fields),
      properties: Object.fromEntries(Object.entries(fields).map(([key, type]) => [key, { type }])),
      additionalProperties: false,
    };
    script.push("pm.test('Compatibility only: baseline JSON schema', () => {",
      "  pm.expect(pm.response.headers.get('Content-Type')).to.include('application/json');",
      '  pm.response.to.have.jsonSchema(' + JSON.stringify(schema) + ');', '});');
  }
  if (injectFailure) {
    script.push("pm.test('Controlled CI failure', () => pm.expect(code).to.equal(418));");
  }
  return script;
}

export function makeCollection(tests, injectFailure = false) {
  const requestItem = (test, expected, segment) => {
    const name = test.id + (segment ? ' phase ' + segment : '') + ' | ' + test.title;
    const header = [{ key: 'X-Student-Id', value: '23120127' }];
    const historyRead = test.operation === 'history-cancel' && segment !== 2;
    const body = historyRead ? undefined : requestBody(test);
    if (body !== undefined) header.push({ key: 'Content-Type', value: 'application/json' });
    if (test.operation !== 'anonymous') {
      const actor = test.api === 'C' ? 'adminToken' : test.actor === 'peer' ? 'peerToken' : 'userToken';
      header.push({ key: 'Authorization', value: test.credential === 'invalid'
        ? 'Bearer invalid' : 'Bearer {{' + actor + '}}' });
    }
    return {
      name,
      event: [
        { listen: 'prerequest', script: { type: 'text/javascript', exec: fixtureScript } },
        { listen: 'test', script: { type: 'text/javascript',
          exec: assertionScript(test, expected, injectFailure && test.api === 'A' && segment !== 2) } },
      ],
      request: {
        method: historyRead ? 'GET' : test.api === 'C' ? 'POST' : 'PUT',
        header,
        url: '{{baseUrl}}' + (historyRead ? '/api/orders/my-orders' : paths[test.api]),
        description: test.basis + '. ' + test.expectation,
        ...(body === undefined ? {} : { body: { mode: 'raw', raw: JSON.stringify(body) } }),
      },
    };
  };
  return {
    info: { name: 'HW06 EShop API testing',
      schema: 'https://schema.getpostman.com/json/collection/v2.1.0/collection.json' },
    variable: [
      { key: 'baseUrl', value: 'http://127.0.0.1:3000' },
      { key: 'fixtureOrderId', value: '1' },
    ],
    event: [{ listen: 'prerequest', script: { type: 'text/javascript', exec: headerScript } }],
    item: ['A', 'B', 'C'].map(api => ({
      name: api,
      item: tests.filter(test => test.api === api && test.kind !== 'STATIC').flatMap(test => {
        if (test.operation === 'history-cancel') {
          return [requestItem(test, 'OK', 1), requestItem(test, test.kind, 2), requestItem(test, 'OK', 3)];
        }
        if (test.operation !== 'repeat') return [requestItem(test, test.kind)];
        return [requestItem(test, 'OK', 1), requestItem(test, test.api === 'B' ? 'REJECT' : test.kind, 2)];
      }),
    })).filter(folder => folder.item.length),
  };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === process.argv[1]) {
  mkdirSync('postman', { recursive: true });
  const tests = ['A', 'B', 'C'].flatMap(readCases);
  writeFileSync('postman/HW06.postman_collection.json', JSON.stringify(makeCollection(tests), null, 2) + '\n');
  writeFileSync('postman/HW06.local.postman_environment.json', JSON.stringify({
    name: 'HW06 local only',
    values: [
      { key: 'baseUrl', value: 'http://127.0.0.1:3000', enabled: true },
      { key: 'userToken', value: '', enabled: true, type: 'secret' },
      { key: 'adminToken', value: '', enabled: true, type: 'secret' },
      { key: 'peerToken', value: '', enabled: true, type: 'secret' },
    ],
  }, null, 2) + '\n');
}
