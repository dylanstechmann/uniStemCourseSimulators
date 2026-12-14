# Microgrid & Facility Energy-Budget Reconciliation Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Electrical Power, Microgrids & Facility Energy Systems 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`power-systems-lab-energy:project-m1-feeder` through `power-systems-lab-energy:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [microgrid-budget-rehearsal.csv](/api/v1/courses/power-systems-lab-energy/resources/assignments/microgrid-budget-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [microgrid-budget-candidates.csv](/api/v1/courses/power-systems-lab-energy/resources/assessment-specs/microgrid-budget-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Governing Equations

Evaluating a facility microgrid architecture requires checking coupled constraints across feeder voltage regulation, power-electronic conversion efficiency, $N-1$ outage autonomy, short-circuit breaker interrupting margin, and coupled CHP thermal recovery. All candidate rows (`R_ALPHA`, `R_BETA`, `P_A..P_D`) are strictly synthetic mathematical models governed by five equations:

1. **Linearized three-phase feeder voltage drop (%):**
   $$\Delta V_{\text{pct}} = \frac{(P_{\text{load}}/1000)\,R_{\text{feeder}} + (Q_{\text{load}}/1000)\,X_{\text{feeder}}}{V_{\text{LL}}^2} \times 100\%.$$
2. **Inverter stage conversion efficiency (%):**
   $$\eta_{\text{inv}} = \frac{P_{\text{ac,inv}}}{P_{\text{dc}}} \times 100\%.$$
3. **$N-1$ islanded critical-load autonomy (h):**
   $$t_{\text{aut}} = \frac{E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}} \cdot (\eta_{\text{inv}}/100)}{P_{\text{crit}}}.$$
4. **Three-phase fault-to-breaker interrupting ratio:**
   $$I_{\text{sc}} = \frac{S_{\text{base}}}{\sqrt{3}\, V_{\text{LL}}\, X_{\text{th,pu}}} \quad [\text{kA}], \qquad \rho_{\text{brk}} = \frac{I_{\text{sc}}}{I_{\text{brk}}}.$$
5. **Facility CHP Energy Utilization Factor:**
   $$\eta_{\text{EUF}} = \frac{W_e + Q_h}{Q_{\text{fuel}}}.$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four fictional project candidates `P_A`, `P_B`, `P_C`, and `P_D` in `microgrid-budget-candidates.csv`, evaluate whether each candidate satisfies all five synthetic adequacy thresholds:
- Feeder voltage drop: $\Delta V_{\text{pct}} \le 3.00\%$
- Inverter conversion efficiency: $\eta_{\text{inv}} \ge 93.0\%$
- Critical-load outage autonomy: $t_{\text{aut}} \ge 24.0\text{ h}$
- Breaker interrupting ratio: $\rho_{\text{brk}} \le 0.80$
- CHP Energy Utilization Factor: $\eta_{\text{EUF}} \ge 0.72$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\Delta V_{\text{pct}}$ for `P_A..P_D` and verify whether reactive load $Q_{\text{load}}$ or feeder reactance $X$ drives voltage sag.
2. Compute $\eta_{\text{inv}}$ for `P_A..P_D` and explain how inverter losses propagate into usable battery autonomy.
3. Compute $E_{\text{usable}}$ and $t_{\text{aut}}$ for `P_A..P_D` under their stipulated critical loads.
4. Compute symmetrical fault current $I_{\text{sc}}$, breaker ratio $\rho_{\text{brk}}$, and CHP $\eta_{\text{EUF}}$ for `P_A..P_D`.
5. Apply all five thresholds jointly to `P_A..P_D`, identify every passing candidate (`P_A` and `P_D`), and report the single binding failure for `P_B` (`t_aut = 21.62 h < 24.0 h`) plus all five failures for `P_C`.
6. Identify at least two idealizing assumptions across the five equations (e.g., linearized $\Delta V$, constant inverter efficiency, inverter fault-current ceiling vs Thévenin voltage-behind-reactance) and propose orthogonal physical checks without writing commissioning SOPs.
7. Separate synthetic algebraic feasibility from electrical licensing, utility interconnection approval, NEC/IEEE compliance, or commercial tariff claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Microgrid energy-budget project rehearsal |
| M1 | 13 | Feeder voltage drop & reactive coupling (Task 1) | Case studio: `power-systems-lab-energy:project-m1-feeder` |
| M2 | 13 | Inverter efficiency & loss propagation (Task 2) | Case studio: `power-systems-lab-energy:project-m2-conversion` |
| M3 | 13 | Outage autonomy & storage derating (Task 3) | Case studio: `power-systems-lab-energy:project-m3-autonomy` |
| M4 | 14 | Fault ratio, CHP EUF & candidate decision (Tasks 4–5) | Case studio: `power-systems-lab-energy:project-m4-protection-chp` |
| M5 | 14 | Model assumptions, identifiability & scope limits (Tasks 6–7) | Case studio: `power-systems-lab-energy:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `P_A..P_D`, test your spreadsheet or hand calculations on the separate rehearsal table [microgrid-budget-rehearsal.csv](/api/v1/courses/power-systems-lab-energy/resources/assignments/microgrid-budget-rehearsal.csv) using stricter rehearsal thresholds: $\Delta V_{\text{pct}} \le 2.50\%$, $\eta_{\text{inv}} \ge 94.0\%$, $t_{\text{aut}} \ge 24.0\text{ h}$, $\rho_{\text{brk}} \le 0.75$, and $\eta_{\text{EUF}} \ge 0.75$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($\Delta V_{\text{pct}} = 1.647\%$, $\eta_{\text{inv}} = 95.24\%$, $t_{\text{aut}} = 29.26\text{ h}$, $\rho_{\text{brk}} = 0.578$, $\eta_{\text{EUF}} = 0.800$), whereas `R_BETA` fails every threshold. Verify your exact numbers using the scheduled **Microgrid energy-budget project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with $V_{\text{LL}} = 4.16\text{ kV}$, $P_{\text{load}} = 500.0\text{ kW}$, $Q_{\text{load}} = 200.0\text{ kvar}$, $R = 0.40\ \Omega$, $X = 0.60\ \Omega$, $P_{\text{dc}} = 525.0\text{ kW}$, $P_{\text{ac,inv}} = 500.0\text{ kW}$, $E_{\text{nom}} = 1800\text{ kWh}$, $\text{DoD}_{\max} = 0.80$, $\eta_{\text{dis}} = 0.96$, $P_{\text{crit}} = 45.0\text{ kW}$, $S_{\text{base}} = 5.0\text{ MVA}$, $X_{\text{th}} = 0.10\text{ pu}$, $I_{\text{brk}} = 10.0\text{ kA}$, $W_e = 250.0\text{ kW}$, $Q_h = 310.0\text{ kW}$, and $Q_{\text{fuel}} = 700.0\text{ kW}$:

1. **Voltage drop:** $\Delta V_{\text{pct}} = \frac{0.500(0.40) + 0.200(0.60)}{4.16^2}\times 100\% = 1.849\%$.
2. **Inverter efficiency:** $\eta_{\text{inv}} = 500.0/525.0 \times 100\% = 95.24\%$.
3. **Outage autonomy:** $t_{\text{aut}} = \frac{1800 \times 0.80 \times 0.96 \times 0.9524}{45.0} = 29.26\text{ h}$.
4. **Breaker fault ratio and CHP EUF:** $I_{\text{sc}} = \frac{5.0}{\sqrt{3}\times 4.16 \times 0.10} = 6.939\text{ kA}$, $\rho_{\text{brk}} = 0.6939$, and $\eta_{\text{EUF}} = (250 + 310)/700 = 0.800$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five algebraic inequalities does not confer PE-stamped design approval, utility interconnection clearance, UL/IEEE compliance, or commercial viability. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
