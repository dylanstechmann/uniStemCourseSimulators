# Low-Noise Sensor Analog Front-End Design Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Analog Electronics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`analog-electronics:project-m1-bandwidth` through `analog-electronics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [sensor-afe-rehearsal.csv](/api/v1/courses/analog-electronics/resources/assignments/sensor-afe-rehearsal.csv) (`R_AFE_1`, `R_AFE_2`)
- Project candidate table: [sensor-afe-candidates.csv](/api/v1/courses/analog-electronics/resources/assessment-specs/sensor-afe-candidates.csv) (`P_AE1`, `P_AE2`, `P_AE3`, `P_AE4`)

## 1. Purpose and Model Equations

Preliminary analog front-end (AFE) design requires satisfying coupled algebraic constraints across closed-loop bandwidth, large-signal slew capability, phase margin stability, input-referred RMS noise, and quiescent DC power. All configurations (`R_AFE_1`, `R_AFE_2`, `P_AE1..P_AE4`) are strictly synthetic mathematical models of a Miller-compensated two-stage op-amp configured in non-inverting gain $G_{CL} = 1 + R_f / R_1$:

1. **Closed-loop $-3\text{ dB}$ bandwidth:**
   $$f_{CL} = \frac{g_{m1}}{2\pi C_c \, G_{CL}} \quad [\text{kHz}].$$
2. **Slew rate and full-power bandwidth:**
   $$\text{SR} = \frac{I_{\text{tail}}}{C_c} \quad [\text{V/\mu s}], \qquad f_{\text{FP}} = \frac{\text{SR}}{2\pi V_{\text{out,p}}} \quad [\text{kHz}].$$
3. **Phase margin at crossover (assuming nulling resistor cancels the RHP zero, $f_{p2} = \frac{g_{m2}}{2\pi C_L}$):**
   $$\text{PM} = 90^\circ - \arctan\!\left(\frac{f_{CL}}{f_{p2}}\right) \quad [\text{deg}].$$
4. **Input-referred RMS noise voltage (white noise over $\Delta f_n = \frac{\pi}{2} f_{CL}$):**
   $$v_{n,\text{in,rms}} = e_{n,\text{in}}\sqrt{\frac{\pi}{2}\,f_{CL}} \quad [\mu\text{V}].$$
5. **Quiescent DC power dissipation:**
   $$P_Q = V_{DD}\,I_{Q,\text{total}} \quad [\text{mW}].$$

## 2. Project Screening Thresholds and Tasks (`P_AE1..P_AE4`)

For the four fictional AFE candidates `P_AE1`, `P_AE2`, `P_AE3`, and `P_AE4` in `sensor-afe-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Closed-loop bandwidth bound: $f_{CL} \ge 100.0\text{ kHz}$
- Full-power slew bandwidth bound: $f_{\text{FP}} \ge 100.0\text{ kHz}$
- Phase margin stability bound: $\text{PM} \ge 60.0^\circ$
- Input-referred RMS noise bound: $v_{n,\text{in,rms}} \le 10.0\text{ }\mu\text{V}$
- Quiescent power budget bound: $P_Q \le 12.0\text{ mW}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $G_{CL}$, $\text{GBW}$, and closed-loop bandwidth $f_{CL}$ for every candidate (`P_AE1..P_AE4`).
2. Compute slew rate $\text{SR}$ and full-power bandwidth $f_{\text{FP}}$ for each candidate and check against $100.0\text{ kHz}$.
3. Compute non-dominant pole $f_{p2}$ and phase margin $\text{PM}$ for each candidate and evaluate stability reserve above $60.0^\circ$.
4. Compute input-referred RMS noise $v_{n,\text{in,rms}}$ and quiescent power $P_Q$ for each candidate.
5. Apply all five thresholds jointly to `P_AE1..P_AE4`, identify every passing candidate (`P_AE1` and `P_AE4`), and document the single-channel phase-margin failure of `P_AE2` ($\text{PM} = 54.66^\circ < 60.0^\circ$) and five-channel failure of `P_AE3`.
6. Identify at least two simplifying model idealizations (e.g., exact RHP-zero cancellation, neglected $1/f$ noise corner, neglected feedback resistor thermal noise, constant small-signal $g_{m2}$ under load) and propose an orthogonal analytical check for each.
7. Separate algebraic threshold screening from PCB/IC layout verification, electromagnetic compatibility (EMC) compliance, or clinical/patient-isolation certification.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_AFE_1` and `R_AFE_2` | **Practice gradebook**: Sensor AFE design project rehearsal |
| M1 | 13 | Closed-loop bandwidth $f_{CL}$ & GBW check (Task 1) | Case studio: `analog-electronics:project-m1-bandwidth` |
| M2 | 13 | Slew rate & full-power bandwidth $f_{\text{FP}}$ check (Task 2) | Case studio: `analog-electronics:project-m2-slew` |
| M3 | 13 | Non-dominant pole $f_{p2}$ & phase margin $\text{PM}$ (Task 3) | Case studio: `analog-electronics:project-m3-stability` |
| M4 | 14 | Noise, power & joint screening (Tasks 4–5) | Case studio: `analog-electronics:project-m4-noise-power` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `analog-electronics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_AFE_1` and `R_AFE_2`)

Before analyzing `P_AE1..P_AE4`, verify your calculation pipeline on [sensor-afe-rehearsal.csv](/api/v1/courses/analog-electronics/resources/assignments/sensor-afe-rehearsal.csv) using the same five thresholds ($f_{CL} \ge 100.0\text{ kHz}$, $f_{\text{FP}} \ge 100.0\text{ kHz}$, $\text{PM} \ge 60.0^\circ$, $v_{n,\text{in,rms}} \le 10.0\text{ }\mu\text{V}$, $P_Q \le 12.0\text{ mW}$). In this rehearsal pair, `R_AFE_1` passes every check ($f_{CL} = 185.68\text{ kHz}$, $f_{\text{FP}} = 212.21\text{ kHz}$, $\text{PM} = 87.33^\circ$, $v_{n,\text{in,rms}} = 4.861\text{ }\mu\text{V}$, $P_Q = 7.92\text{ mW}$), whereas `R_AFE_2` fails all five criteria. Confirm your numbers in the scheduled **Sensor AFE design project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_AFE`

Consider a distinct fictional candidate `X_AFE` with $I_{\text{tail}} = 65.0\text{ }\mu\text{A}$, $g_{m1} = 0.380\text{ mS}$, $C_c = 30.0\text{ pF}$, $C_L = 85.0\text{ pF}$, $g_{m2} = 2.10\text{ mS}$, $R_1 = 10.0\text{ k}\Omega$, $R_f = 90.0\text{ k}\Omega$ ($G_{CL} = 10.0$), $V_{\text{out,p}} = 1.50\text{ V}$, $e_{n,\text{in}} = 9.00\text{ nV}/\sqrt{\text{Hz}}$, $I_{Q,\text{total}} = 2.50\text{ mA}$, and $V_{DD} = 3.30\text{ V}$:

1. **Closed-loop bandwidth:** $f_{CL} = \frac{0.380\times 10^{-3}}{2\pi(30.0\times 10^{-12})(10.0)} = 201.60\text{ kHz} \ge 100.0\text{ kHz}$.
2. **Slew rate and full-power bandwidth:** $\text{SR} = \frac{65.0}{30.0} = 2.167\text{ V}/\mu\text{s}$, so $f_{\text{FP}} = \frac{2.167\times 10^6}{2\pi(1.50)} = 229.89\text{ kHz} \ge 100.0\text{ kHz}$.
3. **Phase margin:** $f_{p2} = \frac{2.10\times 10^{-3}}{2\pi(85.0\times 10^{-12})} = 3.932\text{ MHz}$, giving $\text{PM} = 90^\circ - \arctan(201.60 / 3932) = 87.07^\circ \ge 60.0^\circ$.
4. **Input-referred noise and quiescent power:** $v_{n,\text{in,rms}} = 9.00\times 10^{-9}\sqrt{\frac{\pi}{2}(201.60\times 10^3)} = 5.065\text{ }\mu\text{V} \le 10.0\text{ }\mu\text{V}$, and $P_Q = 3.30 \times 2.50 = 8.25\text{ mW} \le 12.0\text{ mW}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish silicon yield, clinical patient-isolation compliance, regulatory medical-device safety, or commercial hardware release. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
