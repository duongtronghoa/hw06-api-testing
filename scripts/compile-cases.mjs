import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const selected = { A: 'INT-0002', B: 'INT-0003', C: 'INT-0004' };
const kinds = ['OK', 'REJECT', 'OBSERVE', 'AUTH', 'STATIC'];
const remediated = JSON.parse(readFileSync('design/remediation/oracles.json', 'utf8'));
const followUp = JSON.parse(readFileSync('design/remediation/security-candidates.json', 'utf8'));
const review = JSON.parse(readFileSync('design/remediation/original-review.json', 'utf8'));
const apis = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(selected);
mkdirSync('cases', { recursive: true });

for (const api of apis) {
  const interaction = selected[api];
  const output = readFileSync('ai-audit/raw/' + interaction + '.output.md', 'utf8');
  const table = output.split(/\r?\n/).filter(line => line.includes('|') && !line.startsWith('technique|'));
  const audit = JSON.parse(readFileSync('design/' + api + '-audit.json', 'utf8'));
  if (table.length < 35) throw new Error(api + ': expected at least 35 original rows');
  const rows = table.map((line, index) => {
    const id = api + '-' + String(index + 1).padStart(3, '0');
    const fields = line.split('|');
    if (fields.length !== 6) throw new Error(id + ' has ' + fields.length + ' columns');
    const [technique, title, operation, raw, expectation, basis] = fields.map(field => field.trim());
    const original = { id, api, technique, title, operation, data: JSON.parse(raw), expectation, basis,
      kind: expectation.split(' ')[0], source: interaction };
    const record = audit[id];
    if (!record) throw new Error('Missing independent audit ' + id);
    const checked = review[id];
    if (!checked) throw new Error('Missing remediation review ' + id);
    const result = { ...original, ...record.correction, ...remediated[id],
      audit: checked.verdict ?? record.verdict, reason: checked.reason,
      reviewer: 'Student Proxy AI (Codex)', original };
    if (!kinds.includes(result.kind)) throw new Error('Unknown outcome ' + id + ': ' + result.kind);
    return result;
  });
  if (api === 'B') {
    const history = JSON.parse(readFileSync('design/remediation/B-history-ai.json', 'utf8'));
    for (const spec of history) {
      const original = { ...spec, api, source: 'INT-0011' };
      rows.push({ ...original, audit: 'VALID', original, reviewer: 'Student Proxy AI (Codex)' });
    }
  }
  const added = JSON.parse(readFileSync('design/' + api + '-extensions.json', 'utf8'));
  for (const [index, row] of added.entries()) {
    const id = api + '-' + (101 + index);
    rows.push({ id, api, ...row, ...remediated[id], source: 'Student Proxy AI extension', audit: 'EXTENDED' });
  }
  for (const [index, row] of followUp[api].entries()) {
    rows.push({ id: api + '-' + (101 + added.length + index), api, ...row,
      source: 'Student Proxy remediation, reviewed with AI Testing Assistant', audit: 'EXTENDED' });
  }
  if (new Set(rows.map(row => row.title)).size !== rows.length) throw new Error('Duplicate title in ' + api);
  writeFileSync('cases/' + api + '.json', JSON.stringify(rows, null, 2) + '\n');
  console.log(api, rows.filter(row => row.original).length, 'AI-generated +',
    added.length + followUp[api].length, 'extensions');
}
