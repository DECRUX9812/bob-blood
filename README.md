# Bob, rebuilt in Blood

**Repo:** https://github.com/DECRUX9812/bob-blood · **Sibling launch:** [bframes](https://github.com/DECRUX9812/bframes) — *"fframes, but in Blood."* A programmatic video framework rewritten 100% in Blood (137 tests green), which rendered the dual-launch films: flagship **["It's written in Blood."](https://github.com/DECRUX9812/bframes/blob/main/out/launch.mp4)** (46 s, 1080p@30, original Blood score + narrator) and companion **["BOB — rebuilt in Blood"](https://github.com/DECRUX9812/bframes/blob/main/out/bob.mp4)** (27.6 s, 1080p@30, this port's renders as the picture; [poster](https://github.com/DECRUX9812/bframes/blob/main/out/bob_poster.png)).

**Bob** ([github.com/Bndrwe/bob](https://github.com/Bndrwe/bob)) is a 3D modeling, lighting and
rendering engine for AI agents: one 1.16 MB static binary that reads a short `.pipe` script and
hands back geometry, pictures and video. It is written in Rattle.

This repository is a port of Bob to **Blood** ([blood-lang.org](https://blood-lang.org/)) — the
memory-safe, no-GC, typed-effects language — rebuilt end to end: language front end, CSG kernel,
primitives, modeling operators, decimation, UVs, rigs, animation, exporters and the physically
based path tracer.

```
30,708 lines of Blood · 20 modules · 32/32 benchmark parts match · STL and OBJ exports byte-identical
to Bob · path-traced PNGs visually identical to Bob's · ./bob spec, eval, render, inspect all work
```

## Quick start

The Blood compiler is pre-alpha (`blood` on PATH, LLVM/clang 21). `./check.sh` wires it up:

```sh
./check.sh check                 # typecheck + ownership, clean
./check.sh test                  # unit tests inside the modules
./check.sh build --release -o bob
./bob version
./bob spec                        # the Bob-Pipe language, from the Blood binary
./bob eval bench/tasks/gear_blank.pipe --out gear.glb
./bob render --out studio.png reference/bob-src/examples/studio_product.pipe
```

## What is in the port

| Blood file | Rattle source | lines | what it does |
|---|---|---:|---|
| `src/math.blood` | `math.rt` | 733 | `V3`, affine `Mat`, PCG32/Sobol `Rng`, sort helpers |
| `src/conv.blood` | `conv.rt`, `real.rt` | 48 | saturating float→int conversions (`Real` is gone: plain `f64`) |
| `src/text.blood` | `text.rt` | 514 | string building, quoted printing, word helpers |
| `src/num.blood` | `num.rt` | 643 | exact decimal parse/print of `f64` by integer arithmetic |
| `src/packed.blood` | `packed.rt` | 184 | the built-in `spec` / `anim` texts (raw strings, no deflate) |
| `src/kernel.blood` | `kernel/src/lib.rt` | 144 | closed-solid checker, GLB container |
| `src/mesh.blood` | `mesh.rt` | 2694 | `Mesh`, `Material`, `More`, primitives, diagnostics, welding |
| `src/csg.blood` | `csg.rt` | 4227 | exact local CSG + BSP fallback, T-junction repair |
| `src/ops.blood` | `ops.rt` | 3025 | bevel, shell, offset, subsurf, mirrors, arrays, deform, … |
| `src/inset.blood` | `inset.rt` | 387 | flat sides, insets |
| `src/decimate.blood` | `decimate.rt` | 591 | quadric-error edge-collapse decimation |
| `src/uv.blood` | `uv.rt` | 614 | UVs, PNG decode (inflate), texture shrinking |
| `src/rig.blood` | `rig.rt` | 866 | skeletons, poses, linear-blend skinning |
| `src/anim.blood` | `anim.rt` | 440 | easing, paths, cycles, mesh motion recovery |
| `src/export.blood` | `export.rt` | 2520 | STL, OBJ, 3MF, glTF binary, PNG/GIF/y4m writers |
| `src/render.blood` | `render.rt` | 4110 | BVH, GGX/glass/SSS BSDF, lights, sky, shaders, denoise |
| `src/lang.blood` | `lang.rt` | 6723 | Bob-Pipe tokenizer, parser, evaluator, scene |
| `src/cli.blood` | `cli.rt` | 2238 | the `bob` command line, batch/variants, JSON report |
| `src/main.blood` | `main.rt` | 7 | `provide { std.sys.Host } { bob.cli.run() }` |

The Rattle source is kept in `reference/bob-src/` for side-by-side reading.

## Benchmarks — Bob's own 32-part set

Run with `python3 bench/run_bench.py --runs 5` (same machine, same tasks, median of 5 after
warm-up) against the original Bob release binary, then `python3 bench/report.py` for
`bench/BENCHMARKS.md`.

| Metric | Result |
|---|---|
| Parts identical to Bob (faces, watertight, genus, volume ±0.5%) | **32 / 32** |
| Whole-process wall time, geomean | Bob 3.21 ms · bob-blood 5.39 ms (**1.68×**) |
| Binary | Bob 1,163,344 B · bob-blood 1,718,672 B |
| Exports | STL, OBJ **byte-identical** to Bob; GLB JSON identical, buffer differs at float rounding |
| Path-traced PNG (`studio_product`, 640×480, 128 spp) | mean channel difference **0.008 / 255**, max 12 on 0.0004 % of channels |
| `examples/*.pipe` geometry vs Bob | **37 / 40** identical; 3 differ by <8 faces on 1000+ face parts (same volume) |

Bob's published comparison against Blender and Sculta for the same tasks is in
`reference/bob-src/bench/results/BLENDER.md` (186.9× geomean over Blender, 1.83× over Sculta).

## How it was built

A swarm of parallel subagents ported one Rattle module each against `docs/PORTING.md`, then a
debug pass fixed the integration bugs (argv handling in `cli.blood`, a single mistranslated
pattern-match in `lang.blood`'s tool argument handling that emptied every `cut`/`add` tool list).
Blood's rules drove most of the translation:

- `Real` → `f64`; `Real`'s `MaybeNan` wrapper disappears.
- No `impl`, `self`, traits or operator overloading: `V3.add`, `V3.sub`, `.dot`, `.cross` are
  plain methods; type names prefix them (`pub fn V3.add(a: V3, b: V3) -> V3`).
- No `as`: explicit `.to_u64()` / saturating helpers in `bob.conv`.
- `String` → `str`, `usize` → `u64`, `Arc` → `Box`, closures/iterator chains/macros expanded to
  loops and ordinary functions.
- Rattle's index proofs and contracts dropped: Blood's `v[i]` is bounds-checked at run time.

## Known differences

- The Blood path tracer is single-threaded (`threads=4` in the log); Bob's renderer uses 10
  threads here. Same CPU work, ~5× wall on a full render. Everything else is wall-clock close.
- `packed.blood` embeds `spec.txt` and `anim.txt` as raw strings instead of Rattle's
  deflate-compressed table (same text, 21,798 bytes).
- Three large examples (`bicycle`, `character_real`, `v8_engine`) produce a handful of extra or
  missing faces on one part each, with equal volume.

## Demos

15 stills rendered end to end by the Blood binary live in `demos/out/`; `demos/ref/` holds the same
scenes rendered by original Bob, compared with `scripts/compare_png.py`:

| scene | Blood vs Bob PNG (mean abs diff / 255) | max |
|---|---:|---:|
| acoustic_guitar | 0.00025 | 1 |
| bicycle | 0.00698 | 61 |
| gear_train | 0.01033 | 27 |
| interior_table | 0.01334 | 48 |
| material_spheres | 0.00070 | 1 |
| night_skyline | 0.00511 | 1 |
| office_chair | 0.00025 | 1 |
| pond | 0.00059 | 2 |
| rounded_edges | 0.00081 | 2 |
| shader_showcase | 0.00014 | 1 |
| sneaker | 0.00029 | 1 |
| studio_product | 0.00814 | 12 |
| table_lamp | 0.00017 | 1 |
| teapot | 0.00010 | 1 |
| v8_engine | 0.00018 | 1 |

Renders: `./scripts/render_demos.sh ./bob demos/out`. Two 1280×960 launch hero stills rendered by
the Blood binary are in `demos/hero/` (`studio_product_1280.png`, `gear_train_1280.png`).
`interior_table.pipe` asks for 256 spp and took ~17 min single-threaded (2m20s for Bob on 10 threads).
