# Integrative Analytical Method-Screening & Multi-Criterion Validation Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Analytical Chemistry 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`analytical-chemistry:project-m1-calibration` through `analytical-chemistry:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [method-validation-rehearsal.csv](/api/v1/courses/analytical-chemistry/resources/assignments/method-validation-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [method-validation-candidates.csv](/api/v1/courses/analytical-chemistry/resources/assessment-specs/method-validation-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Model Equations

Selecting a quantitative analytical method requires satisfying coupled constraints across trace detectability, matrix-interference resilience, chromatographic plate efficiency, peak resolution, and propagated uncertainty budgets. All candidates (`R_ALPHA`, `R_BETA`, `P_A..P_D`) are strictly synthetic mathematical models evaluated without clinical, regulatory, or operational laboratory claims:

1. **Signal-based limit of detection (LOD):**
   $$\text{LOD} = \frac{3\,\sigma_{\text{blank}}}{m} \quad [\mu\text{M}].$$
2. **Standard-addition matrix sensitivity ratio:**
   $$\text{MR} = \frac{m_{\text{SA}}}{m}.$$
3. **van Deemter plate height and column plate count:**
   $$H = A + \frac{B}{1000\,u_{\text{mm/s}}} + C_{\text{ms}}\,u_{\text{mm/s}} \quad [\mu\text{m}], \qquad N = \frac{1000\,L_{\text{mm}}}{H}.$$
4. **Purnell chromatographic resolution:**
   $$R_s = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k_2'}{1 + k_2'}\right).$$
5. **Combined relative standard uncertainty (independent calibration, volumetric, and replicate components):**
   $$u_{\text{rel}} = \sqrt{u_{\text{cal}}^2 + u_{\text{vol}}^2 + u_{\text{rep}}^2} \quad [\%].$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four synthetic method candidates `P_A`, `P_B`, `P_C`, and `P_D` in `method-validation-candidates.csv`, evaluate whether each candidate satisfies all five synthetic screening thresholds:
- Trace detectability: $\text{LOD} \le 0.50\ \mu\text{M}$
- Matrix robustness: $0.85 \le \text{MR} \le 1.15$
- Column efficiency: $N \ge 12{,}000$ theoretical plates
- Baseline separation: $R_s \ge 1.50$
- Combined uncertainty budget: $u_{\text{rel}} \le 3.50\%$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\text{LOD}$ for each candidate and check against the $0.50\ \mu\text{M}$ threshold.
2. Compute matrix sensitivity ratio $\text{MR} = m_{\text{SA}}/m$ for each candidate and diagnose multiplicative matrix suppression or enhancement.
3. Compute $H$, $N$, and $R_s$ for each candidate; determine whether band broadening is axial-diffusion or mass-transfer limited relative to $u_{\text{opt}} = \sqrt{B/C}$.
4. Compute combined relative uncertainty $u_{\text{rel}}$ for each candidate and identify the dominant variance contributor.
5. Apply all five thresholds jointly to `P_A..P_D`, identify every passing candidate (`P_A` and `P_D`), and report the exact binding rejection reason for `P_B` (fails only $\text{LOD} = 0.600\ \mu\text{M} > 0.50\ \mu\text{M}$) and all five failing metrics for `P_C`.
6. Identify at least two idealizing assumptions across the five equations (e.g., homoscedastic blank noise, additive-interference absence in standard additions, Gaussian symmetry in Purnell, independent uncertainty terms) and propose an orthogonal verification check without writing an instrument SOP.
7. Separate synthetic algebraic method screening from regulatory validation (FDA/EMA/ICH), clinical cutoffs, and GMP release.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Integrative method-screening rehearsal |
| M1 | 13 | LOD & matrix-ratio diagnostics (Tasks 1–2) | Case studio: `analytical-chemistry:project-m1-calibration` |
| M2 | 13 | van Deemter & Purnell separation efficiency (Task 3) | Case studio: `analytical-chemistry:project-m2-chromatography` |
| M3 | 13 | Combined uncertainty quadrature & variance budget (Task 4) | Case studio: `analytical-chemistry:project-m3-uncertainty` |
| M4 | 14 | Joint 5-threshold candidate decision (`P_A..P_D`, Task 5) | Case studio: `analytical-chemistry:project-m4-screening` |
| M5 | 14 | Idealizations, orthogonal checks & scope boundaries (Tasks 6–7) | Case studio: `analytical-chemistry:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `P_A..P_D`, verify your workflow on the separate rehearsal table [method-validation-rehearsal.csv](/api/v1/courses/analytical-chemistry/resources/assignments/method-validation-rehearsal.csv) against the identical thresholds ($\text{LOD} \le 0.50\ \mu\text{M}$, $0.85 \le \text{MR} \le 1.15$, $N \ge 12{,}000$, $R_s \ge 1.50$, $u_{\text{rel}} \le 3.50\%$). In this rehearsal pair, `R_ALPHA` passes all five criteria ($\text{LOD} = 0.300\ \mu\text{M}$, $\text{MR} = 0.950$, $N = 20{,}270.3$, $R_s = 2.860$, $u_{\text{rel}} = 2.166\%$), whereas `R_BETA` fails all five criteria ($\text{LOD} = 0.900\ \mu\text{M}$, $\text{MR} = 0.700$, $N = 7{,}042.3$, $R_s = 0.713$, $u_{\text{rel}} = 4.387\%$). Check your exact rehearsal values using the scheduled **Integrative method-screening rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with $\sigma_{\text{blank}} = 0.28$, $m = 3.50\text{ sig}/\mu\text{M}$, $m_{\text{SA}} = 3.36\text{ sig}/\mu\text{M}$, $L = 150.0\text{ mm}$, $A = 2.00\ \mu\text{m}$, $B = 2000\ \mu\text{m}^2/\text{s}$, $C = 2.50\text{ ms}$, $u = 1.00\text{ mm/s}$, $k_2' = 3.00$, $\alpha = 1.10$, $u_{\text{cal}} = 1.20\%$, $u_{\text{vol}} = 1.00\%$, and $u_{\text{rep}} = 1.60\%$:

1. **LOD and matrix ratio:** $\text{LOD} = 3(0.28)/3.50 = 0.240\ \mu\text{M} \le 0.50\ \mu\text{M}$, and $\text{MR} = 3.36/3.50 = 0.960 \in [0.85, 1.15]$.
2. **van Deemter and Purnell:** $H = 2.00 + 2000/1000 + 2.50(1.00) = 6.50\ \mu\text{m}$, giving $N = 150{,}000/6.50 = 23{,}076.9 \ge 12{,}000$ and $R_s = \frac{\sqrt{23{,}076.9}}{4}\left(\frac{0.10}{1.10}\right)\left(\frac{3.00}{4.00}\right) = 2.589 \ge 1.50$.
3. **Combined uncertainty:** $u_{\text{rel}} = \sqrt{1.20^2 + 1.00^2 + 1.60^2} = \sqrt{5.00} = 2.236\% \le 3.50\%$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic mathematical models. Satisfying five algebraic inequalities does not constitute regulatory method validation (ICH/FDA/EMA), clinical qualification, or GMP release authority, and this guide supplies no instrument operating instructions. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
