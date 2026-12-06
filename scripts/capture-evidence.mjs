import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const read = file => JSON.parse(readFileSync(file, 'utf8'));
const full = read('output/execution/full/Newman_Report.json');
const bugs = read('design/bugs.json');
const summaries = {};
for (const scope of ['A','B','C','full']) {
  const path = 'output/execution/' + scope;
  const report = read(path + '/Newman_Report.json');
  if (report.infrastructure.length || report.totals.BLOCKED) throw new Error('Invalid local run ' + scope);
  const tracked = 'evidence/local/' + scope;
  mkdirSync(tracked, { recursive: true });
  for (const ext of ['html','json']) copyFileSync(path + '/Newman_Report.' + ext, tracked + '/Newman_Report.' + ext);
  copyFileSync(path + '/Newman_Console.log', tracked + '/Newman_Console.log');
  summaries[scope] = report.totals;
}
for (const bug of bugs) {
  const { caseId, id } = bug;
  const test = full.cases[caseId];
  if (!test || test.status !== 'FAIL' || !test.requests.length ||
    !bug.cases.every(ref => full.cases[ref]?.status === 'FAIL')) throw new Error('Missing observed failure ' + id);
  const trace = { id, caseId, suite: full.suite, sutCommit: full.sutCommit, started: full.started,
    requirement: bug.ref, expectation: test.expectation, observations: test.requests, assertionErrors: test.faults };
  mkdirSync('evidence/bugs', { recursive: true });
  writeFileSync('evidence/bugs/' + id + '.json', JSON.stringify(trace, null, 2) + '\n');
}
console.log(JSON.stringify(summaries, null, 2));
