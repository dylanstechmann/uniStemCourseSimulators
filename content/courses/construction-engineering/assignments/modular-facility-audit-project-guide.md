# Optional Project Guide: Coupled Modular Facility Design Audit (Ungraded)

**Status:** open, optional, and ungraded (partial Construction Engineering 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`construction-engineering:project-m1-flexure` through `construction-engineering:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [modular-facility-rehearsal.csv](/api/v1/courses/construction-engineering/resources/assignments/modular-facility-rehearsal.csv) (`R_MOD_1`, `R_MOD_2`)
- Project candidate table: [modular-facility-candidates.csv](/api/v1/courses/construction-engineering/resources/assessment-specs/modular-facility-candidates.csv) (`P_F1`, `P_F2`, `P_F3`, `P_F4`)

## 1. Purpose and Model Equations

Auditing a preliminary modular facility concept requires checking five coupled engineering constraints simultaneously: flexural beam adequacy, shallow-footing bearing margin, 1D primary consolidation settlement, building-envelope effective thermal transmittance, and site Rational peak runoff conveyance. All candidates (`R_MOD_1`, `R_MOD_2`, `P_F1`–`P_F4`) are strictly synthetic mathematical models:

1. **Simply supported concrete beam flexural demand-to-capacity ratio ($\text{DCR}_{\text{flex}}$):**
   $$M_u = \frac{w_u L_{\text{span}}^2}{8} \quad [\text{kN}\cdot\text{m}], \qquad a = \frac{A_s f_y}{0.85 f'_c b} \quad [\text{mm}],$$
   $$M_n = A_s f_y \left(d - \frac{a}{2}\right) \times 10^{-6} \quad [\text{kN}\cdot\text{m}], \qquad \text{DCR}_{\text{flex}} = \frac{M_u}{0.90\, M_n}.$$
2. **Concentric square-footing bearing factor of safety ($\text{FS}_{\text{bear}}$):**
   $$q_{\text{act}} = \frac{P_{\text{serv}}}{B^2} \quad [\text{kPa}], \qquad \text{FS}_{\text{bear}} = \frac{q_{\text{ult}}}{q_{\text{act}}}.$$
3. **1D normally consolidated clay settlement ($S_c$):**
   $$S_c = \frac{C_c H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_{v0}}\right) \quad [\text{mm}].$$
4. **Parallel-path building-envelope effective transmittance ($U_{\text{eff}}$):**
   $$U_{\text{eff}} = (1 - f_{\text{bridge}})\,U_{\text{cav}} + f_{\text{bridge}}\,U_{\text{stud}} \quad [\text{W}/(\text{m}^2\cdot\text{K})].$$
5. **Rational peak runoff conveyance utilization ($\eta_Q$):**
   $$Q_p = \frac{C_{\text{runoff}} \cdot i_{\text{mm/h}} \cdot A_{\text{ha}}}{360} \quad [\text{m}^3/\text{s}], \qquad \eta_Q = \frac{Q_p}{Q_{\text{cap}}}.$$

## 2. Project Screening Thresholds and Tasks (`P_F1`–`P_F4`)

For the four synthetic candidates `P_F1`, `P_F2`, `P_F3`, and `P_F4` in `modular-facility-candidates.csv`, evaluate whether each satisfies all five synthetic screening limits:
- Flexural utilization: $\text{DCR}_{\text{flex}} \le 0.90$
- Footing bearing safety factor: $\text{FS}_{\text{bear}} \ge 2.80$
- Primary consolidation settlement: $S_c \le 30.0\text{ mm}$
- Envelope effective transmittance: $U_{\text{eff}} \le 0.350\text{ W}/(\text{m}^2\cdot\text{K})$
- Swale conveyance utilization: $\eta_Q \le 0.85$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $a$, $M_n$, $M_u$, and $\text{DCR}_{\text{flex}}$ for `P_F1`–`P_F4` and verify tension-steel yielding.
2. Compute $q_{\text{act}}$ and $\text{FS}_{\text{bear}}$ for `P_F1`–`P_F4`, noting how footing width $B$ alters bearing margin quadratically.
3. Compute 1D settlement $S_c$ for `P_F1`–`P_F4` and check against the $30.0\text{ mm}$ serviceability limit.
4. Compute $U_{\text{eff}}$, $Q_p$, and $\eta_Q$ for all four candidates.
5. Apply all five thresholds jointly to `P_F1`–`P_F4`, identify every passing candidate (`P_F1` and `P_F4`), and report the sole rejection criterion for `P_F2` ($\text{FS}_{\text{bear}} = 2.500 < 2.80$) and all five failing metrics for `P_F3`.
6. Identify at least two simplifying model assumptions (e.g., concentric uniaxial footing pressure, $\text{OCR} = 1$ normally consolidated clay, parallel-path 1D conduction, uniform Rational storm intensity) and propose an orthogonal check for each without issuing field instructions.
7. Separate synthetic mathematical screening from stamped structural design, permitting, or construction execution.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_MOD_1` and `R_MOD_2` | **Practice gradebook**: Modular facility audit project rehearsal |
| M1 | 13 | Whitney flexure & $\text{DCR}_{\text{flex}}$ (Task 1) | Case studio: `construction-engineering:project-m1-flexure` |
| M2 | 13 | Footing bearing $\text{FS}_{\text{bear}}$ (Task 2) | Case studio: `construction-engineering:project-m2-bearing` |
| M3 | 13 | 1D clay consolidation $S_c$ (Task 3) | Case studio: `construction-engineering:project-m3-settlement` |
| M4 | 14 | Envelope $U_{\text{eff}}$, hydrology $\eta_Q$, and joint decision (Tasks 4–5) | Case studio: `construction-engineering:project-m4-envelope-hydrology` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `construction-engineering:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_MOD_1` and `R_MOD_2`)

Before analyzing `P_F1`–`P_F4`, verify your calculation workflow on [modular-facility-rehearsal.csv](/api/v1/courses/construction-engineering/resources/assignments/modular-facility-rehearsal.csv) using stricter rehearsal limits: $\text{DCR}_{\text{flex}} \le 0.85$, $\text{FS}_{\text{bear}} \ge 3.00$, $S_c \le 25.0\text{ mm}$, $U_{\text{eff}} \le 0.300\text{ W}/(\text{m}^2\cdot\text{K})$, and $\eta_Q \le 0.80$. In this pair, `R_MOD_1` passes every check ($\text{DCR}_{\text{flex}} = 0.6762$, $\text{FS}_{\text{bear}} = 4.000$, $S_c = 23.75\text{ mm}$, $U_{\text{eff}} = 0.274\text{ W}/(\text{m}^2\cdot\text{K})$, $\eta_Q = 0.600$), whereas `R_MOD_2` fails all five criteria. Confirm your numbers in the scheduled **Modular facility audit project rehearsal** practice check.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct synthetic facility candidate `X` with $w_u = 28.0\text{ kN/m}$, $L_{\text{span}} = 6.00\text{ m}$, $b = 300\text{ mm}$, $d = 460\text{ mm}$, $A_s = 1100\text{ mm}^2$, $f'_c = 32.0\text{ MPa}$, $f_y = 420.0\text{ MPa}$, $P_{\text{serv}} = 450.0\text{ kN}$, $B = 2.50\text{ m}$, $q_{\text{ult}} = 270.0\text{ kPa}$, $H_0 = 2000\text{ mm}$, $e_0 = 0.80$, $C_c = 0.27$, $\sigma'_{v0} = 100.0\text{ kPa}$, $\Delta\sigma'_v = 20.0\text{ kPa}$, $f_{\text{bridge}} = 0.15$, $U_{\text{cav}} = 0.22$, $U_{\text{stud}} = 0.62$, $C = 0.60$, $i = 60.0\text{ mm/h}$, $A = 2.00\text{ ha}$, and $Q_{\text{cap}} = 0.300\text{ m}^3/\text{s}$:

1. **Flexural DCR:** $M_u = 28.0(6.00^2)/8 = 126.0\text{ kN}\cdot\text{m}$; $a = \frac{1100(420)}{0.85(32)(300)} = 56.62\text{ mm}$; $M_n = 1100(420)(460 - 28.31)\times 10^{-6} = 199.4\text{ kN}\cdot\text{m} \implies \text{DCR}_{\text{flex}} = 126.0 / (0.90 \times 199.4) = 0.7020$.
2. **Bearing FS:** $q_{\text{act}} = 450.0 / 2.50^2 = 72.0\text{ kPa} \implies \text{FS}_{\text{bear}} = 270.0 / 72.0 = 3.750$.
3. **Consolidation settlement:** $S_c = \frac{0.27(2000)}{1.80}\log_{10}(120/100) = 300.0(0.07918) = 23.75\text{ mm}$.
4. **Envelope & runoff:** $U_{\text{eff}} = 0.85(0.22) + 0.15(0.62) = 0.280\text{ W}/(\text{m}^2\cdot\text{K)}$; $Q_p = \frac{0.60(60)(2.00)}{360} = 0.200\text{ m}^3/\text{s} \implies \eta_Q = 0.200 / 0.300 = 0.6667$.

## 6. Limitations and Provenance

All candidates, thresholds, and structural/site parameters are synthetic teaching models. Passing five simplified screening inequalities does not authorize construction, substitute for geotechnical borings, or confer a PE stamp or municipal building permit. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
