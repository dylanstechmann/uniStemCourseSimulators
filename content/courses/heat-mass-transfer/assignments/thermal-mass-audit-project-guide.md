# Coupled Thermal–Diffusive Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Heat and Mass Transfer 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`heat-mass-transfer:project-m1-biot` through `heat-mass-transfer:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [thermal-mass-rehearsal.csv](/api/v1/courses/heat-mass-transfer/resources/assignments/thermal-mass-rehearsal.csv) (`R_HM_1`, `R_HM_2`)
- Project candidate table: [thermal-mass-candidates.csv](/api/v1/courses/heat-mass-transfer/resources/assessment-specs/thermal-mass-candidates.csv) (`P_H1`, `P_H2`, `P_H3`, `P_H4`)

## 1. Purpose and Model Equations

Integrated thermal–diffusive assemblies must simultaneously satisfy transient isothermality, steady wall temperature bounds, counterflow heat-recovery duty, bounded diffusive species loss, and high fin-array efficiency. All configurations (`R_HM_1`, `R_HM_2`, `P_H1..P_H4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($T_\infty = 300.0\text{ K}$, $T_{h,\text{in}} = 420.0\text{ K}$, $T_{c,\text{in}} = 300.0\text{ K}$, $\rho c_p = 1200.0\text{ J}/(\text{m}^3\cdot\text{K})$, $Le = 1.15$, and $\Delta c_A = 0.0400\text{ mol/m}^3$):

1. **Lumped-capacitance Biot number:**
   $$Bi = \frac{h\,L_c}{k_s}.$$
2. **Steady 1D wall + convective junction temperature:**
   $$T_{\text{wall}} = T_\infty + q''_{\text{wall}}\left(\frac{L_w}{k_w} + \frac{1}{h}\right) \quad [\text{K}].$$
3. **Counterflow heat-exchanger duty ($\text{NTU} = UA / C_{\min}$, $C_r = C_{\min}/C_{\max}$):**
   $$\varepsilon = \frac{1 - \exp[-\text{NTU}(1 - C_r)]}{1 - C_r\exp[-\text{NTU}(1 - C_r)]}, \qquad \dot{Q} = \varepsilon\,C_{\min}\,(T_{h,\text{in}} - T_{c,\text{in}}) \quad [\text{W}].$$
4. **Chilton–Colburn diffusive species loss flux:**
   $$N''_A = \frac{h}{\rho c_p\,Le^{2/3}}\,\Delta c_A \quad [\text{mol}/(\text{m}^2\cdot\text{s})].$$
5. **Fin-array overall surface efficiency:**
   $$\eta_f = \frac{\tanh(mL_f)}{mL_f}, \qquad \eta_o = 1 - \frac{A_f}{A_t}(1 - \eta_f).$$

## 2. Project Screening Thresholds and Tasks (`P_H1..P_H4`)

For the four fictional project candidates `P_H1`, `P_H2`, `P_H3`, and `P_H4` in `thermal-mass-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Lumped-capacitance validity: $Bi \le 0.100$
- Wall junction temperature limit: $T_{\text{wall}} \le 390.0\text{ K}$
- Minimum counterflow heat recovery: $\dot{Q} \ge 24.0\text{ kW}$ ($24{,}000\text{ W}$)
- Diffusive species loss ceiling: $N''_A \le 1.80 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$
- Fin-array overall efficiency floor: $\eta_o \ge 0.850$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $Bi$ for `P_H1..P_H4` and identify which candidates satisfy lumped-capacitance isothermality ($Bi \le 0.100$).
2. Compute $T_{\text{wall}}$ for `P_H1..P_H4` and check the $390.0\text{ K}$ wall thermal ceiling.
3. Compute $\text{NTU}$, $C_r$, $\varepsilon$, and $\dot{Q}$ for `P_H1..P_H4` against the $24.0\text{ kW}$ floor.
4. Compute $N''_A$ and $\eta_o$ for `P_H1..P_H4`, apply all five thresholds jointly, identify every passing candidate (`P_H1` and `P_H4`), and document the single-channel wall thermal failure of `P_H2` ($T_{\text{wall}} = 418.83\text{ K} > 390.0\text{ K}$) and multi-channel failure of `P_H3`.
5. Propose at least two physical design levers (e.g., increasing $k_w$ or thinning $L_w$ to fix `P_H2` without penalizing $Bi$ or $N''_A$) and test sensitivity.
6. Identify at least two simplifying assumptions across the five equations (e.g., constant $k_w$, negligible radiation, uniform $U$, low-mass-flux analogy, adiabatic fin tips) and propose an orthogonal analytical check for each.
7. Separate algebraic screening from industrial pressure-vessel certification, clinical thermal-therapy dosing, or plant commissioning claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_HM_1` and `R_HM_2` | **Practice gradebook**: Coupled thermal-diffusive project rehearsal |
| M1 | 13 | Lumped Biot check ($Bi \le 0.100$) (Task 1) | Case studio: `heat-mass-transfer:project-m1-biot` |
| M2 | 13 | Steady wall temperature ceiling (Task 2) | Case studio: `heat-mass-transfer:project-m2-wall-temp` |
| M3 | 13 | Counterflow $\varepsilon$–NTU heat duty (Task 3) | Case studio: `heat-mass-transfer:project-m3-exchanger` |
| M4 | 14 | Mass flux, fin efficiency & screening (Tasks 4–5) | Case studio: `heat-mass-transfer:project-m4-mass-fins` |
| M5 | 14 | Assumptions, identifiability & scope limits (Tasks 6–7) | Case studio: `heat-mass-transfer:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_HM_1` and `R_HM_2`)

Before analyzing `P_H1..P_H4`, verify your calculation pipeline on [thermal-mass-rehearsal.csv](/api/v1/courses/heat-mass-transfer/resources/assignments/thermal-mass-rehearsal.csv) using the same five thresholds ($Bi \le 0.100$, $T_{\text{wall}} \le 390.0\text{ K}$, $\dot{Q} \ge 24{,}000\text{ W}$, $N''_A \le 1.80 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$, $\eta_o \ge 0.850$). In this rehearsal pair, `R_HM_1` passes every check ($Bi = 0.0450$, $T_{\text{wall}} = 383.60\text{ K}$, $\dot{Q} = 27{,}141\text{ W}$, $N''_A = 1.367 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$, $\eta_o = 0.8810$), whereas `R_HM_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled thermal-diffusive project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_HM`

Consider a distinct fictional candidate `X_HM` with $h = 44.0\text{ W}/(\text{m}^2\cdot\text{K})$, $L_c = 0.013\text{ m}$, $k_s = 13.0\text{ W}/(\text{m}\cdot\text{K})$, $q''_{\text{wall}} = 3500\text{ W/m}^2$, $L_w = 0.022\text{ m}$, $k_w = 21.0\text{ W}/(\text{m}\cdot\text{K})$, $UA = 620.0\text{ W/K}$, $C_{\min} = 305.0\text{ W/K}$, $C_{\max} = 500.0\text{ W/K}$, $mL_f = 0.780$, and $A_f/A_t = 0.660$:

1. **Biot number:** $Bi = \frac{44.0 \times 0.013}{13.0} = 0.0440 \le 0.100$.
2. **Wall junction temperature:** $T_{\text{wall}} = 300.0 + 3500(0.022/21.0 + 1/44.0) = 383.21\text{ K} \le 390.0\text{ K}$.
3. **Exchanger duty:** $\text{NTU} = 2.0328$, $C_r = 0.6100$, $\varepsilon = 0.75618$, so $\dot{Q} = 0.75618(305.0)(120.0) = 27{,}676\text{ W} \ge 24{,}000\text{ W}$.
4. **Mass flux and fin efficiency:** $N''_A = \frac{44.0}{1200(1.15)^{2/3}}(0.0400) = 1.336 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s}) \le 1.80 \times 10^{-3}$, and $\eta_f = \frac{\tanh(0.780)}{0.780} = 0.8369$, giving $\eta_o = 1 - 0.660(1 - 0.8369) = 0.8923 \ge 0.850$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish hardware safety, pressure-vessel certification, clinical thermal-ablation dosing, or industrial regulatory compliance. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
