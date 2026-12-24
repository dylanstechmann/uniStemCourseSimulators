# Capstone Project Guide: Synthetic Multi-Omics Transcriptome, Metabolic Flux & Clock Audit

## Project purpose

This optional, ungraded self-assessment capstone asks learners to integrate five core pillars of the course—normalized differential expression, Benjamini-Hochberg multiple-testing control, constraint-based Flux Balance Analysis (FBA), cooperative Hill transcriptional regulation, and leakage-free predictive clock auditing—into one auditable synthetic multi-omics screening memo. Every candidate record represents a fictional computational systems-biology perturbation evaluated purely on authored algebraic screens. No real biological organism, patient sample, clinical assay, or wet-lab protocol is modeled or authorized.

## Data provenance and file layout

Two synthetic-original CSV tables support the capstone:
1. `labs/capstone-rehearsal-synthetic.csv` contains two rehearsal candidates (`R_BIO_1` and `R_BIO_2`) whose complete step-by-step arithmetic is verified separately in `assignments/capstone-worked-example.md` so learners can test their own calculation scripts before tackling the candidate set.
2. `labs/capstone-candidates-synthetic.csv` contains four evaluation candidates (`P_BIO_1`, `P_BIO_2`, `P_BIO_3`, and `P_BIO_4`) exercising mixed pass/fail patterns, pre-split data leakage, missing statistical inputs, and stoichiometrically infeasible ATP deficits.

Both CSVs share identical columns: `candidate_id`, `data_status`, `raw_count_ctrl`, `raw_count_trt`, `lib_size_ctrl`, `lib_size_trt`, `bh_rank_k`, `bh_total_m`, `raw_p_value`, `u_max_mmol_gh`, `o_max_mmol_gh`, `atpm_mmol_gh`, `activator_nM`, `hill_K_nM`, `clock_nested_mae`, `leakage_status`, and `notes`. Every row is labeled `synthetic-original`.

## Derivation: The five coupled multi-omics screening links

For each candidate row, compute all five links independently using the exact mathematical models from Modules 6, 7, 9, 10, and 13, and report per-link pass/fail status without collapsing them into a single composite score:

1. **Normalized Expression Shift (CPM and $\log_2\mathrm{FC}$):**

$$\begin{aligned}
\mathrm{CPM}_{\mathrm{ctrl}} &= \frac{C_{\mathrm{ctrl}}}{L_{\mathrm{ctrl}}} \times 10^{6}, \qquad
\mathrm{CPM}_{\mathrm{trt}} = \frac{C_{\mathrm{trt}}}{L_{\mathrm{trt}}} \times 10^{6}, \\
\log_2 \mathrm{FC} &= \log_2\!\left(\frac{\mathrm{CPM}_{\mathrm{trt}}}{\mathrm{CPM}_{\mathrm{ctrl}}}\right).
\end{aligned}$$

*Synthetic teaching screen:* $|\log_2\mathrm{FC}| \ge 1.00$ (at least a $2$-fold normalized expression shift, requiring strictly positive counts in both conditions).

2. **Multiple-Testing Control (Benjamini-Hochberg threshold at $q = 0.05$):**

$$p_{\mathrm{crit}} = \frac{k}{m} \, q = 0.05 \frac{k}{m}.$$

*Synthetic teaching screen:* `raw_p_value` is non-missing AND $p_{\mathrm{raw}} \le p_{\mathrm{crit}}$. If `raw_p_value` is blank, flag the link as `missing-p` rather than imputing $0$ or $1$.

3. **Stoichiometric Metabolic Feasibility (Core FBA Biomass Flux $v_{\mathrm{bio}}^*$):**
   Using the 3-metabolite, 5-flux network from Module 9 ($S v = [0, 0, m_{\mathrm{ATPM}}]^\top$):

$$\begin{aligned}
\text{Feasibility check:}\quad & 2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max}) \ge m_{\mathrm{ATPM}}, \\
v_{\mathrm{bio}}^* &= \min\!\left(\frac{2 u_{\max} + 10 o_{\max} - m_{\mathrm{ATPM}}}{20},\; \frac{22 u_{\max} - m_{\mathrm{ATPM}}}{30}\right).
\end{aligned}$$

*Synthetic teaching screen:* feasible LP AND $v_{\mathrm{bio}}^* \ge 2.00\ \mathrm{mmol/(g\cdot h)}$. Whenever the feasibility inequality fails, flag `fba-infeasible` rather than reporting a negative growth flux!

4. **Cooperative Regulatory Activation (Hill $n = 2$ Promoter Occupancy):**

$$\theta = \frac{x^2}{K^2 + x^2}.$$

*Synthetic teaching screen:* $\theta \ge 0.50$ (activator concentration reaches at least the half-maximal dissociation threshold $x \ge K$).

5. **Leakage-Free Predictive Clock Audit (Nested CV MAE & Hygiene Gate):**
   *Synthetic teaching screen:* `leakage_status == "clean"` AND `clock_nested_mae <= 5.0` synthetic age units. A candidate carrying `leakage_status == "leaked"` fails the clock audit **even if** its reported MAE is numerically below $5.0$, because pre-split feature selection invalidates its apparent error!

## Fully worked example summary and milestones (M1–M5)

In the separate worked example (`assignments/capstone-worked-example.md`), rehearsal row `R_BIO_1` achieves $\log_2\mathrm{FC} = +2.000$, $p = 0.0030 \le 0.0050$, $v_{\mathrm{bio}}^* = 6.800\ \mathrm{mmol/(g\cdot h)}$, $\theta = 0.6923$, and clean nested MAE $= 3.8$, passing all five screens. Rehearsal row `R_BIO_2` passes expression ($\log_2\mathrm{FC} = +1.585$) and Hill occupancy ($\theta = 0.6098$), yet fails BH FDR ($0.0220 > 0.0075$), FBA growth ($0.800 < 2.00$), and the clock audit (`leaked` despite MAE $1.9$).

Learners self-assess their capstone audit across five Case Studio milestones (`rubrics/case-studio.json`):
- **M1 (Pipeline hygiene):** Implement all five links with explicit units, missing-value preservation, and LP infeasibility detection.
- **M2 (Rehearsal reconciliation):** Reproduce every numeric output and pass/fail flag for `R_BIO_1` and `R_BIO_2` and verify against `assignments/capstone-worked-example.md`.
- **M3 (Candidate screening table):** Evaluate `P_BIO_1` through `P_BIO_4`, reporting every link separately, flagging `P_BIO_3`'s leakage and `P_BIO_4`'s missing p-value and ATP infeasibility.
- **M4 (Sensitivity and identifiability):** Perturb key assumptions—oxygen bound $o_{\max}$, Hill dissociation constant $K$ and cooperativity $n$, and multiple-testing denominator $m$—to identify which candidate decisions flip near boundaries and which parameters remain collinear.
- **M5 (Scope and non-clinical boundary statement):** State at least two structural idealizations per link, propose non-clinical analytical checks, and explicitly disclaim clinical, diagnostic, therapeutic, or wet-lab safety authorization.

## Self-check audit checklist

Before closing your self-assessment memo, verify every link independently across both CSV files:
1. Confirm that CPM normalization divides raw counts by the sample's own library size (`2,000,000` for control and `2,500,000` for treatment) before taking $\log_2(\mathrm{CPM}_{\mathrm{trt}} / \mathrm{CPM}_{\mathrm{ctrl}})$—never compare raw unnormalized counts across unequal library depths.
2. Confirm that Benjamini-Hochberg thresholds use the exact candidate rank $k$ and total test count $m$ ($p_{\mathrm{crit}} = 0.05 k / m$) and that missing `raw_p_value` entries (such as `P_BIO_4`) are reported explicitly as `missing-p` rather than substituted with $0$ or $1$.
3. Confirm that FBA checks feasibility ($2 u_{\max} + 10 \min(o_{\max}, 2 u_{\max}) \ge m_{\mathrm{ATPM}}$) prior to evaluating $\min(v_{\mathrm{bio}}^{(\mathrm{O}_2)}, v_{\mathrm{bio}}^{(\mathrm{C})})$ and explicitly notes which regime (oxygen-limited overflow versus carbon-limited respiration) binds for each feasible candidate.
4. Confirm that Hill occupancy $\theta = x^2 / (K^2 + x^2)$ uses matching concentration units ($\mathrm{nM}$) and distinguishes $x = K$ ($\theta = 0.50$) from sub-threshold activation ($x < K$).
5. Confirm that the predictive clock audit rejects any candidate with `leakage_status = leaked` (such as `R_BIO_2` and `P_BIO_3`) regardless of how low its apparent MAE appears, and clearly documents all non-clinical, non-diagnostic scope boundaries.

## Regimes, model breakdown and non-clinical scope

The five algebraic screening thresholds ($|\log_2\mathrm{FC}| \ge 1.00$, $q = 0.05$, $v_{\mathrm{bio}}^* \ge 2.00$, $\theta \ge 0.50$, clean MAE $\le 5.0$) are pedagogical boundary values authored solely to illustrate multi-criteria model auditing and failure-mode separation. Passing all five synthetic screens does **not** validate a biological hypothesis, establish drug efficacy, qualify a clinical biomarker, or certify metabolic-engineering biosafety. Real multi-omics integration must address batch structure, isoform resolution, post-transcriptional regulation, kinetic enzyme constraints, and independent external biological replication. This capstone is ungraded, unreviewed, formative-only, and strictly non-clinical.
