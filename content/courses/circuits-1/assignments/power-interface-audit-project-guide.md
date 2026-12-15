# Coupled Power-Interface Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Electrical Circuits I 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`circuits-1:project-m1-thevenin` through `circuits-1:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [power-interface-rehearsal.csv](/api/v1/courses/circuits-1/resources/assignments/power-interface-rehearsal.csv) (`R_CKT_1`, `R_CKT_2`)
- Project candidate table: [power-interface-candidates.csv](/api/v1/courses/circuits-1/resources/assessment-specs/power-interface-candidates.csv) (`P_E1`, `P_E2`, `P_E3`, `P_E4`)

## 1. Purpose and Governing Equations

Preliminary circuit-interface scoping requires satisfying coupled algebraic requirements across DC Thévenin voltage regulation, DC source-interface thermal dissipation, first-order $RC$ $1\%$ settling time, second-order series-$RLC$ damping margin, and sinusoidal AC steady-state power factor. All configurations (`R_CKT_1`, `R_CKT_2`, `P_E1..P_E4`) are strictly synthetic mathematical models evaluated at angular drive frequency $\omega_{\text{ac}} = 2000\text{ rad/s}$ using the following five equations:

1. **DC loaded terminal voltage:**
   $$V_L = V_{\text{th}}\,\frac{R_L}{R_{\text{th}} + R_L} \quad [\text{V}].$$
2. **DC internal Thévenin dissipation:**
   $$P_{\text{loss,dc}} = \left(\frac{V_{\text{th}}}{R_{\text{th}} + R_L}\right)^2 R_{\text{th}} \quad [\text{W}].$$
3. **First-order $RC$ $1\%$ settling time ($R_{\text{eq}}$ in $\Omega$, $C$ in $\\mu\text{F}$):**
   $$t_{\text{settle}} = R_{\text{eq}}\,C_{\\mu\text{F}}\,\ln(100) \times 10^{-3} \quad [\text{ms}].$$
4. **Second-order series-$RLC$ damping ratio ($C$ in $\\mu\text{F}$, $L$ in $\text{mH}$):**
   $$\zeta = \frac{R_{\text{eq}}}{2}\sqrt{\frac{C_{\\mu\text{F}} \times 10^{-6}}{L_{\text{mH}} \times 10^{-3}}}.$$
5. **AC steady-state power factor at $\omega_{\text{ac}}$:**
   $$X = \omega_{\text{ac}}(L_{\text{mH}} \times 10^{-3}) - \frac{1}{\omega_{\text{ac}}(C_{\\mu\text{F}} \times 10^{-6})}, \qquad \text{pf} = \frac{R_{\text{eq}}}{\sqrt{R_{\text{eq}}^2 + X^2}}.$$

## 2. Project Screening Thresholds and Tasks (`P_E1..P_E4`)

For the four fictional candidates `P_E1`, `P_E2`, `P_E3`, and `P_E4` in `power-interface-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- DC loaded voltage regulation: $V_L \ge 10.0\text{ V}$
- DC source thermal loss bound: $P_{\text{loss,dc}} \le 1.20\text{ W}$
- First-order $1\%$ settling bound: $t_{\text{settle}} \le 15.0\text{ ms}$
- Second-order damping margin: $\zeta \ge 0.700$
- AC steady-state power factor bound: $\text{pf} \ge 0.850$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $V_L$ and $P_{\text{loss,dc}}$ for all four candidates (`P_E1..P_E4`) and check against $V_L \ge 10.0\text{ V}$ and $P_{\text{loss,dc}} \le 1.20\text{ W}$.
2. Compute $1\%$ settling time $t_{\text{settle}}$ in ms for each candidate and check against $t_{\text{settle}} \le 15.0\text{ ms}$.
3. Compute series-$RLC$ damping ratio $\zeta$ and natural frequency $\omega_0 = 1/\sqrt{LC}$ for each candidate and verify $\zeta \ge 0.700$.
4. Compute net reactance $X$ and AC power factor $\text{pf}$ at $\omega_{\text{ac}} = 2000\text{ rad/s}$ for each candidate.
5. Apply all five thresholds jointly to `P_E1..P_E4`, identify every passing candidate (`P_E1` and `P_E4`), and document the single-channel AC power-factor failure of `P_E2` ($\text{pf} = 0.4138 < 0.850$) and five-channel failure of `P_E3`.
6. Identify at least two simplifying model idealizations (e.g., lossless ideal buffer decoupling DC load from $R_{\text{eq}}$, lumped linear inductor with zero core saturation, zero ESR, single-frequency steady state) and propose an orthogonal analytical check for each.
7. Separate algebraic threshold screening from hardware prototyping, UL/IEC safety compliance, PCB thermal verification, or mains wiring authorization.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_CKT_1` and `R_CKT_2` | **Practice gradebook**: Coupled power-interface project rehearsal |
| M1 | 13 | DC Thévenin loading & internal dissipation (Task 1) | Case studio: `circuits-1:project-m1-thevenin` |
| M2 | 13 | First-order $RC$ $1\%$ settling margin (Task 2) | Case studio: `circuits-1:project-m2-settling` |
| M3 | 13 | Second-order series-$RLC$ damping & natural frequency (Task 3) | Case studio: `circuits-1:project-m3-damping` |
| M4 | 14 | AC power factor & multi-constraint candidate selection (Tasks 4–5) | Case studio: `circuits-1:project-m4-power-factor` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `circuits-1:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_CKT_1` and `R_CKT_2`)

Before analyzing `P_E1..P_E4`, verify your calculation pipeline on [power-interface-rehearsal.csv](/api/v1/courses/circuits-1/resources/assignments/power-interface-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_CKT_1` passes every check ($V_L = 12.00\text{ V}$, $P_{\text{loss,dc}} = 0.450\text{ W}$, $t_{\text{settle}} = 11.05\text{ ms}$, $\zeta = 1.732$, $\text{pf} = 0.9821$), whereas `R_CKT_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled power-interface project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_CKT`

Consider a distinct fictional candidate `X_CKT` with $V_{\text{th}} = 15.0\text{ V}$, $R_{\text{th}} = 18.0\ \Omega$, $R_L = 72.0\ \Omega$, $R_{\text{eq}} = 54.0\ \Omega$, $C = 45.0\ \\mu\text{F}$, $L = 10.0\text{ mH}$, and $\omega_{\text{ac}} = 2000\text{ rad/s}$:

1. **DC loading & internal loss:** $V_L = 15.0\,\frac{72.0}{18.0 + 72.0} = 12.00\text{ V} \ge 10.0\text{ V}$, and $P_{\text{loss,dc}} = (15.0 / 90.0)^2 (18.0) = 0.500\text{ W} \le 1.20\text{ W}$.
2. **Settling & damping:** $t_{\text{settle}} = 54.0 \times 45.0 \times 10^{-3} \times \ln(100) = 11.19\text{ ms} \le 15.0\text{ ms}$, and $\zeta = 27.0\sqrt{45.0\times 10^{-6} / 0.0100} = 1.811 \ge 0.700$.
3. **AC power factor:** $X = 2000(0.0100) - 1/(2000 \times 45.0\times 10^{-6}) = 20.0 - 11.111 = +8.889\ \Omega$, giving $\text{pf} = 54.0 / \sqrt{54.0^2 + 8.889^2} = 0.9867 \ge 0.850$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish hardware manufacturability, UL/IEC safety compliance, PCB thermal stability, or mains wiring authorization. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
