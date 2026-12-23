#!/usr/bin/env python3
"""Convert PNG stills to headerless raw RGB24 (w*h*3 bytes, row-major, no padding).
Usage: python3 scripts/png_to_raw.py OUTDIR NAME.png [NAME2.png ...]
Writes OUTDIR/<name>.rgb and prints a bob_spec.txt line: name w h"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from compare_png import read_png

def main():
    outdir = sys.argv[1]
    os.makedirs(outdir, exist_ok=True)
    lines = []
    for p in sys.argv[2:]:
        w, h, ct, rows = read_png(p)
        if ct != 2:
            raise SystemExit(f"{p}: colour type {ct} is not RGB (2)")
        name = os.path.splitext(os.path.basename(p))[0]
        with open(os.path.join(outdir, name + ".rgb"), "wb") as f:
            for r in rows:
                f.write(bytes(r))
        lines.append(f"{name} {w} {h}")
        print(f"{name} {w} {h}", file=sys.stderr)
    print("\n".join(lines))

if __name__ == "__main__":
    main()
