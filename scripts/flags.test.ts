// YuhShi country flags (owner, 2026-12-08): the 195 countries, our own set, decorative, safe to put side by side.
import { readFileSync, readdirSync } from 'node:fs';
import { strict as assert } from 'node:assert';
import { flagCodes, isFlagCode, loadFlag } from '../flags/src/index';

const countries = JSON.parse(readFileSync('flags/countries.json', 'utf8')) as Array<{ code: string }>;
assert.equal(countries.length, 195, '193 UN members and 2 observers');
assert.deepEqual([...flagCodes], countries.map((c) => c.code));
assert.equal(readdirSync('flags/svg').filter((f) => f.endsWith('.svg')).length, 195);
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
assert.ok(total < 1_400_000, 'the whole set stays under 1.4 MB, loaded one flag at a time');

void (async () => {
  const ng = await loadFlag('ng');
  assert.ok(ng?.includes('#008753'), 'Nigeria loads by its code, in either case');
  assert.equal(await loadFlag('XX'), null);
  console.log(`flags: ${flagCodes.length} countries, ${Math.round(total / 1024)} KB`);
})().catch((e) => {
  console.error(e);
  process.exit(1);
});
