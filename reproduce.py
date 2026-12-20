"""Recompute the aggregate checks with the Python standard library."""
from collections import defaultdict
from pathlib import Path
import csv
import hashlib
import json
import random
from statistics import mean, quantiles

HERE = Path(__file__).resolve().parent


def read(name):
    with (HERE / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def prices():
    samples = defaultdict(dict)
    for row in read("monthly.csv"):
        key = row["month"]
        group = samples[row["sample"]]
        require(key not in group, "Repeated sample month")
        group[key] = row
    common = sorted(samples["common"])
    calendar = [12 * int(m[:4]) + int(m[5:]) for m in common]
    starts = [i for i in range(len(calendar)-2) if calendar[i+2]-calendar[i] == 2]
    require(len(starts) == 15 and len(common) == 21, "Unexpected calendar")
    rng = random.Random(2)
    draws = [[rng.choice(starts) for _ in range(7)] for _ in range(10000)]
    print("Sample / contracts / months / mean gaps in pp, ATM, twice digital, strike")
    for sample, rows in samples.items():
        n = sum(int(r["contracts"]) for r in rows.values())
        means = []
        checks = []
        for field in ("atm", "twice_digital", "strike"):
            v = [float(rows[m][field]) for m in sorted(rows)]
            means.append(round(mean(v), 4))
            omitted = [mean(v[:i] + v[i+1:]) for i in range(len(v))]
            check = [field, sum(x > 0 for x in v), round(min(omitted), 4), round(max(omitted), 4)]
            if sample == "common":
                totals = [sum(v[i:i+3]) for i in range(len(v)-2)]
                simulated = [sum(totals[i] for i in d)/21 for d in draws]
                q = quantiles(simulated, n=1000, method="inclusive")
                check.extend([round(q[24], 4), round(q[974], 4)])
            checks.append(check)
        print(sample, n, len(rows), *means)
        if sample in ("common", "selected", "cutoff_full", "cutoff_selected"):
            print("  Positive months, omission range, optional block range", checks)
        if sample == "selected":
            require(n == 11 and all(c[3] < 0 for c in checks), "Check selected sample")
        if sample == "cutoff_selected":
            require(checks[1][3] > 0, "Check cutoff omission sensitivity")


def rankings():
    groups = defaultdict(list)
    for r in read("daily.csv"):
        groups[r["window"], r["venue"]].append(r)
    print("Window / venue / all / matched / full / narrowest / reversed")
    for (window, venue), rows in sorted(groups.items()):
        counts = [sum(int(r[k]) for r in rows) for k in
                  ("all_cycles", "matched", "full_depth", "narrowest", "reversed")]
        require(len(rows) == 11 and counts == sorted(counts, reverse=True), "Invalid totals")
        print(window, venue, *counts)
        if (window, venue) == ("five", "hyperliquid"):
            require(counts == [15157, 9229, 2488, 1562, 1454], "Ranking mismatch")
            rates = [int(r["reversed"])/int(r["narrowest"]) for r in rows if int(r["narrowest"])]
            print("  Cycle-weighted and equal-day shares", counts[-1]/counts[-2], mean(rates))
    for file in ("depth.csv", "sizes.csv", "turnover.csv"):
        print(file, "(reported summaries)")
        print((HERE / file).read_text().strip())


if __name__ == "__main__":
    try:
        for line in (HERE / "SHA256SUMS").read_text().splitlines():
            digest, name = line.split("  ")
            require(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == digest, name)
        meta = json.loads((HERE / "PREREG.freeze.json").read_text())
        require(hashlib.sha256((HERE / "PREREG.md").read_bytes()).hexdigest() == meta["prereg_sha256"], "Protocol changed")
        prices()
        rankings()
        import runpy
        runpy.run_path(str(HERE / "additional/check.py"))
    except Exception as error:
        raise SystemExit(f"STOP: {error}")
