# Virtual Lab: Synthetic Quantitative Fluorescence, Bead-PSF Resolution & Photodetector SNR

## Learning aims

Quantitative microscopy fails far more often from unverified calibrations, clipped pixels, uncorrected bleed-through, and silently imputed missing data than from ignorance of textbook diffraction formulas. This virtual laboratory brings together the resolution, Nyquist sampling, spectral unmixing, photodetector SNR, and grating-wavelength calibration methods of Modules 1–14 inside one reproducible synthetic workbook. All three CSV datasets in `labs/` are explicitly labeled `synthetic-original`; they are educational teaching tables, not raw measurements from physical microscopes, lasers, or clinical specimens.

## Dataset map and data-hygiene contract

Three synthetic CSV tables live in `labs/`, each addressing a distinct calibration stage:

1. **`labs/fluorescence-bead-psf-synthetic.csv`** (`B1`–`B6`): Sub-diffraction fluorescent bead lateral PSF measurements across air and oil-immersion objectives. Columns are `record_id`, `data_status`, `objective_label`, `na`, `emission_nm`, `pixel_size_nm`, `measured_fwhm_nm`, `peak_adu`, `saturation_adu`, and `notes`. Row `B4` intentionally leaves `pixel_size_nm` and `measured_fwhm_nm` blank (must remain missing, never zero-filled). Row `B5` has `peak_adu = 65535 = saturation_adu`, representing a hard-clipped 16-bit peak whose fitted FWHM ($310\text{ nm}$) is artificially broadened by saturation flattening and must be flagged invalid rather than accepted as an optical PSF measurement.
2. **`labs/detector-snr-bleedthrough-synthetic.csv`** (`F1`–`F6`): Two-channel fluorescence measurements paired with calibrated bleed-through fractions and sCMOS detector parameters. Columns are `record_id`, `data_status`, `exposure_ms`, `signal_ch1_e`, `signal_ch2_e`, `bleed_1to2`, `bleed_2to1`, `background_e`, `read_noise_e`, `dark_rate_e_per_s`, `quantum_efficiency`, and `notes`. Row `F3` illustrates pure bleed-through masquerading as Channel 2 signal (unmixed true Channel 2 equals zero!). Row `F4` omits `background_e` and `read_noise_e` (must stay missing; unmixing still works, while SNR is unevaluable). Row `F6` yields raw and unmixed Channel 1 SNR below the synthetic $3.0$ detection screen and must be reported as an upper bound / non-detection.
3. **`labs/grating-calibration-synthetic.csv`** (101 rows, `pixel_index` 200 to 1200 in steps of 10): Artificial emission spectrum on a linear array detector with columns `pixel_index`, `data_status`, `intensity_adu`, `known_wavelength_nm`, and `notes`. Two rows carry known calibration wavelengths: `pixel 300` at $435.8\text{ nm}$ (synthetic blue-violet line A) and `pixel 1100` at $632.8\text{ nm}$ (synthetic red line B). An unknown strong emission peak sits at `pixel 740`. Pixels `550` and `560` have blank `intensity_adu` values and must remain preserved as missing cells.

## Derivation: Coupled virtual-lab calibration pipeline

### Link 1: Bead-PSF effective resolution and Nyquist audit

For an aberration-free circular pupil of nominal numerical aperture $\mathrm{NA}$ at emission wavelength $\lambda$, the theoretical diffraction benchmarks are

$$d_{\mathrm{Abbe}} = \frac{\lambda}{2\,\mathrm{NA}}, \qquad \mathrm{FWHM}_{\mathrm{ideal}} \approx \frac{0.514\,\lambda}{\mathrm{NA}}, \qquad d_R = \frac{0.61\,\lambda}{\mathrm{NA}}, \qquad p_{\mathrm{Nyq}} = \frac{\lambda}{4\,\mathrm{NA}}.$$

When measuring an unclipped bead of diameter $d_{\mathrm{bead}} \ll d_{\mathrm{Abbe}}$, an effective NA implied by the measured lateral FWHM is $\mathrm{NA}_{\mathrm{eff}} \approx 0.514\,\lambda / \mathrm{FWHM}_{\mathrm{meas}}$. Comparing $\mathrm{NA}_{\mathrm{eff}}$ with nominal $\mathrm{NA}$ diagnoses spherical aberration, underfilled back apertures, or pixel undersampling ($p_{\mathrm{obj}} > p_{\mathrm{Nyq}}$). However, if `peak_adu >= saturation_adu`, flat-topping at the ADC ceiling lowers the half-maximum threshold relative to the true clipped peak, inflating `measured_fwhm_nm` by $20$–$50\%$; the row must be quarantined before extracting $\mathrm{NA}_{\mathrm{eff}}$.

### Link 2: Two-channel linear unmixing and pixel SNR budget

Given observed Channel 1 and Channel 2 electron counts $(y_1, y_2)$ and single-dye crosstalk fractions $(\beta_{12}, \beta_{21})$ with determinant $\Delta = 1 - \beta_{12}\beta_{21} > 0$, invert the linear mixing matrix:

$$x_1 = \frac{y_1 - \beta_{21} y_2}{1 - \beta_{12}\beta_{21}}, \qquad x_2 = \frac{y_2 - \beta_{12} y_1}{1 - \beta_{12}\beta_{21}}.$$

Compute exposure dark charge $D_{\mathrm{frame}} = D \cdot (t_{\mathrm{ms}} / 1000)$ and form the sCMOS total noise denominator $\sigma_{\mathrm{tot}} = \sqrt{y_1 + B + D_{\mathrm{frame}} + \sigma_r^2}$ (for Channel 1 raw SNR $\mathrm{SNR}_{1,\mathrm{raw}} = y_1/\sigma_{\mathrm{tot}}$, or unmixed signal-to-raw-noise index $x_1/\sigma_{\mathrm{tot}}$). Note that when $B$ or $\sigma_r$ is blank (`F4`), unmixing $(x_1, x_2)$ remains mathematically computable, while SNR cannot be computed without fabricating noise parameters and must be reported as missing.

### Link 3: Two-point linear spectrograph calibration

Using labeled calibration lines $(p_A, \lambda_A) = (300, 435.8\text{ nm})$ and $(p_B, \lambda_B) = (1100, 632.8\text{ nm})$, fit the linear plate dispersion model $\lambda(p) = a + b\,p$:

$$b = \frac{\lambda_B - \lambda_A}{p_B - p_A} = \frac{632.8 - 435.8}{1100 - 300} = \frac{197.0}{800} = 0.24625\ \text{nm/pixel},$$

$$a = \lambda_A - b\,p_A = 435.8 - (0.24625)(300) = 361.925\ \text{nm}.$$

Evaluating at the unknown emission peak $p_{\mathrm{unk}} = 740$ gives

$$\lambda_{\mathrm{unk}} = 361.925 + (0.24625)(740) = 544.15\ \text{nm}.$$

Because a two-point linear fit uses zero excess degrees of freedom, it cannot test nonlinear grating dispersion ($\cos\theta_m$ variation across the detector); a third independent known line is required to evaluate residuals and verify linearity.

## Fully worked example

Let us reconcile representative rows across all three synthetic lab CSVs:
- **Bead `B1` (`40x-air`, $\mathrm{NA} = 0.65$, $\lambda = 520\text{ nm}$, $p_{\mathrm{obj}} = 160\text{ nm}$, $\mathrm{FWHM} = 430\text{ nm}$, $\text{peak} = 18500 < 65535$):**
  $$d_{\mathrm{Abbe}} = \frac{520}{2(0.65)} = 400.0\text{ nm}, \quad d_R = \frac{0.61(520)}{0.65} = 488.0\text{ nm}, \quad p_{\mathrm{Nyq}} = \frac{520}{4(0.65)} = 200.0\text{ nm}.$$
  Because $p_{\mathrm{obj}} = 160\text{ nm} < 200.0\text{ nm}$ and peak ADU is $28\%$ of full scale, `B1` is unclipped and Nyquist-sampled. Its measured FWHM ($430\text{ nm}$) sits just $4.6\%$ above the ideal Airy FWHM ($0.514 \times 520 / 0.65 = 411.2\text{ nm}$), consistent with slight finite bead diameter or minor aberration. Contrast this with `B5` ($\mathrm{NA} = 1.40$, $\text{peak} = 65535$): its measured FWHM ($310\text{ nm}$) is $62\%$ wider than ideal ($190.9\text{ nm}$) purely because clipping crushed the peak height! And contrast with `B6` ($\mathrm{NA} = 0.25$, $p_{\mathrm{obj}} = 650\text{ nm} > p_{\mathrm{Nyq}} = 520\text{ nm}$), where coarse pixelation broadens the bead profile to $1420\text{ nm}$.
- **Fluorescence rows `F1`, `F3`, and `F6`:**
  - `F1`: $\Delta = 1 - (0.12)(0.04) = 0.9952$, $x_1 = (1200 - 0.04\times 520)/0.9952 = 1184.89\text{ e}^-$, $x_2 = (520 - 0.12\times 1200)/0.9952 = 377.81\text{ e}^-$. Dark charge is $0.5 \times 0.100 = 0.050\text{ e}^-$, giving total noise $\sqrt{1200 + 80 + 0.050 + 6.25} = \sqrt{1286.30} = 35.865\text{ e}^-$ and $\mathrm{SNR}_{1,\mathrm{raw}} = 1200 / 35.865 = 33.46$.
  - `F3`: $y_1 = 2500$, $y_2 = 450$, $\beta_{12} = 0.18$, $\beta_{21} = 0.02$. Here $y_2 - \beta_{12} y_1 = 450 - 0.18(2500) = 0.0\text{ e}^-$! The entire apparent $450\text{ e}^-$ signal in Channel 2 is $100\%$ bleed-through from Channel 1.
  - `F6`: $y_1 = 32\text{ e}^-$, $B = 140\text{ e}^-$, $D_{\mathrm{frame}} = 1.0 \times 0.050 = 0.050\text{ e}^-$, $\sigma_r = 5.0\text{ e}^-$, so $\sigma_{\mathrm{tot}} = \sqrt{32 + 140 + 0.050 + 25} = \sqrt{197.05} = 14.037\text{ e}^-$ and $\mathrm{SNR}_{1,\mathrm{raw}} = 32 / 14.037 = 2.280 < 3.0$. Because signal sits below the synthetic $3\sigma$ detection threshold, report an upper bound rather than claiming a confident detection.

## Regimes, missing-data policy, and model limits

Never overwrite blank cells (`B4`, `F4`, pixels `550` and `560`) with zero or silent averages; preserve them as missing and report explicitly which derived outputs remain valid versus unevaluable. Likewise, never report a fitted PSF width from a clipped peak (`B5`) or claim true dual-dye co-localization without running unmixing (`F3`). Finally, recognize what these synthetic CSV tables **cannot** identify: two-point grating calibration cannot measure dispersion curvature, a single lateral bead FWHM cannot separate reduced effective NA from spherical aberration, and raw electron counts without an independent photon-transfer gain check cannot separate camera gain error from quantum-efficiency drift. All data are synthetic-original and formative only, providing no laser-safety clearance, clinical diagnostic validity, or traceable metrology certification.
