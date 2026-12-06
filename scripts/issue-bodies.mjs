import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const bugs = JSON.parse(readFileSync('design/bugs.json', 'utf8'));
const repo = 'https://github.com/duongtronghoa/hw06-api-testing';
mkdirSync('.runtime/issues', { recursive: true });
for (const bug of bugs) {
  const evidence = repo + '/blob/main/evidence/bugs/' + bug.id + '.json';
  const report = repo + '/blob/main/evidence/local/full/Newman_Report.html';
  const raw = JSON.parse(readFileSync('evidence/bugs/' + bug.id + '.json', 'utf8'));
  const body = [
    '## Reproduced on local EShop',
    'Requirement: ' + bug.ref + '  ',
    'Version: ' + raw.sutCommit + '  ',
    'Representative: ' + bug.caseId + '  ',
    'Severity: ' + bug.severity + '. Priority: ' + bug.priority + '.',
    '### Preconditions',
    bug.setup,
    '### Steps',
    bug.steps,
    '### Expected',
    bug.expected,
    '### Actual',
    bug.actual,
    'Related cases: ' + bug.cases.join(', ') + '.',
    'The [Newman evidence](' + evidence + ') includes status, the student header, and persisted state. The [full run](' + report + ') contains all results.',
    'A GUI screenshot is pending. The linked data is from the actual run.',
  ];
  writeFileSync('.runtime/issues/' + bug.id + '.md', body.join('\n\n') + '\n');
}
