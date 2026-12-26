# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes verified outputs for `assignments/capstone-candidates.csv`. Every arithmetic step and unit conversion is written explicitly so learners can audit their own spreadsheets or Python scripts independently. This material belongs to an AI-assisted personal hobby and learning open-source STEM project; it is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic. Passing all five algebraic screens confers zero clinical diagnostic approval, zero human imaging or patient radiological exposure authorization, zero FDA 510(k) device clearance, zero academic credit, and zero HR credentialing.

## Screening thresholds summary

Every candidate models a synthetic five-modality water/agar/acrylic/polymer phantom calibration bench with the following five independent dual-sided teaching screens:

1. **Link 1 — CT HU calibration & Rose detectability (`ct`):** $\mathrm{HU}_{\mathrm{ins}} = 1000(\mu_{\mathrm{ins}} - \mu_w)/\mu_w$ within $120.0 \pm 15.0\ \mathrm{HU}$ **and** $\mathrm{SNR}_{\mathrm{Rose}} = C\sqrt{\Phi_0 e^{-\mu_w D_{\mathrm{CT}}} A_{\mathrm{lesion}}} \ge 6.0$.
2. **Link 2 — MRI SPGR SNR & Nyquist FOV (`mri`):** $\mathrm{SNR}_{\mathrm{MRI}} = S_0(1 - E_1)\sin\alpha / [\sigma_{\mathrm{noise}}(1 - E_1\cos\alpha)] \ge 20.0$ (with $E_1 = e^{-\mathrm{TR}/T_1}$) **and** $\mathrm{FOV}_{\mathrm{mm}} = 1000 / \Delta k_y \ge D_{\mathrm{ph}}$.
3. **Link 3 — Ultrasound axial resolution & two-way attenuation (`ultrasound`):** $\Delta z_{\mathrm{ax}} = N_{\mathrm{cyc}} c / (2 f_0 \times 10^6) \times 10^3 \le 0.500\ \mathrm{mm}$ **and** $\mathrm{Loss}_{\mathrm{2w}} = \alpha_0 f_0 (2 d) \le \mathrm{DR}_{\mathrm{limit}}$.
4. **Link 4 — OCT resolution, Nyquist depth & ROC AUC (`oct_iq`):** $\Delta z_{\mathrm{OCT}} = (2\ln 2/\pi)\lambda_0^2/(n\Delta\lambda) \times 10^{-3} \le 6.00\ \mu\mathrm{m}$, $z_{\max} = \lambda_0^2 / (4 n \delta\lambda) \times 10^{-6} \ge 2.00\ \mathrm{mm}$, **and** $\mathrm{AUC}_{\%} = 50(1 + \mathrm{erf}(d'/2)) \ge 90.0\%$.
5. **Link 5 — Open-hardware BOM & amortized scan cost (`economics`):** $C_{\mathrm{cap}} \le 20{,}000\ \mathrm{CU}$ **and** $C_{\mathrm{scan}} = C_{\mathrm{cap}}/N_{\mathrm{scans}} + c_{\mathrm{var}} \le C_{\mathrm{bench}}$.

## Rehearsal configuration R_IMG_1

Inputs: $\mu_{\mathrm{ins}} = 0.2184\ \mathrm{cm}^{-1}$, $\mu_w = 0.1950\ \mathrm{cm}^{-1}$, $D_{\mathrm{CT}} = 16.0\ \mathrm{cm}$, $\Phi_0 = 120{,}000\ \mathrm{mm}^{-2}$, $A = 4.0\ \mathrm{mm}^2$, $C = 0.050$; $T_1 = 250.0\ \mathrm{ms}$, $\mathrm{TR} = 50.0\ \mathrm{ms}$, $\alpha = 35.0^\circ$, $S_0 = 100.0$, $\sigma_{\mathrm{noise}} = 1.00$, $\Delta k_y = 5.0\ \mathrm{m}^{-1}$, $D_{\mathrm{ph}} = 160.0\ \mathrm{mm}$; $f_0 = 5.0\ \mathrm{MHz}$, $c = 1540.0\ \mathrm{m/s}$, $N_{\mathrm{cyc}} = 3.0$, $\alpha_0 = 0.50\ \mathrm{dB/(cm\cdot MHz)}$, $d = 6.0\ \mathrm{cm}$, $\mathrm{DR}_{\mathrm{limit}} = 45.0\ \mathrm{dB}$; $\lambda_0 = 840.0\ \mathrm{nm}$, $\Delta\lambda = 50.0\ \mathrm{nm}$, $n = 1.40$, $\delta\lambda = 0.050\ \mathrm{nm}$, $d' = 2.10$; $C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$, $c_{\mathrm{var}} = 15.0\ \mathrm{CU/scan}$, $N_{\mathrm{scans}} = 300$, $C_{\mathrm{bench}} = 75.0\ \mathrm{CU/scan}$.

- **Link 1 (CT):** $\mathrm{HU}_{\mathrm{ins}} = 1000(0.2184 - 0.1950)/0.1950 = 120.0\ \mathrm{HU}$ (within $120 \pm 15$). Transmission $T_{\mathrm{CT}} = e^{-3.120} = 0.044157$, so $\Phi_0 T_{\mathrm{CT}} A = 21{,}195.4$:
  $$
  \mathrm{SNR}_{\mathrm{Rose}} = 0.050\sqrt{21{,}195.4} = 7.28 \quad (\text{pass}, \ge 6.0).
  $$
- **Link 2 (MRI):** $E_1 = e^{-0.20} = 0.818731$, $\alpha = 0.610865\ \mathrm{rad}$ ($\sin\alpha = 0.573576$, $\cos\alpha = 0.819152$):
  $$
  \mathrm{SNR}_{\mathrm{MRI}} = \frac{100.0(0.181269)(0.573576)}{1.00(1 - 0.818731 \times 0.819152)} = 31.57 \ (\ge 20.0), \qquad \mathrm{FOV} = \frac{1000}{5.0} = 200.0\ \mathrm{mm} \ (\ge 160.0) \quad (\text{pass}).
  $$
- **Link 3 (Ultrasound):**
  $$
  \Delta z_{\mathrm{ax}} = \frac{3.0(1540.0)}{2(5.0 \times 10^6)} \times 10^3 = 0.4620\ \mathrm{mm} \ (\le 0.500), \qquad \mathrm{Loss}_{\mathrm{2w}} = 0.50(5.0)(12.0) = 30.0\ \mathrm{dB} \ (\le 45.0) \quad (\text{pass}).
  $$
- **Link 4 (OCT & ROC):**
  $$
  \Delta z_{\mathrm{OCT}} = 0.441271\,\frac{840^2}{1.40 \times 50} \times 10^{-3} = 4.45\ \mu\mathrm{m}, \qquad z_{\max} = \frac{840^2}{4(1.40)(0.050)} \times 10^{-6} = 2.52\ \mathrm{mm},
  $$
  $$
  \mathrm{AUC}_{\%} = 50\bigl(1 + \mathrm{erf}(1.05)\bigr) = 93.12\% \quad (\text{pass}).
  $$
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$ ($\le 20{,}000$), and $C_{\mathrm{scan}} = 12{,}000 / 300 + 15.0 = 55.00\ \mathrm{CU/scan}$ ($\le 75.0$) (**pass**).

`R_IMG_1` satisfies all five synthetic multi-modality screens with comfortable margins.

## Rehearsal configuration R_IMG_2

Inputs differing from `R_IMG_1`: $\Phi_0 = 110{,}000\ \mathrm{mm}^{-2}$; $\sigma_{\mathrm{noise}} = 1.10$, $\Delta k_y = 8.0\ \mathrm{m}^{-1}$; $f_0 = 10.0\ \mathrm{MHz}$; $d' = 2.00$; $C_{\mathrm{cap}} = 24{,}000\ \mathrm{CU}$, $c_{\mathrm{var}} = 20.0\ \mathrm{CU/scan}$.

- **Link 1 (CT):** $\mathrm{HU}_{\mathrm{ins}} = 120.0\ \mathrm{HU}$, $\mathrm{SNR}_{\mathrm{Rose}} = 6.97$ (**pass**).
- **Link 2 (MRI):** $\mathrm{SNR}_{\mathrm{MRI}} = 28.70$ passes, yet $\mathrm{FOV} = 1000 / 8.0 = 125.0\ \mathrm{mm} < 160.0\ \mathrm{mm}$ (**fails** Nyquist aliasing!).
- **Link 3 (Ultrasound):** $\Delta z_{\mathrm{ax}} = 0.2310\ \mathrm{mm}$ passes sharply, yet $\mathrm{Loss}_{\mathrm{2w}} = 0.50(10.0)(12.0) = 60.0\ \mathrm{dB} > 45.0\ \mathrm{dB}$ (**fails** attenuation ceiling!).
- **Link 4 (OCT & ROC):** $\Delta z_{\mathrm{OCT}} = 4.45\ \mu\mathrm{m}$, $z_{\max} = 2.52\ \mathrm{mm}$, $\mathrm{AUC} = 92.14\%$ (**pass**).
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 24{,}000 > 20{,}000\ \mathrm{CU}$ and $C_{\mathrm{scan}} = 24{,}000 / 300 + 20.0 = 100.00 > 75.0\ \mathrm{CU/scan}$ (**fails**).

`R_IMG_2` passes CT and OCT/ROC yet fails MRI FOV, ultrasound attenuation, and BOM economics, demonstrating why independent per-link pass/fail flags are mandatory.

## Candidate dataset summary

| Candidate | $\mathrm{HU}_{\mathrm{ins}}$ | $\mathrm{SNR}_{\mathrm{Rose}}$ | $\mathrm{SNR}_{\mathrm{MRI}}$ | $\mathrm{FOV}$ ($\mathrm{mm}$) | $\Delta z_{\mathrm{ax}}$ ($\mathrm{mm}$) | $\mathrm{Loss}_{\mathrm{2w}}$ ($\mathrm{dB}$) | $\Delta z_{\mathrm{OCT}}$ ($\mu\mathrm{m}$) | $z_{\max}$ ($\mathrm{mm}$) | $\mathrm{AUC}$ (%) | $C_{\mathrm{scan}}$ (CU) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_IMG_1 | 80.0 | 4.12 | 31.15 | 200.0 | 0.4200 | 33.0 | 4.04 | 2.52 | 92.64 | 108.00 | ct, economics |
| P_IMG_2 | 122.1 | 7.86 | 35.08 | 200.0 | 0.3850 | 36.0 | 3.71 | 2.80 | 94.01 | 52.57 | none |
| P_IMG_3 | 120.0 | 7.43 | 31.25 | 200.0 | 0.9240 | 15.0 | 7.41 | 1.58 | 93.12 | 51.67 | oct_iq, ultrasound |
| P_IMG_4 | 120.0 | 7.28 | 16.65 | 200.0 | 0.4620 | 30.0 | 4.45 | 2.52 | 87.11 | 95.00 | economics, mri, oct_iq |

## Scope and limitations reminder

Only `R_IMG_1` (rehearsal) and `P_IMG_2` (evaluation) satisfy all five synthetic screens simultaneously. Observe that `P_IMG_4` passes the $20{,}000\ \mathrm{CU}$ capital cap ($16{,}000\ \mathrm{CU}$) yet fails Link 5 because $200$ annual scans yield $C_{\mathrm{scan}} = 95.00 > 75.0\ \mathrm{CU/scan}$. Passing these synthetic desktop screens never establishes clinical diagnosis, human imaging, patient radiological exposure authorization, or FDA 510(k) device clearance.
