# Virtual Lab: Synthetic EIS Nyquist Fitting, Galvanostatic Cycling Fade & PEM Polarization Calibration

## Learning aims

Real electrochemical diagnostics rarely arrive as pristine textbook equations: impedance analyzers drop frequency points, battery cyclers experience telemetry blackouts, cold-room fast charging breaks gentle SEI power laws, and gas-bubble blanketing bends electrolyzer polarization curves away from simple Tafel lines. This virtual laboratory integrates electrochemical impedance spectroscopy (Module 5), parabolic SEI capacity fade (Module 8), and PEM water-electrolysis polarization (Module 10) into a unified quantitative audit across three synthetic datasets. Your goals are to extract physical model parameters from verified rows, flag regime-breakdown points quantitatively, preserve missing cells without silent zero-filling or disguised imputation, and articulate which underlying physical mechanisms remain unidentifiable from scalar table entries alone.

## Dataset map and synthetic provenance

Three original CSV files in `labs/` support this laboratory, with every row explicitly tagged `synthetic-original` (zero third-party experimental data are imported, and no commercial battery, electrolyzer, or accredited metrology laboratory is represented):

1. `labs/eis-randles-nyquist-synthetic.csv` records six synthetic frequency points (`E1` through `E6`) collected at $3.30\ \mathrm{V}$ DC bias and $298.15\ \mathrm{K}$ across $10{,}000\ \mathrm{Hz}$ down to $0.10\ \mathrm{Hz}$. Columns are `run_id`, `data_status`, `frequency_Hz`, `z_real_ohm`, `neg_z_imag_ohm`, `dc_bias_V`, `temp_K`, and `notes`. Rows `E1`, `E2`, `E3`, and `E5` trace a pure kinetic Randles semicircle ($R_s = 0.0250\ \Omega$, $R_{\mathrm{ct}} = 0.0750\ \Omega$, $C_{\mathrm{dl}} = 0.0200\ \mathrm{F}$). Row `E4` ($53.05\ \mathrm{Hz}$) intentionally leaves `z_real_ohm` and `neg_z_imag_ohm` blank and must remain un-imputed. Row `E6` ($0.10\ \mathrm{Hz}$) enters the semi-infinite Warburg diffusion tail ($\sigma_W = 0.040\ \Omega\cdot\mathrm{s}^{-1/2}$), where a pure kinetic RC semicircle fails severely.
2. `labs/cycling-capacity-fade-synthetic.csv` records six synthetic $100.0\ \mathrm{A\cdot h}$ stationary LFP cycling checkpoints (`C1` through `C6`) from $N = 100$ to $3600$ cycles. Columns are `run_id`, `data_status`, `cycle_count_N`, `temp_K`, `c_rate_per_h`, `nominal_cap_Ah`, `measured_cap_Ah`, `soh_pct`, and `notes`. Rows `C1`, `C2`, `C3`, and `C5` operate at benign $298.15\ \mathrm{K}$ and $0.50\mathrm{C}$, obeying exact parabolic SEI fade $Q_{\mathrm{loss}} = k_{\mathrm{cyc}}\sqrt{N}$. Row `C4` ($N = 1600$) leaves `measured_cap_Ah` and `soh_pct` blank due to missing check-up telemetry. Row `C6` ($N = 3600$) jumps to cold high-rate charging ($268.15\ \mathrm{K}$, $2.00\mathrm{C}$), triggering a non-parabolic lithium-plating knee ($74.00\%$ SOH).
3. `labs/pem-polarization-curve-synthetic.csv` records five synthetic PEM water-electrolyzer operating points (`P1` through `P5`) at $333.15\ \mathrm{K}$ from $0.20$ to $2.00\ \mathrm{A/cm^2}$. Columns are `run_id`, `data_status`, `current_density_A_cm2`, `temp_K`, `E_rev_V`, `ASR_ohm_cm2`, `cell_voltage_V`, `hhv_efficiency_pct`, and `notes`. Rows `P1`, `P2`, and `P3` follow the exact Tafel-plus-ohmic voltage law ($E_{\mathrm{rev}} = 1.230\ \mathrm{V}$, $b = 0.070\ \mathrm{V/dec}$, $i_0 = 1.0 \times 10^{-5}\ \mathrm{A/cm^2}$, $R_{\mathrm{ASR}} = 0.180\ \Omega\cdot\mathrm{cm^2}$). Row `P4` ($1.50\ \mathrm{A/cm^2}$) leaves `cell_voltage_V` and `hhv_efficiency_pct` blank. Row `P5` ($2.00\ \mathrm{A/cm^2}$) adds $+0.150\ \mathrm{V}$ of two-phase gas-bubble mass-transport overpotential.

## Derivation: three coupled verification and regime-gating equations

### 1. Randles semicircle inversion and Warburg regime gate

For every complete high-to-mid-frequency EIS row (`E1`, `E2`, `E3`, `E5`), angular frequency is $\omega = 2\pi f$ and the pure kinetic Randles semicircle obeys

$$
Z'(\omega) = R_s + \frac{R_{\mathrm{ct}}}{1 + (\omega R_{\mathrm{ct}} C_{\mathrm{dl}})^2}, \qquad -Z''(\omega) = \frac{\omega R_{\mathrm{ct}}^2 C_{\mathrm{dl}}}{1 + (\omega R_{\mathrm{ct}} C_{\mathrm{dl}})^2}.
$$

Extracting $R_s$ from the high-frequency real intercept ($f \gg f^*$), measuring semicircle diameter $R_{\mathrm{ct}} = 2(-Z''_{\max})$ at the summit frequency $f^*$ (row `E3`), and inverting $\omega^* R_{\mathrm{ct}} C_{\mathrm{dl}} = 1$ recovers the double-layer capacitance directly:

$$
C_{\mathrm{dl}} = \frac{1}{2\pi f^* R_{\mathrm{ct}}}.
$$

At ultra-low frequency ($f \ll f^*$, where pure RC predicts $-Z'' \to 0$ and $Z' \to R_s + R_{\mathrm{ct}}$), any row exhibiting both excess $Z' - (R_s + R_{\mathrm{ct}}) > 0$ and rising $-Z''$ along a $\sim 45^\circ$ diagonal diagnoses semi-infinite Warburg diffusion $Z_W(\omega) = \sigma_W \omega^{-1/2}(1 - j)$ and must be excluded from pure RC semicircle fitting.

### 2. Parabolic $\sqrt{N}$ SEI fade regression and plating-knee exclusion

For benign-regime cycling rows (`C1`, `C2`, `C3`, `C5`) at constant temperature ($298.15\ \mathrm{K}$) and constant $0.50\mathrm{C}$ rate, fractional capacity loss $Q_{\mathrm{loss}} = 100 - \mathrm{SOH}$ is linear in $\sqrt{N}$:

$$
\mathrm{SOH}(N) = 100 - k_{\mathrm{cyc}}\sqrt{N} \implies k_{\mathrm{cyc}} = \frac{\mathrm{SOH}(N_1) - \mathrm{SOH}(N_2)}{\sqrt{N_2} - \sqrt{N_1}}.
$$

Rows collected under altered stress conditions (such as `C6` at $268.15\ \mathrm{K}$ and $2.00\mathrm{C}$) must never be pooled into the room-temperature parabolic regression; instead, compute the residual $\mathrm{SOH}_{\mathrm{meas}} - \mathrm{SOH}_{\mathrm{pred}}$ to quantify the lithium-plating knee severity.

### 3. PEM electrolyzer Tafel-plus-ohmic reconciliation and HHV efficiency

Across low-to-nominal current densities (`P1`, `P2`, `P3`), subtracting the known reversible potential and ohmic membrane drop $i R_{\mathrm{ASR}}$ isolates activation polarization:

$$
V_{\mathrm{pred}}(i) = E_{\mathrm{rev}} + b \log_{10}\!\left(\frac{i}{i_0}\right) + i R_{\mathrm{ASR}}, \qquad \eta_{\mathrm{HHV}} = 100 \times \frac{1.481\ \mathrm{V}}{V_{\mathrm{cell}}}.
$$

Any positive voltage residual $\eta_{\mathrm{conc}} = V_{\mathrm{meas}} - V_{\mathrm{pred}} > 0$ at high current density (`P5`) quantifies two-phase oxygen-bubble mass-transport polarization and defines the upper current limit of the pure Tafel-ohmic model.

## Fully worked example

Reconcile one fitted parameter extraction, one blank-row handling decision, and one breakdown diagnostic across each of the three synthetic tables:

1. **Table 1 — Randles EIS (`E1`–`E6`):**
   - High-frequency row `E1` ($10{,}000\ \mathrm{Hz}$) gives $Z' = 0.02501\ \Omega \approx R_s = 0.0250\ \Omega$. Apex row `E3` ($f^* = 106.10\ \mathrm{Hz}$) shows $-Z''_{\max} = 0.03750\ \Omega$, giving $R_{\mathrm{ct}} = 2(0.03750) = 0.0750\ \Omega$ and confirming $Z'(f^*) = 0.0250 + 0.0750/2 = 0.06250\ \Omega$. Inverting summit frequency yields
     $$
     C_{\mathrm{dl}} = \frac{1}{2\pi (106.103)(0.0750)} = 0.02000\ \mathrm{F}.
     $$
   - Checking row `E2` ($212.21\ \mathrm{Hz}$, $\omega/\omega^* = 2$): $Z' = 0.0250 + 0.0750/5 = 0.04000\ \Omega$ and $-Z'' = 0.0750(2)/5 = 0.03000\ \Omega$—exact match!
   - Row `E4` ($53.05\ \mathrm{Hz}$, $\omega/\omega^* = 0.5$) stays blank in the observational dataset; a separately labeled *model prediction* gives $Z'_{\mathrm{pred}} = 0.0250 + 0.0750/1.25 = 0.08500\ \Omega$ and $-Z''_{\mathrm{pred}} = 0.03000\ \Omega$.
   - Row `E6` ($0.10\ \mathrm{Hz}$, $\omega = 0.62832\ \mathrm{rad/s}$): pure RC predicts $(0.10000,\; 0.00007)\ \Omega$, whereas observed $(0.15046,\; 0.05053)\ \Omega$ exhibits excess $\Delta Z' = 0.05046\ \Omega \approx \Delta(-Z'') = 0.05046\ \Omega$ ($45^\circ$ Warburg slope!), yielding $\sigma_W = 0.05046\sqrt{0.62832} = 0.0400\ \Omega\cdot\mathrm{s}^{-1/2}$.

2. **Table 2 — Galvanostatic cycling fade (`C1`–`C6`):**
   - Using complete benign rows `C1` ($\sqrt{100} = 10$, $\mathrm{SOH} = 97.50\%$) and `C5` ($\sqrt{2500} = 50$, $\mathrm{SOH} = 87.50\%$):
     $$
     k_{\mathrm{cyc}} = \frac{97.50 - 87.50}{50.0 - 10.0} = \frac{10.00}{40.0} = 0.250\ \%/\sqrt{\mathrm{cycle}}.
     $$
   - Cross-checking `C2` ($\sqrt{400} = 20 \implies 95.00\%$) and `C3` ($\sqrt{900} = 30 \implies 92.50\%$) confirms zero residual across the benign regime.
   - Row `C4` ($N = 1600$, $\sqrt{N} = 40$) remains blank in the table; a separately labeled model estimate yields $\mathrm{SOH}_{\mathrm{pred}} = 90.00\%$ ($90.00\ \mathrm{A\cdot h}$).
   - Row `C6` ($N = 3600$, $\sqrt{N} = 60$, cold $268.15\ \mathrm{K}$ at $2.00\mathrm{C}$): parabolic extrapolation predicts $85.00\%$, whereas observed SOH drops to $74.00\%$—an $-11.00$ percentage-point lithium-plating deficit!

3. **Table 3 — PEM electrolyzer polarization (`P1`–`P5`):**
   - Checking `P1` ($0.20\ \mathrm{A/cm^2}$) and `P3` ($1.00\ \mathrm{A/cm^2}$): removing $E_{\mathrm{rev}} = 1.230\ \mathrm{V}$ and ohmic $i R_{\mathrm{ASR}}$ gives $\eta_{\mathrm{act}}(0.20) = 1.5671 - 1.230 - 0.0360 = 0.3011\ \mathrm{V}$ and $\eta_{\mathrm{act}}(1.00) = 1.7600 - 1.230 - 0.1800 = 0.3500\ \mathrm{V}$. Their difference divided by $\log_{10}(1.00 / 0.20) = 0.69897$ recovers Tafel slope $b = 0.0489 / 0.69897 = 0.0700\ \mathrm{V/dec}$ and $\log_{10}(i_0) = -0.3500 / 0.0700 = -5.00$ ($i_0 = 1.0 \times 10^{-5}\ \mathrm{A/cm^2}$).
   - Row `P4` ($1.50\ \mathrm{A/cm^2}$) stays blank; a separately labeled model estimate gives $V_{\mathrm{pred}} = 1.230 + 0.070\log_{10}(1.50 \times 10^5) + 0.2700 = 1.8623\ \mathrm{V}$ and $\eta_{\mathrm{HHV,pred}} = 79.52\%$.
   - Row `P5` ($2.00\ \mathrm{A/cm^2}$): Tafel-plus-ohmic predicts $V_{\mathrm{pred}} = 1.230 + 0.3711 + 0.3600 = 1.9611\ \mathrm{V}$, whereas measured $2.1111\ \mathrm{V}$ reveals $+0.1500\ \mathrm{V}$ of gas-bubble concentration overpotential, pulling HHV efficiency down to $70.15\%$.

## Preserving missing values, regimes, and non-identifiability limits

Never zero-fill blank rows (`E4`, `C4`, `P4`) or overwrite them with fitted predictions labeled as measurements; keep observations, missingness markers, regime-flagged exclusions (`E6`, `C6`, `P5`), and separately labeled model estimates cleanly partitioned. Equally crucial, record what remains unidentifiable: a full-cell EIS semicircle (`E1`–`E5`) cannot distinguish anode from cathode $R_{\mathrm{ct}}$ without a three-electrode reference cell; a scalar capacity table (`C1`–`C5`) cannot separate LLI from LAM; and a single polarization curve (`P1`–`P3`) cannot verify membrane crossover or $\mathrm{H_2}$-in-$\mathrm{O_2}$ flammability margins. All virtual-lab files are `synthetic-original` and formative only, providing no UL certification, safety qualification, or accredited calibration.
