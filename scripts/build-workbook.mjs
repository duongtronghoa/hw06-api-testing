import fs from 'node:fs/promises';
import { resolve } from 'node:path';
import { pathToFileURL } from 'node:url';
import { SpreadsheetFile, Workbook } from '@oai/artifact-tool';

const { requestBody } = await import(pathToFileURL(resolve('scripts/build-collection.mjs')).href);
const read = async file => JSON.parse((await fs.readFile(file, 'utf8')).replace(/^\uFEFF/, ''));
const report = await read('evidence/original-sut/full/Newman_Report.json');
const hostedOriginalDir = 'evidence/original-sut/hosted-47609311711';
const hostedOriginal = await read(hostedOriginalDir + '/Newman_Report.json');
const originalRun = await read('evidence/original-sut/run.json');
const sourceCases = await read('design/remediation/static-review.json');
const sourceById = new Map(sourceCases.map(test => [test.id, test]));
const stages = ['passing', 'failing', 'restored'];
const ci = await Promise.all(stages.map(async stage => ({
  stage,
  run: await read('evidence/fixed-sut-' + stage + '/run.json'),
  report: await read('evidence/fixed-sut-' + stage + '/fixed-' + stage + '/full/Newman_Report.json'),
})));
const bugs = await read('design/bugs.json');
const issueLinks = await read('evidence/github-issues.json');
const apis = ['A', 'B', 'C'];
const wb = Workbook.create();
const names = ['Test Summary', 'Fixed CI', 'Static Review', 'Coverage', 'Bugs',
  ...apis.flatMap(api => [api + ' Final', api + ' Original', api + ' Audit'])];
const sheets = Object.fromEntries(names.map(name => [name, wb.worksheets.add(name)]));
const widths = (...columns) => columns;
const col = index => index < 26 ? String.fromCharCode(65 + index) : 'A' + String.fromCharCode(39 + index);

function write(name, columns, rows, sizes, height = 38) {
  const sheet = sheets[name];
  sheet.showGridLines = false;
  const last = col(columns.length - 1);
  const range = sheet.getRange('A1:' + last + (rows.length + 1));
  range.values = [columns, ...rows];
  range.format.font = { name: 'Aptos', color: '#1A2D42', size: 10 };
  range.format.wrapText = true;
  range.format.verticalAlignment = 'top';
  range.format.rowHeight = height;
  sheet.getRange('A1:' + last + '1').format.fill = '#183755';
  sheet.getRange('A1:' + last + '1').format.font = { name: 'Aptos', bold: true, color: '#FFFFFF', size: 10 };
  sheet.getRange('A1:' + last + '1').format.rowHeight = 31;
  sizes.forEach((size, index) => { sheet.getRange(col(index) + ':' + col(index)).format.columnWidth = size; });
  for (const [index, row] of rows.entries()) {
    const lines = Math.max(1, ...row.map((value, i) => String(value ?? '').split('\n')
      .reduce((total, line) => total + Math.max(1, Math.ceil(line.length / Math.max(8, Math.floor(sizes[i] * 0.84)))), 0)));
    if (lines * 15 + 8 > height) sheet.getRange('A' + (index + 2) + ':' + last + (index + 2)).format.rowHeight =
      Math.min(409, lines * 15 + 8);
  }
  for (let i = 3; i <= rows.length + 1; i += 2) sheet.getRange('A' + i + ':' + last + i).format.fill = '#EFF5F9';
  sheet.freezePanes.freezeRows(1);
  return sheet;
}

const caseIndex = Object.values(report.cases);
const purpose = { A: 'Update Profile', B: 'Cancel Order', C: 'Create Product' };
const count = {};
const statuses = { PASS:'#D9F2E1', FAIL:'#FADDE0', OBSERVED:'#EEE6F8', STATIC:'#E4EBF2', BLOCKED:'#FFE8C4' };
for (const api of apis) {
  const list = caseIndex.filter(test => test.api === api);
  const original = list.filter(test => test.original);
  const extended = list.filter(test => !test.original);
  count[api] = { all: list.length + 1, original: original.length + 1, added: extended.length,
    bugs: bugs.filter(b => b.api === api).length };
  const final = write(api + ' Final',
    ['Case', 'Technique', 'Scenario', 'Source', 'Audit', 'Outcome', 'Method', 'Endpoint / fixture URL',
      'Headers', 'Fixture / before', 'Exact JSON body', 'Steps', 'Expected HTTP', 'Expected behavior', 'Actual HTTP',
      'Actual evidence', 'Response time ms', 'Business bugs', 'Evidence', 'Requirement',
      'Persisted checks', 'Compatibility check', 'Fixture / after', 'Fixed passing', 'Regression demo', 'Restored'],
    list.map(test => {
      const reqs = test.requests;
      const url = reqs.map(req => req.url).join('\n');
      const parent = test.kind === 'STATIC';
      const source = sourceById.get(test.id);
      return [test.id, test.technique, test.title, test.source, test.audit, test.status,
        reqs[0]?.method || '—', url || 'Source inspection', parent ? '—' : 'X-Student-Id: 23120127\n' +
          (test.operation === 'anonymous' ? 'No Authorization' : test.credential === 'invalid' ? 'Synthetic invalid fixture' :
            test.actor === 'peer' ? 'Second customer session' : 'Seeded fixture JWT'),
        parent ? 'Pinned SUT source' : JSON.stringify(reqs[0]?.before),
        parent ? '—' : JSON.stringify(requestBody(test)) ?? '(omitted)',
        parent ? 'Read the pinned source and compare the conditional guard or parameter binding.' :
          'Restore isolated fixture, send ' + reqs.length + ' request(s), capture persisted state.',
        { OK:'2xx', REJECT:'4xx', AUTH:'401 or 403', OBSERVE:'Observation', STATIC:'Source inspection' }[test.kind],
        test.expectation, reqs.map(req=>req.code).join(' → '),
        (source ? source.originalVerdict + ': ' + source.originalFinding : '') ||
          test.faults.join('\n') || reqs.map(req => (req.responseMessage || req.responseError || '') +
          ' | ' + (req.contentType || '') + '\nObserved fields: ' + JSON.stringify(req.responseFields || {})).join('\n'),
        reqs.length ? reqs.reduce((total,req)=>total+req.durationMs,0) : null,
        bugs.filter(b => b.cases.includes(test.id)).map(b => b.id).join(', '),
        parent ? 'reports/Static_Case_Review.md' : 'evidence/original-sut/full/Newman_Report.html#' + test.id,
        test.basis, [...new Set(reqs.flatMap(req => req.businessChecks ?? []))].join('; '),
        test.compatibilityFaults?.join('; ') || (reqs.some(req => req.responseMatchesCreatedId === true) ?
          'Returned product ID matches persisted row' : reqs.length ? 'See captured response shape' : '—'),
        reqs.map(req => 'Phase ' + req.phase + ': ' + JSON.stringify(req.after)).join('\n'),
        ...ci.map(variant => variant.report.cases[test.id].status)];
    }), widths(13,19,41,22,16,15,10,43,27,43,44,43,17,53,13,54,16,23,48,43,45,42,50,16,16,16), 64);
  for (const [index, test] of list.entries()) final.getRange('F' + (index + 2)).format.fill = statuses[test.status];
  write(api + ' Original', ['Case','Interaction','Technique','Scenario','Operation','Original input','Original expectation','Basis'],
    original.map(row => {
      const o = row.original;
      return [o.id,o.source,o.technique,o.title,o.operation,JSON.stringify(o.data),o.expectation,o.basis];
    }), widths(13,17,22,45,16,48,66,49), 62);
  write(api + ' Audit', ['Case','Status','Reviewer','Reason','Correction','Final expected result','Original source'],
    original.map(row => [row.id,row.audit,row.reviewer,row.reason,row.audit === 'VALID' ? '—' : row.expectation,
      row.expectation,row.source]), widths(13,17,27,60,57,57,19), 60);
}

const summary = write('Test Summary',
  ['Pool', 'API', 'Original', 'Valid', 'Invalid', 'Incomplete', 'Corrected', 'Extended',
    'Total designs', 'HTTP executed', 'Pass', 'Fail', 'Observed', 'Static', 'Blocked', 'Bugs'],
  [...apis.map(api => [api, purpose[api], ...Array(13).fill(null), count[api].bugs]),
    ['Total','Three APIs',...Array(14).fill(null)]], widths(11,23,12,10,11,13,13,13,15,16,10,10,13,10,11,10), 24);
for (const [index, api] of apis.entries()) {
  const i = index + 2;
  const a = count[api].original;
  const f = count[api].all;
  const source = "'" + api + " Audit'!B2:B" + a;
  const result = "'" + api + " Final'!F2:F" + f;
  const target = "'" + api + " Final'!E2:E" + f;
  const c = status => '=COUNTIF(' + result + ',"' + status + '")';
  summary.getRange('C' + i + ':O' + i).formulas = [[
    "=COUNTA('" + api + " Original'!A2:A" + a + ')',
    '=COUNTIF(' + source + ',"VALID")','=COUNTIF(' + source + ',"INVALID")',
    '=COUNTIF(' + source + ',"INCOMPLETE")','=E'+i+'+F'+i,
    '=COUNTIF(' + target + ',"EXTENDED")','=C'+i+'+H'+i,'=K'+i+'+L'+i+'+M'+i,
    c('PASS'),c('FAIL'),c('OBSERVED'),c('STATIC'),c('BLOCKED'),
  ]];
}
summary.getRange('C5:P5').formulas = [Array.from({length:14},(_,i) => '=SUM(' + col(i+2) + '2:' + col(i+2) + '4)')];
summary.getRange('A5:P5').format.fill = '#D3E6F2';
summary.getRange('A5:P5').format.font = { bold:true, color:'#183755' };
summary.getRange('A7:B10').values = [
  ['Run host','Local Original SUT · http://127.0.0.1:3000'],
  ['Observed','Input policy is open; applicable persisted invariants were checked.'],
  ['Static','Defensive source-review cases.'],
  ['Authors','Codex Student Proxy AI and AI Testing Assistant.'],
];
summary.getRange('B7:B10').format.wrapText = false;

function runRow(label, execution, run, directory) {
  return [label, execution.sutCommit, run?.headSha ?? '', run?.url ?? '',
    Object.values(execution.cases).filter(test => test.requests.length).length,
    execution.totals.PASS, execution.totals.FAIL, execution.totals.OBSERVED, execution.totals.STATIC,
    execution.newman.assertions.total, execution.suiteSha256, execution.started, execution.node,
    directory + '/Newman_Report.json'];
}

write('Fixed CI', ['SUT execution', 'SUT commit', 'Workflow commit', 'Hosted run', 'HTTP cases',
  'PASS', 'FAIL', 'OBSERVED', 'STATIC', 'Native assertions', 'Suite SHA-256', 'Started UTC', 'Node.js', 'Report source'],
[
  runRow('Original hosted', hostedOriginal, originalRun, hostedOriginalDir),
  ...ci.map(({stage, run, report: fixed}) =>
    runRow(stage, fixed, run, 'evidence/fixed-sut-' + stage + '/fixed-' + stage + '/full')),
  runRow('Original local', report, null, 'evidence/original-sut/full'),
], widths(20,45,45,56,13,11,11,14,11,19,45,29,14,54), 48);

write('Static Review', ['Case', 'Requirement', 'Original location', 'Original verdict', 'Original observation',
  'Fixed location', 'Fixed source verdict', 'Fixed source observation', 'Related case / finding', 'Evidence scope'],
sourceCases.map(row => [row.id, row.requirement, row.originalLocation, row.originalVerdict, row.originalFinding,
  row.fixedLocation, row.fixedVerdict, row.fixedFinding, row.evidence, 'Source inspection; HTTP references have separate scope']),
widths(14,23,36,19,55,36,21,55,37,36), 48);

write('Coverage', ['Pool','Technique','Designs','Cases','Evidence basis'],
  apis.flatMap(api => {
    const rows = caseIndex.filter(test=>test.api===api);
    return [...new Set(rows.map(test=>test.technique))].map(technique=>{
      const matching = rows.filter(test=>test.technique===technique);
      return [api,technique,matching.length,matching.map(test=>test.id).join(', '),
        matching.some(test=>test.kind==='STATIC') ? 'Static review' : 'HTTP and persisted state or response observation'];
    });
  }), widths(11,34,12,60,53), 36);
write('Bugs', ['ID','Pool','Title','Representative','Cases','Severity','Priority','Expected','Actual','GitHub issue'],
  bugs.map(b=>[b.id,b.api,b.title,b.caseId,b.cases.join(', '),b.severity,b.priority,b.expected,b.actual,issueLinks[b.id]]),
  widths(17,10,45,17,36,13,13,55,55,51), 72);

wb.recalculate();
const totals = summary.getRange('C5:P5').values[0];
const audited = caseIndex.filter(test => test.original);
const countAudit = label => audited.filter(test => test.audit === label).length;
const valid = countAudit('VALID');
const invalid = countAudit('INVALID');
const incomplete = countAudit('INCOMPLETE');
const expected = [audited.length, valid, invalid, incomplete, invalid + incomplete,
  caseIndex.length - audited.length, caseIndex.length,
  caseIndex.filter(test => test.requests.length).length,
  ...['PASS','FAIL','OBSERVED','STATIC','BLOCKED'].map(key => report.totals[key]), bugs.length];
if (totals.join(',') !== expected.join(',')) {
  throw new Error('Unexpected workbook formula totals: ' + JSON.stringify(totals));
}
const xlsx = await SpreadsheetFile.exportXlsx(wb);
await fs.mkdir('reports', {recursive:true});
await xlsx.save('reports/HW06_Test_Cases.xlsx');
await fs.mkdir('.runtime', {recursive:true});
const preview = await wb.render({sheetName:'Test Summary', range:'A1:P10', scale:1, format:'png'});
await fs.writeFile('.runtime/workbook-preview.png', new Uint8Array(await preview.arrayBuffer()));
console.log('Verified summary', totals);
