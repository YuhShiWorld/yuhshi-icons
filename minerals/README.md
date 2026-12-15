# YuhShi minerals

The 11 levels the public sees for **YuhViews** under a video, from the first to the rarest (owner, 2026-12-11: "the symbol of the minerals based on the view counts", then "Use the real life shiny and glossy mineral shapes"):

Stone, Iron, Copper, Bronze, Silver, Gold, Platinum, Pearl, Sapphire, Ruby, Diamond.

- **What they mean:** how far a video has reached, measured in different people who watched it. A mineral belongs to the video, never to the creator, and says nothing about a person's worth. The public never sees a number; the creator sees their real counts. The thresholds and rules live in yuhshi-platform's registers (`video.v1.json`, "engagement"), not here.
- **Full colour, not UI icons:** like the flags, these are drawn in real colours with gradients, on a 48 × 48 grid. The UI icon rules (currentColor, 24 px grid, no popularity symbols) are for `ui/`; the owner approved these drawings as their own group.
- **Built files (generated, never edited by hand):** `svg/<name>.svg` and `src/index.ts` with `minerals`, `isMineral()` and `mineralSvg()`. Edit the drawings in `tools/minerals.py`, then run `python3 minerals/tools/build.py && python3 minerals/tools/preview.py` from the repo root. `npm run check` fails if the built files don't match.
- **Decorative:** each drawing is `aria-hidden`; the app always gives the name too (a screen reader hears "YuhViews: Gold").
- **Safe side by side:** every id inside a drawing starts with `ym-<name>-`.
- **Small:** all 11 together are under 20 KB, so they ship with the app and never fill in late.
- **Checked sizes:** 16, 20, 24, 32 and 48 px on light and dark (`preview.svg`).

Synced into yuhshi-platform's `@yuhshi/icons` with `scripts/sync-icons.sh`.

![Preview](preview.svg)
