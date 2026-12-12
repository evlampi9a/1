# Hero animation concepts

Open any file directly in a browser (WebGL2, no build step, no dependencies).

| Variant | File | Idea |
|---|---|---|
| A | `index.html` | Raymarched pixel-mosaic discs lit by a floating orb, live grid, callout tracking the selected disc |
| B | `b-particles.html` | ~160k GPU particles morph between three forms: discs (world models) → globe with agent orbits → evaluation landscape. Cursor pushes particles, click sends a shockwave and morphs, scroll switches |
| C | `c-voxels.html` | Voxel world "rollout": a scan line rewrites the world into the next frame, wireframe ghost shows the prediction t+1, an agent walks the terrain. Cursor lifts terrain, click sends a shockwave |
| D | `d-go.html` | Go reference (aji, 味): a live game on a glass board. AI shows its top-3 policy candidates with probabilities before each move, stones drop with ripples, an influence map is drawn as a pixel mosaic, value bar updates. Click an intersection to play — the AI answers |
| D2 | `d2-aji.html` | Polished D: bloom post-processing, stone reflections in the glass board, rising "aji" sparks over contested points, light links between connected stones, occasional "unexpected move" (AI picks a low-prior candidate), value graph |
| D3 | `d3-search.html` | D with visible search: before each move three lines of play grow above the board as arcs of ghost stones (5 ply), each with its evaluated outcome; the chosen branch collapses into the board |

D2 and D3 are generated from `src/go-base.html` by `python3 build.py` — edit the source, then rebuild.
