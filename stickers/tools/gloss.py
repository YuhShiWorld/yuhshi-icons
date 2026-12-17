"""YuhShi's glossy, colourful stickers (owner, 2026-12-17: "The emojis, stickers, gif build by YuhShi should be stylish,
glossy and looking good like the gifts design except for those that must remain plain", then "Should be colorful too
not just all same color").

Each sticker's drawing (ui/tools/icons.py and ui/tools/stickers.py, the plain line version that stays for small UI
places) is painted here in the YuhGifts style, on a 120 x 120 grid:
- every shape gets its own colour from the sticker's palette, a radial gradient lit from the top left, and the gift
  gloss (a white sheen over the top half);
- lines are a mid shade of the sticker's first colour (they read on light and dark screens) with the gift's diagonal sheen;
- filled marks take the accent colour; eyes and small dots are the deep ink;
- the whole sticker sits on the gift's soft drop shadow.
Palettes come from the YuhShi colours plus nature's (sun yellow, leaf green), set per family and per sticker below.

Run from the repo root: python3 stickers/tools/gloss.py && python3 stickers/tools/preview.py
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, 'ui', 'tools'))
import icons as ICONS_MOD  # noqa: E402

S = 5  # 24 -> 120
SPIRIT, HUMAN, PULSE, HORIZON, ORBIT, VIOLET = '#5141D7', '#20C6B2', '#FF705E', '#F5B942', '#4389F5', '#7860E8'
GREEN, LEAF, BROWN, PINK, ORANGE, SKY, ICE, SAND, GREY, PLUM = '#3FB27F', '#7CC44E', '#A86B3C', '#F27BA8', '#F28C38', '#5BC0F2', '#DDEBFA', '#F2D49B', '#8A93A1', '#8E44AD'

# The colours of each family: shapes take them in turn; the last is the accent for filled marks.
FAMILY = {
    'yuhshi': [SPIRIT, HUMAN, VIOLET, HORIZON],
    'greetings': [HORIZON, PULSE, SKY, SPIRIT],
    'feelings': [HORIZON, PULSE, SKY, BROWN],
    'love': [PULSE, PINK, VIOLET, HORIZON],
    'celebrations': [VIOLET, HORIZON, PULSE, HUMAN],
    'support': [HUMAN, SKY, SPIRIT, HORIZON],
    'food': [ORANGE, LEAF, HORIZON, PULSE],
    'faith': [HORIZON, VIOLET, SKY, PULSE],
    'play': [ORBIT, HORIZON, PULSE, HUMAN],
    'travel': [ORBIT, HUMAN, HORIZON, PULSE],
    'nature': [LEAF, HORIZON, SKY, PINK],
    'work': [SPIRIT, ORBIT, HORIZON, HUMAN],
    'animals': [ORANGE, SAND, LEAF, PULSE],
    'weather': [SKY, HORIZON, ORBIT, ICE],
    'sport': [PULSE, ORBIT, HORIZON, HUMAN],
    'music': [VIOLET, HUMAN, PINK, HORIZON],
    'study': [ORBIT, HORIZON, PULSE, HUMAN],
    'seasons': [ORANGE, LEAF, PULSE, HORIZON],
    'answers': [HUMAN, SPIRIT, HORIZON, PULSE],
}
# Stickers whose own colours say what they are.
OWN = {
    'sun': [HORIZON, ORANGE], 'good-morning': [HORIZON, ORANGE, SKY], 'good-night': [SPIRIT, HORIZON], 'good-evening': [ORANGE, VIOLET],
    'cloud': [ICE, SKY], 'storm': [GREY, HORIZON], 'snowflake': [SKY, ICE], 'rain': [ICE, ORBIT], 'rainbow': [PULSE, HORIZON, HUMAN],
    'windy': [SKY, ICE], 'hot': [ICE, PULSE], 'cold': [ICE, ORBIT], 'sun-cloud': [HORIZON, ICE], 'foggy': [ICE, GREY], 'moon-stars': [HORIZON, HORIZON],
    'leaf': [LEAF, GREEN], 'flower': [PINK, HORIZON], 'sunflower': [HORIZON, BROWN], 'blossom': [PINK, PINK, PINK, PINK, PINK, HORIZON],
    'autumn-leaf': [ORANGE, PULSE], 'pumpkin': [ORANGE, LEAF], 'snowman': [ICE, ICE, ORANGE], 'christmas-tree': [GREEN, HORIZON], 'beach': [PULSE, SAND],
    'frog': [LEAF, LEAF, GREEN], 'penguin': [GREY, ICE, ORANGE], 'turtle': [GREEN, LEAF], 'bee': [HORIZON, SKY, SKY], 'lion': [ORANGE, HORIZON], 'elephant': [GREY, SKY],
    'giraffe': [HORIZON, BROWN], 'rabbit': [ICE, PINK], 'owl': [BROWN, SAND], 'monkey': [BROWN, BROWN, BROWN, SAND], 'parrot': [GREEN, PULSE], 'bird': [SKY, HORIZON],
    'fish': [ORBIT, HORIZON], 'cat': [ORANGE, SAND], 'dog': [BROWN, SAND], 'butterfly': [VIOLET, PINK],
    'pineapple': [HORIZON, LEAF], 'mango': [ORANGE, LEAF], 'coconut': [BROWN, ICE], 'bread': [SAND, BROWN], 'ice-cream': [PINK, SAND], 'juice': [ORANGE, PULSE],
    'football': [ICE, SPIRIT], 'basketball': [ORANGE, BROWN], 'tennis': [LEAF, ICE], 'volleyball': [ICE, HORIZON],
    'yes': [HUMAN], 'done': [HUMAN], 'no': [PULSE], 'maybe': [HORIZON], 'wait': [HORIZON], 'later': [ORBIT], 'back-soon': [ORBIT], 'shh': [HORIZON, VIOLET],
    'passport': [SPIRIT, HORIZON], 'passport-stamp': [SPIRIT, HUMAN, HORIZON], 'world-hello': [ORBIT, LEAF], 'desk-globe': [ORBIT, LEAF], 'fusion-spark': [VIOLET, HUMAN],
    'orbit': [HUMAN, SPIRIT], 'dove': [ICE, SKY], 'candle': [ICE, HORIZON], 'diya': [ORANGE, HORIZON], 'crescent': [HORIZON, HUMAN],
}

GROUPS = json.load(open(os.path.join(ROOT, 'stickers', 'groups.json')))  # sticker id -> family, from the platform register


def shade(hexc, f):
    """Lighter (f > 0, toward white) or deeper (f < 0, toward black)."""
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    if f >= 0:
        r, g, b = (round(c + (255 - c) * f) for c in (r, g, b))
    else:
        r, g, b = (round(c * (1 + f)) for c in (r, g, b))
    return f'#{r:02X}{g:02X}{b:02X}'


def body_grad(c):
    i = 'c' + c[1:]
    return i, f'<radialGradient id="{i}" cx=".34" cy=".28" r=".85"><stop offset="0" stop-color="{shade(c, .75)}"/><stop offset=".22" stop-color="{shade(c, .3)}"/><stop offset=".62" stop-color="{c}"/><stop offset="1" stop-color="{shade(c, -.42)}"/></radialGradient>'


def two_tone(c, c2):
    """One shape in two colours: lit in the first, deepening into the second at its edge (stickers with one shape)."""
    i = f'c{c[1:]}-{c2[1:]}'
    return i, f'<radialGradient id="{i}" cx=".34" cy=".28" r=".9"><stop offset="0" stop-color="{shade(c, .75)}"/><stop offset=".25" stop-color="{shade(c, .25)}"/><stop offset=".55" stop-color="{c}"/><stop offset="1" stop-color="{shade(c2, -.2)}"/></radialGradient>'


def line_grad(c):
    i = 's' + c[1:]
    # A mid shade, so lines read on light and dark screens alike.
    ink = shade(c, -.32)
    return i, f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="120" y2="120"><stop offset="0" stop-color="{shade(c, .2)}"/><stop offset=".5" stop-color="{ink}"/><stop offset="1" stop-color="{shade(c, -.5)}"/></linearGradient>'


GLOSS = '<linearGradient id="gz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".85"/><stop offset=".38" stop-color="#fff" stop-opacity=".28"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/></linearGradient>'
SHADOW = '<filter id="gl" x="-25%" y="-25%" width="150%" height="160%"><feGaussianBlur in="SourceAlpha" stdDeviation="3"/><feOffset dy="4" result="o"/><feFlood flood-color="#0B0C1A" flood-opacity=".24"/><feComposite in2="o" operator="in" result="sh"/><feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'


def scale_path(d):
    """A 24-grid path drawn 5 times larger (every number scaled; arc flags 0/1 kept)."""
    out, i = [], 0
    tokens = re.findall(r'[A-Za-z]|-?(?:\d+\.?\d*|\.\d+)(?:e-?\d+)?', d)
    cmd, n = None, 0
    for t in tokens:
        if t.isalpha():
            cmd, n = t, 0
            out.append(t)
            continue
        v = float(t)
        if cmd in 'Aa' and n % 7 in (2, 3, 4):
            out.append(t if n % 7 == 2 else str(int(v)))
        else:
            out.append(f'{v * S:.2f}'.rstrip('0').rstrip('.'))
        n += 1
    return ' '.join(out)


def paint(sid, els):
    fam = GROUPS.get(sid, 'yuhshi')
    pal = OWN.get(sid, FAMILY[fam])
    accent = (FAMILY[fam] + pal)[-1] if len(pal) < 2 else pal[-1]
    ink_base = pal[0]
    defs, body, used = {}, [], 0
    sid_line, line = line_grad(ink_base)
    defs[sid_line] = line
    sw = 1.75 * S * 0.86
    tints = sum(1 for e in els if e[0] == 't')
    second = next((c for c in pal[1:] + FAMILY[fam] if c != pal[0]), pal[0])
    for e in els:
        k = e[0]
        if k == 't':
            c = pal[used % len(pal)]
            used += 1
            gi, g = two_tone(c, second) if tints == 1 else body_grad(c)
            defs[gi] = g
            d = scale_path(e[1])
            body.append(f'<path d="{d}" fill="url(#{gi})"/><path d="{d}" fill="url(#gz)"/>')
        elif k == 's':
            body.append(f'<path d="{scale_path(e[1])}" fill="none" stroke="url(#{sid_line})" stroke-width="{sw:.2f}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif k == 'c':
            body.append(f'<circle cx="{e[1] * S:g}" cy="{e[2] * S:g}" r="{e[3] * S:g}" fill="none" stroke="url(#{sid_line})" stroke-width="{sw:.2f}"/>')
        elif k == 'f':
            gi, g = body_grad(accent)
            defs[gi] = g
            body.append(f'<path d="{scale_path(e[1])}" fill="url(#{gi})" stroke="url(#{sid_line})" stroke-width="{sw * .5:.2f}" stroke-linejoin="round"/>')
        elif k == 'dot':
            body.append(f'<circle cx="{e[1] * S:g}" cy="{e[2] * S:g}" r="{e[3] * S * 1.05:g}" fill="{shade(ink_base, -.62)}"/><circle cx="{e[1] * S - e[3] * 1.4:g}" cy="{e[2] * S - e[3] * 1.4:g}" r="{e[3] * 1.3:g}" fill="#fff" opacity=".8"/>')
        else:
            raise ValueError(f'{sid}: unknown element {k}')
    name = sid.replace('-', ' ')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 120" role="img" aria-label="{name}"><defs>{"".join(defs.values())}{GLOSS}{SHADOW}</defs>'
            f'<g filter="url(#gl)" transform="translate(0 -2)">{"".join(body)}</g></svg>')


def main():
    icons = ICONS_MOD.ICONS
    out = {}
    for key, v in icons.items():
        if not key.startswith('sticker-'):
            continue
        sid = key[len('sticker-'):]
        out[sid] = paint(sid, v['els'])
    os.makedirs(os.path.join(ROOT, 'stickers', 'svg'), exist_ok=True)
    for sid, svg in out.items():
        open(os.path.join(ROOT, 'stickers', 'svg', f'{sid}.svg'), 'w').write(svg + '\n')
    with open(os.path.join(ROOT, 'stickers', 'src', 'all.ts'), 'w') as f:
        f.write('// Generated by stickers/tools/gloss.py. Do not edit; change the drawings in ui/tools and the colours in gloss.py.\n')
        f.write('// YuhShi\'s glossy, colourful stickers in the YuhGifts style (owner, 2026-12-17), 120 x 120, full colour.\n')
        f.write('export const stickerArt: Readonly<Record<string, string>> = ' + json.dumps(out, separators=(',', ':')) + ';\n')
    print(f'{len(out)} glossy stickers, {os.path.getsize(os.path.join(ROOT, "stickers", "src", "all.ts")) // 1024} KB')


if __name__ == '__main__':
    main()
