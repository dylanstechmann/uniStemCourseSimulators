# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes verified outputs for `assignments/capstone-candidates.csv`. Every arithmetic step and SI unit conversion is written explicitly so learners can audit their own spreadsheets or Python scripts independently. This material belongs to an AI-assisted personal hobby and learning open-source STEM project; it is strictly computational, synthetic, unreviewed, formative-only, and strictly non-clinical, non-diagnostic, and non-implant. Passing all five algebraic screens confers zero clinical neurology utility, zero human neurosurgery or neural-implant approval, zero diagnostic EEG/MRI or FDA/IDE/IRB regulatory certification, zero academic credit, and zero HR credentialing.

## Screening thresholds summary

Every candidate models a synthetic five-link multiscale neural engineering and brain aging biophysics configuration with the following five independent dual-sided teaching screens:

1. **Link 1 — Passive dendritic cable attenuation & time constant (`cable`):** $\lambda = 10^6\sqrt{a R_m / (2 R_i)}$, $V_{\mathrm{frac},\%} = 100\exp(-x_{\mathrm{syn}}/\lambda) \ge 45.0\%$ **and** $\tau_m = 1000 R_m C_m \le 25.0\ \mathrm{ms}$.
2. **Link 2 — Extracellular spike-sorting SNR & thermal noise (`recording`):** $v_{n,\mathrm{elec}} = 1000\sqrt{4 k_B T R_e \Delta f}$, $v_{\mathrm{tot}} = \sqrt{v_{n,\mathrm{elec}}^2 + v_{\mathrm{AFE}}^2} \le 0.0150\ \mathrm{mV}$, $V_{\mathrm{pk}} = 1000\,I_0 / (4\pi \sigma_e r)$, **and** $\mathrm{SNR} = V_{\mathrm{pk}} / v_{\mathrm{tot}} \ge 6.00$.
3. **Link 3 — Optogenetic penetration depth & bio-heat ceiling (`optogenetics`):** $z_{\max} = \ln(I_0 / I_{\mathrm{th}}) / \mu_{\mathrm{eff}} \ge 0.800\ \mathrm{mm}$ **and** $\Delta T = P_{\mathrm{opt}} R_{\mathrm{th}} \le 1.00\ \mathrm{K}$.
4. **Link 4 — Glymphatic + BBB clearance & proteostasis margin (`aging_clearance`):** $k_{\mathrm{tot}} = k_{\mathrm{glym}} + k_{\mathrm{BBB}}$, $C_{\mathrm{ss}} = S_{\mathrm{prod}} / k_{\mathrm{tot}} \le C_{\mathrm{crit}}$ ($16.0\ \mathrm{nM}$) **and** $t_{1/2} = \ln 2 / k_{\mathrm{tot}} \le 3.00\ \mathrm{h}$.
5. **Link 5 — Open-hardware 8-channel rig BOM & session amortization (`economics`):** $C_{\mathrm{cap}} \le 6000\ \mathrm{CU}$ **and** $C_{\mathrm{sess}} = C_{\mathrm{cap}} / N_{\mathrm{sess}} + c_{\mathrm{var}} \le C_{\mathrm{bench}}$ ($45.0\ \mathrm{CU/session}$).

## Rehearsal configuration R_NEURO_1

Inputs: $a = 1.25\ \mu\mathrm{m}$, $R_m = 2.00\ \Omega\cdot\mathrm{m}^2$, $R_i = 1.00\ \Omega\cdot\mathrm{m}$, $C_m = 0.010\ \mathrm{C/(V\cdot m^2)}$, $x_{\mathrm{syn}} = 600.0\ \mu\mathrm{m}$; $R_e = 400{,}000\ \Omega$, $\Delta f = 6000\ \mathrm{Hz}$, $T = 310.15\ \mathrm{K}$, $v_{\mathrm{AFE}} = 0.0060\ \mathrm{mV}$, $I_0 = 36.0\ \mathrm{nA}$, $\sigma_e = 0.300\ \Omega^{-1}\mathrm{m}^{-1}$, $r = 80.0\ \mu\mathrm{m}$; $I_0^{\mathrm{opt}} = 2.00\ \mathrm{W/cm}^2$, $I_{\mathrm{th}} = 0.100\ \mathrm{W/cm}^2$, $\mu_{\mathrm{eff}} = 2.50\ \mathrm{mm}^{-1}$, $P_{\mathrm{opt}} = 0.00500\ \mathrm{W}$, $R_{\mathrm{th}} = 140.0\ \mathrm{K/W}$; $S_{\mathrm{prod}} = 3.60\ \mathrm{nM/h}$, $k_{\mathrm{glym}} = 0.180\ \mathrm{h}^{-1}$, $k_{\mathrm{BBB}} = 0.120\ \mathrm{h}^{-1}$, $C_{\mathrm{crit}} = 16.0\ \mathrm{nM}$; $C_{\mathrm{cap}} = 4200\ \mathrm{CU}$, $c_{\mathrm{var}} = 12.0\ \mathrm{CU/session}$, $N_{\mathrm{sess}} = 200$, $C_{\mathrm{bench}} = 45.0\ \mathrm{CU/session}$.

- **Link 1 (Cable):**
  $$
  \lambda = 10^6\sqrt{\frac{(1.25 \times 10^{-6})(2.00)}{2(1.00)}} = 1118.03\ \mu\mathrm{m}, \qquad V_{\mathrm{frac}} = 100\exp\!\left(-\frac{600.0}{1118.03}\right) = 58.47\%\ (\ge 45.0\%), \qquad \tau_m = 20.00\ \mathrm{ms}\ (\le 25.0)\quad (\text{pass}).
  $$
- **Link 2 (Recording):**
  $$
  v_{n,\mathrm{elec}} = 0.006412\ \mathrm{mV}, \qquad v_{\mathrm{tot}} = \sqrt{0.006412^2 + 0.0060^2} = 0.008781\ \mathrm{mV}\ (\le 0.0150),
  $$
  $$
  V_{\mathrm{pk}} = 0.11937\ \mathrm{mV}, \qquad \mathrm{SNR} = \frac{0.11937}{0.008781} = 13.59\ (\ge 6.00)\quad (\text{pass}).
  $$
- **Link 3 (Optogenetics):**
  $$
  z_{\max} = \frac{\ln(20.0)}{2.50} = 1.198\ \mathrm{mm}\ (\ge 0.800), \qquad \Delta T = (0.00500)(140.0) = 0.700\ \mathrm{K}\ (\le 1.00)\quad (\text{pass}).
  $$
- **Link 4 (Aging Clearance):** $k_{\mathrm{tot}} = 0.180 + 0.120 = 0.300\ \mathrm{h}^{-1}$,
  $$
  C_{\mathrm{ss}} = \frac{3.60}{0.300} = 12.00\ \mathrm{nM}\ (\le 16.0), \qquad t_{1/2} = \frac{\ln 2}{0.300} = 2.310\ \mathrm{h}\ (\le 3.00)\quad (\text{pass}).
  $$
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 4200 \le 6000\ \mathrm{CU}$ and $C_{\mathrm{sess}} = 4200 / 200 + 12.0 = 33.00 \le 45.0\ \mathrm{CU/session}$ (**pass**).

`R_NEURO_1` clears all five synthetic multiscale screens with clean engineering margins.

## Rehearsal configuration R_NEURO_2

Inputs differing from `R_NEURO_1`: $R_e = 2{,}500{,}000\ \Omega$, $r = 140.0\ \mu\mathrm{m}$; $k_{\mathrm{glym}} = 0.080\ \mathrm{h}^{-1}$, $k_{\mathrm{BBB}} = 0.100\ \mathrm{h}^{-1}$; $C_{\mathrm{cap}} = 7500\ \mathrm{CU}$, $c_{\mathrm{var}} = 18.0\ \mathrm{CU/session}$.

- **Link 1 (Cable):** $V_{\mathrm{frac}} = 58.47\%$, $\tau_m = 20.00\ \mathrm{ms}$ (**pass**).
- **Link 2 (Recording):** $v_{n,\mathrm{elec}} = 0.01603\ \mathrm{mV}$, $v_{\mathrm{tot}} = 0.01712\ \mathrm{mV} > 0.0150\ \mathrm{mV}$, $V_{\mathrm{pk}} = 0.06821\ \mathrm{mV}$, $\mathrm{SNR} = 3.99 < 6.00$ (**fails**!).
- **Link 3 (Optogenetics):** $z_{\max} = 1.198\ \mathrm{mm}$, $\Delta T = 0.700\ \mathrm{K}$ (**pass**).
- **Link 4 (Aging Clearance):** $k_{\mathrm{tot}} = 0.180\ \mathrm{h}^{-1}$, $C_{\mathrm{ss}} = 20.00\ \mathrm{nM} > 16.0\ \mathrm{nM}$, $t_{1/2} = 3.851\ \mathrm{h} > 3.00\ \mathrm{h}$ (**fails**!).
- **Link 5 (Economics):** $C_{\mathrm{cap}} = 7500 > 6000\ \mathrm{CU}$ and $C_{\mathrm{sess}} = 7500 / 200 + 18.0 = 55.50 > 45.0\ \mathrm{CU/session}$ (**fails**!).

`R_NEURO_2` passes passive cable and optogenetics links yet fails recording, aging clearance, and economics, illustrating why independent per-link pass/fail flags are mandatory.

## Candidate dataset summary

| Candidate | $V_{\mathrm{frac}}$ (%) | $\tau_m$ (ms) | $v_{\mathrm{tot}}$ (mV) | SNR | $z_{\max}$ (mm) | $\Delta T$ (K) | $C_{\mathrm{ss}}$ (nM) | $t_{1/2}$ (h) | $C_{\mathrm{sess}}$ (CU) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_NEURO_1 | 36.71 | 28.00 | 0.008781 | 13.59 | 1.198 | 0.700 | 12.00 | 2.310 | 49.00 | cable, economics |
| P_NEURO_2 | 62.29 | 18.00 | 0.007472 | 18.26 | 1.362 | 0.630 | 10.59 | 2.039 | 29.00 | none |
| P_NEURO_3 | 58.47 | 20.00 | 0.008781 | 13.59 | 0.599 | 1.260 | 18.00 | 3.466 | 33.00 | aging_clearance, optogenetics |
| P_NEURO_4 | 58.47 | 20.00 | 0.011335 | 5.27 | 1.198 | 1.190 | 12.00 | 2.310 | 55.00 | economics, optogenetics, recording |

## Scope and limitations reminder

Only `R_NEURO_1` (rehearsal) and `P_NEURO_2` (evaluation) satisfy all five synthetic screens simultaneously. Observe that `P_NEURO_4` clears the $6000\ \mathrm{CU}$ capital BOM ceiling ($5000\ \mathrm{CU}$) yet fails Link 5 because $125$ annual sessions plus $15.0\ \mathrm{CU/session}$ consumables produce $C_{\mathrm{sess}} = 55.00 > 45.0\ \mathrm{CU/session}$. Passing these computational screens never establishes clinical neurology suitability, human neurosurgical safety, diagnostic EEG/MRI utility, or FDA/IDE/IRB approval.
