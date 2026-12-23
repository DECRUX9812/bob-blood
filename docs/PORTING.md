# Bob → Blood port: rules for every subagent

We are rebuilding **Bob** (a 3D modeling + path-tracing engine, written in the
"Rattle" language, `reference/bob-src/src/*.rt`) as a **Blood** package.

- Project root: `/home/decrux/projects/bob-blood`
- Rattle source to port: `reference/bob-src/src/<mod>.rt` (+ `reference/bob-src/kernel/src/lib.rt`)
- Blood language cards: `docs/guides/{language,std,ownership,effects,bytes,traps,style}.txt`
  (read `language.txt`, `std.txt`, `traps.txt` before writing code).
- Real Blood code to imitate: `/home/decrux/projects/ironblood/main.blood`, `/home/decrux/projects/bloodtype/main.blood`
- Compile gate: `cd /home/decrux/projects/bob-blood && ./check.sh check` (fast). `./check.sh build` for the binary.
- Your file: `src/<mod>.blood` with `namespace bob.<mod>`.

Every Rattle module `x.rt` becomes Blood file `src/x.blood`, namespace `bob.x`.
Rattle `crate::math::V3` → Blood `bob.math.V3`. There are NO imports: write full paths.

## Blood syntax in one breath (vs Rattle/Rust)

```blood
namespace bob.math

@derive(Copy)
pub struct V3 { pub x: f64, pub y: f64, pub z: f64 }

pub fn V3.add(a: V3, b: V3) -> V3 { V3 { x: a.x + b.x, y: a.y + b.y, z: a.z + b.z } }

pub fn v3(x: f64, y: f64, z: f64) -> V3 { V3 { x: x, y: y, z: z } }
```

- `let` is ALWAYS mutable; `let mut x` is a syntax error. `let x: u64 = 0`.
- Methods: no `impl`/`self`. A method is a free fn whose name is `Type.method` and
  whose first parameter is the receiver with a normal name:
  `pub fn V3.dot(a: V3, b: V3) -> f64 { ... }`, called as `a.dot(b)`.
- Structs: every field accessed across modules must be `pub`. Literals `V3 { x, y, z }`.
- Enums: declare `pub enum Value { Num(f64), Str(str), Nil }`; construct `Value.Num(1.0)`
  or `.Num(1.0)` where the type is known; match with `.Num(v) => ...`.
  Multi-field variants use braces: `Shape.Line { a, b }`.
- NO `as` casts. Use `.to_u64() .to_i64() .to_u32() .to_u8() .to_f32() .to_f64()`
  (on integers/floats). f64→int is a helper you may define in `bob.conv` or adapt.
  `usize` → write `u64` (Vec indices are `u64`).
- NO operator overloading. `+ - * / %` work on numbers only. For structs define/use
  methods: `a.add(b)`, `a.sub(b)`, `a.mul(s)`, `a.neg()`, `a.scale(...)` (keep Rattle's
  `V3::add/sub/mul/hadamard/neg/dot/cross/len/...` method names as `V3.add` etc.).
- Floats: `std.f64.sqrt(x) sin cos tan asin acos atan atan2 exp ln pow powi floor ceil round
  trunc abs min max fract rem_euclid is_nan is_finite signum` (functions, first arg x).
  `x % y` is fine for `%`. Math constants: `std.f64.pi`? check; else literal.
- `Real` (Rattle wrapper) DOES NOT EXIST in Blood: replace every `Real` with `f64`,
  `rl(x)`/`Real(x)` with `x`, `x.get()` with `x`, and `Real::of_int(n)` with `n.to_f64()`.
  Arithmetic `+ - * /` is plain f64 arithmetic. NaN is allowed.
- `String` → `str`. `&str` → `str`. Format with `"$x and ${a + b}"` interpolation.
  Build with `s.push(part)`; `std.text.join(vec_of_str, ",")`. No `format!`/`write!`.
  `s.len()` (bytes), `s.split(sep) -> Vec<str>`, `s.lines()`, `.trim()`, `.starts_with`, `.find` (fails NotFound).
- `&[T]` / `&Vec<T>` → `[T]` or `Vec<T>` (params borrow by default).
- Mutation of a parameter: declare `mut v: Vec<T>` and call `f(mut v)` at call sites.
  (Receiver of a method that mutates is `mut` automatically: `pub fn Mesh.add_face(mut m: Mesh, ...)`? no — receiver mutation is automatic at call sites in Blood; write the parameter as `mut m: Mesh`.)
- Ownership: values are affine — passing a non-Copy value MOVES it unless the fn's param
  borrows (default). `x.clone()` copies (built-in, do not derive Clone). `for x in v`
  borrows; `for x in move v` consumes; `v[i]` reads.
- `Option<T>`: `.Some(v)` / `.None`. `if x is .Some(v) { }`,
  `let .Some(v) = x else { return ... }`, `match x { .Some(v) => ..., .None => ... }`.
  `??` gives a default; `?` propagates when the fn returns Option/Result.
  No bare `Some(x)`.
- Failures: `fn f() -> T fails { E }`; `fail .Variant { .. }`; `try { .. } catch { .. }`.
  If a helper can fail, declare `fails { ... }` and propagate with `?`. For a simple
  trap/abort use `std.os.Libc` printing? Prefer returning Option.
- Loops: `for i in 0..n { }`, `for i in 0..=n`, `while cond { }`, `loop { ... break }`.
  There is no `for i in 1..n { continue }` issue; just don't use C-style `for`.
- Closures exist only as inline literals `.for_each { x => ... }` / `.map { x => ... }`.
  When Rattle passes a closure around or uses iterator chains, REWRITE as a loop in Blood.
- `if`/`match` are expressions (no `?:`; Rattle `a if c else b` is Rust-ish anyway).
- `macro_rules!` — do NOT copy macros; expand them by writing ordinary functions.
- `#[inline]`, `#[derive(...)]`, `ensures`, `requires`, `ghost`, `#[total]` — DROP them.
  (Keep `@derive(Copy)` only for small POD structs.)
- `Arc<T>` → `Box<T>` (or clone). References `&T`, `&mut T` → plain `T` / `mut T`.
- Tuple `(A, B)` and `.0`/`.1` exist. Fixed arrays `[T; N]` exist (index by `u64`).
- `enum` with data + `match` works; `if x is .Variant` works.
- Tests: `test "name" { assert cond }` at bottom of file if you want; `./check.sh test`.
- `std.Map<K,V>` (insertion ordered), `std.Set<T>` exist; `.get_view(k)`.
- f64 formatting: `"$x"` calls Show; you may need `std.text.push_u64(mut s, n)`
  or a helper for decimal output (see `num.rt` port).

## Modules already decided

| Rattle file | Blood file | Notes |
|---|---|---|
| (conv.rt, real.rt, at.rt) | `src/conv.blood` | `Real` disappears; conv = saturating cast helpers (`sat_i64(f64) -> i64`, `sat_u64`, `sat_f32`, `f64_of_u64`, `f64_of_i64`), `at.rt` needs nothing (Blood `v[i]` traps on OOB already: replace `.at(i)` → `v[i]`, `.span(a,b)` → slice/s[i], `span_mut` → `v.slice_mut(a,b)`) |
| `math.rt` | `src/math.blood` | V3, Mat, Rng |
| `text.rt` | `src/text.blood` | string helpers |
| `num.rt` | `src/num.blood` | float↔decimal |
| `packed.rt` | `src/packed.blood` | REPLACE deflate: generate plain string constants from `reference/bob-src/src/spec.txt` + `anim.txt` with a small script; expose `spec_text() -> str`, `anim_text() -> str` |
| `kernel/src/lib.rt` | `src/kernel.blood` | `is_closed(tris: [ [u32;3] ], vertex_count: u32) -> bool`, `glb(json: Vec<u8>, bin: Vec<u8>) -> Option<Vec<u8>>`; skip `ensures` |
| `mesh.rt` | `src/mesh.blood` | Mesh, Material, More, primitives |
| `csg.rt` | `src/csg.blood` | BSP CSG, welding, T-junction repair |
| `ops.rt` | `src/ops.blood` | bevel, shell, subsurf, patterns, placement |
| `inset.rt` | `src/inset.blood` | flat sides, inset |
| `decimate.rt` | `src/decimate.blood` | edge-collapse decimation |
| `uv.rt` | `src/uv.blood` | UVs + PNG textures |
| `rig.rt` | `src/rig.blood` | skeletons/skinning |
| `anim.rt` | `src/anim.blood` | easing/paths/cycles |
| `export.rt` | `src/export.blood` | STL/OBJ/GLB/PNG writers |
| `render.rt` | `src/render.blood` | path tracer |
| `lang.rt` | `src/lang.blood` | Bob-Pipe parser + evaluator |
| `cli.rt` | `src/cli.blood` | CLI verbs |

## Workflow for a subagent

1. Read `docs/guides/language.txt`, `std.txt`, `traps.txt`; skim `ironblood/main.blood`.
2. Read your `reference/bob-src/src/<mod>.rt` COMPLETELY (in chunks) before writing.
3. Write `src/<mod>.blood`, faithful to the Rattle algorithms. Keep function/type names
   (turned into Blood methods) so the call graph still lines up. Prefer fewer, working
   functions over many uncompiled ones; do not silently drop features — list anything
   you leave out in your final report.
4. Run `./check.sh check`, fix errors in YOUR file. Errors about other modules'
   missing namespaces are expected until the swarm finishes: ignore those (but make
   sure your own file has no syntax errors and no errors that are caused by your
   code). You may create tiny throwaway tests in `/tmp` (separate package) to check
   an isolated algorithm.
5. Report: file size, what works, what was left out, known issues.

Do not edit files other than `src/<mod>.blood` (and scratch in /tmp).
