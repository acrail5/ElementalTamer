# ElementalTamer

[**Play ElementalTamer in your browser**](https://acrail5.github.io/ElementalTamer/)

A first-person elemental adventure through VerdantForest, EmberDesert, and
FrostMountain. Choose a tamer and a cosmetic elemental companion, defeat
creatures, collect boosts, and unlock the portals to victory.

## Controls

| Control | Action |
| --- | --- |
| WASD | Move |
| Mouse | Look |
| Left click or Space (hold) | Cast projectiles |
| Q | Elemental Pulse |
| P or Escape | Pause and settings |

Click inside gameplay to capture the mouse and allow browser audio. Browsers
may use the first Escape to release the pointer; P reliably opens pause.

Each defeat earns 100 points. Portals unlock at 400, 900, and 1500 cumulative
points. Health and run score carry across levels. Health pickups restore 2 up
to the maximum of 5; damage and speed boosts last 12 gameplay seconds.
High score and settings are saved per browser profile and hosting origin.

## Browser hosting

GitHub Actions assembles and verifies the complete Unity WebGL release, then
publishes it to GitHub Pages. The large data/executable files are stored in
`WebGLChunks/` as upload-friendly parts. `webgl-manifest.json` records their
order, original size, and SHA-256 hashes. Deployment restores the original
Unity filenames and verifies all 19 release files before publishing.

For a local preview, assemble the release first:

```sh
python tools/assemble_webgl.py
python -m http.server 8000 --directory _site
```

Then open http://localhost:8000/ in a desktop browser. In repository settings,
GitHub Pages uses **GitHub Actions** as its publishing source. The workflow is
in `.github/workflows/pages.yml`; no Unity editor, account, or paid service is
needed for friends to play the published game.

The game uses gzip with Unity JavaScript decompression fallback (`.unityweb`)
and has threads disabled. It needs no custom Content-Encoding or cross-origin
isolation headers. Opening `index.html` directly from disk is unsupported;
serve the folder through HTTP/HTTPS or use GitHub Pages.

In this browser edition, Quit from gameplay returns to the menu. Menu Quit
explains that the browser tab can be closed.

## Build and testing

Built with Unity 6.0.71f1. Development was assisted by ChatGPT and Codex.
The release received manual desktop-browser checks. A separate internal QA
build passed 70 checks over three browser reload sessions, including real
projectile/pulse damage, controlled progression through all three portals,
health/score carry-over, repeated restarts, victory buttons, and saved settings
and records. Controlled progression testing was not an unassisted playthrough.
Internal QA controls are excluded from this release.

## Credits and scope

See [Credits.txt](Credits.txt) for the audio sources and existing asset-pack
credits. This repository distributes the compiled game, not the raw Unity
project or third-party source asset packs. No blanket open-source license is
granted over the included third-party assets.
