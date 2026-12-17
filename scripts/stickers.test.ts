// Glossy stickers (owner, 2026-12-17): every sticker drawing has its glossy, colourful art, made by
// stickers/tools/gloss.py and never edited by hand; full colour (several colours each), the gift gloss and shadow.
import { execFileSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { iconNames } from '../ui/src/index';
import { stickerArt } from '../stickers/src/all';

const problems: string[] = [];
const expect = (ok: boolean, msg: string) => void (ok || problems.push(msg));
const before = readFileSync('stickers/src/all.ts', 'utf8');
execFileSync('python3', ['stickers/tools/gloss.py'], { stdio: 'ignore' });
expect(readFileSync('stickers/src/all.ts', 'utf8') === before, 'stickers/src/all.ts is not what stickers/tools/gloss.py makes: run it and commit');
const ids = iconNames.filter((n) => n.startsWith('sticker-')).map((n) => n.slice(8));
expect(ids.length === Object.keys(stickerArt).length, `expected ${ids.length} glossy stickers, got ${Object.keys(stickerArt).length}`);
let colourful = 0;
for (const id of ids) {
  const svg = stickerArt[id];
  if (!svg) {
    problems.push(`"${id}" has no glossy art`);
    continue;
  }
  expect(svg.includes('url(#gz)') && svg.includes('filter="url(#gl)"'), `"${id}" lacks the gift gloss or shadow`);
  if (new Set((svg.match(/id="c[0-9A-F-]+"/g) ?? []).flatMap((m) => m.slice(5, -1).split('-'))).size >= 2) colourful++;
}
// Colourful, not all one colour: most stickers carry at least two colours.
expect(colourful >= ids.length * 0.6, `only ${colourful} of ${ids.length} stickers have two or more colours`);
if (problems.length) {
  console.error(`${problems.length} sticker check(s) failed:\n- ${problems.join('\n- ')}`);
  process.exit(1);
}
console.log(`stickers: ${ids.length} glossy, ${colourful} in two or more colours`);
