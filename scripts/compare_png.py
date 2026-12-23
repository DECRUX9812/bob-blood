#!/usr/bin/env python3
"""Compare two PNGs byte-for-byte in pixels without external libraries.

Usage: python3 scripts/compare_png.py A.png B.png
Prints size, mean/max per-channel absolute difference and the share of channels > 8."""
import struct, sys, zlib

def read_png(p):
    d = open(p, "rb").read()
    i = 8; idat = b""
    while i < len(d):
        n = struct.unpack(">I", d[i:i+4])[0]; t = d[i+4:i+8]; c = d[i+8:i+8+n]; i += 12 + n
        if t == b"IHDR":
            w, h, bd, ct = struct.unpack(">IIBB", c[:10])
        elif t == b"IDAT":
            idat += c
    bpp = {0: 1, 2: 3, 4: 2, 6: 4}[ct]
    raw = zlib.decompress(idat); stride = w * bpp; rows = []; prev = bytearray(stride); o = 0
    for _ in range(h):
        f = raw[o]; o += 1; line = bytearray(raw[o:o+stride]); o += stride
        for x in range(stride):
            a = line[x-bpp] if x >= bpp else 0; b = prev[x]; cc = prev[x-bpp] if x >= bpp else 0
            if f == 1: line[x] = (line[x] + a) & 255
            elif f == 2: line[x] = (line[x] + b) & 255
            elif f == 3: line[x] = (line[x] + ((a + b) >> 1)) & 255
            elif f == 4:
                pp = a + b - cc; pa = abs(pp - a); pb = abs(pp - b); pc = abs(pp - cc)
                pr = a if pa <= pb and pa <= pc else (b if pb <= pc else cc)
                line[x] = (line[x] + pr) & 255
        rows.append(line); prev = line
    return w, h, ct, rows

def main():
    if len(sys.argv) != 3:
        print(__doc__); return 2
    a = read_png(sys.argv[1]); b = read_png(sys.argv[2])
    if a[:3] != b[:3]:
        print("size mismatch", a[:3], b[:3]); return 1
    w, h = a[0], a[1]
    d = [abs(x - y) for r1, r2 in zip(a[3], b[3]) for x, y in zip(r1, r2)]
    big = sum(1 for x in d if x > 8)
    print(f"{w}x{h}: mean |diff| = {sum(d)/len(d):.5f}/255, max = {max(d)}/255, >8 = {big/len(d)*100:.4f}%")
    return 0

if __name__ == "__main__":
    sys.exit(main())
