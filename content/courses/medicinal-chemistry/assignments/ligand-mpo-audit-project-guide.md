# Ligand Multi-Parameter Optimization (MPO) Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Medicinal Chemistry 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`medicinal-chemistry:project-m1-efficiency` through `medicinal-chemistry:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [ligand-mpo-rehearsal.csv](/api/v1/courses/medicinal-chemistry/resources/assignments/ligand-mpo-rehearsal.csv) (`R_LIG_1`, `R_LIG_2`)
- Project candidate table: [ligand-mpo-candidates.csv](/api/v1/courses/medicinal-chemistry/resources/assessment-specs/ligand-mpo-candidates.csv) (`P_M1`, `P_M2`, `P_M3`, `P_M4`)

## 1. Purpose and Model Equations

Early medicinal chemistry lead auditing requires verifying coupled algebraic constraints across binding efficiency, lipophilic efficiency, unbound microsomal clearance, bidirectional permeability/efflux, and off-target hERG selectivity. All configurations (`R_LIG_1`, `R_LIG_2`, `P_M1..P_M4`) are strictly synthetic nonclinical models evaluated at $T = 298.15\text{ K}$ ($R T \ln(10) / 4.184 = 1.36426\text{ kcal/mol}$) using five coupled equations:

1. **Potency and Ligand Efficiency ($	ext{p}K_i = -\log_{10}(K_i \times 10^{-9})$):**
   $$\text{LE} = \frac{1.36426\,\text{p}K_i}{N_{\text{HA}}} \quad [\text{kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}].$$
2. **Lipophilic Ligand Efficiency:**
   $$\text{LLE} = \text{p}K_i - \log D_{7.4}.$$
3. **Unbound microsomal intrinsic clearance:**
   $$CL_{\text{int,u}} = \frac{1000\,\ln 2}{t_{1/2,\text{mic}}\,C_{\text{prot}}\,f_{u,\text{inc}}} \quad [\mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}].$$
4. **Bidirectional Caco-2 Efflux Ratio (paired with absorptive $P_{\text{app},A\to B}$):**
   $$ER = \frac{P_{\text{app},B\to A}}{P_{\text{app},A\to B}}.$$
5. **Off-target hERG selectivity ratio:**
   $$S_{\text{hERG}} = \frac{K_{i,\text{hERG}}}{K_i}.$$

## 2. Project Screening Thresholds and Tasks (`P_M1..P_M4`)

For the four fictional project candidates `P_M1`, `P_M2`, `P_M3`, and `P_M4` in `ligand-mpo-candidates.csv`, test whether each candidate satisfies all five synthetic nonclinical screening thresholds simultaneously:
- Ligand efficiency bound: $\text{LE} \ge 0.320\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}$
- Lipophilic efficiency bound: $\text{LLE} \ge 3.50$
- Unbound microsomal stability bound: $CL_{\text{int,u}} \le 40.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}$
- Permeability and efflux bound: $ER \le 2.50$ (with $P_{\text{app},A\to B} \ge 5.00 \times 10^{-6}\text{ cm/s}$)
- Off-target hERG selectivity bound: $S_{\text{hERG}} \ge 100.0$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\text{p}K_i$ and $\text{LE}$ for every candidate (`P_M1..P_M4`) and verify $\text{LE} \ge 0.320$.
2. Compute $\text{LLE}$ for each candidate and identify hydrophobic bulk inflation where $\text{LLE} < 3.50$.
3. Compute unbound microsomal clearance $CL_{\text{int,u}}$ for each candidate and check margin below $40.0\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}$.
4. Compute Caco-2 $ER$ and hERG selectivity $S_{\text{hERG}}$ for each candidate, apply all five thresholds jointly, identify every passing candidate (`P_M1` and `P_M4`), and document the single-channel efflux failure of `P_M2` ($ER = 4.20 > 2.50$) and multi-channel failure of `P_M3`.
5. State at least two simplifying model idealizations (e.g., constant $f_{u,\text{inc}}$, Phase I-only microsomal turnover neglecting UGT/renal clearance, fixed-pH $\log D_{7.4}$ without $\text{p}K_a$ microspecies, or single-concentration $K_{i,\text{hERG}}$ without state dependence) and propose an orthogonal analytical check for each.
6. Propose a targeted structural modification (such as capping an exposed HBD to fix `P_M2`'s efflux without adding lipophilicity) without writing a wet-lab synthesis recipe.
7. Separate early-discovery MPO chemical threshold screening from clinical trials, FDA/EMA regulatory submissions, commercial distribution, or human dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_LIG_1` and `R_LIG_2` | **Practice gradebook**: Ligand MPO project rehearsal |
| M1 | 13 | Potency $\text{p}K_i$ & Ligand Efficiency $\text{LE}$ (Task 1) | Case studio: `medicinal-chemistry:project-m1-efficiency` |
| M2 | 13 | Lipophilic Ligand Efficiency $\text{LLE}$ audit (Task 2) | Case studio: `medicinal-chemistry:project-m2-lle` |
| M3 | 13 | Unbound microsomal $CL_{\text{int,u}}$ stability (Task 3) | Case studio: `medicinal-chemistry:project-m3-clearance` |
| M4 | 14 | Efflux $ER$, hERG margin & candidate selection (Task 4) | Case studio: `medicinal-chemistry:project-m4-permeability-herg` |
| M5 | 14 | Idealizations, structural levers & scope limits (Tasks 5–7) | Case studio: `medicinal-chemistry:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_LIG_1` and `R_LIG_2`)

Before analyzing `P_M1..P_M4`, verify your calculation pipeline on [ligand-mpo-rehearsal.csv](/api/v1/courses/medicinal-chemistry/resources/assignments/ligand-mpo-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_LIG_1` passes every check ($\text{LE} = 0.3859$, $\text{LLE} = 5.521$, $CL_{\text{int,u}} = 32.09\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1}$, $ER = 1.50$, $S_{\text{hERG}} = 400$), whereas `R_LIG_2` fails all five criteria. Confirm your numbers in the scheduled **Ligand MPO project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_LIG`

Consider a distinct fictional candidate `X_LIG` with $K_i = 10.0\text{ nM}$, $N_{\text{HA}} = 28$, $\log D_{7.4} = 2.60$, $t_{1/2,\text{mic}} = 80.0\text{ min}$, $C_{\text{prot}} = 0.50\text{ mg/mL}$, $f_{u,\text{inc}} = 0.60$, $P_{\text{app},A\to B} = 15.0 \times 10^{-6}\text{ cm/s}$, $P_{\text{app},B\to A} = 24.0 \times 10^{-6}\text{ cm/s}$, and $K_{i,\text{hERG}} = 3500\text{ nM}$:

1. **Potency & LE:** $\text{p}K_i = 8.000$, $\text{LE} = \frac{1.36426 \times 8.000}{28} = 0.3898 \ge 0.320$.
2. **LLE:** $\text{LLE} = 8.000 - 2.60 = 5.400 \ge 3.50$.
3. **Unbound clearance:** $CL_{\text{int,u}} = \frac{1000 \ln 2}{80.0 \times 0.50 \times 0.60} = 28.88\ \mu\text{L}\cdot\text{min}^{-1}\cdot\text{mg}^{-1} \le 40.0$.
4. **Efflux & hERG margin:** $ER = \frac{24.0}{15.0} = 1.60 \le 2.50$, and $S_{\text{hERG}} = \frac{3500}{10.0} = 350 \ge 100$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five early-discovery algebraic criteria does not establish in vivo efficacy, preclinical safety, FDA/EMA regulatory approvability, manufacturing scalability, or human dosing readiness. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
