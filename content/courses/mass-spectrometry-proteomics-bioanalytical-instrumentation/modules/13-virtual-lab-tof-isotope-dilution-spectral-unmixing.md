# Virtual Lab: TOF Mass-Axis Calibration, Isotope-Dilution LC-MS/MS & Spectral-Unmixing Synthetic Data Reconciliation

## Learning aims

Real bioanalytical instrument exports rarely arrive as spotless textbook tables: mass-spectrometry calibration logs, targeted LC-MS/MS peak-integration spreadsheets, and multi-channel optical cytometry outputs routinely mix clean reference observations alongside missing replicate acquisitions, TDC dead-time saturation centroid shifts, co-eluting isobaric transition interferences, dropped internal-standard integrations, unmodeled cellular autofluorescence, and saturated PMT/ADC channels. Silently replacing blank CSV cells with zero or folding unquarantined failure rows into regression fits systematically destroys mass calibration accuracy, biases quantitative concentrations, and corrupts spectral unmixing matrices! This virtual lab integrates Modules 4, 9, 11, and 12 across three authored `synthetic-original` CSV tables in `labs/`, training learners to recompute TOF flight times and mass errors, isotope-dilution concentrations under $50\%$ matrix suppression, and exact $2 \times 2$ spillover-compensated abundances while enforcing disciplined blank preservation and artifact quarantine.

## Dataset map and synthetic provenance

Every row across all three virtual-lab tables carries `data_status = synthetic-original`. Zero real clinical samples, proprietary vendor tune files, forensic toxicology datasets, or external spreadsheets are imported or referenced.

1. `labs/tof-mass-calibration-synthetic.csv` records ten synthetic calibrant checkpoints (`TOF_01` through `TOF_10`) acquired on the abstract linear/reflectron instrument `SynTOF-L1` governed by the exact time-of-flight axis $t_{\mathrm{model}} = 0.5000 + 0.8000\sqrt{m/z}$ (in $\mu\mathrm{s}$):
   - `TOF_01` through `TOF_08` span $m/z = 100.0000$ ($\sqrt{m/z} = 10.0$) through $m/z = 2025.0000$ ($\sqrt{m/z} = 45.0$) with complete triplicates (`rep_1_t_us`, `rep_2_t_us`, `rep_3_t_us`), exact `model_t_us`, calibrated `cal_mz`, and `mass_error_ppm = 0.00` (`qc_status = ok`). Key checkpoints are `TOF_05` ($m/z = 900.0$, $t = 24.5000\ \mu\mathrm{s}$) and `TOF_07` ($m/z = 1600.0$, $t = 32.5000\ \mu\mathrm{s}$).
   - `TOF_09` ($m/z = 1024.0$, $\sqrt{m/z} = 32.0$) records `rep_1_t_us = 26.1000` while intentionally leaving `rep_2_t_us` and `rep_3_t_us` **blank** (`qc_status = missing-replicates`). Learners must preserve blanks explicitly rather than substituting zero (which would collapse the triplicate mean from $26.1000\ \mu\mathrm{s}$ down to $8.7000\ \mu\mathrm{s}$!).
   - `TOF_10` ($m/z = 900.0$) carries `qc_status = detector-saturation-shift` with blank `model_t_us`, `cal_mz`, and `mass_error_ppm`: TDC dead-time pulse pileup shifts arrival triplicates $(24.5046,\ 24.5048,\ 24.5050)\ \mu\mathrm{s}$ late by $+4.8\ \mathrm{ns}$ relative to true $24.5000\ \mu\mathrm{s}$, manufacturing an apparent $+400.0\ \mathrm{ppm}$ upward mass bias! It must be quarantined from the calibration fit.

2. `labs/isotope-dilution-lcms-synthetic.csv` records eight synthetic targeted LC-MS/MS samples (`IDM_01` through `IDM_08`) analyzed on assay `SynQuant-L2` using spiked $^{13}\mathrm{C}/^{15}\mathrm{N}$ internal standard $C_{\mathrm{IS}} = 20.00\ \mathrm{nM}$, relative response factor $R_f = 1.00$, and reference qualifier-to-quantifier transition ratio $r_{\mathrm{ref}} = 0.400$:
   - `IDM_01` through `IDM_06` span $C_L = 2.00$ to $80.00\ \mathrm{nM}$ with exact linear response ratio `area_ratio = area_light / area_heavy = C_L / 20.00`, exact `calc_conc_nm`, and stable `qual_quant_ratio` near $0.400$ (`qc_status = ok`). Notably, `IDM_05` ($C_L = 40.00\ \mathrm{nM}$) undergoes **$50\%$ ESI matrix ion suppression** (`area_heavy` drops from $400000$ to $200000$, and `area_light` drops proportionally from $800000$ to $400000$), yet the co-eluting SIL-IS preserves exact `area_ratio = 2.0000` and exact `calc_conc_nm = 40.00 nM`!
   - `IDM_07` ($C_L = 10.00\ \mathrm{nM}$) carries `qc_status = isobaric-transition-interference` with blank `calc_conc_nm`: a co-eluting isobaric matrix fragment contaminates the analyte transitions, pushing `area_ratio` to $0.8000$ (which would falsely report $16.00\ \mathrm{nM}$) while inflating `qual_quant_ratio` to $0.620$ ($+55.0\%$ above $0.400$!). It must be quarantined from quantitative reporting.
   - `IDM_08` carries `qc_status = missing-is-peak` with blank `area_heavy`, `area_ratio`, and `calc_conc_nm`; preserve blanks strictly without zero-filling (which would trigger division by zero!).

3. `labs/spectral-unmixing-panel-synthetic.csv` records eight synthetic flow-cytometry bead/cell events (`CYT_01` through `CYT_08`) measured on two-fluorophore optical panel `SynCyto-L3` with normalized spillover matrix $M = \begin{pmatrix} 1.00 & 0.20 \\ 0.30 & 1.00 \end{pmatrix}$ ($\det(M) = 0.94$) plus an orthogonal third-detector autofluorescence monitor (`unmix_residual`):
   - `CYT_01` through `CYT_06` (`qc_status = ok`) span opposite intensity quadrants with exact $2 \times 2$ inversion (`comp_a1`, `comp_a2`) and low unmixing residuals ($\le 0.014$). Checkpoint `CYT_04` maps raw $(1040.0,\ 1440.0)$ back to exact true abundances $(800.0,\ 1200.0)$.
   - `CYT_07` carries `qc_status = unmodeled-autofluorescence` with blank `comp_a1` and `comp_a2`: broad cellular autofluorescence drives `unmix_residual = 0.210` ($> 10$-fold above the `ok` baseline!), invalidating the 2-fluorophore unmixing model and requiring quarantine.
   - `CYT_08` carries `qc_status = detector-pmt-saturated` with blank `raw_ch1`, `comp_a1`, and `comp_a2`: channel 1 clipped at the electronic ADC ceiling and must remain blank rather than zero-imputed!

## Derivation: Reconciliation and artifact-diagnosis equations across all three lab CSVs

### 1. TOF mass-axis verification and TDC saturation ppm bias

For every `qc_status = ok` row $i$ in `labs/tof-mass-calibration-synthetic.csv`:

$$
\begin{aligned}
\bar{t}_i &= \frac{t_{i,1} + t_{i,2} + t_{i,3}}{3}, \\
t_{\mathrm{model},i} &= 0.5000 + 0.8000\sqrt{(m/z)_i}, \\
\left(\frac{m}{z}\right)_{\mathrm{cal},i} &= \left(\frac{\bar{t}_i - 0.5000}{0.8000}\right)^{2}, \qquad \Delta m_{\mathrm{ppm},i} = 10^{6} \times \frac{(m/z)_{\mathrm{cal},i} - (m/z)_{\mathrm{theo},i}}{(m/z)_{\mathrm{theo},i}}.
\end{aligned}
$$

On quarantined row `TOF_10` ($m/z = 900.0$, $\bar{t} = 24.5048\ \mu\mathrm{s}$, $\Delta t = +0.0048\ \mu\mathrm{s} = +4.8\ \mathrm{ns}$), because $m/z \propto (t - t_0)^2$, the late pulse-pileup centroid produces a dramatic **upward** apparent mass bias:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{\mathrm{app}} &= \left(\frac{24.5048 - 0.5000}{0.8000}\right)^{2} = (30.0060)^{2} = 900.3600, \\
\Delta m_{\mathrm{ppm}} &= 10^{6} \times \frac{900.3600 - 900.0000}{900.0000} = +400.04\ \mathrm{ppm}.
\end{aligned}
$$

### 2. Isotope-dilution ratio invariance and transition-ratio quarantine

For every `qc_status = ok` sample $j$ in `labs/isotope-dilution-lcms-synthetic.csv` ($C_{\mathrm{IS}} = 20.00\ \mathrm{nM}$, $R_f = 1.00$):

$$
\begin{aligned}
\mathrm{area\_ratio}_j &= \frac{A_{\mathrm{light},j}}{A_{\mathrm{heavy},j}}, \qquad C_{\mathrm{calc},j} = 20.00 \times \mathrm{area\_ratio}_j, \\
\delta_{\mathrm{ratio},j}\ (\%) &= 100 \times \frac{|r_{\mathrm{obs},j} - 0.400|}{0.400}.
\end{aligned}
$$

Every `ok` row keeps $\delta_{\mathrm{ratio}} \le 1.5\%$ even when matrix suppression halves absolute peak counts on `IDM_05`, whereas `IDM_07` spikes to $\delta_{\mathrm{ratio}} = 100 \times |0.620 - 0.400| / 0.400 = +55.0\%$, triggering immediate specificity quarantine.

### 3. Exact $2 \times 2$ spillover inversion and residual gating

For every `qc_status = ok` event $k$ in `labs/spectral-unmixing-panel-synthetic.csv` ($\det(M) = 1 - 0.20 \times 0.30 = 0.94$):

$$
\begin{aligned}
a_{1,k} &= \frac{y_{1,k} - 0.20\,y_{2,k}}{0.94}, \qquad a_{2,k} = \frac{y_{2,k} - 0.30\,y_{1,k}}{0.94}.
\end{aligned}
$$

## Fully worked example

Verify all three cross-table numerical checkpoints and every quarantine/blank rule step by step:

1. **TOF calibration checkpoints (`TOF_05`, `TOF_07`, `TOF_09`, and `TOF_10`):**
   - `TOF_05` ($m/z = 900.0$, $\sqrt{m/z} = 30.0$): $t_{\mathrm{model}} = 0.5000 + 0.8000(30.0) = 24.5000\ \mu\mathrm{s}$, matching triplicate mean $(24.4998 + 24.5000 + 24.5002)/3 = 24.5000\ \mu\mathrm{s}$ and $0.00\ \mathrm{ppm}$ error.
   - `TOF_07` ($m/z = 1600.0$, $\sqrt{m/z} = 40.0$): $t_{\mathrm{model}} = 0.5000 + 0.8000(40.0) = 32.5000\ \mu\mathrm{s}$, matching triplicate mean $32.5000\ \mu\mathrm{s}$.
   - `TOF_09` retains `rep_1_t_us = 26.1000` with two blanks preserved; `TOF_10` is quarantined due to $+4.8\ \mathrm{ns}$ TDC dead-time saturation shifting apparent mass $+400.0\ \mathrm{ppm}$ upward.

2. **Isotope-dilution LC-MS/MS checkpoint (`IDM_05`, `IDM_07`, and `IDM_08`):**
   At `IDM_05` under $50\%$ ESI suppression (`area_light = 400000`, `area_heavy = 200000`, `is_conc_nm = 20.00`):

$$
\begin{aligned}
\mathrm{area\_ratio} &= \frac{400000}{200000} = 2.0000, \\
C_{\mathrm{calc}} &= 20.00 \times 2.0000 = 40.00\ \mathrm{nM}, \qquad r_{\mathrm{obs}} = 0.400\ (\delta_{\mathrm{ratio}} = 0.0\%).
\end{aligned}
$$

   Meanwhile `IDM_07` (`qual_quant_ratio = 0.620`, $+55\%$ shift) is quarantined as `isobaric-transition-interference`, and `IDM_08` keeps `area_heavy`, `area_ratio`, and `calc_conc_nm` blank rather than dividing by zero.

3. **Spectral-unmixing checkpoint (`CYT_04`, `CYT_07`, and `CYT_08`):**
   At `CYT_04` (`raw_ch1 = 1040.0`, `raw_ch2 = 1440.0`):

$$
\begin{aligned}
\mathrm{comp\_a1} &= \frac{1040.0 - 0.20(1440.0)}{0.94} = \frac{752.0}{0.94} = 800.0, \\
\mathrm{comp\_a2} &= \frac{1440.0 - 0.30(1040.0)}{0.94} = \frac{1128.0}{0.94} = 1200.0.
\end{aligned}
$$

   `CYT_07` (`unmix_residual = 0.210`) is quarantined as `unmodeled-autofluorescence`, and `CYT_08` preserves blank `raw_ch1` without substituting zero fluorescence.

## Regimes, model breakdown and non-clinical scope

Reconciling these three synthetic datasets reinforces an unforgiving principle of quantitative bioanalytical data science: **pre-fit hygiene auditing determines whether downstream physical models are meaningful**. Zero-filling `TOF_09`, `IDM_08`, or `CYT_08` injects physically impossible flight times, divide-by-zero crashes, or false-negative fluorescence cells; retaining `TOF_10` bends the global TOF mass axis across the entire run; reporting `IDM_07` publishes a $+60\%$ false concentration spike despite clean SIL-IS area; and blindly inverting `CYT_07` attributes cellular autofluorescence spuriously onto real fluorophores.

All three virtual-lab CSV files are strictly `synthetic-original` teaching tables describing benign abstract models (`SynTOF-L1`, `SynQuant-L2`, `SynCyto-L3`). This virtual lab is unreviewed, formative-only, strictly non-clinical, non-diagnostic, non-forensic, and non-regulatory, with zero real human records, zero wet-lab procedures, and zero therapeutic or compliance claims.
