import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const root = '.sut-fixed';
const stage = process.argv[2] || readFileSync('fixed-sut/active-stage.txt', 'utf8').trim();
const series = JSON.parse(readFileSync('fixed-sut/series.json', 'utf8'));
const target = series.stages[stage];
const end = series.patches.findIndex(patch => patch.commit === target);
if (end < 0) throw new Error('Unknown fixed SUT stage: ' + stage);

if (!existsSync(root)) {
  execFileSync('git', ['clone', '--quiet', '-c', 'core.autocrlf=false',
    'https://github.com/ttbhanh/eshop-sut.git', root], { stdio: 'inherit' });
}
const git = (...args) => execFileSync('git', ['-C', root, ...args], { encoding: 'utf8' }).trim();
const baseUrl = 'https://github.com/ttbhanh/eshop-sut.git';
if (git('remote', 'get-url', 'origin') !== baseUrl || git('status', '--porcelain', '--untracked-files=no')) {
  throw new Error('Expected a clean disposable fixed-SUT checkout of the pinned upstream');
}
if (git('rev-parse', 'HEAD') !== target) {
  git('checkout', '--quiet', '--detach', series.upstreamCommit);
  for (const patch of series.patches.slice(0, end + 1)) {
    git('-c', 'user.name=' + series.patchAuthor.name, '-c', 'user.email=' + series.patchAuthor.email,
      'am', '--committer-date-is-author-date', resolve('fixed-sut', patch.file));
    if (git('rev-parse', 'HEAD') !== patch.commit) throw new Error('Reconstructed SHA differs: ' + patch.file);
  }
}
console.log(stage + ' SUT verified at ' + git('rev-parse', 'HEAD'));
