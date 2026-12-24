# Capstone Project Guide: Synthetic Quantitative Fluorescence-Microscope Optical-Train Audit

## Project purpose

This optional, ungraded capstone asks learners to integrate the course's diffraction resolution, digital sampling, fluorescence spectral purity, photodetector noise, and parameter-identifiability principles inside one coupled synthetic optical-train audit. The scenario evaluates candidate synthetic widefield fluorescence-microscope optical trains composed of an objective, tube lens, emission filter cube, and sCMOS detector imaging a fictional fluorophore bead assay. No physical microscope, laser system, clinical specimen, or commercial camera is represented. The deliverable is a structured quantitative screening table and engineering audit memo, never an operational laser authorization, clinical diagnostic qualification, or traceable calibration certificate.

## Data and provenance

Two synthetic CSV files are supplied in `assignments/`:
1. `assignments/capstone-rehearsal.csv` contains rehearsal configurations `R_OPT_1` and `R_OPT_2` for pipeline verification against the separate worked example in `assignments/capstone-worked-example.md`.
2. `assignments/capstone-candidates.csv` contains four candidate optical trains, `P_OPT_1` through `P_OPT_4`, to screen and audit independently.

Both CSV files share the exact columns `candidate_id`, `data_status`, `wavelength_nm`, `na`, `pixel_pitch_um`, `magnification`, `incident_photons_per_pixel`, `quantum_efficiency`, `filter_transmittance`, `background_e`, `read_noise_e`, `bleed_fraction`, `full_well_e`, and `notes`. Every row is labeled `synthetic-original` in `data_status`. No measured raw camera frames or real fluorophore spectra are included; every optical-train figure of merit is derived explicitly from the listed physical parameters.

## Derivation of the five coupled optical-train links

Each candidate is evaluated across five coupled quantitative links using consistent SI/nanometer units:

1. **Diffraction-limited Rayleigh lateral resolution.** From emission wavelength $\lambda$ (nm) and objective numerical aperture $\mathrm{NA}$:
   $$d_R = \frac{0.61\,\lambda}{\mathrm{NA}}.$$
   Compare $d_R$ against the synthetic resolution screen ($d_R \le 350\text{ nm}$). Note that $d_R$ assumes aberration-free, spatially incoherent imaging with full condenser/pupil filling; real spherical aberration or coverslip-thickness mismatch degrades resolution further.

2. **Object-space pixel pitch and Nyquist sampling ratio.** Convert camera pixel pitch $p_{\mathrm{cam}}$ ($\mu\text{m}$) into object space via total lateral magnification $M$, and compare against the Abbe-cutoff Nyquist sampling pitch $p_{\mathrm{Nyq}} = d_{\mathrm{Abbe}} / 2 = \lambda / (4\,\mathrm{NA})$:
   $$p_{\mathrm{obj}} = \frac{1000\,p_{\mathrm{cam}}}{M}\ (\text{nm}), \qquad p_{\mathrm{Nyq}} = \frac{\lambda}{4\,\mathrm{NA}}, \qquad r_N = \frac{p_{\mathrm{obj}}}{p_{\mathrm{Nyq}}}.$$
   The synthetic Nyquist screen requires $r_N \le 1.00$ so high spatial frequencies up to $f_c = 2\,\mathrm{NA}/\lambda$ are not aliased.

3. **Detected photoelectron count and full-well saturation headroom.** Multiply incident signal photons per pixel $\Phi_{\mathrm{pix}}$ by emission-filter transmittance $T_{\mathrm{filt}}$ and detector quantum efficiency $\eta_{\mathrm{QE}}$:
   $$S = \Phi_{\mathrm{pix}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}, \qquad f_{\mathrm{sat}} = \frac{S + B}{N_{\mathrm{FW}}}.$$
   First test for hard saturation clipping: if $S + B \ge N_{\mathrm{FW}}$ ($f_{\mathrm{sat}} \ge 1.00$), the pixel clips at full-well capacity, the linear SNR model is invalid, and the candidate must be flagged `clipped-saturation` rather than reporting a spurious high SNR. Otherwise, the synthetic headroom screen requires $f_{\mathrm{sat}} \le 0.80$ to keep the detector inside its linear regime.

4. **Photodetector pixel signal-to-noise ratio (SNR).** For unclipped pixels with signal $S$ ($\text{e}^-$), background $B$ ($\text{e}^-$), and RMS readout noise $\sigma_r$ ($\text{e}^-$), neglecting short-exposure dark current:
   $$\mathrm{SNR} = \frac{S}{\sqrt{S + B + \sigma_r^2}}.$$
   Compare against the synthetic quantitative-precision screen ($\mathrm{SNR} \ge 10.0$). Identify whether the variance denominator is dominated by signal shot noise ($S$), background shot noise ($B$), or readout variance ($\sigma_r^2$).

5. **Spectral purity (bleed-through screen).** Compare the tabulated inter-channel bleed-through fraction $\beta$ against the synthetic spectral-purity screen ($\beta \le 0.10$, i.e., at most 10% crosstalk before linear unmixing). High bleed-through inflates unmixed variance even when raw single-channel SNR appears large.

## Fully worked example: coupled optical-train audit check

Consider a representative synthetic widefield fluorescence train with $\lambda = 520\text{ nm}$, objective $\mathrm{NA} = 1.20$, lateral magnification $M = 60$, camera pixel pitch $p_{\mathrm{cam}} = 6.5\,\mu\text{m}$, incident flux $\Phi_{\mathrm{pix}} = 600\text{ photons}$, filter transmittance $T_{\mathrm{filt}} = 0.80$, quantum efficiency $\eta_{\mathrm{QE}} = 0.75$, background $B = 25\text{ e}^-$, readout noise $\sigma_r = 2.0\text{ e}^-$, full-well capacity $N_{\mathrm{FW}} = 30{,}000\text{ e}^-$, and spectral bleed-through $\beta = 0.04$:

$$
\begin{aligned}
d_R &= \frac{0.61 \times 520\text{ nm}}{1.20} = 264.3\text{ nm} \le 350\text{ nm} \quad (\text{pass}), \\
p_{\mathrm{obj}} &= \frac{1000 \times 6.5}{60} = 108.3\text{ nm}, \qquad p_{\mathrm{Nyq}} = \frac{520}{4 \times 1.20} = 108.3\text{ nm}, \qquad r_N = 1.00 \le 1.00 \quad (\text{pass}), \\
S &= 600 \times 0.80 \times 0.75 = 360\text{ e}^-, \qquad f_{\mathrm{sat}} = \frac{360 + 25}{30{,}000} = 0.0128 \le 0.80 \quad (\text{pass}), \\
\mathrm{SNR} &= \frac{360}{\sqrt{360 + 25 + 2.0^2}} = \frac{360}{\sqrt{389}} \approx 18.25 \ge 10.0 \quad (\text{pass}).
\end{aligned}
$$

Because $S = 360\text{ e}^-$ exceeds both $B = 25\text{ e}^-$ and $\sigma_r^2 = 4.0\text{ e}^{-2}$, this synthetic optical train operates solidly in the signal-shot-noise-dominated regime while simultaneously clearing the Rayleigh resolution, Nyquist sampling, full-well headroom, and bleed-through ($\beta = 0.04 \le 0.10$) screens.

## Screening thresholds and per-link audit table

The five synthetic teaching screens are:
- Rayleigh lateral resolution: $d_R \le 350\text{ nm}$;
- Nyquist sampling ratio: $r_N \le 1.00$;
- Full-well headroom: $f_{\mathrm{sat}} \le 0.80$ (with $f_{\mathrm{sat}} \ge 1.00$ flagged as clipped/invalid);
- Pixel SNR: $\mathrm{SNR} \ge 10.0$ (undefined/fail if clipped);
- Bleed-through fraction: $\beta \le 0.10$.

These thresholds are purely pedagogical cutoffs chosen so candidates exhibit distinct failure modes (resolution-limited, read/shot-noise-limited, clipped-saturation, and bleed-through-limited). They are **not** clinical diagnostic criteria, instrument acceptance specifications, laser-safety bounds, or traceable metrology standards. Never collapse the five links into a single weighted grade; always report the exact per-link pass/fail profile and dominant limiting mechanism.

## Self-assessment milestones (Case Studio M1–M5)

- **Milestone M1 (Pipeline & units):** Implement the five-link calculator for both CSV files, verify unit conversions ($\mu\text{m} \to \text{nm}$), enforce the saturation clipping guard before computing SNR, and log input provenance (`synthetic-original`).
- **Milestone M2 (Rehearsal reconciliation):** Compute all five links for `R_OPT_1` and `R_OPT_2`, cross-check against `assignments/capstone-worked-example.md`, and explain why `R_OPT_2` passes headroom and SNR yet fails resolution, Nyquist sampling, and bleed-through.
- **Milestone M3 (Candidate table & uncertainty propagation):** Complete the table for `P_OPT_1` through `P_OPT_4`, propagate stated calibration uncertainties (e.g., $\pm 3\%$ in effective NA and $\pm 5\%$ in throughput $T_{\mathrm{filt}}\eta_{\mathrm{QE}}$), and flag `P_OPT_3` as clipped rather than quoting an unclipped SNR.
- **Milestone M4 (Sensitivity & identifiability):** Perturb NA, magnification, filter transmittance, background, and bleed-through within plausible teaching tolerances to test which boundary decisions flip, and explain why a single scalar intensity measurement cannot separate incident flux $\Phi_{\mathrm{pix}}$, filter transmittance $T_{\mathrm{filt}}$, and quantum efficiency $\eta_{\mathrm{QE}}$.
- **Milestone M5 (Scope & limitations memo):** Document at least two physical idealizations (for example, aberration-free scalar PSF, zero dark-current/PRNU drift, single-wavelength filter transmittance, or absence of photobleaching), propose a non-operational analytical or synthetic probe for each, and state explicit exclusions from laser-operation authorization, clinical diagnostics, and traceable calibration claims.

## Explicit out-of-scope boundary

Do not use this guide or its synthetic thresholds to authorize laser alignment, choose eye-protection OD ratings, qualify a microscope for clinical pathology or patient diagnostics, or claim NIST-traceable optical metrology. A rigorous engineering audit proves its discipline as much by stating what synthetic algebra cannot certify as by computing every link accurately.
