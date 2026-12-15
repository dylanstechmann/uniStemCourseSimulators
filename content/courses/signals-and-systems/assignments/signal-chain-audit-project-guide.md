# Multi-Constraint Signal-Chain Design & Spectral Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Signals and Systems 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`signals-and-systems:project-m1-droop-aliasing` through `signals-and-systems:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [signal-chain-rehearsal.csv](/api/v1/courses/signals-and-systems/resources/assignments/signal-chain-rehearsal.csv) (`R_SIG_1`, `R_SIG_2`)
- Project candidate table: [signal-chain-candidates.csv](/api/v1/courses/signals-and-systems/resources/assessment-specs/signal-chain-candidates.csv) (`P_S1`, `P_S2`, `P_S3`, `P_S4`)

## 1. Purpose and Governing Model Equations

Designing a mixed-signal acquisition and spectral-monitoring chain requires balancing analog anti-aliasing selectivity, passband fidelity, end-to-end group delay, DFT spectral resolution, and discrete IIR pole stability margin. All configurations (`R_SIG_1`, `R_SIG_2`, `X_SIG`, `P_S1..P_S4`) are strictly synthetic mathematical models evaluated using the following five metrics:

1. **Passband droop at $f_{\text{pb}}$:**
   $$D_{\text{pb}} = 10\log_{10}\!\left(1 + \left(\frac{f_{\text{pb}}}{f_c}\right)^{2N}\right) \quad [\text{dB}].$$
2. **First-image anti-aliasing attenuation at $f_{\text{img}} = f_s - f_{\text{pb}}$:**
   $$A_{\text{AA}} = 10\log_{10}\!\left(1 + \left(\frac{f_s - f_{\text{pb}}}{f_c}\right)^{2N}\right) \quad [\text{dB}].$$
3. **Total low-frequency chain group delay (Butterworth + ZOH + symmetric $M_{\text{tap}}$ FIR):**
   $$\tau_{\text{tot}} = 1000\left[\frac{1}{2\pi f_c \sin(\pi / (2N))} + \frac{1}{2 f_s} + \frac{M_{\text{tap}} - 1}{2 f_s}\right] \quad [\text{ms}].$$
4. **DFT frequency bin spacing:**
   $$\Delta f = \frac{f_s}{N_{\text{FFT}}} \quad [\text{Hz}].$$
5. **Discrete IIR pole stability margin:** recorded directly as `iir_pole_radius` $r_{\max}$ relative to the unit circle $|z| = 1$.

## 2. Project Screening Thresholds and Tasks (`P_S1..P_S4`)

For the four fictional candidates `P_S1`, `P_S2`, `P_S3`, and `P_S4` in `signal-chain-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Passband droop bound: $D_{\text{pb}} \le 0.50\text{ dB}$
- Image anti-aliasing bound: $A_{\text{AA}} \ge 40.0\text{ dB}$
- Total chain group delay bound: $\tau_{\text{tot}} \le 4.00\text{ ms}$
- Spectral resolution bound: $\Delta f \le 10.0\text{ Hz}$
- Discrete IIR pole radius margin: $r_{\max} \le 0.920$

Complete the seven project tasks across Milestones M1–M5:
1. Compute passband droop $D_{\text{pb}}$ and first-image attenuation $A_{\text{AA}}$ in dB for every candidate (`P_S1..P_S4`).
2. Compute total group delay $\tau_{\text{tot}}$ in milliseconds (analog Butterworth + ZOH + symmetric FIR) for each candidate.
3. Compute DFT bin spacing $\Delta f$ in Hz and verify the IIR pole radius bound $r_{\max} \le 0.920$ for each candidate.
4. Apply all five thresholds jointly to `P_S1..P_S4`, identify every passing candidate (`P_S1` and `P_S4`), and document the single-channel anti-aliasing failure of `P_S2` ($A_{\text{AA}} = 31.8380\text{ dB} < 40.0\text{ dB}$) and multi-channel failure of `P_S3`.
5. Quantify why lowering `P_S2`'s cutoff $f_c$ without raising $f_s$ trades off against droop $D_{\text{pb}}$ and delay $\tau_{\text{tot}}$.
6. Identify at least two simplifying model idealizations (e.g., evaluating $\tau_{\text{BW}}$ only at $\omega = 0$, ignoring passband group-delay peaking near $f_c$, neglecting analog component tolerance, or omitting finite-word-length pole perturbation) and propose an analytical check for each.
7. Separate mathematical threshold screening from hardware regulatory certification, FCC RF compliance, or clinical diagnostic-device claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_SIG_1` and `R_SIG_2` | **Practice gradebook**: Multi-constraint signal-chain project rehearsal |
| M1 | 13 | Passband droop & image attenuation (Task 1) | Case studio: `signals-and-systems:project-m1-droop-aliasing` |
| M2 | 13 | Analog + ZOH + FIR group delay (Task 2) | Case studio: `signals-and-systems:project-m2-group-delay` |
| M3 | 13 | DFT bin resolution & IIR pole radius margin (Task 3) | Case studio: `signals-and-systems:project-m3-dft-stability` |
| M4 | 14 | Joint 5-threshold candidate selection (Tasks 4–5) | Case studio: `signals-and-systems:project-m4-candidate-selection` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `signals-and-systems:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_SIG_1` and `R_SIG_2`)

Before analyzing `P_S1..P_S4`, verify your calculation workflow on [signal-chain-rehearsal.csv](/api/v1/courses/signals-and-systems/resources/assignments/signal-chain-rehearsal.csv) using the identical five thresholds ($D_{\text{pb}} \le 0.50\text{ dB}$, $A_{\text{AA}} \ge 40.0\text{ dB}$, $\tau_{\text{tot}} \le 4.00\text{ ms}$, $\Delta f \le 10.0\text{ Hz}$, $r_{\max} \le 0.920$). In this rehearsal pair, `R_SIG_1` satisfies all five checks ($D_{\text{pb}} = 0.1662\text{ dB}$, $A_{\text{AA}} = 53.5206\text{ dB}$, $\tau_{\text{tot}} = 2.7992\text{ ms}$, $\Delta f = 9.3750\text{ Hz}$, $r_{\max} = 0.860$), whereas `R_SIG_2` fails every threshold. Confirm your numbers in the scheduled **Multi-constraint signal-chain project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_SIG`

Consider a distinct fictional candidate `X_SIG` with $f_c = 420.0\text{ Hz}$, $N = 4$, $f_{\text{pb}} = 280.0\text{ Hz}$, $f_s = 2200.0\text{ Hz}$, $M_{\text{tap}} = 9$, $N_{\text{FFT}} = 256$, and $r_{\max} = 0.875$:

1. **Passband Droop:** $D_{\text{pb}} = 10\log_{10}(1 + (280/420)^8) = 0.1662\text{ dB} \le 0.50\text{ dB}$.
2. **Image Attenuation:** $f_{\text{img}} = 2200 - 280 = 1920\text{ Hz}$, giving $A_{\text{AA}} = 10\log_{10}(1 + (1920/420)^8) = 52.8042\text{ dB} \ge 40.0\text{ dB}$.
3. **Total Group Delay:** $\tau_{\text{tot}} = 1000\left[\frac{1}{2\pi(420)\sin(\pi/8)} + \frac{0.5}{2200} + \frac{4}{2200}\right] = 0.9903 + 0.2273 + 1.8182 = 3.0357\text{ ms} \le 4.00\text{ ms}$.
4. **DFT Resolution and Pole Radius:** $\Delta f = 2200 / 256 = 8.5938\text{ Hz} \le 10.0\text{ Hz}$ and $r_{\max} = 0.875 \le 0.920$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic inequalities does not establish hardware qualification, RF spectral compliance, or biomedical diagnostic validity. Original guide and synthetic CSVs: CC BY 4.0, AI-assisted authoring.
