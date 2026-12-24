# Virtual Lab: Synthetic Microchannel Hydraulic Resistance, Droplet Scaling & Mixing Calibration

## Purpose

This virtual laboratory integrates single-phase Hagen-Poiseuille hydraulics, two-phase droplet microfluidics, and advection-diffusion/Taylor-Aris mass transport into a single reproducible quantitative audit. All three supporting tables are original synthetic datasets explicitly tagged `synthetic-original`; they do not come from any commercial microfluidic device, clinical assay, or accredited metrology laboratory. Your goal is to reconcile observed numbers against first-principles derivations, diagnose regime breakdowns, preserve missing observations without silent imputation, and document which physical parameters remain non-identifiable from scalar measurements alone.

## Dataset map

Three separate CSV tables in `labs/` support the workbook:

1. `labs/microchannel-pressure-flow-synthetic.csv` contains six rectangular-channel flow records (`M1` through `M6`). Columns are `run_id`, `data_status`, `width_um`, `height_um`, `length_mm`, `viscosity_mPa_s`, `flow_rate_uL_min`, `measured_dP_Pa`, `density_kg_m3`, and `notes`. Runs `M1`, `M2`, `M3`, and `M6` lie cleanly inside the rigid-wall Stokes regime ($Re < 3$). Run `M4` intentionally leaves `height_um` and `measured_dP_Pa` blank and must remain un-imputed. Run `M5` pushes $1200\ \mu\mathrm{L/min}$ through a $100\ \mu\mathrm{m} \times 80\ \mu\mathrm{m}$ channel ($Re = 222.2$), where convective inertia and entrance losses invalidate the pure Stokes Poiseuille law.
2. `labs/droplet-tjunction-scaling-synthetic.csv` contains six T-junction droplet runs (`D1` through `D6`) in a $w = 100\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$ main channel with continuous mineral oil ($\mu_c = 5.0\ \mathrm{mPa\cdot s}$, $\gamma = 0.025\ \mathrm{N/m}$). Runs `D1`, `D2`, `D3`, and `D5` sweep $Q_d / Q_c$ from $0.25$ to $2.0$ at $Ca = 0.00267$ (squeezing regime). Run `D4` intentionally leaves `droplet_length_um` and `generation_freq_Hz` blank (missing optical frames). Run `D6` jumps to $Q_c = 180\ \mu\mathrm{L/min}$ ($Ca = 0.120$), entering the dripping-to-jetting transition where Garstecki's squeezing scaling fails.
3. `labs/diffusion-mixing-gradient-synthetic.csv` contains five Y-channel co-flow transport runs (`G1` through `G5`, $w = 100\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $D = 500\ \mu\mathrm{m^2/s}$) spanning $U = 0.5\text{–}4.0\ \mathrm{mm/s}$. Run `G4` leaves `mixing_length_mm` and `taylor_aris_deff_um2_s` blank so learners practice non-imputation and independent prediction without mislabeling predictions as observations.

## Derivation: three coupled verification equations

### 1. Finite-aspect-ratio Stokes pressure drop and Reynolds screening

For every channel row with complete dimensions ($h \le w$), convert to SI units ($Q = Q_{\mu\mathrm{L/min}} \times 10^{-9} / 60\ \mathrm{m^3/s}$, $\mu = \mu_{\mathrm{mPa\cdot s}} \times 10^{-3}\ \mathrm{Pa\cdot s}$) and evaluate both the Reynolds number and finite-aspect-ratio hydraulic resistance:

$$
Re = \frac{2\rho Q}{\mu(w + h)}, \qquad R_{h,\mathrm{rect}} = \frac{12\mu L}{w h^3 \left(1 - 0.630\,\frac{h}{w}\right)}, \qquad \Delta P_{\mathrm{pred}} = R_{h,\mathrm{rect}} Q.
$$

Compute the fractional residual $(\Delta P_{\mathrm{meas}} - \Delta P_{\mathrm{pred}}) / \Delta P_{\mathrm{pred}}$ and wall shear stress $\tau_w = 6\mu Q / (w h^2)$. Always verify $Re \lesssim 10$ before interpreting $\Delta P_{\mathrm{meas}} / Q$ as a pure Stokes hydraulic resistance.

### 2. Squeezing-regime T-junction slope fitting and Capillary-number gate

From the oil flow rate $Q_c$, compute $U_c = Q_c / (wh)$ and the Capillary number $Ca = \mu_c U_c / \gamma$. Only for low-$Ca$ rows ($Ca \lesssim 0.01$) with non-missing `droplet_length_um`, regress the dimensionless plug length against flow-rate ratio $\phi_Q = Q_d / Q_c$:

$$
\frac{L_d}{w} = 1 + \alpha\,\frac{Q_d}{Q_c}, \qquad f_d = \frac{Q_d}{L_d w h}.
$$

Any row with $Ca > 0.05$ must be excluded from the squeezing regression and flagged as a regime transition rather than averaged into $\alpha$.

### 3. Péclet mixing length and parallel-plate Taylor-Aris dispersion

For each co-flow speed $U$ in Table 3, compute width-based $Pe = U w / D$, height-based $Pe_h = U h / D$, half-width diffusive mixing length, and parallel-plate Taylor-Aris effective axial diffusivity:

$$
L_{\mathrm{mix}} = \frac{U (w/2)^2}{2D} = \frac{Pe\,w}{8}, \qquad D_{\mathrm{eff}} = D\left(1 + \frac{Pe_h^2}{210}\right).
$$

Notice the contrasting exponents: $L_{\mathrm{mix}}$ scales linearly with $U$ ($Pe^1$), whereas shear-enhanced axial dispersion $D_{\mathrm{eff}} - D$ scales quadratically with $U$ ($Pe_h^2$).

## Fully worked example

Reconcile one complete row and one failure/missing row across each table:

1. **Table 1 — Baseline `M1` vs. inertial breakdown `M5`:**
   - For `M1` ($w = 200\ \mu\mathrm{m}$, $h = 50\ \mu\mathrm{m}$, $L = 20\ \mathrm{mm}$, $\mu = 1.00\ \mathrm{mPa\cdot s}$, $Q = 10.0\ \mu\mathrm{L/min} = 1.667 \times 10^{-10}\ \mathrm{m^3/s}$): $h/w = 0.25$, $1 - 0.630(0.25) = 0.8425$, $R_{h,\mathrm{rect}} = 1.1395 \times 10^{13}\ \mathrm{Pa\cdot s/m^3} = 189.91\ \mathrm{Pa\cdot min/\mu L}$, predicting $\Delta P = 1899.11\ \mathrm{Pa}$ (exact match to `measured_dP_Pa`), with $Re = 1.333$ and $\tau_w = 2.000\ \mathrm{Pa}$.
   - For `M5` ($w = 100\ \mu\mathrm{m}$, $h = 80\ \mu\mathrm{m}$, $L = 10\ \mathrm{mm}$, $Q = 1200\ \mu\mathrm{L/min} = 2.00 \times 10^{-8}\ \mathrm{m^3/s}$): $Re = 2(1000)(2.00 \times 10^{-8}) / [1.0 \times 10^{-3}(1.80 \times 10^{-4})] = 222.2 \gg 10$. The rigid Stokes formula predicts $\Delta P_{\mathrm{pred}} = 94{,}506\ \mathrm{Pa}$, whereas the synthetic observation is $138{,}400\ \mathrm{Pa}$ ($+46.4\%$ excess!) because entrance momentum acceleration and inertial dissipation invalidate linear creeping flow.
   - For `M4`, `height_um` and `measured_dP_Pa` are blank: preserve as missing and never substitute zero or interpolate silently.

2. **Table 2 — Squeezing fit (`D1`, `D2`, `D3`, `D5`) vs. jetting breakdown (`D6`):**
   - For `D1` through `D5`, $U_c = (4.0 \times 10^{-9}/60)/(1.0 \times 10^{-4} \times 5.0 \times 10^{-5}) = 0.01333\ \mathrm{m/s}$ and $Ca = (5.0 \times 10^{-3})(0.01333)/0.025 = 0.00267 \ll 0.01$. Using `D1` ($Q_d/Q_c = 0.25$, $L_d/w = 1.30$) and `D5` ($Q_d/Q_c = 2.00$, $L_d/w = 3.40$) gives exact slope
     $$
     \alpha = \frac{3.40 - 1.30}{2.00 - 0.25} = \frac{2.10}{1.75} = 1.20.
     $$
   - For `D4` ($Q_d/Q_c = 1.50$), the missing observation stays blank in the data record; a separately labeled *model prediction* gives $L_{d,\mathrm{pred}} = 100(1 + 1.20 \times 1.50) = 280.0\ \mu\mathrm{m}$ and $f_{d,\mathrm{pred}} = 71.43\ \mathrm{Hz}$, never recorded as measured data.
   - For `D6`, $Ca = 0.120 > 0.10$; the measured droplet length $68.0\ \mu\mathrm{m}$ sits $45\%$ below the invalid squeezing prediction ($124\ \mu\mathrm{m}$), confirming transition out of squeezing.

3. **Table 3 — Mixing length and Taylor-Aris broadening (`G1`–`G5`):**
   - Comparing `G1` ($U = 0.5\ \mathrm{mm/s}$, $L_{\mathrm{mix}} = 1.25\ \mathrm{mm}$, $D_{\mathrm{eff}} = 6452\ \mu\mathrm{m^2/s}$) to `G5` ($U = 4.0\ \mathrm{mm/s}$, an $8\times$ speed increase): $L_{\mathrm{mix}}$ rises exactly $8\times$ to $10.00\ \mathrm{mm}$, whereas the Taylor-Aris shear term $D_{\mathrm{eff}} - D$ jumps $8^2 = 64\times$ (from $5952$ to $380{,}952\ \mu\mathrm{m^2/s}$!). Row `G4` remains blank in the table, with a clearly separated model estimate $L_{\mathrm{mix,pred}} = 7.50\ \mathrm{mm}$ and $D_{\mathrm{eff,pred}} = 214{,}786\ \mu\mathrm{m^2/s}$.

## Preserving missing values, regimes, and scope limits

Every reconciliation memo must keep measured values, missing blanks (`M4`, `D4`, `G4`), regime-flagged exclusions (`M5`, `D6`), and model-based estimates strictly distinct. Never zero-fill blank cells or fold high-$Re$/high-$Ca$ breakdown rows into linear fits. Equally important, note what these three tables *cannot* identify: a single $(\Delta P, Q)$ match cannot separate a $-2\%$ height error from a $+6\%$ viscosity shift, nor can a single-channel droplet length prove constant interfacial tension under dynamic surfactant depletion. All virtual-lab datasets are synthetic-original and formative only, providing no accredited metrology, GMP qualification, or clinical device verification.
