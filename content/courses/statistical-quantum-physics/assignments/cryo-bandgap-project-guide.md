# Coupled Cryogenic Quantum-Semiconductor Screening Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Statistical Mechanics & Quantum Physics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`statistical-quantum-physics:project-m1-confinement` through `statistical-quantum-physics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [cryo-bandgap-rehearsal.csv](/api/v1/courses/statistical-quantum-physics/resources/assignments/cryo-bandgap-rehearsal.csv) (`R_SQ_1`, `R_SQ_2`)
- Project candidate table: [cryo-bandgap-candidates.csv](/api/v1/courses/statistical-quantum-physics/resources/assessment-specs/cryo-bandgap-candidates.csv) (`P_S1`, `P_S2`, `P_S3`, `P_S4`)

## 1. Purpose and Model Equations

Preliminary cryogenic quantum-semiconductor device scoping requires satisfying coupled algebraic constraints across quantum-well confinement energy, lattice heat capacity, intrinsic carrier leakage, parasitic gate-oxide tunneling, and Zeeman spin splitting. All configurations (`R_SQ_1`, `R_SQ_2`, `P_S1..P_S4`) are strictly synthetic mathematical models evaluated using the following five equations and CODATA constants ($h = 6.62607015 \times 10^{-34}\text{ J}\cdot\text{s}$, $\hbar = 1.05457182 \times 10^{-34}\text{ J}\cdot\text{s}$, $m_e = 9.1093837 \times 10^{-31}\text{ kg}$, $e = 1.60217663 \times 10^{-19}\text{ C}$, $R = 8.3144626\text{ J/(mol}\cdot\text{K)}$, $k_B = 8.61733326 \times 10^{-5}\text{ eV/K}$, $\mu_B = 5.7883818 \times 10^{-5}\text{ eV/T}$, $g = 2.00$):

1. **1D infinite quantum well ground-state confinement energy ($m^* = m_{\text{eff\_ratio}} m_e$, width $W$):**
   $$E_1 = \frac{h^2}{8 m^* W^2} \quad [\text{converted to meV via } 1\text{ meV} = 1.60217663 \times 10^{-22}\text{ J}].$$
2. **Low-temperature Debye lattice molar heat capacity:**
   $$C_{V,\text{lat}} = \frac{12\pi^4}{5} R \left(\frac{T}{\Theta_D}\right)^3 \quad [\text{J/(mol}\cdot\text{K)}].$$
3. **Intrinsic thermal carrier leakage density:**
   $$n_i(T) = N_{\text{eff}} \exp\!\left(-\frac{E_g}{2 k_B T}\right) \quad [\text{cm}^{-3}].$$
4. **Parasitic gate-oxide barrier tunneling transmission (thick-barrier rectangular expression, $m = m_e$):**
   $$\kappa = \frac{\sqrt{2 m_e (V_b - E_e)}}{\hbar}, \qquad T_{\text{tun}} = \frac{16 E_e (V_b - E_e)}{V_b^2} e^{-2 \kappa L_{\text{ox}}}.$$
5. **Dimensionless Zeeman spin-splitting margin ($g = 2.00$):**
   $$\chi_Z = \frac{g \mu_B B}{k_B T}.$$

## 2. Project Screening Thresholds and Tasks (`P_S1..P_S4`)

For the four fictional project candidates `P_S1`, `P_S2`, `P_S3`, and `P_S4` in `cryo-bandgap-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Quantum confinement margin: $E_1 \ge 25.0\text{ meV}$
- Cryogenic lattice heat-capacity budget: $C_{V,\text{lat}} \le 0.300\text{ J/(mol}\cdot\text{K)}$
- Intrinsic carrier leakage ceiling: $n_i(T) \le 1.00 \times 10^{10}\text{ cm}^{-3}$
- Gate-oxide tunneling suppression bound: $T_{\text{tun}} \le 1.00 \times 10^{-4}$
- Thermal Zeeman spin-splitting margin: $\chi_Z \ge 1.50$

Complete the seven project tasks across Milestones M1–M5:
1. Compute quantum-well ground confinement energy $E_1$ in $\text{meV}$ for every candidate (`P_S1..P_S4`) and flag subband thermal-mixing failures ($E_1 < 25.0\text{ meV}$).
2. Compute low-$T$ Debye lattice heat capacity $C_{V,\text{lat}}$ in $\text{J/(mol}\cdot\text{K)}$ and intrinsic carrier density $n_i(T)$ in $\text{cm}^{-3}$ for every candidate.
3. Compute parasitic barrier decay constant $\kappa$, tunneling transmission $T_{\text{tun}}$, and Zeeman margin $\chi_Z$ for every candidate.
4. Apply all five thresholds jointly to `P_S1..P_S4`, identify every passing candidate (`P_S1` and `P_S4`), and document the single-channel oxide-tunneling failure of `P_S2` ($T_{\text{tun}} = 4.212 \times 10^{-4} > 1.00 \times 10^{-4}$) and multi-channel failure of `P_S3`.
5. Compare `P_S1` and `P_S4` trade-offs (smaller effective mass $m^*$ vs. wider well $W$, thinner oxide $L_{\text{ox}}$ vs. higher barrier $V_b$).
6. Identify at least two simplifying idealizations across the five equations (e.g., infinite-wall well approximation, isotropic Debye $T^3$ truncation without electronic $\gamma_e T$, $T$-independent $N_{\text{eff}}$ and $E_g$, flat rectangular barrier neglecting image-charge rounding, free-electron $g = 2.00$ neglecting spin-orbit $g^*$) and propose an orthogonal analytical check for each.
7. Separate synthetic algebraic constraint screening from semiconductor fabrication yield, cryostat certification, or clinical/operational safety claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_SQ_1` and `R_SQ_2` | **Practice gradebook**: Coupled cryo-bandgap project rehearsal |
| M1 | 13 | Quantum-well confinement $E_1$ margins (Task 1) | Case studio: `statistical-quantum-physics:project-m1-confinement` |
| M2 | 13 | Debye $C_{V,\text{lat}}$ & intrinsic $n_i(T)$ leakage (Task 2) | Case studio: `statistical-quantum-physics:project-m2-thermal-carriers` |
| M3 | 13 | Gate-oxide WKB $T_{\text{tun}}$ & Zeeman $\chi_Z$ (Task 3) | Case studio: `statistical-quantum-physics:project-m3-tunneling-zeeman` |
| M4 | 14 | Joint 5-constraint screening & failure triage (Tasks 4–5) | Case studio: `statistical-quantum-physics:project-m4-joint-screening` |
| M5 | 14 | Model idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `statistical-quantum-physics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_SQ_1` and `R_SQ_2`)

Before analyzing `P_S1..P_S4`, verify your calculation pipeline on [cryo-bandgap-rehearsal.csv](/api/v1/courses/statistical-quantum-physics/resources/assignments/cryo-bandgap-rehearsal.csv) using the same five thresholds ($E_1 \ge 25.0\text{ meV}$, $C_{V,\text{lat}} \le 0.300\text{ J/(mol}\cdot\text{K)}$, $n_i \le 1.00 \times 10^{10}\text{ cm}^{-3}$, $T_{\text{tun}} \le 1.00 \times 10^{-4}$, $\chi_Z \ge 1.50$). In this rehearsal pair, `R_SQ_1` passes every check ($E_1 = 52.23\text{ meV}$, $C_{V,\text{lat}} = 0.05662\text{ J/(mol}\cdot\text{K)}$, $n_i = 4.576 \times 10^{7}\text{ cm}^{-3}$, $T_{\text{tun}} = 4.216 \times 10^{-6}$, $\chi_Z = 2.015$), whereas `R_SQ_2` fails all five criteria. Confirm your numbers in the scheduled **Coupled cryo-bandgap project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_SQ`

Consider a distinct fictional candidate `X_SQ` with $m_{\text{eff\_ratio}} = 0.22$, $W = 5.80\text{ nm}$, $T = 7.2\text{ K}$, $\Theta_D = 245.0\text{ K}$, $N_{\text{eff}} = 1.00 \times 10^{19}\text{ cm}^{-3}$, $E_g = 0.034\text{ eV}$, $V_b = 3.05\text{ eV}$, $E_e = 0.46\text{ eV}$, $L_{\text{ox}} = 0.80\text{ nm}$, and $B = 10.5\text{ T}$:

1. **Confinement energy:** $E_1 = \frac{(6.62607 \times 10^{-34})^2}{8(0.22 \times 9.10938 \times 10^{-31})(5.80 \times 10^{-9})^2} = 8.1406 \times 10^{-21}\text{ J} = 50.81\text{ meV} \ge 25.0\text{ meV}$.
2. **Debye heat capacity:** $C_{V,\text{lat}} = 1943.79 \times (7.2 / 245.0)^3 = 0.04933\text{ J/(mol}\cdot\text{K)} \le 0.300\text{ J/(mol}\cdot\text{K)}$.
3. **Intrinsic carrier density:** $n_i = 1.00 \times 10^{19} \exp\!\left(-\frac{0.034}{2 \times 8.61733 \times 10^{-5} \times 7.2}\right) = 1.00 \times 10^{19} e^{-27.3994} = 1.260 \times 10^{7}\text{ cm}^{-3} \le 1.00 \times 10^{10}\text{ cm}^{-3}$.
4. **Oxide tunneling and Zeeman margin:** $\kappa = 8.2454\text{ nm}^{-1}$, $T_{\text{tun}} = 3.823 \times 10^{-6} \le 1.00 \times 10^{-4}$, and $\chi_Z = \frac{2.00(5.78838 \times 10^{-5})(10.5)}{8.61733 \times 10^{-5}(7.2)} = 1.959 \ge 1.50$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five idealized algebraic bounds does not establish foundry device reliability, cryogenic engineering certification, quantum hardware fidelity, or regulatory compliance. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
