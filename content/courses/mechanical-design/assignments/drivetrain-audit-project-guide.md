# Coupled Drivetrain Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Mechanical Design 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`mechanical-design:project-m1-stress-fatigue` through `mechanical-design:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [drivetrain-rehearsal.csv](/api/v1/courses/mechanical-design/resources/assignments/drivetrain-rehearsal.csv) (`R_DRIVE_1`, `R_DRIVE_2`)
- Project candidate table: [drivetrain-candidates.csv](/api/v1/courses/mechanical-design/resources/assessment-specs/drivetrain-candidates.csv) (`P_D1`, `P_D2`, `P_D3`, `P_D4`)

## 1. Purpose and Model Equations

Preliminary drivetrain scoping requires satisfying coupled algebraic constraints across AGMA gear contact pitting, DE-Goodman rotating shaft fatigue, ball-bearing $L_{10}$ endurance, housing flange bolt separation, and clutch engagement heating. All configurations (`R_DRIVE_1`, `R_DRIVE_2`, `P_D1..P_D4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($C_p = 191\text{ }\sqrt{\text{MPa}}$, $c_p = 460\text{ J/(kg}\cdot\text{K)}$):

1. **Transmitted torque & gear tangential load:**
   $$T = \frac{30{,}000\,P_{\text{kW}}}{\pi\,n}, \qquad W_t = \frac{2000\,T}{d_p}.$$
2. **AGMA pitting contact stress:**
   $$\sigma_c = C_p\,\sqrt{\frac{W_t\,K_{\text{load}}}{b\,d_p\,I}} \quad [\text{MPa}].$$
3. **Shaft DE-Goodman fatigue safety factor ($M_a, T$ in $\text{N}\cdot\text{m}$, $d_s$ in $\text{mm}$):**
   $$n_f = \left\{\frac{16}{\pi\,d_s^3}\left[\frac{2\,K_f\,M_a \times 10^3}{S_e} + \frac{\sqrt{3}\,T \times 10^3}{S_{ut}}\right]\right\}^{-1}.$$
4. **Rolling ball bearing $L_{10}$ life ($P_b = 1.25\,W_t / 1000\text{ kN}$, $a = 3$):**
   $$L_{10,\text{hr}} = \frac{10^6}{60\,n}\left(\frac{C_{10}}{P_b}\right)^3 \quad [\text{h}].$$
5. **Flange bolt separation factor ($P_{\text{flange}} = 0.60\,W_t / 1000\text{ kN}$) and clutch heating:**
   $$n_{\text{sep}} = \frac{F_i}{(1 - C)\,P_{\text{flange}}}, \qquad \Delta T_{\text{clutch}} = \frac{E_c}{m_d\,c_p} \quad [\text{K}].$$

## 2. Project Screening Thresholds and Tasks (`P_D1..P_D4`)

For the four fictional project candidates `P_D1`, `P_D2`, `P_D3`, and `P_D4` in `drivetrain-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- AGMA pitting contact stress bound: $\sigma_c \le 1150\text{ MPa}$
- Shaft DE-Goodman fatigue bound: $n_f \ge 1.80$
- Ball-bearing endurance bound: $L_{10,\text{hr}} \ge 15{,}000\text{ h}$
- Housing flange separation bound: $n_{\text{sep}} \ge 2.20$
- Clutch engagement thermal bound: $\Delta T_{\text{clutch}} \le 45.0\text{ K}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute transmitted torque $T$, tangential load $W_t$, and AGMA contact stress $\sigma_c$ for `P_D1..P_D4`.
2. Compute DE-Goodman shaft fatigue safety factor $n_f$ for every candidate and check $n_f \ge 1.80$.
3. Compute ball-bearing $L_{10,\text{hr}}$ endurance for every candidate and check $L_{10,\text{hr}} \ge 15{,}000\text{ h}$.
4. Compute flange bolt separation factor $n_{\text{sep}}$ and clutch temperature rise $\Delta T_{\text{clutch}}$ for every candidate.
5. Apply all five thresholds jointly to `P_D1..P_D4`, identify every passing candidate (`P_D1` and `P_D4`), document the single-channel bearing failure of `P_D2` ($L_{10} = 4148.7\text{ h} < 15{,}000\text{ h}$), and document the multi-channel failure of `P_D3`.
6. Identify at least two simplifying model idealizations (e.g., fixed $M_a$ uncoupled from $W_t$, constant $K_{\text{load}}$, $a=3$ unadjusted $L_{10}$ reliability, rigid-flange $C$, adiabatic clutch rotor) and propose an orthogonal analytical check for each.
7. Separate mathematical inequality screening from Professional Engineer (PE) sign-off, AGMA/ISO code compliance, or operational product safety certification.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DRIVE_1` and `R_DRIVE_2` | **Practice gradebook**: Coupled drivetrain project rehearsal |
| M1 | 13 | Torque, mesh load & AGMA contact stress (Task 1) | Case studio: `mechanical-design:project-m1-stress-fatigue` |
| M2 | 13 | DE-Goodman shaft fatigue margins (Task 2) | Case studio: `mechanical-design:project-m2-shaft-sizing` |
| M3 | 13 | Ball-bearing $L_{10}$ endurance checks (Task 3) | Case studio: `mechanical-design:project-m3-gear-contact` |
| M4 | 14 | Flange separation, clutch $\Delta T$ & candidate selection (Tasks 4–5) | Case studio: `mechanical-design:project-m4-bearing-bolt` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `mechanical-design:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DRIVE_1` and `R_DRIVE_2`)

Before analyzing `P_D1..P_D4`, verify your pipeline on [drivetrain-rehearsal.csv](/api/v1/courses/mechanical-design/resources/assignments/drivetrain-rehearsal.csv). In this rehearsal pair, `R_DRIVE_1` passes every check ($\sigma_c = 829.68\text{ MPa}$, $n_f = 2.530$, $L_{10} = 19015.9\text{ h}$, $n_{\text{sep}} = 3.713$, $\Delta T = 35.12\text{ K}$), whereas `R_DRIVE_2` fails all five criteria ($\sigma_c = 1743.57\text{ MPa}$, $n_f = 1.050$, $L_{10} = 471.6\text{ h}$, $n_{\text{sep}} = 1.559$, $\Delta T = 70.65\text{ K}$). Confirm your numbers in the scheduled **Coupled drivetrain project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DRIVE`

Consider a distinct fictional candidate `X_DRIVE` ($P = 26.0\text{ kW}, n = 1350\text{ rpm}, d_p = 96.0\text{ mm}, b = 38.0\text{ mm}, K_{\text{load}} = 1.60, I = 0.110, d_s = 38.0\text{ mm}, M_a = 245\text{ N}\cdot\text{m}, K_f = 1.55, S_e = 270\text{ MPa}, S_{ut} = 750\text{ MPa}, C_{10} = 52.0\text{ kN}, F_i = 7.00\text{ kN}, C = 0.25, E_c = 42{,}000\text{ J}, m_d = 2.60\text{ kg}$):

1. **Torque & gear contact:** $T = 183.91\text{ N}\cdot\text{m}$, $W_t = 3831.5\text{ N}$, $\sigma_c = 746.54\text{ MPa} \le 1150$.
2. **Shaft fatigue:** $n_f = 3.328 \ge 1.80$.
3. **Bearing $L_{10}$:** $L_{10} = 15801.0\text{ h} \ge 15{,}000$.
4. **Flange & clutch:** $n_{\text{sep}} = 4.060 \ge 2.20$, $\Delta T = 35.12\text{ K} \le 45.0$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic inequalities does not establish PE licensure sign-off, AGMA/ISO qualification, physical prototype verification, or operational safety certification. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
