# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes the verified outputs for `assignments/capstone-candidates.csv`. It lays out every arithmetic step and unit conversion so learners can audit their own spreadsheets or Python scripts independently. This material is part of an AI-assisted personal hobby and learning project; it is unreviewed, formative-only, and strictly non-operational. Passing these five algebraic screens confers zero cleanroom chemical/HF-handling safety authorization, foundry tape-out sign-off, laser/electrical safety certification, academic credit, or HR credentialing.

## Screening thresholds summary

Every candidate represents a synthetic integrated open-hardware fluorescence-microscopy CMOS-photodiode, readout MOSFET, and silicon-MEMS microfluidic cantilever sensor die evaluated at $T = 300\ \mathrm{K}$ ($E_{\mathrm{Si}} = 169{,}000\ \mathrm{MPa}$, $\rho_{\mathrm{Si}} = 2329\ \mathrm{kg/m^3}$, $hc/q = 1239.842\ \mathrm{eV\cdot nm}$, $q = 1.60218 \times 10^{-19}\ \mathrm{C}$). The five synthetic teaching screens are:

1. **Link 1 — Photodiode imaging SNR:** $\mathrm{SNR}_{\mathrm{px}} = N_s / \sqrt{N_s + N_d + \sigma_{\mathrm{read}}^2} \ge 20.0$, where $\mathcal{R} = \mathrm{EQE}\,\lambda_{\mathrm{nm}} / 1239.842$, $N_s = \mathcal{R}\,P_{\mathrm{opt}}\,t_{\mathrm{int}} / q$, and $N_d = I_{\mathrm{dark}}\,t_{\mathrm{int}} / q$.
2. **Link 2 — Readout MOSFET saturation drive:** $V_{DS} \ge V_{GS} - V_{th} > 0$ **and** $I_{D,\mathrm{sat}} = \frac{1}{2} k_n (V_{GS} - V_{th})^2 (1 + \lambda_c V_{DS}) \ge 150.0\ \mu\mathrm{A}$.
3. **Link 3 — Photolithography resolution and depth of focus:** $R_{\min} = k_1 \lambda_{\mathrm{litho}} / \mathrm{NA} \le \mathrm{CD}_{\mathrm{req}}$ ($400.0\ \mathrm{nm}$) **and** $\mathrm{DOF} = k_2 \lambda_{\mathrm{litho}} / \mathrm{NA}^2 \ge \mathrm{topo}_{\mathrm{req}}$ ($600.0\ \mathrm{nm}$).
4. **Link 4 — Silicon MEMS cantilever stiffness and natural frequency:** $k_{\mathrm{mems}} = E_{\mathrm{Si}} w t^3 / (4 L^3) \le 25.0\ \mathrm{N/m}$ **and** $f_0 = \frac{1.8751^2}{2\pi} (t / L^2) \sqrt{E_{\mathrm{Si}} / (12 \rho_{\mathrm{Si}})} \ge 15.0\ \mathrm{kHz}$.
5. **Link 5 — Wafer Murphy die yield and synthetic unit cost:** $Y_M = 100 \times \left((1 - e^{-A_d D_0}) / (A_d D_0)\right)^2 \ge 55.0\%$ **and** $C_{\mathrm{good}} = C_{\mathrm{wafer}} / (N_{\mathrm{gross}} Y_M / 100) \le 25.0\ \mathrm{CU/die}$.

## Rehearsal candidate R_DEV_1

Inputs: $P_{\mathrm{opt}} = 0.040\ \mathrm{pW}$, $\lambda = 532\ \mathrm{nm}$, $\mathrm{EQE} = 0.75$, $t_{\mathrm{int}} = 20.0\ \mathrm{ms}$, $I_{\mathrm{dark}} = 0.0020\ \mathrm{pA}$, $\sigma_{\mathrm{read}} = 6.0\ e^-$; $k_n = 400.0\ \mu\mathrm{A/V^2}$, $V_{GS} = 1.60\ \mathrm{V}$, $V_{th} = 0.60\ \mathrm{V}$, $\lambda_c = 0.05\ \mathrm{V}^{-1}$, $V_{DS} = 2.00\ \mathrm{V}$; $\lambda_{\mathrm{litho}} = 365\ \mathrm{nm}$, $\mathrm{NA} = 0.50$, $k_1 = k_2 = 0.50$; $w = 40.0\ \mu\mathrm{m}$, $t = 4.0\ \mu\mathrm{m}$, $L = 200.0\ \mu\mathrm{m}$; $A_d = 0.50\ \mathrm{cm}^2$, $D_0 = 0.50\ \mathrm{cm}^{-2}$, $N_{\mathrm{gross}} = 300$, $C_{\mathrm{wafer}} = 2400\ \mathrm{CU}$.

- **Link 1 (Photodiode SNR):** Responsivity $\mathcal{R} = 0.75 \times 532 / 1239.842 = 0.3218\ \mathrm{A/W}$. Photocurrent $I_{\mathrm{ph}} = 0.3218 \times 0.040\ \mathrm{pW} = 0.01287\ \mathrm{pA}$. Over $t_{\mathrm{int}} = 0.020\ \mathrm{s}$, signal electrons $N_s = 1606.9\ e^-$ and dark electrons $N_d = 249.7\ e^-$:
  $$
  \mathrm{SNR}_{\mathrm{px}} = \frac{1606.9}{\sqrt{1606.9 + 249.7 + 36.0}} = \frac{1606.9}{43.50} = 36.94 \quad (\text{pass}, \ge 20.0).
  $$
- **Link 2 (MOSFET saturation drive):** Overdrive $V_{GS} - V_{th} = 1.00\ \mathrm{V} \le V_{DS} = 2.00\ \mathrm{V}$ (saturation confirmed):
  $$
  I_{D,\mathrm{sat}} = \frac{1}{2}(400.0)(1.00)^2(1 + 0.05 \times 2.00) = 220.00\ \mu\mathrm{A} \quad (\text{pass}, \ge 150.0\ \mu\mathrm{A}).
  $$
- **Link 3 (Lithography resolution & DOF):**
  $$
  R_{\min} = \frac{0.50 \times 365}{0.50} = 365.0\ \mathrm{nm} \ (\le 400), \qquad \mathrm{DOF} = \frac{0.50 \times 365}{0.50^2} = 730.0\ \mathrm{nm} \ (\ge 600) \quad (\text{pass}).
  $$
- **Link 4 (MEMS cantilever):** Ratio $t / L = 0.0200$, $t / L^2 = 100\ \mathrm{m}^{-1}$, and $\sqrt{E_{\mathrm{Si}} / (12 \rho_{\mathrm{Si}})} = 2459.0\ \mathrm{m/s}$:
  $$
  k_{\mathrm{mems}} = \frac{(1.69 \times 10^{11})(40 \times 10^{-6})(0.0200)^3}{4} = 13.52\ \mathrm{N/m} \ (\le 25), \qquad f_0 = 0.55959(100)(2459.0) = 137.61\ \mathrm{kHz} \ (\ge 15) \quad (\text{pass}).
  $$
- **Link 5 (Murphy yield & unit cost):** Defect product $A_d D_0 = 0.250$, giving $(1 - e^{-0.250}) / 0.250 = 0.88480$:
  $$
  Y_M = 100 \times (0.88480)^2 = 78.29\% \ (\ge 55\%), \qquad C_{\mathrm{good}} = \frac{2400}{300 \times 0.78287} = 10.22\ \mathrm{CU/die} \ (\le 25.0) \quad (\text{pass}).
  $$

`R_DEV_1` satisfies all five synthetic teaching screens with balanced electro-optical, mechanical, and economic margins.

## Rehearsal candidate R_DEV_2

Inputs differing from `R_DEV_1`: $\mathrm{EQE} = 0.72$, $I_{\mathrm{dark}} = 0.0030\ \mathrm{pA}$; $k_n = 220.0\ \mu\mathrm{A/V^2}$, $V_{GS} = 1.50\ \mathrm{V}$; $\mathrm{NA} = 0.80$; $A_d = 1.00\ \mathrm{cm}^2$, $D_0 = 0.80\ \mathrm{cm}^{-2}$, $N_{\mathrm{gross}} = 160$, $C_{\mathrm{wafer}} = 2800\ \mathrm{CU}$.

- **Link 1 (Photodiode SNR):** $N_s = 1542.6\ e^-$, $N_d = 374.5\ e^-$, giving $\mathrm{SNR}_{\mathrm{px}} = 1542.6 / \sqrt{1953.1} = 34.91$ (**pass**).
- **Link 2 (MOSFET drive):** Overdrive $0.90\ \mathrm{V} \le V_{DS} = 2.00\ \mathrm{V}$, $I_{D,\mathrm{sat}} = 0.5(220.0)(0.81)(1.10) = 98.01\ \mu\mathrm{A}$ (**fails**, $< 150.0\ \mu\mathrm{A}$).
- **Link 3 (Lithography):** $R_{\min} = 182.5 / 0.80 = 228.1\ \mathrm{nm}$ (passes CD $\le 400$), but $\mathrm{DOF} = 182.5 / 0.64 = 285.2\ \mathrm{nm}$ (**fails**, $< 600\ \mathrm{nm}$ because $\mathrm{NA} = 0.80$ collapses focus quadratically!).
- **Link 4 (MEMS):** Same beam dimensions as `R_DEV_1`: $k_{\mathrm{mems}} = 13.52\ \mathrm{N/m}$, $f_0 = 137.61\ \mathrm{kHz}$ (**pass**).
- **Link 5 (Yield & cost):** $A_d D_0 = 0.800 \implies Y_M = 100 \times ((1 - e^{-0.80}) / 0.80)^2 = 47.38\%$ (**fails**, $< 55\%$) and $C_{\mathrm{good}} = 2800 / (160 \times 0.4738) = 36.93\ \mathrm{CU/die}$ (**fails**, $> 25.0$).

`R_DEV_2` passes photodiode SNR and MEMS mechanics yet fails MOSFET drive, lithography DOF, and wafer yield/cost, demonstrating why every physical link must be reported separately.

## Candidate dataset summary

| Candidate | $\mathrm{SNR}_{\mathrm{px}}$ | $I_{D,\mathrm{sat}}$ ($\mu\mathrm{A}$) | $R_{\min}$ ($\mathrm{nm}$) | $\mathrm{DOF}$ ($\mathrm{nm}$) | $k_{\mathrm{mems}}$ ($\mathrm{N/m}$) | $f_0$ ($\mathrm{kHz}$) | $Y_M$ (%) | $C_{\mathrm{good}}$ (CU/die) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_DEV_1 | 12.16 | 226.80 | 365.0 | 730.0 | 11.43 | 113.72 | 40.29 | 46.09 | snr, yield_cost |
| P_DEV_2 | 39.05 | 267.91 | 351.0 | 674.9 | 12.17 | 137.61 | 83.75 | 8.78 | none |
| P_DEV_3 | 36.06 | 209.00 | 434.5 | 1034.6 | 0.11 | 11.01 | 80.89 | 8.89 | litho, mems |
| P_DEV_4 | 37.22 | 105.60 | 365.0 | 730.0 | 68.45 | 206.41 | 76.44 | 26.17 | mosfet, mems, yield_cost |

## Scope and limitations reminder

Only `R_DEV_1` (rehearsal) and `P_DEV_2` (evaluation) satisfy all five synthetic screens. Notice how `P_DEV_4` passes Murphy yield ($76.44\% \ge 55\%$) yet still fails Link 5 because its $5600\ \mathrm{CU}$ wafer cost pushes $C_{\mathrm{good}}$ to $26.17\ \mathrm{CU/die} > 25.0$. Passing an algebraic desktop audit never constitutes cleanroom HF/chemical safety authorization, foundry tape-out sign-off, laser/electrical safety certification, or academic credentialing.
