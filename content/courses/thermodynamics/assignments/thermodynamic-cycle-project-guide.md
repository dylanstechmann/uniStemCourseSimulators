# Integrative Thermodynamic Cycle Screening & Exergy Design Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Engineering Thermodynamics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`thermodynamics:project-m1-states` through `thermodynamics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [cycle-design-rehearsal.csv](/api/v1/courses/thermodynamics/resources/assignments/cycle-design-rehearsal.csv) (`R_CYCLE_1`, `R_CYCLE_2`)
- Project candidate table: [cycle-design-candidates.csv](/api/v1/courses/thermodynamics/resources/assessment-specs/cycle-design-candidates.csv) (`P_CYCLE_A`, `P_CYCLE_B`, `P_CYCLE_C`, `P_CYCLE_D`)

## 1. Purpose and Cold-Air-Standard Regenerative Brayton Equations

Screening a synthetic gas-turbine cycle requires satisfying simultaneous First-Law work, back-work ratio, thermal efficiency, exhaust temperature, and Second-Law turbomachinery exergy-destruction constraints. All candidates (`R_CYCLE_1`, `R_CYCLE_2`, `P_CYCLE_A..P_CYCLE_D`) are strictly fictional cold-air-standard models with constant $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$ ($\frac{k-1}{k} = \frac{2}{7} \approx 0.285714$), and dead state $T_0 = 298.0\text{ K}$:

1. **Actual compressor and turbine exit temperatures:**
   $$T_{2s} = T_1 r_p^{(k-1)/k}, \qquad T_{2a} = T_1 + \frac{T_{2s} - T_1}{\eta_C},$$
   $$T_{4s} = T_3 r_p^{-(k-1)/k}, \qquad T_{4a} = T_3 - \eta_T (T_3 - T_{4s}).$$
2. **Net specific work and back-work ratio:**
   $$w_c = c_p (T_{2a} - T_1), \qquad w_t = c_p (T_3 - T_{4a}), \qquad w_{\text{net}} = w_t - w_c \quad [\text{kJ/kg}], \qquad \text{BWR} = \frac{w_c}{w_t}.$$
3. **Regenerator preheat temperature and thermal efficiency (valid when $T_{4a} > T_{2a}$):**
   $$T_5 = T_{2a} + \epsilon_{\text{reg}}(T_{4a} - T_{2a}), \qquad q_{\text{in}} = c_p(T_3 - T_5), \qquad \eta_{\text{th}} = \frac{w_{\text{net}}}{q_{\text{in}}}.$$
4. **Combined compressor + turbine exergy destruction (Gouy–Stodola):**
   Since both machines are adiabatic and ideal-gas isentropic pressure terms satisfy $c_p \ln(T_{2s}/T_1) = R_{\text{spec}}\ln r_p$, total turbomachinery entropy generation and exergy destruction per kilogram are:
   $$s_{\text{gen,tm}} = c_p \left[\ln\!\left(\frac{T_{2a}}{T_{2s}}\right) + \ln\!\left(\frac{T_{4a}}{T_{4s}}\right)\right], \qquad x_{\text{dest,tm}} = T_0 s_{\text{gen,tm}} \quad [\text{kJ/kg}].$$

## 2. Project Screening Thresholds and Tasks (`P_CYCLE_A..P_CYCLE_D`)

For the four fictional project candidates in `cycle-design-candidates.csv`, evaluate whether each candidate satisfies all five synthetic design thresholds:
- Net specific work: $w_{\text{net}} \ge 240.0\text{ kJ/kg}$
- Back-work ratio: $\text{BWR} \le 0.550$
- Regenerative thermal efficiency: $\eta_{\text{th}} \ge 0.440$
- Turbine exhaust temperature ceiling: $T_{4a} \le 900.0\text{ K}$
- Turbomachinery exergy destruction: $x_{\text{dest,tm}} \le 45.0\text{ kJ/kg}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $T_{2s}, T_{2a}, T_{4s}, T_{4a}$ for `P_CYCLE_A..P_CYCLE_D` and verify $T_{4a} > T_{2a}$ so regeneration heats rather than cools the compressed stream.
2. Compute $w_c$, $w_t$, $w_{\text{net}}$, and $\text{BWR}$ for every candidate.
3. Compute $T_5$, $q_{\text{in}}$, and $\eta_{\text{th}}$ for every candidate, noting how regenerator effectiveness shifts $\eta_{\text{th}}$ without changing $w_{\text{net}}$.
4. Compute $s_{\text{gen,tm}}$ and $x_{\text{dest,tm}}$ for every candidate, apply all five thresholds jointly, identify every passing candidate (`P_CYCLE_A` and `P_CYCLE_D`), name the single binding failure of `P_CYCLE_B` ($\eta_{\text{th}} = 0.4123 < 0.440$), and list every failing metric of `P_CYCLE_C`.
5. Identify at least two idealizing assumptions (constant $c_p$, zero combustor/regenerator pressure drop, zero turbine-cooling bleed, adiabatic casings) and propose non-operational sensitivity checks.
6. Distinguish 0D cycle screening from physical turbomachinery manufacturing, combustor firing, or plant commissioning.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate `R_CYCLE_1` and `R_CYCLE_2` | **Practice gradebook**: Integrative thermodynamic cycle project rehearsal |
| M1 | 13 | State temperatures $T_{2a}, T_{4a}$ & regen validity (Task 1) | Case studio: `thermodynamics:project-m1-states` |
| M2 | 13 | Work balance, $w_{\text{net}}$, and BWR (Task 2) | Case studio: `thermodynamics:project-m2-work-bwr` |
| M3 | 13 | Regeneration, $q_{\text{in}}$, and $\eta_{\text{th}}$ (Task 3) | Case studio: `thermodynamics:project-m3-efficiency` |
| M4 | 14 | Exergy destruction $x_{\text{dest,tm}}$ & joint pass/fail decision (Task 4) | Case studio: `thermodynamics:project-m4-exergy-decision` |
| M5 | 14 | Cold-air-standard limits & non-operational boundaries (Tasks 5–6) | Case studio: `thermodynamics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_CYCLE_1` and `R_CYCLE_2`)

Before scoring `P_CYCLE_A..P_CYCLE_D`, verify your workflow on [cycle-design-rehearsal.csv](/api/v1/courses/thermodynamics/resources/assignments/cycle-design-rehearsal.csv) using rehearsal thresholds: $w_{\text{net}} \ge 220.0\text{ kJ/kg}$, $\text{BWR} \le 0.550$, $\eta_{\text{th}} \ge 0.400$, $T_{4a} \le 900.0\text{ K}$, and $x_{\text{dest,tm}} \le 50.0\text{ kJ/kg}$. In this rehearsal pair, `R_CYCLE_1` passes all five criteria ($w_{\text{net}} = 262.51\text{ kJ/kg}$, $\text{BWR} = 0.5201$, $\eta_{\text{th}} = 0.4436$, $T_{4a} = 805.73\text{ K}$, $x_{\text{dest,tm}} = 44.45\text{ kJ/kg}$), whereas `R_CYCLE_2` fails every threshold. Check your exact numbers in the scheduled **Integrative thermodynamic cycle project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_CYCLE`

Consider a distinct fictional candidate `X_CYCLE` with $T_1 = 300.0\text{ K}$, $T_3 = 1350.0\text{ K}$, $r_p = 8.00$, $\eta_C = 0.850$, $\eta_T = 0.880$, $\epsilon_{\text{reg}} = 0.780$, and $T_0 = 298.0\text{ K}$:
1. **Temperatures:** $T_{2s} = 300.0(8.0)^{2/7} = 543.43\text{ K}$, $T_{2a} = 586.39\text{ K}$; $T_{4s} = 1350.0(8.0)^{-2/7} = 745.26\text{ K}$, $T_{4a} = 817.83\text{ K}$.
2. **Work and BWR:** $w_c = 1.005(286.39) = 287.82\text{ kJ/kg}$, $w_t = 1.005(532.17) = 534.83\text{ kJ/kg}$, $w_{\text{net}} = 247.01\text{ kJ/kg}$, $\text{BWR} = 0.5382$.
3. **Regeneration and efficiency:** $T_5 = 586.39 + 0.780(817.83 - 586.39) = 766.91\text{ K}$, $q_{\text{in}} = 1.005(1350.0 - 766.91) = 586.01\text{ kJ/kg}$, $\eta_{\text{th}} = 0.4215$.
4. **Exergy destruction:** $s_{\text{gen,tm}} = 1.005[\ln(586.39/543.43) + \ln(817.83/745.26)] = 0.16984\text{ kJ/(kg}\cdot\text{K)}$, so $x_{\text{dest,tm}} = 298.0(0.16984) = 50.61\text{ kJ/kg}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five algebraic inequalities does not qualify turbomachinery blades, combustion hardware, or plant operations, and this guide supplies no engine tuning or operating instructions. Original guide and CSVs: CC BY 4.0, AI-assisted authoring.
