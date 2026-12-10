# YuhShi country flags

The flags of all 247 countries and territories of the shared CruxOmni list (owner, 2026-12-10: every place listed even before it is built; 195 countries and 52 territories), square, shown round in the apps (owner, 2026-12-08: YuhShi's own flag set, never emoji flags, which look different on every phone and show as letters on Windows).

- **Source:** [flag-icons](https://github.com/lipis/flag-icons) 7.6.0, MIT licence (`source/LICENSE`). The square versions are in `source/1x1/`.
- **Built files (generated, never edited by hand):** `svg/<code>.svg`, one module per flag in `src/<code>.ts`, and `src/index.ts` with `flagCodes`, `isFlagCode()` and `loadFlag()`. Run `python3 flags/tools/build.py` from the repo root, then `python3 flags/tools/preview.py flags/preview.png`.
- **Kept current:** the flag-icons version is in `source/VERSION`; Renovate opens a pull request when a new one comes out, and `bash flags/tools/refresh.sh` fetches it, rebuilds every flag and the preview (owner, 2026-12-08).
- **Decorative:** each flag is `aria-hidden`; the country's name is always written beside it.
- **Safe side by side:** every id inside a flag starts with `yf-<code>-`, so several flags on one page never clash.
- **Light:** each flag is its own module, loaded only when a screen shows it (1.2 MB in all, about 6 KB a flag on average), so Lite web stays under its first-load budget.
- **Equal value:** all 247 flags are drawn the same size and shape; no country is featured over another.

Synced into yuhshi-platform's `@yuhshi/icons` with `scripts/sync-icons.sh`.

![Preview](preview.png)
