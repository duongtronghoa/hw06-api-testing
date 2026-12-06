import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const selected = { A: 'INT-0002', B: 'INT-0003', C: 'INT-0004' };
const kinds = ['OK', 'REJECT', 'OBSERVE', 'AUTH', 'STATIC'];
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
    const result = { ...original, ...record.correction, audit: record.verdict, reason: record.reason,
      reviewer: 'Student Proxy AI (Codex)', original };
    if (!kinds.includes(result.kind)) throw new Error('Unknown outcome ' + id + ': ' + result.kind);
    return result;
  });
  const added = JSON.parse(readFileSync('design/' + api + '-extensions.json', 'utf8'));
  for (const [index, row] of added.entries()) {
    rows.push({ id: api + '-' + (101 + index), api, ...row, source: 'Student Proxy AI extension', audit: 'EXTENDED' });
  }
  if (new Set(rows.map(row => row.title)).size !== rows.length) throw new Error('Duplicate title in ' + api);
  writeFileSync('cases/' + api + '.json', JSON.stringify(rows, null, 2) + '\n');
  console.log(api, table.length, 'original +', added.length, 'extension');
}
