"""Preview sheet of the YuhShi flags: every country, round, at 16, 24 and 32 px, on light and dark.

    python3 flags/tools/preview.py flags/preview.png
"""
import json, os, sys
from playwright.sync_api import sync_playwright

ROOT = os.path.join(os.path.dirname(__file__), '..')
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'preview.png')
countries = json.load(open(os.path.join(ROOT, 'countries.json'), encoding='utf-8'))


def cell(c, size):
    svg = open(os.path.join(ROOT, 'svg', f"{c['code'].lower()}.svg"), encoding='utf-8').read()
    return f'<span class="f" style="width:{size}px;height:{size}px">{svg}</span>'


def block(bg, fg, ring):
    rows = ''.join(
        f'<div class="c"><span class="code">{c["code"]}</span>{cell(c, 16)}{cell(c, 24)}{cell(c, 32)}</div>' for c in countries)
    return f'<section style="background:{bg};color:{fg};--ring:{ring}">{rows}</section>'


html = f"""<!doctype html><meta charset="utf-8"><style>
body{{margin:0;font:12px Figtree,system-ui,sans-serif}}
section{{display:grid;grid-template-columns:repeat(13,1fr);gap:10px;padding:16px}}
.c{{display:flex;align-items:center;gap:6px}}.code{{width:20px;font-weight:600}}
.f{{display:inline-block;border-radius:50%;overflow:hidden;box-shadow:0 0 0 1px var(--ring)}}
.f svg{{width:100%;height:100%;display:block}}
</style>{block('#F6F7FB', '#17192A', 'rgba(23,25,42,.12)')}{block('#171923', '#F7F8FC', 'rgba(255,255,255,.18)')}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': 1690, 'height': 800}, device_scale_factor=2)
    pg.set_content(html)
    pg.screenshot(path=OUT, full_page=True)
    b.close()
print(OUT)
