# Integrative Biofabrication Construct-Fidelity Dossier — Worked Example

This separate worked example verifies every Link 1 through Link 5 calculation for rehearsal rows `R_BIOFAB_1` and `R_BIOFAB_2` and summarizes the evaluation screening verdicts for `P_BIOFAB_1` through `P_BIOFAB_4` from `data/biofab-dossier-candidates-synthetic.csv`. All figures are strictly `synthetic-original` computational teaching benchmarks from an AI-assisted personal hobby and learning open-source STEM project (unreviewed, formative-only, non-clinical, non-implant, and non-GMP).

## Rehearsal Row 1: `R_BIOFAB_1` (ALL PASS)

- **Link 1 (Network Swelling & Mesh):** $\phi_2 = 0.125 \implies Q = 8.00$, $\phi_2^{1/3} = 0.500$, $Q^{1/3} = 2.00$.
  $$
  G_{\mathrm{sw}} = \frac{(1{,}100)(8.31446)(310.15)}{40.0}\,(0.500) = 35{,}458\ \mathrm{Pa} \ge 5{,}000\ \mathrm{Pa}\quad (\text{PASS}),
  $$
  $$
  \xi = (2.00)(8.00) = 16.00\ \mathrm{nm}, \qquad \frac{D_g}{D_0} = \left(1 - \frac{4.00}{16.00}\right)e^{-1/7} = 0.6502 = 65.02\% \ge 40.0\%\quad (\text{PASS}).
  $$
- **Link 2 (Extrusion Rheology):** $\dot{\gamma}_{\mathrm{app}} = 4(0.80)/(\pi \times 0.200^3) = 127.32\ \mathrm{s^{-1}}$, Rabinowitsch factor $1.250 \implies \dot{\gamma}_w = 159.15\ \mathrm{s^{-1}}$.
  $$
  \tau_w = 180.0 + (12.0)\sqrt{159.15} = 331.4\ \mathrm{Pa} \le 1{,}200\ \mathrm{Pa}, \qquad \mathrm{SF}_{\mathrm{slump}} = \frac{180.0}{(1{,}050)(9.81)(0.010)} = 1.748 \ge 1.25\quad (\text{PASS}).
  $$
- **Link 3 (DLP Working Curve):** $E_0 = (200.0)(1.40) = 280.0\ \mathrm{J/m^2}$.
  $$
  C_d = 90.0\ln\!\left(\frac{280.0}{120.0}\right) = 76.26\ \mu\mathrm{m}, \qquad \frac{C_d}{h_{\mathrm{layer}}} = \frac{76.26}{50.0} = 1.525 \in [1.20, 1.80]\quad (\text{PASS}).
  $$
- **Link 4 (Vascular Oxygen & Shrinkage):** $D_{\mathrm{O2}} = 2.00 \times 10^{-9}\ \mathrm{m^2/s}$.
  $$
  L_{\mathrm{O2}} = \sqrt{\frac{2(2.00 \times 10^{-9})(0.200)}{0.0200}} = 200.0\ \mu\mathrm{m} \ge 150.0\ \mu\mathrm{m}, \qquad s_{\mathrm{lin}} = 0.950 \ge 0.900\quad (\text{PASS}).
  $$
- **Link 5 (Synthetic Economics):**
  $$
  C_{\mathrm{cap}} = 6{,}000\ \mathrm{CU} \le 8{,}000\ \mathrm{CU}, \qquad C_{\mathrm{construct}} = \frac{6{,}000}{200} + 18.0 = 48.00\ \mathrm{CU} \le 60.0\ \mathrm{CU}\quad (\text{PASS}).
  $$

## Rehearsal Row 2: `R_BIOFAB_2` (FAILS Links 2, 3, and 5)

- **Link 1:** Identical to `R_BIOFAB_1` ($G_{\mathrm{sw}} = 35{,}458\ \mathrm{Pa}$, $D_g / D_0 = 65.02\%$ — PASS).
- **Link 2:** Narrower nozzle $R_{\mathrm{noz}} = 0.150\ \mathrm{mm}$ and higher flow $Q = 1.50\ \mathrm{mm^3/s}$ push $\dot{\gamma}_{\mathrm{app}} = 565.88\ \mathrm{s^{-1}}$ and $\dot{\gamma}_w = 707.36\ \mathrm{s^{-1}}$, yielding $\tau_w = 240.0 + (45.0)\sqrt{707.36} = 1{,}436.8\ \mathrm{Pa} > 1{,}200\ \mathrm{Pa}$ (**FAIL**; $\mathrm{SF}_{\mathrm{slump}} = 2.330$).
- **Link 3:** Unattenuated $D_p = 220.0\ \mu\mathrm{m}$ at $E_0 = (200.0)(1.60) = 320.0\ \mathrm{J/m^2}$ yields $C_d = 215.78\ \mu\mathrm{m}$ and $C_d / h_{\mathrm{layer}} = 4.316 > 1.80$ (**FAIL** — severe print-through clogging!).
- **Link 4:** $L_{\mathrm{O2}} = 200.0\ \mu\mathrm{m} \ge 150.0\ \mu\mathrm{m}$, $s_{\mathrm{lin}} = 0.940 \ge 0.900$ (PASS).
- **Link 5:** $C_{\mathrm{cap}} = 9{,}600\ \mathrm{CU} > 8{,}000\ \mathrm{CU}$ and $C_{\mathrm{construct}} = 9{,}600 / 160 + 22.0 = 82.00\ \mathrm{CU} > 60.0\ \mathrm{CU}$ (**FAIL**).

## Evaluation Candidate Summary (`P_BIOFAB_1`–`P_BIOFAB_4`)

| Candidate | $G_{\mathrm{sw}}$ (Pa) | $D_g/D_0$ (%) | $\tau_w$ (Pa) | $\mathrm{SF}_{\mathrm{slump}}$ | $C_d / h$ | $L_{\mathrm{O2}}$ ($\mu\mathrm{m}$) | $s_{\mathrm{lin}}$ | $C_{\mathrm{construct}}$ (CU) | Failed Links |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `P_BIOFAB_1` | 154,724 | 34.92 | 386.6 | 2.039 | 1.541 | 200.0 | 0.850 | 52.00 | Link 1 (mesh), Link 4 (shrinkage) |
| `P_BIOFAB_2` | 42,365 | 66.29 | 322.2 | 1.618 | 1.488 | 200.0 | 0.960 | 44.00 | **NONE (UNIQUE ALL-PASS)** |
| `P_BIOFAB_3` | 31,518 | 65.02 | 221.2 | 0.769 | 0.723 | 200.0 | 0.950 | 47.00 | Link 2 (slump), Link 3 (undercure) |
| `P_BIOFAB_4` | 37,324 | 65.02 | 341.4 | 1.845 | 1.525 | 141.4 | 0.940 | 75.00 | Link 4 (hypoxia), Link 5 (amortization) |
