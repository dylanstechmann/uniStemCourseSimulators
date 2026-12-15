# Preclinical Discovery-Triage Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Drug Discovery and Translational Science 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`drug-discovery-translation:project-m1-assay-potency` through `drug-discovery-translation:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [discovery-triage-rehearsal.csv](/api/v1/courses/drug-discovery-translation/resources/assignments/discovery-triage-rehearsal.csv) (`R_LEAD_1`, `R_LEAD_2`)
- Project candidate table: [discovery-triage-candidates.csv](/api/v1/courses/drug-discovery-translation/resources/assessment-specs/discovery-triage-candidates.csv) (`P_D1`, `P_D2`, `P_D3`, `P_D4`)

## 1. Purpose and Governing Equations

Preclinical lead selection requires satisfying coupled quantitative constraints across screening assay quality ($Z'$), Cheng–Prusoff competitive affinity ($K_i$), lipophilic ligand efficiency ($\text{LLE}$), bidirectional Caco-2 permeability ($P_{\text{app},A\to B}$ and $ER$), and unbound hepatocyte intrinsic clearance ($CL_{\text{int,u}}$). All configurations (`R_LEAD_1`, `R_LEAD_2`, `P_D1..P_D4`) are strictly synthetic non-clinical teaching models evaluated using the following five coupled equations:

1. **Primary HTS $Z'$-factor:**
   $$Z' = 1 - \frac{3(\sigma_p + \sigma_n)}{|\mu_p - \mu_n|}.$$
2. **Competitive Cheng–Prusoff $K_i$:**
   $$K_i = \frac{\text{IC}_{50}}{1 + [S]/K_m} \quad [\text{nM}].$$
3. **Lipophilic Ligand Efficiency ($\text{LLE}$):**
   $$\text{LLE} = pK_i - \log D_{7.4} = \left(9 - \log_{10} K_{i,\text{nM}}\right) - \log D_{7.4}.$$
4. **Caco-2 apparent permeability and efflux ratio ($J_{A\to B}$ in $\text{pmol/s}$, $A$ in $\text{cm}^2$, $C_0$ in $\mu\text{M}$):**
   $$P_{\text{app},A\to B} = \frac{J_{A\to B}}{A\,C_0} \times 1000 \quad [10^{-6}\text{ cm/s}], \qquad ER = \frac{P_{\text{app},B\to A}}{P_{\text{app},A\to B}}.$$
5. **Unbound hepatocyte intrinsic clearance:**
   $$CL_{\text{int,u}} = \frac{k_{\text{dep}} \times 1000}{C_{\text{cell}}\,f_{u,\text{inc}}} \quad \left[\frac{\mu\text{L}}{\text{min}\cdot 10^6\text{ cells}}\right].$$

## 2. Project Screening Thresholds and Tasks (`P_D1..P_D4`)

For the four fictional project candidates `P_D1`, `P_D2`, `P_D3`, and `P_D4` in `discovery-triage-candidates.csv`, test whether each candidate satisfies all six synthetic preclinical inequalities:
- Assay window gate: $Z' \ge 0.500$
- Potency gate: $K_i \le 50.0\text{ nM}$
- Efficiency gate: $\text{LLE} \ge 4.50$
- Permeability gate: $P_{\text{app},A\to B} \ge 5.00 \times 10^{-6}\text{ cm/s}$
- Efflux gate: $ER \le 2.50$
- Metabolic stability gate: $CL_{\text{int,u}} \le 40.0\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $Z'$ and Cheng–Prusoff $K_i$ for every candidate (`P_D1..P_D4`) and verify $[S]/K_m = 3.00$ scaling.
2. Compute $pK_i$ and $\text{LLE}$ for each candidate and check against $\text{LLE} \ge 4.50$.
3. Compute $P_{\text{app},A\to B}$ and efflux ratio $ER$ for each candidate and compare against the permeability and efflux gates.
4. Compute unbound hepatocyte clearance $CL_{\text{int,u}}$ for each candidate and apply all six inequalities jointly to `P_D1..P_D4`.
5. Identify every passing candidate (`P_D1` and `P_D4`), document the single-channel metabolic instability failure of `P_D2` ($CL_{\text{int,u}} = 64.0 > 40.0\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)}$), and document the multi-channel failure of `P_D3`.
6. Identify at least two simplifying model idealizations (e.g., rapid-equilibrium free-ligand Cheng–Prusoff without tight-binding depletion, sink permeability without mass-balance loss, or first-order hepatocyte linearity without cofactor exhaustion) and propose an orthogonal experimental check for each.
7. Separate mathematical preclinical triage screening from human clinical trial design, regulatory approval pathways, commercialization, or human dosing calculations.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all metrics on `R_LEAD_1` and `R_LEAD_2` | **Practice gradebook**: Preclinical discovery-triage project rehearsal |
| M1 | 13 | Assay $Z'$ and Cheng–Prusoff $K_i$ (Task 1) | Case studio: `drug-discovery-translation:project-m1-assay-potency` |
| M2 | 13 | $\text{LLE}$ efficiency audit (Task 2) | Case studio: `drug-discovery-translation:project-m2-lle` |
| M3 | 13 | Caco-2 permeability & $ER$ triage (Task 3) | Case studio: `drug-discovery-translation:project-m3-permeability` |
| M4 | 14 | Hepatocyte $CL_{\text{int,u}}$ & joint candidate selection (Tasks 4–5) | Case studio: `drug-discovery-translation:project-m4-clearance-triage` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `drug-discovery-translation:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_LEAD_1` and `R_LEAD_2`)

Before analyzing `P_D1..P_D4`, verify your calculation pipeline on [discovery-triage-rehearsal.csv](/api/v1/courses/drug-discovery-translation/resources/assignments/discovery-triage-rehearsal.csv) using the identical six thresholds. In this rehearsal pair, `R_LEAD_1` passes every check ($Z' = 0.7300$, $K_i = 30.00\text{ nM}$, $\text{LLE} = 5.3229$, $P_{\text{app},A\to B} = 8.00 \times 10^{-6}\text{ cm/s}$, $ER = 1.50$, $CL_{\text{int,u}} = 24.00\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)}$), whereas `R_LEAD_2` fails all six criteria. Confirm your calculations in the scheduled **Preclinical discovery-triage project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_LEAD`

Consider a distinct fictional candidate `X_LEAD` with $\mu_p = 15{,}000$, $\mu_n = 3{,}000$, $\sigma_p = 600$, $\sigma_n = 600$, $\text{IC}_{50} = 80.0\text{ nM}$, $[S] = 30.0\text{ }\mu\text{M}$, $K_m = 10.0\text{ }\mu\text{M}$, $\log D_{7.4} = 2.50$, $J_{A\to B} = 0.0850\text{ pmol/s}$, $A = 1.00\text{ cm}^2$, $C_0 = 10.0\text{ }\mu\text{M}$, $P_{\text{app},B\to A} = 13.6 \times 10^{-6}\text{ cm/s}$, $k_{\text{dep}} = 0.0195\text{ min}^{-1}$, $C_{\text{cell}} = 1.00 \times 10^6\text{ cells/mL}$, and $f_{u,\text{inc}} = 0.65$:
1. **Assay $Z'$:** $Z' = 1 - \frac{3(600 + 600)}{12{,}000} = 0.7000 \ge 0.500$.
2. **Potency & $\text{LLE}$:** $K_i = \frac{80.0}{1 + 30.0/10.0} = 20.00\text{ nM} \le 50.0\text{ nM}$; $pK_i = 9 - \log_{10}(20.00) = 7.6990$, so $\text{LLE} = 7.6990 - 2.50 = 5.1990 \ge 4.50$.
3. **Permeability & efflux:** $P_{\text{app},A\to B} = \frac{0.0850}{1.00 \times 10.0} \times 1000 = 8.50 \times 10^{-6}\text{ cm/s} \ge 5.00 \times 10^{-6}$, and $ER = \frac{13.6}{8.50} = 1.60 \le 2.50$.
4. **Hepatocyte clearance:** $CL_{\text{int,u}} = \frac{0.0195 \times 1000}{1.00 \times 0.65} = 30.00\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)} \le 40.0$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing six simplified algebraic inequalities does not establish in-vivo safety, clinical trial readiness, regulatory compliance, or human dosing schedules, all of which are strictly out of scope. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
