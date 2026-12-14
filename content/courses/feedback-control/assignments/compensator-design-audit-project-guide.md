# Multi-Constraint Compensator Design Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Feedback Control Systems 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`feedback-control:project-m1-plant-margins` through `feedback-control:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [compensator-audit-rehearsal.csv](/api/v1/courses/feedback-control/resources/assignments/compensator-audit-rehearsal.csv) (`R_CTRL_1`, `R_CTRL_2`)
- Project candidate table: [compensator-audit-candidates.csv](/api/v1/courses/feedback-control/resources/assessment-specs/compensator-audit-candidates.csv) (`P_C1`, `P_C2`, `P_C3`, `P_C4`)

## 1. Purpose and Model Equations

Compensator screening balances transient speed, damping, steady-state ramp tracking, delay-and-hold phase margin, and peak initial actuator effort simultaneously. Consider a synthetic first-order plant $G_p(s) = \frac{K_p}{s + a_p}$ under unity-feedback PI control $G_c(s) = K_P + \frac{K_I}{s}$ with unit-step reference ($r_0 = 1.0$), open-loop crossover frequency $\omega_{gc}$, delay-free phase margin $\text{PM}_0$, pure transport delay $\tau_d$, and Zero-Order Hold sample period $T_{\text{samp}}$. Every candidate (`R_CTRL_1`, `R_CTRL_2`, `P_C1..P_C4`) is evaluated with the following five closed-form equations:

1. **Closed-loop damping ratio ($\zeta$):**
   $$\omega_n = \sqrt{K_p K_I}, \qquad \zeta = \frac{a_p + K_p K_P}{2\sqrt{K_p K_I}}.$$
2. **Underdamped 2% settling time ($T_s$):**
   $$T_s = \frac{4}{\zeta\,\omega_n} = \frac{8}{a_p + K_p K_P} \quad [\text{s}].$$
3. **Unit-ramp steady-state tracking error ($e_{ss,\text{ramp}}$):**
   $$K_v = \frac{K_p K_I}{a_p}, \qquad e_{ss,\text{ramp}} = \frac{1}{K_v} = \frac{a_p}{K_p K_I} \quad [\text{s}].$$
4. **Delay- and hold-adjusted effective phase margin ($\text{PM}_{\text{eff}}$):**
   $$\text{PM}_{\text{eff}} = \text{PM}_0 - \frac{180}{\pi}\,\omega_{gc}\!\left(\tau_d + \frac{T_{\text{samp}}}{2}\right) \quad [\text{deg}].$$
5. **Peak initial unit-step control effort ($u_0$, proportional kick before integral ramp):**
   $$u_0 = K_P\,r_0 = K_P.$$

## 2. Project Screening Thresholds and Tasks (`P_C1..P_C4`)

For the four fictional compensator candidates `P_C1`, `P_C2`, `P_C3`, and `P_C4` in `compensator-audit-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Underdamped stability margin: $\zeta \ge 0.550$
- Settling speed bound: $T_s \le 2.00\text{ s}$
- Ramp tracking bound: $e_{ss,\text{ramp}} \le 0.080\text{ s}$
- Effective phase margin bound: $\text{PM}_{\text{eff}} \ge 40.0^\circ$
- Actuator step effort bound: $u_0 \le 6.00$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\omega_n$, $\zeta$, and 2% settling time $T_s$ for all four candidates (`P_C1..P_C4`) and verify $\zeta \ge 0.550$ and $T_s \le 2.00\text{ s}$.
2. Compute velocity error constant $K_v$ and unit-ramp steady-state error $e_{ss,\text{ramp}}$ for `P_C1..P_C4` and verify $e_{ss,\text{ramp}} \le 0.080\text{ s}$.
3. Compute effective phase margin $\text{PM}_{\text{eff}}$ including both $\tau_d$ and the half-sample ZOH lag $T_{\text{samp}}/2$, and evaluate peak initial control effort $u_0 = K_P$.
4. Apply all five thresholds jointly to `P_C1..P_C4`, identify every passing candidate (`P_C1` and `P_C4`), and document the single-channel phase-margin failure of `P_C2` ($\text{PM}_{\text{eff}} = 32.79^\circ < 40.0^\circ$) and multi-channel failure of `P_C3`.
5. Explain the structural trade-offs linking $K_P$, $K_I$, $\omega_{gc}$, and actuator saturation across the five inequalities.
6. Identify at least two simplifying model idealizations (e.g., ignoring the closed-loop PI zero at $-K_I/K_P$ in the 2% settling-time estimate, neglecting plant high-frequency poles in $\text{PM}_0$, using the half-sample hold phase approximation $T_{\text{samp}}/2$, or assuming linear actuator response) and propose an orthogonal analytical check for each.
7. Separate algebraic screening from physical hardware commissioning, PLC/safety-interlock certification, aerospace flight qualification, or clinical dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_CTRL_1` and `R_CTRL_2` | **Practice gradebook**: Multi-constraint compensator audit project rehearsal |
| M1 | 13 | Damping ratio $\zeta$ & settling time $T_s$ (Task 1) | Case studio: `feedback-control:project-m1-plant-margins` |
| M2 | 13 | Velocity constant $K_v$ & ramp error (Task 2) | Case studio: `feedback-control:project-m2-steady-state-error` |
| M3 | 13 | Delay/ZOH phase margin & effort $u_0$ (Task 3) | Case studio: `feedback-control:project-m3-delay-sensitivity` |
| M4 | 14 | Joint 5-threshold candidate selection (Tasks 4–5) | Case studio: `feedback-control:project-m4-digital-screening` |
| M5 | 14 | Model idealizations & scope boundaries (Tasks 6–7) | Case studio: `feedback-control:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_CTRL_1` and `R_CTRL_2`)

Before analyzing `P_C1..P_C4`, verify your calculation pipeline on [compensator-audit-rehearsal.csv](/api/v1/courses/feedback-control/resources/assignments/compensator-audit-rehearsal.csv) using the exact same five thresholds. In this rehearsal pair, `R_CTRL_1` clears every check ($\zeta = 0.8675$, $T_s = 0.9412\text{ s}$, $e_{ss,\text{ramp}} = 0.06250\text{ s}$, $\text{PM}_{\text{eff}} = 48.25^\circ$, $u_0 = 3.50$), whereas `R_CTRL_2` fails all five criteria ($\zeta = 0.4882$, $T_s = 2.0645\text{ s}$, $e_{ss,\text{ramp}} = 0.10159\text{ s}$, $\text{PM}_{\text{eff}} = 17.62^\circ$, $u_0 = 6.50$). Confirm your numbers in the scheduled **Multi-constraint compensator audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_CTRL`

Consider a distinct fictional candidate `X_CTRL` with $K_p = 2.00$, $a_p = 1.20\text{ rad/s}$, $K_P = 3.20$, $K_I = 10.5$, $\omega_{gc} = 5.50\text{ rad/s}$, $\text{PM}_0 = 64.0^\circ$, $\tau_d = 0.035\text{ s}$, and $T_{\text{samp}} = 0.020\text{ s}$:

1. **Damping and settling time:** $\omega_n = \sqrt{2.00 \times 10.5} = 4.5826\text{ rad/s}$, $\zeta = \frac{1.20 + 6.40}{2 \times 4.5826} = 0.8292 \ge 0.550$, and $T_s = \frac{8}{7.60} = 1.0526\text{ s} \le 2.00\text{ s}$.
2. **Ramp error:** $K_v = \frac{21.0}{1.20} = 17.50\text{ s}^{-1}$, so $e_{ss,\text{ramp}} = 0.05714\text{ s} \le 0.080\text{ s}$.
3. **Effective phase margin and effort:** $\tau_{\text{eff}} = 0.035 + 0.010 = 0.045\text{ s}$, giving $\text{PM}_{\text{eff}} = 64.0 - \frac{180}{\pi}(5.50)(0.045) = 49.82^\circ \ge 40.0^\circ$, and $u_0 = 3.20 \le 6.00$. Candidate `X_CTRL` passes all five synthetic checks.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish physical hardware stability, sensor-noise survival, PLC safety-interlock compliance, or clinical dosing safety. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
