# Reproducing data in "The effectiveness of nurse-led antenatal education on maternal self-efficacy: an evidence-based approach" with a random number generator

## Summary

- All 20 values of the **"effect size" column of Table 2** equal `np.random.normal(0.75, 0.1, 20)`
  after `np.random.seed(42)` (NumPy's legacy generator), cut to three decimals.
- The **"variance" column** closely follows the next 20 draws of the same stream,
  `np.random.uniform(0.005, 0.015, 20)`: 15 of 20 cells equal them rounded as printed, and the
  correlation is r = 0.993. The other 5 cells differ, so this column is not claimed as reproduced.
- The paper presents Table 2 as the effect sizes of the 20 studies included in its meta-analysis.
  It does not say any value was simulated.
- The Kendall's tau that the Results report (τ = 0.084, p = 0.631) is what the unrounded generated
  values give, not what the values printed in Table 2 give (τ = 0.110, p = 0.511).

## Paper

Mohammed H. H., Abd El Hamed A. A., Afefy N. A. E.-F., Sherif N. A., Ibrahim S. M. "The
effectiveness of nurse-led antenatal education on maternal self-efficacy: an evidence-based
approach." *BMC Nursing* 2025; 24: 895.
[doi:10.1186/s12912-025-03471-5](https://doi.org/10.1186/s12912-025-03471-5) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC12243129).

## Table

Table 2 is titled "The effect size of the included studies". It has one row per included study,
with the columns study, effect size, variance and moderator (face-to-face, digital or hybrid).
`table2.csv` is the whole table, transcribed from the article XML. The 20 studies are listed in
the same order as in the paper's data extraction table (Supplementary Material 1).

What the paper says about the values:
- Results, *Effect size*: "Analysis of the 20 included studies (Table 2) revealed consistently
  positive effect sizes for nurse-led antenatal education on maternal self-efficacy, with
  standardized mean differences (SMDs) ranging from 0.56 to 0.91." It adds: "Variance values across
  studies were generally low, indicating precision in the estimates."
- Results: "The overall pooled effect size using a random-effects model was 0.73 [95% CI: 0.69,
  0.77]". Figs. 3 and 4 (forest and funnel plots) show the same 20 studies.
- Methods, *Data extraction process*: "Two independent reviewers extracted data using a
  standardized template aligned with the study objectives", and "reported outcomes (mean scores,
  statistical significance, effect sizes) were noted".
- Abstract: "A meta-analysis was conducted to estimate the pooled effect size, assess
  heterogeneity, and evaluate subgroup differences by delivery format".
- Data availability: "The datasets generated and/or analyzed during the current study are
  available from the corresponding author on reasonable request."

The article never says that values were simulated, synthetic, illustrative or randomly generated.
In its text, "random" appears only in "randomized controlled trials", "non-randomized studies",
"random-effects model" and the "randomization process" domain of ROB 2, and "simulations" only as an
instructional method in the included studies.

## Finding

```python
import numpy as np
np.random.seed(42)
effect_size = np.random.normal(0.75, 0.1, 20)    # Table 2 "effect size", cut to 3 decimals
variance = np.random.uniform(0.005, 0.015, 20)   # close to Table 2 "variance" (15 of 20 cells)
```

- **Effect size: 20 of 20 cells reproduced.** The column is normal with mean 0.75 and SD 0.1,
  stream positions 0–19, in table order. The printed values are the generated ones **cut** to three
  decimals: 0.79967 is printed 0.799 and 0.81477 is printed 0.814. Rounding instead would reproduce
  only 8 of the 20.
- **Variance: 15 of 20 cells equal, not claimed.** The column follows stream positions 20–39 (the
  draws that come straight after the effect sizes), mapped to 0.005 + 0.01 × u. Here the printed
  values are **rounded**, not cut. Five cells differ by one or more units of the last digit (see
  *Not explained*).
- The paper does not say that any value in Table 2 was simulated or generated.

`python replay.py` regenerates both columns, writes `compare.csv`, exits non-zero unless every
effect size is reproduced, and ends:

    20 of 20 claimed cells reproduced.

## Published vs generated values

Built from `compare.csv`, which also holds the generator's exact output. `*` marks a variance
cell that differs.

<table>
<tr><th rowspan="2">study</th><th colspan="2">effect size</th><th colspan="2">variance</th></tr>
<tr><th>published</th><th>generated, cut to 3 dp</th><th>published</th><th>generated, rounded as printed</th></tr>
<tr><td>Brixval et al.</td><td>0.799</td><td>0.799</td><td>0.009</td><td>0.010 *</td></tr>
<tr><td>cáankaya</td><td>0.736</td><td>0.736</td><td>0.013</td><td>0.013</td></tr>
<tr><td>AlSomali et al.</td><td>0.814</td><td>0.814</td><td>0.007</td><td>0.007</td></tr>
<tr><td>Frankham et al.</td><td>0.902</td><td>0.902</td><td>0.010</td><td>0.010</td></tr>
<tr><td>Gau et al.</td><td>0.726</td><td>0.726</td><td>0.011</td><td>0.011</td></tr>
<tr><td>Byrne et al.</td><td>0.726</td><td>0.726</td><td>0.006</td><td>0.005 *</td></tr>
<tr><td>osbir et al.</td><td>0.907</td><td>0.907</td><td>0.011</td><td>0.011</td></tr>
<tr><td>Sunay</td><td>0.826</td><td>0.826</td><td>0.007</td><td>0.007</td></tr>
<tr><td>Zaman</td><td>0.703</td><td>0.703</td><td>0.006</td><td>0.006</td></tr>
<tr><td>Khademioore et al.</td><td>0.804</td><td>0.804</td><td>0.0156</td><td>0.0145 *</td></tr>
<tr><td>Howarth &amp; Swain</td><td>0.703</td><td>0.703</td><td>0.015</td><td>0.015</td></tr>
<tr><td>Abbasi et al.</td><td>0.703</td><td>0.703</td><td>0.013</td><td>0.013</td></tr>
<tr><td>Vasegh Rahimparvar et al.</td><td>0.774</td><td>0.774</td><td>0.008</td><td>0.008</td></tr>
<tr><td>Duncan et al.</td><td>0.558</td><td>0.558</td><td>0.006</td><td>0.006</td></tr>
<tr><td>Firouzan et al.</td><td>0.577</td><td>0.577</td><td>0.012</td><td>0.012</td></tr>
<tr><td>Nooied et al.</td><td>0.693</td><td>0.693</td><td>0.009</td><td>0.009</td></tr>
<tr><td>Youssef et al.</td><td>0.648</td><td>0.648</td><td>0.006</td><td>0.006</td></tr>
<tr><td>Hassan et al.</td><td>0.781</td><td>0.781</td><td>0.01</td><td>0.01</td></tr>
<tr><td>Rastegari et al.</td><td>0.659</td><td>0.659</td><td>0.006</td><td>0.005 *</td></tr>
<tr><td>Abd El-Kader</td><td>0.608</td><td>0.608</td><td>0.015</td><td>0.014 *</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Truncation.** All 20 effect sizes are the generated values cut to three decimals; rounding
   would match 8 of 20.
2. **Variance follows draws 20–39.** The Pearson correlation between the printed variances and
   the uniform draws at positions 20–39 is 0.9926. A screen of the variance column on its own with
   `rngdetect` found no generator (`screen/`), and no affine map a + b × u of these draws fits all
   20 cells at the printed precision, whether rounded, cut or rounded up.
3. **Fig. 3's confidence intervals are ordered exactly like draws 20–39.**
   - Sorted by those draws, the forest plot's CI half-widths never decrease across the 20
     studies (Spearman ρ = 0.9966, below 1 only through ties).
   - The CIs themselves agree with Table 2's variances for only 6 of 20 studies, and with the
     generated variances for 2. This is consistent with the plot using a third set of variances
     that increases with the same 20 draws (implied range 0.0059–0.0156). `fig3_forest_plot.csv`
     transcribes the numbers printed in Fig. 3.
   - The point estimates in Fig. 3 equal Table 2's effect sizes rounded to two decimals, 20 of 20.
4. **Kendall's tau matches the generated values.** The Results report "Kendall’s Tau was also
   non-significant (τ = 0.084, p = 0.631)".
   - The unrounded generated values give τ = 0.0842, p = 0.6308, both for the rank-correlation
     test and for τ between effect size and variance.
   - The values printed in Table 2 give τ = 0.1100, p = 0.5113, or τ = 0.1001, p = 0.5535.
   - τ depends only on ranks, so any increasing map of draws 20–39 (observation 3) gives 0.0842.
5. **Pooled effect.** A DerSimonian–Laird random-effects model on Table 2 gives 0.728
   [0.686, 0.770], matching the reported 0.73 [0.69, 0.77]. I² is 3.6%, consistent with the
   abstract's "I² < 60%". The generated values give 0.728 [0.686, 0.769].
6. **Egger's test and the fail-safe N are not reproduced.** The paper reports Egger p = 0.473 and
   a fail-safe N of 8,276. Table 2 gives p = 0.419 and N = 8,739. The generated values give
   p = 0.381 and N = 8,905.
7. **The text agrees with the table.** The subgroup counts (face-to-face 8, digital 7, hybrid 5),
   the effect-size range (0.56–0.91) and the hybrid range (0.66–0.73) all match Table 2.
8. **The variances do not follow the studies' sample sizes.** Supplementary Material 1 gives each
   study's sample size.
   - For a standardized mean difference, the variance shrinks roughly as 1/N. Table 2's variances
     show no such relation (Spearman ρ = −0.406 with 1/N, p = 0.08).
   - Byrne et al. (N = 18) has 0.006, the table's smallest variance (shared with four studies).
     The usual approximation
     4/N + d²/(2N) gives 0.237.
   - Brixval et al. (N = 1,766) has 0.009, where the approximation gives 0.0024.
9. **Two studies summarised as non-significant have large z.**
   - Supplementary Material 1 summarises Frankham et al. as "Online course showed non-significant
     trend toward higher self-efficacy". Table 2 gives d = 0.902 with variance 0.010, so z = 9.0.
   - It summarises Rastegari et al. as "not statistically significant". Table 2 gives z = 8.5.
   - The Results state that "even the smallest effects (e.g., Duncan et al., Firouzan et al.)
     remained statistically significant".
10. **Moderator.** The best result of `np.random.choice` over seed 42, 0–399 consumed words and all
    six category orders is 14 of 20 matching labels. About 2 such hits are expected by chance in
    2,400 tries, so the column is not reproduced.

The Limitations section also says that heterogeneity in the included studies was "limiting
direct comparability and preventing meta-analysis", while the abstract and Results report one.

## Not explained

- **Five variance cells.** Brixval et al. (printed 0.009, generated 0.00956), Byrne et al. (0.006
  vs 0.00546), Khademioore et al. (0.0156 vs 0.01449), Rastegari et al. (0.006 vs 0.00534) and Abd
  El-Kader (0.015 vs 0.01409). No affine map of the draws fits all 20 cells (observation 2).
  Possible explanations include editing by hand or another version of the variances (observation
  3). Khademioore et al. is the only cell printed with four decimals.
- **The variances behind Fig. 3.** The exact map from draws 20–39 to the forest plot's variances
  was not found.
- **Egger's p = 0.473 and fail-safe N = 8,276.** Neither Table 2 nor the generated values reproduce
  them. They may come from the Fig. 3 variances or from different test settings.
- **Moderator column.** It is not reproduced by a generator. It may have been assigned from the
  study descriptions; this was not checked.

## Open checks

- No earlier version (preprint, thesis or conference abstract) was found by a web search. The
  PROSPERO record CRD420251058392 has not been checked.
- The effect sizes have not been compared with the 20 primary studies' own results.
- Fig. 4 (funnel plot) has not been digitised.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

`sources/` (not committed) holds Supplementary Material 1 (`12912_2025_3471_MOESM1_ESM.docx`).

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents
as data or results exactly from a standard random-number generator with a well-known seed. The
scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that
language), so you do not need to trust any detection tool: run them and compare the output with
the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this
write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every cell it
reports as reproduced equals the published value, and any published cell that does not reproduce
is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output.
It does not show how they got there. There can be innocent explanations, such as a placeholder
table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The
sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 2, column 'effect size' | `np.random.seed(42)`, then `np.random.normal(0.75, 0.1, 20)` | — | 0–19 | 20 of 20 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `table2.csv` | Table 2 as published (study, effect size, variance, moderator) |
| `fig3_forest_plot.csv` | the estimates and 95% CIs printed in Fig. 3 |
| `supplementary1_studies.csv` | design, sample size and results summary of each study, from Supplementary Material 1 |
| `replay.py` | regenerates Table 2 with NumPy and compares every cell; exits non-zero unless all 20 effect sizes reproduce |
| `checks.py` | consistency checks that need no generator beyond the stream itself |
| `compare.csv` | published value, generated value (the generator's exact output) and diff (published − generated), written by `replay.py` |
| `screen/` | `rngdetect screen` input and output for the variance and moderator columns |
| `sources/` | downloaded material for local reference; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "Open access funding provided by The Science, Technology & Innovation Funding Authority (STDF) in cooperation with The Egyptian Knowledge Bank (EKB)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
