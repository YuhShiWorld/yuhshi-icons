# YuhShi country flags

The flags of all 248 countries and territories of the shared CruxOmni list (owner, 2026-12-10: every place listed even before it is built; 195 countries and 52 territories), square, shown round in the apps (owner, 2026-12-08: YuhShi's own flag set, never emoji flags, which look different on every phone and show as letters on Windows).

- **Source:** [flag-icons](https://github.com/lipis/flag-icons) 7.10.0, MIT licence (`source/LICENSE`). The square versions are in `source/1x1/`.
- **Built files (generated, never edited by hand):** `svg/<code>.svg`, every flag in the one flag file `src/all.ts`, and `src/index.ts` with `flagCodes`, `isFlagCode()`, `loadFlags()`, `flagSvg()`, `onFlagsReady()` and `loadFlag()`. Run `python3 flags/tools/build.py` from the repo root, then `python3 flags/tools/preview.py flags/preview.png`.
- **Kept current:** the flag-icons version is in `source/VERSION`; Renovate opens a pull request when a new one comes out, and `bash flags/tools/refresh.sh` fetches it, rebuilds every flag and the preview (owner, 2026-12-08).
- **Decorative:** each flag is `aria-hidden`; the country's name is always written beside it.
- **Safe side by side:** every id inside a flag starts with `yf-<code>-`, so several flags on one page never clash.
- **Instant (owner, 2026-12-11: "It should be in real time that it not noticeable and apply across the entire YuhShi ecosystem"):** all flags are one file (about 1.6 MB, about 490 KB compressed), never part of a screen's own code. The apps load it quietly once after their first screen and keep it; from then on `flagSvg()` gives any flag at once, so no circle fills in late. On the web the download waits for Wi-Fi when data saver is on (YuhShi's prefetch rule) and, until then, starts the first time a flag is needed. Making the drawings smaller was measured and left out: without any visible change it saves under 1% (flag-icons is already optimised).
- **Equal value:** all 248 flags are drawn the same size and shape; no country is featured over another.

Synced into yuhshi-platform's `@yuhshi/icons` with `scripts/sync-icons.sh`.

![Preview](preview.png)
