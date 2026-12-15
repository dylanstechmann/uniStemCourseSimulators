# Virtual Lab: Synthetic Calorimetric, Spectroscopic, and Eyring Kinetic Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every vapor-pressure curve, anharmonic wavenumber, and Eyring rate constant in [pchem-thermo-spectro-traces.csv](/api/v1/courses/physical-chemistry/resources/labs/pchem-thermo-spectro-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents laboratory measurements, industrial plant conditions, or clinical studies.

## 1. Investigation Question and Learning Objectives

Physical chemistry experiments synthesize thermodynamic equilibrium slopes (Clausius–Clapeyron vapor pressures), spectroscopic anharmonic band origins ($\tilde{\nu}_{0\to 1}$), and transition-state reaction rate constants ($k_{\text{TST}}$) across paired temperature sweeps. Given six synthetic records `PC01` through `PC06` grouped into two correlated parameter sweeps (`thermo-sweep` and `spectro-sweep`), how do we reconcile predicted model channels against recorded entries without distorting missing measurements or treating sweep points as independent replicates?

By completing this virtual lab, you will:
1. Recompute Clausius–Clapeyron vapor pressure $P_2$ from $(T_1, P_1, T_2, \Delta_{\text{vap}} H)$ and verify equilibrium consistency across `PC01`–`PC06`.
2. Recompute anharmonic fundamental transitions $\tilde{\nu}_{0\to 1} = \tilde{\nu}_e - 2\tilde{\nu}_e x_e$ while preserving blank unrecorded spectroscopic channels (`PC05`).
3. Audit Eyring transition-state rate predictions $k_{\text{TST}}(T_2)$ against recorded kinetic traces to diagnose systematic transmission-coefficient or mechanism mismatches (`PC04`).

## 2. Dataset and Data Dictionary

Download [pchem-thermo-spectro-traces.csv](/api/v1/courses/physical-chemistry/resources/labs/pchem-thermo-spectro-traces.csv) and work on a preserved copy. Confirm **6** rows (`PC01` through `PC06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `synthetic_system` | string | Synthetic trace and system identifiers (`Synthetic-System-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `thermo-sweep` (`PC01..PC03`) and `spectro-sweep` (`PC04..PC06`) are correlated sweeps, not independent samples |
| `t1_k`, `p1_kpa`, `t2_k`, `dh_vap_kj_mol` | $\text{K}$, $\text{kPa}$, $\text{K}$, $\text{kJ/mol}$ | Reference state $(T_1, P_1)$, target $T_2$, and enthalpy of vaporization $\Delta_{\text{vap}} H$ |
| `measured_p2_kpa` | $\text{kPa}$ | Recorded vapor pressure at $T_2$ |
| `nu_e_cm1`, `nu_e_x_e_cm1`, `measured_nu_01_cm1` | $\text{cm}^{-1}$ | Harmonic wavenumber $\tilde{\nu}_e$, anharmonicity $\tilde{\nu}_e x_e$, and recorded fundamental $\tilde{\nu}_{0\to 1}$ (blank in `PC05` means unrecorded, never zero) |
| `dh_ddag_kj_mol`, `ds_ddag_j_mol_k` | $\text{kJ/mol}$, $\text{J/(mol}\cdot\text{K)}$ | Eyring activation enthalpy $\Delta H^\ddagger$ and activation entropy $\Delta S^\ddagger$ |
| `measured_k_eyring_s1` | $\text{s}^{-1}$ | Recorded rate constant $k(T_2)$ |
| `evidence_status` | string | `complete`, `eyring-rate-mismatch`, or `spectro-channel-unrecorded` |

## 3. Governing Equations

1. **Clausius–Clapeyron vapor pressure:**
   $$P_{2,\text{pred}} = P_1 \exp\left[-\frac{\Delta_{\text{vap}} H}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right)\right] \quad [\text{kPa}].$$
2. **Anharmonic Morse fundamental wavenumber:**
   $$\tilde{\nu}_{0\to 1,\text{pred}} = \tilde{\nu}_e - 2\tilde{\nu}_e x_e \quad [\text{cm}^{-1}].$$
3. **Eyring transition-state rate constant ($\kappa = 1$):**
   $$k_{\text{TST,pred}}(T_2) = \frac{k_B T_2}{h}\exp\left(\frac{\Delta S^\ddagger}{R} - \frac{\Delta H^\ddagger}{R T_2}\right) \quad [\text{s}^{-1}].$$

## 4. Worked Reconciliation of Record `PC01`

For `PC01` (`Synthetic-System-A1`, part of `thermo-sweep`):
- **Vapor pressure:** With $T_1 = 350.0\text{ K}$, $P_1 = 100.0\text{ kPa}$, $T_2 = 380.0\text{ K}$, and $\Delta_{\text{vap}} H = 38{,}000\text{ J/mol}$:
  $$P_{2,\text{pred}} = 100.0\exp\left[-\frac{38{,}000}{8.31446}\left(\frac{1}{380.0} - \frac{1}{350.0}\right)\right] = 280.360\text{ kPa}.$$
- **Anharmonic transition:** $\tilde{\nu}_{0\to 1,\text{pred}} = 1850.0 - 2(14.0) = 1822.0\text{ cm}^{-1}$.
- **Eyring rate constant:** With $\Delta H^\ddagger = 48{,}000\text{ J/mol}$ and $\Delta S^\ddagger = -35.0\text{ J/(mol}\cdot\text{K)}$ at $T_2 = 380.0\text{ K}$:
  $$k_{\text{TST,pred}} = \frac{k_B(380.0)}{h}\exp\left(\frac{-35.0}{8.31446} - \frac{48{,}000}{8.31446 \times 380.0}\right) = 2.9683 \times 10^{4}\text{ s}^{-1}.$$
  All three channels match the recorded `PC01` trace.

## 5. Analysis Sequence and Self-Check

1. Recompute $P_{2,\text{pred}}$ and $k_{\text{TST,pred}}$ for all six records (`PC01`–`PC06`). Identify why `PC04` fails kinetic reconciliation: its predicted Eyring rate is $6.0106 \times 10^{4}\text{ s}^{-1}$, exactly $4.00\times$ higher than the recorded $1.5027 \times 10^4\text{ s}^{-1}$ (consistent with a non-unit transmission factor $\kappa = 0.25$ or a pre-equilibrium shift).
2. Recompute $\tilde{\nu}_{0\to 1,\text{pred}}$ across the dataset, explicitly keeping `PC05` (`measured_nu_01_cm1`) flagged as unrecorded rather than substituting zero (which would imply a zero vibrational frequency).
3. Recognize that `PC01`–`PC03` share common base parameters within `thermo-sweep` and cannot be treated as independent statistical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic spectroscopic, equilibrium, and kinetic trace reconciliation`).

## 6. Limits and Provenance

All traces are deterministic synthetic outputs free of experimental noise, solvent effects, or tunneling corrections. No wet-lab synthesis recipe, commercial process specification, or clinical assay is represented. Original reading and CSV: CC BY 4.0, AI-assisted authoring.
