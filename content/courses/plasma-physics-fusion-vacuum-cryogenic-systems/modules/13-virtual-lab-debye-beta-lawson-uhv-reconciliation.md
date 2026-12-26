# Virtual Lab: Debye/MHD Beta Scaling, Lawson Energy Balance & UHV Pump-Down Reconciliation

## Learning aims

Clean textbook formulas hide the gritty diagnostic reality of plasma experiments and vacuum engineering campaigns. On real tokamaks and laboratory UHV test stands, diamagnetic flux-loop integrators saturate during transient spikes, bolometer shutters trip mid-discharge, hot-cathode ionization-gauge filaments burn out leaving blank log cells, intense neutral-beam fast ions inject anisotropic pressure far above isotropic thermal $2 n_e k_B T$, sputtered high-$Z$ tungsten dust triggers massive radiative line-loss collapses, and a single scratched copper ConFlat gasket admits an unseen air leak that dwarfs wall outgassing! Blindly feeding every CSV row into a regression—zero-filling blank dropouts or forcing an idealized model across broken physical regimes—destroys every calibration constant. This virtual laboratory reconciles three `synthetic-original` CSV tables stored in `labs/`:
1. `labs/debye-beta-scaling-synthetic.csv` (`DB1`–`DB6`): Debye shielding length ($\lambda_D$) and diamagnetic plasma beta ($\beta_t$) across density, temperature, and toroidal field sweeps.
2. `labs/lawson-energy-balance-synthetic.csv` (`LB1`–`LB6`): steady-state D–T fusion gain $Q$ closure across density, confinement time $\tau_E$, $Z_{\mathrm{eff}}$, and plasma volume $V_p$.
3. `labs/uhv-pumpdown-outgassing-synthetic.csv` (`VP1`–`VP6`): baked 316L chamber outgassing-limited base pressure ($P_{\mathrm{base}}$) across series pump speed $S_p$ and duct conductance $C_{\mathrm{duct}}$.

Every row is strictly labeled `synthetic-original` and belongs solely to this personal hobby and learning open-source STEM project.

## Data governance rules and physical regime gating

Before computing a single model prediction, residual, or summary across any experimental CSV dataset, enforce three strict data-governance principles:

1. **Preserve missing measurements strictly blank (`NaN` / empty cell):** Rows `DB4` (diamagnetic flux-loop integrator saturation), `LB4` (bolometer shutter interlock fault), and `VP4` (Bayard–Alpert ionization-gauge filament burnout) intentionally leave their measured output blank. Never replace a missing sensor reading with `0.0`—zero-filling treats a lost channel as zero plasma pressure, zero fusion gain, or absolute zero vacuum pressure! Evaluating a calibrated equation at `DB4`, `LB4`, or `VP4` inputs is acceptable ONLY when labeled explicitly as an *unverified model interpolation*, never as measured empirical data.
2. **Apply explicit physical regime gates before closure auditing:** Isolate regime-breakdown anomalies (`DB5`, `LB5`, `VP5`) cleanly from well-behaved baseline calibration runs (`*1`, `*2`, `*3`, `*6`). Never silently delete breakdown rows either—compute the clean closure on gated rows AND report the exact fractional excess or deficit of each anomaly to diagnose its root physical mechanism!
3. **Never mistake sequential campaign shots for independent population replicates:** All six rows inside each CSV share common apparatus calibration offsets, diagnostic gain factors, and vessel wall conditioning; tight closure residuals confirm deterministic algebraic consistency, not independent multi-facility reproducibility.

## Derivation: reconciliation equations and diagnostic anomaly metrics

### 1. Debye length and isotropic thermal beta (`labs/debye-beta-scaling-synthetic.csv`)

For a quasineutral isothermal D–T plasma ($T_e = T_i = T$, $n_e = n_{20} \times 10^{20}\ \mathrm{m^{-3}}$, $k_B T = 10^3 e T_{\mathrm{keV}}$) in toroidal magnetic field $B$, Debye length $\lambda_D$ and isotropic thermal beta $\beta_{t,\mathrm{th}}$ obey (Modules 1 and 5):

$$
\lambda_D\ (\mu\mathrm{m}) = 10^6\,\sqrt{\frac{\varepsilon_0\,(10^3\,e\,T_{\mathrm{keV}})}{n_e\,e^2}}, \qquad \beta_{t,\mathrm{th}}\ (\%) = 100\,\frac{2\mu_0\,(2\,n_e\,10^3\,e\,T_{\mathrm{keV}})}{B^2}.
$$

When high-power neutral-beam injection (NBI) adds an unmodeled anisotropic fast-ion perpendicular pressure component $p_{\mathrm{fast},\perp}$, a diamagnetic loop measures total pressure $p_{\mathrm{tot}} > 2 n_e k_B T$, yielding a positive **anisotropic beta excess**:

$$
\delta_\beta\ (\%) = 100\,\frac{\beta_{\mathrm{meas}} - \beta_{t,\mathrm{th}}}{\beta_{t,\mathrm{th}}}.
$$

### 2. Steady-state D–T Lawson $Q$ closure (`labs/lawson-energy-balance-synthetic.csv`)

With low-$Z$ carbon surrogate $Z_{\mathrm{imp}} = 6$ giving fuel dilution $f_{\mathrm{DT}} = (6 - Z_{\mathrm{eff}})/5$, steady-state bremsstrahlung-plus-transport closure predicts (Module 8):

$$
W_{\mathrm{th}} = \frac{3}{2}\,(2\,n_e\,10^3\,e\,T_{\mathrm{keV}})\,V_p \times 10^{-6}\ (\mathrm{MJ}), \qquad P_{\mathrm{trans}} = \frac{W_{\mathrm{th}}}{\tau_E},
$$

$$
P_{\mathrm{fus}} = \frac{1}{4}\,(f_{\mathrm{DT}}\,n_e)^2\,\langle\sigma v\rangle\,E_{\mathrm{DT}}\,V_p \times 10^{-6}\ (\mathrm{MW}), \qquad P_{\mathrm{Br}} = 5.35 \times 10^{-37}\,Z_{\mathrm{eff}}\,n_e^2\,\sqrt{T_{\mathrm{keV}}}\,V_p \times 10^{-6}\ (\mathrm{MW}),
$$

$$
P_{\mathrm{aux,pred}} = P_{\mathrm{trans}} + P_{\mathrm{Br}} - 0.20\,P_{\mathrm{fus}}, \qquad Q_{\mathrm{pred}} = \frac{P_{\mathrm{fus}}}{P_{\mathrm{aux,pred}}}.
$$

If an unmodeled core high-$Z$ tungsten line-radiation burst $P_{\mathrm{line,W}} > 0$ enters the energy balance, actual required auxiliary power jumps to $P_{\mathrm{aux,meas}} = P_{\mathrm{aux,pred}} + P_{\mathrm{line,W}}$, collapsing measured $Q_{\mathrm{meas}}$ sharply with **fractional $Q$ deficit**:

$$
\delta_Q\ (\%) = 100\,\frac{Q_{\mathrm{pred}} - Q_{\mathrm{meas}}}{Q_{\mathrm{pred}}}.
$$

### 3. Series conductance and UHV base-pressure closure (`labs/uhv-pumpdown-outgassing-synthetic.csv`)

Converting series effective pumping speed from $\mathrm{L/s}$ to $\mathrm{m^3/s}$ ($1\ \mathrm{m^3/s} = 1000\ \mathrm{L/s}$), leak-free baked wall outgassing predicts (Module 10):

$$
S_{\mathrm{eff}}\ (\mathrm{L/s}) = \frac{S_p\,C_{\mathrm{duct}}}{S_p + C_{\mathrm{duct}}}, \qquad P_{\mathrm{base,pred}}\ (\mu\mathrm{Pa}) = \frac{q_{\mathrm{out},\mu\mathrm{Pa\cdot m/s}}\,A_{\mathrm{wall}}}{S_{\mathrm{eff}}\ [\mathrm{L/s}] \times 10^{-3}}.
$$

When an unsealed ConFlat flange introduces an external air leak $Q_{\mathrm{leak}} > 0$, measured pressure jumps above $P_{\mathrm{base,pred}}$, allowing direct calculation of the hidden leak rate:

$$
Q_{\mathrm{leak}}\ (\mu\mathrm{Pa\cdot m^3/s}) = \left(P_{\mathrm{base,meas}} - P_{\mathrm{base,pred}}\right)\,S_{\mathrm{eff}}\ [\mathrm{m^3/s}].
$$

## Fully worked example

Reconcile all eighteen rows across the three `synthetic-original` virtual-lab CSV files using CODATA constants ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $\varepsilon_0 = 8.85418781 \times 10^{-12}\ \mathrm{F/m}$, $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}$, $E_{\mathrm{DT}} = 17.6\ \mathrm{MeV}$).

1. **Debye & MHD beta scaling (`labs/debye-beta-scaling-synthetic.csv`):**
   - **Clean calibration runs `DB1`, `DB2`, `DB3`, `DB6`:**
     - `DB1` ($n_{20} = 1.00$, $T = 10.0\ \mathrm{keV}$, $B = 6.00\ \mathrm{T}$): $\lambda_D = 74.34\ \mu\mathrm{m}$, $\beta_{t,\mathrm{th}} = 2.237\%$ (matches CSV `2.237`).
     - `DB2` ($n_{20} = 1.50$, $T = 12.0\ \mathrm{keV}$, $B = 7.00\ \mathrm{T}$): $\lambda_D = 66.49\ \mu\mathrm{m}$, $\beta_{t,\mathrm{th}} = 2.958\%$ (matches CSV `2.958`).
     - `DB3` ($n_{20} = 1.80$, $T = 15.0\ \mathrm{keV}$, $B = 9.00\ \mathrm{T}$): $\lambda_D = 67.86\ \mu\mathrm{m}$, $\beta_{t,\mathrm{th}} = 2.684\%$ (matches CSV `2.684`).
     - `DB6` ($n_{20} = 2.00$, $T = 12.0\ \mathrm{keV}$, $B = 8.00\ \mathrm{T}$): $\lambda_D = 57.58\ \mu\mathrm{m}$, and

$$
\beta_{t,\mathrm{th}}(\mathrm{DB6}) = 100\,\frac{2(4\pi \times 10^{-7})\left[2(2.00 \times 10^{20})(12{,}000)(1.60218 \times 10^{-19})\right]}{(8.00)^2} = 3.020\%,
$$

       matching CSV `3.020` identically!
   - **Missing row `DB4`:** Blank `measured_beta_pct` due to integrator saturation—kept strictly blank! (Unverified thermal interpolation would be $2.287\%$.)
   - **Breakdown row `DB5` ($n_{20} = 1.60$, $T = 14.0\ \mathrm{keV}$, $B = 7.50\ \mathrm{T}$):** Thermal formula predicts $\beta_{t,\mathrm{th}} = 3.207\%$, yet measured diamagnetic beta hits $4.650\%$—an excess of $\delta_\beta = 100(4.650 - 3.207)/3.207 = +45.0\%$ driven by unmodeled anisotropic NBI fast-ion pressure!

2. **Lawson energy balance (`labs/lawson-energy-balance-synthetic.csv`):**
   - **Clean calibration runs `LB1`, `LB2`, `LB3`, `LB6`:** Exact model $Q_{\mathrm{pred}}$ matches CSV `measured_q` to $0.001$: `LB1` ($6.443$), `LB2` ($11.552$), `LB3` ($18.837$), and `LB6` ($32.011$)!
   - **Missing row `LB4`:** Blank `measured_q` due to bolometer shutter interlock—kept strictly blank! (Unverified interpolation would be $7.481$.)
   - **Breakdown row `LB5` ($n_{20} = 1.80$, $T = 14.0\ \mathrm{keV}$, $\tau_E = 1.15\ \mathrm{s}$, $Z_{\mathrm{eff}} = 1.50$, $V_p = 140.0\ \mathrm{m^3}$):** Clean bremsstrahlung-only balance yields $P_{\mathrm{fus}} = 621.63\ \mathrm{MW}$, $P_\alpha = 124.33\ \mathrm{MW}$, $P_{\mathrm{trans}} = 147.46\ \mathrm{MW}$, $P_{\mathrm{Br}} = 13.62\ \mathrm{MW}$, $P_{\mathrm{aux,pred}} = 36.75\ \mathrm{MW}$, and $Q_{\mathrm{pred}} = 16.915$—yet CSV `measured_q` plunges to $9.910$:

$$
\delta_Q(\mathrm{LB5}) = 100\,\frac{16.915 - 9.910}{16.915} = 41.41\%\text{ deficit!}
$$

     Inverting $P_{\mathrm{aux,meas}} = 621.63 / 9.910 = 62.73\ \mathrm{MW}$ isolates the hidden tungsten line-radiation burst $P_{\mathrm{line,W}} = 62.73 - 36.75 = +25.98 \approx +26.0\ \mathrm{MW}$!

3. **UHV pump-down & outgassing (`labs/uhv-pumpdown-outgassing-synthetic.csv`):**
   - **Clean runs `VP1`, `VP2`, `VP3`, `VP6`:** `VP1` ($S_{\mathrm{eff}} = 200\ \mathrm{L/s}, P_{\mathrm{base}} = 2.000\ \mu\mathrm{Pa}$), `VP2` ($250\ \mathrm{L/s}, 3.000\ \mu\mathrm{Pa}$), `VP3` ($200\ \mathrm{L/s}, 6.000\ \mu\mathrm{Pa}$), and `VP6` ($S_p = 600$, $C_{\mathrm{duct}} = 400 \implies S_{\mathrm{eff}} = 240.0\ \mathrm{L/s} = 0.240\ \mathrm{m^3/s}$):

$$
P_{\mathrm{base}}(\mathrm{VP6}) = \frac{(0.20\ \mu\mathrm{Pa\cdot m/s})(6.00\ \mathrm{m^2})}{0.240\ \mathrm{m^3/s}} = 5.000\ \mu\mathrm{Pa}.
$$

   - **Missing row `VP4`:** Blank due to ion-gauge filament burnout—kept strictly blank!
   - **Breakdown row `VP5`:** Identical clean geometry to `VP3` ($S_{\mathrm{eff}} = 0.200\ \mathrm{m^3/s}$, $P_{\mathrm{base,pred}} = 6.000\ \mu\mathrm{Pa}$), yet measured pressure spikes $+180.0\%$ to $16.800\ \mu\mathrm{Pa}$, quantifying the copper ConFlat flange air leak directly:

$$
Q_{\mathrm{leak}}(\mathrm{VP5}) = (16.800 - 6.000)\,(0.200) = 2.160\ \mu\mathrm{Pa\cdot m^3/s},
$$

     nearly double the entire $1.20\ \mu\mathrm{Pa\cdot m^3/s}$ chamber wall outgassing load!

## Regimes, assumptions, and non-operational scope boundaries

Real tokamak and UHV campaigns frequently experience simultaneous overlapping anomalies—such as a tungsten influx coinciding with degraded confinement, or an ion-gauge calibration drift masking a small ConFlat leak—requiring residual gas analyzers (RGA) and spectroscopy (revisited in Module 17). All three CSV files and reconciliation procedures in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no laboratory metrology accreditation, nuclear or reactor licensing, ASME vacuum-vessel certification, PE stamp, university academic credit, or HR credentialing**.
