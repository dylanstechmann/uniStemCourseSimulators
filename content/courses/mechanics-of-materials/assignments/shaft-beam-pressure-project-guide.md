# Multi-Constraint Structural Shaft-Vessel-Column Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Mechanics of Materials 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`mechanics-of-materials:project-m1-axial-torsion` through `mechanics-of-materials:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [shaft-beam-pressure-rehearsal.csv](/api/v1/courses/mechanics-of-materials/resources/assignments/shaft-beam-pressure-rehearsal.csv) (`R_STRUCT_1`, `R_STRUCT_2`)
- Project candidate table: [shaft-beam-pressure-candidates.csv](/api/v1/courses/mechanics-of-materials/resources/assessment-specs/shaft-beam-pressure-candidates.csv) (`P_M1`, `P_M2`, `P_M3`, `P_M4`)

## 1. Purpose and Governing Model Equations

Preliminary sizing of pressurized tubular power shafts under simultaneous torque, internal pressure, bending moment, and axial compression requires checking coupled algebraic limits across torsional stiffness, combined multiaxial yield, and global elastic buckling. All configurations (`R_STRUCT_1`, `R_STRUCT_2`, `P_M1..P_M4`) are strictly synthetic mathematical models evaluated with shared Poisson's ratio $\nu = 0.30$ and shear modulus $G = E / [2(1 + \nu)]$:

1. **Hollow circular section properties ($r_i = r_o - t$, mean radius $r_m = r_o - t/2$):**
   $$A = \pi(r_o^2 - r_i^2), \qquad I = \frac{\pi}{4}(r_o^4 - r_i^4), \qquad J = 2I.$$
2. **Transmitted torque, outer-fiber torsional shear stress, and total shaft twist:**
   $$T = \frac{\mathcal{P}}{\omega}, \qquad \tau_{x\theta} = \frac{T\,r_o}{J}, \qquad \phi = \frac{T\,L}{G\,J} \quad [\text{rad}].$$
3. **Thin-walled pressure and combined outer-fiber compressive axial stress ($\sigma_r \approx 0$):**
   $$\sigma_\theta = \frac{p\,r_m}{t}, \qquad \sigma_x = \frac{p\,r_m}{2t} - \frac{F_c}{A} - \frac{M\,r_o}{I}.$$
4. **3D principal stresses, von Mises yield safety factor, and Tresca yield safety factor:**
   $$\sigma_{1,2} = \frac{\sigma_x + \sigma_\theta}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_\theta}{2}\right)^2 + \tau_{x\theta}^2}, \qquad \sigma_3 = 0,$$
   $$\sigma_{\text{vM}} = \sqrt{\sigma_x^2 - \sigma_x\sigma_\theta + \sigma_\theta^2 + 3\tau_{x\theta}^2}, \qquad \text{SF}_{\text{yield}} = \frac{\sigma_y}{\sigma_{\text{vM}}}, \qquad \text{SF}_{\text{Tresca}} = \frac{\sigma_y}{\max(|\sigma_1 - \sigma_2|,\,|\sigma_1|,\,|\sigma_2|)}.$$
5. **Euler critical buckling load and buckling safety factor:**
   $$P_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2}, \qquad \text{SF}_{\text{buck}} = \frac{P_{\text{cr}}}{F_c}.$$

## 2. Project Screening Thresholds and Tasks (`P_M1..P_M4`)

For the four fictional project candidates `P_M1`, `P_M2`, `P_M3`, and `P_M4` in `shaft-beam-pressure-candidates.csv`, evaluate whether each candidate satisfies all five synthetic screening criteria simultaneously:
- Thin-wall applicability bound: $r_m / t \ge 10.0$
- Torsional twist stiffness bound: $\phi \le 0.0350\text{ rad}$
- von Mises distortion-energy yield margin: $\text{SF}_{\text{yield}} \ge 1.80$
- Tresca 3D maximum-shear yield margin: $\text{SF}_{\text{Tresca}} \ge 1.60$
- Euler elastic buckling margin: $\text{SF}_{\text{buck}} \ge 2.20$

Complete the eight project tasks across Milestones M1–M5:
1. Compute $A$, $I$, $J$, and $r_m / t$ for each candidate (`P_M1..P_M4`), verifying $r_m / t \ge 10.0$.
2. Compute torque $T$, outer-fiber shear stress $\tau_{x\theta}$, and twist angle $\phi$, checking $\phi \le 0.0350\text{ rad}$.
3. Compute hoop stress $\sigma_\theta$ and combined compressive-side axial stress $\sigma_x$ at the outer fiber.
4. Compute principal stresses $(\sigma_1, \sigma_2, \sigma_3 = 0)$, $\sigma_{\text{vM}}$, $\text{SF}_{\text{yield}}$, and $\text{SF}_{\text{Tresca}}$.
5. Compute Euler critical load $P_{\text{cr}}$ and $\text{SF}_{\text{buck}} = P_{\text{cr}} / F_c$.
6. Apply all five criteria jointly to `P_M1..P_M4`, identifying every passing candidate (`P_M1` and `P_M4`), documenting the single-channel torsional stiffness failure of `P_M2` ($\phi = 0.04685\text{ rad} > 0.0350\text{ rad}$), and detailing the multi-channel failure of `P_M3`.
7. Identify at least two simplifying idealizations across the five equations (e.g., thin-wall membrane formula, perfect-column Euler bifurcation, omission of stress concentrations or cyclic fatigue) and propose an orthogonal analytical check for each.
8. Explicitly separate algebraic threshold screening from ASME Boiler and Pressure Vessel Code qualification, AISC/ACI code compliance, clinical/implant approval, or commercial release claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_STRUCT_1` and `R_STRUCT_2` | **Practice gradebook**: Multi-constraint shaft-vessel-column project rehearsal |
| M1 | 13 | Section geometry, torque & twist stiffness (Tasks 1–2) | Case studio: `mechanics-of-materials:project-m1-axial-torsion` |
| M2 | 13 | Pressure membrane & combined axial-bending stress (Task 3) | Case studio: `mechanics-of-materials:project-m2-bending-shear` |
| M3 | 13 | Mohr's circle 3D principals, von Mises & Tresca margins (Task 4) | Case studio: `mechanics-of-materials:project-m3-mohr-vonmises` |
| M4 | 14 | Euler buckling & joint five-criterion selection (Tasks 5–6) | Case studio: `mechanics-of-materials:project-m4-buckling-selection` |
| M5 | 14 | Model idealizations, orthogonal checks & scope boundaries (Tasks 7–8) | Case studio: `mechanics-of-materials:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_STRUCT_1` and `R_STRUCT_2`)

Before analyzing `P_M1..P_M4`, verify your calculation workflow on [shaft-beam-pressure-rehearsal.csv](/api/v1/courses/mechanics-of-materials/resources/assignments/shaft-beam-pressure-rehearsal.csv) using the exact same five thresholds ($r_m/t \ge 10.0$, $\phi \le 0.0350\text{ rad}$, $\text{SF}_{\text{yield}} \ge 1.80$, $\text{SF}_{\text{Tresca}} \ge 1.60$, $\text{SF}_{\text{buck}} \ge 2.20$). In this rehearsal pair, `R_STRUCT_1` clears all five checks ($r_m/t = 12.83$, $\phi = 0.01526\text{ rad}$, $\text{SF}_{\text{yield}} = 2.053$, $\text{SF}_{\text{Tresca}} = 1.838$, $\text{SF}_{\text{buck}} = 2.920$), whereas `R_STRUCT_2` fails every criterion ($r_m/t = 7.83$, $\phi = 0.08081\text{ rad}$, $\text{SF}_{\text{yield}} = 1.050$, $\text{SF}_{\text{Tresca}} = 0.937$, $\text{SF}_{\text{buck}} = 0.495$). Confirm your results in the scheduled rehearsal practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_STRUCT`

Consider a distinct fictional candidate `X_STRUCT` with $r_o = 62.0\text{ mm}$, $t = 4.8\text{ mm}$ ($r_i = 57.2\text{ mm}$, $r_m = 59.6\text{ mm}$), $L = 3.30\text{ m}$, $K = 1.0$, $E = 200.0\text{ GPa}$ ($G = 76.923\text{ GPa}$), $\sigma_y = 370.0\text{ MPa}$, $p = 4.20\text{ MPa}$, $\mathcal{P} = 220.0\text{ kW}$ at $\omega = 100.0\text{ rad/s}$, $M = 2.80\text{ kN}\cdot\text{m}$, and $F_c = 190.0\text{ kN}$:

1. **Geometry & twist:** $r_m / t = 59.6 / 4.8 = 12.42 \ge 10.0$. $A = 1797.5\text{ mm}^2$, $I = 3.1965 \times 10^{-6}\text{ m}^4$, $J = 6.3931 \times 10^{-6}\text{ m}^4$, $T = 2200\text{ N}\cdot\text{m}$, $\tau_{x\theta} = 21.33\text{ MPa}$, and $\phi = \frac{2200 \times 3.30}{7.6923 \times 10^{10} \times 6.3931 \times 10^{-6}} = 0.01476\text{ rad} \le 0.0350\text{ rad}$.
2. **Combined stresses:** $\sigma_\theta = 52.15\text{ MPa}$ and $\sigma_x = 26.075 - 105.70 - 54.31 = -133.92\text{ MPa}$.
3. **Yield margins:** $\sigma_{\text{vM}} = 170.30\text{ MPa}$, giving $\text{SF}_{\text{yield}} = 2.173 \ge 1.80$ and $\text{SF}_{\text{Tresca}} = 1.938 \ge 1.60$.
4. **Buckling margin:** $P_{\text{cr}} = 579.61\text{ kN}$, giving $\text{SF}_{\text{buck}} = 579.61 / 190.0 = 3.051 \ge 2.20$. Thus `X_STRUCT` satisfies all five synthetic screening criteria independently of `R_STRUCT_*` and `P_M1..P_M4`.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five simplified algebraic inequalities does not establish ASME pressure-vessel compliance, AISC column qualification, fatigue endurance, or operational readiness, and medical/implant or clinical approvals are strictly excluded. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
