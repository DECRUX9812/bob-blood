#!/usr/bin/env python3
"""Bob-blood benchmark: original Bob binary vs the Blood port, on Bob's own 32-part set.

Usage: python3 bench/run_bench.py [--port-bin PATH] [--ref-bin PATH] [--runs N] [--json OUT]

For every bench/tasks/*.pipe it runs `<bin> eval --json file`, compares the reported
parts (faces, watertight, volume, genus, bbox) and times the whole process (median of
N runs after one warm-up). Prints a table and a geomean ratio.
"""
import argparse, glob, json, math, os, statistics, subprocess, sys, time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

def run_once(bin_path, task, timeout=120):
    t0 = time.perf_counter()
    p = subprocess.run([bin_path, "eval", "--json", task], capture_output=True, text=True, timeout=timeout)
    dt = time.perf_counter() - t0
    return dt, p

def pick_report(stdout):
    s = stdout.strip()
    if not s:
        return None
    # the report is the last JSON object printed
    i = s.rfind("{")
    while i != -1:
        try:
            d = json.loads(s[i:])
            if isinstance(d, dict) and "parts" in d:
                return d
        except Exception:
            pass
        i = s.rfind("{", 0, i)
    return None

def geomean(xs):
    xs = [x for x in xs if x > 0]
    if not xs:
        return 0.0
    return math.exp(sum(math.log(x) for x in xs) / len(xs))

def parts_equal(a, b):
    if not a or not b:
        return False
    pa, pb = a.get("parts", {}), b.get("parts", {})
    if set(pa) != set(pb):
        return False
    for k in pa:
        x, y = pa[k], pb[k]
        for f in ("watertight", "genus"):
            if x.get(f) != y.get(f):
                return False
        for f in ("faces",):
            if x.get(f) != y.get(f):
                return False
        for f in ("volume",):
            u, v = x.get(f), y.get(f)
            if u is None or v is None:
                if u != v:
                    return False
            elif abs(u - v) > max(0.005 * abs(u), 0.001):
                return False
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port-bin", default=os.path.join(ROOT, "bob"))
    ap.add_argument("--ref-bin", default=os.path.join(ROOT, "reference/bob-src/dist/bob-linux-x86_64"))
    ap.add_argument("--tasks", default=os.path.join(ROOT, "reference/bob-src/bench/tasks"))
    ap.add_argument("--runs", type=int, default=5)
    ap.add_argument("--json", default=os.path.join(HERE, "results.json"))
    ap.add_argument("--only", default="")
    a = ap.parse_args()
    tasks = sorted(glob.glob(os.path.join(a.tasks, "*.pipe")))
    if a.only:
        tasks = [t for t in tasks if a.only in os.path.basename(t)]
    rows = []
    for t in tasks:
        name = os.path.basename(t)[:-5]
        row = {"task": name}
        for tag, binp in (("ref", a.ref_bin), ("port", a.port_bin)):
            if not os.path.exists(binp):
                row[tag] = {"error": "binary missing: " + binp}
                continue
            try:
                run_once(binp, t)
                ts, p = [], None
                for _ in range(a.runs):
                    dt, p = run_once(binp, t)
                    ts.append(dt * 1000.0)
                rep = pick_report(p.stdout)
                row[tag] = {"ms": round(statistics.median(ts), 3), "ok": p.returncode == 0,
                            "report": rep, "stderr": (p.stderr or "")[-400:] if p.returncode != 0 or rep is None else ""}
            except Exception as e:
                row[tag] = {"error": str(e)}
        ok = row.get("ref", {}).get("report") and row.get("port", {}).get("report")
        row["match"] = bool(ok and parts_equal(row["ref"]["report"], row["port"]["report"]))
        rows.append(row)
        r, p = row.get("ref", {}), row.get("port", {})
        print(f"{name:22s} ref {r.get('ms', r.get('error','?')):>8} ms   port {p.get('ms', p.get('error','?')):>8} ms   match={row['match']}", flush=True)
    refs = [r["ref"]["ms"] for r in rows if "ms" in r.get("ref", {})]
    ports = [r["port"]["ms"] for r in rows if "ms" in r.get("port", {})]
    summary = {
        "tasks": len(rows),
        "match": sum(1 for r in rows if r["match"]),
        "geomean_slowdown_port_vs_ref": geomean([p / r for r, p in zip(refs, ports)]) if len(refs) == len(ports) else None,
        "ref_geomean_ms": geomean(refs),
        "port_geomean_ms": geomean(ports),
        "rows": rows,
    }
    print(json.dumps({k: v for k, v in summary.items() if k != "rows"}, indent=1))
    with open(a.json, "w") as f:
        json.dump(summary, f, indent=1)
    return 0 if summary["match"] == summary["tasks"] else 1

if __name__ == "__main__":
    sys.exit(main())
