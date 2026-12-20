"""Recompute the December diagnostics from month and day summaries."""
from pathlib import Path
import csv
from statistics import mean, median


def rows(name):
    with (Path(__file__).parent / (name + ".csv")).open() as f:
        return list(csv.DictReader(f))


def totals(data, keys):
    return [sum(int(r[k]) for r in data) for k in keys.split()]


def check(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label} changed: {actual}")
    print(label, actual)


paired = rows("paired")
for name, expected in [
    ("other", [57, 11, 0.81, 0.40, -3.40]),
    ("fixed", [62, 20, 0.87, 0.56, -3.83, 0.61, 0.76]),
    ("fixed_selected", [7, 7, -1.93, -1.10, -6.55, -1.23, -0.67]),
]:
    group = [r for r in paired if r["sample"] == name]
    keys = ["atm", "twice", "strike"]
    if name != "other":
        keys.extend(["trade_only", "refit"])
    check(name, totals(group, "n") + [len(group)] +
          [round(mean(float(r[k]) for r in group), 2) for k in keys], expected)
selected = [r for r in paired if r["sample"] == "fixed_selected"]
ages = [int(r["age_seconds"]) for r in selected]
check("Age seconds", [min(ages), median(ages), max(ages)], [20, 1346, 3281])
check("Refit excluding January 2025",
      round(mean(float(r["refit"]) for r in selected if r["month"] != "2025-01"), 2), 0.54)
windows = rows("windows")
check("Joint months and minute/day print counts", [len(windows)] +
      totals(windows, "touch_min put_min touch_day put_day"), [11, 1, 0, 11, 11])
breach = rows("breach")
check("Open and turnover threshold counts", totals(breach, "open min59 hour"), [56, 29, 29])
check("Equal-month percentage", round(100 * mean(int(r["hour"]) / int(r["open"])
      for r in breach), 1), 66.9)
check("After June 2026", totals([r for r in breach if r["month"] > "2026-06"],
      "open hour"), [18, 0])
check("Selected turnover before and after removing largest trade",
      [[r["month"], round(float(r["selected_usd"])), round(float(r["without_largest"]))]
       for r in breach if r["selected_usd"]], [["2025-11", 43708, 35364], ["2026-03", 11293, 9908]])
check("Prior hour and zero delays", totals(rows("prior"), "above_or_equal below missing zero_delay"),
      [30, 22, 4, 7])
counts = totals(rows("timestamps"), "matched strict deep tight reversed pm_late hl_late")
check("Timing and ranking counts", counts, [9229, 6056, 1824, 1040, 970, 3172, 1])
check("Strict reversal percentage", round(100 * counts[4] / counts[3], 1), 93.3)
