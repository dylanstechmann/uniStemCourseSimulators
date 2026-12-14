# Multi-Constraint Sensor-DAQ Front-End Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Instrumentation and Sensors 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`instrumentation-and-sensors:project-m1-headroom` through `instrumentation-and-sensors:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [sensor-daq-rehearsal.csv](/api/v1/courses/instrumentation-and-sensors/resources/assignments/sensor-daq-rehearsal.csv) (`R_DAQ_1`, `R_DAQ_2`)
- Project candidate table: [sensor-daq-candidates.csv](/api/v1/courses/instrumentation-and-sensors/resources/assessment-specs/sensor-daq-candidates.csv) (`P_S1`, `P_S2`, `P_S3`, `P_S4`)

## 1. Purpose and Model Equations

Designing a strain-bridge data-acquisition front end requires satisfying coupled algebraic constraints across full-scale amplifier headroom, common-mode rejection residual, broadband thermal-plus-quantization noise floor, anti-aliasing stopband rejection, and bridge self-heating temperature rise. All configurations (`R_DAQ_1`, `R_DAQ_2`, `P_S1..P_S4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($k_B = 1.380649 \times 10^{-23}\text{ J/K}$, $T = 300.0\text{ K}$):

1. **Amplified full-scale differential output (rail headroom check):**
   $$V_{\text{out,fs}} = V_{\text{ex}} \, G_F \, (\varepsilon_{\text{fs}} \times 10^{-6}) \, G_{\text{INA}} \quad [\text{V}].$$
2. **Output-referred common-mode residual error:**
   $$V_{\text{cm,err}} = \frac{G_{\text{INA}} \, V_{\text{cm}}}{10^{\text{CMRR}_{\text{dB}}/20}} \times 10^3 \quad [\text{mV}].$$
3. **Combined output-referred analog + ADC quantization RMS noise:**
   $$V_{n,\text{tot}} = \sqrt{G_{\text{INA}}^2 \left(4 k_B T R_b + e_{n,\text{amp}}^2\right)\left(\frac{\pi}{2} f_c\right) + \frac{(V_{\text{FSR}} / 2^N)^2}{12}} \times 10^3 \quad [\text{mV}].$$
4. **Second-order Butterworth alias attenuation at $f_{\text{alias}} = f_s - f_{\text{sig}}$:**
   $$A_{\text{alias}} = \frac{1}{\sqrt{1 + \left(\frac{f_s - f_{\text{sig}}}{f_c}\right)^4}}.$$
5. **Bridge resistor self-heating temperature rise:**
   $$\Delta T_{\text{sh}} = \frac{(V_{\text{ex}} / 2)^2}{R_b \, G_{\text{th}}} \quad [\text{K}].$$

## 2. Project Screening Thresholds and Tasks (`P_S1..P_S4`)

For the four fictional project candidates `P_S1`, `P_S2`, `P_S3`, and `P_S4` in `sensor-daq-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Output rail headroom bound: $V_{\text{out,fs}} \le 4.50\text{ V}$
- Common-mode error bound: $V_{\text{cm,err}} \le 2.50\text{ mV}$
- Combined noise floor bound: $V_{n,\text{tot}} \le 0.250\text{ mV}$ ($250\ \mu\text{V}$)
- Anti-aliasing rejection bound: $A_{\text{alias}} \le 0.0100$ ($-40\text{ dB}$)
- Self-heating rise bound: $\Delta T_{\text{sh}} \le 1.50\text{ K}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $V_{\text{out,fs}}$ for every candidate (`P_S1..P_S4`) and verify margin below $4.50\text{ V}$.
2. Compute $V_{\text{cm,err}}$ in $\text{mV}$ for each candidate and compare against the $2.50\text{ mV}$ threshold.
3. Compute combined analog-plus-quantization RMS noise $V_{n,\text{tot}}$ in $\text{mV}$ for each candidate and check against $0.250\text{ mV}$.
4. Compute 2nd-order Butterworth alias attenuation $A_{\text{alias}}$ and bridge self-heating $\Delta T_{\text{sh}}$ for each candidate.
5. Apply all five thresholds jointly to `P_S1..P_S4`, identify every passing candidate (`P_S1` and `P_S4`), and document the single-channel anti-aliasing failure of `P_S2` ($A_{\text{alias}} = 0.03588 > 0.0100$) and the five-channel failure of `P_S3`.
6. Identify at least two simplifying model idealizations (e.g., white noise neglecting $1/f$ flicker, infinite source-balance CMRR, ideal 2nd-order filter without op-amp GBW roll-off, or lumped steady-state self-heating) and propose an orthogonal diagnostic check for each.
7. Separate mathematical constraint screening from medical-device regulatory clearance (FDA/EMA), clinical diagnosis, commercial deployment, or human dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DAQ_1` and `R_DAQ_2` | **Practice gradebook**: Multi-constraint sensor-DAQ project rehearsal |
| M1 | 13 | Headroom & full-scale gain budget (Task 1) | Case studio: `instrumentation-and-sensors:project-m1-headroom` |
| M2 | 13 | Common-mode rejection residual (Task 2) | Case studio: `instrumentation-and-sensors:project-m2-cmrr` |
| M3 | 13 | Analog + ADC quantization noise floor (Task 3) | Case studio: `instrumentation-and-sensors:project-m3-noise` |
| M4 | 14 | Alias rejection, self-heating & selection (Tasks 4–5) | Case studio: `instrumentation-and-sensors:project-m4-alias-thermal` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `instrumentation-and-sensors:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DAQ_1` and `R_DAQ_2`)

Before analyzing `P_S1..P_S4`, verify your calculation pipeline on [sensor-daq-rehearsal.csv](/api/v1/courses/instrumentation-and-sensors/resources/assignments/sensor-daq-rehearsal.csv) using the same five thresholds ($V_{\text{out,fs}} \le 4.50\text{ V}$, $V_{\text{cm,err}} \le 2.50\text{ mV}$, $V_{n,\text{tot}} \le 0.250\text{ mV}$, $A_{\text{alias}} \le 0.0100$, $\Delta T_{\text{sh}} \le 1.50\text{ K}$). In this rehearsal pair, `R_DAQ_1` passes every check ($V_{\text{out,fs}} = 3.750\text{ V}$, $V_{\text{cm,err}} = 1.976\text{ mV}$, $V_{n,\text{tot}} = 0.06254\text{ mV}$, $A_{\text{alias}} = 1.795 \times 10^{-3}$, $\Delta T_{\text{sh}} = 0.7143\text{ K}$), whereas `R_DAQ_2` fails all five criteria. Confirm your numbers in the scheduled **Multi-constraint sensor-DAQ project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DAQ`

Consider a distinct fictional candidate `X_DAQ` with $V_{\text{ex}} = 4.00\text{ V}$, $G_F = 2.00$, $\varepsilon_{\text{fs}} = 1500\ \mu\varepsilon$, $G_{\text{INA}} = 320$, $V_{\text{cm}} = 2.00\text{ V}$, $\text{CMRR}_{\text{dB}} = 110\text{ dB}$, $R_b = 350\ \Omega$, $e_{n,\text{amp}} = 9.0\text{ nV}/\sqrt{\text{Hz}}$, $f_c = 500\text{ Hz}$, $f_s = 11{,}000\text{ Hz}$, $f_{\text{sig}} = 200\text{ Hz}$, $V_{\text{FSR}} = 5.00\text{ V}$, $N = 16$, and $G_{\text{th}} = 0.020\text{ W/K}$:

1. **Full-scale headroom:** $V_{\text{out,fs}} = 4.00 \times 2.00 \times 0.00150 \times 320 = 3.840\text{ V} \le 4.50\text{ V}$.
2. **Common-mode residual:** $V_{\text{cm,err}} = \frac{320 \times 2.00}{10^{5.5}} \times 10^3 = 2.024\text{ mV} \le 2.50\text{ mV}$.
3. **Combined RMS noise:** Input-referred white density is $\sqrt{4 k_B (300)(350) + (9.0\times 10^{-9})^2} = 9.316\text{ nV}/\sqrt{\text{Hz}}$; over $\text{ENBW} = \frac{\pi}{2}(500) = 785.40\text{ Hz}$ and $G_{\text{INA}} = 320$, analog RMS noise is $83.55\ \mu\text{V}$, combined in quadrature with $e_q = 76.294/\sqrt{12} = 22.02\ \mu\text{V}$ to give $V_{n,\text{tot}} = 0.08641\text{ mV} \le 0.250\text{ mV}$.
4. **Alias rejection and self-heating:** $A_{\text{alias}} = \left[1 + (10{,}800/500)^4\right]^{-1/2} = 2.143 \times 10^{-3} \le 0.0100$, and $\Delta T_{\text{sh}} = (2.00)^2 / (350 \times 0.020) = 0.5714\text{ K} \le 1.50\text{ K}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish hardware EMC compliance, medical-device regulatory clearance (FDA/EMA), clinical diagnostic accuracy, or human safety. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
