# Coupled Embedded Node Timing, Power, and Reliability Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Embedded Systems 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`embedded-systems:project-m1-rms-utilization` through `embedded-systems:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [embedded-node-rehearsal.csv](/api/v1/courses/embedded-systems/resources/assignments/embedded-node-rehearsal.csv) (`R_NODE_1`, `R_NODE_2`)
- Project candidate table: [embedded-node-candidates.csv](/api/v1/courses/embedded-systems/resources/assessment-specs/embedded-node-candidates.csv) (`P_E1`, `P_E2`, `P_E3`, `P_E4`)

## 1. Purpose and Model Equations

Designing a battery-powered real-time sensor node requires jointly satisfying five coupled algebraic engineering bounds across RTOS processor schedulability, hardware interrupt latency, I2C physical-layer bus speed, SAR ADC aperture-jitter integrity, and duty-cycled power consumption. All configurations (`R_NODE_1`, `R_NODE_2`, `P_E1..P_E4`) are strictly synthetic mathematical models evaluated using the following five equations:

1. **Rate-Monotonic 3-Task CPU Utilization:**
   $$U_{\text{rms}} = \frac{C_1}{T_1} + \frac{C_2}{T_2} + \frac{C_3}{T_3}.$$
2. **Worst-Case Interrupt Latency:**
   $$L_{\text{max}} = t_{\text{crit}} + t_{\text{stack}} + t_{\text{dma\_stall}} \quad [\mu\text{s}].$$
3. **I2C Fast-Mode ($400\text{ kHz}$) RC Rise Time:**
   $$t_r = 0.8473 \, R_p \, C_{\text{bus}} \quad [\text{ns, with }R_p\text{ in }\Omega,\; C_{\text{bus}}\text{ in pF, scaled by }10^{-3}].$$
4. **SAR ADC Aperture-Jitter SNR Ceiling:**
   $$\text{SNR}_j = -20\log_{10}\!\left(2\pi\,f_{\text{in}}\,t_j\right) \quad [\text{dB}].$$
5. **Duty-Cycled Average Current:**
   $$I_{\text{avg}} = d_{\text{act}}\,I_{\text{act}} + (1 - d_{\text{act}})\,I_{\text{sleep}}, \qquad d_{\text{act}} = \frac{t_{\text{act}}}{T_{\text{cycle}}} \quad [\text{mA}].$$

## 2. Project Screening Thresholds and Tasks (`P_E1..P_E4`)

For the four fictional project candidates `P_E1`, `P_E2`, `P_E3`, and `P_E4` in `embedded-node-candidates.csv`, verify whether each candidate satisfies all five synthetic screening thresholds:
- RMS Liu–Layland 3-task schedulability bound: $U_{\text{rms}} \le 3(2^{1/3} - 1) \approx 0.77976$
- Worst-case interrupt latency bound: $L_{\text{max}} \le 25.0\text{ }\mu\text{s}$
- I2C Fast-Mode rise-time bound: $t_r \le 300.0\text{ ns}$
- SAR ADC jitter SNR floor: $\text{SNR}_j \ge 70.0\text{ dB}$
- Average duty-cycled current bound: $I_{\text{avg}} \le 1.50\text{ mA}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute total RMS utilization $U_{\text{rms}}$ and exact Liu–Layland margin $U_{\text{LL}}(3) - U_{\text{rms}}$ for `P_E1..P_E4`.
2. Compute worst-case interrupt latency $L_{\text{max}}$ for each candidate and identify critical-section vs. DMA-stall dominance.
3. Compute I2C rise time $t_r$ in nanoseconds and SAR ADC aperture-jitter $\text{SNR}_j$ in dB for each candidate.
4. Compute duty-cycled average current $I_{\text{avg}}$ in mA and check battery budget compliance.
5. Apply all five thresholds jointly to `P_E1..P_E4`, identify every passing candidate (`P_E1` and `P_E4`), and document the single-channel I2C rise-time failure of `P_E2` ($t_r = 355.87\text{ ns} > 300.0\text{ ns}$) and five-channel failure of `P_E3`.
6. Identify at least two simplifying model idealizations (e.g., zero mutex blocking in RMS utilization, additive non-overlapping DMA stall, lumped single-pole I2C capacitance, white-only jitter without thermal ADC noise, or constant-voltage linear current averaging) and propose an orthogonal verification check for each.
7. Separate algebraic threshold screening from hardware functional-safety certification (ISO 26262, DO-178C, IEC 62304), medical regulatory approval, or commercial product qualification claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_NODE_1` and `R_NODE_2` | **Practice gradebook**: Coupled embedded node project rehearsal |
| M1 | 13 | RMS utilization & Liu–Layland margin (Task 1) | Case studio: `embedded-systems:project-m1-rms-utilization` |
| M2 | 13 | Worst-case interrupt latency & DMA stall (Task 2) | Case studio: `embedded-systems:project-m2-interrupt-latency` |
| M3 | 13 | I2C Fast-Mode rise time & ADC jitter SNR (Task 3) | Case studio: `embedded-systems:project-m3-bus-adc-integrity` |
| M4 | 14 | Duty-cycled current & joint candidate selection (Tasks 4–5) | Case studio: `embedded-systems:project-m4-power-screening` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `embedded-systems:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_NODE_1` and `R_NODE_2`)

Before analyzing `P_E1..P_E4`, verify your calculation pipeline on [embedded-node-rehearsal.csv](/api/v1/courses/embedded-systems/resources/assignments/embedded-node-rehearsal.csv) using the same five thresholds ($U_{\text{rms}} \le 0.77976$, $L_{\text{max}} \le 25.0\text{ }\mu\text{s}$, $t_r \le 300.0\text{ ns}$, $\text{SNR}_j \ge 70.0\text{ dB}$, $I_{\text{avg}} \le 1.50\text{ mA}$). In this rehearsal pair, `R_NODE_1` passes every check ($U_{\text{rms}} = 0.6400$, $L_{\text{max}} = 17.50\text{ }\mu\text{s}$, $t_r = 223.69\text{ ns}$, $\text{SNR}_j = 73.93\text{ dB}$, $I_{\text{avg}} = 1.0752\text{ mA}$), whereas `R_NODE_2` fails all five criteria ($U_{\text{rms}} = 1.0250$, $L_{\text{max}} = 28.50\text{ }\mu\text{s}$, $t_r = 419.41\text{ ns}$, $\text{SNR}_j = 64.04\text{ dB}$, $I_{\text{avg}} = 2.9800\text{ mA}$). Confirm your numbers in the scheduled **Coupled embedded node project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_NODE`

Consider a distinct fictional candidate `X_NODE` with $(C_1, T_1) = (240, 1000)\text{ }\mu\text{s}$, $(C_2, T_2) = (500, 2500)\text{ }\mu\text{s}$, $(C_3, T_3) = (960, 6000)\text{ }\mu\text{s}$, $t_{\text{crit}} = 10.5\text{ }\mu\text{s}$, $t_{\text{stack}} = 1.5\text{ }\mu\text{s}$, $t_{\text{dma\_stall}} = 4.0\text{ }\mu\text{s}$, $R_p = 2100\text{ }\Omega$, $C_{\text{bus}} = 130\text{ pF}$, $f_{\text{in}} = 4500\text{ Hz}$, $t_j = 7.0\text{ ns}$, $t_{\text{act}} = 7.5\text{ ms}$, $T_{\text{cycle}} = 200.0\text{ ms}$, $I_{\text{act}} = 24.0\text{ mA}$, and $I_{\text{sleep}} = 0.10\text{ mA}$:

1. **RMS Utilization:** $U_{\text{rms}} = 0.240 + 0.200 + 0.160 = 0.6000 \le 0.77976$.
2. **Interrupt Latency:** $L_{\text{max}} = 10.5 + 1.5 + 4.0 = 16.00\text{ }\mu\text{s} \le 25.0\text{ }\mu\text{s}$.
3. **I2C Rise Time:** $t_r = 0.8473 \times 2100 \times 130 \times 10^{-3} = 231.31\text{ ns} \le 300.0\text{ ns}$.
4. **ADC Jitter SNR:** $2\pi(4500)(7.0\times 10^{-9}) = 1.9792\times 10^{-4}$, giving $\text{SNR}_j = -20\log_{10}(1.9792\times 10^{-4}) = 74.07\text{ dB} \ge 70.0\text{ dB}$.
5. **Average Current:** $d_{\text{act}} = 7.5 / 200.0 = 0.0375$, so $I_{\text{avg}} = 0.0375(24.0) + 0.9625(0.10) = 0.9963\text{ mA} \le 1.50\text{ mA}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish functional safety compliance (ISO 26262, DO-178C, IEC 62304), EMC immunity, or clinical/medical device approval. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
