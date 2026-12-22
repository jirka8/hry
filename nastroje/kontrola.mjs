// Zkontroluje, že v kódu her není překlep, kvůli kterému by se nespustily: node nastroje/kontrola.mjs
import {readFileSync, writeFileSync, mkdtempSync, rmSync} from 'node:fs';
import {spawnSync} from 'node:child_process';
import {tmpdir} from 'node:os';
import {join, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';

const koren = join(dirname(fileURLToPath(import.meta.url)), '..'), tmp = mkdtempSync(join(tmpdir(), 'hry-'));
let ok = true;
for (const hra of ['mesto', 'pelhrimov', 'priroda']) {
  const kod = readFileSync(join(koren, hra, 'index.html'), 'utf8').match(/<script type="module">([\s\S]*)<\/script>/)?.[1];
  const f = join(tmp, hra + '.mjs');
  writeFileSync(f, kod ?? '');
  const v = spawnSync(process.execPath, ['--check', f], {encoding: 'utf8'});
  const dobre = !!kod && v.status === 0;
  ok &&= dobre;
  console.log(hra, dobre ? 'v pořádku' : 'CHYBA\n' + v.stderr);
}
rmSync(tmp, {recursive: true});
process.exit(ok ? 0 : 1);
