# Coupled 2-DOF Manipulator and Mechatronic Drive Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Robotics and Mechatronics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`robotics-mechatronics:project-m1-manipulability` through `robotics-mechatronics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [mechatronic-drive-rehearsal.csv](/api/v1/courses/robotics-mechatronics/resources/assignments/mechatronic-drive-rehearsal.csv) (`R_DRV_1`, `R_DRV_2`)
- Project candidate table: [mechatronic-drive-candidates.csv](/api/v1/courses/robotics-mechatronics/resources/assessment-specs/mechatronic-drive-candidates.csv) (`P_M1`, `P_M2`, `P_M3`, `P_M4`)

## 1. Purpose and Model Equations

Preliminary robotic actuator sizing requires balancing workspace kinematic manipulability, reflected servo inertia matching, peak torque capacity, winding Joule heating, and bus-voltage back-EMF headroom simultaneously. All configurations (`R_DRV_1`, `R_DRV_2`, `P_M1..P_M4`) are strictly synthetic mathematical models evaluated using the following five equations (in consistent SI units with $K_e = K_t$):

1. **Planar equal-link 2R manipulability ($L_1 = L_2 = L$):**
   $$|\det J(q)| = L^2 |\sin q_2| \quad [\text{m}^2].$$
2. **Reflected inertia mismatch ratio:**
   $$\gamma_J = \frac{J_L / N^2}{J_m} \quad (\text{with } J_{\text{eff}} = J_m + J_L/N^2).$$
3. **Peak motor-shaft torque demand:**
   $$\tau_m = J_m N \ddot{\theta}_L + \frac{\tau_{\text{grav}} + J_L \ddot{\theta}_L}{N \eta} \quad [\text{N}\cdot\text{m}].$$
4. **RMS winding Joule copper dissipation:**
   $$P_{\text{cu}} = \left(\frac{\tau_{\text{rms}}}{N \eta K_t}\right)^2 R_a \quad [\text{W}].$$
5. **Peak bus voltage requirement:**
   $$V_{\text{req}} = \frac{\tau_m}{K_t}\,R_a + K_t N \dot{\theta}_L \quad [\text{V}].$$

## 2. Project Screening Thresholds and Tasks (`P_M1..P_M4`)

For the four fictional project candidates `P_M1`, `P_M2`, `P_M3`, and `P_M4` in `mechatronic-drive-candidates.csv`, verify whether each candidate satisfies all five synthetic screening thresholds:
- Workspace manipulability bound: $|\det J| \ge 0.140\text{ m}^2$
- Reflected inertia mismatch ceiling: $\gamma_J \le 4.00$
- Peak motor shaft torque ceiling: $\tau_m \le 2.50\text{ N}\cdot\text{m}$
- Continuous RMS copper dissipation ceiling: $P_{\text{cu}} \le 45.0\text{ W}$
- Peak terminal bus voltage ceiling: $V_{\text{req}} \le 48.0\text{ V}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $|\det J| = L^2 |\sin q_2|$ for every candidate (`P_M1..P_M4`) and check $|\det J| \ge 0.140\text{ m}^2$.
2. Compute $J_{\text{eff}}$ and $\gamma_J$ for every candidate and check $\gamma_J \le 4.00$.
3. Compute peak motor torque $\tau_m$ for every candidate and evaluate margin below $2.50\text{ N}\cdot\text{m}$.
4. Compute RMS copper loss $P_{\text{cu}}$ and peak bus voltage $V_{\text{req}}$ for every candidate.
5. Apply all five thresholds jointly to `P_M1..P_M4`, identify every passing candidate (`P_M1` and `P_M4`), and document the single-channel bus-voltage failure of `P_M2` ($V_{\text{req}} = 49.75\text{ V} > 48.0\text{ V}$ due to high gear-ratio back-EMF) and multi-channel failure of `P_M3`.
6. Identify at least two simplifying model idealizations (e.g., rigid drivetrain without torsional compliance, constant gear efficiency $\eta$, temperature-invariant winding resistance $R_a$, equal-link planar abstraction, or unmodeled PWM ripple) and propose an orthogonal verification check for each.
7. Separate algebraic threshold screening from physical robot safety certification, ISO 10218 / ISO/TS 15066 / ANSI R15.06 compliance, UL/CE approval, or clinical deployment claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DRV_1` and `R_DRV_2` | **Practice gradebook**: Coupled 2-DOF manipulator & drive audit project rehearsal |
| M1 | 13 | Workspace manipulability $|\det J|$ (Task 1) | Case studio: `robotics-mechatronics:project-m1-manipulability` |
| M2 | 13 | Reflected inertia ratio $\gamma_J$ (Task 2) | Case studio: `robotics-mechatronics:project-m2-inertia` |
| M3 | 13 | Peak motor shaft torque $\tau_m$ (Task 3) | Case studio: `robotics-mechatronics:project-m3-torque` |
| M4 | 14 | Copper heating, bus voltage & candidate selection (Tasks 4–5) | Case studio: `robotics-mechatronics:project-m4-thermal-voltage` |
| M5 | 14 | Idealizations, verification & scope limits (Tasks 6–7) | Case studio: `robotics-mechatronics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DRV_1` and `R_DRV_2`)

Before analyzing `P_M1..P_M4`, verify your pipeline on [mechatronic-drive-rehearsal.csv](/api/v1/courses/robotics-mechatronics/resources/assignments/mechatronic-drive-rehearsal.csv) using the identical five thresholds. In this rehearsal pair, `R_DRV_1` clears every check ($|\det J| = 0.22280\text{ m}^2$, $\gamma_J = 1.778$, $\tau_m = 1.1442\text{ N}\cdot\text{m}$, $P_{\text{cu}} = 7.936\text{ W}$, $V_{\text{req}} = 23.44\text{ V}$), whereas `R_DRV_2` fails all five criteria ($|\det J| = 0.06944\text{ m}^2$, $\gamma_J = 8.000$, $\tau_m = 2.9386\text{ N}\cdot\text{m}$, $P_{\text{cu}} = 80.10\text{ W}$, $V_{\text{req}} = 51.99\text{ V}$). Confirm your values in the scheduled **Coupled 2-DOF manipulator & drive audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DRV`

Consider a distinct fictional candidate `X_DRV` with $L = 0.50\text{ m}$, $q_2 = 1.000\text{ rad}$, $J_m = 1.60 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, $J_L = 0.250\text{ kg}\cdot\text{m}^2$, $N = 30.0$, $\eta = 0.90$, $K_t = 0.220\text{ N}\cdot\text{m/A}$, $R_a = 0.65\;\Omega$, $\tau_{\text{grav}} = 25.0\text{ N}\cdot\text{m}$, $\tau_{\text{rms}} = 18.0\text{ N}\cdot\text{m}$, $\ddot{\theta}_L = 8.0\text{ rad/s}^2$, and $\dot{\theta}_L = 3.0\text{ rad/s}$:

1. **Manipulability:** $|\det J| = 0.50^2 |\sin(1.000)| = 0.250 \times 0.84147 = 0.21037\text{ m}^2 \ge 0.140\text{ m}^2$.
2. **Inertia mismatch:** $J_{\text{refl}} = 0.250 / 900 = 2.7778 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, so $\gamma_J = 2.7778 / 1.60 = 1.736 \le 4.00$.
3. **Peak motor torque:** $\tau_m = 1.60 \times 10^{-4}(30)(8.0) + \frac{25.0 + 0.250(8.0)}{30(0.90)} = 0.0384 + 1.0000 = 1.0384\text{ N}\cdot\text{m} \le 2.50\text{ N}\cdot\text{m}$.
4. **Copper loss and bus voltage:** $I_{\text{rms}} = \frac{18.0}{30(0.90)(0.220)} = 3.0303\text{ A}$, $P_{\text{cu}} = 3.0303^2(0.65) = 5.969\text{ W} \le 45.0\text{ W}$, and $V_{\text{req}} = \frac{1.0384}{0.220}(0.65) + 0.220(30)(3.0) = 3.068 + 19.80 = 22.868\text{ V} \le 48.0\text{ V}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish physical robot safety certification (ISO 10218, ISO/TS 15066, ANSI/RIA R15.06), functional safety compliance (IEC 61508 SIL / ISO 13849 PL), or hardware readiness. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
