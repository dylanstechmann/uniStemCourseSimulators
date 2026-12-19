# Coupled Core–Shielding Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Nuclear Engineering 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`nuclear-engineering:project-m1-criticality` through `nuclear-engineering:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [core-shielding-rehearsal.csv](/api/v1/courses/nuclear-engineering/resources/assignments/core-shielding-rehearsal.csv) (`R_CORE_1`, `R_CORE_2`)
- Project candidate table: [core-shielding-candidates.csv](/api/v1/courses/nuclear-engineering/resources/assessment-specs/core-shielding-candidates.csv) (`P_N1`, `P_N2`, `P_N3`, `P_N4`)

## 1. Purpose and Model Equations

Preliminary nuclear system scoping requires satisfying coupled algebraic constraints across neutron criticality, fission-product xenon poisoning, 1D fuel-pin thermal conduction, broad-beam gamma shielding, and fast-neutron displacement damage. All configurations (`R_CORE_1`, `R_CORE_2`, `P_N1..P_N4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($\gamma_I + \gamma_X = 0.0665$, $\sigma_{a,X} = 2.60 \times 10^{-18}\text{ cm}^2$, $\lambda_X = 2.11 \times 10^{-5}\text{ s}^{-1}$, $\nu = 2.43$, and $1\text{ yr} = 3.1536 \times 10^7\text{ s}$):

1. **Modified one-group criticality:**
   $$k_{\text{eff}} = \frac{k_\infty}{1 + M^2 B_g^2}.$$
2. **Equilibrium ${}^{135}\text{Xe}$ reactivity worth magnitude (in $\text{pcm} = 10^5 \times |\rho|$):**
   $$|\rho_{X,\infty}| = 10^5\,\frac{(\gamma_I + \gamma_X)\,\sigma_{a,X}\,\phi_{\text{th}}}{\nu\,(\lambda_X + \sigma_{a,X}\,\phi_{\text{th}})} \quad [\text{pcm}].$$
3. **Peak 1D fuel centerline temperature:**
   $$T_{\text{max}} = T_{\text{cool}} + q'_{\text{max}}\,\mathcal{R}_{\text{pin}} \quad [\text{K}].$$
4. **Broad-beam gamma shield transmission factor:**
   $$T_\gamma = B_{\text{sh}}\,e^{-\mu x_{\text{sh}}}.$$
5. **Annual fast-neutron NRT displacement damage rate:**
   $$\dot{D}_{\text{dpa}} = \bar{\sigma}_D\,\phi_{\text{fast}}\,(3.1536 \times 10^7) \quad [\text{dpa/yr}].$$

## 2. Project Screening Thresholds and Tasks (`P_N1..P_N4`)

For the four fictional project candidates `P_N1`, `P_N2`, `P_N3`, and `P_N4` in `core-shielding-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Criticality feasibility: $k_{\text{eff}} \ge 1.000$
- Equilibrium xenon defect bound: $|\rho_{X,\infty}| \le 2400\text{ pcm}$
- Fuel centerline temperature bound: $T_{\text{max}} \le 1800\text{ K}$
- Broad-beam shield transmission bound: $T_\gamma \le 1.00 \times 10^{-3}$
- Annual structural damage bound: $\dot{D}_{\text{dpa}} \le 12.0\text{ dpa/yr}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $k_{\text{eff}}$ and excess reactivity $\rho = (k_{\text{eff}} - 1)/k_{\text{eff}}$ in pcm for every candidate (`P_N1..P_N4`).
2. Compute equilibrium xenon reactivity magnitude $|\rho_{X,\infty}|$ in pcm for each candidate and compare against the saturation limit $\frac{\gamma_I+\gamma_X}{\nu} \times 10^5 = 2737\text{ pcm}$.
3. Compute peak centerline temperature $T_{\text{max}}$ for each candidate and evaluate margin below $1800\text{ K}$.
4. Compute broad-beam gamma transmission $T_\gamma$ and annual damage $\dot{D}_{\text{dpa}}$ for each candidate.
5. Apply all five thresholds jointly to `P_N1..P_N4`, identify every passing candidate (`P_N1` and `P_N4`), and document the single-channel shielding failure of `P_N2` ($T_\gamma = 4.480 \times 10^{-3} > 1.00 \times 10^{-3}$) and multi-channel failure of `P_N3`.
6. Identify at least two simplifying model idealizations (e.g., uniform one-group $M^2$, point xenon flux averaging, constant pin resistance $\mathcal{R}_{\text{pin}}$, point-kernel buildup, or temperature-uncorrected NRT-dpa) and propose an orthogonal analytical check for each.
7. Separate mathematical constraint satisfaction from reactor licensing, operational safety justification, enrichment feasibility, or commercial deployment claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_CORE_1` and `R_CORE_2` | **Practice gradebook**: Coupled core-shielding project rehearsal |
| M1 | 13 | Criticality buckling & $k_{\text{eff}}$ margins (Task 1) | Case studio: `nuclear-engineering:project-m1-criticality` |
| M2 | 13 | Equilibrium ${}^{135}\text{Xe}$ defect & saturation scaling (Task 2) | Case studio: `nuclear-engineering:project-m2-xenon` |
| M3 | 13 | 1D pin thermal conduction margins (Task 3) | Case studio: `nuclear-engineering:project-m3-thermal` |
| M4 | 14 | Gamma shielding, NRT-dpa & candidate selection (Tasks 4–5) | Case studio: `nuclear-engineering:project-m4-shielding-dpa` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `nuclear-engineering:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_CORE_1` and `R_CORE_2`)

Before analyzing `P_N1..P_N4`, verify your calculation pipeline on [core-shielding-rehearsal.csv](/api/v1/courses/nuclear-engineering/resources/assignments/core-shielding-rehearsal.csv) using the same five thresholds ($k_{\text{eff}} \ge 1.000$, $|\rho_{X,\infty}| \le 2400\text{ pcm}$, $T_{\text{max}} \le 1800\text{ K}$, $T_\gamma \le 1.00 \times 10^{-3}$, $\dot{D}_{\text{dpa}} \le 12.0\text{ dpa/yr}$). In this rehearsal pair, `R_CORE_1` passes every check ($k_{\text{eff}} = 1.04027$, $|\rho_{X,\infty}| = 2066\text{ pcm}$, $T_{\text{max}} = 1630\text{ K}$, $T_\gamma = 3.010 \times 10^{-4}$, $\dot{D}_{\text{dpa}} = 8.515\text{ dpa/yr}$), whereas `R_CORE_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled core-shielding project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_CORE`

Consider a distinct fictional candidate `X_CORE` with $k_\infty = 1.230$, $M^2 = 60.0\text{ cm}^2$, $B_g^2 = 3.00 \times 10^{-3}\text{ cm}^{-2}$, $\phi_{\text{th}} = 2.40 \times 10^{13}\text{ cm}^{-2}\cdot\text{s}^{-1}$, $T_{\text{cool}} = 575\text{ K}$, $q'_{\text{max}} = 24{,}000\text{ W/m}$, $\mathcal{R}_{\text{pin}} = 0.0410\text{ m}\cdot\text{K/W}$, $\mu = 0.450\text{ cm}^{-1}$, $x_{\text{sh}} = 20.0\text{ cm}$, $B_{\text{sh}} = 5.50$, $\bar{\sigma}_D = 8.00 \times 10^{-22}\text{ cm}^2$, and $\phi_{\text{fast}} = 3.00 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$:

1. **Criticality:** $k_{\text{eff}} = \frac{1.230}{1 + 60.0 \times 0.00300} = \frac{1.230}{1.180} = 1.04237 \ge 1.000$.
2. **Xenon defect:** $\sigma_{a,X}\phi_{\text{th}} = 6.240 \times 10^{-5}\text{ s}^{-1}$, so $|\rho_{X,\infty}| = 10^5 \times \frac{0.0665 \times 6.240 \times 10^{-5}}{2.43 \times (2.11 + 6.240) \times 10^{-5}} = 2045\text{ pcm} \le 2400\text{ pcm}$.
3. **Peak centerline temperature:** $T_{\text{max}} = 575 + 24{,}000(0.0410) = 1559\text{ K} \le 1800\text{ K}$.
4. **Gamma transmission and dpa:** $T_\gamma = 5.50\,e^{-9.00} = 6.788 \times 10^{-4} \le 1.00 \times 10^{-3}$, and $\dot{D}_{\text{dpa}} = 8.00 \times 10^{-22} \times 3.00 \times 10^{14} \times 3.1536 \times 10^7 = 7.569\text{ dpa/yr} \le 12.0\text{ dpa/yr}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish reactor safety, licensing compliance (NRC or international), fuel qualification, or operational readiness, and human radiation dosing and enrichment designs are strictly excluded. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
