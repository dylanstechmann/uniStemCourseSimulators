# Integrative Immune Receptor and Assay Kinetic Screening Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Immunology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`immunology:project-m1-affinity` through `immunology:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [immune-assay-rehearsal.csv](/api/v1/courses/immunology/resources/assignments/immune-assay-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [immune-assay-candidates.csv](/api/v1/courses/immunology/resources/assessment-specs/immune-assay-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Coupled Model Equations

Designing a quantitative immunological receptor-and-assay benchmark requires satisfying coupled constraints across monovalent antibody binding, multivalent avidity enhancement, TCR kinetic proofreading discrimination, within-host effector clearance margins, and flow-cytometry spillover compensation. All candidates (`R_ALPHA`, `R_BETA`, `P_A..P_D`) are strictly synthetic mathematical constructs:

1. **Monovalent dissociation constant:**
   $$K_d = \left(\frac{k_{\text{off,ag}}}{k_{\text{on}}}\right) \times 10^9 \quad [\text{nM}].$$
2. **Bivalent effective avidity ($C_{\text{eff}}$ in $\text{nM}$):**
   $$K_{d,\text{eff}} = \frac{K_d}{1 + C_{\text{eff}} / K_d} \quad [\text{nM}].$$
3. **McKeithan $N$-step TCR proofreading discrimination ratio:**
   $$\Phi_{\text{disc}} = \left(\frac{k_p + k_{\text{off,self}}}{k_p + k_{\text{off,ag}}}\right)^N.$$
4. **Host-pathogen critical effector density and clearance margin:** Given composite infectivity-production parameter $M_{\text{inf}} = \beta T_0 p / c$ ($\text{day}^{-1}$), baseline death $\delta$, killing rate $k_E$, and candidate effector count $E_{\text{eff}}$,
   $$E_{\text{crit}} = \frac{M_{\text{inf}} - \delta}{k_E}, \qquad \text{Margin} = \frac{E_{\text{eff}}}{E_{\text{crit}}}.$$
5. **2x2 Flow-cytometry compensated target-channel intensity:**
   $$x_{\text{comp},1} = \frac{y_1 - s_{21} y_2}{1 - s_{12} s_{21}} \quad [\text{AU}].$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four fictional project candidates `P_A`, `P_B`, `P_C`, and `P_D` in `immune-assay-candidates.csv`, evaluate whether each construct satisfies all five synthetic screening thresholds jointly:
- Monovalent affinity: $K_d \le 25.0\text{ nM}$
- Bivalent effective avidity: $K_{d,\text{eff}} \le 0.50\text{ nM}$
- Kinetic proofreading discrimination: $\Phi_{\text{disc}} \ge 100.0$
- Effector clearance margin: $E_{\text{eff}} / E_{\text{crit}} \ge 1.25$
- Compensated flow target recovery: $x_{\text{comp},1} \ge 800.0\text{ AU}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $K_d$ and $K_{d,\text{eff}}$ for every candidate (`P_A..P_D`) and compare monovalent versus multivalent regimes.
2. Compute $\Phi_{\text{disc}}$ for all four candidates; explain why `P_B` fails proofreading despite matching `P_A` in affinity and clearance.
3. Compute $E_{\text{crit}}$ and clearance margin $E_{\text{eff}} / E_{\text{crit}}$ for every candidate.
4. Solve the $2 \times 2$ spillover matrix for $x_{\text{comp},1}$ across `P_A..P_D`.
5. Apply all five thresholds jointly, identify every passing candidate (`P_A` and `P_D`), and report the binding failure reason for `P_B` (fails only $\Phi_{\text{disc}} = 59.07 < 100.0$) and all five failing metrics for `P_C`.
6. Identify at least two simplifying model assumptions (e.g., scalar $C_{\text{eff}}$, identical irreversible $k_p$, fixed $E_{\text{eff}}$, linear PMT spillover) and propose non-operational orthogonal checks.
7. Separate synthetic algebraic screening from clinical immunotherapy trials, human dosing, regulatory approval, or wet-lab validation.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Integrative immune assay project rehearsal |
| M1 | 13 | Monovalent affinity & bivalent avidity (Task 1) | Case studio: `immunology:project-m1-affinity` |
| M2 | 13 | Kinetic proofreading discrimination (Task 2) | Case studio: `immunology:project-m2-proofreading` |
| M3 | 14 | Effector clearance threshold & margin (Task 3) | Case studio: `immunology:project-m3-clearance` |
| M4 | 14 | Flow compensation & joint screening decision (Tasks 4–5) | Case studio: `immunology:project-m4-compensation-decision` |
| M5 | 14 | Model assumptions, identifiability & scope limits (Tasks 6–7) | Case studio: `immunology:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `P_A..P_D`, test your hand calculations on [immune-assay-rehearsal.csv](/api/v1/courses/immunology/resources/assignments/immune-assay-rehearsal.csv) using stricter rehearsal thresholds: $K_d \le 20.0\text{ nM}$, $K_{d,\text{eff}} \le 0.40\text{ nM}$, $\Phi_{\text{disc}} \ge 120.0$, $E_{\text{eff}} / E_{\text{crit}} \ge 1.40$, and $x_{\text{comp},1} \ge 850.0\text{ AU}$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($K_d = 10.00\text{ nM}$, $K_{d,\text{eff}} = 0.1961\text{ nM}$, $\Phi_{\text{disc}} = 247.97$, $E_{\text{eff}} / E_{\text{crit}} = 1.500$, $x_{\text{comp},1} = 989.80\text{ AU}$), whereas `R_BETA` fails every threshold ($K_d = 30.00\text{ nM}$, $K_{d,\text{eff}} = 3.913\text{ nM}$, $\Phi_{\text{disc}} = 16.96$, margin $1.000$, $x_{\text{comp},1} = 670.13\text{ AU}$). Verify your rehearsal numbers in **Integrative immune assay project rehearsal**.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with $k_{\text{on}} = 2.5 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off,ag}} = 0.0050\text{ s}^{-1}$, $C_{\text{eff}} = 380.0\text{ nM}$, $k_p = 0.50\text{ s}^{-1}$, $k_{\text{off,self}} = 1.30\text{ s}^{-1}$, $N = 4$, $M_{\text{inf}} = 2.20\text{ day}^{-1}$, $\delta = 0.40\text{ day}^{-1}$, $k_E = 0.050\text{ (cell}\cdot\text{day)}^{-1}$, $E_{\text{eff}} = 54.0\text{ cells}$, $y_1 = 900.0\text{ AU}$, $y_2 = 300.0\text{ AU}$, $s_{12} = 0.20$, and $s_{21} = 0.10$:

1. **Monovalent $K_d$ and avidity $K_{d,\text{eff}}$:** $K_d = (0.0050 / 250000) \times 10^9 = 20.00\text{ nM}$; $K_{d,\text{eff}} = 20.00 / (1 + 380.0 / 20.00) = 1.000\text{ nM}$.
2. **Proofreading discrimination:** $\Phi_{\text{disc}} = [(0.50 + 1.30)/(0.50 + 0.0050)]^4 = (1.80 / 0.505)^4 = 161.4$.
3. **Clearance margin:** $E_{\text{crit}} = (2.20 - 0.40)/0.050 = 36.0\text{ cells}$, giving margin $54.0 / 36.0 = 1.500$.
4. **Compensated intensity:** $x_{\text{comp},1} = (900.0 - 0.10 \times 300.0) / (1 - 0.020) = 870.0 / 0.980 = 887.76\text{ AU}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five algebraic inequalities does not validate a biological reagent, therapeutic antibody, or vaccine construct, and this guide supplies no human dosing, clinical trial design, regulatory strategy, or wet-lab protocol. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
