"""Consistency checks for Table 2, Fig. 3 and the reported meta-analysis statistics of
Mohammed et al. (BMC Nursing 2025; 24: 895). Needs numpy and scipy.

Inputs: table2.csv (Table 2), fig3_forest_plot.csv (the numbers printed in Fig. 3), and
supplementary1_studies.csv (design, sample size and results summary of each study, from
Supplementary Material 1, 12912_2025_3471_MOESM1_ESM.docx).
"""
import csv
import itertools
from pathlib import Path

import numpy as np
from scipy import optimize, stats

HERE = Path(__file__).resolve().parent
t2 = list(csv.DictReader(open(HERE / "table2.csv", encoding="utf-8")))
fp = list(csv.DictReader(open(HERE / "fig3_forest_plot.csv", encoding="utf-8")))
sup = list(csv.DictReader(open(HERE / "supplementary1_studies.csv", encoding="utf-8")))
study = [r["study"] for r in t2]
es = np.array([float(r["effect size"]) for r in t2])
v = np.array([float(r["variance"]) for r in t2])
mod = [r["moderator"] for r in t2]
k = len(es)

rs = np.random.RandomState(42)
es_gen = rs.normal(0.75, 0.1, 20)      # draws 0-19
u = rs.random_sample(20)               # draws 20-39 (uniform(0.005, 0.015) = 0.005 + 0.01 * u)
v_gen = 0.005 + 0.01 * u
Z95 = stats.norm.ppf(0.975)


def dersimonian_laird(y, vi):
    w = 1 / vi
    fe = np.sum(w * y) / w.sum()
    q = np.sum(w * (y - fe) ** 2)
    c = w.sum() - np.sum(w ** 2) / w.sum()
    tau2 = max(0.0, (q - (k - 1)) / c)
    ws = 1 / (vi + tau2)
    re = np.sum(ws * y) / ws.sum()
    se = np.sqrt(1 / ws.sum())
    i2 = max(0.0, (q - (k - 1)) / q) * 100
    return re, re - Z95 * se, re + Z95 * se, i2


def egger_p(y, vi):
    se = np.sqrt(vi)
    r = stats.linregress(1 / se, y / se)
    return 2 * stats.t.sf(abs(r.intercept / r.intercept_stderr), k - 2)


def begg(y, vi):
    """Rank correlation test (Begg & Mazumdar): Kendall's tau of standardized deviates vs variances."""
    w = 1 / vi
    fe = np.sum(w * y) / w.sum()
    t = (y - fe) / np.sqrt(vi - 1 / w.sum())
    return stats.kendalltau(t, vi)


def failsafe_n(y, vi):
    return (np.sum(y / np.sqrt(vi)) / stats.norm.ppf(0.95)) ** 2 - k


n = 0


def obs(title):
    global n
    n += 1
    print(f"\n{n}. {title}")


obs("Effect sizes: truncated, not rounded")
trunc = np.floor(es_gen * 1000 + 1e-9) / 1000
rnd = np.round(es_gen, 3)
print(f"   published = generated cut to 3 decimals: {int(np.sum(np.abs(trunc - es) < 1e-9))} of 20")
print(f"   published = generated rounded to 3 decimals: {int(np.sum(np.abs(rnd - es) < 1e-9))} of 20")
print(f"   mean of the 20 generated values {es_gen.mean():.4f}; of the 20 published values {es.mean():.4f}")

obs("Variance column follows the next 20 draws of the same stream")
r = stats.pearsonr(u, v)
print(f"   Pearson r between Table 2 variance and draws 20-39: {r.statistic:.4f}")
nd = [len(r_["variance"].split(".")[1]) for r_ in t2]
eq = [abs(round(v_gen[i], nd[i]) - v[i]) < 1e-9 for i in range(k)]
print(f"   variance = round(0.005 + 0.01 * u, printed decimals): {sum(eq)} of 20")
for i in range(k):
    if not eq[i]:
        print(f"     differs: {study[i]}: printed {t2[i]['variance']}, generated {v_gen[i]:.5f}")
print("   rngdetect screen of the variance column alone found no generator: screen/*.json ('hits': [])")
step = np.array([10.0 ** -d for d in nd])
for rule in ("round", "floor", "ceil"):
    lo = {"round": v - step / 2, "floor": v, "ceil": v - step}[rule]
    a_ub, b_ub = [], []
    for i in range(k):   # lo_i <= a + b * u_i < lo_i + step_i
        a_ub += [[1, u[i]], [-1, -u[i]]]
        b_ub += [lo[i] + step[i] - 1e-12, -lo[i]]
    res = optimize.linprog([0, 0], A_ub=a_ub, b_ub=b_ub, bounds=[(None, None)] * 2)
    print(f"   some a + b * u fits all 20 cells with {rule}(): {res.status == 0}")

obs("Fig. 3 confidence intervals are ordered exactly like draws 20-39")
half = np.array([(float(r_["ci_upper"]) - float(r_["ci_lower"])) / 2 for r_ in fp[:k]])
order = np.argsort(u)
monotone = all(half[order[j]] <= half[order[j + 1]] + 1e-12 for j in range(k - 1))
rho = stats.spearmanr(u, half).statistic
print(f"   CI half-width non-decreasing in u across all 20 studies: {monotone}; Spearman rho = {rho:.4f}")
print(f"   implied variance (half-width / 1.96)^2 ranges {((half / Z95) ** 2).min():.4f}-{((half / Z95) ** 2).max():.4f}")
for lab, y, vi in (("Table 2 values", es, v), ("generated values", es_gen, v_gen)):
    s = np.sqrt(vi)
    ok = sum(round(y[i] - Z95 * s[i], 2) == float(fp[i]["ci_lower"]) and
             round(y[i] + Z95 * s[i], 2) == float(fp[i]["ci_upper"]) for i in range(k))
    print(f"   Fig. 3 CI limits equal y +/- 1.96 sqrt(v) from the {lab}: {ok} of 20")
pt = sum(round(es[i], 2) == float(fp[i]["estimate"]) for i in range(k))
print(f"   Fig. 3 point estimates equal Table 2 effect sizes rounded to 2 decimals: {pt} of 20")

obs("Kendall's tau reported in the Results matches the unrounded generated values")
print("   paper: tau = 0.084, p = 0.631")
for lab, y, vi in (("generated (unrounded)", es_gen, v_gen), ("Table 2 as printed", es, v)):
    b = begg(y, vi)
    kt = stats.kendalltau(y, vi)
    print(f"   {lab}: rank test tau = {b.statistic:.4f}, p = {b.pvalue:.4f}; "
          f"tau(effect size, variance) = {kt.statistic:.4f}, p = {kt.pvalue:.4f}")

obs("Pooled effect and heterogeneity")
print("   paper: random-effects 0.73 [95% CI: 0.69, 0.77]; abstract: I² < 60%")
for lab, y, vi in (("Table 2 as printed", es, v), ("generated (unrounded)", es_gen, v_gen)):
    re, lo, hi, i2 = dersimonian_laird(y, vi)
    print(f"   {lab}: DerSimonian-Laird {re:.3f} [{lo:.3f}, {hi:.3f}], I² = {i2:.1f}%")

obs("Egger's test and fail-safe N are not reproduced by either set of values")
print("   paper: Egger p = 0.473; Rosenthal fail-safe N = 8,276")
for lab, y, vi in (("Table 2 as printed", es, v), ("generated (unrounded)", es_gen, v_gen)):
    print(f"   {lab}: Egger p = {egger_p(y, vi):.3f}; fail-safe N (one-tailed alpha 0.05) = {failsafe_n(y, vi):,.0f}")

obs("Text statements that agree with Table 2")
counts = {m: mod.count(m) for m in ("Face-to-Face", "Digital", "Hybrid")}
print(f"   moderator counts {counts} (text: face-to-face n = 8, digital n = 7, hybrid n = 5)")
print(f"   effect size range {es.min():.2f}-{es.max():.2f} (text: 0.56 to 0.91)")
hyb = es[[m == "Hybrid" for m in mod]]
print(f"   hybrid range {hyb.min():.2f}-{hyb.max():.2f} (text: 0.66 to 0.73)")

obs("Variances do not follow the sample sizes in Supplementary Material 1")
assert [r_["study"] for r_ in sup] == study, "Supplementary Material 1 lists the studies in Table 2's order"
print("   Supplementary Material 1 lists the 20 studies in the same order as Table 2")
N = np.array([int(r_["sample_size"]) for r_ in sup])
approx = 4 / N + es ** 2 / (2 * N)   # variance of an SMD with two equal arms of N/2
rs_ = stats.spearmanr(1 / N, v)
print(f"   Spearman rho between Table 2 variance and 1/N: {rs_.statistic:.3f} (p = {rs_.pvalue:.2f})")
for i in (int(np.argmin(N)), int(np.argmax(N))):
    print(f"   {study[i]}: N = {N[i]}, Table 2 variance {t2[i]['variance']}, "
          f"4/N + d²/(2N) = {approx[i]:.4f}")

obs("Two studies summarised as non-significant have large z in Table 2")
for i, r_ in enumerate(sup):
    if "non-significant" in r_["results_summary"] or "not statistically significant" in r_["results_summary"]:
        print(f"   {study[i]}: summary '{r_['results_summary']}'; "
              f"Table 2 d = {es[i]}, variance {t2[i]['variance']}, z = {es[i] / np.sqrt(v[i]):.1f}")

obs("Moderator column is not reproduced by np.random.choice from seed 42")
cats = ["Face-to-Face", "Digital", "Hybrid"]
best = (0, None, None)
for w in range(0, 400):
    for perm in itertools.permutations(cats):
        r2 = np.random.RandomState(42)
        if w:
            r2.randint(0, 2 ** 16, size=w)   # consume w single 32-bit words
        hit = int(sum(a == b for a, b in zip(r2.choice(list(perm), 20), mod)))
        if hit > best[0]:
            best = (hit, w, perm)
tail = stats.binom.sf(best[0] - 1, 20, 1 / 3)
print(f"   best over 0-399 consumed 32-bit words and all 6 category orders: {best[0]} of 20 "
      f"(words {best[1]}, order {best[2]})")
print(f"   one random guess matches about 7 of 20; P(>= {best[0]} of 20) = {tail:.1e} per try, "
      f"so about {2400 * tail:.1f} such hits are expected in 2,400 tries")
