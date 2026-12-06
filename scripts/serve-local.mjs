import { copyFile, mkdtemp, rm, symlink } from 'node:fs/promises';
import { spawn } from 'node:child_process';
import { once } from 'node:events';
import { join, resolve } from 'node:path';
import { tmpdir } from 'node:os';
const work = await mkdtemp(join(tmpdir(), 'hw06-postman-'));
try {
  for (const file of ['server.js', 'database.js']) {
    await copyFile(join('.sut', 'backend', file), join(work, file));
  }
  await symlink(resolve('.sut/backend/node_modules'), join(work, 'node_modules'), 'junction');
  const server = spawn(process.execPath, ['--require', resolve('scripts/loopback.cjs'), join(work, 'server.js')], {
    cwd: work, stdio: 'inherit',
  });
  const stop = () => server.kill();
  process.on('SIGINT', stop);
  process.on('SIGTERM', stop);
  const [exit] = await once(server, 'exit');
  process.removeListener('SIGINT', stop);
  process.removeListener('SIGTERM', stop);
  process.exitCode = exit ?? 0;
} finally {
  await rm(work, { recursive: true, force: true, maxRetries: 3, retryDelay: 150 });
}
