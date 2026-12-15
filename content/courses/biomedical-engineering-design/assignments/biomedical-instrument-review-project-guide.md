# Coupled Biomedical Instrument Verification Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Biomedical Engineering Design 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`biomedical-engineering-design:project-m1-isolation-noise` through `biomedical-engineering-design:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [biomedical-instrument-rehearsal.csv](/api/v1/courses/biomedical-engineering-design/resources/assignments/biomedical-instrument-rehearsal.csv) (`R_BIO_1`, `R_BIO_2`)
- Project candidate table: [biomedical-instrument-candidates.csv](/api/v1/courses/biomedical-engineering-design/resources/assessment-specs/biomedical-instrument-candidates.csv) (`P_B1`, `P_B2`, `P_B3`, `P_B4`)

## 1. Purpose and Model Equations

Preliminary biomedical instrument concept review requires verifying coupled algebraic constraints spanning galvanic isolation leakage, analog front-end thermal/amplifier noise, conceptual bioheat temperature elevation, cyclic Goodman fatigue margin, and measurement-system Gage R&R capability. All configurations (`R_BIO_1`, `R_BIO_2`, `P_B1..P_B4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($V_{\text{mains}} = 240.0\text{ V}$, $f_{\text{mains}} = 60.0\text{ Hz}$, $k_B = 1.380649 \times 10^{-23}\text{ J/K}$, $T_{\text{amb}} = 300.0\text{ K}$, $\rho_{\text{tissue}} = 1050.0\text{ kg/m}^3$, $W_b = 3600.0\text{ W}/(\text{m}^3\cdot\text{K})$, $\sigma_u = 600.0\text{ MPa}$):

1. **Mains capacitive isolation leakage current:**
   $$I_{\text{leak}} = 2\pi\,f_{\text{mains}}\,V_{\text{mains}}\,\left(C_{\text{iso}}\times 10^{-12}\right) \times 10^6 \quad [\mu\text{A}].$$
2. **Input-referred AFE RMS noise (first-order bandwidth $B_n = \frac{\pi}{2} f_{-3\text{dB}}$):**
   $$v_{n,\text{rms}} = \sqrt{\left[(e_n\times 10^{-9})^2 + 4\,k_B\,T_{\text{amb}}\,\left(R_s\times 10^3\right)\right]\left(\frac{\pi}{2}\,f_{-3\text{dB}}\right)} \times 10^6 \quad [\mu\text{V}_{\text{rms}}].$$
3. **Conceptual steady-state tissue interface temperature rise:**
   $$\Delta T_{\text{ss}} = \frac{\rho_{\text{tissue}}\,\text{SAR}}{W_b} \quad [\text{K}].$$
4. **Modified Goodman cyclic fatigue safety factor:**
   $$n_f = \left(\frac{K_f\,\sigma_a}{\sigma_e} + \frac{\sigma_m}{\sigma_u}\right)^{-1}.$$
5. **ANOVA Gage R&R metrology capability:**
   $$\%GRR = 100 \cdot \frac{\sigma_{\text{GRR}}}{\sqrt{\sigma_{\text{part}}^2 + \sigma_{\text{GRR}}^2}} \quad [\%].$$

## 2. Project Screening Thresholds and Tasks (`P_B1..P_B4`)

For the four fictional instrument candidates `P_B1`, `P_B2`, `P_B3`, and `P_B4` in `biomedical-instrument-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Isolation leakage bound: $I_{\text{leak}} \le 10.0\ \mu\text{A}$
- Input-referred AFE RMS noise bound: $v_{n,\text{rms}} \le 1.00\ \mu\text{V}_{\text{rms}}$
- Conceptual bioheat temperature rise bound: $\Delta T_{\text{ss}} \le 1.50\text{ K}$
- Modified Goodman fatigue safety factor: $n_f \ge 1.50$
- Gage R&R metrology capability bound: $\%GRR \le 10.0\%$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $I_{\text{leak}}$ and $v_{n,\text{rms}}$ for every project candidate (`P_B1..P_B4`).
2. Compute conceptual steady-state bioheat temperature rise $\Delta T_{\text{ss}}$ for each candidate and check against $1.50\text{ K}$.
3. Compute modified Goodman fatigue safety factor $n_f$ for each candidate and check against $1.50$.
4. Compute Gage R&R $\%GRR$ for each candidate and check against $10.0\%$.
5. Apply all five thresholds jointly to `P_B1..P_B4`, identify every passing candidate (`P_B1` and `P_B4`), and document the single-channel thermal violation of `P_B2` ($\Delta T_{\text{ss}} = 1.867\text{ K} > 1.50\text{ K}$) and multi-channel failure of `P_B3`.
6. State at least two simplifying model idealizations (e.g., purely capacitive $C_{\text{iso}}$, white-only AFE noise neglecting $1/f$ corners, infinite-medium Pennes steady state, uniaxial smooth Goodman life, or uncorrelated Gage R&R variance) and propose an orthogonal bench check for each.
7. Separate mathematical threshold screening from clinical translation, clinical trials, FDA 510(k)/PMA or EMA regulatory clearance, commercialization, and human dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_BIO_1` and `R_BIO_2` | **Practice gradebook**: Coupled instrument verification rehearsal |
| M1 | 13 | Isolation leakage & AFE RMS noise (Task 1) | Case studio: `biomedical-engineering-design:project-m1-isolation-noise` |
| M2 | 13 | Conceptual bioheat steady-state rise (Task 2) | Case studio: `biomedical-engineering-design:project-m2-transport-thermal` |
| M3 | 13 | Modified Goodman fatigue safety factor (Task 3) | Case studio: `biomedical-engineering-design:project-m3-fatigue-sterilization` |
| M4 | 14 | Gage R&R capability & candidate selection (Tasks 4–5) | Case studio: `biomedical-engineering-design:project-m4-reliability-tolerance` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `biomedical-engineering-design:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_BIO_1` and `R_BIO_2`)

Before analyzing `P_B1..P_B4`, verify your calculation pipeline on [biomedical-instrument-rehearsal.csv](/api/v1/courses/biomedical-engineering-design/resources/assignments/biomedical-instrument-rehearsal.csv) using the same five thresholds ($I_{\text{leak}} \le 10.0\ \mu\text{A}$, $v_{n,\text{rms}} \le 1.00\ \mu\text{V}_{\text{rms}}$, $\Delta T_{\text{ss}} \le 1.50\text{ K}$, $n_f \ge 1.50$, $\%GRR \le 10.0\%$). In this rehearsal pair, `R_BIO_1` passes every check ($I_{\text{leak}} = 6.786\ \mu\text{A}$, $v_{n,\text{rms}} = 0.4321\ \mu\text{V}_{\text{rms}}$, $\Delta T_{\text{ss}} = 0.9333\text{ K}$, $n_f = 1.679$, $\%GRR = 6.652\%$), whereas `R_BIO_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled biomedical instrument verification rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_BIO`

Consider a distinct fictional candidate `X_BIO` with $C_{\text{iso}} = 60.0\text{ pF}$, $e_n = 11.0\text{ nV}/\sqrt{\text{Hz}}$, $R_s = 16.0\text{ k}\Omega$, $f_{-3\text{dB}} = 220\text{ Hz}$, $\text{SAR} = 3.00\text{ W/kg}$, $K_f = 1.30$, $\sigma_a = 62.0\text{ MPa}$, $\sigma_e = 215.0\text{ MPa}$, $\sigma_m = 82.0\text{ MPa}$, $\sigma_{\text{part}} = 1.30$, and $\sigma_{\text{GRR}} = 0.085$:

1. **Isolation leakage:** $I_{\text{leak}} = 2\pi(60.0)(240.0)(60.0\times 10^{-12})\times 10^6 = 5.429\ \mu\text{A} \le 10.0\ \mu\text{A}$.
2. **AFE RMS noise:** With $e_n^2 = 1.210\times 10^{-16}$, $4 k_B T R_s = 2.651\times 10^{-16}\text{ V}^2/\text{Hz}$, and $B_n = 345.58\text{ Hz}$, $v_{n,\text{rms}} = 0.3653\ \mu\text{V}_{\text{rms}} \le 1.00\ \mu\text{V}_{\text{rms}}$.
3. **Bioheat rise:** $\Delta T_{\text{ss}} = 1050(3.00)/3600 = 0.8750\text{ K} \le 1.50\text{ K}$.
4. **Fatigue safety factor:** $n_f = \left(\frac{1.30 \times 62.0}{215.0} + \frac{82.0}{600.0}\right)^{-1} = 1.955 \ge 1.50$.
5. **Gage R&R capability:** $\%GRR = 100(0.085)/\sqrt{1.30^2 + 0.085^2} = 6.525\% \le 10.0\%$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish clinical efficacy, regulatory clearance (FDA 510(k), PMA, or EMA), commercial readiness, or human patient dosing safety. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
