# Capstone Project Guide: Synthetic Multi-Modality Imaging Phantom Calibration & Reconstruction Audit

## Project purpose, context, and non-clinical scope

Quantitative imaging platforms rarely fail because an isolated textbook formula was evaluated incorrectly; they fail when coupled physical trade-offs clash across modalities and economic constraints. Raising an ultrasound probe frequency from $5\ \mathrm{MHz}$ to $10\ \mathrm{MHz}$ sharpens axial resolution wonderfully yet pushes two-way graphite-agar attenuation right past the receiver's $45\ \mathrm{dB}$ dynamic-range ceiling. Speeding up a 2D Cartesian MRI scan by coarsening phase-encoding step $\Delta k_y$ from $5.0$ to $8.0\ \mathrm{m}^{-1}$ saves acquisition time yet collapses alias-free FOV from $200\ \mathrm{mm}$ down to $125\ \mathrm{mm}$—folding a $160\ \mathrm{mm}$ phantom straight back onto itself. Pushing an MRI SPGR flip angle far past its $35^\circ$ Ernst optimum saturates longitudinal magnetization and drops SNR below threshold. Even when a hardware bench clears a $20{,}000\ \mathrm{CU}$ capital BOM cap, low annual scan utilization can push amortized per-scan cost above a shared core-facility benchmark!

This optional, ungraded Week 13 capstone project integrates the entire fourteen-week biomedical imaging curriculum—CT Hounsfield calibration and Rose-criterion detectability, MRI SPGR Ernst-angle contrast and Nyquist FOV aliasing, pulse-echo ultrasound axial resolution and two-way attenuation, spectral-domain OCT axial resolution, Nyquist depth, and binormal ROC detectability, plus open-hardware BOM economics—into one five-link multi-modality synthetic phantom audit. Every bench configuration is modeled strictly on synthetic water, doped-agar, PMMA acrylic, and layered-polymer calibration phantoms.

Every dataset row, phantom insert attenuation, relaxation time, and unitless currency (`CU`) cost in this capstone is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, strictly **non-clinical**, and strictly **non-diagnostic**. Clearing all five algebraic screens confers **zero** clinical diagnostic utility, zero human imaging approval, zero patient radiological exposure authorization, zero radiation-safety or MRI Zone IV licensure, zero FDA 510(k) device clearance, zero university academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python audit script paired with a concise engineering memo saved privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` CSV files in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal bench configurations (`R_IMG_1` and `R_IMG_2`) whose exact step-by-step arithmetic appears in the separate worked reference `assignments/capstone-worked-example.md`. Reconcile your script against both rehearsal rows before evaluating candidate rows so unit conversions (degrees to radians, $\mathrm{nm}$ to $\mu\mathrm{m}$ and $\mathrm{mm}$, $\mathrm{m}^{-1}$ to $\mathrm{mm}$, $\mathrm{MHz}$ to $\mathrm{Hz}$) are verified completely.
- `assignments/capstone-candidates.csv` supplies four evaluation candidates (`P_IMG_1` through `P_IMG_4`) engineered to test distinct single- and multi-link physical and economic trade-offs across all five modalities.

Both CSV files share thirty-one columns: `candidate_id`, `data_status`, `ct_mu_insert_cm_inv`, `ct_mu_water_cm_inv`, `ct_diameter_cm`, `ct_fluence_mm2`, `ct_lesion_area_mm2`, `ct_contrast_C`, `mri_T1_ms`, `mri_TR_ms`, `mri_flip_deg`, `mri_S0`, `mri_sigma_noise`, `mri_dk_m_inv`, `mri_phantom_diam_mm`, `us_f0_MHz`, `us_c_m_s`, `us_N_cyc`, `us_alpha0_dB_cm_MHz`, `us_depth_cm`, `us_dr_limit_dB`, `oct_lambda0_nm`, `oct_dlambda_nm`, `oct_n_ref`, `oct_pixel_dlambda_nm`, `iq_dprime`, `cap_BOM_CU`, `var_CU_per_scan`, `annual_scans`, `core_benchmark_CU`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled synthetic phantom-imaging screening equations

Compute each of the five links independently from raw CSV columns and report **separate pass/fail flags per link**. Never collapse distinct physical bottlenecks into a single weighted score, because superb OCT resolution or high CT Rose SNR cannot rescue an aliased MRI phantom or an ultrasound echo lost below electronic noise!

### Link 1: CT phantom HU calibration accuracy and Rose-criterion detectability (`ct`)

A synthetic cylindrical water phantom of diameter $D_{\mathrm{CT}}$ ($\mathrm{cm}$, reference attenuation $\mu_w$ in $\mathrm{cm}^{-1}$) embeds both a PMMA acrylic calibration rod ($\mu_{\mathrm{ins}}$, target anchor $+120.0\ \mathrm{HU}$) and a low-contrast circular insert of area $A_{\mathrm{lesion}}$ ($\mathrm{mm}^2$) and Weber contrast $C$ illuminated by incident fluence $\Phi_0$ ($\mathrm{mm}^{-2}$). Evaluate Hounsfield calibration and transmitted Rose-criterion object SNR:

$$
\mathrm{HU}_{\mathrm{ins}} = 1000\,\frac{\mu_{\mathrm{ins}} - \mu_w}{\mu_w}, \qquad T_{\mathrm{CT}} = \exp(-\mu_w\,D_{\mathrm{CT}}), \qquad \mathrm{SNR}_{\mathrm{Rose}} = C\,\sqrt{\Phi_0\,T_{\mathrm{CT}}\,A_{\mathrm{lesion}}}.
$$

*Synthetic teaching screen 1:* $\mathrm{SNR}_{\mathrm{Rose}} \ge 6.0$ **and** $|\mathrm{HU}_{\mathrm{ins}} - 120.0| \le 15.0\ \mathrm{HU}$. Both quantum detectability and quantitative HU calibration accuracy must hold simultaneously.

### Link 2: MRI SPGR phantom contrast SNR and Nyquist FOV aliasing (`mri`)

For a doped-water phantom compartment ($T_1$, $\mathrm{TR}$, excitation flip angle $\alpha$ converted from degrees to radians, signal scale $S_0$, noise standard deviation $\sigma_{\mathrm{noise}}$) scanned with phase-encoding k-space step $\Delta k_y$ ($\mathrm{m}^{-1}$) across phantom outer diameter $D_{\mathrm{ph}}$ ($\mathrm{mm}$):

$$
E_1 = \exp\!\left(-\frac{\mathrm{TR}}{T_1}\right), \qquad S_{\mathrm{SPGR}} = S_0\,\frac{(1 - E_1)\sin\alpha}{1 - E_1\cos\alpha}, \qquad \mathrm{SNR}_{\mathrm{MRI}} = \frac{S_{\mathrm{SPGR}}}{\sigma_{\mathrm{noise}}}, \qquad \mathrm{FOV}_{\mathrm{mm}} = \frac{1000}{\Delta k_y}.
$$

*Synthetic teaching screen 2:* $\mathrm{SNR}_{\mathrm{MRI}} \ge 20.0$ **and** $\mathrm{FOV}_{\mathrm{mm}} \ge D_{\mathrm{ph}}$. Note how $\alpha$ far above the $35^\circ$ Ernst angle kills $\mathrm{SNR}_{\mathrm{MRI}}$, while coarse $\Delta k_y$ triggers wrap-around aliasing!

### Link 3: Pulse-echo ultrasound axial resolution and two-way attenuation (`ultrasound`)

For an $N_{\mathrm{cyc}}$-cycle ultrasound burst at center frequency $f_0$ ($\mathrm{MHz}$) probing depth $d$ ($\mathrm{cm}$) inside a graphite-agar phantom ($c$ in $\mathrm{m/s}$, linear attenuation slope $\alpha_0$ in $\mathrm{dB/(cm\cdot MHz)}$, receiver dynamic range $\mathrm{DR}_{\mathrm{limit}}$ in $\mathrm{dB}$):

$$
\Delta z_{\mathrm{ax}}\,(\mathrm{mm}) = \frac{N_{\mathrm{cyc}}\,c}{2\,f_0 \times 10^6} \times 10^3, \qquad \mathrm{Loss}_{\mathrm{2w}}\,(\mathrm{dB}) = \alpha_0\,f_0\,(2\,d).
$$

Observe the classic **dual-sided frequency window**! At $c = 1540\ \mathrm{m/s}$, $N_{\mathrm{cyc}} = 3.0$, $\alpha_0 = 0.50\ \mathrm{dB/(cm\cdot MHz)}$, $d = 6.0\ \mathrm{cm}$, and $\mathrm{DR}_{\mathrm{limit}} = 45.0\ \mathrm{dB}$, clearing $\Delta z_{\mathrm{ax}} \le 0.500\ \mathrm{mm}$ requires $f_0 \ge 4.62\ \mathrm{MHz}$, while clearing $\mathrm{Loss}_{\mathrm{2w}} \le 45.0\ \mathrm{dB}$ caps $f_0 \le 7.50\ \mathrm{MHz}$!

*Synthetic teaching screen 3:* $\Delta z_{\mathrm{ax}} \le 0.500\ \mathrm{mm}$ **and** $\mathrm{Loss}_{\mathrm{2w}} \le \mathrm{DR}_{\mathrm{limit}}$.

### Link 4: Spectral-domain OCT axial resolution, Nyquist max depth & ROC AUC (`oct_iq`)

For a Gaussian broadband SD-OCT source ($\lambda_0, \Delta\lambda$ in $\mathrm{nm}$, spectrometer pixel spacing $\delta\lambda$ in $\mathrm{nm}$, phantom refractive index $n$) paired with synthetic linear-observer detectability index $d'$:

$$
\Delta z_{\mathrm{OCT}}\,(\mu\mathrm{m}) = \frac{2\ln 2}{\pi}\,\frac{\lambda_0^2}{n\,\Delta\lambda} \times 10^{-3}, \qquad z_{\max}\,(\mathrm{mm}) = \frac{\lambda_0^2}{4\,n\,\delta\lambda} \times 10^{-6}, \qquad \mathrm{AUC}_{\%} = 50\left[1 + \mathrm{erf}\!\left(\frac{d'}{2}\right)\right].
$$

*Synthetic teaching screen 4:* $\Delta z_{\mathrm{OCT}} \le 6.00\ \mu\mathrm{m}$ **and** $z_{\max} \ge 2.00\ \mathrm{mm}$ **and** $\mathrm{AUC}_{\%} \ge 90.0\%$.

### Link 5: Open-hardware capital BOM ceiling and amortized scan cost (`economics`)

For capital BOM $C_{\mathrm{cap}}$ ($\mathrm{CU}$), variable consumables $c_{\mathrm{var}}$ ($\mathrm{CU/scan}$), annual volume $N_{\mathrm{scans}}$, and shared-core rental benchmark $C_{\mathrm{bench}}$ ($\mathrm{CU/scan}$):

$$
C_{\mathrm{scan}} = \frac{C_{\mathrm{cap}}}{N_{\mathrm{scans}}} + c_{\mathrm{var}}.
$$

*Synthetic teaching screen 5:* $C_{\mathrm{cap}} \le 20{,}000\ \mathrm{CU}$ **and** $C_{\mathrm{scan}} \le C_{\mathrm{bench}}$. Check both sub-conditions separately so under-utilized hardware that meets capital budget yet overshoots per-scan amortization is caught immediately!

## Fully worked example

Verify every equation and unit conversion end-to-end on rehearsal bench `R_IMG_1` from `assignments/capstone-rehearsal.csv` before auditing `P_IMG_1` through `P_IMG_4`:

1. **Link 1 (CT calibration & Rose SNR):** Acrylic $\mu_{\mathrm{ins}} = 0.2184\ \mathrm{cm}^{-1}$ vs. water $\mu_w = 0.1950\ \mathrm{cm}^{-1}$ yields $\mathrm{HU}_{\mathrm{ins}} = 1000(0.0234 / 0.1950) = 120.0\ \mathrm{HU}$ (exact match to $120 \pm 15\ \mathrm{HU}$). Across $D = 16.0\ \mathrm{cm}$, transmission is $T_{\mathrm{CT}} = e^{-3.120} = 0.044157$, giving detected target fluence $\Phi_{\mathrm{det}} A = (120{,}000)(0.044157)(4.00) = 21{,}195.4$ photons and $\mathrm{SNR}_{\mathrm{Rose}} = 0.050\sqrt{21{,}195.4} = 7.28$ (**pass**, $\ge 6.0$).
2. **Link 2 (MRI SPGR & FOV):** With $E_1 = e^{-50/250} = 0.818731$ and $\alpha = 35.0^\circ = 0.610865\ \mathrm{rad}$ ($\sin\alpha = 0.573576$, $\cos\alpha = 0.819152$), steady-state signal is $S_{\mathrm{SPGR}} = 100(0.181269)(0.573576)/(1 - 0.670665) = 31.57\ \text{a.u.}$, yielding $\mathrm{SNR}_{\mathrm{MRI}} = 31.57 / 1.00 = 31.57$ ($\ge 20.0$). Phase-encode step $\Delta k_y = 5.0\ \mathrm{m}^{-1}$ gives $\mathrm{FOV} = 1000 / 5.0 = 200.0\ \mathrm{mm} \ge 160.0\ \mathrm{mm}$ (**pass**).
3. **Link 3 (Ultrasound resolution & attenuation):** At $f_0 = 5.0\ \mathrm{MHz}$, $c = 1540\ \mathrm{m/s}$, $N_{\mathrm{cyc}} = 3.0$, axial resolution is $\Delta z_{\mathrm{ax}} = 3.0(1540)/(2 \times 5 \times 10^6) \times 10^3 = 0.4620\ \mathrm{mm}$ ($\le 0.500\ \mathrm{mm}$) and two-way attenuation across $2d = 12.0\ \mathrm{cm}$ is $0.50(5.0)(12.0) = 30.0\ \mathrm{dB}$ ($\le 45.0\ \mathrm{dB}$) (**pass**).
4. **Link 4 (OCT & ROC AUC):** At $\lambda_0 = 840\ \mathrm{nm}$, $\Delta\lambda = 50\ \mathrm{nm}$, $\delta\lambda = 0.050\ \mathrm{nm}$, $n = 1.40$, and $d' = 2.10$: $\Delta z_{\mathrm{OCT}} = 0.441271(705{,}600)/(70.0) \times 10^{-3} = 4.45\ \mu\mathrm{m}$ ($\le 6.00\ \mu\mathrm{m}$), $z_{\max} = 705{,}600 / (5.60 \times 0.050) \times 10^{-6} = 2.52\ \mathrm{mm}$ ($\ge 2.00\ \mathrm{mm}$), and $\mathrm{AUC} = 50(1 + \mathrm{erf}(1.05)) = 93.12\%$ ($\ge 90.0\%$) (**pass**).
5. **Link 5 (Open-hardware BOM & scan cost):** $C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$ ($\le 20{,}000\ \mathrm{CU}$) amortized over $300$ annual scans plus $15.0\ \mathrm{CU/scan}$ gives $C_{\mathrm{scan}} = 40.0 + 15.0 = 55.00\ \mathrm{CU/scan}$ ($\le 75.0\ \mathrm{CU/scan}$) (**pass**).

Contrast `R_IMG_1` against rehearsal bench `R_IMG_2`: it passes CT ($120.0\ \mathrm{HU}$, $\mathrm{SNR}_{\mathrm{Rose}} = 6.97$) and OCT/ROC ($4.45\ \mu\mathrm{m}$, $2.52\ \mathrm{mm}$, $92.14\%$), yet fails Link 2 ($\mathrm{FOV} = 125.0\ \mathrm{mm} < 160.0\ \mathrm{mm}$ at $\Delta k_y = 8.0\ \mathrm{m}^{-1}$), fails Link 3 ($\mathrm{Loss}_{\mathrm{2w}} = 60.0\ \mathrm{dB} > 45.0\ \mathrm{dB}$ at $10.0\ \mathrm{MHz}$ despite crisp $0.231\ \mathrm{mm}$ axial resolution!), and fails Link 5 ($24{,}000\ \mathrm{CU}$ BOM, $100.0\ \mathrm{CU/scan}$).

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Complete the five private self-assessment milestones in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline build):** Implement all five links with explicit SI conversions and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_IMG_1` and `R_IMG_2` against `assignments/capstone-worked-example.md` with per-link pass/fail flags.
- **Milestone M3 (Candidate audit):** Screen `P_IMG_1` through `P_IMG_4`, confirm `P_IMG_2` as the unique all-pass bench, and diagnose each failing candidate's bottlenecks.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb `R_IMG_1` ($+4\ \mathrm{cm}$ CT phantom, $R = 2.0 / g = 1.15$ MRI SENSE, $+25\%$ ultrasound frequency) as analyzed in Module 16, and diagnose rank-1 single-chord CT degeneracy.
- **Milestone M5 (Scope & non-clinical limitations memo):** Document at least two model idealizations with non-clinical analytical bounds and explicitly disclaim clinical diagnosis, human imaging, patient radiological exposure, FDA 510(k) device clearance, academic credit, and HR credentialing.

Avoid four classic calculation traps: (1) forgetting to convert `mri_flip_deg` from degrees to radians before calling `sin` and `cos`; (2) forgetting the factor of $2$ in ultrasound two-way path $2 d$; (3) confusing `oct_dlambda_nm` (source bandwidth $\Delta\lambda$ in $\Delta z_{\mathrm{OCT}}$) with `oct_pixel_dlambda_nm` (spectrometer pixel spacing $\delta\lambda$ in $z_{\max}$); and (4) omitting dual-sided checks so `P_IMG_4` (passing $16{,}000\ \mathrm{CU} \le 20{,}000\ \mathrm{CU}$ yet failing $95.0 > 75.0\ \mathrm{CU/scan}$) slips past Link 5!

## Out of scope

Never represent any passing synthetic capstone configuration as suitable for human imaging, clinical diagnosis, patient radiological exposure, or FDA 510(k) submission. This capstone serves strictly educational mastery of multi-modality imaging physics, unit discipline, coupled trade-offs, and honest model boundaries.
