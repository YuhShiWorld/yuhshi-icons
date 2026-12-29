"""YuhShi UI icon set v1 — source definitions.

Grid 24x24, live area 2-22, stroke 1.75, round caps and joins.
Elements:
  ('s', d)      stroked path (currentColor)
  ('c', cx,cy,r) stroked circle
  ('dot', cx,cy,r) filled dot (currentColor) — the YuhShi "head" / i-dot motif
  ('f', d)      filled shape (currentColor)
  ('t', d)      tint: filled currentColor at 16% opacity (active/selected state only)
  ('ts', d)     faded stroke at 35% opacity (e.g. missing signal bars)
"""

ICONS = {
    # ---------- Tabs ----------
    'world': {'group': 'tabs', 'els': [
        ('c', 12, 12, 9), ('s', 'M3 12h18'),
        ('s', 'M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z')],
        'active': [('t', 'M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0-18z')]},
    'discover': {'group': 'tabs', 'els': [
        ('c', 12, 12, 9), ('f', 'M15.6 8.4l-2.1 5.1-5.1 2.1 2.1-5.1z')],
        'active': [('t', 'M12 3a9 9 0 1 1 0 18a9 9 0 1 1 0-18z')]},
    'yuhshi': {'group': 'tabs', 'els': [
        ('s', 'M4.5 7.5c3.9.4 6.6 3.6 7.5 8.6'),
        ('s', 'M19.5 7.5c-4.6.6-7.5 4.3-7.5 8.8v4.2'),
        ('dot', 12, 4.6, 2)],
        'active': [('t', 'M4.5 7.5c3.9.4 6.6 3.6 7.5 8.6c.9-4.5 3.4-8 7.5-8.6c-4.6.6-7.5 4.3-7.5 8.8c-1-5-3.6-8.4-7.5-8.8z')]},
    'phrasebook': {'group': 'tabs', 'els': [
        ('s', 'M5.5 18.5v-13a2 2 0 0 1 2-2h11v15h-11a2 2 0 0 0 0 4h11'),
        ('s', 'M9.5 8h5.5M9.5 11.5h3.5')],
        'active': [('t', 'M7.5 3.5h11v15h-11a2 2 0 0 0-2 0v-13a2 2 0 0 1 2-2z')]},
    'profile': {'group': 'tabs', 'els': [
        ('c', 12, 8.5, 3.75), ('s', 'M4.75 20.5c.8-3.8 3.6-6 7.25-6s6.45 2.2 7.25 6')],
        'active': [('t', 'M12 4.75a3.75 3.75 0 1 1 0 7.5a3.75 3.75 0 1 1 0-7.5z'),
                   ('t', 'M4.75 20.5c.8-3.8 3.6-6 7.25-6s6.45 2.2 7.25 6z')]},

    # The bottom bar's Home and the viewer's End set (owner, 2026-12-03).
    'home': {'group': 'tabs', 'els': [
        ('s', 'M4.75 10.25L12 4.25l7.25 6v8.5a1.5 1.5 0 0 1-1.5 1.5H14.5v-5.5h-5v5.5H6.25a1.5 1.5 0 0 1-1.5-1.5z')],
        'active': [('t', 'M4.75 10.25L12 4.25l7.25 6v8.5a1.5 1.5 0 0 1-1.5 1.5H14.5v-5.5h-5v5.5H6.25a1.5 1.5 0 0 1-1.5-1.5z')]},
    'end-set': {'group': 'tabs', 'els': [
        ('s', 'M12 3.75a8.25 8.25 0 1 1 0 16.5a8.25 8.25 0 1 1 0-16.5z'), ('s', 'M9.25 9.25h5.5v5.5h-5.5z')],
        'active': [('t', 'M9.25 9.25h5.5v5.5h-5.5z')]},
    # The viewer's rail (owner, 2026-12-03, like the TikTok rail): solid glyphs drawn white over the video, no words.
    # The viewer's actions and their names (owner, 2026-12-11, from the owner's own drawing): YuhLike, YuhComment, YuhGift,
    # YuhShare, YuhSave, plus YuhReply and Send below. One family: open strokes, the YuhShi curl at the end of a line and
    # the dot (the YuhShi head). Drawn white over the video with a soft shadow, no words. Keys stay as they were.
    'rail-react': {'group': 'rail', 'els': [
        # YuhLike: the owner's heart, its right side opening into the YuhShi curl (owner, 2026-12-11: the heart is allowed
        # here and in YuhGift only; reactions stay private, totals for the creator only, never a public count).
        ('s', 'M12 7.6C10.6 4.6 6.4 4 4.7 6.8C3 9.6 4.6 12.7 7.6 15.4'), ('s', 'M12 7.6C13.4 4.6 17.6 4 19.3 6.8C20.6 9 20 11.3 18.4 13.1'),
        ('s', 'M7.6 15.4C9.8 17.6 11.9 19.6 14.6 19.6C16.5 19.6 17.8 18.4 17.6 17C17.4 15.8 16 15.3 15.2 16C14.6 16.6 15 17.4 15.7 17.3')],
        # Reacted: the heart fills solid, so the state reads at once over any video (a 16% tint vanishes in white).
        'active': [('f', 'M12 7.6C10.6 4.6 6.4 4 4.7 6.8C3 9.6 4.6 12.7 7.6 15.4C9.4 17.2 11 18.6 12.9 19.2C13 17.9 13.5 16.1 14.8 15C16 14 17.4 13.9 18.4 13.1C20 11.3 20.6 9 19.3 6.8C17.6 4 13.4 4.6 12 7.6z')]},
    'rail-comments': {'group': 'rail', 'els': [
        # YuhComment: a round bubble with two dots, two people talking, its tail rolling into the curl.
        ('s', 'M10.5 18.04A8 6.75 0 1 0 6.2 15.66C7.4 16.6 7.7 18.3 6.7 19.3C5.9 20.1 4.5 19.8 4.4 18.8C4.3 18 5.1 17.6 5.6 18.1'),
        ('dot', 9.9, 11.6, 1.2), ('dot', 15.1, 11.6, 1.2)]},
    'rail-gift': {'group': 'rail', 'els': [
        # YuhGifts: a pouch tied with the YuhShi curl, a small heart inside.
        ('s', 'M9.6 8.4C6.7 10.4 4.5 13.4 4.5 16.6C4.5 19.4 7.3 20.5 12 20.5S19.5 19.4 19.5 16.6C19.5 13.4 17.4 10.4 14.6 8.4'),
        ('s', 'M14.4 8.3C15.7 6.9 15.5 4.3 13.4 3.6C11.5 3 9.8 4.4 10.1 6C10.4 7.2 11.9 7.4 12.4 6.4'),
        ('s', 'M12 17.4L10.2 15.6A1.25 1.25 0 0 1 12 13.9A1.25 1.25 0 0 1 13.8 15.6Z')]},
    'rail-share': {'group': 'rail', 'rtl': True, 'els': [
        # YuhShare, from the owner's own draft (2026-12-11: "Do same for this and use for YuhShare"): you are the YuhShi
        # swirl on the left, one line looping round it and out to two people, the two solid dots.
        ('s', 'M16.3 6.5C14 7.4 12.8 9.4 10.4 9.6A4.6 4.6 0 1 0 10.4 14.4C12.8 14.6 14 16.6 16.3 17.5'),
        ('s', 'M7.9 13.85C7 14.6 5.2 14.2 4.9 12.4C4.7 10.9 6 10 7.1 10.5C7.9 10.9 7.9 12 7.1 12.2'),
        ('dot', 18.6, 5.75, 2.35), ('dot', 18.6, 18.25, 2.35)]},
    # YuhViews and YuhDate (owner, 2026-12-11, from the owner's own drafts: "Refine this two icons accordingly and uniquely
    # for YuhShi, and use for YuhViews and YuhDate"). Same family as YuhLike and YuhComment: open strokes, the curl, the dot.
    'yuh-views': {'group': 'rail', 'els': [
        # YuhViews: an almond eye, the YuhShi curl rising from its lid; the pupil is the dot, its tail rolling into a curl.
        ('s', 'M2.5 12.4C5.7 8.2 8.8 6.3 12 6.3S18.3 8.2 21.5 12.4C18.3 16.6 15.2 18.5 12 18.5S5.7 16.6 2.5 12.4Z'),
        ('s', 'M12.7 6.35C12.5 4.6 13.4 2.9 15.1 2.75C16.5 2.6 17.4 3.85 16.9 4.85C16.4 5.7 15.2 5.55 15.2 4.7'),
        ('dot', 10.3, 11.6, 1.95),
        ('s', 'M12 12.7C14 12.4 15.7 13.5 15.5 15C15.3 16.3 13.6 16.5 13.1 15.5C12.8 14.9 13.2 14.3 13.8 14.4')]},
    'yuh-date': {'group': 'rail', 'els': [
        # YuhDate: a date tag hanging from the YuhShi curl; inside, the day (the dot) and its time (the dash).
        ('s', 'M9.9 7.4C7.7 8.2 6.5 10.2 6.5 12.5V18A2.5 2.5 0 0 0 9 20.5H15A2.5 2.5 0 0 0 17.5 18V12.5C17.5 10.1 16.1 7.9 13.7 7.2'),
        ('s', 'M13.7 7.2C14.2 5.2 13.4 3 11.5 2.9C9.9 2.8 9.1 4.3 9.8 5.4C10.4 6.3 11.8 6 11.9 5'),
        ('dot', 10.3, 14.3, 1.3), ('s', 'M13.3 14.3H15.1')]},
    'rail-save': {'group': 'rail', 'els': [
        # YuhSave: a bookmark whose notch is the YuhShi mark's two arms, the head above. Still saves to the phone.
        ('s', 'M6.25 19.75V5.5A1.75 1.75 0 0 1 8 3.75H16A1.75 1.75 0 0 1 17.75 5.5V19.75C15.7 17.8 13.8 16.4 12 15.6C10.2 16.4 8.3 17.8 6.25 19.75Z'),
        ('dot', 12, 10, 1.6)]},
    'rail-more': {'group': 'rail', 'els': [
        # More: three stamps' worth of dots, the middle one the largest.
        ('dot', 4.75, 12, 1.85), ('dot', 12, 12, 2.4), ('dot', 19.25, 12, 1.85)]},
    'live': {'group': 'tabs', 'els': [
        ('c', 12, 12, 2.25), ('s', 'M7.4 7.4a6.5 6.5 0 0 0 0 9.2'), ('s', 'M16.6 7.4a6.5 6.5 0 0 1 0 9.2'),
        ('s', 'M4.6 4.6a10.5 10.5 0 0 0 0 14.8'), ('s', 'M19.4 4.6a10.5 10.5 0 0 1 0 14.8')],
        'active': [('t', 'M12 9.75a2.25 2.25 0 1 1 0 4.5a2.25 2.25 0 1 1 0-4.5z')]},

    # ---------- Social core ----------
    'passport': {'group': 'social', 'els': [
        ('s', 'M6.5 3h11A1.5 1.5 0 0 1 19 4.5v15a1.5 1.5 0 0 1-1.5 1.5h-11A1.5 1.5 0 0 1 5 19.5v-15A1.5 1.5 0 0 1 6.5 3z'),
        ('c', 12, 10.5, 3.25), ('s', 'M12 7.25c1.1 1 1.6 2 1.6 3.25s-.5 2.25-1.6 3.25c-1.1-1-1.6-2-1.6-3.25s.5-2.25 1.6-3.25z'), ('s', 'M9 17h6')]},
    'stamp': {'group': 'social', 'els': [
        ('c', 12, 5.75, 2.5), ('s', 'M10.75 8.25v4M13.25 8.25v4'),
        ('s', 'M6.5 12.25h11a1 1 0 0 1 1 1v3.25h-13v-3.25a1 1 0 0 1 1-1z'), ('s', 'M6 20.5h12')]},
    'exchange': {'group': 'social', 'els': [
        ('s', 'M6.5 8.5h11.5'), ('s', 'M15 5.5l3 3-3 3'),
        ('s', 'M17.5 15.5H6'), ('s', 'M9 12.5l-3 3 3 3'),
        ('dot', 4, 8.5, 1.6), ('dot', 20, 15.5, 1.6)]},
    'fusion': {'group': 'social', 'els': [
        ('c', 9, 12, 5.5), ('c', 15, 12, 5.5),
        ('f', 'M12 7.39a5.5 5.5 0 0 1 0 9.22a5.5 5.5 0 0 1 0-9.22z')]},
    'friends': {'group': 'social', 'els': [
        ('c', 9, 8.25, 3.25), ('s', 'M3.25 19.5c.6-3.4 2.9-5.25 5.75-5.25s5.15 1.85 5.75 5.25'),
        ('s', 'M15.25 5.25a3 3 0 0 1 0 5.75'), ('s', 'M16.75 14.4c2.2.5 3.6 2.3 4 5.1')]},
    'mission': {'group': 'social', 'els': [
        ('c', 12, 12, 9), ('c', 12, 12, 5), ('dot', 12, 12, 1.75)]},
    'sky': {'group': 'social', 'els': [
        ('s', 'M5 17.5l4-8 5 3 5-7.5M14 12.5l4 4'),
        ('dot', 5, 17.5, 1.6), ('dot', 9, 9.5, 1.6), ('dot', 14, 12.5, 1.6), ('dot', 19, 5, 1.6), ('dot', 18, 16.5, 1.6)]},
    'sunrise': {'group': 'social', 'els': [
        ('s', 'M3 17.5h18'), ('s', 'M7 17.5a5 5 0 0 1 10 0'), ('s', 'M8.5 21h7'),
        ('s', 'M12 5.5v2.75M5.3 9.8l1.9 1.9M18.7 9.8l-1.9 1.9')]},
    'time-capsule': {'group': 'social', 'els': [
        ('s', 'M6.5 3h11M6.5 21h11'),
        ('s', 'M8 3c0 4.5 8 5.25 8 9s-8 4.5-8 9M16 3c0 4.5-8 5.25-8 9s8 4.5 8 9')]},
    'hue': {'group': 'social', 'els': [
        ('s', 'M12 3.5c3.5 4 6 7.2 6 10.25a6 6 0 0 1-12 0C6 10.7 8.5 7.5 12 3.5z'),
        ('dot', 14.25, 14.5, 1.5)]},
    'map': {'group': 'social', 'els': [
        ('s', 'M3.5 6.5L9 4l6 2.5L20.5 4v13.5L15 20l-6-2.5-5.5 2.5z'), ('s', 'M9 4v13.5M15 6.5V20')]},

    # ---------- Exchange modes ----------
    'video': {'group': 'modes', 'els': [
        ('s', 'M5.5 6.5h7.5a2.5 2.5 0 0 1 2.5 2.5v6a2.5 2.5 0 0 1-2.5 2.5H5.5A2.5 2.5 0 0 1 3 15V9a2.5 2.5 0 0 1 2.5-2.5z'),
        ('s', 'M15.5 10.5l5-3v9l-5-3')]},
    # The handset of a call: answered, and put down (owner, 2026-12-25: the incoming call).
    'call': {'group': 'modes', 'els': [
        ('s', 'M6.2 3.75h2.55a1.5 1.5 0 0 1 1.45 1.1l.75 2.75a1.5 1.5 0 0 1-.4 1.45L9.2 10.4a11.6 11.6 0 0 0 4.4 4.4l1.35-1.35a1.5 1.5 0 0 1 1.45-.4l2.75.75a1.5 1.5 0 0 1 1.1 1.45v2.55a2.2 2.2 0 0 1-2.2 2.2C10.5 20 4 13.5 4 5.95a2.2 2.2 0 0 1 2.2-2.2z')]},
    'call-end': {'group': 'modes', 'els': [
        ('s', 'M3.3 12.4c4.8-4.7 12.6-4.7 17.4 0a1.6 1.6 0 0 1 .1 2.2l-1.45 1.7a1.5 1.5 0 0 1-1.85.3l-2.2-1.25a1.5 1.5 0 0 1-.75-1.3V12.4a9.8 9.8 0 0 0-5.1 0v1.65a1.5 1.5 0 0 1-.75 1.3L6.5 16.6a1.5 1.5 0 0 1-1.85-.3L3.2 14.6a1.6 1.6 0 0 1 .1-2.2z')]},
    'audio': {'group': 'modes', 'els': [
        ('s', 'M9.5 6a2.5 2.5 0 0 1 5 0v5a2.5 2.5 0 0 1-5 0z'), ('s', 'M6 11a6 6 0 0 0 12 0'), ('s', 'M12 17v3.5')]},
    'text': {'group': 'modes', 'els': [
        ('s', 'M6.5 4.5h11a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H11l-4.5 3.5v-3.5a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2z'),
        ('s', 'M8.5 9h7M8.5 12h4')]},
    'photo': {'group': 'modes', 'els': [
        ('s', 'M6 5h12a2.5 2.5 0 0 1 2.5 2.5v9A2.5 2.5 0 0 1 18 19H6a2.5 2.5 0 0 1-2.5-2.5v-9A2.5 2.5 0 0 1 6 5z'),
        ('dot', 9, 9.75, 1.6), ('s', 'M4 16.5l4.75-4.25 3.75 3.25 3-2.5 4.75 4')]},
    'drawing': {'group': 'modes', 'els': [
        ('s', 'M18.5 4.5c-3 1.5-6.5 5-8.3 7.8l2 2c2.8-1.8 6.3-5.3 7.8-8.3a1 1 0 0 0-1.5-1.5z'),
        ('s', 'M10.2 12.3c-2.2-.2-3.7 1.3-3.7 3.4 0 1.6-.9 2.8-2.5 3.3 3.8 1.2 7.6.1 8.2-4.7z')]},
    # A text card (text YuhYarns, owner 2026-12-17): a capital A and a small a, like every app's text tool.
    'text-card': {'group': 'modes', 'els': [
        ('s', 'M2.75 19L7.75 5h.5L13.25 19M4.75 14h7'),
        ('s', 'M21 11.5V19M21 15.25a3 3 0 1 1-6 0 3 3 0 1 1 6 0z')]},
    'sign-language': {'group': 'modes', 'els': [
        ('s', 'M8 12.5V6.75a1.25 1.25 0 0 1 2.5 0V11M10.5 11V4.75a1.25 1.25 0 0 1 2.5 0V11M13 11V5.75a1.25 1.25 0 0 1 2.5 0V12'),
        ('s', 'M15.5 12V8.25a1.25 1.25 0 0 1 2.5 0V14a7 7 0 0 1-7 7h-.5a6 6 0 0 1-4.6-2.2l-1.6-2.1a1.3 1.3 0 0 1 2-1.7L8 16.5v-4')]},
    'audio-postcard': {'group': 'modes', 'els': [
        ('s', 'M5 5.5h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2z'),
        ('s', 'M14 9v6'), ('s', 'M16.25 8.5h2v2.5h-2z'),
        ('s', 'M5.5 12h1.25l1.25-2.5 1.75 5 1.5-3.75.75 1.25h.5')]},

    # ---------- Language bridge ----------
    'translate': {'group': 'language', 'els': [
        ('s', 'M3.5 5.5h9M8 3.5v2M10.5 5.5c-.8 3.3-3 5.8-6 7.25M6 8.75c1.3 1.6 2.9 2.8 4.75 3.5'),
        ('s', 'M12.5 20.5l3.75-9.25L20 20.5M13.9 17.5h4.7')]},
    'captions': {'group': 'language', 'els': [
        ('s', 'M5.5 5h13A2.5 2.5 0 0 1 21 7.5v9a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5v-9A2.5 2.5 0 0 1 5.5 5z'),
        ('s', 'M7 11h4.5M14 11h3M7 14.5h2.5M12.5 14.5h4.5')]},
    'pronounce': {'group': 'language', 'els': [
        ('s', 'M4 9.5h3l4.5-4v13L7 14.5H4z'), ('s', 'M15 9a4 4 0 0 1 0 6M17.75 6.25a7.75 7.75 0 0 1 0 11.5')]},
    'save-phrase': {'group': 'language', 'els': [
        ('s', 'M7 3.5h10a1 1 0 0 1 1 1v16l-6-4-6 4v-16a1 1 0 0 1 1-1z')]},

    # ---------- Safety ----------
    'safety': {'group': 'safety', 'els': [
        ('s', 'M12 3l7 2.75v5.5c0 4.4-3 7.9-7 9.25-4-1.35-7-4.85-7-9.25v-5.5z'), ('s', 'M9 12l2.1 2.1L15.25 10')]},
    'block': {'group': 'safety', 'els': [('c', 12, 12, 9), ('s', 'M5.65 5.65l12.7 12.7')]},
    'report': {'group': 'safety', 'els': [
        ('s', 'M5.5 21V3.75'), ('s', 'M5.5 4.25h12.25l-2.5 4.25 2.5 4.25H5.5')]},
    'leave': {'group': 'safety', 'els': [
        ('s', 'M13.5 4.5H7a1.5 1.5 0 0 0-1.5 1.5v12A1.5 1.5 0 0 0 7 19.5h6.5'),
        ('s', 'M10.5 12h10M17.5 9l3 3-3 3')]},
    # The YuhShi eye wherever something is shown or hidden (owner, 2026-12-26): the approved YuhViews eye, its curl and dot,
    # and the same eye crossed out, opened where the line passes so it stays clear at 20 px.
    'hide': {'group': 'safety', 'els': [
        ('s', 'M8.2 7.3C9.5 6.6 10.7 6.3 12 6.3C15.2 6.3 18.3 8.2 21.5 12.4C20.4 13.85 19.3 15 18.2 15.95M15.2 17.8C14.2 18.25 13.1 18.5 12 18.5C8.8 18.5 5.7 16.6 2.5 12.4C3.5 11.1 4.5 10 5.5 9.1'),
        ('s', 'M12.7 6.35C12.5 4.6 13.4 2.9 15.1 2.75C16.5 2.6 17.4 3.85 16.9 4.85C16.4 5.7 15.2 5.55 15.2 4.7'),
        ('dot', 12, 12.4, 1.95), ('s', 'M4.2 4.4L19.8 20.4')]},
    'show': {'group': 'safety', 'els': [
        ('s', 'M2.5 12.4C5.7 8.2 8.8 6.3 12 6.3S18.3 8.2 21.5 12.4C18.3 16.6 15.2 18.5 12 18.5S5.7 16.6 2.5 12.4Z'),
        ('s', 'M12.7 6.35C12.5 4.6 13.4 2.9 15.1 2.75C16.5 2.6 17.4 3.85 16.9 4.85C16.4 5.7 15.2 5.55 15.2 4.7'),
        ('dot', 10.3, 11.6, 1.95),
        ('s', 'M12 12.7C14 12.4 15.7 13.5 15.5 15C15.3 16.3 13.6 16.5 13.1 15.5C12.8 14.9 13.2 14.3 13.8 14.4')]},
    # Copy (owner, 2026-12-26: "Make a unique copy icon for YuhShi"): two cards, the dot and its curling tail on the front
    # one as in the eye, and the one behind ending in the YuhShi curl.
    'copy': {'group': 'general', 'els': [
        ('s', 'M5.5 8.75H12.5A2.5 2.5 0 0 1 15 11.25V19A2.5 2.5 0 0 1 12.5 21.5H5.5A2.5 2.5 0 0 1 3 19V11.25A2.5 2.5 0 0 1 5.5 8.75Z'),
        ('dot', 7.4, 13.5, 1.7),
        ('s', 'M8.9 14.6C10.7 14.3 12.1 15.3 11.9 16.7C11.7 17.9 10.2 18.1 9.7 17.2C9.4 16.6 9.8 16 10.4 16.1'),
        ('s', 'M8.75 5.4C8.75 3.8 9.8 2.75 11.25 2.75H18.5A2.5 2.5 0 0 1 21 5.25V12C21 14.6 19.8 16 18.2 15.8C16.9 15.6 16.8 13.9 18 13.7')]},
    'camera-off': {'group': 'safety', 'els': [
        ('s', 'M5.5 6.5h7.5a2.5 2.5 0 0 1 2.5 2.5v6a2.5 2.5 0 0 1-2.5 2.5H5.5A2.5 2.5 0 0 1 3 15V9a2.5 2.5 0 0 1 2.5-2.5z'),
        ('s', 'M15.5 10.5l5-3v9l-5-3'), ('s', 'M3 3l18 18')]},
    'mic-off': {'group': 'safety', 'els': [
        ('s', 'M9.5 6a2.5 2.5 0 0 1 5 0v5a2.5 2.5 0 0 1-5 0z'), ('s', 'M6 11a6 6 0 0 0 12 0'), ('s', 'M12 17v3.5'),
        ('s', 'M4 4l16 16')]},
    'lock': {'group': 'safety', 'els': [
        ('s', 'M7 10.5h10a2 2 0 0 1 2 2V18.5a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2v-6a2 2 0 0 1 2-2z'),
        ('s', 'M8 10.5V8a4 4 0 0 1 8 0v2.5'), ('s', 'M12 14.25v2.5')]},
    'mutual-yes': {'group': 'safety', 'els': [
        ('s', 'M3.5 12.75l3.25 3.25L13 9.75'), ('s', 'M10.5 15.25l.75.75L17.5 9.75'), ('dot', 19.75, 7.5, 1.6)]},

    # ---------- Sync status (postcard language, E7) ----------
    'saved-locally': {'group': 'status', 'els': [
        ('s', 'M9 2.5h6A2.5 2.5 0 0 1 17.5 5v14a2.5 2.5 0 0 1-2.5 2.5H9A2.5 2.5 0 0 1 6.5 19V5A2.5 2.5 0 0 1 9 2.5z'),
        ('s', 'M10.75 18.5h2.5')]},
    'on-its-way': {'group': 'status', 'els': [
        ('s', 'M20.5 3.5L3.5 10.25l7 2.75 2.75 7z'), ('s', 'M10.5 13l10-9.5')]},
    'delivered': {'group': 'status', 'els': [('c', 12, 12, 9), ('s', 'M8 12.5l2.75 2.75L16 9.75')]},
    'failed': {'group': 'status', 'els': [('c', 12, 12, 9), ('s', 'M12 7.5v5.5'), ('dot', 12, 16.25, 1.15)]},
    'pending': {'group': 'status', 'els': [('c', 12, 12, 9), ('s', 'M12 7.5V12l3 2')]},
    'offline': {'group': 'status', 'els': [
        ('s', 'M7 18.5h10a4 4 0 0 0 .75-7.9A6 6 0 0 0 6.25 9.6 4.5 4.5 0 0 0 7 18.5z'), ('s', 'M3.5 3.5l17 17')]},
    'synced': {'group': 'status', 'els': [
        ('s', 'M7 18.5h10a4 4 0 0 0 .75-7.9A6 6 0 0 0 6.25 9.6 4.5 4.5 0 0 0 7 18.5z'), ('s', 'M9.5 14l1.75 1.75 3.5-3.5')]},
    'weak-connection': {'group': 'status', 'els': [
        ('s', 'M5 19.5V17M9.5 19.5v-5'), ('ts', 'M14 19.5v-8M18.5 19.5v-11')]},
    'download': {'group': 'status', 'els': [
        ('s', 'M12 4v11M7.5 10.5L12 15l4.5-4.5'), ('s', 'M5 19.5h14')]},
    'storage': {'group': 'status', 'els': [
        ('s', 'M8 3h8.5L19 5.5V20a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V6z'), ('s', 'M9.5 3v4M12.5 3v4M15.5 3v4')]},

    # ---------- Economy ----------
    'wallet': {'group': 'economy', 'els': [
        ('s', 'M4 7.5a2 2 0 0 1 2-2h11.5v2'),
        ('s', 'M4 7.5v10a2 2 0 0 0 2 2h13a1 1 0 0 0 1-1v-9a1 1 0 0 0-1-1H6a2 2 0 0 1-2-1z'),
        ('dot', 16.25, 13.5, 1.25)]},
    'learn': {'group': 'economy', 'els': [
        ('s', 'M2.5 9.5L12 5l9.5 4.5L12 14z'),
        ('s', 'M6.5 11.5v4c1.5 1.5 3.5 2.25 5.5 2.25s4-.75 5.5-2.25v-4'), ('s', 'M21.5 9.5v5')]},
    'studio': {'group': 'economy', 'els': [
        ('s', 'M11 3.5l1.8 5.2 5.2 1.8-5.2 1.8L11 17.5l-1.8-5.2L4 10.5l5.2-1.8z'),
        ('s', 'M18.5 15.5l.75 1.75 1.75.75-1.75.75-.75 1.75-.75-1.75-1.75-.75 1.75-.75z')]},
    'events': {'group': 'economy', 'els': [
        ('s', 'M6 5h12a2.5 2.5 0 0 1 2.5 2.5v10A2.5 2.5 0 0 1 18 20H6a2.5 2.5 0 0 1-2.5-2.5v-10A2.5 2.5 0 0 1 6 5z'),
        ('s', 'M3.5 10h17M8 3v4M16 3v4'), ('dot', 12, 15, 1.6)]},
    'market': {'group': 'economy', 'els': [
        ('s', 'M5.5 8h13l-1 12.5h-11z'), ('s', 'M9 10.5V7a3 3 0 0 1 6 0v3.5')]},
    # YuhCart (owner, 2026-12-23): a cart, its two wheels the YuhShi dots.
    'cart': {'group': 'economy', 'rtl': True, 'els': [
        ('s', 'M2.75 4.25h1.9a1.5 1.5 0 0 1 1.46 1.17l2.05 9.18a1.5 1.5 0 0 0 1.46 1.17h8.16a1.5 1.5 0 0 0 1.46-1.16L20.9 7.9H6.7'),
        ('dot', 9.9, 19.5, 1.45), ('dot', 17.3, 19.5, 1.45)]},
    'services': {'group': 'economy', 'els': [
        ('s', 'M6 7h12a2.5 2.5 0 0 1 2.5 2.5v7.5a2.5 2.5 0 0 1-2.5 2.5H6A2.5 2.5 0 0 1 3.5 17V9.5A2.5 2.5 0 0 1 6 7z'),
        ('s', 'M9 7V5.5A1.5 1.5 0 0 1 10.5 4h3A1.5 1.5 0 0 1 15 5.5V7'), ('s', 'M3.5 12.5h17')]},

    # ---------- General UI ----------
    'search': {'group': 'ui', 'els': [('c', 11, 11, 6.5), ('s', 'M16 16l4.5 4.5')]},
    # A pasted link (owner, 2026-12-18: link previews in every writing bar): two rounded links of a chain.
    'link': {'group': 'ui', 'els': [
        ('s', 'M10.5 13.5a3.75 3.75 0 0 0 5.3 0l3-3a3.75 3.75 0 0 0-5.3-5.3l-1.25 1.25'),
        ('s', 'M13.5 10.5a3.75 3.75 0 0 0-5.3 0l-3 3a3.75 3.75 0 0 0 5.3 5.3l1.25-1.25')]},
    # More like this (owner, 2026-12-18: the Similar line under a video): videos stacked one behind another, the front
    # one playing. Never a search glass, so the line isn't taken for a search box.
    'similar': {'group': 'ui', 'els': [
        ('s', 'M6 8.75h7.5a2 2 0 0 1 2 2V19a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2v-8.25a2 2 0 0 1 2-2z'),
        ('s', 'M7.25 5.75h8.5a2.75 2.75 0 0 1 2.75 2.75V17'),
        ('s', 'M10.25 2.75h7.5a3.75 3.75 0 0 1 3.75 3.75V14'),
        ('s', 'M8.5 12.75v4l3.25-2z')]},
    'settings': {'group': 'ui', 'els': [
        ('s', 'M4 7h9M17 7h3M4 17h3M11 17h9'), ('c', 15, 7, 2), ('c', 9, 17, 2)]},
    'notifications': {'group': 'ui', 'els': [
        ('s', 'M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z'), ('s', 'M10 20.5a2 2 0 0 0 4 0')]},
    'add': {'group': 'ui', 'els': [('s', 'M12 5v14M5 12h14')]},
    'close': {'group': 'ui', 'els': [('s', 'M6 6l12 12M18 6L6 18')]},
    'back': {'group': 'ui', 'els': [('s', 'M15 5l-7 7 7 7')], 'rtl': True},
    'forward': {'group': 'ui', 'els': [('s', 'M9 5l7 7-7 7')], 'rtl': True},
    'check': {'group': 'ui', 'els': [('s', 'M5 12.5l4.5 4.5L19 7.5')]},
    'more': {'group': 'ui', 'els': [('dot', 5.5, 12, 1.6), ('dot', 12, 12, 1.6), ('dot', 18.5, 12, 1.6)]},
    # Share anywhere it is offered is YuhShare (owner, 2026-12-11): the same drawing as the rail's.
    'share': {'group': 'ui', 'rtl': True, 'els': [
        ('s', 'M16.3 6.5C14 7.4 12.8 9.4 10.4 9.6A4.6 4.6 0 1 0 10.4 14.4C12.8 14.6 14 16.6 16.3 17.5'),
        ('s', 'M7.9 13.85C7 14.6 5.2 14.2 4.9 12.4C4.7 10.9 6 10 7.1 10.5C7.9 10.9 7.9 12 7.1 12.2'),
        ('dot', 18.6, 5.75, 2.35), ('dot', 18.6, 18.25, 2.35)]},
    'edit': {'group': 'ui', 'els': [('s', 'M14.5 5.5l4 4L9 19H5v-4z'), ('s', 'M13 20h7')]},
    'delete': {'group': 'ui', 'els': [
        ('s', 'M4.5 7h15M9.5 7V4.5h5V7'),
        ('s', 'M6.5 7l.9 12.25A1.5 1.5 0 0 0 8.9 20.5h6.2a1.5 1.5 0 0 0 1.5-1.25L17.5 7')]},
    'filter': {'group': 'ui', 'els': [('s', 'M4 5.5h16l-6 7.5v5.5l-4 2v-7.5z')]},
    # ---------- Playback (Premium Fusion player, 2026-12-03; never mirrored: media controls keep their direction) ----------
    'play': {'group': 'playback', 'els': [('s', 'M7.5 5.5v13l10.5-6.5z')]},
    'pause': {'group': 'playback', 'els': [('s', 'M8.5 5.5v13M15.5 5.5v13')]},
    'sound': {'group': 'playback', 'els': [
        ('s', 'M4 9.5h3.5L12 5.5v13l-4.5-4H4z'), ('s', 'M15.5 9a4.5 4.5 0 0 1 0 6M18 6.5a8 8 0 0 1 0 11')]},
    'sound-off': {'group': 'playback', 'els': [
        ('s', 'M4 9.5h3.5L12 5.5v13l-4.5-4H4z'), ('s', 'M16 9.5l5 5M21 9.5l-5 5')]},
    'speed': {'group': 'playback', 'els': [
        ('s', 'M4.5 17.5a8 8 0 1 1 15 0'), ('s', 'M12 14l4-4.5'), ('dot', 12, 14, 1.6)]},
    'picture-in-picture': {'group': 'playback', 'els': [
        ('s', 'M5 5.5h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-9a2 2 0 0 1 2-2z'),
        ('s', 'M13 11.5h5v4h-5z')]},
    # Showing your screen in a call (2026-12-29): a screen on its foot with an arrow going up out of it. Sharing a video keeps `share`.
    'show-screen': {'group': 'playback', 'els': [
        ('s', 'M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z'),
        ('s', 'M12 13.75V7.5M9.25 10.25L12 7.5l2.75 2.75'), ('s', 'M8.5 20.5h7')]},
    # Full screen (owner, 2026-12-17: wide videos turn on their side in full screen): four corners out, and in to leave.
    'full-screen': {'group': 'playback', 'els': [
        ('s', 'M4 9V5.5A1.5 1.5 0 0 1 5.5 4H9'), ('s', 'M15 4h3.5A1.5 1.5 0 0 1 20 5.5V9'),
        ('s', 'M20 15v3.5a1.5 1.5 0 0 1-1.5 1.5H15'), ('s', 'M9 20H5.5A1.5 1.5 0 0 1 4 18.5V15')]},
    'full-screen-leave': {'group': 'playback', 'els': [
        ('s', 'M9 4v3.5A1.5 1.5 0 0 1 7.5 9H4'), ('s', 'M15 4v3.5A1.5 1.5 0 0 0 16.5 9H20'),
        ('s', 'M20 15h-3.5a1.5 1.5 0 0 0-1.5 1.5V20'), ('s', 'M4 15h3.5A1.5 1.5 0 0 1 9 16.5V20')]},
    'skip-back': {'group': 'playback', 'els': [
        ('s', 'M6.2 8A7 7 0 1 1 5 12'), ('s', 'M5.5 4.5V8.5h4')]},
    'skip-forward': {'group': 'playback', 'els': [
        ('s', 'M17.8 8A7 7 0 1 0 19 12'), ('s', 'M18.5 4.5V8.5h-4')]},
    # ---------- Create camera (owner, 2026-12-09: ＋ opens the camera; never mirrored except Undo) ----------
    'flip-camera': {'group': 'create', 'els': [
        ('s', 'M4 9a8 8 0 0 1 14.5-3.5L20 7'), ('s', 'M20 3v4h-4'),
        ('s', 'M20 15a8 8 0 0 1-14.5 3.5L4 17'), ('s', 'M4 21v-4h4')]},
    'timer': {'group': 'create', 'els': [('c', 12, 13.5, 7.5), ('s', 'M12 13.5V9.5M9.5 2.5h5')]},
    'flash': {'group': 'create', 'els': [('s', 'M13.5 2.75L5.75 13.25h5.75l-1 8 7.75-10.5h-5.75z')]},
    'music': {'group': 'create', 'els': [
        ('s', 'M9 18V5.5l10-2V16'), ('c', 6.5, 18, 2.5), ('c', 16.5, 16, 2.5)]},
    'enhance': {'group': 'create', 'els': [
        ('s', 'M12 3.5l1.9 5.2 5.1 1.9-5.1 1.9L12 17.7l-1.9-5.2-5.1-1.9 5.1-1.9z'),
        ('s', 'M18.5 16l.7 1.6 1.6.7-1.6.7-.7 1.6-.7-1.6-1.6-.7 1.6-.7z')]},
    'undo': {'group': 'create', 'rtl': True, 'els': [('s', 'M9 14L4 9l5-5'), ('s', 'M4 9h10a6 6 0 0 1 0 12h-3')]},
    'idea': {'group': 'create', 'els': [
        ('s', 'M9 18h6M10 21h4'),
        ('s', 'M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z')]},
    # Rising YuhTopics: a small up-and-forward arrow, never a number (owner, 2026-12-09).
    'rising': {'group': 'create', 'rtl': True, 'els': [('s', 'M6.5 17.5l11-11'), ('s', 'M9 6.5h8.5V15')]},
    # ---------- Reactions (owner, 2026-12-09: 18 reactions, quick picks plus More; no hearts, likes, crowns or trophies) ----------
    'react-funny': {'group': 'reactions', 'els': [('c', 12, 12, 8.5), ('s', 'M8 10.5a1.5 1.5 0 0 1 3 0M13 10.5a1.5 1.5 0 0 1 3 0'), ('s', 'M8 13.75h8a4 4 0 0 1-8 0z')]},
    'react-inspiring': {'group': 'reactions', 'els': [('s', 'M12 3.5v3.5M12 17v3.5M3.5 12H7M17 12h3.5M6 6l2.5 2.5M15.5 15.5L18 18M18 6l-2.5 2.5M8.5 15.5L6 18'), ('c', 12, 12, 2.25)]},
    'react-relaxing': {'group': 'reactions', 'els': [('s', 'M3.5 9.5c2-1.75 3.75-1.75 5.75 0s3.75 1.75 5.5 0 3.75-1.75 5.75 0'), ('s', 'M3.5 15c2-1.75 3.75-1.75 5.75 0s3.75 1.75 5.5 0 3.75-1.75 5.75 0')]},
    'react-wow': {'group': 'reactions', 'els': [('c', 12, 12, 8.5), ('dot', 9, 9.75, 1.1), ('dot', 15, 9.75, 1.1), ('c', 12, 15, 2)]},
    'react-moving': {'group': 'reactions', 'els': [('s', 'M12 3.5c3.25 4.25 5.75 7.25 5.75 10.25a5.75 5.75 0 0 1-11.5 0C6.25 10.75 8.75 7.75 12 3.5z')]},
    'react-think': {'group': 'reactions', 'els': [('s', 'M7.5 14.5a5 5 0 0 1 .9-9.6 5.5 5.5 0 0 1 9.4 1.6 4 4 0 0 1-.8 8z'), ('dot', 7, 18, 1.4), ('dot', 4.5, 20.5, 1)]},
    'react-new': {'group': 'reactions', 'els': [('s', 'M12 3.5l1.9 5.6 5.6 1.9-5.6 1.9L12 18.5l-1.9-5.6-5.6-1.9 5.6-1.9z'), ('s', 'M18.5 16v4M16.5 18h4')]},
    'react-teach': {'group': 'reactions', 'els': [('s', 'M3 6.25c3-1 6-1 9 1 3-2 6-2 9-1v12c-3-1-6-1-9 1-3-2-6-2-9-1z'), ('s', 'M12 7.25v12')]},
    'react-same': {'group': 'reactions', 'els': [('c', 9, 12, 5.25), ('c', 15, 12, 5.25)]},
    'react-try': {'group': 'reactions', 'els': [('s', 'M3.75 12h16.5a8.25 8.25 0 0 1-16.5 0z'), ('s', 'M9 4.5c-.75 1 .75 2-.25 3.5M13 4.5c-.75 1 .75 2-.25 3.5')]},
    'react-respect': {'group': 'reactions', 'els': [('s', 'M11 4c-1.75 2.25-4 5.25-4 8.25v5.25L11 15.5z'), ('s', 'M13 4c1.75 2.25 4 5.25 4 8.25v5.25L13 15.5z'), ('s', 'M5 20.5h14')]},
    'react-brave': {'group': 'reactions', 'els': [('s', 'M2.5 20l6.5-10.5 4 6 2.25-3.25L21.5 20z'), ('s', 'M15 12.5V4l4 1.75-4 1.75')]},
    'react-well-made': {'group': 'reactions', 'els': [('s', 'M14.5 4.25l5.25 5.25-9.5 9.5H5v-5.25z'), ('s', 'M12.25 6.5l5.25 5.25')]},
    # ---------- Editor tools (owner, 2026-12-09: minimal editors, one tool at a time) ----------
    'redo': {'group': 'editor', 'rtl': True, 'els': [('s', 'M15 14l5-5-5-5'), ('s', 'M20 9H10a6 6 0 0 0 0 12h3')]},
    'trim': {'group': 'editor', 'els': [
        ('c', 6.5, 6.5, 2.75), ('c', 6.5, 17.5, 2.75), ('s', 'M8.6 8.3L20 18.5M8.6 15.7L20 5.5')]},
    'crop': {'group': 'editor', 'els': [('s', 'M6.5 2.5v15h15'), ('s', 'M2.5 6.5h15v15')]},
    'light': {'group': 'editor', 'els': [
        ('c', 12, 12, 4), ('s', 'M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4')]},
    'filters': {'group': 'editor', 'els': [('c', 12, 8.5, 5), ('c', 8.5, 14.5, 5), ('c', 15.5, 14.5, 5)]},
    'split': {'group': 'editor', 'els': [('s', 'M12 3v18'), ('s', 'M8.5 8.5L5 12l3.5 3.5M15.5 8.5L19 12l-3.5 3.5')]},
    # Replies in comment threads (owner, 2026-12-09): reply arrow (mirrored right to left), fold and unfold.
    # YuhReply (owner, 2026-12-11): a loop out and back, an arrowhead at each end, so it never reads as the editor's Undo.
    'reply': {'group': 'social', 'rtl': True, 'els': [
        ('s', 'M6.5 8.6C8.2 7.2 10.6 6.5 13.5 6.5C17.4 6.5 20 8.9 20 12S17.4 17.5 13.5 17.5H7.25'),
        ('s', 'M7.6 4.4L6.3 8.9L10.9 9.3'), ('s', 'M10.4 14.6L6.6 17.5L9 21')]},
    'expand': {'group': 'social', 'els': [('s', 'M6 9.5l6 6 6-6')]},
    'collapse': {'group': 'social', 'els': [('s', 'M6 14.5l6-6 6 6')]},
    'reset': {'group': 'editor', 'els': [('s', 'M4.5 12a7.5 7.5 0 1 0 2.2-5.3'), ('s', 'M4.5 3.5v3.2h3.2')]},
    # ---------- Writing bar (owner, 2026-12-11: comments "same style like that of Facebook", the docked bar; rule 24) ----------
    'camera': {'group': 'compose', 'els': [
        ('s', 'M5.5 7.5h13A2.5 2.5 0 0 1 21 10v6.5a2.5 2.5 0 0 1-2.5 2.5h-13A2.5 2.5 0 0 1 3 16.5V10a2.5 2.5 0 0 1 2.5-2.5z'),
        ('s', 'M8.5 7.5L10 5h4l1.5 2.5'), ('c', 12, 13, 3.25), ('dot', 17.75, 10.25, 0.9)]},
    'emoji': {'group': 'compose', 'els': [
        ('c', 12, 12, 8.5), ('dot', 9, 10, 1.1), ('dot', 15, 10, 1.1), ('s', 'M8.5 14a4 4 0 0 0 7 0')]},
    # Back to typing (owner, 2026-12-11): while the emoji, sticker or attach panel stands where the keyboard was, its
    # button turns into a keyboard, which closes the panel and brings the keyboard back.
    'keyboard': {'group': 'compose', 'els': [
        ('s', 'M4.75 6.5h14.5a2.25 2.25 0 0 1 2.25 2.25v7.5a2.25 2.25 0 0 1-2.25 2.25H4.75A2.25 2.25 0 0 1 2.5 16.25v-7.5A2.25 2.25 0 0 1 4.75 6.5z'),
        ('dot', 6.75, 10, 0.95), ('dot', 10.25, 10, 0.95), ('dot', 13.75, 10, 0.95), ('dot', 17.25, 10, 0.95),
        ('dot', 8.5, 12.75, 0.95), ('dot', 12, 12.75, 0.95), ('dot', 15.5, 12.75, 0.95), ('s', 'M8.5 15.5h7')]},
    'sticker': {'group': 'compose', 'els': [
        ('s', 'M6 3.5h12A2.5 2.5 0 0 1 20.5 6v7L13 20.5H6A2.5 2.5 0 0 1 3.5 18V6A2.5 2.5 0 0 1 6 3.5z'),
        ('s', 'M13 20.5V16a3 3 0 0 1 3-3h4.5'), ('dot', 8, 8.25, 1), ('dot', 12.5, 8.25, 1), ('s', 'M7.5 11.25a3.25 3.25 0 0 0 5.5 0')]},
    # Send (owner, 2026-12-11, from the owner's drawing; replaces the sideways mark of the same morning): one arm sweeps
    # to the point, the other starts in the YuhShi curl and waves under it, the head (dot) riding between.
    'send': {'group': 'compose', 'rtl': True, 'els': [
        # Owner's paper plane (2026-12-11, "Refine this same way for the send", then "Make it cleaner"): the plane, one
        # fold and the YuhShi curl trailing from the fold. Name stays Send.
        ('s', 'M3 9.75L20.5 3.75L16 17.25L11.5 13.25Z'), ('s', 'M20.5 3.75L11.5 13.25'),
        ('s', 'M11.5 13.25C10.9 16.6 8.9 19.5 6.6 19.5C5.1 19.5 4.25 18.5 4.25 17.4C4.25 16.4 5 15.8 5.85 15.8C6.6 15.8 7.1 16.3 7.05 16.9')]},
    # ---------- YuhShi stickers (owner, 2026-12-11: our own set in the icon style, no outside service). Shown large
    # (72-96 px) in the brand colour; greetings, feelings, food, travel and learning. No hearts, likes, crowns or trophies.
    'sticker-good-morning': {'group': 'stickers', 'els': [
        ('t', 'M7.5 17.5a4.5 4.5 0 0 1 9 0z'), ('s', 'M7.5 17.5a4.5 4.5 0 0 1 9 0'), ('s', 'M3 17.5h18M7 20.5h10'),
        ('s', 'M12 6.5V9M5.6 9.6l1.8 1.8M18.4 9.6l-1.8 1.8M3.5 14H5M19 14h1.5')]},
    'sticker-good-night': {'group': 'stickers', 'els': [
        ('t', 'M15.5 4.5A7.5 7.5 0 1 0 19.5 16A6.5 6.5 0 0 1 15.5 4.5z'), ('s', 'M15.5 4.5A7.5 7.5 0 1 0 19.5 16A6.5 6.5 0 0 1 15.5 4.5z'),
        ('s', 'M19.5 2.75v3M18 4.25h3'), ('dot', 20.75, 10, 0.9)]},
    'sticker-hello': {'group': 'stickers', 'els': [
        ('t', 'M8 12.5V6.75a1.25 1.25 0 0 1 2.5 0V11V4.75a1.25 1.25 0 0 1 2.5 0V11V5.75a1.25 1.25 0 0 1 2.5 0V12V8.25a1.25 1.25 0 0 1 2.5 0V14a7 7 0 0 1-7 7h-.5a6 6 0 0 1-4.6-2.2l-1.6-2.1a1.3 1.3 0 0 1 2-1.7L8 16.5z'),
        ('s', 'M8 12.5V6.75a1.25 1.25 0 0 1 2.5 0V11M10.5 11V4.75a1.25 1.25 0 0 1 2.5 0V11M13 11V5.75a1.25 1.25 0 0 1 2.5 0V12'),
        ('s', 'M15.5 12V8.25a1.25 1.25 0 0 1 2.5 0V14a7 7 0 0 1-7 7h-.5a6 6 0 0 1-4.6-2.2l-1.6-2.1a1.3 1.3 0 0 1 2-1.7L8 16.5v-4'),
        ('s', 'M19.75 4.5a5 5 0 0 1 1.5 3.25M18.25 2.5a7.5 7.5 0 0 1 1.25.9')]},
    'sticker-thank-you': {'group': 'stickers', 'els': [
        ('t', 'M7.5 14.5h9l-2 6.5h-5z'), ('s', 'M7.5 14.5h9l-2 6.5h-5z'), ('s', 'M8 9L12 14.5M16 9l-4 5.5M12 7.5v7'),
        ('c', 7.5, 7, 2.25), ('c', 16.5, 7, 2.25), ('c', 12, 5, 2.25), ('dot', 7.5, 7, 0.8), ('dot', 16.5, 7, 0.8), ('dot', 12, 5, 0.8)]},
    'sticker-smile': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('s', 'M7.75 10.25a1.6 1.6 0 0 1 3 0M13.25 10.25a1.6 1.6 0 0 1 3 0'), ('s', 'M8 13.5a4.5 4.5 0 0 0 8 0')]},
    'sticker-laugh': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('s', 'M8 8.75l2 1.25-2 1.25M16 8.75l-2 1.25 2 1.25'), ('t', 'M8 13.5h8a4 4 0 0 1-8 0z'), ('s', 'M8 13.5h8a4 4 0 0 1-8 0z')]},
    'sticker-wow': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('s', 'M7.75 7.25L10 6.5M16.25 7.25L14 6.5'), ('dot', 9, 10, 1.1), ('dot', 15, 10, 1.1), ('c', 12, 15, 2.25)]},
    'sticker-thinking': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('s', 'M13.5 7.5l2.75-.75'), ('dot', 9, 10, 1.1), ('dot', 15, 10, 1.1), ('s', 'M9.5 15.5h5')]},
    'sticker-sad': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('dot', 9, 10, 1.1), ('dot', 15, 10, 1.1), ('s', 'M9.25 16.5a3.5 3.5 0 0 1 5.5 0'),
        ('s', 'M16.25 11.75c-.55.8-.9 1.35-.9 1.8a.9.9 0 0 0 1.8 0c0-.45-.35-1-.9-1.8z')]},
    'sticker-sleepy': {'group': 'stickers', 'els': [
        ('t', 'M3.5 13a7.5 7.5 0 1 0 15 0a7.5 7.5 0 1 0-15 0z'), ('c', 11, 13, 7.5),
        ('s', 'M7 11.5a1.5 1.5 0 0 0 3 0M12 11.5a1.5 1.5 0 0 0 3 0'), ('c', 11, 16.25, 1.25), ('s', 'M17.5 3h3l-3 3.5h3')]},
    'sticker-tea': {'group': 'stickers', 'els': [
        ('t', 'M4.5 10.5h12v4a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5z'), ('s', 'M4.5 10.5h12v4a5 5 0 0 1-5 5h-2a5 5 0 0 1-5-5z'),
        ('s', 'M16.5 11.5H18a2.5 2.5 0 0 1 0 5h-1.75'), ('s', 'M3.5 21.25h15'), ('s', 'M8.5 3.5c-.75 1 .75 2 0 3.5M12.5 3.5c-.75 1 .75 2 0 3.5')]},
    'sticker-food': {'group': 'stickers', 'els': [
        ('t', 'M6 11.5a6 3.5 0 0 1 12 0z'), ('s', 'M6 11.5a6 3.5 0 0 1 12 0'), ('s', 'M3.5 11.5h17a8.5 7.5 0 0 1-17 0z'), ('s', 'M9 21.25h6'),
        ('s', 'M9 3c-.75 1 .75 2 0 3.5M15 3c-.75 1 .75 2 0 3.5')]},
    'sticker-drum': {'group': 'stickers', 'els': [
        ('t', 'M6 5.5a6 2 0 1 0 12 0a6 2 0 1 0-12 0z'), ('s', 'M6 5.5a6 2 0 1 0 12 0a6 2 0 1 0-12 0z'),
        ('s', 'M6 5.5c0 4 3 5.5 3 8.5l-1 7h8l-1-7c0-3 3-4.5 3-8.5'), ('s', 'M9 7.25L12 13l3-5.75')]},
    'sticker-plane': {'group': 'stickers', 'els': [
        ('t', 'M12 2.75c.9 0 1.5.9 1.5 2V10l7 4v2l-7-2v4l2 1.5V21L12 20l-3.5 1v-1.5l2-1.5v-4l-7 2v-2l7-4V4.75c0-1.1.6-2 1.5-2z'),
        ('s', 'M12 2.75c.9 0 1.5.9 1.5 2V10l7 4v2l-7-2v4l2 1.5V21L12 20l-3.5 1v-1.5l2-1.5v-4l-7 2v-2l7-4V4.75c0-1.1.6-2 1.5-2z')]},
    'sticker-globe': {'group': 'stickers', 'els': [
        ('t', 'M3.5 12a8.5 8.5 0 1 0 17 0a8.5 8.5 0 1 0-17 0z'), ('c', 12, 12, 8.5), ('s', 'M3.5 12h17M4.9 7.5h14.2M4.9 16.5h14.2'),
        ('s', 'M12 3.5c2.5 2.5 3.5 5.5 3.5 8.5s-1 6-3.5 8.5c-2.5-2.5-3.5-5.5-3.5-8.5s1-6 3.5-8.5z')]},
    'sticker-postcard': {'group': 'stickers', 'els': [
        ('s', 'M3.5 6h17a1 1 0 0 1 1 1v10a1 1 0 0 1-1 1h-17a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1z'), ('s', 'M12.5 9v6'),
        ('t', 'M16.5 8.5H19V11h-2.5z'), ('s', 'M16.5 8.5H19V11h-2.5z'), ('s', 'M14.5 13h4.5M14.5 15.25h4.5'), ('s', 'M5.5 10h4.5M5.5 12.5h4.5M5.5 15h3')]},
    'sticker-book': {'group': 'stickers', 'els': [
        ('t', 'M3 6.25c3-1 6-1 9 1v12c-3-2-6-2-9-1z'), ('s', 'M3 6.25c3-1 6-1 9 1 3-2 6-2 9-1v12c-3-1-6-1-9 1-3-2-6-2-9-1z'), ('s', 'M12 7.25v12'),
        ('s', 'M5.5 10c1.5-.4 3-.3 4.5.3M5.5 13c1.5-.4 3-.3 4.5.3M14 10.3c1.5-.6 3-.7 4.5-.3M14 13.3c1.5-.6 3-.7 4.5-.3')]},
    'sticker-idea': {'group': 'stickers', 'els': [
        ('t', 'M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z'),
        ('s', 'M12 3a6 6 0 0 0-3.5 10.9c.6.4 1 1.1 1 1.8V16h5v-.3c0-.7.4-1.4 1-1.8A6 6 0 0 0 12 3z'), ('s', 'M9.5 18.5h5M10.5 21h3'),
        ('s', 'M10.5 11l1.5 1.5 1.5-1.5'), ('s', 'M3.5 5.5L5 6.5M20.5 5.5L19 6.5M2.5 10.5h1.75M19.75 10.5h1.75')]},
    'sticker-sparkles': {'group': 'stickers', 'els': [
        ('t', 'M10 3.5l1.9 5.6 5.6 1.9-5.6 1.9L10 18.5l-1.9-5.6L2.5 11l5.6-1.9z'), ('s', 'M10 3.5l1.9 5.6 5.6 1.9-5.6 1.9L10 18.5l-1.9-5.6L2.5 11l5.6-1.9z'),
        ('s', 'M18 14.5l.9 2.1 2.1.9-2.1.9-.9 2.1-.9-2.1-2.1-.9 2.1-.9z'), ('s', 'M18.5 2.5v3.5M16.75 4.25h3.5')]},
    'sticker-rainbow': {'group': 'stickers', 'els': [
        ('t', 'M3 18a9 9 0 0 1 18 0h-3a6 6 0 0 0-12 0z'), ('s', 'M3 18a9 9 0 0 1 18 0'), ('s', 'M6 18a6 6 0 0 1 12 0'), ('s', 'M9 18a3 3 0 0 1 6 0'),
        ('s', 'M2.5 20.5h6M15.5 20.5h6')]},
    'sticker-palm-tree': {'group': 'stickers', 'els': [
        ('t', 'M6 20.75c1.5-1.5 3.5-2 6-2s4.5.5 6 2z'),
        ('s', 'M12.5 9.5c.5 4 .25 7.5-1 11'), ('s', 'M6 20.75h12'),
        ('s', 'M12.5 9.5c-2-2.5-5-3-8-1.5M12.5 9.5c-1-3-3.5-5-6.5-5.5M12.5 9.5c1-3 3.5-4.5 6.5-4.5M12.5 9.5c2.5-1.5 5.5-1 7.5 1.5'),
        ('dot', 11.25, 11, 1), ('dot', 13.75, 11, 1)]},
    'sticker-mountain': {'group': 'stickers', 'els': [
        ('t', 'M2.5 20l6.5-11 4 6 2.5-3.5 6 8.5z'), ('s', 'M2.5 20l6.5-11 4 6 2.5-3.5 6 8.5z'), ('s', 'M7.25 12l1.75-1 1.75 1'), ('c', 17.5, 5.5, 2)]},
    'sticker-rain': {'group': 'stickers', 'els': [
        ('t', 'M7.5 14.5a4.5 4.5 0 0 1-.6-8.95 5.5 5.5 0 0 1 10.4 1.5A3.75 3.75 0 0 1 17 14.5z'),
        ('s', 'M7.5 14.5a4.5 4.5 0 0 1-.6-8.95 5.5 5.5 0 0 1 10.4 1.5A3.75 3.75 0 0 1 17 14.5z'), ('s', 'M8.5 17.5l-1 3M12.5 17.5l-1 3M16.5 17.5l-1 3')]},
    'sticker-celebrate': {'group': 'stickers', 'els': [
        ('t', 'M3.5 20.5l4.5-11.5 7 7z'), ('s', 'M3.5 20.5l4.5-11.5 7 7z'), ('s', 'M12 8c.5-1.75 2-2.5 3.75-2M16 12.25c1-1.25 2.75-1.5 4-.5'),
        ('dot', 13.5, 3.5, 1), ('dot', 20, 7, 1), ('dot', 19.5, 16, 1), ('dot', 9.5, 4.5, 0.9)]},
}

# The larger sticker set (owner, 2026-12-11), kept in its own file.
from stickers import STICKERS  # noqa: E402
ICONS.update(STICKERS)

# One icon for every Yuh name that had none, and the ways to pay (yuh.py).
from yuh import PAY, RTL, YUH  # noqa: E402
ICONS.update({n: {'group': g, 'els': els, **({'rtl': True} if n in RTL else {})} for g, part in (('yuh', YUH), ('pay', PAY)) for n, els in part.items()})
