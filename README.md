# Terrible Movers — Web demo

[Play Terrible Movers](https://casenave.github.io/terrible-movers-demo/) · desktop browser with WebGL 2, keyboard and mouse.

Click **Play / Resume** to capture the mouse. Use WASD or ZQSD to move, Space
to jump, E to grab or drop, F/R to rotate items, and Esc to pause or release
the pointer. Carry the furniture up the truck ramp and leave it on the deck.

This repository hosts the compiled game pack and the GitHub Pages deployment.
It pairs the pack with the official Godot 4.7.2 Compatibility Web template
without threads. The build copies the matching engine JavaScript, WASM and
both audio worklet scripts under the `index` executable name. Missing or
empty runtime files fail the build. See [the asset notices](site/ASSET-LICENSES.txt) and
[the game licence](site/LICENSE.txt).

GitHub Pages must use **GitHub Actions** as its source. The workflow publishes
the demo from `main` and can also be run manually after enabling Pages.
