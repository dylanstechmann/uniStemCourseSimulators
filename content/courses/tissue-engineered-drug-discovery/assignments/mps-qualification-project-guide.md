# MPS Assay-Qualification Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Tissue-Engineered Systems for Drug Discovery 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`tissue-engineered-drug-discovery:project-m1-shear` through `tissue-engineered-drug-discovery:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [mps-qualification-rehearsal.csv](/api/v1/courses/tissue-engineered-drug-discovery/resources/assignments/mps-qualification-rehearsal.csv) (`R_MPS_1`, `R_MPS_2`)
- Project candidate table: [mps-qualification-candidates.csv](/api/v1/courses/tissue-engineered-drug-discovery/resources/assessment-specs/mps-qualification-candidates.csv) (`P_M1`, `P_M2`, `P_M3`, `P_M4`)

## 1. Purpose and Model Equations

Qualifying an engineered tissue assay platform requires satisfying coupled algebraic constraints across microfluidic wall shear stress, 3D hydrogel oxygen diffusion, hydrophobic elastomer sorption, endothelial/epithelial tight-junction resistance, and high-throughput statistical separation. All configurations (`R_MPS_1`, `R_MPS_2`, `P_M1..P_M4`) are strictly synthetic mathematical models evaluated using the following five equations ($1\ \mu\text{L/min} = 10^{-9}/60\text{ m}^3/\text{s}$, $1\ \mu\text{m} = 10^{-6}\text{ m}$):

1. **Parallel-plate wall shear stress:**
   $$\tau_w = \frac{6\,\mu\,Q_{\text{SI}}}{w\,h^2} \quad [\text{Pa}].$$
2. **Hydrogel zero-order oxygen Damkohler number:**
   $$\text{Da} = \frac{R_{\max}\,L^2}{D_{\text{eff}}\,C_0}.$$
3. **PDMS unbound free-fraction retention:**
   $$f_{\text{free}} = \frac{1}{1 + K_{\text{PDMS}}\,r_V}.$$
4. **Net unit-area barrier TEER:**
   $$\text{TEER}_{\text{net}} = \left(R_{\text{total}} - R_{\text{blank}}\right)\,A_{\text{mem}} \quad [\Omega\cdot\text{cm}^2].$$
5. **High-throughput assay $Z'$-factor:**
   $$Z' = 1 - \frac{3\,(\sigma_p + \sigma_n)}{|\mu_p - \mu_n|}.$$

## 2. Project Screening Thresholds and Tasks (`P_M1..P_M4`)

For the four fictional project candidates `P_M1`, `P_M2`, `P_M3`, and `P_M4` in `mps-qualification-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Wall shear stress ceiling: $\tau_w \le 0.500\text{ Pa}$
- Hydrogel hypoxia bound: $\text{Da} \le 1.00$
- Unbound free-fraction retention floor: $f_{\text{free}} \ge 0.600$
- Net barrier TEER floor: $\text{TEER}_{\text{net}} \ge 250.0\ \Omega\cdot\text{cm}^2$
- HTS statistical quality floor: $Z' \ge 0.500$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\tau_w$ and $\text{Da}$ for every candidate (`P_M1..P_M4`) and identify shear or hypoxia violations.
2. Compute $f_{\text{free}}$ for each candidate and evaluate polymer-sorption loss relative to $f_{\text{free}} \ge 0.600$.
3. Compute $\text{TEER}_{\text{net}}$ and $Z'$ for each candidate and check both barrier and assay-window floors.
4. Apply all five thresholds jointly to `P_M1..P_M4`, identify every passing candidate (`P_M1` and `P_M4`), and document the single-channel sorption failure of `P_M2` ($f_{\text{free}} = 0.4000 < 0.600$) and multi-channel failure of `P_M3`.
5. Quantify what polymer-volume or $K_{\text{PDMS}}$ adjustment would rescue `P_M2` without altering $\tau_w$ or $\text{Da}$.
6. State at least two simplifying model idealizations (e.g., parallel-plate infinite-width shear, zero-order uniform respiration, equilibrium bulk PDMS partitioning, uniform current TEER, Gaussian control variance) and propose an orthogonal analytical check for each.
7. Separate mathematical assay-screening feasibility from clinical trial qualification, human dosing decisions, FDA/EMA regulatory submissions, or commercial distribution claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_MPS_1` and `R_MPS_2` | **Practice gradebook**: MPS qualification project rehearsal |
| M1 | 13 | Microfluidic wall shear $\tau_w$ & Damkohler $\text{Da}$ (Task 1) | Case studio: `tissue-engineered-drug-discovery:project-m1-shear` |
| M2 | 13 | PDMS free-fraction retention $f_{\text{free}}$ (Task 2) | Case studio: `tissue-engineered-drug-discovery:project-m2-sorption` |
| M3 | 13 | Net barrier TEER & assay $Z'$-factor (Task 3) | Case studio: `tissue-engineered-drug-discovery:project-m3-teer-qc` |
| M4 | 14 | Joint 5-channel screening & rescue lever (Tasks 4–5) | Case studio: `tissue-engineered-drug-discovery:project-m4-selection` |
| M5 | 14 | Model idealizations, orthogonal checks & scope limits (Tasks 6–7) | Case studio: `tissue-engineered-drug-discovery:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_MPS_1` and `R_MPS_2`)

Before analyzing `P_M1..P_M4`, verify your calculation pipeline on [mps-qualification-rehearsal.csv](/api/v1/courses/tissue-engineered-drug-discovery/resources/assignments/mps-qualification-rehearsal.csv) using the same five thresholds ($\tau_w \le 0.500\text{ Pa}$, $\text{Da} \le 1.00$, $f_{\text{free}} \ge 0.600$, $\text{TEER}_{\text{net}} \ge 250.0\ \Omega\cdot\text{cm}^2$, $Z' \ge 0.500$). In this rehearsal pair, `R_MPS_1` passes every check ($\tau_w = 0.1920\text{ Pa}$, $\text{Da} = 0.6075$, $f_{\text{free}} = 0.6667$, $\text{TEER}_{\text{net}} = 330.0\ \Omega\cdot\text{cm}^2$, $Z' = 0.7000$), whereas `R_MPS_2` fails all five criteria. Confirm your numbers in the scheduled **MPS qualification project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_MPS`

Consider a distinct fictional candidate `X_MPS` with $Q = 14.0\ \mu\text{L/min}$, $w = 500\ \mu\text{m}$, $h = 100\ \mu\text{m}$, $\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $R_{\max} = 6.00 \times 10^{-3}\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$, $L = 180\ \mu\text{m}$, $D_{\text{eff}} = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, $C_0 = 0.200\text{ mol}/\text{m}^3$, $K_{\text{PDMS}} = 1.00$, $r_V = 0.50$, $R_{\text{total}} = 1050\ \Omega$, $R_{\text{blank}} = 150\ \Omega$, $A_{\text{mem}} = 0.33\text{ cm}^2$, $\mu_p = 1000$, $\mu_n = 200$, $\sigma_p = 54.0$, and $\sigma_n = 31.333$:

1. **Wall shear stress:** $\tau_w = \frac{6(8.00 \times 10^{-4})(14.0 \times 10^{-9}/60)}{5.00 \times 10^{-4}(1.00 \times 10^{-4})^2} = 0.2240\text{ Pa} \le 0.500\text{ Pa}$.
2. **Damkohler number:** $\text{Da} = \frac{6.00 \times 10^{-3}(1.80 \times 10^{-4})^2}{1.80 \times 10^{-9}(0.200)} = 0.5400 \le 1.00$.
3. **PDMS free fraction:** $f_{\text{free}} = \frac{1}{1 + 1.00 \times 0.50} = 0.6667 \ge 0.600$.
4. **TEER and $Z'$-factor:** $\text{TEER}_{\text{net}} = (1050 - 150)(0.33) = 297.0\ \Omega\cdot\text{cm}^2 \ge 250.0\ \Omega\cdot\text{cm}^2$, and $Z' = 1 - \frac{3(54.0 + 31.333)}{800} = 0.6800 \ge 0.500$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish clinical trial readiness, human dosing safety, FDA or EMA regulatory qualification, or commercial assay release. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
