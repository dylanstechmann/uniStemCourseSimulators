# Capstone Project Guide: Synthetic S-Band RF Front-End, Waveguide, LNA & EMI Shielding Audit

## Project purpose and non-regulatory scope boundaries

This optional, ungraded capstone project integrates every quantitative pillar across Modules 1 through 14—transmission-line reflection magnitude ($|\Gamma_L|$), standing-wave ratio ($\mathrm{VSWR}_L$), coax round-trip attenuation and combined pre-LNA passive insertion loss ($L_{\mathrm{pre}}$), resonant cavity loaded quality factor ($Q_L$) and 3 dB passband bandwidth ($B_{3\mathrm{dB}}$), rectangular waveguide $\mathrm{TE}_{10}$ cutoff frequency ($f_{c,10}$) and unimodal single-mode ratio ($r_{\mathrm{mode}}$), antenna effective capture aperture ($A_e$), Friis free-space received power ($P_{r,\mathrm{ant}}$), Friis cascaded receiver noise factor ($F_{\mathrm{cas}}$), sky-referenced system noise temperature ($T_{\mathrm{sys}}$), thermal noise floor ($N_{\mathrm{sys}}$), and output linear signal-to-noise ratio ($\mathrm{SNR}_{\mathrm{out}}$), cascaded third-order intermodulation intercept ($\mathrm{IIP3}_{\mathrm{ant}}$) and voltage Spurious-Free Dynamic Range ($\mathrm{SFDR}_V$), Schelkunoff solid-wall skin absorption versus half-wave aperture slot shielding ($S_{\mathrm{eff}}$) and Faraday PCB ground-loop EMF ($V_{\mathrm{loop}}$), together with open-hardware RF test-bench Capital Recovery Factor ($\mathrm{CRF}$), annualized BOM charge ($C_{\mathrm{ann}}$), and Levelized Cost per Experimental Run ($\mathrm{LCER}$) in arbitrary synthetic unitless currency ($\mathrm{CU}$)—into one coherent **five-link RF front-end, waveguide, LNA, and EMI shielding systems audit**.

You will audit a family of synthetic $3.00\ \mathrm{GHz}$ ($3{,}000{,}000\ \mathrm{kHz}$) S-band scientific telemetry and resonant probe receiver front-ends using exact SI bookkeeping and transparent per-link diagnostics. Every design parameter, physical constant, pass/fail teaching screen, and synthetic currency ($\mathrm{CU}$) budget is strictly **synthetic-original**, unclassified educational material authored with substantial AI assistance for this personal hobby and learning open-source STEM project (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). Passing these algebraic teaching screens NEVER confers FCC, ITU, or national radio-frequency transmitter licensing or Part 15/18/90/97 type acceptance, medical-MRI Specific Absorption Rate (SAR / IEC 60601-2-33 / FDA) safety clearance, CISPR, CE, UL, or MIL-STD-461 regulatory EMC compliance certification, high-power RF thermal or non-ionizing exposure clearance, Professional Engineer (PE) design stamping, university academic credit, or HR credentialing.

## Synthetic datasets and column definitions

Two `synthetic-original` CSV tables in `assignments/` drive the complete five-link audit:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal designs (`R_RF_1` and `R_RF_2`) paired with complete intermediate SI calculations in `assignments/capstone-worked-example.md` so you can validate your spreadsheet or Python audit script before evaluating new designs.
- `assignments/capstone-candidates.csv` supplies four evaluation designs (`P_RF_1` through `P_RF_4`) engineered to expose distinct, physically realistic RF systems traps—including an alluring high-gain LNA trap that achieves the best noise figure and highest SNR while blowing up mixer intermodulation (`linearity_sfdr`), an oversized waveguide that triggers higher-order $\mathrm{TE}_{20}$ overmoding alongside lossy coax and an undercoupled narrowband cavity, and an over-budget enclosure ruined by a split-ground-plane PCB return slot—with **exactly one** candidate clearing all five teaching screens.

Both CSV tables share identical column headers: `candidate_id`, `data_status` (always `synthetic-original`), `z0_ohm` ($Z_0$ in $\Omega$), `r_load_ohm` ($R_L$ in $\Omega$), `x_load_ohm` ($X_L$ in $\Omega$), `alpha_np_m` ($\alpha$ in $\mathrm{m^{-1}}$, i.e., $\mathrm{Np/m}$), `line_len_m` ($\ell$ in $\mathrm{m}$), `f0_khz` (carrier center frequency $f_0$ in $\mathrm{kHz}$), `q0_cavity` (unloaded cavity/filter $Q_0$), `beta_couple` (cavity coupling coefficient $\beta_c$), `wg_a_mm` (rectangular waveguide broad-wall width $a$ in $\mathrm{mm}$), `pt_w` (transmitter power $P_t$ in $\mathrm{W}$), `gt_ratio` (linear TX gain $G_t$), `gr_ratio` (linear RX gain $G_r$), `range_m` (propagation distance $R$ in $\mathrm{m}$), `ta_k` (sky antenna noise temperature $T_A$ in $\mathrm{K}$), `b_rx_khz` (receiver IF noise bandwidth $B_{\mathrm{rx}}$ in $\mathrm{kHz}$), `lna_f1_ratio` (LNA linear noise factor $F_1$), `lna_g1_ratio` (LNA linear available gain $G_1$), `if_f2_ratio` (downstream mixer/IF linear noise factor $F_2$), `iip3_lna_uw` (LNA input IP3 in $\mu\mathrm{J/s}$, i.e., $\mu\mathrm{W}$), `iip3_mix_uw` (mixer input IP3 in $\mu\mathrm{J/s}$), `shield_thick_mm` (enclosure metal wall thickness $t_s$ in $\mathrm{mm}$), `shield_sigma_ms_m` (wall conductivity $\sigma_s$ in $10^6\ \mathrm{S/m}$), `slot_len_mm` (longest chassis seam/ventilation slot $\ell_{\mathrm{slot}}$ in $\mathrm{mm}$), `e_ext_v_m` (ambient external interference electric field $E_{\mathrm{ext}}$ in $\mathrm{V/m}$), `loop_area_cm2` (exposed PCB ground-return loop area $A_{\mathrm{loop}}$ in $\mathrm{cm^2}$), `c_cap_cu` (open-hardware front-end + test-bench capital BOM $C_{\mathrm{cap}}$ in synthetic $\mathrm{CU}$), `discount_r` (annual discount rate $r$), `life_yr` (service life $N$ in years), `c_maint_cu_yr` (annual cal-kit and fixture upkeep $C_{\mathrm{maint}}$ in $\mathrm{CU/yr}$), `c_var_cu_run` (variable per-run consumable cost $c_{\mathrm{var}}$ in $\mathrm{CU/run}$), `runs_per_yr` (annual runs $N_{\mathrm{runs}}$), and `notes`. Standardized CODATA physical constants across every link: $c = 2.99792458 \times 10^8\ \mathrm{m/s}$, $\mu_0 = 4\pi \times 10^{-7}\ \Omega\cdot\mathrm{s/m}$, $k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$, and IEEE standard reference temperature $T_0 = 290.0\ \mathrm{K}$.

## Derivation: the five coupled RF front-end screening links

Audit every candidate across all five physical subsystems independently—never collapse distinct waveguide overmoding faults, noise-figure violations, mixer intermodulation failures, EMI slot leaks, and BOM overruns into an opaque weighted average!

### 1. Feedline match, pre-LNA loss, waveguide single-mode window & resonator bandwidth (`match_resonator`)

From complex feedpoint impedance $Z_L = R_L + j X_L$ connected to reference line $Z_0$ of length $\ell$ and attenuation $\alpha$, compute reflection magnitude $|\Gamma_L|$, standing-wave ratio $\mathrm{VSWR}_L$, mismatch transmission efficiency $\eta_{\mathrm{mis}}$, coax loss factor $L_{\mathrm{line}}$, and combined pre-LNA passive insertion loss factor $L_{\mathrm{pre}}$ (Modules 1, 2, and 5):

$$
|\Gamma_L| = \frac{\sqrt{(R_L - Z_0)^2 + X_L^2}}{\sqrt{(R_L + Z_0)^2 + X_L^2}}, \qquad \mathrm{VSWR}_L = \frac{1 + |\Gamma_L|}{1 - |\Gamma_L|}, \qquad \eta_{\mathrm{mis}} = 1 - |\Gamma_L|^2,
$$

$$
L_{\mathrm{line}} = \exp(2\,\alpha\,\ell), \qquad L_{\mathrm{pre}} = \frac{L_{\mathrm{line}}}{\eta_{\mathrm{mis}}} = \frac{\exp(2\,\alpha\,\ell)}{1 - |\Gamma_L|^2}.
$$

Evaluate the coupled S-band preselector cavity loaded quality factor $Q_L$, 3 dB passband bandwidth $B_{3\mathrm{dB}}$ (in $\mathrm{kHz}$), air-filled rectangular waveguide dominant $\mathrm{TE}_{10}$ cutoff frequency $f_{c,10}$ (in $\mathrm{kHz}$), and single-mode operating ratio $r_{\mathrm{mode}}$ (Modules 7–8):

$$
Q_L = \frac{Q_0}{1 + \beta_c}, \qquad B_{3\mathrm{dB}} = \frac{f_0}{Q_L}, \qquad f_{c,10} = \frac{c}{2\,a} \times 10^{-3}, \qquad r_{\mathrm{mode}} = \frac{f_0}{f_{c,10}}.
$$

*Synthetic teaching screen 1 (`match_resonator`):* $\mathrm{VSWR}_L \le 1.80$, $L_{\mathrm{pre}} \le 1.60$ ($\le 2.04\ \mathrm{dB}$ pre-LNA loss), $B_{3\mathrm{dB}} \ge 1000.0\ \mathrm{kHz}$, **and** $1.25 \le r_{\mathrm{mode}} \le 1.90$ (clean unimodal $\mathrm{TE}_{10}$ waveguide margin avoiding both near-cutoff dispersion and $\mathrm{TE}_{20}$ overmoding above $2.0$).

### 2. Free-space Friis link budget, cascaded noise factor & output SNR (`friis_noise_snr`)

With carrier wavelength $\lambda = c / (f_0 \times 10^3)$ ($\mathrm{m}$), evaluate receive antenna effective capture aperture $A_e$, Friis available antenna signal power $P_{r,\mathrm{ant}}$, and the three-stage Friis cascaded noise factor $F_{\mathrm{cas}}$ incorporating Link 1's passive pre-LNA loss $L_{\mathrm{pre}}$ (Modules 9–10):

$$
A_e = \frac{G_r\,\lambda^2}{4\pi}, \qquad P_{r,\mathrm{ant}} = P_t\,G_t\,G_r\left(\frac{\lambda}{4\pi\,R}\right)^2, \qquad F_{\mathrm{cas}} = L_{\mathrm{pre}}\left(F_1 + \frac{F_2 - 1}{G_1}\right).
$$

Referring system noise temperature to the sky-pointing antenna terminals ($T_A = 150.0\ \mathrm{K}$) yields total thermal noise power $N_{\mathrm{sys}}$ across IF bandwidth $B_{\mathrm{rx}}$ (converted from $\mathrm{kHz}$ to $\mathrm{Hz}$) and output linear signal-to-noise ratio $\mathrm{SNR}_{\mathrm{out}}$:

$$
T_{\mathrm{sys}} = T_A + T_0\,(F_{\mathrm{cas}} - 1), \qquad N_{\mathrm{sys}} = k_B\,T_{\mathrm{sys}}\,(B_{\mathrm{rx}} \times 10^3), \qquad \mathrm{SNR}_{\mathrm{out}} = \frac{P_{r,\mathrm{ant}}}{N_{\mathrm{sys}}}.
$$

*Synthetic teaching screen 2 (`friis_noise_snr`):* $F_{\mathrm{cas}} \le 2.50$ ($\le 3.98\ \mathrm{dB}$ NF), $T_{\mathrm{sys}} \le 600.0\ \mathrm{K}$, **and** $\mathrm{SNR}_{\mathrm{out}} \ge 400.0$ ($\ge 26.0\ \mathrm{dB}$ link margin).

### 3. Cascaded third-order intermodulation & Spurious-Free Dynamic Range (`linearity_sfdr`)

Combine LNA and mixer input third-order intercept powers ($\mathrm{IIP3}_{\mathrm{lna}}, \mathrm{IIP3}_{\mathrm{mix}}$ in $\mu\mathrm{J/s}$), refer the cascade back to the antenna port through passive loss $L_{\mathrm{pre}}$ (which attenuates interferers before the LNA, raising antenna-referred intercept power proportionally to $L_{\mathrm{pre}}$), and compute the linear voltage Spurious-Free Dynamic Range $\mathrm{SFDR}_V = (\mathrm{IIP3}_{\mathrm{ant}} / N_{\mathrm{sys}})^{1/3}$ satisfying $\mathrm{SFDR}_{\mathrm{dB}} = 20\log_{10}(\mathrm{SFDR}_V) = \frac{2}{3}(\mathrm{IIP3}_{\mathrm{dBm}} - N_{\mathrm{sys,dBm}})$ (Module 10):

$$
\mathrm{IIP3}_{\mathrm{lna,cas}} = \left(\frac{1}{\mathrm{IIP3}_{\mathrm{lna}}} + \frac{G_1}{\mathrm{IIP3}_{\mathrm{mix}}}\right)^{-1}, \qquad \mathrm{IIP3}_{\mathrm{ant}} = L_{\mathrm{pre}}\,\mathrm{IIP3}_{\mathrm{lna,cas}}, \qquad \mathrm{SFDR}_V = \left(\frac{\mathrm{IIP3}_{\mathrm{ant}} \times 10^{-6}}{N_{\mathrm{sys}}}\right)^{1/3}.
$$

*Synthetic teaching screen 3 (`linearity_sfdr`):* $\mathrm{IIP3}_{\mathrm{ant}} \ge 2500.0\ \mu\mathrm{J/s}$ ($2.50\ \mathrm{mW} \approx +3.98\ \mathrm{dBm}$) **and** $\mathrm{SFDR}_V \ge 6000.0$ ($\ge 75.6\ \mathrm{dB}$ dynamic range).

### 4. Enclosure shielding effectiveness & PCB ground-loop EMF (`emi_shielding`)

Compute enclosure metal skin depth $\delta_s$ at $f_0$, solid-wall Schelkunoff absorption factor $S_{\mathrm{abs}} = \exp(t_s / \delta_s)$, half-wave aperture slot shielding factor $S_{\mathrm{slot}} = \lambda / (2\,\ell_{\mathrm{slot}})$ (set to $1.0$ if $\ell_{\mathrm{slot}} \ge \lambda/2$), governing linear shielding factor $S_{\mathrm{eff}} = \min(S_{\mathrm{abs}}, S_{\mathrm{slot}})$, internal leaked interference field $E_{\mathrm{int}}$, and peak Faraday induced EMF $V_{\mathrm{loop}}$ (in $\mathrm{mV}$) across exposed PCB return loop area $A_{\mathrm{loop}}$ (Modules 6 and 12):

$$
\delta_s = \frac{1}{\sqrt{\pi\,f_0\,\mu_0\,\sigma_s}}, \qquad S_{\mathrm{slot}} = \frac{\lambda}{2\,\ell_{\mathrm{slot}}}, \qquad S_{\mathrm{eff}} = \min\!\left(e^{t_s/\delta_s},\,S_{\mathrm{slot}}\right),
$$

$$
E_{\mathrm{int}} = \frac{E_{\mathrm{ext}}}{S_{\mathrm{eff}}}, \qquad V_{\mathrm{loop}}\ (\mathrm{mV}) = 10^3\,\left(\frac{2\pi}{\lambda}\right)\,E_{\mathrm{int}}\,A_{\mathrm{loop}}.
$$

*Synthetic teaching screen 4 (`emi_shielding`):* $S_{\mathrm{eff}} \ge 20.0$ ($\ge 26.0\ \mathrm{dB}$ aperture shielding) **and** $V_{\mathrm{loop}} \le 2.00\ \mathrm{mV}$.

### 5. Open-hardware front-end & test-bench BOM amortization (`bench_econ`)

Amortize synthetic upfront capital $C_{\mathrm{cap}}$ over service life $N$ at discount rate $r$ using the Capital Recovery Factor $\mathrm{CRF}(r, N)$, add fixed annual calibration-kit upkeep $C_{\mathrm{maint}}$, divide across annual campaign runs $N_{\mathrm{runs}}$, and add variable consumable cost $c_{\mathrm{var}}$ to obtain Levelized Cost per Experimental Run ($\mathrm{LCER}$) in synthetic $\mathrm{CU/run}$ (Module 14):

$$
\mathrm{CRF}(r, N) = \frac{r\,(1 + r)^N}{(1 + r)^N - 1}, \qquad C_{\mathrm{ann}} = C_{\mathrm{cap}}\,\mathrm{CRF}(r, N), \qquad \mathrm{LCER} = \frac{C_{\mathrm{ann}} + C_{\mathrm{maint}}}{N_{\mathrm{runs}}} + c_{\mathrm{var}}.
$$

*Synthetic teaching screen 5 (`bench_econ`):* $C_{\mathrm{cap}} \le 25{,}000.0\ \mathrm{CU}$ **and** $\mathrm{LCER} \le 45.0\ \mathrm{CU/run}$.

## Fully worked example

Execute the complete five-link audit on rehearsal design **R_RF_1** from `assignments/capstone-rehearsal.csv` ($Z_0 = 50.0\ \Omega$, $R_L = 65.0\ \Omega$, $X_L = 15.0\ \Omega$, $\alpha = 0.060\ \mathrm{m^{-1}}$, $\ell = 1.50\ \mathrm{m}$, $f_0 = 3{,}000{,}000\ \mathrm{kHz}$, $Q_0 = 4000$, $\beta_c = 1.00$, $a = 72.14\ \mathrm{mm}$, $P_t = 0.050\ \mathrm{W}$, $G_t = 12.0$, $G_r = 12.0$, $R = 10{,}000\ \mathrm{m}$, $T_A = 150.0\ \mathrm{K}$, $B_{\mathrm{rx}} = 1000\ \mathrm{kHz}$, $F_1 = 1.35$, $G_1 = 20.0$, $F_2 = 6.00$, $\mathrm{IIP3}_{\mathrm{lna}} = 10{,}000\ \mu\mathrm{J/s}$, $\mathrm{IIP3}_{\mathrm{mix}} = 80{,}000\ \mu\mathrm{J/s}$, $t_s = 1.50\ \mathrm{mm}$, $\sigma_s = 35.0 \times 10^6\ \mathrm{S/m}$, $\ell_{\mathrm{slot}} = 1.50\ \mathrm{mm}$, $E_{\mathrm{ext}} = 10.0\ \mathrm{V/m}$, $A_{\mathrm{loop}} = 0.50\ \mathrm{cm^2}$, $C_{\mathrm{cap}} = 18{,}000\ \mathrm{CU}$, $r = 0.060$, $N = 8\ \mathrm{yr}$, $C_{\mathrm{maint}} = 1200\ \mathrm{CU/yr}$, $c_{\mathrm{var}} = 8.0\ \mathrm{CU/run}$, $N_{\mathrm{runs}} = 150\ \mathrm{runs/yr}$).

1. **Feedline match, waveguide & resonator (`match_resonator`):**
   - $|\Gamma_L| = \sqrt{15^2 + 15^2} / \sqrt{115^2 + 15^2} = 21.213 / 115.974 = 0.1829$, $\mathrm{VSWR}_L = 1.1829 / 0.8171 = 1.448 \le 1.80$, $\eta_{\mathrm{mis}} = 1 - 0.1829^2 = 0.9665$.
   - $L_{\mathrm{line}} = \exp(2 \times 0.060 \times 1.50) = \exp(0.180) = 1.1972$, giving $L_{\mathrm{pre}} = 1.1972 / 0.9665 = 1.2387 \le 1.60$.
   - $Q_L = 4000 / 2.00 = 2000$, $B_{3\mathrm{dB}} = 3{,}000{,}000 / 2000 = 1500.0\ \mathrm{kHz} \ge 1000.0$.
   - WR-284 cutoff $f_{c,10} = 2.99792 \times 10^8 / (2 \times 0.07214) \times 10^{-3} = 2{,}077{,}852\ \mathrm{kHz}$, giving $r_{\mathrm{mode}} = 3{,}000{,}000 / 2{,}077{,}852 = 1.444 \in [1.25, 1.90]$ — **PASS**.
2. **Friis link budget & receiver noise (`friis_noise_snr`):**
   - Wavelength $\lambda = 0.099931\ \mathrm{m}$ ($9.993\ \mathrm{cm}$), receive aperture $A_e = 12.0(0.099931)^2 / (4\pi) = 95.36\ \mathrm{cm^2}$, and Friis available signal power $P_{r,\mathrm{ant}} = 0.050(12)(12)(0.099931 / (4\pi \times 10^4))^2 = 4.5531 \times 10^{-12}\ \mathrm{W}$.
   - Cascaded receiver noise factor and sky-referenced system noise temperature:

$$
F_{\mathrm{cas}} = 1.2387\left(1.35 + \frac{6.00 - 1.0}{20.0}\right) = 1.2387 \times 1.600 = 1.982 \le 2.50,
$$

$$
T_{\mathrm{sys}} = 150.0 + 290.0(1.9819 - 1.0) = 434.7\ \mathrm{K} \le 600.0.
$$

   - Thermal noise power $N_{\mathrm{sys}} = (1.38065 \times 10^{-23})(434.74)(10^6) = 6.0022 \times 10^{-15}\ \mathrm{W}$, giving $\mathrm{SNR}_{\mathrm{out}} = 4.5531 \times 10^{-12} / 6.0022 \times 10^{-15} = 758.6 \ge 400.0$ — **PASS**.
3. **Linearity & Spurious-Free Dynamic Range (`linearity_sfdr`):**
   - $\mathrm{IIP3}_{\mathrm{lna,cas}} = (1/10{,}000 + 20/80{,}000)^{-1} = 2857.1\ \mu\mathrm{J/s}$, so $\mathrm{IIP3}_{\mathrm{ant}} = 1.2387 \times 2857.1 = 3539.0\ \mu\mathrm{J/s} \ge 2500.0$.
   - Voltage dynamic range $\mathrm{SFDR}_V = (3.5390 \times 10^{-3} / 6.0022 \times 10^{-15})^{1/3} = (5.896 \times 10^{11})^{1/3} = 8385.4 \ge 6000.0$ — **PASS**.
4. **EMI shielding & PCB return loop (`emi_shielding`):**
   - Aluminum wall skin depth at $3.00\ \mathrm{GHz}$ is $\delta_s = 1.553\ \mu\mathrm{m}$, making solid-wall absorption $\exp(966)$ colossal; the $1.50\ \mathrm{mm}$ seam slot governs $S_{\mathrm{eff}} = S_{\mathrm{slot}} = 99.931 / (2 \times 1.50) = 33.31 \ge 20.0$.
   - Internal field $E_{\mathrm{int}} = 10.0 / 33.31 = 0.3002\ \mathrm{V/m}$, inducing peak PCB loop voltage:

$$
V_{\mathrm{loop}} = 10^3\,\left(\frac{2\pi}{0.099931}\right)\,(0.3002)\,(0.50 \times 10^{-4}) = 0.944\ \mathrm{mV} \le 2.00\ \mathrm{mV} \quad (\text{PASS}).
$$

5. **Open-hardware BOM amortization (`bench_econ`):**
   - $\mathrm{CRF}(0.060, 8) = 0.161036$, giving $C_{\mathrm{ann}} = 18{,}000 \times 0.161036 = 2898.6\ \mathrm{CU/yr}$ ($C_{\mathrm{cap}} \le 25{,}000$), and

$$
\mathrm{LCER} = \frac{2898.6 + 1200.0}{150.0} + 8.0 = 35.32\ \mathrm{CU/run} \le 45.0\ \mathrm{CU/run} \quad (\text{PASS}).
$$

Contrast rehearsal design **R_RF_2** (full table in `assignments/capstone-worked-example.md`): mismatched $120 + j45\ \Omega$ load behind a lossy $2.0\ \mathrm{m}$ coax ($\mathrm{VSWR}_L = 2.797$, $L_{\mathrm{pre}} = 2.256$), noisy low-gain LNA ($F_{\mathrm{cas}} = 5.301$, $\mathrm{SNR}_{\mathrm{out}} = 236.0$), and an $8.0\ \mathrm{mm}$ lid slot over a $2.0\ \mathrm{cm^2}$ PCB loop ($S_{\mathrm{eff}} = 6.25$, $V_{\mathrm{loop}} = 20.13\ \mathrm{mV}$) fail `match_resonator`, `friis_noise_snr`, and `emi_shielding` while still passing `linearity_sfdr` and `bench_econ`!

## Self-assessment milestones (Case Studio M1–M5)

- **M1 (Audit pipeline):** Implement all five coupled screening links in exact SI units ($f_0, B_{\mathrm{rx}}$ from $\mathrm{kHz}$ to $\mathrm{Hz}$, waveguide/slot lengths from $\mathrm{mm}$ to $\mathrm{m}$, loop areas from $\mathrm{cm^2}$ to $\mathrm{m^2}$, $\mathrm{IIP3}$ from $\mu\mathrm{J/s}$ to $\mathrm{W}$), verify $L_{\mathrm{pre}}$ cross-link coupling, and record `synthetic-original` provenance.
- **M2 (Rehearsal verification):** Reproduce every metric for `R_RF_1` and `R_RF_2` against `assignments/capstone-worked-example.md` and explain physically why `R_RF_2` clears `linearity_sfdr` and `bench_econ` while failing three other links.
- **M3 (Evaluation candidates & GUM uncertainty):** Screen `P_RF_1` through `P_RF_4`, confirm `P_RF_2` as the unique all-pass design, propagate independent GUM quadrature uncertainties into Friis $P_r \propto P_t G_t G_r / R^2$ ($8.485\%$ combined, $50.0\%$ range variance share), and isolate each failing candidate's physical trap.
- **M4 (Coupled upset sensitivity & diagnostic identifiability):** Perturb `R_RF_1` under coax moisture ingress ($\alpha: 0.060 \to 0.400\ \mathrm{m^{-1}}$) and a $10.0\ \mathrm{mm}$ enclosure seam-gasket gap, compute maximum pre-LNA loss ceiling $L_{\mathrm{pre,max}} = 1.563$, and prove why scalar VNA reflection jump $|\Gamma_m| = 0.450$ requires orthogonal $50\ \Omega$ verification-load and directional-coupler diagnostics.
- **M5 (Non-regulatory safety & scope memo):** Document at least two analytical idealizations in the five-link RF model (such as free-space Friis omitting multipath fading and rain loss, 1D half-wave slot omitting enclosure cavity resonances, or scalar cascaded $\mathrm{IIP3}$ omitting coherent intermodulation phase and LO phase noise), propose an analytical bounding check for each, and explicitly disclaim FCC/ITU RF transmitter authorization, medical-MRI SAR safety, CISPR/MIL-STD-461/CE regulatory EMC compliance, RF exposure approval, PE stamping, academic credit, and HR credentialing.
