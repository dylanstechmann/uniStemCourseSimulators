# Coupled Pump–Loop Hydraulic Feasibility Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Fluid Mechanics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`fluid-mechanics:project-m1-head-flow` through `fluid-mechanics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [pump-loop-rehearsal.csv](/api/v1/courses/fluid-mechanics/resources/assignments/pump-loop-rehearsal.csv) (`R_LOOP_1`, `R_LOOP_2`)
- Project candidate table: [pump-loop-candidates.csv](/api/v1/courses/fluid-mechanics/resources/assessment-specs/pump-loop-candidates.csv) (`P_F1`, `P_F2`, `P_F3`, `P_F4`)

## 1. Purpose and Model Equations

Preliminary hydraulic loop screening requires satisfying coupled algebraic constraints across delivery flow rate, Darcy–Weisbach plus minor system head loss, impeller cavitation margin ($NPSH_A$), hydraulic shaft power, and rapid-closure Joukowsky water-hammer surge. All configurations (`R_LOOP_1`, `R_LOOP_2`, `P_F1..P_F4`, `X_LOOP`) are strictly synthetic mathematical models evaluated at fixed 20 C water constants ($\rho = 998\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$, $p_{\text{atm}} = 101{,}325\text{ Pa}$, $p_v = 2338\text{ Pa}$, $a_{\text{wave}} = 1200\text{ m/s}$):

1. **Mean pipe velocity ($V$) and required system head ($h_{\text{sys}}$):**
   $$V = \frac{4Q}{\pi D^2}, \qquad h_{\text{sys}} = \Delta z + \left(f\frac{L}{D} + \sum K_L\right)\frac{V^2}{2g} \quad [\text{m}].$$
2. **Net Positive Suction Head Available ($NPSH_A$):**
   $$NPSH_A = \frac{p_{\text{atm}} - p_v}{\rho g} - z_s - h_{L,s} = 10.111 - z_s - h_{L,s} \quad [\text{m}].$$
3. **Pump shaft input power ($P_{\text{shaft}}$):**
   $$P_{\text{shaft}} = \frac{\rho g Q H_{\text{pump}}}{1000\,\eta_{\text{pump}}} \quad [\text{kW}].$$
4. **Instantaneous Joukowsky water-hammer surge ($\Delta p_{\text{surge}}$):**
   $$\Delta p_{\text{surge}} = \frac{\rho\,a_{\text{wave}}\,V}{10^6} \quad [\text{MPa}].$$

## 2. Project Screening Thresholds and Tasks (`P_F1..P_F4`)

For the four fictional project candidates `P_F1`, `P_F2`, `P_F3`, and `P_F4` in `pump-loop-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Minimum delivery flow rate: $Q \ge 0.0200\text{ m}^3/\text{s}$
- Pumping head feasibility: $H_{\text{pump}} \ge h_{\text{sys}}$
- Suction cavitation margin: $NPSH_A \ge NPSH_R$
- Maximum shaft power bound: $P_{\text{shaft}} \le 18.0\text{ kW}$
- Maximum Joukowsky surge bound: $\Delta p_{\text{surge}} \le 3.50\text{ MPa}$

Complete the eight project tasks across Milestones M1–M5:
1. Compute mean velocity $V$ and system demand head $h_{\text{sys}}$ for every candidate (`P_F1..P_F4`).
2. Check delivery flow ($Q \ge 0.0200\text{ m}^3/\text{s}$) and head balance ($H_{\text{pump}} \ge h_{\text{sys}}$) across all candidates.
3. Compute $NPSH_A$ and compare against $NPSH_R$ to isolate cavitation violations.
4. Compute pump shaft power $P_{\text{shaft}}$ in $\text{kW}$ and verify the $18.0\text{ kW}$ limit.
5. Compute Joukowsky surge $\Delta p_{\text{surge}}$ in $\text{MPa}$ and check the $3.50\text{ MPa}$ surge limit.
6. Apply all five thresholds jointly to `P_F1..P_F4`, identify every passing candidate (`P_F1` and `P_F4`), and document the single-channel cavitation failure of `P_F2` ($NPSH_A = 2.41\text{ m} < 4.20\text{ m}$) and five-channel failure of `P_F3`.
7. Identify at least two simplifying model idealizations (e.g., constant Darcy $f$, fixed pump efficiency $\eta$, isothermal $p_v$, or instantaneous Joukowsky closure) and propose an orthogonal analytical check for each.
8. Separate algebraic threshold screening from PE hydraulic stamping, ASME/API piping code compliance, clinical hemodynamic modeling, or plant operational procedures.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_LOOP_1` and `R_LOOP_2` | **Practice gradebook**: Coupled pump-loop project rehearsal |
| M1 | 13 | Flow velocity, system head & delivery checks (Tasks 1–2) | Case studio: `fluid-mechanics:project-m1-head-flow` |
| M2 | 13 | Suction cavitation $NPSH_A$ checks (Task 3) | Case studio: `fluid-mechanics:project-m2-cavitation` |
| M3 | 13 | Hydraulic shaft power budget (Task 4) | Case studio: `fluid-mechanics:project-m3-power` |
| M4 | 14 | Joukowsky surge & joint candidate screening (Tasks 5–6) | Case studio: `fluid-mechanics:project-m4-surge-screening` |
| M5 | 14 | Idealizations, orthogonal checks & scope limits (Tasks 7–8) | Case studio: `fluid-mechanics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_LOOP_1` and `R_LOOP_2`)

Before analyzing `P_F1..P_F4`, verify your calculation workflow on [pump-loop-rehearsal.csv](/api/v1/courses/fluid-mechanics/resources/assignments/pump-loop-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_LOOP_1` passes every check ($h_{\text{sys}} = 16.28\text{ m} \le 28.0\text{ m}$, $NPSH_A = 6.51\text{ m} \ge 4.00\text{ m}$, $P_{\text{shaft}} = 8.79\text{ kW} \le 18.0\text{ kW}$, $\Delta p_{\text{surge}} = 2.647\text{ MPa} \le 3.50\text{ MPa}$), whereas `R_LOOP_2` fails head ($h_{\text{sys}} = 61.94\text{ m} > 45.0\text{ m}$), cavitation ($NPSH_A = 0.81\text{ m} < 4.20\text{ m}$), power ($P_{\text{shaft}} = 19.38\text{ kW} > 18.0\text{ kW}$), and surge ($\Delta p_{\text{surge}} = 5.242\text{ MPa} > 3.50\text{ MPa}$).

## 5. Worked Example: Separate Synthetic Candidate `X_LOOP`

Consider a distinct fictional candidate `X_LOOP` with $D = 0.120\text{ m}$, $L = 75.0\text{ m}$, $f = 0.020$, $\sum K_L = 2.80$, $\Delta z = 13.0\text{ m}$, $H_{\text{pump}} = 27.0\text{ m}$, $Q = 0.0240\text{ m}^3/\text{s}$ ($\ge 0.0200$), $\eta = 0.79$, $h_{L,s} = 1.30\text{ m}$, $z_s = 2.00\text{ m}$, and $NPSH_R = 3.80\text{ m}$:

1. **Velocity and head check:** $V = \frac{4(0.0240)}{\pi(0.120)^2} = 2.122\text{ m/s}$, so $h_{\text{sys}} = 13.0 + (0.020 \times 625 + 2.80)\frac{2.122^2}{2(9.81)} = 16.51\text{ m} \le 27.0\text{ m}$.
2. **Cavitation check:** $NPSH_A = 10.111 - 2.00 - 1.30 = 6.81\text{ m} \ge 3.80\text{ m}$.
3. **Shaft power and Joukowsky surge:** $P_{\text{shaft}} = \frac{998 \times 9.81 \times 0.0240 \times 27.0}{0.79 \times 1000} = 8.03\text{ kW} \le 18.0\text{ kW}$, and $\Delta p_{\text{surge}} = \frac{998 \times 1200 \times 2.122}{10^6} = 2.541\text{ MPa} \le 3.50\text{ MPa}$.

## 6. Limitations and Provenance

All candidates, thresholds, and fluid constants are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish ASME/API piping-code compliance, PE engineering licensure, transient water-hammer protection, or clinical fluid-infusion guidance. Original guide and synthetic CSVs: CC BY 4.0, AI-assisted authoring.
