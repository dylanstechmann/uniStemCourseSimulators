# Virtual Lab: VNA S₁₁ De-Embedding, Smith-Chart Matching & Cascaded LNA Noise Calibration

## Learning aims

Textbook RF formulas present an artificially spotless laboratory where every SMA connector torques cleanly, every lumped inductor stays pure below its self-resonant frequency, and every Y-factor noise diode fires without a glitch. On an actual RF test bench, SOLT open-standard connector torque drops out mid-sweep leaving empty data cells, a directional coupler forward-power diode opens thermally, an ENR noise-source bias rail trips, a single loose SMA center pin injects an uncalibrated $+170\%$ reflection spike, pushing a wound matching coil past its **Self-Resonant Frequency (SRF)** collapses matching efficiency by $-42.4\%$, and unmodeled local-oscillator phase-noise reciprocal mixing or adjacent-channel blocking doubles apparent cascaded noise factor! Feeding raw CSV logs blindly into curve fits—zero-filling blank dropouts or fitting clean linear formulas across broken physical regimes—ruins every extracted parameter. This virtual laboratory reconciles three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/vna-s11-deembedding-synthetic.csv` (`VN1`–`VN6`): 1-port VNA round-trip coaxial attenuation de-embedding across real and complex loads.
2. `labs/smith-matching-vswr-synthetic.csv` (`SM1`–`SM6`): lumped step-down L-network matching efficiency limited by finite inductor unloaded $Q_u$.
3. `labs/cascaded-lna-noise-synthetic.csv` (`NF1`–`NF6`): three-stage Friis receiver noise factor across pre-LNA passive loss $L_0$, LNA $(F_1, G_1)$, and downstream IF stage $F_2$.

Every row is explicitly labeled `synthetic-original` and belongs strictly to this personal hobby and learning open-source STEM project.

## Data governance rules and physical regime gating

Before computing a single closure residual, summary metric, or diagnostic anomaly across any RF instrumentation table, enforce three non-negotiable data-governance rules:

1. **Preserve missing sensor dropouts strictly blank (`NaN` / empty cell):** Rows `VN4` (VNA SOLT open-standard torque dropout), `SM4` (directional coupler forward-power diode fault), and `NF4` (ENR noise-source bias supply open circuit) deliberately leave their measured column empty. **Never replace blank cells with `0.0`!** Zero-filling `VN4` falsely claims a miraculous $|\Gamma_{\mathrm{in}}| = 0$ perfect $50\ \Omega$ match; zero-filling `SM4` invents a dead short; zero-filling `NF4` reports an unphysical $F_{\mathrm{cas}} = 0$ noise factor violating thermodynamics ($F \ge 1$)! Evaluating a calibrated model at `*4` inputs is permitted ONLY when clearly labeled an *unverified model interpolation*, never as measured empirical data.
2. **Apply explicit physical regime gates before closure verification:** Cleanly separate regime-breakdown anomalies (`VN5`, `SM5`, `NF5`) from valid baseline calibration runs (`*1`, `*2`, `*3`, `*6`). Never silently erase breakdown rows either—confirm tight algebraic closure on the gated calibration rows AND quantify the exact fractional excess or deficit of each breakdown row to identify its physical root cause!
3. **Never mistake sequential single-bench runs for independent multi-laboratory replicates:** All six rows inside each CSV share the same NanoVNA calibration kit, directional coupler calibration factor, and ENR noise source excess-noise ratio; near-zero residuals prove deterministic algebraic consistency rather than independent multi-facility reproducibility.

## Derivation: reconciliation equations and diagnostic anomaly metrics

### 1. One-port VNA coax round-trip de-embedding (`labs/vna-s11-deembedding-synthetic.csv`)

A complex load $Z_L = R_L + j X_L$ terminating a uniform $Z_0 = 50.0\ \Omega$ cable of length $\ell$ and one-way attenuation constant $\alpha$ ($\mathrm{m^{-1}} = \mathrm{Np/m}$) produces load reflection magnitude $|\Gamma_L|$. Because both the incident wave traveling toward the load AND the reflected wave returning to the VNA test port experience attenuation $e^{-\alpha\ell}$, measured input reflection magnitude obeys the **round-trip attenuation law** (Modules 2 and 5):

$$
|\Gamma_L| = \frac{\sqrt{(R_L - Z_0)^2 + X_L^2}}{\sqrt{(R_L + Z_0)^2 + X_L^2}}, \qquad |\Gamma_{\mathrm{in,pred}}| = |\Gamma_L|\,\exp(-2\,\alpha\,\ell).
$$

When an uncalibrated mechanical fault—such as a loose SMA connector center-pin gap or uncompensated residual directivity error—adds a large extraneous reflection ahead of the cable, measured $|\Gamma_{\mathrm{in,meas}}|$ jumps sharply above $|\Gamma_{\mathrm{in,pred}}|$ with **fractional reflection excess**:

$$
\delta_\Gamma\ (\%) = 100\,\frac{|\Gamma_{\mathrm{in,meas}}| - |\Gamma_{\mathrm{in,pred}}|}{|\Gamma_{\mathrm{in,pred}}|}.
$$

### 2. Finite-$Q_u$ L-network matching efficiency (`labs/smith-matching-vswr-synthetic.csv`)

For a lossless-capacitor, finite-inductor-$Q_u$ step-down L-network transforming purely resistive load $R_L > Z_0$ down to $Z_0 = 50.0\ \Omega$, required matching quality factor $Q_m$ and predicted power transmission efficiency $\eta_{m,\mathrm{pred}}$ obey (Module 4):

$$
Q_m = \sqrt{\frac{R_L}{Z_0} - 1}, \qquad \eta_{m,\mathrm{pred}}\ (\%) = \frac{100}{1 + Q_m / Q_u}.
$$

If the operating frequency climbs past the physical coil's **Self-Resonant Frequency ($\mathrm{SRF}$)**, inter-winding parasitic capacitance turns the nominal inductor into a lossy capacitive shunt, breaking the lumped model and collapsing measured efficiency with **fractional efficiency deficit**:

$$
\delta_\eta\ (\%) = 100\,\frac{\eta_{m,\mathrm{pred}} - \eta_{m,\mathrm{meas}}}{\eta_{m,\mathrm{pred}}}.
$$

### 3. Three-stage Friis cascaded LNA noise factor (`labs/cascaded-lna-noise-synthetic.csv`)

With room-temperature ($T_0 = 290\ \mathrm{K}$) passive pre-LNA coax/filter loss $L_0 \ge 1$ driving an LNA ($F_1, G_1$) and downstream mixer/IF stage ($F_2$), linear thermal Friis theory predicts (Module 10):

$$
F_{\mathrm{cas,pred}} = L_0\left(F_1 + \frac{F_2 - 1}{G_1}\right).
$$

If unmodeled local-oscillator (LO) phase-noise reciprocal mixing (Module 11) or strong adjacent-channel blocker gain compression elevates the output noise floor, measured $F_{\mathrm{cas,meas}}$ surges above $F_{\mathrm{cas,pred}}$ with **fractional noise-factor excess**:

$$
\delta_F\ (\%) = 100\,\frac{F_{\mathrm{cas,meas}} - F_{\mathrm{cas,pred}}}{F_{\mathrm{cas,pred}}}.
$$

## Fully worked example

Reconcile all eighteen rows across the three `synthetic-original` virtual-lab CSV files step by step.

1. **VNA $S_{11}$ round-trip de-embedding (`labs/vna-s11-deembedding-synthetic.csv`):**
   - **Clean calibration runs `VN1`, `VN2`, `VN3`, `VN6`:**
     - `VN1` ($R_L = 100, X_L = 0, \alpha = 0.10, \ell = 1.00$): $|\Gamma_L| = 0.3333$, $|\Gamma_{\mathrm{in}}| = 0.3333\,e^{-0.20} = 0.2729$ (matches CSV `0.2729`).
     - `VN2` ($R_L = 150, X_L = 0, \alpha = 0.05, \ell = 2.00$): $|\Gamma_L| = 0.5000$, $|\Gamma_{\mathrm{in}}| = 0.5000\,e^{-0.20} = 0.4094$ (matches CSV `0.4094`).
     - `VN3` ($R_L = 50, X_L = 50, \alpha = 0.15, \ell = 1.00$): $|\Gamma_L| = 0.4472$, $|\Gamma_{\mathrm{in}}| = 0.4472\,e^{-0.30} = 0.3313$ (matches CSV `0.3313`).
     - `VN6` ($R_L = 150, X_L = 50, \alpha = 0.10, \ell = 1.00$):

$$
|\Gamma_L|(\mathrm{VN6}) = \frac{\sqrt{100^2 + 50^2}}{\sqrt{200^2 + 50^2}} = \frac{111.803}{206.155} = 0.54233, \qquad |\Gamma_{\mathrm{in}}|(\mathrm{VN6}) = 0.54233\,e^{-0.20} = 0.4440,
$$

       matching CSV `0.4440` identically! *(Repeat check with $R_L = 100, X_L = 50, \alpha = 0.12, \ell = 1.00$: $|\Gamma_L| = 0.44721$, $|\Gamma_{\mathrm{in}}| = 0.44721\,e^{-0.24} = 0.3518$.)*
   - **Missing row `VN4`:** Blank `measured_gamma_in` due to SOLT open-standard torque dropout—preserved strictly blank!
   - **Breakdown row `VN5` ($R_L = 75, X_L = 0, \alpha = 0.10, \ell = 1.00$):** Clean formula predicts $|\Gamma_L| = 0.2000$ and $|\Gamma_{\mathrm{in,pred}}| = 0.16375$, yet measured reflection jumps to `0.4421`—a **$+170.0\%$ excess** caused by an uncalibrated loose SMA connector pin gap!

2. **Smith-chart / L-network efficiency (`labs/smith-matching-vswr-synthetic.csv`):**
   - **Clean calibration runs `SM1`, `SM2`, `SM3`, `SM6`:** Exact closure to $0.01\%$: `SM1` ($Q_m = 2.000, Q_u = 16.0 \implies 88.89\%$), `SM2` ($Q_m = 3.000, Q_u = 24.0 \implies 88.89\%$), `SM3` ($Q_m = 3.000, Q_u = 15.0 \implies 83.33\%$), and `SM6` ($R_L = 850\ \Omega \implies Q_m = 4.000, Q_u = 20.0 \implies 83.33\%$).
   - **Missing row `SM4`:** Blank `measured_eta_pct` due to directional coupler diode fault—preserved strictly blank!
   - **Breakdown row `SM5` ($R_L = 500, Q_m = 3.000, Q_u = 15.0$):** Clean lumped model predicts $\eta_{\mathrm{pred}} = 83.33\%$, yet CSV `measured_eta_pct` plunges to `48.00%`:

$$
\delta_\eta(\mathrm{SM5}) = 100\,\frac{83.333 - 48.00}{83.333} = 42.40\%\text{ deficit!}
$$

     This severe $-42.4\%$ collapse flags an inductor driven beyond its **self-resonant frequency (SRF)**!

3. **Cascaded LNA noise calibration (`labs/cascaded-lna-noise-synthetic.csv`):**
   - **Clean calibration runs `NF1`, `NF2`, `NF3`, `NF6`:** Exact Friis closure: `NF1` ($1.980$), `NF2` ($1.550$), `NF3` ($3.150$), and `NF6` ($L_0 = 1.40, F_1 = 1.30, G_1 = 25.0, F_2 = 8.50$):

$$
F_{\mathrm{cas}}(\mathrm{NF6}) = 1.40\left(1.30 + \frac{8.50 - 1.0}{25.0}\right) = 1.40\,(1.30 + 0.300) = 2.240,
$$

     matching CSV `2.2400` identically!
   - **Missing row `NF4`:** Blank due to ENR bias supply open circuit—preserved strictly blank!
   - **Breakdown row `NF5` ($L_0 = 1.25, F_1 = 1.40, G_1 = 20.0, F_2 = 6.00$):** Clean linear Friis predicts $F_{\mathrm{pred}} = 1.25(1.40 + 0.25) = 2.0625$, yet measured $F_{\mathrm{cas}}$ leaps to `4.5375`:

$$
\delta_F(\mathrm{NF5}) = 100\,\frac{4.5375 - 2.0625}{2.0625} = +120.0\%\text{ excess!}
$$

     This $+120\%$ excess identifies unmodeled LO phase-noise reciprocal mixing or adjacent-channel blocker compression outside the linear Friis thermal model.

## Regimes, assumptions, and non-regulatory scope boundaries

Real RF benches frequently encounter overlapping simultaneous anomalies—such as VNA calibration drift occurring on the same afternoon as connector mechanical fatigue (audited rigorously in Module 17). All three CSV tables and reconciliation procedures in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational tools (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no NIST metrology accreditation, FCC/ITU RF authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD EMC certification, PE stamp, university academic credit, or HR credentialing**.
