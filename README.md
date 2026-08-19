# Flappy Neodym

A self-contained retro Flappy Bird-style browser game built with the HTML5 Canvas API. The complete runtime—styles, embedded pixel font, gameplay code, procedural art, synthesized sound, menus, persistence, pause flow, weather, and replay ghost—lives in [`index.html`](./index.html).

## Project status

The game is playable locally at `http://localhost:8765` and requires no framework, build system, package download, external image, or runtime font service.

Current features include:

- Responsive 2:3 Canvas presentation with a 400×600 logical game world
- Device-pixel-ratio-aware backing buffer for sharper text at responsive sizes
- Bundled offline `PixelArcade` WOFF2 font
- Menu, playing, paused, resume countdown, and game-over states
- Rounded procedural bird with animated wing movement
- Procedural pipes, parallax skyline, clouds, bushes, grass, and checkerboard ground
- City, Sunset, and Night biome palettes
- Clear and Rain weather modes
- Local username, best score, and top-five leaderboard
- Previous-run ghost replay
- Original procedural chiptune music plus synthesized Web Audio sound effects
- Independent, persistent Music and SFX controls in the shared arcade rail
- Keyboard, mouse, pointer, and touch controls
- Responsive arcade-library rail

## Technical specifications

### Runtime

| Item | Specification |
|---|---|
| Application type | Static single-page browser game |
| Main file | `index.html` |
| Frameworks | None |
| Build step | None |
| Logical resolution | 400×600 pixels |
| Aspect ratio | 2:3 |
| Rendering | HTML5 Canvas 2D |
| Game loop | `requestAnimationFrame` |
| State updates | Separate `update(dt)` and `draw(ctx)` methods |
| Maximum update delta | 0.1 seconds |
| Persistence | Browser `localStorage` |
| Audio | Two Web Audio gain buses with procedural music and synthesized effects; created after user input |
| Runtime dependencies | None |
| Recommended browser | Current Firefox, Chrome, Edge, or Safari |

The Canvas backing buffer is resized to its displayed CSS size multiplied by `devicePixelRatio`. The simulation still uses 400×600 logical coordinates, so physics and pointer mapping remain stable while text is rasterized at the displayed resolution instead of enlarging a low-resolution bitmap.

### Gameplay physics

| Setting | Value |
|---|---:|
| Bird X position | 100 px |
| Initial bird Y | 250 px |
| Physics radius | 15 px |
| Visual/collision radius | 21 px |
| Gravity | 1400 px/s² |
| Flap velocity | -420 px/s |
| Maximum fall velocity | 600 px/s |
| Pipe width | 60 px |
| Pipe spacing | 220 px |
| Initial gap | 150 px |
| Minimum gap | 110 px |
| Starting pipe speed | 180 px/s |
| Speed increase | 4 px/s per point |
| Maximum pipe speed | 300 px/s |
| Maximum upward gap transition | 85 px |
| Maximum downward gap transition | 110 px |
| Ground boundary | Y = 560 px |

The upper screen boundary is safe: reaching it constrains the bird rather than immediately ending the run. Collision rollback restores the previous safe bird and pipe positions before showing game over.

### State machine

- **MENU** — username editing, biome/weather selection, leaderboard, and animated preview.
- **PLAYING** — advances physics, pipes, scenery, weather, scoring, and ghost recording.
- **PAUSED** — freezes the complete run and offers Resume or Main Menu.
- **COUNTDOWN** — used only after Resume; freezes the world and displays bitmap digits `3`, `2`, `1` without a panel.
- **GAME_OVER** — freezes the collision frame and offers Retry or Main Menu.

Normal starts and game-over retries enter gameplay immediately. Only unpausing triggers the countdown.

## User manual

### Start the game

1. Open `http://localhost:8765`.
2. Optionally type a username on the menu.
3. Select a biome with Left/Right.
4. Select Clear or Rain weather with `W`, Up/Down, or the Weather selector.
5. Press Space or tap/click the Canvas to start and flap.

### Controls

| Action | Keyboard | Pointer/touch |
|---|---|---|
| Start / flap / retry | Space | Tap or click gameplay area |
| Pause | `P` or `Esc` | Pause button in the upper-right |
| Resume | `P`, `Esc`, or Space | Resume button, play button, or tap |
| Return to menu while paused | — | Main Menu button |
| Return to menu after game over | Enter | Main Menu button |
| Toggle both Music and SFX | `M` | Speaker button |
| Toggle music only | — | **MUSIC** button in the arcade rail |
| Toggle sound effects only | — | **SFX** button in the arcade rail |
| Change biome on menu | Left / Right | Tap left/right side of Biome row |
| Change weather on menu | `W`, Up / Down | Tap left/right side of Weather row |
| Edit username | A–Z, 0–9, Backspace | Keyboard entry |

### Scoring and difficulty

Each pipe passed adds one point. Every point raises pipe speed by 4 px/s until the 300 px/s cap and reduces newly spawned pipe gaps by 2 px until the 110 px minimum. Spawned pipes retain their own gap dimensions, preventing visible resizing during a run.

### Local data

The following values are stored only in the current browser profile under the `flappyCanvas.` prefix:

- `best`
- `username`
- `leaderboard`
- `biome`
- `weather`
- `musicMuted`
- `sfxMuted`
- `muted` (legacy compatibility for the combined mute shortcut)

Clearing site data resets these values. The leaderboard is local-only and is not shared with other devices or players.

Music and sound effects are generated locally; the game downloads no audio files. Browser autoplay rules are respected: the `AudioContext` remains uncreated until the player clicks, taps, or uses an audio control. Music and SFX use separate gain buses, so either category can remain active while the other is disabled.

## Networking and deployment

### Network architecture

Flappy Neodym is a static client-side application:

```text
Browser
  ├── GET /index.html from a static HTTP server
  ├── Canvas/Web Audio execution inside the browser
  └── localStorage on the same device
```

There is no application backend, database, API, WebSocket connection, analytics service, cloud leaderboard, or runtime CDN request. After `index.html` has loaded, gameplay does not require a network connection.

The optional arcade rail links to:

- Flappy Neodym on port `8765`
- A separate Zombie game on port `8766`, if that project is running

The Zombie link is not required for Flappy Neodym to work.

### Local-only serving

From the repository directory:

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Open:

```text
http://localhost:8765
```

Binding to `127.0.0.1` prevents other devices on the LAN from connecting.

### LAN serving

To make the game reachable from another device on the same trusted network:

```bash
python3 -m http.server 8765 --bind 0.0.0.0
```

Then open `http://HOST_IP:8765` from the other device. Port `8765/TCP` must be allowed by the host firewall. This development server provides plain HTTP and directory listing; do not expose it directly to the public internet.

### Production hosting

Because the project is static, it can be hosted by Nginx, Caddy, Apache, GitHub Pages, Cloudflare Pages, Netlify, or any object-storage/static-site host. Serve `index.html` as the site root. HTTPS is recommended for public deployment.

A shared/global leaderboard would require new backend infrastructure, such as:

1. An authenticated HTTPS API
2. Server-side score validation and abuse controls
3. A persistent database
4. Rate limiting
5. Privacy and retention rules

None of those services are included in the current project.

## Repository layout

```text
flappy-neodym/
├── index.html                 # Complete game runtime
├── README.md                  # Project documentation and manual
├── .gitignore                 # Local/generated file exclusions
└── test_*.py                  # Firefox/Selenium regression and visual tests
```

Local test tooling such as `.venv/`, `geckodriver`, browser screenshots, and Python caches is intentionally excluded from Git.

## Development and testing

### Runtime smoke test

```bash
python3 -m http.server 8765 --bind 127.0.0.1
```

Then load the page and check the browser console for errors.

### Automated tests

The existing regression suite uses Python, Selenium, Firefox, and GeckoDriver. The local development setup currently expects:

- Virtual environment: `.venv/`
- GeckoDriver executable: `./geckodriver`
- Firefox binary used by tests: `/snap/firefox/7766/usr/lib/firefox/firefox`

Run an individual test:

```bash
.venv/bin/python test_countdown.py
```

Run all tracked tests:

```bash
for test in test_*.py; do
  echo "=== $test ==="
  .venv/bin/python "$test" || exit 1
done
```

Tests cover gameplay physics, pipe generation and reachability, collision behavior, score persistence, pause freezing, resume-only countdown, rain freezing, responsive high-resolution Canvas rendering, font startup, pointer hit regions, ghost replay, performance, visual states, autoplay-safe audio startup, independent gain states, and audio-setting persistence.

## Git repository manual

This directory is a standard Git repository using the `main` branch.

Useful commands:

```bash
# Inspect changes
git status

# View history
git log --oneline --decorate

# Create a feature branch
git switch -c feature/my-change

# Stage and commit changes
git add index.html README.md
git commit -m "Describe the change"
```

### Add a remote later

No remote hosting URL is required for local Git. To connect this repository to a remote after creating an empty repository on GitHub, GitLab, or another host:

```bash
git remote add origin https://github.com/OWNER/flappy-neodym.git
git push -u origin main
```

Replace `OWNER` and the URL with the actual account and repository. Do not add credentials or access tokens to the repository.

## Design and implementation notes

- Artwork is procedural and uses Canvas primitives; the game does not load a sprite sheet.
- The pixel font is embedded as a base64 WOFF2 resource so it works offline.
- Font startup waits for the Font Loading API before the animation loop begins.
- Score and countdown digits use bitmap masks for predictable retro glyphs.
- Rain particles and ghost samples use fixed-size storage to avoid per-frame allocations.
- Weather is cosmetic and never affects collision or scoring.
- Pipe gaps are constrained between consecutive spawns to avoid unreachable transitions.
- Paused, countdown, and game-over states freeze world movement.
- Audio starts only after a user gesture to comply with browser autoplay policies.

## Troubleshooting

### Port 8765 is already in use

Find or stop the existing development server, or choose another port:

```bash
python3 -m http.server 9000 --bind 127.0.0.1
```

If a different port is used, the arcade-rail Flappy link still points to `8765` unless `index.html` is updated.

### The page does not reflect recent changes

Perform a hard reload and clear the browser cache for `localhost`. Local scores and settings are separate browser site data and do not need to be deleted for a normal refresh.

### Text looks incorrectly scaled

Use a current browser at its default page zoom, reload after resizing the window, and verify JavaScript is enabled. The backing store should match the displayed Canvas size times the device pixel ratio.

### Sound is silent

Interact with the page once to unlock Web Audio, then verify the speaker control is not muted.

### Automated tests cannot launch Firefox

Verify the Firefox binary and GeckoDriver paths used near the top of each test script. These paths are local development settings and may need adjustment on another machine.

## License

No open-source license has been selected yet. Add a `LICENSE` file before distributing the project under specific reuse terms.
