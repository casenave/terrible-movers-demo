# Terrible Movers — Web demo

[Play Terrible Movers](https://casenave.github.io/terrible-movers-demo/) · desktop browser with WebGL 2, keyboard and mouse.

Click **Play / Resume** to capture the mouse. Use WASD or ZQSD to move, Space
to jump, E to grab or drop, F/R to rotate items, and Esc to pause or release
the pointer. Carry the furniture up the truck ramp and leave it on the deck.

This public repository hosts the static Godot Web export on the `gh-pages`
branch. See [the asset notices](https://github.com/casenave/terrible-movers-demo/blob/gh-pages/ASSET-LICENSES.txt)
and [the game licence](https://github.com/casenave/terrible-movers-demo/blob/gh-pages/LICENSE.txt).

## Deployment

- GitHub Pages serves the root of `gh-pages` (Settings → Pages → Deploy from a branch).
- From the private Game Factory repository, manually dispatch **Publish Web demo (local runner)** on `main` and select `terrible_movers`.
- The private self-hosted runner compiles the game, validates its Web files
  and pushes only the static output to `gh-pages`. GitHub Pages publishes
  the new site automatically.
- This repository does not need its own compilation workflow or access to
  the private source repository. Remove the obsolete `GAME_FACTORY_READ_TOKEN`
  environment secret here after migration; do not revoke a token used elsewhere.

The compiled pack is not a confidentiality or DRM boundary: distributed
resources may be inspected or extracted. Do not include confidential assets.
