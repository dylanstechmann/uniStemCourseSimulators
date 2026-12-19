# Coupled Gantry-Truss & Friction-Brake Rig Screening Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Engineering Statics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`statics:project-m1-reactions` through `statics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [truss-frame-rig-rehearsal.csv](/api/v1/courses/statics/resources/assignments/truss-frame-rig-rehearsal.csv) (`R_RIG_1`, `R_RIG_2`)
- Project candidate table: [truss-frame-rig-candidates.csv](/api/v1/courses/statics/resources/assessment-specs/truss-frame-rig-candidates.csv) (`P_S1`, `P_S2`, `P_S3`, `P_S4`)

## 1. Purpose and Model Equations

Preliminary rigging and support scoping requires satisfying coupled rigid-body equilibrium inequalities across support reactions, peak bending moments, inclined brace axial loads, friction-brake slip margins, and overturning stability. All configurations (`R_RIG_1`, `R_RIG_2`, `P_S1..P_S4`) are strictly synthetic mathematical models evaluated using the following five equations:

1. **Gantry end vertical support reaction:**
   $$R_A = \frac{w_0 L + P}{2} \quad [\text{kN}].$$
2. **Peak midspan bending moment (simply supported UDL plus centered point load):**
   $$M_{\max} = \frac{w_0 L^2}{8} + \frac{P L}{4} \quad [\text{kN}\cdot\text{m}].$$
3. **Inclined brace axial force (angle $\theta$ from horizontal):**
   $$F_{\text{brace}} = \frac{V_b}{\sin\theta} \quad [\text{kN}].$$
4. **Friction-brake slip utilization ratio:**
   $$\eta_{\text{slip}} = \frac{F_d}{\mu_s N_s}.$$
5. **Overturning stability factor of safety about toe:**
   $$SF_{\text{OT}} = \frac{W_g\,b}{F_o\,h_o}.$$

## 2. Project Screening Thresholds and Tasks (`P_S1..P_S4`)

For the four fictional project candidates `P_S1`, `P_S2`, `P_S3`, and `P_S4` in `truss-frame-rig-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Support reaction limit: $R_A \le 120.0\text{ kN}$
- Peak bending moment limit: $M_{\max} \le 260.0\text{ kN}\cdot\text{m}$
- Brace axial force limit: $F_{\text{brace}} \le 110.0\text{ kN}$
- Friction-brake slip utilization bound: $\eta_{\text{slip}} \le 0.850$
- Overturning stability floor: $SF_{\text{OT}} \ge 1.500$

Complete the seven project tasks across Milestones M1–M5:
1. Compute end vertical reaction $R_A$ for every candidate (`P_S1..P_S4`) and check against $120.0\text{ kN}$.
2. Compute peak midspan bending moment $M_{\max}$ for each candidate and check against $260.0\text{ kN}\cdot\text{m}$.
3. Compute inclined brace axial force $F_{\text{brace}}$ (converting `truss_angle_deg` to radians) and check against $110.0\text{ kN}$.
4. Compute friction-brake slip utilization $\eta_{\text{slip}}$ and overturning stability factor $SF_{\text{OT}}$ for each candidate.
5. Apply all five thresholds jointly to `P_S1..P_S4`, identify every passing candidate (`P_S1` and `P_S4`), and document the single-channel friction-slip failure of `P_S2` ($\eta_{\text{slip}} = 0.9545 > 0.850$) and multi-channel failure of `P_S3`.
6. Identify at least two simplifying idealizations (e.g., simply supported rigid-beam ends, constant dry $\mu_s$ without vibration fade, pin-jointed brace neglecting buckling, or rigid foundation toe) and propose an analytical follow-up check for each.
7. Separate algebraic equilibrium screening from Professional Engineer (PE) structural certification, municipal building-code compliance, or construction approval.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_RIG_1` and `R_RIG_2` | **Practice gradebook**: Coupled gantry-truss & friction-brake rig project rehearsal |
| M1 | 13 | Support reactions & peak bending moments (Tasks 1–2) | Case studio: `statics:project-m1-reactions` |
| M2 | 13 | Inclined truss brace axial force (Task 3) | Case studio: `statics:project-m2-truss-brace` |
| M3 | 13 | Friction-brake slip utilization audit (Task 4) | Case studio: `statics:project-m3-bending-moment` |
| M4 | 14 | Overturning stability & candidate selection (Task 5) | Case studio: `statics:project-m4-friction-overturning` |
| M5 | 14 | Idealizations, analytical checks & scope limits (Tasks 6–7) | Case studio: `statics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_RIG_1` and `R_RIG_2`)

Before analyzing `P_S1..P_S4`, verify your calculation pipeline on [truss-frame-rig-rehearsal.csv](/api/v1/courses/statics/resources/assignments/truss-frame-rig-rehearsal.csv) using the same five thresholds ($R_A \le 120.0\text{ kN}$, $M_{\max} \le 260.0\text{ kN}\cdot\text{m}$, $F_{\text{brace}} \le 110.0\text{ kN}$, $\eta_{\text{slip}} \le 0.850$, $SF_{\text{OT}} \ge 1.500$). In this rehearsal pair, `R_RIG_1` passes every check ($R_A = 75.00\text{ kN}$, $M_{\max} = 220.0\text{ kN}\cdot\text{m}$, $F_{\text{brace}} = 84.85\text{ kN}$, $\eta_{\text{slip}} = 0.750$, $SF_{\text{OT}} = 1.920$), whereas `R_RIG_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled gantry-truss & friction-brake rig project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_RIG`

Consider a distinct fictional candidate `X_RIG` with $L = 8.0\text{ m}$, $w_0 = 9.0\text{ kN/m}$, $P = 68.0\text{ kN}$, $\theta = 38.0^\circ$, $V_b = 54.0\text{ kN}$, $\mu_s = 0.40$, $N_s = 110.0\text{ kN}$, $F_d = 33.0\text{ kN}$, $b = 2.30\text{ m}$, $W_g = 175.0\text{ kN}$, $F_o = 40.0\text{ kN}$, and $h_o = 5.0\text{ m}$:

1. **Support reaction & bending moment:** $R_A = \frac{9.0(8.0) + 68.0}{2} = 70.00\text{ kN} \le 120.0\text{ kN}$, and $M_{\max} = \frac{9.0(8.0)^2}{8} + \frac{68.0(8.0)}{4} = 72.0 + 136.0 = 208.0\text{ kN}\cdot\text{m} \le 260.0\text{ kN}\cdot\text{m}$.
2. **Brace axial force:** $F_{\text{brace}} = \frac{54.0}{\sin(38.0^\circ)} = \frac{54.0}{0.61566} = 87.71\text{ kN} \le 110.0\text{ kN}$.
3. **Brake slip & overturning stability:** $\eta_{\text{slip}} = \frac{33.0}{0.40 \times 110.0} = 0.750 \le 0.850$, and $SF_{\text{OT}} = \frac{175.0 \times 2.30}{40.0 \times 5.0} = 2.0125 \ge 1.500$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish structural safety, PE certification, IBC/ASCE/AISC/ACI code compliance, crane rigging release, or construction approval, and deformable stress/deflection analysis is deferred to `mechanics-of-materials`. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
