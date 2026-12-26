# Virtual Lab: Synthetic Catalytic Pellet Effectiveness, RTD Tracer & Breakthrough Calibration

## Learning aims

Textbook reaction-engineering equations assume clean, complete, single-regime measurements. Real experimental catalytic screening logs, residence-time tracer traces, and fixed-bed breakthrough campaigns are messy: autosampler syringes jam leaving missing rows, stalled recycle pumps introduce unmodeled external film starvation on large pellets, internal bypass leaks ruin single-parameter Tanks-in-Series fits, and cracked adsorbent beds cause premature breakthrough far ahead of constant-LUB plug flow. Treating every row in a CSV identically—zero-filling blank sensor dropouts or forcing a single clean model through regime-breakdown runs—corrupts every extracted kinetic and separation parameter! This virtual laboratory reconciles three `synthetic-original` CSV datasets registered in `labs/`:
1. `labs/pellet-effectiveness-synthetic.csv` (`PE1`–`PE6`): spherical catalyst pellet effectiveness sweeps across radius $R_p = 0.50$ to $5.00\ \mathrm{mm}$.
2. `labs/rtd-tracer-synthetic.csv` (`RT1`–`RT6`): pulse-tracer RTD moment and first-order conversion benchmarks across $N = 1$ to $10$ effective tanks.
3. `labs/adsorption-breakthrough-synthetic.csv` (`AB1`–`AB6`): fixed-bed breakthrough time versus column length ($L = 0.60$ to $1.80\ \mathrm{m}$) for LUB and stoichiometric capacity extraction.

Every single CSV row is explicitly labeled `synthetic-original` and belongs strictly to this personal hobby and learning open-source STEM project.

## Data governance rules and physical regime gating

Before computing a single slope, residual, or kinetic constant across any experimental table, enforce three non-negotiable engineering data-governance rules:

1. **Preserve missing measurements strictly as blank (`NaN` / empty cell):** Never replace a missing analytical value (`PE4`, `RT4`, `AB4`) with zero—zero-filling treats a lost autosampler injection or brownout as a zero reaction rate or zero breakthrough time, poisoning every mean and regression! If you evaluate a calibrated physical model at the missing row's input settings, label that value explicitly as an *unverified model interpolation*, never as empirical data.
2. **Apply explicit physical regime gates before parameter fitting:** Separate runs that satisfy the governing model's physical assumptions from diagnostic breakdown runs (`PE5`, `RT5`, `AB5`). Never silently delete anomalous rows either—report the clean calibrated fit on gated rows AND quantify the exact percentage deficit of each excluded anomaly to diagnose its physical root cause!
3. **Never confuse correlated campaign runs with independent population replicates:** All six rows inside each CSV come from one bench rig with shared calibration biases, catalyst batch, and fluid supply; treat calibration residuals as descriptive model-closure checks rather than independent statistical confidence proofs.

## Derivation: calibration equations and diagnostic deficit metrics

### 1. Catalytic pellet effectiveness sweep (`labs/pellet-effectiveness-synthetic.csv`)

In an isothermal differential catalytic reactor free of external film limitation ($\mathrm{Da}_{\mathrm{ext}} \ll 1$), observed volumetric reaction rate $r_{\mathrm{obs}}$ ($\mathrm{mol/(m^3\cdot s)}$) varies with pellet radius $R_p$ ($\mathrm{m}$) solely through the spherical Thiele modulus $\phi = R_p \sqrt{k_v / D_e}$ and exact spherical effectiveness factor (Module 4):

$$
r_{\mathrm{pred}}(R_p) = \eta(\phi)\,k_v\,C_{As}, \qquad \eta(\phi) = \frac{3}{\phi^2}\left(\phi\coth\phi - 1\right), \qquad \phi = R_p \sqrt{\frac{k_v}{D_e}}.
$$

When external film starvation strikes a large high-consumption pellet (e.g., stalled recycle velocity lowering $k_c$), the exterior surface concentration drops ($C_{As} < C_{Ab}$), causing measured rate $r_{\mathrm{meas}}$ to plunge sharply below the isothermal intraparticle-only prediction $r_{\mathrm{pred}}$. Quantify the **fractional rate deficit**:

$$
\delta_{\mathrm{def}}\ (\%) = 100\,\frac{r_{\mathrm{pred}} - r_{\mathrm{meas}}}{r_{\mathrm{pred}}}.
$$

### 2. RTD pulse-tracer Tanks-in-Series closure (`labs/rtd-tracer-synthetic.csv`)

For a closed, dead-zone-free reactor ($t_m = \tau$) obeying single-zone Tanks-in-Series hydrodynamics (Module 10), effective tank count $N$ and isothermal first-order conversion $X_{\mathrm{TIS}}$ follow directly from measured tracer moments $(t_m, \sigma^2)$ and rate constant $k$:

$$
N = \frac{t_m^2}{\sigma^2}, \qquad X_{\mathrm{TIS}}\ (\%) = 100\left[1 - \left(1 + \frac{k\,t_m}{N}\right)^{-N}\right].
$$

Whenever a reactor suffers both stagnant dead volume ($t_m < \tau$, revealing $f_{\mathrm{dead}} = 1 - t_m/\tau > 0$) and direct inlet-to-outlet short-circuit bypassing, a single-zone TIS prediction using apparent $(t_m, N)$ systematically **overpredicts** conversion because bypassed fluid exits nearly unreacted!

### 3. Fixed-bed LUB linear breakthrough calibration (`labs/adsorption-breakthrough-synthetic.csv`)

Under constant-pattern favorable adsorption at constant superficial velocity $u_s$ and feed concentration $C_0$ (Module 11), breakthrough time $t_b$ varies linearly with total bed length $L$ for all $L > L_{\mathrm{MTZ}}$:

$$
t_b(L) = \left(\frac{\rho_b\,q_0}{u_s\,C_0}\right)\,(L - \mathrm{LUB}) = m_L\,L - m_L\,\mathrm{LUB}, \qquad m_L = \frac{dt_b}{dL} = \frac{\rho_b\,q_0}{u_s\,C_0}.
$$

Measuring $t_b$ across two or more clean bed lengths $L_1, L_2$ extracts the stoichiometric capacity slope $m_L = (t_{b,2} - t_{b,1}) / (L_2 - L_1)$ ($\mathrm{h/m}$) and isolates the **Length of Unused Bed ($\mathrm{LUB}$)** directly from the horizontal intercept:

$$
\mathrm{LUB} = L_1 - \frac{t_{b,1}}{m_L}.
$$

Any row exhibiting severe negative breakthrough residual at matched $(u_s, L)$ signals mechanical bed channeling or cracked packing maldistribution rather than intrinsic isotherm loss.

## Fully worked example

Reconcile all three synthetic CSV tables row-by-row using the governing calibration equations.

1. **Pellet effectiveness calibration (`labs/pellet-effectiveness-synthetic.csv`):**
   Across all six runs, $k_v = 1.00\ \mathrm{s^{-1}}$, $D_e = 0.0100\ \mathrm{cm^2/s} = 1.00 \times 10^{-6}\ \mathrm{m^2/s}$, and $C_{As} = 10.0\ \mathrm{mol/m^3}$. Consequently $\sqrt{k_v / D_e} = \sqrt{1.00 / 10^{-6}} = 1000\ \mathrm{m^{-1}}$, making $\phi = R_p\ [\mathrm{mm}]$ numerically!
   - **Clean calibration runs `PE1`, `PE2`, `PE3`, `PE6`:**
     - `PE1` ($R_p = 0.50\ \mathrm{mm}$, $\phi = 0.50$): $\eta = 0.9837 \implies r_{\mathrm{pred}} = 9.837\ \mathrm{mol/(m^3\cdot s)}$ (matches measured $9.84$).
     - `PE2` ($R_p = 1.50\ \mathrm{mm}$, $\phi = 1.50$): $\eta = 0.8763 \implies r_{\mathrm{pred}} = 8.763\ \mathrm{mol/(m^3\cdot s)}$ (matches measured $8.76$).
     - `PE3` ($R_p = 3.00\ \mathrm{mm}$, $\phi = 3.00$): $\eta = 0.6716 \implies r_{\mathrm{pred}} = 6.716\ \mathrm{mol/(m^3\cdot s)}$ (matches measured $6.72$).
     - `PE6` ($R_p = 4.00\ \mathrm{mm}$, $\phi = 4.00$): $\eta = \frac{3}{16}(4\coth 4 - 1) = 0.5630 \implies r_{\mathrm{pred}} = 5.630\ \mathrm{mol/(m^3\cdot s)}$ (matches measured $5.63$).
   - **Missing row `PE4` ($R_p = 2.00\ \mathrm{mm}$):** Blank `measured_rate_mol_m3_s` due to autosampler syringe jam—kept strictly missing! (Unverified model interpolation would be $8.06\ \mathrm{mol/(m^3\cdot s)}$.)
   - **Breakdown row `PE5` ($R_p = 5.00\ \mathrm{mm}$, $\phi = 5.00$):** Isothermal intraparticle-only model predicts $\eta(5.00) = 0.48005$ and $r_{\mathrm{pred}} = 4.8005\ \mathrm{mol/(m^3\cdot s)}$, yet measured rate drops to $2.650\ \mathrm{mol/(m^3\cdot s)}$:
     $$
     \delta_{\mathrm{def}}(\mathrm{PE5}) = 100\,\frac{4.8005 - 2.650}{4.8005} = 44.80\%.
     $$
     Stalled recycle flow created severe external boundary-layer starvation ($C_{As} \ll C_{Ab}$), invalidating the intraparticle-only model!

2. **RTD pulse-tracer closure (`labs/rtd-tracer-synthetic.csv`):**
   Nominal $\tau = 40.0\ \mathrm{s}$, first-order rate constant $k = 0.0500\ \mathrm{s^{-1}}$ ($\mathrm{Da} = 2.00$ when $t_m = 40.0\ \mathrm{s}$):
   - **Clean single-zone runs `RT1`, `RT2`, `RT3`, `RT6`:** $N = 1, 2, 4, 10$ give exact TIS conversions $66.67\%$, $75.00\%$, $80.25\%$, and $83.85\%$, converging smoothly toward the ideal PFR ceiling $100(1 - e^{-2.0}) = 86.47\%$.
   - **Missing row `RT4` ($\sigma^2 = 200.0\ \mathrm{s^2}$, $N = 8.0$):** Blank conversion cell due to bubble detector dropout—kept strictly blank!
   - **Breakdown row `RT5` ($t_m = 28.0\ \mathrm{s}$, $\sigma^2 = 392.0\ \mathrm{s^2}$):** Dead-zone fraction is $1 - 28/40 = 30.0\%$, apparent $N = 28^2 / 392 = 2.00$, and naive single-zone TIS predicts $100(1 - (1 + 1.40/2)^{-2}) = 65.40\%$—yet measured conversion is only $51.20\%$ ($-14.20\ \mathrm{pp}$ deficit!) because $20\%$ direct inlet-to-outlet short-circuit bypass invalidates single-zone TIS!

3. **Fixed-bed breakthrough LUB extraction (`labs/adsorption-breakthrough-synthetic.csv`):**
   With $\rho_b = 500\ \mathrm{kg/m^3}$, $q_0 = 80.0\ \mathrm{mg/g}$, $C_0 = 50.0\ \mathrm{mg/L}$, and $u_s = 8.00\ \mathrm{m/h}$:
   - From clean rows `AB1` ($L = 0.60\ \mathrm{m}, t_b = 40.00\ \mathrm{h}$), `AB2` ($1.00\ \mathrm{m}, 80.00\ \mathrm{h}$), `AB3` ($1.40\ \mathrm{m}, 120.00\ \mathrm{h}$), and `AB6` ($1.80\ \mathrm{m}, 160.00\ \mathrm{h}$):
     $$
     m_L = \frac{120.00 - 40.00}{1.40 - 0.60} = 100.0\ \mathrm{h/m}, \qquad \mathrm{LUB} = 0.60 - \frac{40.00}{100.0} = 0.200\ \mathrm{m}.
     $$
   - Missing row `AB4` ($L = 1.20\ \mathrm{m}$) stays blank (power brownout); breakdown row `AB5` ($L = 1.00\ \mathrm{m}$, measured $t_b = 52.00\ \mathrm{h}$ vs. predicted $80.00\ \mathrm{h}$, $-35.0\%$ deficit) exposes cracked-packing wall channeling!

## Regimes, assumptions, and non-operational scope boundaries

These three virtual-lab datasets isolate single failure mechanisms cleanly for pedagogical calibration practice; real bench reactors frequently experience *coupled* anomalies (such as simultaneous external film starvation and internal thermal runaway, or chromatographic tracer adsorption masking dead volume). Furthermore, fitting deterministic residuals on four gated rows does not establish statistical reproducibility across independent catalyst synthesis batches. All three CSV files and exercises in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no analytical laboratory accreditation, catalyst vendor qualification, industrial plant approval, PE stamp, academic credit, or HR credentialing**.
