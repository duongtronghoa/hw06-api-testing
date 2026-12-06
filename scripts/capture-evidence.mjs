import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const read = file => JSON.parse(readFileSync(file, 'utf8'));
const full = read('output/execution/full/Newman_Report.json');
const bugs = read('design/bugs.json');
const summaries = {};
const historicFailures = JSON.parse(
  readFileSync('design/remediation/legacy-failures.json', 'utf8'),
);
for (const id of historicFailures) {
  if (full.cases[id]?.status !== 'FAIL') throw new Error('Prior failure no longer supported: ' + id);
}
for (const scope of ['A','B','C','full']) {
  const path = 'output/execution/' + scope;
  const report = read(path + '/Newman_Report.json');
  if (report.infrastructure.length || report.totals.BLOCKED) throw new Error('Invalid local run ' + scope);
  const requests = [...report.steps, ...Object.values(report.cases).flatMap(test => test.requests)];
  if (requests.some(req => req.studentId !== '23120127' || !req.url.startsWith(report.baseUrl + '/'))) {
    throw new Error('Invalid host or student header in ' + scope);
  }
  const tracked = 'evidence/local/' + scope;
  mkdirSync(tracked, { recursive: true });
  for (const ext of ['html','json']) copyFileSync(path + '/Newman_Report.' + ext, tracked + '/Newman_Report.' + ext);
  copyFileSync(path + '/Newman_Console.log', tracked + '/Newman_Console.log');
  copyFileSync(path + '/Newman_CLI.log', tracked + '/Newman_CLI.log');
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
