# YuhShi UI icons v1

Interface icons for every YuhShi surface (Android, iOS, web, Lite). Brand assets (logo, app icons) live at the repo root; these are the icons inside the app.

![Preview](preview.png)

## Style rules

| Rule | Value |
| --- | --- |
| Grid | 24 × 24, live area 2–22 |
| Stroke | 1.75, round caps, round joins |
| Colour | `currentColor` only, so every icon follows the text or theme colour it sits in |
| The dot | A filled dot is the YuhShi "person" motif, echoing the emblem's head and the wordmark's i-dot (exchange, sky, mutual-yes, yuhshi) |
| Selected state | Tab icons have an `-active` version: the same outline plus a 16% tint fill. Render it in the brand colour (`theme.brand.text`) |
| Faded parts | 35% opacity strokes show missing parts (weak-connection) |
| RTL | `back` and `forward` mirror in right-to-left languages (`mirrorInRtl: true`) |
| Never | Like counts, follower counts, flames, crowns or trophies: YuhShi has no popularity metrics. The heart appears only in YuhLike and YuhGifts (owner, 2026-12-11), never as a count |

## Sizes

24 px default; 20 px in dense lists; 28–32 px for the tab bar on large text settings. Touch targets stay at least 44 × 44 regardless of icon size. Icons scale with the user's text size up to 200%.

## Set (400 icons + 9 selected versions)

| Group | Icons |
| --- | --- |
| Tabs | world, discover, yuhshi, phrasebook, profile (each with `-active`) |
| Social | passport, stamp, exchange, fusion, friends, mission, sky, sunrise, time-capsule, hue, map |
| Exchange modes | video, audio, text, photo, drawing, sign-language, audio-postcard |
| Language | translate, captions, pronounce, save-phrase |
| Show, hide and copy (owner, 2026-12-26) | `show` and `hide`: the approved YuhViews eye with the curl and the dot, and the same eye crossed out; `copy`: two cards with the dot and its curl on the front one, the one behind ending in the curl. Copy is an icon beside the eye, never a word button |
| Safety | safety, block, report, leave, camera-off, mic-off, lock, mutual-yes |
| Sync status (postcard language, E7) | saved-locally, on-its-way, delivered, pending, failed, offline, synced, weak-connection, download, storage |
| Economy | wallet, learn, studio, events, market, services |
| General | search, settings, notifications, add, close, back, forward, check, more, share, edit, delete, filter |
| Viewer actions (owner, 2026-12-11, from the owner's drawing) | YuhLike `rail-react` (heart with the YuhShi curl; filled solid when you've reacted, so it reads over any video), YuhComment `rail-comments`, YuhGifts `rail-gift` (pouch with a heart), YuhShare `rail-share` and `share` (from the owner's draft: you, the YuhShi swirl, inside a loop that reaches out to two people, the two dots; mirrors), YuhSave `rail-save` (bookmark with the YuhShi notch; still saves to the phone), YuhReply `reply` (a loop with an arrowhead at each end; mirrors), Send `send`, and from the owner's drafts (owner, 2026-12-11) YuhViews `yuh-views` (an almond eye with the curl on its lid and the dot as the pupil, its tail curling) and YuhDate `yuh-date` (a date tag hanging from the curl, the day's dot and a dash inside). One family: open strokes, the curl and the dot |
| Writing bar (owner, 2026-12-11) | camera, emoji, sticker, send (`send` mirrors right to left); the voice-note button uses `audio`, photos use `photo` |
| Stickers (owner, 2026-12-11) | 24 YuhShi stickers in the icon style, `sticker-` plus: good-morning, good-night, hello, thank-you, smile, laugh, wow, thinking, sad, sleepy, tea, food, drum, plane, globe, postcard, book, idea, sparkles, rainbow, palm-tree, mountain, rain, celebrate |

Stickers are drawn on the same grid and stroke, with a 16% tint for the main shape, and shown large (72–96 px) in the brand colour. They follow the same never-list: no hearts, likes, crowns or trophies.

Status icons never carry meaning by colour alone: always pair them with their label ("Saved locally", "On its way", "Delivered").

## Use in code

```ts
import { iconSvg } from './src';
// React Native (react-native-svg): <SvgXml xml={iconSvg('passport')} color={theme.text.primary} width={24} height={24} />
// Web: element.innerHTML = iconSvg('world', selected); element.style.color = 'var(--yh-text-primary)';
```

Every SVG carries a `<title>` and `aria-label`. When an icon sits next to visible text, mark it decorative (`aria-hidden`, `accessible={false}`); an icon-only button needs its own accessible label.

## Editing

Icons are defined once in the source definitions and generated, never hand-edited in `svg/`: edit `tools/icons.py`, then run `python3 tools/build.py .` and `python3 tools/preview.py svg preview.svg` from this folder. Changes to the style rules need owner approval.
