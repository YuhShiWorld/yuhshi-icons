// The 11 YuhShi minerals (owner, 2026-12-11): YuhViews levels, Stone to Diamond, decorative and safe side by side.
import { readFileSync, readdirSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import { isMineral, mineralSvg, minerals } from '../minerals/src/index';

assert.deepEqual(
  [...minerals],
  ['stone', 'iron', 'copper', 'bronze', 'silver', 'gold', 'platinum', 'pearl', 'sapphire', 'ruby', 'diamond'],
  'the owner’s order, first level to rarest',
);
assert.equal(readdirSync('minerals/svg').filter((f) => f.endsWith('.svg')).length, 11);
assert.ok(isMineral('gold') && !isMineral('Gold') && !isMineral('crown'));
assert.equal(mineralSvg('crown'), null);

const seen = new Map<string, string>();
let total = 0;
for (const m of minerals) {
  const svg = mineralSvg(m)!;
  assert.equal(svg, readFileSync(`minerals/svg/${m}.svg`, 'utf8').trim(), `${m}: module and file match`);
  assert.ok(svg.startsWith('<svg aria-hidden="true" focusable="false"'), `${m} is decorative; the app says its name`);
  assert.ok(svg.includes('viewBox="0 0 48 48"'), `${m} is on the 48 grid`);
  assert.ok(!/<script|on[a-z]+=|href="(?!#)|<text/i.test(svg), `${m} has no script, outside link or text`);
  assert.ok(!/currentColor/.test(svg), `${m} is full colour`);
  for (const [, id] of svg.matchAll(/\bid="([^"]+)"/g)) {
    assert.ok(id.startsWith(`ym-${m}-`), `${m}: id ${id} is its own`);
    assert.ok(!seen.has(id), `${m}: id ${id} also in ${seen.get(id)}`);
    seen.set(id, m);
  }
  for (const [, ref] of svg.matchAll(/url\(#([^)]+)\)/g)) assert.ok(seen.has(ref), `${m}: ${ref} is defined`);
  total += svg.length;
}
assert.ok(total < 24_000, 'all 11 stay under 24 KB, small enough to ship with every screen');
console.log(`minerals: ${minerals.length} ok, ${total} bytes`);
