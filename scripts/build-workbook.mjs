import fs from 'node:fs/promises';
import { SpreadsheetFile, Workbook } from '@oai/artifact-tool';

const read = async file => JSON.parse((await fs.readFile(file, 'utf8')).replace(/^\uFEFF/, ''));
const report = await read('evidence/local/full/Newman_Report.json');
const bugs = await read('design/bugs.json');
const issueLinks = await read('evidence/github-issues.json');
const apis = ['A', 'B', 'C'];
const wb = Workbook.create();
const names = ['Test Summary', 'Coverage', 'Bugs',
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
      'Headers', 'Fixture / before', 'Data', 'Steps', 'Expected HTTP', 'Expected behavior', 'Actual HTTP',
      'Actual evidence', 'Response time ms', 'Business bugs', 'Evidence', 'Requirement'],
    list.map(test => {
      const reqs = test.requests;
      const url = reqs.map(req => req.url).join('\n');
      const parent = test.kind === 'STATIC';
      return [test.id, test.technique, test.title, test.source, test.audit, test.status,
        reqs[0]?.method || '—', url || 'Source inspection', parent ? '—' : 'X-Student-Id: 23120127\n' +
          (test.operation === 'anonymous' ? 'No Authorization' : 'Seeded fixture JWT'),
        JSON.stringify(reqs[0]?.before ?? test.data), JSON.stringify(test.data),
        parent ? 'Read the pinned source and compare the conditional guard or parameter binding.' :
          'Restore isolated fixture, send ' + reqs.length + ' request(s), capture persisted state.',
        { OK:'2xx', REJECT:'4xx', AUTH:'401 or 403', OBSERVE:'Observation', STATIC:'Source inspection' }[test.kind],
        test.expectation, reqs.map(req=>req.code).join(' → '),
        test.faults.join('\n') || reqs.map(req => (req.responseMessage || req.responseError || '') +
          ' | ' + (req.contentType || '') + '\nObserved fields: ' + JSON.stringify(req.responseFields || {})).join('\n'),
        reqs.length ? reqs.reduce((total,req)=>total+req.durationMs,0) : null,
        bugs.filter(b => b.cases.includes(test.id)).map(b => b.id).join(', '),
        parent ? 'reports/Security_Review.md' : 'evidence/local/full/Newman_Report.html#' + test.id,
        test.basis];
    }), widths(13,19,41,22,16,15,10,43,27,43,44,43,17,53,13,54,16,23,48,43), 70);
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
  ['Run host','http://127.0.0.1:3000'],
  ['Observed','HTTP exercises with no exact contract oracle.'],
  ['Static','Defensive source-review cases.'],
  ['Authors','Codex Student Proxy AI and AI Testing Assistant.'],
];
summary.getRange('B7:B10').format.wrapText = false;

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
if (totals.join(',') !== '117,110,0,7,7,15,132,122,45,30,47,10,0,5') {
  throw new Error('Unexpected workbook formula totals: ' + JSON.stringify(totals));
}
const xlsx = await SpreadsheetFile.exportXlsx(wb);
await fs.mkdir('reports', {recursive:true});
await xlsx.save('reports/HW06_Test_Cases.xlsx');
const preview = await wb.render({sheetName:'Test Summary', range:'A1:P10', scale:1, format:'png'});
await fs.writeFile('.runtime/workbook-preview.png', new Uint8Array(await preview.arrayBuffer()));
console.log('Verified summary', totals);
