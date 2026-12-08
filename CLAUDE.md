# PM prototype: working rules

- Static clickable prototype served by GitHub Pages and embedded on Varun's portfolio. Pushing to main publishes it.
- Design tokens: `ds/tokens.css` is generated from golevarun/pm-app `app/tokens.css`. Don't edit it here; change the app's file and run `npm run sync:prototype` in pm-app.
- In pages, stylesheets and scripts, use `var(--…)` tokens only. No raw hex/rgba, px font sizes, px radii or numeric weights. Run `node ds/check.mjs` before pushing.
- Before publishing to `main`, run `python ds/stamp.py`. It rewrites every shared asset
  reference in the root pages (`ui.js`, `proto.js`, `cand.css`, …) to carry a hash of that
  file’s contents. Without it a returning visitor keeps the cached copy after a deploy, which
  looks exactly like a fix that did not work — it has caused three false alarms already.
  `python ds/stamp.py --check` exits 1 if anything is unstamped. `m/build.py` already does this
  for the phone assets.
- Exempt: `m/ios.css` (the phone's iPhone Mail mock imitates iOS on purpose).
