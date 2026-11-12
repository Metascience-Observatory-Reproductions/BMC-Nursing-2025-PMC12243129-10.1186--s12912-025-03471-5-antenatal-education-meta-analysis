"""Regenerate Table 2 of Mohammed et al. (BMC Nursing 2025; 24: 895) with NumPy's legacy generator.

    np.random.seed(42)
    effect_size = np.random.normal(0.75, 0.1, 20)    # Table 2 "effect size": 3 decimals, truncated
    variance = np.random.uniform(0.005, 0.015, 20)   # close to Table 2 "variance" (see below)

The "effect size" column is the claim: every cell must equal the generated value cut to three
decimals, or the script exits 1. The "variance" column is reported but not claimed: the same
stream's next 20 draws are printed beside it, and the script counts how many cells equal them
rounded to the printed precision.

Writes compare.csv (published, generated = the generator's exact output, diff = published -
generated). NumPy only.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
assert len(rows) == 20

np.random.seed(42)
effect_size = np.random.normal(0.75, 0.1, 20)   # stream positions 0-19 (standard normals)
variance = np.random.uniform(0.005, 0.015, 20)  # stream positions 20-39 (uniform doubles)


def decimals(text):
    return len(text.split(".")[1]) if "." in text else 0


def truncate(x, nd):
    return np.floor(x * 10**nd + 1e-9) / 10**nd


def diff(pub, gen):
    d = pub - gen
    return "0" if d == 0 else f"{d:.2e}"


out = []
es_ok = var_round = 0
var_miss = []
for i, r in enumerate(rows):
    es_pub, v_pub = float(r["effect size"]), float(r["variance"])
    nd_es, nd_v = decimals(r["effect size"]), decimals(r["variance"])
    es_ok += abs(truncate(effect_size[i], nd_es) - es_pub) < 1e-9
    if abs(round(variance[i], nd_v) - v_pub) < 1e-9:
        var_round += 1
    else:
        var_miss.append(f'{r["study"]} {r["variance"]} (generated {variance[i]:.5f})')
    out.append({
        "row": i + 1,
        "study": r["study"],
        "effect_size_published": r["effect size"],
        "effect_size_generated": repr(float(effect_size[i])),
        "effect_size_diff": diff(es_pub, float(effect_size[i])),
        "variance_published": r["variance"],
        "variance_generated": repr(float(variance[i])),
        "variance_diff": diff(v_pub, float(variance[i])),
    })

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print("Table 2, seed 42, NumPy legacy RandomState")
print(f"  effect size (normal(0.75, 0.1), draws 0-19, cut to 3 decimals): {es_ok} of 20 cells reproduced")
print(f"  variance (not claimed; uniform(0.005, 0.015), draws 20-39, rounded as printed): "
      f"{var_round} of 20 cells equal")
for m in var_miss:
    print(f"    differs: {m}")
print(f"\n{es_ok} of 20 claimed cells reproduced.")
sys.exit(0 if es_ok == 20 else 1)
