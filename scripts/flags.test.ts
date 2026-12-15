// YuhShi country flags (owner, 2026-12-08): all 248 countries and territories (owner, 2026-12-10), our own set, decorative, safe to put side by side.
import { readFileSync, readdirSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import { flagCodes, flagSvg, flagsReady, isFlagCode, loadFlag, loadFlags, onFlagsReady } from '../flags/src/index';

const countries = JSON.parse(readFileSync('flags/countries.json', 'utf8')) as Array<{ code: string }>;
assert.equal(countries.length, 248, 'the shared CruxOmni list: 195 countries, Kosovo and 52 territories');
assert.deepEqual([...flagCodes], countries.map((c) => c.code));
assert.equal(readdirSync('flags/svg').filter((f) => f.endsWith('.svg')).length, 248);
assert.ok(isFlagCode('ng') && isFlagCode('BR') && !isFlagCode('XX'));

const seen = new Map<string, string>();
let total = 0;
for (const code of flagCodes) {
  const svg = readFileSync(`flags/svg/${code.toLowerCase()}.svg`, 'utf8').trim();
  total += svg.length;
  assert.ok(svg.startsWith('<svg aria-hidden="true" focusable="false"'), `${code} is decorative`);
  assert.ok(!/<script|on[a-z]+=|href="(?!#)/i.test(svg), `${code} has no script or outside link`);
  for (const [, id] of svg.matchAll(/\bid="([^"]+)"/g)) {
    assert.ok(id.startsWith(`yf-${code.toLowerCase()}-`), `${code}: id ${id} is unique to the flag`);
    assert.ok(!seen.has(id), `${code}: id ${id} also in ${seen.get(id)}`);
    seen.set(id, code);
  }
  assert.ok(svg.length < 200_000, `${code} stays under 200 KB`);
}
// The budget grew with the set (1.4 MB for 195 → 1.8 MB for 247; Kosovo added 2026-12-15). All flags are one file (owner, 2026-12-11), loaded once.
assert.ok(total < 1_800_000, 'the whole set stays under 1.8 MB');
const source = readFileSync('flags/src/all.ts', 'utf8');
assert.ok(source.length < 1_900_000, 'the one flag file stays under 1.9 MB before compression');
assert.equal(readdirSync('flags/src').filter((f) => f.endsWith('.ts')).sort().join(' '), 'all.ts index.ts', 'one flag file, no per-flag modules');
assert.ok(!/from '\.\/all'/.test(readFileSync('flags/src/index.ts', 'utf8')), 'index.ts never imports the flag file up front');

void (async () => {
  // Nothing loaded yet: flags are not drawn from nothing, and a code outside the 248 is null straight away.
  assert.equal(flagsReady(), false);
  assert.equal(flagSvg('NG'), undefined);
  assert.equal(flagSvg('XX'), null);
  let told = 0;
  const stop = onFlagsReady(() => told++);
  const first = loadFlags();
  assert.equal(loadFlags(), first, 'one load, shared');
  const all = await first;
  assert.equal(told, 1, 'waiting screens are told once');
  stop();
  assert.equal(Object.keys(all).length, 248);
  assert.deepEqual(Object.keys(all), [...flagCodes]);
  for (const code of flagCodes) {
    assert.equal(all[code], readFileSync(`flags/svg/${code.toLowerCase()}.svg`, 'utf8').trim(), `${code} matches its SVG`);
  }
  assert.equal(flagsReady(), true);
  assert.ok(flagSvg('ng')?.includes('#008753'), 'once loaded, any flag is there straight away, in either case');
  let late = 0;
  onFlagsReady(() => late++);
  assert.equal(late, 1, 'a screen that asks after the load is told at once');
  const ng = await loadFlag('ng');
  assert.ok(ng?.includes('#008753'), 'Nigeria loads by its code, in either case');
  assert.equal(await loadFlag('XX'), null);
  console.log(`flags: ${flagCodes.length} countries and territories, ${Math.round(total / 1024)} KB`);
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
