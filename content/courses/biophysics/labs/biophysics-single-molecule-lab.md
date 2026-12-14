# Virtual Lab: Single-Molecule Optical Trap, FRET Histogram, and Force-Rupture Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Biophysics (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every construct, photon count, variance, corner frequency, and rupture parameter in [single-molecule-traces.csv](/api/v1/courses/biophysics/resources/labs/single-molecule-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, wet-lab calibration procedure, or clinical diagnostic claim.

## 1. Experimental Question and Learning Objectives

Single-molecule biophysics combines mechanical force probes (optical traps), nanometer-scale optical rulers (single-molecule FRET), and kinetic barrier assays (Bell constant-force unbinding). When multiple channels are recorded simultaneously on synthetic tethered constructs `SM01` through `SM06`, how do we verify whether optical trap calibration is self-consistent, invert photon counts into donor–acceptor distances while preserving missing channels, and predict force-accelerated bond lifetimes?

By completing this virtual lab, you will:
1. Recompute optical trap stiffness from both thermal equipartition variance ($k_{\text{equip}}$) and Stokes–Lorentzian power-spectrum corner frequency ($k_{\text{PSD}}$), flagging calibration mismatches.
2. Calculate idealized FRET efficiency ($E$) and inter-dye separation ($r$) from donor and acceptor photon counts while preserving missing-channel unknowns rather than imputing zero.
3. Compute Bell-model force-accelerated dissociation rates $k_{\text{off}}(F)$ and mean lifetimes $\tau(F)$ and reconcile multi-channel evidence boundaries across synthetic records.

## 2. Dataset and Data Dictionary

Download [single-molecule-traces.csv](/api/v1/courses/biophysics/resources/labs/single-molecule-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`SM01` through `SM06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_construct` | string | Synthetic record and construct identifiers (`Fictional-Tether-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `kbt_pn_nm` | $\text{pN}\cdot\text{nm}$ | Stipulated thermal energy ($4.114\text{ pN}\cdot\text{nm}$ at $298.0\text{ K}$) |
| `viscosity_mpa_s`, `bead_radius_nm` | $\text{mPa}\cdot\text{s}$, $\text{nm}$ | Synthetic buffer viscosity ($0.89\text{ mPa}\cdot\text{s}$) and spherical bead radius $a$ |
| `trap_var_nm2`, `corner_freq_hz` | $\text{nm}^2$, $\text{Hz}$ | Position variance $\langle \Delta x^2 \rangle$ and Lorentzian PSD corner frequency $f_c$ |
| `donor_photons`, `acceptor_photons` | counts | Synthetic photon counts ($I_D, I_A$); blank in `SM05` means unrecorded |
| `r0_nm` | $\text{nm}$ | Stipulated Förster radius $R_0$ ($\gamma_{\text{FRET}} = 1$, $\kappa^2 = 2/3$ assumed) |
| `k0_per_s`, `x_dagger_nm`, `applied_force_pn` | $\text{s}^{-1}$, $\text{nm}$, $\text{pN}$ | Bell zero-force off-rate $k_0$, transition distance $x^\ddagger$, and constant pulling force $F$ |
| `evidence_status` | string | `complete`, `variance-psd-mismatch`, or `fret-channel-unrecorded` |

## 3. Governing Equations and Unit Conversions

1. **Equipartition trap stiffness:**
   $$k_{\text{equip}} = \frac{k_B T}{\langle \Delta x^2 \rangle} \quad [\text{pN/nm}].$$
2. **Stokes drag and PSD trap stiffness:** Convert viscosity from $\text{mPa}\cdot\text{s}$ to $\text{pN}\cdot\text{s/nm}^2$ using $1\text{ mPa}\cdot\text{s} = 10^{-3}\text{ Pa}\cdot\text{s} = 10^{-9}\text{ pN}\cdot\text{s/nm}^2$. Then:
   $$\gamma = 6\pi \eta a \quad [\text{pN}\cdot\text{s/nm}], \qquad k_{\text{PSD}} = 2\pi \gamma f_c \quad [\text{pN/nm}].$$
3. **FRET efficiency and distance (when both photon channels exist):**
   $$E = \frac{I_A}{I_D + I_A}, \qquad r = R_0 \left(\frac{1 - E}{E}\right)^{1/6} \quad [\text{nm}].$$
4. **Bell constant-force rupture rate and lifetime:**
   $$k_{\text{off}}(F) = k_0 \exp\!\left(\frac{F x^\ddagger}{k_B T}\right) \quad [\text{s}^{-1}], \qquad \tau(F) = \frac{1}{k_{\text{off}}(F)} \quad [\text{s}].$$

## 4. Worked Reconciliation of Record `SM01`

For `SM01` (`Fictional-Tether-A1`):
- **Equipartition stiffness:** $k_{\text{equip}} = \frac{4.114}{82.28} = 0.05000\text{ pN/nm}$.
- **PSD stiffness:** $\eta = 0.89 \times 10^{-9}\text{ pN}\cdot\text{s/nm}^2$, $a = 500\text{ nm}$, so $\gamma = 6\pi (0.89 \times 10^{-9})(500) = 8.3881 \times 10^{-6}\text{ pN}\cdot\text{s/nm}$. Multiplying by $2\pi f_c = 2\pi(948.7)$ yields $k_{\text{PSD}} = 0.05000\text{ pN/nm}$. Exact agreement confirms calibration consistency.
- **FRET:** $E = \frac{400}{600 + 400} = 0.400$, giving $r = 5.40 \left(\frac{0.600}{0.400}\right)^{1/6} = 5.40 (1.5)^{1/6} = 5.778\text{ nm}$.
- **Bell rupture:** $k_{\text{off}}(12.0\text{ pN}) = 0.080 \exp\!\left(\frac{12.0 \times 0.60}{4.114}\right) = 0.080 \times 5.7553 = 0.4604\text{ s}^{-1}$, so $\tau = 2.172\text{ s}$.

## 5. Analysis Sequence and Self-Check

1. Recompute $k_{\text{equip}}$ and $k_{\text{PSD}}$ for all six rows (`SM01`–`SM06`). Identify why `SM04` fails consistency ($k_{\text{equip}} = 0.0400\text{ pN/nm}$ vs. $k_{\text{PSD}} = 0.1000\text{ pN/nm}$: a $2.5\times$ excess variance pointing to low-frequency drift or tether compliance rather than laser power change).
2. Recompute $E$ and $r$ for all rows with recorded photon channels (`SM01`–`SM04`, `SM06`), and leave `SM05` explicitly marked as unrecorded rather than substituting zero photons.
3. Recompute $k_{\text{off}}(F)$ and $\tau(F)$ for all six rows and compare rupture lifetimes against trap relaxation times $\tau_{\text{trap}} = 1/(2\pi f_c)$.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: single-molecule optical trap, FRET, and Bell rupture`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero experimental noise, zero optical crosstalk, ideal $\gamma_{\text{FRET}} = 1$, and isotropic $\kappa^2 = 2/3$. This lab supplies no laser-alignment instruction, optical safety procedure, sample preparation, or clinical interpretation. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
