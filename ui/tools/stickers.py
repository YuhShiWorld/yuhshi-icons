"""YuhShi stickers, the larger set (owner, 2026-12-11: "YuhShi stickers made many to be used for any mood or moments").

Drawn like every UI icon (24 px grid, 1.75 stroke, currentColor) with the sticker tint, and shown large (72-96 px) in the
brand colour. Grouped by mood or moment in the platform's register (video.v1.json); here each is one icon. No hearts,
likes, crowns, trophies or medals (rule 6).
"""
import math

FACE = 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'


def face(*marks):
    """A round face with its tint, then its marks."""
    return [('t', FACE), ('c', 12, 12, 8.5), *marks]


def drop(x, y, h=2.6):
    """A small filled drop hanging from (x, y): a tear or a bead of sweat."""
    r = h / 2
    return ('f', f'M{x} {y}c-.9 1.3-{r:.2f} 2.2-{r:.2f} 2.8a{r:.2f} {r:.2f} 0 0 0 {h:.2f} 0c0-.6-.4-1.5-{r:.2f}-2.8z')


def star(cx, cy, r, inner=0.45, points=5):
    """A star's outline as a closed path, point up."""
    pts = []
    for k in range(points * 2):
        a = -math.pi / 2 + k * math.pi / points
        rr = r if k % 2 == 0 else r * inner
        pts.append(f'{cx + rr * math.cos(a):.2f} {cy + rr * math.sin(a):.2f}')
    return 'M' + 'L'.join(pts) + 'z'


def circle(cx, cy, r):
    return f'M{cx - r} {cy}a{r} {r} 0 1 0 {2 * r} 0a{r} {r} 0 1 0 -{2 * r} 0z'


EYES = [('dot', 9, 10, 1.1), ('dot', 15, 10, 1.1)]
SMILE = ('s', 'M8 13.5a4.5 4.5 0 0 0 8 0')
CLOSED = ('s', 'M7.75 10.5a1.6 1.6 0 0 0 3 0M13.25 10.5a1.6 1.6 0 0 0 3 0')

STICKERS = {
    # ---------- Feelings ----------
    'sticker-angry': {'group': 'stickers', 'els': face(
        ('s', 'M7.25 8.25l3 1.5M16.75 8.25l-3 1.5'), ('dot', 9.25, 11.25, 1), ('dot', 14.75, 11.25, 1),
        ('s', 'M8.75 16.5a4 4 0 0 1 6.5 0'))},
    'sticker-wink': {'group': 'stickers', 'els': face(('dot', 9, 10, 1.1), ('s', 'M13.5 10.25h3'), SMILE)},
    'sticker-cool': {'group': 'stickers', 'els': face(
        ('s', 'M5 9.5h14'), ('f', 'M6.25 9.5h4.5v1.6a2.25 2.25 0 0 1-4.5 0z'), ('f', 'M13.25 9.5h4.5v1.6a2.25 2.25 0 0 1-4.5 0z'),
        ('s', 'M9 15a3.5 3.5 0 0 0 6 0'))},
    'sticker-shy': {'group': 'stickers', 'els': face(
        CLOSED, ('s', 'M10 15.25a2.5 2.5 0 0 0 4 0'), ('s', 'M6 13.25h2M16 13.25h2'))},
    'sticker-tears-of-joy': {'group': 'stickers', 'els': face(
        ('s', 'M7.75 10.25l1.5-1.5 1.5 1.5M13.25 10.25l1.5-1.5 1.5 1.5'), ('t', 'M8 13.5h8a4 4 0 0 1-8 0z'), ('s', 'M8 13.5h8a4 4 0 0 1-8 0z'),
        drop(4.6, 11), drop(19.4, 11))},
    'sticker-nervous': {'group': 'stickers', 'els': face(
        *EYES, ('s', 'M8.25 15.5l1.25-1 1.25 1 1.25-1 1.25 1 1.25-1 1.25 1'), drop(17.75, 4.25))},
    'sticker-star-eyes': {'group': 'stickers', 'els': face(
        ('f', star(9, 10, 2.1)), ('f', star(15, 10, 2.1)), ('t', 'M8 13.75h8a4 4 0 0 1-8 0z'), ('s', 'M8 13.75h8a4 4 0 0 1-8 0z'))},
    'sticker-calm': {'group': 'stickers', 'els': face(CLOSED, ('s', 'M9 14.5a3.5 3.5 0 0 0 6 0'))},
    'sticker-unwell': {'group': 'stickers', 'els': face(
        ('s', 'M7.75 9.75h2.5M13.75 9.75h2.5'), ('s', 'M9 15.25h3.5'), ('s', 'M12.5 15.25l5 2.25'), ('dot', 18.1, 17.75, 1.1))},
    'sticker-silly': {'group': 'stickers', 'els': face(
        *EYES, ('s', 'M8 13.5h8'), ('t', 'M11.25 13.5v2.25a1.75 1.75 0 0 0 3.5 0V13.5z'), ('s', 'M11.25 13.5v2.25a1.75 1.75 0 0 0 3.5 0V13.5'))},

    # ---------- Greetings ----------
    'sticker-good-evening': {'group': 'stickers', 'els': [
        ('t', 'M6.5 15.5a5.5 5.5 0 0 1 11 0z'), ('s', 'M6.5 15.5a5.5 5.5 0 0 1 11 0'), ('s', 'M3 15.5h18M6 18.5h12M9 21h6'),
        ('dot', 18.5, 5, 1), ('dot', 5, 7, 0.9), ('dot', 12, 4, 0.9)]},
    'sticker-welcome': {'group': 'stickers', 'els': [
        ('t', 'M6 3.5h9v17H6z'), ('s', 'M4 20.5h16M6 20.5v-17h9v17'), ('s', 'M15 3.5l4 2v13l-4 2'), ('dot', 12.5, 12.5, 1),
        ('s', 'M8.5 7.5h4')]},
    'sticker-goodbye': {'group': 'stickers', 'els': [
        ('t', 'M11 4c2-1 4 1 6 0s3-.5 4 0v6c-1-.5-2-.5-4 0s-4-1-6 0z'), ('s', 'M11 4c2-1 4 1 6 0s3-.5 4 0v6c-1-.5-2-.5-4 0s-4-1-6 0z'),
        ('s', 'M11 4v16.5'), ('s', 'M8 20.5h6'), ('s', 'M6.5 5.5c-1 1.25-1 3 0 4.25M4 3.75c-1.75 2.25-1.75 5.5 0 7.75')]},
    'sticker-miss-you': {'group': 'stickers', 'els': [
        ('t', 'M4.5 6.5h15v9.5h-8l-4 3.5V16H4.5z'), ('s', 'M4.5 6.5h15v9.5h-8l-4 3.5V16H4.5z'),
        ('s', 'M9.5 10a1.25 1.25 0 0 1 2.5 0M12 10a1.25 1.25 0 0 1 2.5 0'), ('s', 'M9.5 12.75h5')]},
    'sticker-on-my-way': {'group': 'stickers', 'els': [
        ('t', 'M4 15.5v-3l2.5-4.5h8l3 4.5h2.5v3z'), ('s', 'M4 15.5v-3l2.5-4.5h8l3 4.5h2.5v3H4z'), ('c', 8, 16.5, 1.75), ('c', 16.5, 16.5, 1.75),
        ('s', 'M2 5.5h5M3.5 3h4'), ('s', 'M8 12.5h9')]},
    'sticker-call-me': {'group': 'stickers', 'els': [
        ('t', 'M7 3.5h10v17H7z'), ('s', 'M8.5 3.5h7A1.5 1.5 0 0 1 17 5v14a1.5 1.5 0 0 1-1.5 1.5h-7A1.5 1.5 0 0 1 7 19V5a1.5 1.5 0 0 1 1.5-1.5z'),
        ('s', 'M11 17.5h2'), ('s', 'M19.5 6.5a4 4 0 0 1 0 5M21 4.75a7 7 0 0 1 0 8.5'), ('s', 'M4.5 6.5a4 4 0 0 0 0 5M3 4.75a7 7 0 0 0 0 8.5')]},
    'sticker-see-you-soon': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M12 7v5l3.5 2'), ('s', 'M19.5 3.5l1.5 1.5M4.5 3.5L3 5')]},
    'sticker-take-care': {'group': 'stickers', 'els': [
        ('t', 'M4 12.5c0-2 1.6-3 3.5-3h9c1.9 0 3.5 1 3.5 3v1c0 3.5-3.6 6.5-8 6.5s-8-3-8-6.5z'),
        ('s', 'M4 12.5c0-2 1.6-3 3.5-3h9c1.9 0 3.5 1 3.5 3v1c0 3.5-3.6 6.5-8 6.5s-8-3-8-6.5z'),
        ('s', 'M12 9.5V5.5M12 5.5c-1.5-1.75-4-2-5-1 1 1.5 3 2 5 1zM12 5.5c1.5-1.75 4-2 5-1-1 1.5-3 2-5 1z')]},
}


def P(pts, close=True):
    """A polygon path through the points."""
    d = 'M' + 'L'.join(f'{x:.2f} {y:.2f}' for x, y in pts)
    return d + ('z' if close else '')


def blob(pts):
    """A rounded closed shape: each point is a corner that the outline curves past."""
    n = len(pts)
    mid = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    m0 = mid(pts[-1], pts[0])
    d = f'M{m0[0]:.2f} {m0[1]:.2f}'
    for i in range(n):
        c, m = pts[i], mid(pts[i], pts[(i + 1) % n])
        d += f'Q{c[0]:.2f} {c[1]:.2f} {m[0]:.2f} {m[1]:.2f}'
    return d + 'z'


def place(pts, x, y, deg=0, flip=False):
    """Turn points drawn round (0, 0) by deg and move them to (x, y)."""
    a = math.radians(deg)
    out = []
    for px, py in pts:
        if flip:
            px = -px
        out.append((x + px * math.cos(a) - py * math.sin(a), y + px * math.sin(a) + py * math.cos(a)))
    return out


def both(d):
    """Tint and outline of one shape."""
    return [('t', d), ('s', d)]


def person(x, head_y=7.5, r=2.5, w=4.5, foot=20.5):
    """Head and shoulders."""
    top = head_y + r + 1.25
    body = f'M{x - w} {foot}V{top + w:.2f}a{w} {w} 0 0 1 {2 * w} 0V{foot}'
    return [('t', circle(x, head_y, r)), ('c', x, head_y, r), ('t', body + 'z'), ('s', body)]


MITTEN = [(-3, 6), (-3, -1), (-5.25, -3), (-4.5, -4.75), (-2.5, -3.5), (-2.75, -6.5), (0, -8), (2.75, -6.5), (3, 6)]
GLASS = [(-2.75, -5), (2.75, -5), (2.1, 5), (-2.1, 5)]


def capsule(x1, y1, x2, y2, r):
    """A rounded bar from (x1, y1) to (x2, y2)."""
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L * r, dx / L * r
    return (f'M{x1 + nx:.2f} {y1 + ny:.2f}L{x2 + nx:.2f} {y2 + ny:.2f}A{r} {r} 0 0 0 {x2 - nx:.2f} {y2 - ny:.2f}'
            f'L{x1 - nx:.2f} {y1 - ny:.2f}A{r} {r} 0 0 0 {x1 + nx:.2f} {y1 + ny:.2f}z')


FLAME = lambda x, y: ('f', f'M{x} {y}c-.8 1-1.2 1.7-1.2 2.2a1.2 1.2 0 0 0 2.4 0c0-.5-.4-1.2-1.2-2.2z')
_g = math.sqrt(.5)

STICKERS.update({
    # ---------- Love and thanks (no hearts) ----------
    'sticker-hug': {'group': 'stickers', 'els': [
        *person(7.5, 7.5, 2.5, 4), *person(16.5, 7.5, 2.5, 4), ('s', 'M5.5 15.25c3.5 2.25 9.5 2.25 13 0')]},
    'sticker-handshake': {'group': 'stickers', 'els': [
        ('t', 'M7.5 10.5h4l4.5 1 3 3-3.5 3.5h-4.5l-3.5-3.5z'),
        ('s', 'M2.5 9.5h3l2 1M21.5 9.5h-3l-2.5 2'), ('s', 'M7.5 10.5h4l3.5 2.5a1.3 1.3 0 0 1-1.6 2l-2.4-1.5'),
        ('s', 'M16 11.5l3 3-3.5 3.5h-4.5L7.5 14.5l-1.5-1.5'), ('s', 'M12.25 16.25l1.5 1.25M14.5 15.25l1.5 1.25')]},
    'sticker-high-five': {'group': 'stickers', 'els': [
        *both(blob(place(MITTEN, 8, 14, 18))), *both(blob(place(MITTEN, 16, 14, -18, True))),
        ('s', 'M12 2.25v2.25M8.25 3.25l1.25 1.75M15.75 3.25l-1.25 1.75')]},
    'sticker-please': {'group': 'stickers', 'els': [
        *both('M12 3.5c2 2 3.5 6 3.5 10v4l1.5 3h-10l1.5-3v-4c0-4 1.5-8 3.5-10z'), ('s', 'M12 3.5v17'),
        ('s', 'M4.5 7.5l1.5 1M19.5 7.5l-1.5 1M3.75 11.75h1.75M20.25 11.75H18.5')]},
    'sticker-sorry': {'group': 'stickers', 'els': face(
        ('s', 'M7.5 8.25l2.5-1M16.5 8.25l-2.5-1'), *EYES, ('s', 'M9 15.75c1-.75 2-.75 3 0s2 .75 3 0'), drop(17, 5.5, 2.2))},
    'sticker-cheers': {'group': 'stickers', 'els': [
        *both(P(place(GLASS, 8.5, 14, 14))), *both(P(place(GLASS, 15.5, 14, -14))),
        ('s', P(place([(-2.45, -1.5), (2.45, -1.5)], 8.5, 14, 14), False)), ('s', P(place([(-2.45, -1.5), (2.45, -1.5)], 15.5, 14, -14), False)),
        ('s', 'M12 2.25v2.5M8.5 3.5l1.25 1.75M15.5 3.5l-1.25 1.75')]},
    'sticker-friends': {'group': 'stickers', 'els': [
        *person(4.75, 9, 2.25, 3), *person(19.25, 9, 2.25, 3), *person(12, 7.5, 2.5, 3.75)]},
    'sticker-family': {'group': 'stickers', 'els': [
        *person(6, 6.5, 2.5, 3.5), *person(18, 6.5, 2.5, 3.5), *person(12, 12.5, 1.75, 2.25)]},
    'sticker-get-well': {'group': 'stickers', 'els': [
        *both(capsule(5.5, 18.5, 18.5, 5.5, 3.25)),
        ('s', f'M{12 + 2.75 * _g + 3.25 * _g:.2f} {12 - 2.75 * _g + 3.25 * _g:.2f}L{12 + 2.75 * _g - 3.25 * _g:.2f} {12 - 2.75 * _g - 3.25 * _g:.2f}'
              f'M{12 - 2.75 * _g + 3.25 * _g:.2f} {12 + 2.75 * _g + 3.25 * _g:.2f}L{12 - 2.75 * _g - 3.25 * _g:.2f} {12 + 2.75 * _g - 3.25 * _g:.2f}'),
        ('dot', 12, 10.9, .7), ('dot', 12, 13.1, .7), ('dot', 10.9, 12, .7), ('dot', 13.1, 12, .7)]},

    # ---------- Celebrations ----------
    'sticker-birthday-cake': {'group': 'stickers', 'els': [
        *both('M5 13h14v7.5H5z'), ('s', 'M5 15.5c1.2 1 2.3 1 3.5 0s2.3-1 3.5 0 2.3 1 3.5 0 2.3-1 3.5 0'), ('s', 'M3 20.5h18'),
        ('s', 'M8.5 13V9.75M12 13V9.25M15.5 13V9.75'), FLAME(8.5, 5.75), FLAME(12, 5.25), FLAME(15.5, 5.75)]},
    'sticker-balloons': {'group': 'stickers', 'els': [
        *both('M5 8a4 4.75 0 1 0 8 0a4 4.75 0 1 0-8 0z'), *both('M11.5 9.5a4 4.75 0 1 0 8 0a4 4.75 0 1 0-8 0z'),
        ('s', 'M9 12.75c0 3 2.5 4.5 3 8.25M15.5 14.25c0 3-3 3.5-3.5 6.75')]},
    'sticker-party-hat': {'group': 'stickers', 'els': [
        *both('M12 4l6.5 16h-13z'), ('s', 'M9.4 10.4l4.2-2.4M7.75 14.5l7.6-4.25M6.25 18.25l10.5-5.75'), ('dot', 12, 3.25, 1.4),
        ('dot', 4, 6, .8), ('dot', 20, 7.5, .8), ('s', 'M18.5 3l1.5 1.5M4.5 11.5l1.5-1')]},
    'sticker-starburst': {'group': 'stickers', 'els': [
        ('t', circle(12, 9, 2.25)), ('c', 12, 9, 2.25),
        ('s', ''.join(f'M{12 + 3.5 * math.cos(a):.2f} {9 + 3.5 * math.sin(a):.2f}L{12 + 6.5 * math.cos(a):.2f} {9 + 6.5 * math.sin(a):.2f}'
                      for a in [k * math.pi / 4 for k in range(8)])),
        *[('dot', round(12 + 7.75 * math.cos(a), 2), round(9 + 7.75 * math.sin(a), 2), .7) for a in [math.pi / 8 + k * math.pi / 4 for k in range(8)] if math.sin(a) < .9],
        ('s', 'M12 21.5v-1.5M12 18.25v-1')]},
    'sticker-gift': {'group': 'stickers', 'els': [
        *both('M5.5 13h13v8h-13z'), ('s', 'M4.5 10h15v3h-15z'), ('s', 'M12 10v11'),
        ('s', 'M12 10c-1.5-3-5.5-4-5.5-1.5S10 10 12 10zM12 10c1.5-3 5.5-4 5.5-1.5S14 10 12 10z')]},
    'sticker-graduation': {'group': 'stickers', 'els': [
        *both('M12 4.5l9.5 4.5-9.5 4.5-9.5-4.5z'), ('s', 'M6.5 11.25v4.25c0 1.5 2.5 3 5.5 3s5.5-1.5 5.5-3v-4.25'), ('s', 'M20.5 9.5v5.25'),
        ('dot', 20.5, 16, 1.2)]},
    'sticker-rings': {'group': 'stickers', 'els': [
        ('t', circle(9.5, 14.5, 5)), ('c', 9.5, 14.5, 5), ('c', 14.5, 14.5, 5), *both('M8.25 6.5h2.5l1 1.25-2.25 2.25-2.25-2.25z'),
        ('s', 'M16 4.5l1 1M19 6.5h1.5M18 2.75l-.5 1.25')]},
    'sticker-new-year': {'group': 'stickers', 'els': [
        *both(star(15, 8.5, 4.75)), ('s', 'M5 21l7-8.5'), ('s', 'M5.5 7.5l1.5.75M8 3.75l.75 1.5M20.5 15l-1.5-.5M17.5 17.5l-.5-1.5'),
        ('dot', 21, 4, .8), ('dot', 4, 13, .8)]},
    'sticker-dance': {'group': 'stickers', 'els': [
        ('t', circle(13, 4.75, 2)), ('c', 13, 4.75, 2), ('s', 'M12.5 7.75l-1.5 5.75'), ('s', 'M6.5 6.25l5.75 3 4.5-3.25'),
        ('s', 'M11 13.5l-3.5 4-1 3.5M11 13.5l4 2.75.5 4.25'), ('s', 'M19.25 16.75V11.5l2.25-.75'), ('dot', 18.25, 16.75, 1.25)]},
})

SQUARE = [(-2.4, -2.4), (2.4, -2.4), (2.4, 2.4), (-2.4, 2.4)]

STICKERS.update({
    # ---------- Support ----------
    'sticker-strong-arm': {'group': 'stickers', 'els': [
        *both(blob([(3, 20.75), (3, 15), (6.5, 12.25), (10, 9.25), (13.75, 11.75), (14, 7.5), (13, 4.5), (16, 2.75), (19.25, 4),
                    (19.75, 7.5), (20.75, 13), (20.75, 18), (17.5, 20.75), (10, 20.75)])),
        ('s', 'M8.5 15.25c1.75-1.25 3.75-1.25 5.5 0')]},
    'sticker-dove': {'group': 'stickers', 'els': [
        *both(blob([(3.5, 10), (5.5, 7.5), (8.5, 8.25), (11, 12), (15, 10.5), (20.5, 5.5), (19.25, 12), (21.25, 14.5), (16, 17),
                    (9, 17), (5.25, 13)])),
        ('s', 'M3.75 9.75L2 10.5'), ('dot', 6.25, 9.5, .7), ('s', 'M11 12.25c2 .5 4 .25 5.75-1'), ('s', 'M8 18.5c-1.5 1.5-3.5 2.25-5.5 2.25M5.5 20.25l-.75-1.5')]},
    'sticker-candle': {'group': 'stickers', 'els': [
        *both('M9 10.5h6v10H9z'), ('s', 'M12 10.5V9'), *both('M12 2.75c1.5 1.75 2.25 3 2.25 4a2.25 2.25 0 0 1-4.5 0c0-1 .75-2.25 2.25-4z'),
        ('s', 'M6 20.5h12'), ('s', 'M5.75 5.5l1.5.75M18.25 5.5l-1.5.75M5.5 9.75h1.5M18.5 9.75H17')]},
    'sticker-umbrella': {'group': 'stickers', 'els': [
        *both('M3 12a9 8 0 0 1 18 0c-1.5-1.2-3-1.2-4.5 0-1.5-1.2-3-1.2-4.5 0-1.5-1.2-3-1.2-4.5 0-1.5-1.2-3-1.2-4.5 0z'),
        ('s', 'M12 12v7a2 2 0 0 1-4 0'), ('s', 'M12 4V2.75')]},
    'sticker-holding-hands': {'group': 'stickers', 'els': [
        *person(5.5, 7.5, 2.5, 3), *person(18.5, 7.5, 2.5, 3), ('s', 'M8.5 13.5l3.5 2.5 3.5-2.5'), ('dot', 12, 16, 1.1)]},
    'sticker-anchor': {'group': 'stickers', 'els': [
        ('t', circle(12, 4.75, 2)), ('c', 12, 4.75, 2), ('s', 'M12 6.75V20.5'), ('s', 'M8.5 10h7'), ('s', 'M4.5 13.5a7.5 7 0 0 0 15 0'),
        ('s', 'M3 15l1.5-1.5L6 15M18 15l1.5-1.5L21 15')]},
    'sticker-ear': {'group': 'stickers', 'els': [
        ('t', 'M9 9a5 5 0 0 1 10 0c0 3-2.5 4-3.5 6s-1 4.5-3.5 4.5A3 3 0 0 1 9 16.5z'),
        ('s', 'M9 9a5 5 0 0 1 10 0c0 3-2.5 4-3.5 6s-1 4.5-3.5 4.5A3 3 0 0 1 9 16.5'), ('s', 'M12 9.5a2 2 0 0 1 4 0c0 1.25-1.5 1.75-1.5 3'),
        ('s', 'M4.5 6.75a7 7 0 0 0 0 7.5M6.75 8.5a3.75 3.75 0 0 0 0 4')]},

    # ---------- Food ----------
    'sticker-pineapple': {'group': 'stickers', 'els': [
        *both('M7 15a5 5.5 0 1 0 10 0a5 5.5 0 1 0-10 0z'), ('s', 'M9 12l6 6M15 12l-6 6'),
        ('s', 'M12 9.5L9.5 4.5M12 9.5l2.5-5M12 9.5V3.25')]},
    'sticker-mango': {'group': 'stickers', 'els': [
        *both(blob([(5, 13), (7, 7), (12, 5.25), (17, 6.5), (19.5, 11), (18, 17), (12, 20.75), (6.75, 19)])),
        ('s', 'M8.5 12.5a4 4 0 0 1 3-3.5'), ('s', 'M12.5 5.5c0-1 .3-1.9 1-2.5'), *both('M13.5 3c1.25-1.25 3.25-1.75 5.25-1.25-1 1.75-3 2.5-5.25 1.25z')]},
    'sticker-drumstick': {'group': 'stickers', 'els': [
        *both(blob([(13, 3.5), (19, 4), (20.75, 9.5), (17, 14), (11.5, 14.25), (9.25, 10.5), (10, 6)])),
        ('s', 'M11 13l-5 5.25'), ('c', 4.75, 18, 1.25), ('c', 6.5, 20, 1.25), ('s', 'M14 7.5c1.5-.5 3-.25 4 .75')]},
    'sticker-bread': {'group': 'stickers', 'els': [
        *both('M4 11.5a3.5 3.5 0 0 1 2.5-6h11a3.5 3.5 0 0 1 2.5 6V19a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 19z'),
        ('s', 'M8.5 13l2-2M11.5 15l3-3M15 16.5l2-2')]},
    'sticker-skewer': {'group': 'stickers', 'els': [
        ('s', 'M3 21L21 3'), *both(blob(place(SQUARE, 8, 16, 45))), *both(blob(place(SQUARE, 12, 12, 45))), *both(blob(place(SQUARE, 16, 8, 45)))]},
    'sticker-coconut': {'group': 'stickers', 'els': [
        ('t', circle(12, 14, 7)), ('c', 12, 14, 7), ('s', 'M5.5 11.5c4 1.5 9 1.5 13 0'), ('s', 'M14 10l2.75-7.25H19.5'),
        ('dot', 9, 16, .8), ('dot', 12, 17.5, .8), ('dot', 15, 16, .8)]},
    'sticker-ice-cream': {'group': 'stickers', 'els': [
        *both('M8 11.5h8l-4 9.5z'), ('t', 'M7 11.5a5 5 0 1 1 10 0z'), ('s', 'M7 11.5a5 5 0 1 1 10 0'), ('s', 'M6.5 11.5h11'),
        ('s', 'M9.5 14.5h5'), ('dot', 14, 5, 1.2)]},
    'sticker-fish': {'group': 'stickers', 'els': [
        *both('M3 12c2.5-4 6-5.5 9.5-5.5 3 0 5 1.5 6 3l2.5-2.5v10l-2.5-2.5c-1 1.5-3 3-6 3-3.5 0-7-1.5-9.5-5.5z'),
        ('dot', 7, 11, .9), ('s', 'M10 9c1 2 1 4 0 6')]},
    'sticker-juice': {'group': 'stickers', 'els': [
        *both('M6.5 6.5h11l-1.5 14h-8z'), ('s', 'M7 10.5h10'), ('s', 'M13 13.5l2.5-11h2.5'), ('dot', 10, 14.5, .8), ('dot', 11.5, 17.25, .8)]},

    # ---------- Faith and holidays ----------
    'sticker-crescent': {'group': 'stickers', 'els': [
        *both('M13 3.5a8.5 8.5 0 1 0 7 14 7 7 0 0 1-7-14z'), ('f', star(17.5, 8.5, 2.5))]},
    'sticker-lantern': {'group': 'stickers', 'els': [
        ('s', 'M12 2.25V4'), *both('M9 4h6l1.5 2.5h-9z'), *both('M7.5 6.5h9l-1 10h-7z'), *both('M8.5 16.5h7l-1.5 3h-4z'),
        ('s', 'M12 6.5v10'), ('s', 'M12 19.5v2')]},
    'sticker-christmas-tree': {'group': 'stickers', 'els': [
        *both('M12 4.5l4.5 5h-2l4 5h-2.5l3.5 5.5H4.5L8 14.5H5.5l4-5h-2z'), ('s', 'M12 20v1.5'), ('f', star(12, 3.25, 2))]},
    'sticker-diya': {'group': 'stickers', 'els': [
        *both('M3.5 14h17c-1 4-4.5 6.5-8.5 6.5S4.5 18 3.5 14z'), ('s', 'M20.5 14l1-1.5'),
        *both('M12 3.5c1.75 2 2.5 3.5 2.5 5a2.5 2.5 0 0 1-5 0c0-1.5.75-3 2.5-5z'), ('s', 'M12 11v3')]},
    'sticker-kinara': {'group': 'stickers', 'els': [
        *both('M4 14h16l-2 4.5H6z'), ('s', 'M12 18.5V21M8 21h8'),
        ('s', ''.join(f'M{4.75 + k * 2.417:.2f} 14V10.5' for k in range(7))),
        *[('dot', round(4.75 + k * 2.417, 2), 8.75, .8) for k in range(7)]]},
    'sticker-easter-egg': {'group': 'stickers', 'els': [
        *both('M12 3c3.5 0 6.5 5.5 6.5 10a6.5 6.5 0 0 1-13 0C5.5 8.5 8.5 3 12 3z'), ('s', 'M6 11.25l2-1.5 2 1.5 2-1.5 2 1.5 2-1.5 2 1.5'),
        ('dot', 9, 15.5, .8), ('dot', 12, 15.5, .8), ('dot', 15, 15.5, .8)]},
})


def rays(cx, cy, r1, r2, n=8, turn=0.0):
    return ('s', ''.join(f'M{cx + r1 * math.cos(a):.2f} {cy + r1 * math.sin(a):.2f}L{cx + r2 * math.cos(a):.2f} {cy + r2 * math.sin(a):.2f}'
                         for a in [turn + k * 2 * math.pi / n for k in range(n)]))


def ngon(cx, cy, r, n, turn=-math.pi / 2):
    return [(cx + r * math.cos(turn + k * 2 * math.pi / n), cy + r * math.sin(turn + k * 2 * math.pi / n)) for k in range(n)]


WAVES = lambda y: f'M2.5 {y}c1.5 1 3 1 4.5 0s3-1 4.5 0 3 1 4.5 0 3-1 4.5 0'
CLOUD = 'M7.5 {b}a4.5 4.5 0 0 1-.6-8.95 5.5 5.5 0 0 1 10.4 1.5A3.75 3.75 0 0 1 17 {b}z'
_pent = ngon(12, 12, 3.1, 5)

STICKERS.update({
    # ---------- Sport and play ----------
    'sticker-football': {'group': 'stickers', 'els': face(
        ('f', P(_pent)), ('s', ''.join(f'M{x:.2f} {y:.2f}L{12 + (x - 12) * 2.7:.2f} {12 + (y - 12) * 2.7:.2f}' for x, y in _pent)))},
    'sticker-basketball': {'group': 'stickers', 'els': face(
        ('s', 'M3.5 12h17M12 3.5v17'), ('s', 'M6 6a8.5 8.5 0 0 1 0 12M18 6a8.5 8.5 0 0 0 0 12'))},
    'sticker-running': {'group': 'stickers', 'els': [
        ('t', circle(15, 4.5, 2)), ('c', 15, 4.5, 2), ('s', 'M14 7.5l-2.25 6.25'), ('s', 'M8.5 10l3.25-2.5 3.5 1.25 2 3'),
        ('s', 'M11.75 13.75l3.5 3-1 4.25M11.75 13.75l-2.5 3.5H5.5'), ('s', 'M2.5 8.5h3M2 12h3')]},
    'sticker-bicycle': {'group': 'stickers', 'els': [
        ('t', circle(5.75, 16, 3.75)), ('c', 5.75, 16, 3.75), ('t', circle(18.25, 16, 3.75)), ('c', 18.25, 16, 3.75),
        ('s', 'M5.75 16L9.5 9h7.5l1.25 7M9.5 9l3 7H5.75M12.5 16L17 9'), ('s', 'M9.5 9L9 6.75M7.5 6.75h3M17 9l-.75-3h2.25')]},
    'sticker-music': {'group': 'stickers', 'els': [
        ('s', 'M9 17.5V6l10-2v11.5'), ('s', 'M9 9.25l10-2'), ('t', circle(7, 17.5, 2)), ('c', 7, 17.5, 2), ('t', circle(17, 15.5, 2)), ('c', 17, 15.5, 2)]},
    'sticker-guitar': {'group': 'stickers', 'els': [
        *both(blob([(3.5, 15.5), (5, 12), (8.5, 12), (10.5, 9.75), (13.5, 10.5), (14, 13.75), (12, 15.5), (12, 19), (9, 21), (5, 20.5)])),
        ('c', 8.5, 15.5, 1.5), ('s', 'M11.5 12.5l8.25-8.25'), ('s', 'M18.5 3.25l2.25 2.25M19.5 2.75l1.75 1.75'), ('s', 'M5.5 18l2-1.5')]},
    'sticker-game': {'group': 'stickers', 'els': [
        *both(blob([(4.5, 8.5), (19.5, 8.5), (21.75, 16.5), (19.5, 19.5), (16.5, 16.75), (7.5, 16.75), (4.5, 19.5), (2.25, 16.5)])),
        ('s', 'M7.75 11v3.5M6 12.75h3.5'), ('dot', 15.5, 11.75, 1), ('dot', 17.5, 14, 1)]},
    'sticker-dice': {'group': 'stickers', 'els': [
        *both('M7 4.5h10a2.5 2.5 0 0 1 2.5 2.5v10a2.5 2.5 0 0 1-2.5 2.5H7A2.5 2.5 0 0 1 4.5 17V7A2.5 2.5 0 0 1 7 4.5z'),
        *[('dot', x, y, 1.15) for x, y in [(8.5, 8.5), (15.5, 8.5), (12, 12), (8.5, 15.5), (15.5, 15.5)]]]},
    'sticker-kite': {'group': 'stickers', 'els': [
        *both('M14 2.5l6 7-6 8-6-8z'), ('s', 'M8 9.5h12M14 2.5v15'), ('s', 'M14 17.5c-1 1.5-3 1-4 2.5s-3 1-4.5 1.5'), ('s', 'M9 19l.75 1.75M5.75 20.5l.25 1.25')]},
    'sticker-swim': {'group': 'stickers', 'els': [
        ('t', circle(17, 7.5, 2)), ('c', 17, 7.5, 2), ('s', 'M4 9.5l5.5-2.5 4 4.5 4.5.5'), ('s', WAVES(14.5)), ('s', WAVES(19))]},

    # ---------- Travel ----------
    'sticker-passport': {'group': 'stickers', 'els': [
        *both('M6.5 3h11a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1h-11a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z'), ('c', 12, 10.5, 3.25),
        ('s', 'M8.75 10.5h6.5M12 7.25c1 1 1.5 2 1.5 3.25s-.5 2.25-1.5 3.25c-1-1-1.5-2-1.5-3.25s.5-2.25 1.5-3.25'), ('s', 'M9.5 17h5')]},
    'sticker-suitcase': {'group': 'stickers', 'els': [
        *both('M5.5 8h13A1.5 1.5 0 0 1 20 9.5v9a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5v-9A1.5 1.5 0 0 1 5.5 8z'),
        ('s', 'M9 8V5.5h6V8'), ('s', 'M8 8v12M16 8v12'), ('dot', 6.5, 21.5, .8), ('dot', 17.5, 21.5, .8)]},
    'sticker-map': {'group': 'stickers', 'els': [
        *both('M3 6l6-2.5 6 2.5 6-2.5v14.5l-6 2.5-6-2.5-6 2.5z'), ('s', 'M9 3.5V18M15 6v14.5'), ('s', 'M16.75 10.25l2 2M18.75 10.25l-2 2')]},
    'sticker-train': {'group': 'stickers', 'els': [
        *both('M7 3.5h10a2.5 2.5 0 0 1 2.5 2.5v9.5a2 2 0 0 1-2 2h-11a2 2 0 0 1-2-2V6A2.5 2.5 0 0 1 7 3.5z'), ('s', 'M4.5 11.5h15M12 3.5v8'),
        ('dot', 8, 14.5, 1), ('dot', 16, 14.5, 1), ('s', 'M7.5 17.5l-2.5 3.5M16.5 17.5l2.5 3.5M6.5 19.5h11')]},
    'sticker-bus': {'group': 'stickers', 'els': [
        *both('M5.5 3.5h13A1.5 1.5 0 0 1 20 5v12.5H4V5a1.5 1.5 0 0 1 1.5-1.5z'), ('s', 'M4 7h16M4 12h16'),
        ('s', 'M6.5 17.5V20H9v-2.5M15 17.5V20h2.5v-2.5'), ('dot', 7, 14.75, 1), ('dot', 17, 14.75, 1)]},
    'sticker-boat': {'group': 'stickers', 'els': [
        *both('M3 14h18l-2.5 4h-13z'), ('s', 'M12 3v11'), *both('M12 4l6 8.5h-6z'), ('s', WAVES(20.5))]},
    'sticker-compass': {'group': 'stickers', 'els': face(
        ('f', 'M15.75 8.25l-2.5 5-5 2.5 2.5-5z'), ('s', 'M12 3.5v1.75M12 18.75v1.75M3.5 12h1.75M18.75 12h1.75'))},

    # ---------- Nature ----------
    'sticker-sun': {'group': 'stickers', 'els': [('t', circle(12, 12, 4)), ('c', 12, 12, 4), rays(12, 12, 6.5, 9)]},
    'sticker-cloud': {'group': 'stickers', 'els': [*both(CLOUD.format(b=17.5))]},
    'sticker-storm': {'group': 'stickers', 'els': [
        *both(CLOUD.format(b=13.5)), ('f', 'M12.75 13.5l-3 4.5h3l-2 4.5 5.5-6h-3l1.75-3z')]},
    'sticker-snowflake': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 2)), rays(12, 12, 0, 9, 6),
        ('s', ''.join(f'M{12 + 7 * math.cos(a) + 1.9 * math.cos(a + 2.55):.2f} {12 + 7 * math.sin(a) + 1.9 * math.sin(a + 2.55):.2f}'
                      f'L{12 + 7 * math.cos(a):.2f} {12 + 7 * math.sin(a):.2f}'
                      f'L{12 + 7 * math.cos(a) + 1.9 * math.cos(a - 2.55):.2f} {12 + 7 * math.sin(a) + 1.9 * math.sin(a - 2.55):.2f}'
                      for a in [-math.pi / 2 + k * math.pi / 3 for k in range(6)]))]},
    'sticker-flower': {'group': 'stickers', 'els': [
        *[e for x, y in ngon(12, 8.5, 3.25, 5) for e in (('t', circle(round(x, 2), round(y, 2), 2.25)), ('c', round(x, 2), round(y, 2), 2.25))],
        ('dot', 12, 8.5, 1.5), ('s', 'M12 13.5V21'), *both('M12 17.5c-2-2-4.5-2-6-1 1.5 2 4 2.5 6 1z')]},
    'sticker-leaf': {'group': 'stickers', 'els': [
        *both('M4.5 19.5C4.5 10 10 4.5 20 4c0 9.5-5.5 15-15.5 15.5z'), ('s', 'M4.5 19.5L15 9M9 15.25h3.75M12 12.25V8.5')]},
    'sticker-bird': {'group': 'stickers', 'els': [
        *both(blob([(3.5, 13), (7, 9), (11, 9.5), (13, 7), (16, 6.25), (17.75, 7.75), (21, 8.5), (17.75, 10), (16.75, 14), (12, 17.5), (7, 17)])),
        ('dot', 15.75, 8.25, .7), ('s', 'M8.5 12.5c2 1.5 4.5 1.5 6.5-.5'), ('s', 'M10 17.5l-1 3M13 17l.5 3.5')]},
    'sticker-butterfly': {'group': 'stickers', 'els': [
        *both(blob([(11.5, 10.5), (9.5, 4.5), (4, 3.5), (3, 9), (7, 12)])), *both(blob([(12.5, 10.5), (14.5, 4.5), (20, 3.5), (21, 9), (17, 12)])),
        *both(blob([(11.5, 12.5), (7, 12.5), (4.5, 17.5), (8.5, 20.5), (11.5, 16.5)])), *both(blob([(12.5, 12.5), (17, 12.5), (19.5, 17.5), (15.5, 20.5), (12.5, 16.5)])),
        ('s', 'M12 7.5v11'), ('s', 'M12 7.5l-1.5-3.5M12 7.5l1.5-3.5')]},
    'sticker-cat': {'group': 'stickers', 'els': [
        *both('M5 9V3.5L9 7h6l4-3.5V9c1 1.5 1.5 3 1.5 4.5 0 4-3.8 7-8.5 7s-8.5-3-8.5-7C3.5 12 4 10.5 5 9z'),
        ('dot', 9, 12, 1), ('dot', 15, 12, 1), ('f', 'M11 14.5h2l-1 1.25z'), ('s', 'M2 14l4 .5M2 17l4-.75M22 14l-4 .5M22 17l-4-.75')]},
    'sticker-dog': {'group': 'stickers', 'els': [
        *both('M7.5 5.5h9a3 3 0 0 1 3 3V13a7.5 7.5 0 0 1-15 0V8.5a3 3 0 0 1 3-3z'),
        *both('M7 5.75C4.5 5.75 2.5 7.5 2.5 10.5c0 2 .75 3.5 2 4L6.75 9z'), *both('M17 5.75c2.5 0 4.5 1.75 4.5 4.75 0 2-.75 3.5-2 4L17.25 9z'),
        ('dot', 9.5, 11.5, 1), ('dot', 14.5, 11.5, 1), ('f', 'M10.5 14.25h3a1.5 1.25 0 0 1-3 0z'), ('s', 'M12 15.5v1.5')]},
})

PENCIL = [(0, 9.5), (-2.5, 5), (-2.5, -8), (2.5, -8), (2.5, 5)]
LAUGH_EYES = ('s', 'M8 8.75l2 1.25-2 1.25M16 8.75l-2 1.25 2 1.25')
SMALL_FACE = circle(12, 13.5, 7.5)

STICKERS.update({
    # ---------- More feelings ----------
    'sticker-confused': {'group': 'stickers', 'els': face(
        ('dot', 9, 10.25, 1.1), ('dot', 15, 9.5, 1.1), ('s', 'M13.5 6.75l3 .75'), ('s', 'M8.5 15.75c1-.75 2-.75 3 0s2 .75 3.5 0'))},
    'sticker-bored': {'group': 'stickers', 'els': face(
        ('s', 'M7.5 9.5h3M13.5 9.5h3'), ('dot', 9, 10.9, .9), ('dot', 15, 10.9, .9), ('s', 'M9.5 15.5h5'))},
    'sticker-determined': {'group': 'stickers', 'els': face(
        ('s', 'M7.5 8l3 1.25M16.5 8l-3 1.25'), ('dot', 9.25, 11.25, 1), ('dot', 14.75, 11.25, 1), ('s', 'M9 15.5h6'))},
    'sticker-relieved': {'group': 'stickers', 'els': face(CLOSED, SMILE, drop(17, 5.25, 2.2))},
    'sticker-embarrassed': {'group': 'stickers', 'els': face(
        *EYES, ('s', 'M10 15.5c.7-.5 1.3-.5 2 0s1.3.5 2 0'), ('s', 'M5.75 13h2.5M15.75 13h2.5'))},
    'sticker-crying': {'group': 'stickers', 'els': face(
        ('s', 'M7.75 10.5a1.6 1.6 0 0 1 3 0M13.25 10.5a1.6 1.6 0 0 1 3 0'), *both('M9.25 17.25a2.75 2.75 0 0 1 5.5 0z'),
        drop(8.25, 12, 3), drop(15.75, 12, 3))},
    'sticker-hungry': {'group': 'stickers', 'els': face(*EYES, SMILE, *both('M14.75 14.9c.4 1.6 1.9 2.3 2.9 1.2'))},
    'sticker-kiss': {'group': 'stickers', 'els': face(
        ('dot', 9, 10, 1.1), ('s', 'M13.5 10.25h3'), ('s', 'M11.25 13.25c1.25-.5 2 .25 1 1 1 .75.25 1.5-1 1'))},
    'sticker-mind-blown': {'group': 'stickers', 'els': [
        ('t', SMALL_FACE), ('s', SMALL_FACE), ('dot', 9.25, 12.25, 1.1), ('dot', 14.75, 12.25, 1.1), ('c', 12, 16.5, 1.75),
        ('s', 'M12 1.5v2.5M7.25 2.75l1.25 2M16.75 2.75l-1.25 2M4 5.5l2 1.25M20 5.5l-2 1.25')]},
    'sticker-sweat-smile': {'group': 'stickers', 'els': face(
        LAUGH_EYES, ('t', 'M8 13.5h8a4 4 0 0 1-8 0z'), ('s', 'M8 13.5h8a4 4 0 0 1-8 0z'), drop(17, 4.75, 2.4))},

    # ---------- More greetings ----------
    'sticker-good-afternoon': {'group': 'stickers', 'els': [
        ('t', circle(15, 7.5, 3)), ('c', 15, 7.5, 3), rays(15, 7.5, 4.75, 6.5), *both('M2.5 20.5c2.5-4 6-5.5 9.5-5.5s7 1.5 9.5 5.5z')]},
    'sticker-congrats': {'group': 'stickers', 'els': [
        ('s', 'M2.5 4.5c6 3 13 3 19 0'), *both('M4.5 5.6l3 1.1-2.25 3.75z'), *both('M10.5 7.1h3L12 11.25z'), *both('M16.5 6.7l3-1.1-.75 4.85z'),
        ('dot', 6, 15, .9), ('dot', 12, 17.5, .9), ('dot', 18, 14.5, .9), ('s', 'M8.5 19.5l1-1.5M15 20l-.75-1.75M3.5 19.5l1.5-.5M20.5 19l-1.5-.25')]},
    'sticker-good-luck': {'group': 'stickers', 'els': [
        *[e for x, y in [(9.25, 7.25), (14.75, 7.25), (9.25, 12.75), (14.75, 12.75)] for e in (('t', circle(x, y, 2.75)), ('c', x, y, 2.75))],
        ('s', 'M12 10c0 4 1 7.5 3.5 11')]},
    'sticker-well-done': {'group': 'stickers', 'els': [
        ('t', circle(11, 13, 7.5)), ('c', 11, 13, 7.5), ('s', 'M7.5 13.25l2.5 2.5 5-5.5'), ('s', 'M19.5 2.5v3.5M17.75 4.25h3.5'), ('dot', 21, 9, .8)]},
    'sticker-cheer-up': {'group': 'stickers', 'els': [
        ('t', circle(15.5, 8, 3)), ('c', 15.5, 8, 3),
        ('s', ''.join(f'M{15.5 + 4.75 * math.cos(a):.2f} {8 + 4.75 * math.sin(a):.2f}L{15.5 + 6.5 * math.cos(a):.2f} {8 + 6.5 * math.sin(a):.2f}'
                      for a in [-math.pi * k / 4 for k in range(0, 5)])),
        *both('M6.5 20a3.75 3.75 0 0 1-.5-7.45 4.75 4.75 0 0 1 9 1.25A3.25 3.25 0 0 1 14.75 20z')]},

    # ---------- Work and study ----------
    'sticker-pencil': {'group': 'stickers', 'els': [
        *both(P(place(PENCIL, 12.5, 11.5, 45))), ('s', P(place([(-2.5, 5), (2.5, 5)], 12.5, 11.5, 45), False)),
        ('s', P(place([(-2.5, -5.25), (2.5, -5.25)], 12.5, 11.5, 45), False))]},
    'sticker-laptop': {'group': 'stickers', 'els': [
        *both('M5 4.5h14a1 1 0 0 1 1 1V15H4V5.5a1 1 0 0 1 1-1z'), *both('M2 15h20l-1.5 3.5h-17z'), ('s', 'M10.5 16.75h3')]},
    'sticker-backpack': {'group': 'stickers', 'els': [
        *both('M6 9.5a6 6 0 0 1 12 0v10a1.5 1.5 0 0 1-1.5 1.5h-9A1.5 1.5 0 0 1 6 19.5z'), ('s', 'M9.5 4.25V3h5v1.25'),
        ('s', 'M8.5 13.5h7v4.5h-7z'), ('s', 'M10.5 15.25h3')]},
    'sticker-calendar': {'group': 'stickers', 'els': [
        *both('M5 5h14a1 1 0 0 1 1 1v13.5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V6a1 1 0 0 1 1-1z'), ('s', 'M4 9.5h16'), ('s', 'M8 3v4M16 3v4'),
        ('c', 15.5, 15.25, 2), ('dot', 8, 13, .9), ('dot', 11.5, 13, .9), ('dot', 8, 16.5, .9)]},
    'sticker-hourglass': {'group': 'stickers', 'els': [
        ('s', 'M6 3h12M6 21h12'), ('s', 'M7.5 3c0 4 4.5 6 4.5 9s-4.5 5-4.5 9M16.5 3c0 4-4.5 6-4.5 9s4.5 5 4.5 9'),
        ('t', 'M8.5 20.5c.5-2.25 2.25-3.5 3.5-4 1.25.5 3 1.75 3.5 4z'), ('t', 'M9.5 7.5h5c-.75 1.25-2 2-2.5 2.5-.5-.5-1.75-1.25-2.5-2.5z')]},
    'sticker-checklist': {'group': 'stickers', 'els': [
        *both('M6 4.5h12a1 1 0 0 1 1 1v15a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1v-15a1 1 0 0 1 1-1z'), ('s', 'M9 3h6v3H9z'),
        ('s', 'M8 10.75l1.25 1.25 2.25-2.5M8 15.75l1.25 1.25 2.25-2.5'), ('s', 'M13.5 11h3M13.5 16h3')]},
    'sticker-headphones': {'group': 'stickers', 'els': [
        ('s', 'M4 15v-3a8 8 0 0 1 16 0v3'), *both('M4 14h3v6.5H5.5A1.5 1.5 0 0 1 4 19z'), *both('M20 14h-3v6.5h1.5A1.5 1.5 0 0 0 20 19z')]},
    'sticker-briefcase': {'group': 'stickers', 'els': [
        *both('M4.5 7.5h15A1.5 1.5 0 0 1 21 9v10a1.5 1.5 0 0 1-1.5 1.5h-15A1.5 1.5 0 0 1 3 19V9a1.5 1.5 0 0 1 1.5-1.5z'),
        ('s', 'M9 7.5V5h6v2.5'), ('s', 'M3 13h7.5M13.5 13H21'), ('s', 'M10.5 11.75h3v2.5h-3z')]},
    'sticker-mail': {'group': 'stickers', 'els': [
        *both('M4.5 5.5h15a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1h-15a1 1 0 0 1-1-1v-11a1 1 0 0 1 1-1z'), ('s', 'M3.75 6.25L12 12.75l8.25-6.5')]},
    'sticker-rocket': {'group': 'stickers', 'els': [
        *both('M12 2.5c3 2.5 4.5 6 4.5 10v4h-9v-4c0-4 1.5-7.5 4.5-10z'), ('c', 12, 10, 1.75),
        ('s', 'M7.5 12.5l-3 3v3l3-1.5M16.5 12.5l3 3v3l-3-1.5'), ('f', 'M10 18h4c0 2-1 3.5-2 4-1-.5-2-2-2-4z')]},
})


# ---------- More families (owner, 2026-12-17: "Build all emojies families, sticker families, GIF families all in full
# anything personalized for YuhShi and general goes in too"). YuhShi moments, animals, weather, sport, music, study,
# seasons and holidays, and quick answers. Same style, same rules (no hearts, likes, crowns, trophies, flames, medals).
CHECK = 'M7.5 12.25l3 3 6-6.5'
GLOBE = [('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M3.5 12h17'), ('s', 'M12 3.5c2.5 2.5 3.5 5.5 3.5 8.5s-1 6-3.5 8.5c-2.5-2.5-3.5-5.5-3.5-8.5s1-6 3.5-8.5z')]

STICKERS.update({
    # ---------- YuhShi moments ----------
    'sticker-passport-stamp': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('c', 12, 12, 6), ('f', star(12, 12, 3, 0.5)),
        ('dot', 12, 4.75, 0.6), ('dot', 12, 19.25, 0.6), ('dot', 4.75, 12, 0.6), ('dot', 19.25, 12, 0.6)]},
    'sticker-keep-up': {'group': 'stickers', 'els': [
        *person(8, 7, 2.25, 3.75), ('s', 'M14 8.5h6M17 5.5l3 3-3 3'), ('s', 'M14 15.5h4.5')]},
    'sticker-yuhhop': {'group': 'stickers', 'els': [
        ('t', circle(6.5, 12, 3.5)), ('c', 6.5, 12, 3.5), ('t', circle(17.5, 12, 3.5)), ('c', 17.5, 12, 3.5),
        ('s', 'M10.5 9.5c1-1.25 2-1.25 3 0M10.5 14.5c1 1.25 2 1.25 3 0'), ('s', 'M5 4.5c1-1 2-1 3 0M16 19.5c1 1 2 1 3 0')]},
    'sticker-new-friend': {'group': 'stickers', 'els': [
        *both('M3.5 5h10v7h-6l-3 2.5V12h-1z'), *both('M20.5 10h-6v7h5l2.5 2.5V17h-1.5z'), ('dot', 7, 8.5, 0.8), ('dot', 10, 8.5, 0.8), ('dot', 17.5, 13.5, 0.8)]},
    'sticker-world-hello': {'group': 'stickers', 'els': [*GLOBE, ('s', 'M19.5 3a4 4 0 0 1 1.5 2.5M17.5 1.75a6.5 6.5 0 0 1 1 .5')]},
    'sticker-fusion-spark': {'group': 'stickers', 'els': [
        *both('M12 2.5c.75 4.75 2.75 6.75 7.5 7.5-4.75.75-6.75 2.75-7.5 7.5-.75-4.75-2.75-6.75-7.5-7.5 4.75-.75 6.75-2.75 7.5-7.5z'),
        ('f', star(18.5, 18.5, 2, 0.5, 4)), ('dot', 5, 18.5, 1)]},
    'sticker-yuhshi-day': {'group': 'stickers', 'els': [
        *both('M4.5 6h15v14h-15z'), ('s', 'M4.5 10h15M8 4v4M16 4v4'), ('c', 12, 15, 2.25), rays(12, 15, 3.25, 4.25, 8)]},
    'sticker-language-swap': {'group': 'stickers', 'els': [
        *both('M3 5h9v7H3z'), *both('M12 12h9v7h-9z'), ('s', 'M5.5 10l2-3.5 2 3.5M6.25 9h2.5'), ('s', 'M14.5 14h4M16.5 14v3.5'),
        ('s', 'M15 5h3a2 2 0 0 1 2 2v2M18.5 7.75L20 9.5l1.5-1.75')]},
    'sticker-boarding-pass': {'group': 'stickers', 'els': [
        *both('M3 7h18v10H3z'), ('s', 'M15.5 7v10'), ('s', 'M5.5 13l3.5-3 2.5 1-4.5 3.25z'), ('s', 'M17.5 10h2M17.5 13h2')]},
    'sticker-culture-share': {'group': 'stickers', 'els': [
        *both('M8.5 6.5h7v6h-7z'), ('s', 'M8.5 9h7M12 6.5v6'), ('s', 'M2.5 16l4.5-1.5h3.5l3 1.5M21.5 16L17 14.5h-3.5'), ('s', 'M2.5 19.5l5 .5 4.5-1.5 4.5 1.5 5-.5')]},
    'sticker-orbit': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 4.5)), ('c', 12, 12, 4.5), ('s', 'M3 15c-1.5-3 4-6.5 9-7.5s10.5-1 9 2.5-6.5 5.5-11 6.5-5.5.5-7-1.5z'), ('dot', 19.5, 7, 1.1)]},

    # ---------- Animals ----------
    'sticker-lion': {'group': 'stickers', 'els': [
        *both(blob(ngon(12, 12, 9.25, 12))), ('t', circle(12, 12.5, 5.5)), ('c', 12, 12.5, 5.5), ('dot', 10, 11.5, 0.9), ('dot', 14, 11.5, 0.9),
        ('s', 'M11 14.5h2l-1 1.25zM12 15.75v1')]},
    'sticker-elephant': {'group': 'stickers', 'els': [
        *both('M3.5 14.5c0-4 3-7 7.5-7h3.5a5.5 5.5 0 0 1 5.5 5.5v3c0 1.5-.75 2.5-1.5 3V20.5h-2.5v-2h-6v2H7.5v-2.25c-2.25-.75-4-2-4-3.75z'),
        *both('M12.5 8.5a3.5 4 0 0 1 0 7'), ('s', 'M19.5 12.5c1.5 1 1.5 4 .5 5.5-.5.75-1.5.75-1.5 0'), ('dot', 17, 11, 0.85)]},
    'sticker-giraffe': {'group': 'stickers', 'els': [
        *both('M7 21v-6.5a3 3 0 0 1 3-3h1.5V6l1.5-2.5h3l1.5 2-2.5 1.5-1 .5v8.5a3 3 0 0 1-1 2.25V21'), ('s', 'M13.5 3.5V2M15.5 3.5V2'), ('dot', 15, 5, 0.8),
        ('dot', 13.25, 10, 0.85), ('dot', 10.5, 14.5, 0.85), ('dot', 13.5, 16, 0.85), ('s', 'M7 21h2.5M12 21h2.5')]},
    'sticker-turtle': {'group': 'stickers', 'els': [
        *both('M4.5 15a7.5 6 0 0 1 15 0z'), ('s', 'M8 15v-3.5l4-2.5 4 2.5V15'), ('s', 'M19.5 13.5h1.5a1.5 1.5 0 0 1 0 3h-1.5'),
        ('s', 'M6 15v3M10 15v3M14 15v3M18 15v3')]},
    'sticker-rabbit': {'group': 'stickers', 'els': [
        *both('M9.5 10.5C8.5 6 8.5 3 10 3s1.75 3.5 1.75 7M14.5 10.5C15.5 6 15.5 3 14 3s-1.75 3.5-1.75 7'), ('t', circle(12, 15, 5.5)), ('c', 12, 15, 5.5),
        ('dot', 10, 14.25, 0.85), ('dot', 14, 14.25, 0.85), ('s', 'M11 16.75h2')]},
    'sticker-bee': {'group': 'stickers', 'els': [
        *both('M6.5 14a5.5 4 0 1 0 11 0a5.5 4 0 1 0-11 0z'), ('s', 'M10 10.25v7.5M13.5 10.25v7.5'), ('t', 'M9 10.5c-2-4 1-6.5 3-4.5M15 10.5c2-4-1-6.5-3-4.5'),
        ('s', 'M9 10.5c-2-4 1-6.5 3-4.5M15 10.5c2-4-1-6.5-3-4.5'), ('s', 'M17.5 14h2.5'), ('dot', 7.75, 13.25, 0.8)]},
    'sticker-owl': {'group': 'stickers', 'els': [
        *both('M5.5 9l1.5-4.5L10 7h4l3-2.5L18.5 9v6a6.5 6.5 0 0 1-13 0z'), ('c', 9.5, 11, 2), ('c', 14.5, 11, 2), ('dot', 9.5, 11, 0.8), ('dot', 14.5, 11, 0.8),
        ('s', 'M11.25 14l.75 1 .75-1')]},
    'sticker-monkey': {'group': 'stickers', 'els': [
        ('t', circle(4.5, 11, 2.25)), ('c', 4.5, 11, 2.25), ('t', circle(19.5, 11, 2.25)), ('c', 19.5, 11, 2.25), *both(blob([(6.5, 5), (17.5, 5), (18.5, 15), (12, 20.5), (5.5, 15)])),
        ('dot', 9.75, 10.5, 0.85), ('dot', 14.25, 10.5, 0.85), ('s', 'M9 15a3.5 3.5 0 0 0 6 0')]},
    'sticker-parrot': {'group': 'stickers', 'els': [
        *both('M9 20.5c-2-3-2-8 1-11.5 1.5-1.75 1.5-4.5 4.5-5.5 2.5-.5 4 1 4 3l-2.5 1.5c-.5 4-2 7-2 12.5z'), ('s', 'M18.5 6.5c.5 1.5-.5 2.5-2 2'),
        ('dot', 15.5, 5.75, 0.85), ('s', 'M9.5 21.5L7 22M13.5 20.5V22')]},
    'sticker-penguin': {'group': 'stickers', 'els': [
        *both('M12 3c3.5 0 5 3 5 7v6c0 3-2 5-5 5s-5-2-5-5v-6c0-4 1.5-7 5-7z'), ('s', 'M9.5 10.5c-.5 3-.5 6 .5 8.5M14.5 10.5c.5 3 .5 6-.5 8.5'),
        ('dot', 10.5, 7.5, 0.8), ('dot', 13.5, 7.5, 0.8), ('s', 'M11.25 9.25h1.5l-.75 1z'), ('s', 'M9 21h2M13 21h2')]},
    'sticker-frog': {'group': 'stickers', 'els': [
        ('t', circle(8, 7.5, 2.5)), ('c', 8, 7.5, 2.5), ('t', circle(16, 7.5, 2.5)), ('c', 16, 7.5, 2.5), ('dot', 8, 7.5, 0.9), ('dot', 16, 7.5, 0.9),
        *both('M4 15c0-4 3.5-6 8-6s8 2 8 6-3.5 5.5-8 5.5S4 19 4 15z'), ('s', 'M8 15.5a4.5 3 0 0 0 8 0')]},

    # ---------- Weather ----------
    'sticker-windy': {'group': 'stickers', 'els': [
        ('t', circle(14, 6.5, 2.5)), ('t', circle(15.5, 15.5, 2.5)), ('s', 'M3 9h11a2.5 2.5 0 1 0-2.5-2.5'), ('s', 'M3 13h15a2.5 2.5 0 1 1-2.5 2.5'), ('s', 'M3 17h7')]},
    'sticker-hot': {'group': 'stickers', 'els': [
        *both('M10 4.5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z'), ('f', circle(12, 17, 2.25)), ('s', 'M12 15V7'), ('s', 'M17.5 5h3M17.5 8.5h2.5M17.5 12h3')]},
    'sticker-cold': {'group': 'stickers', 'els': [
        *both('M10 4.5a2 2 0 0 1 4 0v9.5a4 4 0 1 1-4 0z'), ('f', circle(12, 17, 2.25)), ('s', 'M12 15v-1.5'), ('s', 'M18.5 4v6M15.75 5.5l5.5 3M15.75 8.5l5.5-3')]},
    'sticker-sun-cloud': {'group': 'stickers', 'els': [
        ('t', circle(9, 8.5, 3.5)), ('c', 9, 8.5, 3.5), rays(9, 8.5, 5, 6.5, 6, -math.pi / 2), *both(CLOUD.format(b=20).replace('M7.5 20', 'M8.5 20'))]},
    'sticker-foggy': {'group': 'stickers', 'els': [*both(CLOUD.format(b=13)), ('s', 'M4 16h16M6 19h12M8 22h8')]},
    'sticker-moon-stars': {'group': 'stickers', 'els': [
        *both('M14 3.5A8.5 8.5 0 1 0 20.5 15 7 7 0 0 1 14 3.5z'), ('f', star(19, 5, 2, 0.5, 4)), ('f', star(21, 10.5, 1.25, 0.5, 4))]},

    # ---------- Sport ----------
    'sticker-tennis': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M5.5 6.5c3 3 3 8 0 11M18.5 6.5c-3 3-3 8 0 11')]},
    'sticker-volleyball': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M12 3.5v8.5l7.5 4M12 12l-7.5 4M8 4.5c2 3 6 5 12 4.5M4 9.5c3 1 5 5 5 10')]},
    'sticker-boxing': {'group': 'stickers', 'els': [
        *both('M7 9a5 5 0 0 1 5-5h1.5a5 5 0 0 1 5 5v3.5a4 4 0 0 1-2.5 3.75V17H9v-.75A4 4 0 0 1 6.5 12.5V11z'), ('s', 'M9 17h7v3.5H9z'), ('s', 'M10 10.5h5')]},
    'sticker-yoga': {'group': 'stickers', 'els': [
        ('t', circle(12, 4.75, 2)), ('c', 12, 4.75, 2), ('s', 'M12 7.5v6.5'), ('s', 'M5 8.5l7 2.5 7-2.5'), ('s', 'M5 19.5l7-5.5 7 5.5'), ('s', 'M3.5 20.5h17')]},
    'sticker-whistle': {'group': 'stickers', 'els': [
        *both('M4 11h10.5l3.5-2.5h2.5v4l-4 1.5v1A5 5 0 1 1 4 11z'), ('c', 9, 15, 1.5), ('s', 'M7 7.5V5M10.5 7.5l1-2')]},
    'sticker-skateboard': {'group': 'stickers', 'els': [
        *both('M3 12h18a1.5 1.5 0 0 1 0 1.5l-1 .5H4l-1-.5a1.5 1.5 0 0 1 0-1.5z'), ('c', 7, 17, 1.75), ('c', 17, 17, 1.75), ('s', 'M7 14v1.25M17 14v1.25')]},
    'sticker-weights': {'group': 'stickers', 'els': [
        ('s', 'M7 12h10'), *both('M4 7.5h3v9H4z'), *both('M17 7.5h3v9h-3z'), ('s', 'M2 10v4M22 10v4')]},
    'sticker-table-tennis': {'group': 'stickers', 'els': [
        *both(circle(10, 10, 6)), ('s', 'M14.25 14.25l4.25 4.25'), ('s', 'M17 17l-1.5 1.5 3 3 1.5-1.5z'), ('t', circle(19, 6, 1.75)), ('c', 19, 6, 1.75)]},

    # ---------- Music ----------
    'sticker-microphone': {'group': 'stickers', 'els': [
        *both('M9 6a3 3 0 0 1 6 0v5a3 3 0 0 1-6 0z'), ('s', 'M6 11a6 6 0 0 0 12 0M12 17v3.5M8.5 20.5h7')]},
    'sticker-piano': {'group': 'stickers', 'els': [
        *both('M3 6h18v12H3z'), ('s', 'M7.5 12v6M12 12v6M16.5 12v6'), ('f', 'M6.5 6h2v6h-2zM11 6h2v6h-2zM15.5 6h2v6h-2z')]},
    'sticker-speaker': {'group': 'stickers', 'els': [
        *both('M6 3h12v18H6z'), ('c', 12, 15, 3), ('dot', 12, 15, 1), ('c', 12, 7.5, 1.5)]},
    'sticker-vinyl': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('c', 12, 12, 3), ('dot', 12, 12, 0.9), ('s', 'M6.5 9a6 6 0 0 1 2.5-2.75M17.5 15a6 6 0 0 1-2.5 2.75')]},
    'sticker-radio': {'group': 'stickers', 'els': [
        *both('M3.5 9h17v11h-17z'), ('s', 'M6.5 9l11-5'), ('c', 8.5, 14.5, 2.75), ('s', 'M14 12.5h4M14 15h4M14 17.5h2.5')]},
    'sticker-notes': {'group': 'stickers', 'els': [
        ('s', 'M9 17V6l10-2v11'), ('t', circle(6.75, 17, 2.25)), ('c', 6.75, 17, 2.25), ('t', circle(16.75, 15, 2.25)), ('c', 16.75, 15, 2.25), ('s', 'M9 9l10-2')]},
    'sticker-trumpet': {'group': 'stickers', 'els': [
        ('s', 'M3 12h11'), *both('M14 12l5-4.5v9z'), ('s', 'M6 12V9M8.5 12V9M11 12V9'), ('s', 'M4.5 12v3.5h8V12')]},

    # ---------- Study ----------
    'sticker-calculator': {'group': 'stickers', 'els': [
        *both('M6 3h12v18H6z'), ('s', 'M8.5 5.5h7v3.5h-7z'), ('dot', 9, 12.5, 0.9), ('dot', 12, 12.5, 0.9), ('dot', 15, 12.5, 0.9), ('dot', 9, 15.5, 0.9), ('dot', 12, 15.5, 0.9),
        ('dot', 9, 18.5, 0.9), ('dot', 12, 18.5, 0.9), ('s', 'M15 15v4')]},
    'sticker-desk-globe': {'group': 'stickers', 'els': [
        ('t', circle(11, 10, 6)), ('c', 11, 10, 6), ('s', 'M5 10h12M11 4c1.75 1.75 2.5 3.75 2.5 6s-.75 4.25-2.5 6'), ('s', 'M17.5 4.5a8 8 0 0 1-2 12.5'), ('s', 'M11 17v3M7.5 20.5h7')]},
    'sticker-exam': {'group': 'stickers', 'els': [
        *both('M5.5 3h10l3 3v15h-13z'), ('s', 'M15.5 3v3h3'), ('s', 'M8 11l1.25 1.25L11.5 10M8 16l1.25 1.25L11.5 15'), ('s', 'M13 11.5h3M13 16.5h3')]},
    'sticker-microscope': {'group': 'stickers', 'els': [
        *both('M9 3.5l3-1.5 3.5 6.5-3 1.5z'), ('s', 'M12 9.5l1.25 2.5'), ('s', 'M14 7.5a5.5 5.5 0 0 1 1 9.5'), ('s', 'M5 21h14M8 18h8'), ('s', 'M9 21v-3')]},
    'sticker-notebook': {'group': 'stickers', 'els': [
        *both('M6 3h12v18H6z'), ('s', 'M4 7h3M4 12h3M4 17h3'), ('s', 'M10 8h5M10 11.5h5M10 15h3')]},
    'sticker-ruler': {'group': 'stickers', 'els': [
        *both(P(place([(-9, -3), (9, -3), (9, 3), (-9, 3)], 12, 12, -45))),
        ('s', ''.join(f'M{x:.2f} {y:.2f}L{x + 1.6:.2f} {y + 1.6:.2f}' for x, y in place([(-6, -3), (-3, -3), (0, -3), (3, -3), (6, -3)], 12, 12, -45)))]},

    # ---------- Seasons and holidays ----------
    'sticker-sky-lights': {'group': 'stickers', 'els': [
        ('t', circle(9, 9, 5.5)), ('t', circle(17.5, 15.5, 4)), rays(9, 9, 2, 5.5, 8), ('dot', 9, 9, 1), rays(17.5, 15.5, 1.5, 4, 8, 0.4), ('dot', 17.5, 15.5, 0.8), ('s', 'M6 21l2.5-6')]},
    'sticker-snowman': {'group': 'stickers', 'els': [
        ('t', circle(12, 7, 3.5)), ('c', 12, 7, 3.5), ('t', circle(12, 16, 5)), ('c', 12, 16, 5), ('dot', 10.75, 6.25, 0.8), ('dot', 13.25, 6.25, 0.8),
        ('s', 'M12 7.75l2 .75-2 .25'), ('dot', 12, 14.5, 0.8), ('dot', 12, 17.5, 0.8), ('s', 'M7 12.5l-3.5-2M17 12.5l3.5-2')]},
    'sticker-pumpkin': {'group': 'stickers', 'els': [
        *both('M12 7.5c-5 0-8.5 2.5-8.5 6.5s3.5 6.5 8.5 6.5 8.5-2.5 8.5-6.5-3.5-6.5-8.5-6.5z'), ('s', 'M12 7.5c-2.5 2-2.5 11 0 13M12 7.5c2.5 2 2.5 11 0 13'), ('s', 'M12 7.5c0-2 .75-3.5 2.5-4')]},
    'sticker-sunflower': {'group': 'stickers', 'els': [
        *both(blob(ngon(12, 9, 6.5, 10))), ('f', circle(12, 9, 3)), ('s', 'M12 15.5v6'), ('s', 'M12 19c-2-2-4-2-5.5-1.5 1.5 1.5 3.5 2 5.5 1.5z')]},
    'sticker-autumn-leaf': {'group': 'stickers', 'els': [
        *both('M12 2.5l1.75 3.5 3.25-1-.5 3.75 3.5 1-2.5 3 2 2.75-4.25.5.75 3.5L12 17.5 8 19.5l.75-3.5-4.25-.5 2-2.75-2.5-3 3.5-1L7 5l3.25 1z'), ('s', 'M12 6.5v15.5')]},
    'sticker-blossom': {'group': 'stickers', 'els': [
        *[('t', circle(12 + 4 * math.cos(a), 12 + 4 * math.sin(a), 3.25)) for a in [-math.pi / 2 + k * 2 * math.pi / 5 for k in range(5)]],
        *[('c', round(12 + 4 * math.cos(a), 2), round(12 + 4 * math.sin(a), 2), 3.25) for a in [-math.pi / 2 + k * 2 * math.pi / 5 for k in range(5)]],
        ('f', circle(12, 12, 1.75))]},
    'sticker-beach': {'group': 'stickers', 'els': [
        *both('M4 11a8 6 0 0 1 16 0z'), ('s', 'M12 5v15M8 11a4 6 0 0 1 4-6 4 6 0 0 1 4 6'), ('s', WAVES(20))]},
    'sticker-bunting': {'group': 'stickers', 'els': [
        ('s', 'M2 5c6.5 3.5 13.5 3.5 20 0'), *both('M4.5 6.25l2 5.5 2-4.5z'), *both('M10 7.5l2 5.5 2-5.5z'), *both('M15.5 7.25l2 4.5 2-5.5z'), ('s', 'M3 15.5c6 3 12 3 18 0')]},

    # ---------- Quick answers ----------
    'sticker-yes': {'group': 'stickers', 'els': [('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', CHECK)]},
    'sticker-no': {'group': 'stickers', 'els': [('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M8.75 8.75l6.5 6.5M15.25 8.75l-6.5 6.5')]},
    'sticker-maybe': {'group': 'stickers', 'els': [
        ('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M9.5 9.5a2.5 2.5 0 1 1 3.5 2.25c-.75.4-1 1-1 1.75v.5'), ('dot', 12, 16.75, 1)]},
    'sticker-wait': {'group': 'stickers', 'els': [
        ('t', 'M7 12V6.75a1.25 1.25 0 0 1 2.5 0V11V4.75a1.25 1.25 0 0 1 2.5 0V11V5.75a1.25 1.25 0 0 1 2.5 0V12V8.25a1.25 1.25 0 0 1 2.5 0V15a6 6 0 0 1-6 6h-.5A5 5 0 0 1 7 16z'),
        ('s', 'M7 12V6.75a1.25 1.25 0 0 1 2.5 0V11M9.5 11V4.75a1.25 1.25 0 0 1 2.5 0V11M12 11V5.75a1.25 1.25 0 0 1 2.5 0V12'),
        ('s', 'M14.5 12V8.25a1.25 1.25 0 0 1 2.5 0V15a6 6 0 0 1-6 6h-.5A5 5 0 0 1 7 16v-4')]},
    'sticker-done': {'group': 'stickers', 'els': [('t', circle(12, 12, 8.5)), ('c', 12, 12, 8.5), ('s', 'M6 12.5l2.5 2.5 5-5.5M11 14.5l.5.5 5-5.5')]},
    'sticker-later': {'group': 'stickers', 'els': [
        ('t', circle(11, 13, 7.5)), ('c', 11, 13, 7.5), ('s', 'M11 9v4l2.5 1.5'), ('s', 'M17 3.5h4v4M21 3.5l-3.5 3.5')]},
    'sticker-back-soon': {'group': 'stickers', 'els': [
        *both('M5 6h14v12H5z'), ('s', 'M15.5 10H9.5l2-2M9.5 10l2 2'), ('s', 'M8.5 14.5h7')]},
    'sticker-shh': {'group': 'stickers', 'els': face(*EYES, ('s', 'M9 15.25h6'), ('s', 'M12 11.5v6.75'), ('c', 12, 19.5, 1.25))},
})
