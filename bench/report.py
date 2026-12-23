#!/usr/bin/env python3
"""Merge bench/results.json (our run: Bob vs bob-blood) with Bob's published
Blender/Sculta numbers (reference/bob-src/bench/results/blender.json) into
bench/BENCHMARKS.md."""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def gm(xs):
    xs = [x for x in xs if x and x > 0]
    return math.exp(sum(math.log(x) for x in xs) / len(xs)) if xs else float("nan")

def main():
    ours = json.load(open(os.path.join(HERE, "results.json")))
    ref = json.load(open(os.path.join(ROOT, "reference/bob-src/bench/results/blender.json")))
    tasks_ref = ref.get("tasks", {})
    L = []
    L.append("# bob-blood benchmarks (same 32-part set as Bob)\n")
    L.append("Engine | source | binary\n--- | --- | ---")
    L.append("Bob | Rattle | reference/bob-src/dist/bob-linux-x86_64 (1,163,344 B)")
    L.append("bob-blood | Blood | ./bob (built by `blood build`)\n")
    n = ours["tasks"]; m = ours["match"]
    L.append(f"- Tasks: **{n}**; port reports identical parts (faces, watertight, genus, volume ±0.5%): **{m}/{n}**")
    if ours.get("geomean_slowdown_port_vs_ref"):
        L.append(f"- Whole-process wall time, median of 5: Bob {ours['ref_geomean_ms']:.2f} ms geomean, bob-blood {ours['port_geomean_ms']:.2f} ms geomean → bob-blood is **{ours['geomean_slowdown_port_vs_ref']:.2f}x** the time of Bob (geomean)")
    L.append("")
    L.append("| Task | Bob ms | bob-blood ms | ratio | match | watertight | faces | volume |")
    L.append("|---|---:|---:|---:|---|---|---|---:|")
    for r in ours["rows"]:
        b = r.get("ref", {}); p = r.get("port", {})
        bm = b.get("ms"); pm = p.get("ms")
        ratio = f"{pm / bm:.2f}" if bm and pm else ""
        rep = p.get("report") or {}
        parts = rep.get("parts", {})
        wt = "ok" if parts and all(x.get("watertight") for x in parts.values()) else "?"
        faces = sum(x.get("faces", 0) for x in parts.values())
        # final part volume = last part in report order
        vol = list(parts.values())[-1].get("volume") if parts else None
        L.append(f"| {r['task']} | {bm if bm is not None else '?'} | {pm if pm is not None else '?'} | {ratio} | {'yes' if r['match'] else 'NO'} | {wt} | {faces} | {vol if vol is not None else '?'} |")
    L.append("")
    if tasks_ref:
        L.append("Published Bob-vs-Blender-vs-Sculta figures for the same tasks are in `reference/bob-src/bench/results/BLENDER.md`.\n")
    open(os.path.join(HERE, "BENCHMARKS.md"), "w").write("\n".join(L) + "\n")
    print("wrote bench/BENCHMARKS.md")

if __name__ == "__main__":
    main()
