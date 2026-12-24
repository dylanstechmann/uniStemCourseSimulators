# Coupled Thermal-Hydraulic & Fuel-Materials Screening Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Nuclear Thermal-Hydraulics, Shielding & Fuel Materials 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`nuclear-thermal-hydraulics-materials:project-m1-hydraulics-dnb` through `nuclear-thermal-hydraulics-materials:project-m5-limits-scope`) save private responses locally; nothing is collected, submitted, or graded.
**Data resources:**
- Rehearsal table: [th-materials-rehearsal.csv](/api/v1/courses/nuclear-thermal-hydraulics-materials/resources/assignments/th-materials-rehearsal.csv) (`R_THM_1`, `R_THM_2`)
- Project candidate table: [th-materials-candidates.csv](/api/v1/courses/nuclear-thermal-hydraulics-materials/resources/assessment-specs/th-materials-candidates.csv) (`P_THM1`, `P_THM2`, `P_THM3`, `P_THM4`)

## 1. Purpose and Model Equations

Preliminary nuclear thermal-hydraulic and materials scoping evaluates candidate concepts across six coupled algebraic checks covering two-phase exit void fraction, boiling-crisis margin, passive decay-heat circulation, two-layer neutron shielding, oxide fuel thermal conductivity integral, and structural void swelling ($g = 9.81\text{ m/s}^2$, $1\text{ yr} = 3.1536 \times 10^7\text{ s}$):

1. **Exit void fraction:**
   $$\alpha_{\text{exit}} = \frac{1}{1 + \left(\frac{1 - x_e}{x_e}\right)\left(\frac{\rho_g}{\rho_f}\right) S}.$$
2. **Minimum DNBR margin:**
   $$\text{MDNBR} = \frac{q''_{\text{CHF}}}{q''_{\text{peak}}}.$$
3. **Steady single-phase natural-circulation decay-heat loop temperature rise:**
   $$\Delta T_{\text{nc}} = \left(\frac{\dot{Q}_{\text{dec}}^2 R_{\text{loop}}}{2\,\rho_0^2\,\beta\,g\,c_p^2\,\Delta z_{\text{th}}}\right)^{1/3} \quad [\text{K}].$$
4. **Two-layer fast-neutron shield transmission:**
   $$T_n = \exp\!\left[-\left(\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2\right)\right].$$
5. **Peak fuel centerline temperature (phonon conductivity integral with $f_p = \frac{1 - p}{1 + 1.5\,p}$):**
   $$T_{cl} = \frac{(A + B T_s)\,\exp\!\left(\frac{B q'_{\text{peak}}}{4\pi f_p}\right) - A}{B} \quad [\text{K}].$$
6. **Cumulative structural alloy void swelling:**
   $$\frac{\Delta V}{V_0} = \max\!\left[0,\; S_0\,\left(\bar{\sigma}_D\,\phi_{\text{fast}}\,t_{\text{yr}}\, (3.1536 \times 10^7) - \text{dpa}_0\right)\right] \quad [\%].$$

## 2. Project Screening Thresholds and Tasks (`P_THM1..P_THM4`)

Test each fictional project candidate `P_THM1`–`P_THM4` in `th-materials-candidates.csv` against all six synthetic screening thresholds:
- Exit void fraction bound: $\alpha_{\text{exit}} \le 0.750$
- Minimum DNBR margin: $\text{MDNBR} \ge 1.40$
- Passive decay-heat loop rise: $\Delta T_{\text{nc}} \le 65.0\text{ K}$
- Fast-neutron shield transmission: $T_n \le 1.00 \times 10^{-4}$
- Fuel centerline temperature bound: $T_{cl} \le 1950\text{ K}$
- Structural void swelling bound: $\Delta V / V_0 \le 4.00\%$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\alpha_{\text{exit}}$ and $\text{MDNBR}$ for every candidate (`P_THM1`–`P_THM4`) and verify both thresholds.
2. Compute passive decay-heat loop $\Delta T_{\text{nc}}$ for all four candidates.
3. Compute two-layer neutron transmission $T_n$ for all four candidates.
4. Compute porosity-corrected $f_p$, fuel centerline temperature $T_{cl}$, and cumulative void swelling $\Delta V / V_0$ for all four candidates.
5. Apply all six thresholds jointly to `P_THM1`–`P_THM4`, identify every passing candidate (`P_THM1` and `P_THM4`), and document the single-channel boiling-crisis failure of `P_THM2` ($\text{MDNBR} = 1.250 < 1.40$) and multi-channel failure of `P_THM3`.
6. Identify at least two simplifying model assumptions (e.g., constant slip $S$, Boussinesq single-phase natural circulation, scalar removal cross section $\Sigma_R$, phonon-only $k_f(T)$, or bilinear swelling without stress coupling) and propose an orthogonal check for each.
7. Separate mathematical threshold screening from NRC reactor licensing, operational safety claims, enrichment feasibility, and human radiation dosing.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 6 metrics on `R_THM_1` and `R_THM_2` | **Practice gradebook**: Coupled thermal-hydraulics and materials project rehearsal |
| M1 | 13 | Two-phase void fraction & MDNBR margins (Task 1) | Case studio: `nuclear-thermal-hydraulics-materials:project-m1-hydraulics-dnb` |
| M2 | 13 | Passive natural-circulation decay-heat loop (Task 2) | Case studio: `nuclear-thermal-hydraulics-materials:project-m2-natural-circ` |
| M3 | 13 | Multi-layer fast-neutron shielding (Task 3) | Case studio: `nuclear-thermal-hydraulics-materials:project-m3-shielding` |
| M4 | 14 | Fuel $T_{cl}$, void swelling & candidate selection (Tasks 4–5) | Case studio: `nuclear-thermal-hydraulics-materials:project-m4-fuel-swelling` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `nuclear-thermal-hydraulics-materials:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_THM_1` and `R_THM_2`)

Before evaluating `P_THM1`–`P_THM4`, verify your script or hand calculation on [th-materials-rehearsal.csv](/api/v1/courses/nuclear-thermal-hydraulics-materials/resources/assignments/th-materials-rehearsal.csv). In this rehearsal pair, `R_THM_1` clears every threshold ($\alpha_{\text{exit}} = 0.6698$, $\text{MDNBR} = 1.800$, $\Delta T_{\text{nc}} = 51.71\text{ K}$, $T_n = 3.200 \times 10^{-5}$, $T_{cl} = 1450.77\text{ K}$, $\Delta V/V_0 = 2.727\%$), whereas `R_THM_2` violates all six bounds.

## 5. Worked Example: Separate Synthetic Candidate `X_THM`

Consider a separate fictional candidate `X_THM` with $x_e = 0.135$, $\rho_f = 740\text{ kg/m}^3$, $\rho_g = 36\text{ kg/m}^3$, $S = 1.65$, $q''_{\text{peak}} = 1.28\text{ MW/m}^2$, $q''_{\text{CHF}} = 2.24\text{ MW/m}^2$, $\dot{Q}_{\text{dec}} = 11.0\text{ MW}$, $R_{\text{loop}} = 2500\text{ m}^{-4}$, $\rho_0 = 780\text{ kg/m}^3$, $\beta = 1.40 \times 10^{-3}\text{ K}^{-1}$, $c_p = 4500\text{ J/(kg}\cdot\text{K)}$, $\Delta z_{\text{th}} = 8.20\text{ m}$, $\Sigma_{R,1} = 0.160\text{ cm}^{-1}$, $t_1 = 24.0\text{ cm}$, $\Sigma_{R,2} = 0.105\text{ cm}^{-1}$, $t_2 = 62.0\text{ cm}$, $A = 0.0420\text{ m}\cdot\text{K/W}$, $B = 2.20 \times 10^{-4}\text{ m/W}$, $T_s = 675\text{ K}$, $q'_{\text{peak}} = 31{,}500\text{ W/m}$, $p = 0.050$, $\bar{\sigma}_D = 8.50 \times 10^{-22}\text{ cm}^2$, $\phi_{\text{fast}} = 2.45 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$, $t_{\text{yr}} = 3.00\text{ yr}$, $\text{dpa}_0 = 10.0$, and $S_0 = 0.250\%/\text{dpa}$:

1. **Hydraulics & DNB:** $\alpha_{\text{exit}} = 0.6604 \le 0.750$ and $\text{MDNBR} = 1.7500 \ge 1.40$.
2. **Natural circulation & shielding:** $\Delta T_{\text{nc}} = 47.77\text{ K} \le 65.0\text{ K}$ and $T_n = 3.1993 \times 10^{-5} \le 1.00 \times 10^{-4}$.
3. **Fuel centerline & swelling:** $T_{cl} = 1425.3\text{ K} \le 1950\text{ K}$ and $\Delta V/V_0 = 2.426\% \le 4.00\%$.

## 6. Limitations and Provenance

All candidates and thresholds are synthetic teaching models. Satisfying six algebraic screening inequalities provides no NRC or international reactor licensing claim, operational scram procedure, fuel qualification, enrichment feasibility, or human radiation dosing evaluation. Original guide and synthetic CSVs: CC BY 4.0, AI-assisted authoring.
