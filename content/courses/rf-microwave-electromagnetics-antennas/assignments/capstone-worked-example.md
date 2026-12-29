# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` inputs from `assignments/capstone-rehearsal.csv` and summarizes the expected five-link screening outcomes for `assignments/capstone-candidates.csv`. Every intermediate SI quantity is stated explicitly so learners can audit their spreadsheets or Python scripts independently. This material belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all outputs are strictly educational, unreviewed, and formative-only, conferring **no FCC/ITU RF transmitter authorization, no medical-MRI SAR safety (IEC 60601-2-33 / FDA) clearance, no CISPR/CE/MIL-STD-461 regulatory EMC compliance certification, no RF burn or non-ionizing exposure clearance, no Professional Engineer (PE) stamp, no academic credit, and no HR credentialing**.

## Synthetic screening thresholds summary

Standardized CODATA constants across all candidates: $c = 2.99792458 \times 10^8\ \mathrm{m/s}$, $\mu_0 = 4\pi \times 10^{-7}\ \Omega\cdot\mathrm{s/m}$, $k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$, and $T_0 = 290.0\ \mathrm{K}$.

1. **Match, waveguide & resonator (`match_resonator`):** $\mathrm{VSWR}_L \le 1.80$, $L_{\mathrm{pre}} \le 1.60$, $B_{3\mathrm{dB}} \ge 1000.0\ \mathrm{kHz}$, and $1.25 \le r_{\mathrm{mode}} \le 1.90$.
2. **Friis link & receiver noise (`friis_noise_snr`):** $F_{\mathrm{cas}} \le 2.50$, $T_{\mathrm{sys}} \le 600.0\ \mathrm{K}$, and $\mathrm{SNR}_{\mathrm{out}} \ge 400.0$.
3. **Linearity & dynamic range (`linearity_sfdr`):** $\mathrm{IIP3}_{\mathrm{ant}} \ge 2500.0\ \mu\mathrm{J/s}$ and $\mathrm{SFDR}_V \ge 6000.0$.
4. **EMI shielding & ground loop (`emi_shielding`):** $S_{\mathrm{eff}} \ge 20.0$ and $V_{\mathrm{loop}} \le 2.00\ \mathrm{mV}$.
5. **Open-hardware bench economics (`bench_econ`):** $C_{\mathrm{cap}} \le 25{,}000.0\ \mathrm{CU}$ and $\mathrm{LCER} \le 45.0\ \mathrm{CU/run}$.

## Rehearsal candidate R_RF_1 (all five screens pass)

- **Match & resonator:** $|\Gamma_L| = 0.1829$, $\mathrm{VSWR}_L = 1.448$ ($\le 1.80$), $\eta_{\mathrm{mis}} = 0.9665$, $L_{\mathrm{line}} = 1.197$, $L_{\mathrm{pre}} = 1.239$ ($\le 1.60$), $Q_L = 2000$, $B_{3\mathrm{dB}} = 1500.0\ \mathrm{kHz}$ ($\ge 1000$), $f_{c,10} = 2{,}077{,}852\ \mathrm{kHz}$, $r_{\mathrm{mode}} = 1.444$ ($\in [1.25, 1.90]$) — **PASS**.
- **Friis noise & SNR:** $A_e = 95.36\ \mathrm{cm^2}$, $P_{r,\mathrm{ant}} = 4.553\ \mathrm{pW}$, $F_{\mathrm{cas}} = 1.982$ ($\le 2.50$), $T_{\mathrm{sys}} = 434.7\ \mathrm{K}$ ($\le 600$), $N_{\mathrm{sys}} = 6.002 \times 10^{-15}\ \mathrm{W}$, $\mathrm{SNR}_{\mathrm{out}} = 758.6$ ($\ge 400$) — **PASS**.
- **Linearity & SFDR:** $\mathrm{IIP3}_{\mathrm{ant}} = 3539.0\ \mu\mathrm{J/s}$ ($\ge 2500$), $\mathrm{SFDR}_V = 8385.4$ ($\ge 6000$) — **PASS**.
- **EMI shielding:** $\delta_s = 1.553\ \mu\mathrm{m}$, $S_{\mathrm{eff}} = 33.31$ ($\ge 20$), $E_{\mathrm{int}} = 0.3002\ \mathrm{V/m}$, $V_{\mathrm{loop}} = 0.944\ \mathrm{mV}$ ($\le 2.00$) — **PASS**.
- **Bench economics:** $\mathrm{CRF} = 0.1610$, $C_{\mathrm{ann}} = 2898.6\ \mathrm{CU/yr}$, $C_{\mathrm{cap}} = 18{,}000\ \mathrm{CU}$ ($\le 25{,}000$), $\mathrm{LCER} = 35.32\ \mathrm{CU/run}$ ($\le 45.0$) — **PASS**.

## Rehearsal candidate R_RF_2 (fails match_resonator, friis_noise_snr, and emi_shielding)

Key altered inputs relative to `R_RF_1`: $R_L = 120.0\ \Omega$, $X_L = 45.0\ \Omega$, $\alpha = 0.140\ \mathrm{m^{-1}}$, $\ell = 2.00\ \mathrm{m}$, $F_1 = 1.60$, $G_1 = 12.0$, $F_2 = 10.0$, $\ell_{\mathrm{slot}} = 8.00\ \mathrm{mm}$, $A_{\mathrm{loop}} = 2.00\ \mathrm{cm^2}$.

- **Match & resonator:** $|\Gamma_L| = 0.4732$, $\mathrm{VSWR}_L = 2.797$ ($> 1.80$), $L_{\mathrm{line}} = 1.751$, $L_{\mathrm{pre}} = 2.256$ ($> 1.60$), $B_{3\mathrm{dB}} = 1500.0\ \mathrm{kHz}$, $r_{\mathrm{mode}} = 1.444$ — **FAIL**.
- **Friis noise & SNR:** $F_{\mathrm{cas}} = 5.301$ ($> 2.50$), $T_{\mathrm{sys}} = 1397.3\ \mathrm{K}$ ($> 600$), $\mathrm{SNR}_{\mathrm{out}} = 236.0$ ($< 400$) — **FAIL**.
- **Linearity & SFDR:** $\mathrm{IIP3}_{\mathrm{ant}} = 9023.3\ \mu\mathrm{J/s}$ ($\ge 2500$), $\mathrm{SFDR}_V = 7762.3$ ($\ge 6000$) — **PASS**.
- **EMI shielding:** $S_{\mathrm{eff}} = 6.25$ ($< 20$), $E_{\mathrm{int}} = 1.601\ \mathrm{V/m}$, $V_{\mathrm{loop}} = 20.134\ \mathrm{mV}$ ($> 2.00$) — **FAIL**.
- **Bench economics:** $C_{\mathrm{cap}} = 18{,}000\ \mathrm{CU}$, $\mathrm{LCER} = 35.32\ \mathrm{CU/run}$ — **PASS**.

## Evaluation candidate summary (`assignments/capstone-candidates.csv`)

| Candidate | $\mathrm{VSWR}_L$ | $L_{\mathrm{pre}}$ | $B_{3\mathrm{dB}}$ (kHz) | $r_{\mathrm{mode}}$ | $F_{\mathrm{cas}}$ | $T_{\mathrm{sys}}$ (K) | $\mathrm{SNR}_{\mathrm{out}}$ | $\mathrm{IIP3}_{\mathrm{ant}}$ (µJ/s) | $\mathrm{SFDR}_V$ | $S_{\mathrm{eff}}$ | $V_{\mathrm{loop}}$ (mV) | $\mathrm{LCER}$ (CU/run) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| P_RF_1 | 1.237 | 1.175 | 1500.0 | 1.444 | 1.459 | 283.1 | 1164.9 | 559.5 | 5231.2 | 33.31 | 0.944 | 35.32 | linearity_sfdr |
| P_RF_2 | 1.208 | 1.124 | 1666.7 | 1.444 | 1.635 | 334.1 | 1151.5 | 3429.1 | 9058.7 | 49.97 | 0.503 | 33.71 | none |
| P_RF_3 | 1.837 | 2.694 | 840.0 | 2.001 | 4.939 | 1292.3 | 255.2 | 8289.3 | 7745.0 | 33.31 | 0.944 | 35.32 | match_resonator, friis_noise_snr |
| P_RF_4 | 1.448 | 1.239 | 1500.0 | 1.444 | 1.982 | 434.7 | 758.6 | 3539.0 | 8385.4 | 8.33 | 22.651 | 58.35 | emi_shielding, bench_econ |

## Engineering interpretation and scope boundary

Candidate `P_RF_2` is the unique all-pass design, combining a well-matched low-loss coax jumper ($\mathrm{VSWR}_L = 1.208$, $L_{\mathrm{pre}} = 1.124$), unimodal WR-284 waveguide ($r_{\mathrm{mode}} = 1.444$), adequate preselector bandwidth ($1666.7\ \mathrm{kHz}$), balanced $G_1 = 22.0$ LNA ($F_{\mathrm{cas}} = 1.635$, $\mathrm{SNR}_{\mathrm{out}} = 1151.5$, $\mathrm{IIP3}_{\mathrm{ant}} = 3429.1\ \mu\mathrm{J/s}$, $\mathrm{SFDR}_V = 9058.7$), tight $1.00\ \mathrm{mm}$ EMI seam gasketing ($S_{\mathrm{eff}} = 49.97$, $V_{\mathrm{loop}} = 0.503\ \mathrm{mV}$), and the lowest per-run cost ($\mathrm{LCER} = 33.71\ \mathrm{CU/run}$). Candidate `P_RF_1` illustrates the classic RF front-end high-gain trap—achieving the lowest noise factor ($1.459$) and highest SNR ($1164.9$) while pushing $G_1 = 120$ into mixer overload ($\mathrm{IIP3}_{\mathrm{ant}} = 559.5\ \mu\mathrm{J/s}$, $\mathrm{SFDR}_V = 5231.2$). Candidate `P_RF_3` fails `match_resonator` ($r_{\mathrm{mode}} = 2.001$ $\mathrm{TE}_{20}$ overmoding, $B_{3\mathrm{dB}} = 840.0\ \mathrm{kHz}$, $L_{\mathrm{pre}} = 2.694$) and `friis_noise_snr` ($F_{\mathrm{cas}} = 4.939$, $\mathrm{SNR}_{\mathrm{out}} = 255.2$), while `P_RF_4` fails `emi_shielding` ($S_{\mathrm{eff}} = 8.33$, $V_{\mathrm{loop}} = 22.651\ \mathrm{mV}$) and `bench_econ` ($C_{\mathrm{cap}} = 32{,}000\ \mathrm{CU}$, $\mathrm{LCER} = 58.35\ \mathrm{CU/run}$). Passing these synthetic teaching screens confers no FCC/ITU RF licensing, medical-MRI SAR safety clearance, CISPR/MIL-STD/CE regulatory EMC compliance, PE stamp, academic credit, or HR credentialing.
