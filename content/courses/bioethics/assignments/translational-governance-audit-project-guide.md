# Coupled Translational Governance Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Bioethics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`bioethics:project-m1-integrity` through `bioethics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [translational-governance-rehearsal.csv](/api/v1/courses/bioethics/resources/assignments/translational-governance-rehearsal.csv) (`RG_ALPHA`, `RG_BETA`)
- Project candidate table: [translational-governance-candidates.csv](/api/v1/courses/bioethics/resources/assessment-specs/translational-governance-candidates.csv) (`PG_1`, `PG_2`, `PG_3`, `PG_4`)

## 1. Purpose and Model Equations

Translational science governance requires satisfying coupled algebraic thresholds across research-integrity $\text{PPV}$, cumulative differential-privacy loss, algorithmic equal-opportunity disparity, dual-use expected harm, and Atkinson equity-adjusted utility. All configurations (`RG_ALPHA`, `RG_BETA`, `PG_1..PG_4`) are strictly synthetic mathematical models evaluated using the following five equations ($\beta = 1 - \text{power}$, Atkinson inequality aversion $\eta = 2$ with equal subgroup weights $w_1 = w_2 = 0.50$):

1. **Bayesian study Positive Predictive Value ($\text{PPV}$):**
   $$\text{PPV} = \frac{(1 - \beta)\,R + u\,\beta\,R}{(1 - \beta)\,R + \alpha + u\,\beta\,R + u\,(1 - \alpha)}.$$
2. **Cumulative $\varepsilon$-differential-privacy budget:**
   $$\varepsilon_{\text{tot}} = k\,\varepsilon_q.$$
3. **Algorithmic equal-opportunity sensitivity disparity:**
   $$|\Delta\text{TPR}| = |\text{TPR}_A - \text{TPR}_B|.$$
4. **Expected normalized DURC harm ($E[L]$):**
   $$E[L] = p_{\text{esc}}\,C_{\text{esc}} + p_{\text{mis}}\,C_{\text{mis}}.$$
5. **Atkinson equity-adjusted utility ($U_{\text{EDE}}$, $\eta = 2$):**
   $$U_{\text{EDE}} = \frac{2\,u_1\,u_2}{u_1 + u_2}.$$

## 2. Project Screening Thresholds and Tasks (`PG_1..PG_4`)

For the four fictional governance proposals `PG_1`, `PG_2`, `PG_3`, and `PG_4` in `translational-governance-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Research-integrity PPV floor: $\text{PPV} \ge 0.650$
- Cumulative privacy budget cap: $\varepsilon_{\text{tot}} \le 1.50$
- Equal-opportunity disparity bound: $|\Delta\text{TPR}| \le 0.050$
- Expected DURC harm cap: $E[L] \le 2.50$
- Atkinson equity-adjusted utility floor: $U_{\text{EDE}} \ge 0.600$

Complete the seven project tasks across Milestones M1–M5:
1. Compute Bayesian $\text{PPV}$ for every candidate (`PG_1..PG_4`) and identify `PG_3` ($\text{PPV} = 0.2129 < 0.650$) as failing statistical integrity.
2. Compute cumulative privacy budget $\varepsilon_{\text{tot}} = k\,\varepsilon_q$ for every candidate and check against $\varepsilon_{\text{tot}} \le 1.50$.
3. Compute equal-opportunity disparity $|\Delta\text{TPR}|$ for every candidate and check against $|\Delta\text{TPR}| \le 0.050$.
4. Compute expected DURC harm $E[L]$ and Atkinson equity utility $U_{\text{EDE}}$ for every candidate.
5. Apply all five thresholds jointly to `PG_1..PG_4`, identify every passing candidate (`PG_1` and `PG_4`), and document the single-channel fairness failure of `PG_2` ($|\Delta\text{TPR}| = 0.110 > 0.050$) and multi-channel failure of `PG_3`.
6. Identify at least two simplifying model idealizations (e.g., symmetric Ioannidis bias $u$, linear sequential $\varepsilon$-DP composition, threshold-only TPR parity ignoring FPR/calibration trade-offs, additive linear DURC expectation, or fixed equal subgroup weights in $U_{\text{EDE}}$) and propose an orthogonal analytical check for each.
7. Separate algebraic governance screening from clinical trial execution, FDA/EMA regulatory submissions, human dosing, commercialization, and institutional IRB/IACUC/IBC legal approvals.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `RG_ALPHA` and `RG_BETA` | **Practice gradebook**: Coupled translational governance rehearsal |
| M1 | 13 | Research-integrity $\text{PPV}$ audit (Task 1) | Case studio: `bioethics:project-m1-integrity` |
| M2 | 13 | Differential-privacy budget composition (Task 2) | Case studio: `bioethics:project-m2-privacy` |
| M3 | 13 | Algorithmic equal-opportunity disparity (Task 3) | Case studio: `bioethics:project-m3-fairness` |
| M4 | 14 | DURC harm, Atkinson equity & candidate selection (Tasks 4–5) | Case studio: `bioethics:project-m4-durc-equity` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `bioethics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`RG_ALPHA` and `RG_BETA`)

Before analyzing `PG_1..PG_4`, verify your calculation pipeline on [translational-governance-rehearsal.csv](/api/v1/courses/bioethics/resources/assignments/translational-governance-rehearsal.csv) using the same five thresholds ($\text{PPV} \ge 0.650$, $\varepsilon_{\text{tot}} \le 1.50$, $|\Delta\text{TPR}| \le 0.050$, $E[L] \le 2.50$, $U_{\text{EDE}} \ge 0.600$). In this rehearsal pair, `RG_ALPHA` passes every check ($\text{PPV} = 0.7324$, $\varepsilon_{\text{tot}} = 1.20$, $|\Delta\text{TPR}| = 0.030$, $E[L] = 1.60$, $U_{\text{EDE}} = 0.6909$), whereas `RG_BETA` fails all five criteria ($\text{PPV} = 0.2879$, $\varepsilon_{\text{tot}} = 2.40$, $|\Delta\text{TPR}| = 0.140$, $E[L] = 4.10$, $U_{\text{EDE}} = 0.4958$). Confirm your numbers in the scheduled **Coupled translational governance rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `XG_REF`

Consider a distinct fictional candidate `XG_REF` with $R = 0.48$, $\alpha = 0.05$, $1 - \beta = 0.85$ ($\beta = 0.15$), $u = 0.05$, $k = 4$, $\varepsilon_q = 0.32$, $\text{TPR}_A = 0.85$, $\text{TPR}_B = 0.82$, $p_{\text{esc}} = 0.010$, $C_{\text{esc}} = 75.0$, $p_{\text{mis}} = 0.005$, $C_{\text{mis}} = 150.0$, $u_1 = 0.75$, and $u_2 = 0.63$:

1. **Study PPV:**
   $$\text{PPV} = \frac{0.85(0.48) + 0.05(0.15)(0.48)}{0.85(0.48) + 0.05 + 0.05(0.15)(0.48) + 0.05(0.95)} = \frac{0.4116}{0.5091} = 0.8085 \ge 0.650.$$
2. **Privacy budget:** $\varepsilon_{\text{tot}} = 4 \times 0.32 = 1.28 \le 1.50$.
3. **Equal-opportunity disparity:** $|\Delta\text{TPR}| = |0.85 - 0.82| = 0.030 \le 0.050$.
4. **DURC harm and Atkinson equity:** $E[L] = 0.010(75.0) + 0.005(150.0) = 1.50 \le 2.50$, and $U_{\text{EDE}} = \frac{2(0.75)(0.63)}{0.75 + 0.63} = 0.6848 \ge 0.600$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish institutional IRB, IACUC, or IBC approval, clinical trial authorization, FDA/EMA regulatory compliance, or biosecurity clearance; clinical trial execution, human dosing, and commercialization remain strictly excluded. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
