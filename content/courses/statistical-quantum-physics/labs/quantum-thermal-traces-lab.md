# Virtual Lab: Synthetic Cryogenic Heat Capacity, Blackbody Radiance, and Barrier Tunneling Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every specimen parameter, heat-capacity channel, cavity radiance energy, and barrier transmission in [quantum-thermal-traces.csv](/api/v1/courses/statistical-quantum-physics/resources/labs/quantum-thermal-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a physical cryostat calibration, materials certification, or experimental laboratory protocol.

## 1. Investigation Question and Learning Objectives

Multi-channel quantum-thermal diagnostics combine cryogenic heat capacity $C_V(T)$ (electronic Sommerfeld $\gamma_e T$ plus lattice Debye $T^3$), blackbody cavity radiant energy $U_{\text{rad}}(T_{\text{cav}})$, and 1D quantum-barrier tunneling transmission $T(E)$. When synthetic records `SQ01` through `SQ06` are logged across two correlated parameter sweeps (`temp-sweep` and `barrier-sweep`), how do we reconcile analytical predictions against recorded channels while preserving unrecorded blank entries and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute cryogenic molar heat capacity $C_V(T) = \gamma_e T + \frac{12\pi^4}{5} R (T/\Theta_D)^3$ from synthetic specimen parameters and flag unexplained excess heat capacity.
2. Recompute blackbody cavity radiant energy $U_{\text{rad}} = a_{\text{rad}} V_{\text{cav}} T_{\text{cav}}^4$ and verify quartic Stefan-Boltzmann scaling.
3. Reconcile thick-barrier WKB/rectangular tunneling transmission $T_{\text{pred}}$ while preserving blank unrecorded channels and non-independent correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [quantum-thermal-traces.csv](/api/v1/courses/statistical-quantum-physics/resources/labs/quantum-thermal-traces.csv) and work on a preserved copy. Confirm **6** rows (`SQ01` through `SQ06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_specimen` | string | Synthetic trace and specimen identifiers (`Synthetic-Specimen-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `temp-sweep` (`SQ01..SQ03`) and `barrier-sweep` (`SQ04..SQ06`) are correlated sweeps, not independent replicates |
| `temp_k`, `debye_temp_k`, `sommerfeld_gamma_j_mol_k2` | $\text{K}$, $\text{K}$, $\text{J/(mol}\cdot\text{K}^2)$ | Specimen temperature $T$, Debye temperature $\Theta_D$, and Sommerfeld coefficient $\gamma_e$ |
| `measured_cv_j_mol_k` | $\text{J/(mol}\cdot\text{K)}$ | Recorded molar heat capacity |
| `cavity_temp_k`, `cavity_vol_m3`, `measured_cavity_energy_j` | $\text{K}$, $\text{m}^3$, $\text{J}$ | Blackbody cavity temperature $T_{\text{cav}}$, volume $V_{\text{cav}}$, and total radiant energy $U_{\text{rad}}$ |
| `barrier_v0_ev`, `particle_energy_ev`, `barrier_width_nm` | $\text{eV}$, $\text{eV}$, $\text{nm}$ | Rectangular barrier height $V_0$, electron energy $E$, and barrier width $L$ |
| `measured_tunnel_trans` | dimensionless | Recorded tunneling probability; blank in `SQ05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `heat-capacity-mismatch`, or `tunneling-channel-unrecorded` |

## 3. Governing Equations

Use CODATA constants $R = 8.3144626\text{ J/(mol}\cdot\text{K)}$, $a_{\text{rad}} = 7.565733 \times 10^{-16}\text{ J/(m}^3\cdot\text{K}^4)$, $m_e = 9.109384 \times 10^{-31}\text{ kg}$, $e = 1.602177 \times 10^{-19}\text{ J/eV}$, and $\hbar = 1.054572 \times 10^{-34}\text{ J}\cdot\text{s}$:

1. **Low-$T$ Sommerfeld + Debye molar heat capacity:**
   $$C_{V,\text{pred}} = \gamma_e T + \frac{12\pi^4}{5} R \left(\frac{T}{\Theta_D}\right)^3 \quad [\text{J/(mol}\cdot\text{K)}].$$
2. **Blackbody cavity radiant energy:**
   $$U_{\text{rad,pred}} = a_{\text{rad}} V_{\text{cav}} T_{\text{cav}}^4 \quad [\text{J}].$$
3. **Thick-barrier rectangular tunneling transmission ($m = m_e$):**
   $$\kappa = \frac{\sqrt{2 m_e (V_0 - E)}}{\hbar}, \qquad T_{\text{pred}} = \frac{16 E (V_0 - E)}{V_0^2} e^{-2 \kappa L}.$$

## 4. Worked Reconciliation of Record `SQ01`

For `SQ01` (`Synthetic-Specimen-A1`, part of `temp-sweep`):
- **Heat capacity ($T = 4.0\text{ K}, \Theta_D = 240.0\text{ K}, \gamma_e = 1.80 \times 10^{-3}\text{ J/(mol}\cdot\text{K}^2)$):**
  $$C_{V,\text{pred}} = (1.80 \times 10^{-3})(4.0) + 1943.79 \left(\frac{4.0}{240.0}\right)^3 = 0.007200 + 0.008999 = 0.016199\text{ J/(mol}\cdot\text{K)}.$$
- **Cavity radiant energy ($T_{\text{cav}} = 1200\text{ K}, V_{\text{cav}} = 2.00 \times 10^{-4}\text{ m}^3$):**
  $$U_{\text{rad,pred}} = (7.565733 \times 10^{-16})(2.00 \times 10^{-4})(1200)^4 = 3.13766 \times 10^{-7}\text{ J}.$$
- **Barrier tunneling ($V_0 = 4.00\text{ eV}, E = 1.50\text{ eV}, L = 0.45\text{ nm}$):**
  $\kappa = 8.1003 \times 10^9\text{ m}^{-1}$, $2\kappa L = 7.2903$, giving $T_{\text{pred}} = 3.750\,e^{-7.2903} = 2.55772 \times 10^{-3}$, matching every recorded channel in `SQ01`.

## 5. Analysis Sequence and Self-Check

1. Recompute $C_{V,\text{pred}}$, $U_{\text{rad,pred}}$, and $T_{\text{pred}}$ for all six records (`SQ01`–`SQ06`). Explain why `SQ04` is flagged `heat-capacity-mismatch`: its predicted Sommerfeld + Debye sum is $0.019999\text{ J/(mol}\cdot\text{K)}$, yet `measured_cv_j_mol_k` is $0.047997\text{ J/(mol}\cdot\text{K)}$ ($2.40\times$ higher), pointing to an unmodeled magnetic Schottky or impurity anomaly.
2. Recompute $T_{\text{pred}}$ where tunneling data exist (`SQ01`–`SQ04`, `SQ06`), and leave `SQ05` explicitly unrecorded rather than substituting zero transmission (which would falsely imply an infinite barrier).
3. Note that `SQ01`–`SQ03` (`temp-sweep`) share identical $(\Theta_D, \gamma_e, V_0, E, L)$ and `SQ04`–`SQ06` (`barrier-sweep`) share identical $(T, \Theta_D, \gamma_e, T_{\text{cav}}, V_{\text{cav}})$, so neither sweep forms independent statistical replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic cryogenic heat capacity, blackbody radiance, and barrier tunneling`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero sensor noise or experimental calibration uncertainty. This lab provides no cryostat operation procedure, scanning-tunneling-microscopy calibration, or radiation-thermometry standard. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
