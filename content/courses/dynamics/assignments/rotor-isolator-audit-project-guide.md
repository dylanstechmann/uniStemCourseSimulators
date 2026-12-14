# Coupled Rotor–Pendulum–Vibration-Isolator Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Engineering Dynamics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`dynamics:project-m1-kinematics-inertia` through `dynamics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [rotor-isolator-rehearsal.csv](/api/v1/courses/dynamics/resources/assignments/rotor-isolator-rehearsal.csv) (`R_DYN_1`, `R_DYN_2`)
- Project candidate table: [rotor-isolator-candidates.csv](/api/v1/courses/dynamics/resources/assessment-specs/rotor-isolator-candidates.csv) (`P_D1`, `P_D2`, `P_D3`, `P_D4`)

## 1. Purpose and Model Equations

Preliminary mechanical assembly sizing couples rigid-body rotational inertia, startup kinematic acceleration, natural vibration frequency, steady-state harmonic transmissibility, and unbalance housing displacement. All configurations (`R_DYN_1`, `R_DYN_2`, `P_D1..P_D4`) represent a synthetic rigid flywheel-and-arm subassembly (disk mass $M_d$, radius $R$; slender uniform arm mass $m_a$, length $L$ pivoted at one end) mounted on an SDOF viscoelastic base isolator ($M_{\text{tot}} = M_d + m_a$, stiffness $k$, damping $c$) and driven by startup torque $\tau_d$ with rotor unbalance $m_e e$ at operating speed $\omega$:

1. **Composite pivot mass moment of inertia:**
   $$I_O = \frac{1}{2}\,M_d\,R^2 + \frac{1}{3}\,m_a\,L^2 \quad [\text{kg}\cdot\text{m}^2].$$
2. **Startup angular acceleration and arm-tip tangential acceleration:**
   $$\alpha_0 = \frac{\tau_d}{I_O}, \qquad a_{t,\text{tip}} = \alpha_0\,L \quad [\text{m/s}^2].$$
3. **Isolator natural frequency, damping ratio, and frequency ratio:**
   $$\omega_n = \sqrt{\frac{k}{M_{\text{tot}}}}, \qquad \zeta = \frac{c}{2\sqrt{M_{\text{tot}}\,k}}, \qquad r = \frac{\omega}{\omega_n}.$$
4. **Harmonic force transmissibility:**
   $$T_R = \frac{\sqrt{1 + (2\zeta r)^2}}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}.$$
5. **Steady-state unbalance housing displacement amplitude (reported in $\text{mm}$):**
   $$X_{\text{ss}} = \frac{(m_e e / M_{\text{tot}})\,r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}} \times 1000 \quad [\text{mm}].$$

## 2. Project Screening Thresholds and Tasks (`P_D1..P_D4`)

For the four fictional candidates `P_D1`, `P_D2`, `P_D3`, and `P_D4` in `rotor-isolator-candidates.csv`, test whether each satisfies all five synthetic screening thresholds:
- Composite inertia ceiling: $I_O \le 4.50\text{ kg}\cdot\text{m}^2$
- Startup tip tangential acceleration bound: $a_{t,\text{tip}} \le 18.0\text{ m/s}^2$
- Super-resonant isolation ratio: $r = \omega/\omega_n \ge 2.00$
- Force transmissibility bound: $T_R \le 0.350$
- Steady-state housing displacement bound: $X_{\text{ss}} \le 0.800\text{ mm}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $I_O$ and startup tip tangential acceleration $a_{t,\text{tip}}$ for every candidate (`P_D1..P_D4`).
2. Evaluate dynamic torque-to-inertia scaling and kinetic energy capacity $\frac{1}{2}I_O \omega^2$ across candidates.
3. Compute $\omega_n$, $\zeta$, and frequency ratio $r = \omega/\omega_n$ for every candidate and check $r \ge 2.00$.
4. Compute transmissibility $T_R$ and steady housing displacement $X_{\text{ss}}$ ($\text{mm}$) for every candidate, identify every passing candidate (`P_D1` and `P_D4`), and diagnose why `P_D2` fails solely on transmissibility ($T_R = 0.6940 > 0.350$ due to excessive isolator damping $\zeta = 0.6723$ in the $r > \sqrt{2}$ isolation band) while `P_D3` fails all five criteria.
5. State at least two idealizing assumptions across the five coupled equations (e.g., rigid shaft/arm neglecting flexural modes, planar single-axis SDOF mount neglecting rocking coupling, linear viscous damping) and propose an orthogonal check for each.
6. Separate simplified algebraic candidate screening from physical machine safety certification, fatigue qualification, or industrial operational approval.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DYN_1` and `R_DYN_2` | **Practice gradebook**: Coupled rotor–isolator project rehearsal |
| M1 | 13 | Composite inertia $I_O$ & startup $a_{t,\text{tip}}$ (Task 1) | Case studio: `dynamics:project-m1-kinematics-inertia` |
| M2 | 13 | Torque scaling & rotational energy consistency (Task 2) | Case studio: `dynamics:project-m2-kinetics-energy` |
| M3 | 13 | Natural frequency $\omega_n$, damping $\zeta$, and ratio $r$ (Task 3) | Case studio: `dynamics:project-m3-vibration-natural` |
| M4 | 14 | Transmissibility $T_R$, amplitude $X_{\text{ss}}$ & selection (Task 4) | Case studio: `dynamics:project-m4-forced-isolation` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 5–6) | Case studio: `dynamics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DYN_1` and `R_DYN_2`)

Before analyzing `P_D1..P_D4`, verify your pipeline on [rotor-isolator-rehearsal.csv](/api/v1/courses/dynamics/resources/assignments/rotor-isolator-rehearsal.csv) using the same five thresholds ($I_O \le 4.50\text{ kg}\cdot\text{m}^2$, $a_{t,\text{tip}} \le 18.0\text{ m/s}^2$, $r \ge 2.00$, $T_R \le 0.350$, $X_{\text{ss}} \le 0.800\text{ mm}$). In this rehearsal pair, `R_DYN_1` passes every check ($I_O = 3.920\text{ kg}\cdot\text{m}^2$, $a_{t,\text{tip}} = 12.245\text{ m/s}^2$, $r = 2.500$, $T_R = 0.2120$, $X_{\text{ss}} = 0.4740\text{ mm}$), whereas `R_DYN_2` fails all five criteria ($I_O = 8.850\text{ kg}\cdot\text{m}^2$, $a_{t,\text{tip}} = 24.407\text{ m/s}^2$, $r = 1.643$, $T_R = 0.6279$, $X_{\text{ss}} = 1.3756\text{ mm}$). Confirm your values in the scheduled **Coupled rotor–isolator project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DYN`

Consider a distinct fictional candidate `X_DYN` with $M_d = 22.0\text{ kg}$, $R = 0.40\text{ m}$, $m_a = 5.5\text{ kg}$, $L = 0.95\text{ m}$, $\tau_d = 45.0\text{ N}\cdot\text{m}$, $m_e e = 0.010\text{ kg}\cdot\text{m}$, $\omega = 52.0\text{ rad/s}$, $k = 12{,}000\text{ N/m}$, and $c = 110.0\text{ N}\cdot\text{s/m}$:

1. **Composite inertia and tip acceleration:**
   $$I_O = \frac{1}{2}(22.0)(0.40)^2 + \frac{1}{3}(5.5)(0.95)^2 = 1.7600 + 1.6546 = 3.4146\text{ kg}\cdot\text{m}^2 \le 4.50,$$
   $$a_{t,\text{tip}} = \frac{45.0}{3.4146} \times 0.95 = 12.520\text{ m/s}^2 \le 18.0.$$
2. **Isolator natural frequency and damping:** $M_{\text{tot}} = 27.5\text{ kg}$, $\omega_n = \sqrt{12{,}000 / 27.5} = 20.889\text{ rad/s}$, $\zeta = \frac{110.0}{2\sqrt{27.5 \times 12{,}000}} = 0.09574$, and $r = \frac{52.0}{20.889} = 2.4893 \ge 2.00$.
3. **Transmissibility and housing amplitude:** With $2\zeta r = 0.4767$ and $1 - r^2 = -5.1968$, the denominator is $\sqrt{(-5.1968)^2 + 0.4767^2} = 5.2186$, yielding:
   $$T_R = \frac{\sqrt{1 + 0.4767^2}}{5.2186} = 0.2123 \le 0.350, \qquad X_{\text{ss}} = \frac{(0.010 / 27.5)(2.4893)^2}{5.2186} \times 1000 = 0.4318\text{ mm} \le 0.800.$$

## 6. Limitations and Provenance

All candidates, inertias, and isolation thresholds are synthetic teaching models. Clearing five algebraic inequalities does not establish mechanical equipment certification, fatigue-life approval, rotor balancing compliance, or safe workplace deployment. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
