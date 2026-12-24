# Virtual Lab: Synthetic Cleanroom Particle-Decay, Blower-Door Leakage & Thermal-Envelope Calibration

## Learning aims

Theoretical equations for exponential cleanroom particle purge, power-law building leakage, and one-dimensional multilayer wall conduction describe idealized limits. Real diagnostic commissioning records always contain measurement noise, instrument dropouts (missing observations), and physical regime breakdowns—such as a bypassing HEPA seal, an unlatched exhaust damper popping open at high test pressure, or an uninsulated steel slab-edge thermal bridge. This virtual laboratory trains disciplined data reconciliation across three synthetic-original CSV datasets (`labs/cleanroom-particle-decay-synthetic.csv`, `labs/blower-door-leakage-synthetic.csv`, and `labs/thermal-envelope-uvalue-synthetic.csv`): deriving log-linear regression estimators, applying explicit physical regime gates before parameter fitting, preserving missing entries without zero-filling or silent imputation, and isolating anomalous runs quantitatively.

## Provenance and structure of the three synthetic virtual-lab datasets

All three datasets reside in the `labs/` directory and label every row `synthetic-original` to separate instructional calibration exercises cleanly from real facility commissioning certificates:

1. **Table 1 (`labs/cleanroom-particle-decay-synthetic.csv`, rows `P1`–`P6`):** Optical particle counter (OPC) time-series decay inside a $V = 60.0\ \mathrm{m^3}$ cleanroom seeded initially to $C_0 = 100{,}000\ \mathrm{particles/m^3}$ ($d \ge 0.5\ \mu\mathrm{m}$) with H14 HEPA filtration ($\eta = 0.99995$). Rows `P1`–`P3` track nominal flow $Q = 1200\ \mathrm{m^3/h}$ ($\mathrm{ACH} = 20.0\ \mathrm{h^{-1}}$) at $t = 0, 3.0, 6.0\ \mathrm{min}$; row `P4` ($t = 9.0\ \mathrm{min}$) has a blank `measured_conc_m3` cell caused by a disconnected OPC sample tube; row `P5` ($t = 12.0\ \mathrm{min}$) suffers an airflow short-circuiting and filter-seal bypass anomaly ($K_{\mathrm{mix}} = 0.55$); and row `P6` ($t = 6.0\ \mathrm{min}$) verifies faster purge at elevated flow $Q = 1800\ \mathrm{m^3/h}$ ($\mathrm{ACH} = 30.0\ \mathrm{h^{-1}}$).

2. **Table 2 (`labs/blower-door-leakage-synthetic.csv`, rows `B1`–`B6`):** Multi-point blower-door depressurization sweep on a $V = 400.0\ \mathrm{m^3}$ laboratory envelope ($\rho = 1.20\ \mathrm{kg/m^3}$) across $\Delta P = 15, 30, 50, 60\ \mathrm{Pa}$ (`B1`, `B2`, `B3`, `B6`). Row `B4` ($\Delta P = 40\ \mathrm{Pa}$) has a blank `measured_flow_m3_s` cell due to a blocked reference tube; row `B5` ($\Delta P = 85\ \mathrm{Pa}$) experiences a physical regime breakdown when an unlatched relief damper pops open, increasing effective crack area abruptly.

3. **Table 3 (`labs/thermal-envelope-uvalue-synthetic.csv`, rows `E1`–`E6`):** Steady heat-flux-meter (HFM) measurements on synthetic mineral-wool cavity walls ($R_{\mathrm{base}} = 0.40\ \mathrm{m^2\cdot K/W}$, $k_{\mathrm{ins}} = 0.040\ \mathrm{W/(m\cdot K)}$) across insulation thicknesses $0.080, 0.120, 0.160, 0.200\ \mathrm{m}$ and temperature differences $20\text{ to }30\ \mathrm{K}$ (`E1`, `E2`, `E3`, `E6`). Row `E4` has a blank `measured_flux_W_m2` cell due to flux-plate adhesive debonding; row `E5` sits directly over an uninsulated steel slab-edge thermal bridge at $0.160\ \mathrm{m}$ nominal thickness and $\Delta T = 30.0\ \mathrm{K}$, exhibiting $+50.3\%$ excess heat flux over the center-of-panel 1D prediction.

## Derivation: log-linear parameter estimation, residual diagnostics, and missing-data rules

### 1. Extracting effective purge rate $N_{\mathrm{eff}}$ and mixing factor $K_{\mathrm{mix}}$

From Module 9, well-mixed burst decay without internal generation follows $C(t) = C_0 \exp(-K_{\mathrm{mix}} N_{\mathrm{eff}} t)$. Taking natural logarithms linearizes concentration versus time (with $t$ in hours, $t_h = t_{\mathrm{min}}/60$):

$$
\ln\!\left(\frac{C(t)}{C_0}\right) = -K_{\mathrm{mix}}\,N_{\mathrm{eff}}\,t_h \implies N_{\mathrm{app}} = -\frac{1}{t_h}\ln\!\left(\frac{C(t)}{C_0}\right), \qquad K_{\mathrm{mix}} = \frac{N_{\mathrm{app}}}{\mathrm{ACH}\cdot\eta}.
$$

Comparing apparent decay rate $N_{\mathrm{app}}$ against nominal $\mathrm{ACH}\cdot\eta$ provides an immediate, dimensionless diagnostic: well-mixed intact rooms cluster tightly around $K_{\mathrm{mix}} \approx 1.00$, whereas short-circuiting or seal-bypass events collapse $K_{\mathrm{mix}}$ sharply below $0.75$ and leave normalized residuals $(C_{\mathrm{meas}} - C_{\mathrm{pred}})/C_{\mathrm{pred}}$ exceeding $+100\%$!

### 2. Log-log blower-door power-law regression for $(C, n)$

Taking natural logarithms of the blower-door leakage model $Q(\Delta P) = C (\Delta P)^n$ yields a linear regression in $(\ln \Delta P, \ln Q)$:

$$
\ln Q = \ln C + n \ln(\Delta P).
$$

Between any two valid complete pressurization points $(\Delta P_a, Q_a)$ and $(\Delta P_b, Q_b)$ inside the fixed-aperture operating regime (typically $15\text{ to }60\ \mathrm{Pa}$, below damper-opening thresholds), the point-to-point exponent and flow coefficient follow directly:

$$
n = \frac{\ln(Q_b / Q_a)}{\ln(\Delta P_b / \Delta P_a)}, \qquad C = \frac{Q_a}{(\Delta P_a)^n}.
$$

If an unlatched relief damper pops open at $\Delta P = 85\ \mathrm{Pa}$ (row `B5`), naively including that row in an ordinary least-squares log-log regression artificially inflates the fitted exponent $n$ toward $0.85$ and biases extrapolated $4\ \mathrm{Pa}$ natural infiltration downward by nearly $40\%$! Engineers therefore plot residuals versus $\Delta P$, gate out structural aperture shifts before regressing $(C, n)$, and record the excluded row explicitly with its physical cause.

### 3. Center-of-panel thermal resistance reconciliation

For a 1D wall panel of base series resistance $R_{\mathrm{base}}$ plus insulation thickness $d_{\mathrm{ins}}$ and conductivity $k_{\mathrm{ins}}$, predicted steady conductive heat flux is

$$
q''_{\mathrm{pred}} = U_{\mathrm{1D}}\,\Delta T = \frac{\Delta T}{R_{\mathrm{base}} + d_{\mathrm{ins}} / k_{\mathrm{ins}}}.
$$

Inverting measured flux gives apparent total thermal resistance $R_{\mathrm{app}} = \Delta T / q''_{\mathrm{meas}}$. Plotting $R_{\mathrm{app}}$ versus $d_{\mathrm{ins}}$ across valid center-of-panel rows yields a straight line with intercept $R_{\mathrm{base}} = 0.40\ \mathrm{m^2\cdot K/W}$ and slope $1/k_{\mathrm{ins}} = 25.0\ \mathrm{m\cdot K/W}$ ($k_{\mathrm{ins}} = 0.040\ \mathrm{W/(m\cdot K)}$). Placing a flux meter over a thermal bridge (`E5`) pulls $R_{\mathrm{app}}$ sharply below the line, quantifying the local bridge excess ratio $(q''_{\mathrm{meas}} - q''_{\mathrm{pred}})/q''_{\mathrm{pred}}$.

### 4. Strict missing-data governance

Across all three tables, rows `P4`, `B4`, and `E4` contain deliberately empty measurement fields. Sound scientific data management enforces three non-negotiable rules: (i) **never zero-fill** empty numeric cells (setting $C = 0$ or $Q = 0$ corrupts log regressions and invents fake physics); (ii) **never silently overwrite** missing cells with model predictions while labeling them "measured"; and (iii) if a model prediction is computed for a missing timestamp or pressure (for instance, predicting $C_{\mathrm{pred}}(9\ \mathrm{min})$ at `P4` or $Q_{\mathrm{pred}}(40\ \mathrm{Pa})$ at `B4`), label it explicitly as an **unverified model interpolation** separate from empirical observations.

## Fully worked example

Reconcile key rows from all three virtual-lab tables and flag every anomaly and missing observation cleanly.

1. **Table 1 — Cleanroom particle decay (`P1`–`P6`):**
   - For `P2` ($t = 3.0\ \mathrm{min} = 0.050\ \mathrm{h}$, $Q = 1200\ \mathrm{m^3/h}$, $V = 60\ \mathrm{m^3}$, $\mathrm{ACH} = 20.0\ \mathrm{h^{-1}}$, $\eta = 0.99995$): $N_{\mathrm{eff}} = 19.999\ \mathrm{h^{-1}}$, predicting
     $$
     C_{\mathrm{pred}}(3.0) = 100{,}000\,\exp(-19.999 \times 0.050) = 36{,}789.8\ \mathrm{m^{-3}},
     $$
     matching measured `36789.8` identically! Likewise `P3` ($6.0\ \mathrm{min}$) matches `13534.9` and `P6` ($\mathrm{ACH} = 30.0\ \mathrm{h^{-1}}$, $6.0\ \mathrm{min}$) gives $100{,}000\,\exp(-29.9985 \times 0.10) = 4979.5\ \mathrm{m^{-3}}$, matching `4979.5`.
   - For missing row `P4` ($9.0\ \mathrm{min}$): preserve blank as missing; the separate *unverified model estimate* is $100{,}000\,\exp(-19.999 \times 0.15) = 4979.5\ \mathrm{m^{-3}}$.
   - For anomalous row `P5` ($12.0\ \mathrm{min} = 0.200\ \mathrm{h}$, measured `11081.5`): ideal well-mixed decay predicts $1831.9\ \mathrm{m^{-3}}$. Extracting apparent decay rate gives
     $$
     N_{\mathrm{app}} = -\frac{1}{0.200}\ln\!\left(\frac{11{,}081.5}{100{,}000}\right) = 10.999\ \mathrm{h^{-1}} \implies K_{\mathrm{mix}} = \frac{10.999}{19.999} = 0.550.
     $$
     Row `P5` must be flagged as a short-circuiting/bypass regime failure and excluded from nominal $K_{\mathrm{mix}} = 1.0$ calibration!

2. **Table 2 — Blower-door leakage sweep (`B1`–`B6`):**
   - Checking `B1` ($15\ \mathrm{Pa}$, $0.2326\ \mathrm{m^3/s}$) and `B3` ($50\ \mathrm{Pa}$, $0.5086\ \mathrm{m^3/s}$):
     $$
     n = \frac{\ln(0.5086 / 0.2326)}{\ln(50 / 15)} = \frac{0.78237}{1.20397} = 0.650, \qquad C = \frac{0.5086}{50^{0.650}} = 0.0400\ \mathrm{m^3/(s\cdot Pa^{0.65})}.
     $$
     Rows `B2` ($0.3649$) and `B6` ($0.5726$) match $0.040(\Delta P)^{0.65}$ to $4$ decimal places, giving $ACH_{50} = 3600(0.5086)/400 = 4.577\ \mathrm{h^{-1}}$.
   - Missing row `B4` ($40\ \mathrm{Pa}$) stays blank (separate model interpolation: $0.040 \times 40^{0.65} = 0.4400\ \mathrm{m^3/s}$).
   - Breakdown row `B5` ($85\ \mathrm{Pa}$, measured `1.0850` vs. fixed-aperture prediction $0.040 \times 85^{0.65} = 0.7180\ \mathrm{m^3/s}$) shows $+51.1\%$ excess leakage from the unlatched relief damper popping open and is excluded from the power-law fit.

3. **Table 3 — Thermal-envelope heat-flux calibration (`E1`–`E6`):**
   - For `E3` ($d_{\mathrm{ins}} = 0.160\ \mathrm{m}$, $\Delta T = 30.0\ \mathrm{K}$): $R_{\mathrm{1D}} = 0.40 + 0.160/0.040 = 4.40\ \mathrm{m^2\cdot K/W}$, $q''_{\mathrm{pred}} = 30.0 / 4.40 = 6.818\ \mathrm{W/m^2}$ (matching `E3` identically; `E1` = $8.333$, `E2` = $7.353$, `E6` = $5.000\ \mathrm{W/m^2}$ all verify 1D conduction).
   - Row `E4` remains blank (separate model estimate: $20.0 / 3.40 = 5.882\ \mathrm{W/m^2}$).
   - Row `E5` ($0.160\ \mathrm{m}$, $\Delta T = 30.0\ \mathrm{K}$, measured `10.250 W/m^2`) exceeds `6.818 W/m^2` by $+50.3\%$, reducing apparent local resistance to $R_{\mathrm{app}} = 30.0 / 10.250 = 2.927\ \mathrm{m^2\cdot K/W}$ and isolating the slab-edge thermal bridge quantitatively.

## Regimes, identifiability notes, and scope limits

Reconciling synthetic logs verifies model consistency inside valid operating windows, yet cannot uniquely diagnose the physical mechanism behind an anomalous residual from one scalar channel alone: in Table 1, row `P5`'s slow decay ($K_{\mathrm{mix}} = 0.55$) could arise from diffuser short-circuiting, a cracked HEPA perimeter seal, or an unrecorded particle source—distinguishing those hypotheses requires targeted orthogonal probes (Module 17). All virtual-lab datasets are `synthetic-original` educational tables and carry no ISO 14644, ASTM E779, or ASHRAE commissioning authority.
