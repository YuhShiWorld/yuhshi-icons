#!/usr/bin/env bash
# Refreshes the flag set from flag-icons at the version in flags/source/VERSION (kept at the newest by Renovate,
# owner 2026-12-08), then rebuilds the flags and the preview. Run from the repository root, check the preview sheet
# by eye and run `npm run check` before merging.
set -euo pipefail
version=$(tr -d '[:space:]' < flags/source/VERSION)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
(cd "$work" && npm pack --silent "flag-icons@$version" >/dev/null && mkdir pkg && tar -xzf flag-icons-*.tgz -C pkg)
src="$work/pkg/package"
[ -f "$src/LICENSE" ] || { echo "flag-icons $version has no LICENSE"; exit 1; }
grep -q "MIT" "$src/LICENSE" || { echo "flag-icons $version is no longer MIT: ask the owner (G10)"; exit 1; }
codes=$(python3 -c "import json; print(' '.join(c['code'].lower() for c in json.load(open('flags/countries.json'))))")
rm -rf flags/source/1x1 && mkdir -p flags/source/1x1
for c in $codes; do cp "$src/flags/1x1/$c.svg" "flags/source/1x1/$c.svg"; done
cp "$src/LICENSE" flags/source/LICENSE
python3 - "$version" <<'PY'
import re, sys
v = sys.argv[1]
for path in ('flags/README.md', 'flags/tools/build.py'):
    s = open(path, encoding='utf-8').read()
    open(path, 'w', encoding='utf-8').write(re.sub(r'flag-icons(\]\([^)]*\))? \d+\.\d+\.\d+', lambda m: m.group(0).rsplit(' ', 1)[0] + ' ' + v, s))
PY
python3 flags/tools/build.py
python3 flags/tools/preview.py flags/preview.png
echo "Flags refreshed from flag-icons $version: look at flags/preview.png, then npm run check."
