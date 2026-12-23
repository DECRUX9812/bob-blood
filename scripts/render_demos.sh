#!/bin/sh
# Render the showcase set with the given bob binary: ./scripts/render_demos.sh [BIN] [OUTDIR] [EXAMPLES_DIR]
# Used for the launch: every PNG is produced end-to-end by the binary (script -> mesh -> path trace).
set -e
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
BIN="${1:-$ROOT/bob}"
OUT="${2:-$ROOT/demos/out}"
EX="${3:-$ROOT/reference/bob-src/examples}"
mkdir -p "$OUT"
for name in gear_train studio_product teapot material_spheres sneaker v8_engine night_skyline interior_table table_lamp acoustic_guitar; do
  f="$EX/$name.pipe"
  [ -f "$f" ] || continue
  echo "== $name"
  ( time "$BIN" render --out "$OUT/$name.png" "$f" ) 2>&1 | tail -4 || echo "FAILED $name"
done
