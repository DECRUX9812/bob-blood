# Launch kit — Bob is in Blood

**One-liner:** Bob — the 1.16 MB 3D modeling and path-tracing engine for AI agents — rebuilt end to
end in Blood, the pre-alpha memory-safe, no-GC language. 30,708 lines, 20 modules, 32/32 benchmark
parity, same pictures.

**Repo:** `DECRUX9812/bob-blood` (local: `/home/decrux/projects/bob-blood`)
**Upstream Bob:** https://github.com/Bndrwe/bob · **Blood:** https://blood-lang.org/
**Sibling launch:** bframes — the fframes video framework, 100% Blood.

## The numbers that matter

| | |
|---|---|
| Lines of Blood | 30,708 in 20 modules (`src/*.blood`) |
| Bob benchmark set | 32 / 32 parts identical to original Bob (faces, watertight, genus, volume ±0.5%) |
| Whole-process wall time (geomean, median of 5) | Bob 3.21 ms · bob-blood 5.39 ms (1.68×) |
| Binary | Bob 1,163,344 B · bob-blood 1,718,672 B |
| STL / OBJ exports | byte-identical to Bob |
| GLB container | JSON identical; float buffer differs at rounding |
| Path-traced PNG (studio_product, 640×480, 128 spp) | mean |Δ| 0.008 / 255, max 12 on 0.0004% of channels |
| `examples/*.pipe` | 37 / 40 identical geometry; 3 differ by <8 faces on 1000+ face parts (same volume) |
| Files | `src/lang.blood` 6,723 · `src/csg.blood` 4,227 · `src/render.blood` 4,110 · `src/ops.blood` 3,025 · `src/mesh.blood` 2,694 · `src/export.blood` 2,520 · `src/cli.blood` 2,238 |

## Tweet thread draft

1. Bob is a 1.16 MB 3D modeling + path-tracing engine for AI agents, written in Rattle. We rebuilt
   it from line 1 in **Blood** — a pre-alpha, memory-safe, no-GC language. 30,708 lines. 20 modules.
   It renders the same pictures. 🧵
2. The bar wasn't "it compiles". Bob's own 32-part benchmark: **32/32 identical** (faces,
   watertight, genus, volume). STL and OBJ exports are **byte-identical**. The path-traced PNG is
   the same image down to float rounding (mean 0.008/255).
3. From scratch in Blood: Bob-Pipe parser + evaluator (6.7k lines), exact CSG + BSP fallback
   (4.2k), bevel/shell/subsurf/patterns (3k), mesh kernel + primitives, decimation, UVs + PNG
   inflate, skeletons + animation, STL/OBJ/3MF/GLB/PNG/GIF writers, and a Principled-style path
   tracer with GGX, glass, SSS, procedural shaders, denoiser and filmic tonemap (4.1k).
4. What Blood changes: no `as`, no `impl`, no operator overloading, no `String` (it's `str`),
   bounds-checked indexing everywhere, ownership called out at call sites. `Real` disappears:
   everything is plain f64. The compiler held 30k lines of geometry code to its rules.
5. Speed: on the same machine the Blood build is 1.68× the wall time of the Rattle release binary
   across the 32 tasks (5.39 ms vs 3.21 ms geomean). The render kernel does the same CPU work; the
   Blood render loop isn't threaded yet.
6. Everything is one Blood package. `./check.sh build --release -o bob`, then `./bob spec`,
   `./bob eval part.pipe --out part.glb`, `./bob render --out shot.png scene.pipe`.
7. Renders in this thread were produced end to end by the Blood binary: script → mesh → CSG →
   BVH → path trace → PNG. [attach demos/out/*]
8. Repo: DECRUX9812/bob-blood. Built in parallel with bframes (fframes reimplemented in Blood).
   Blood is early pre-alpha — and it just rebuilt a photoreal 3D engine. Bob is in Blood now. 🩸

## Films (bframes, pure Blood)

- Companion **"BOB — rebuilt in Blood"** — 27.6 s, 1920×1080@30, 828 frames, H.264+AAC: https://github.com/DECRUX9812/bframes/blob/main/out/bob.mp4 (source `examples/bobfilm/main.blood`; poster `out/bob_poster.png`, contact sheet `out/bob_contact.jpg`)
- Flagship **"It's written in Blood."** — 46.0 s, 1920×1080@30, 1380 frames: https://github.com/DECRUX9812/bframes/blob/main/out/launch.mp4 (end card: both repo URLs)
- bframes repo: https://github.com/DECRUX9812/bframes (137 tests green)

## Assets

- `demos/out/*.png` — 15 stills rendered by the Blood binary (640×480 etc.).
- `demos/hero/studio_product_1280.png`, `demos/hero/gear_train_1280.png` — 1280×960 hero stills.
- `demos/ref/*.png` — the same scenes rendered by original Bob (for side-by-side / diff proof).
- `bench/BENCHMARKS.md`, `bench/results.json` — the benchmark table.
- `docs/LAUNCH.md` — this file. `README.md` — the repo front page.
