"""Preview sheet of the YuhShi minerals at 16, 20, 24, 32 and 48 px, on light and dark. Plain SVG, no tools needed.

    python3 minerals/tools/preview.py [minerals/preview.svg]
"""
import os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import minerals as M  # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'preview.svg')
SIZES = [16, 20, 24, 32, 48]
COL = 96
W = COL * len(M.ORDER) + 40


def symbol(title):
    name = title.lower()
    svg = open(os.path.join(ROOT, 'svg', f'{name}.svg'), encoding='utf-8').read()
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', svg.strip())
    return f'<symbol id="p-{name}" viewBox="0 0 48 48">{inner}</symbol>'


def band(y, bg, fg):
    out = [f'<rect x="0" y="{y}" width="{W}" height="230" fill="{bg}"/>']
    for i, title in enumerate(M.ORDER):
        cx = 20 + i * COL + COL // 2
        out.append(f'<text x="{cx}" y="{y + 28}" fill="{fg}" font-family="Figtree, system-ui, sans-serif" font-size="13" font-weight="600" text-anchor="middle">{title}</text>')
        yy = y + 44
        for s in reversed(SIZES):
            out.append(f'<use href="#p-{title.lower()}" x="{cx - s / 2}" y="{yy}" width="{s}" height="{s}"/>')
            yy += s + 6 if s > 24 else s + 4
    return out


parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} 460" width="{W}" height="460">',
         '<defs>' + ''.join(symbol(t) for t in M.ORDER) + '</defs>']
parts += band(0, '#F6F7FB', '#17192A') + band(230, '#171923', '#F7F8FC')
parts.append('</svg>')
open(OUT, 'w', encoding='utf-8').write('\n'.join(parts) + '\n')
print(OUT)
