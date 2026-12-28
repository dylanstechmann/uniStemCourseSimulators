# Capstone Project Guide: Synthetic Multiscale Neural Engineering & Brain Aging Biophysics Audit

## Project purpose, context, and non-clinical scope

Quantitative neuroscience and neural engineering systems rarely fail because a single isolated textbook constant was miscalculated; they fail when **five coupled physical scales fight one another** simultaneously! Thinning a distal dendrite ($a = 0.40\ \mu\mathrm{m}$) and lengthening synaptic distance ($x_{\mathrm{syn}} = 750\ \mu\mathrm{m}$) drives passive electrotonic attenuation right below the $45.0\%$ somatic retention floor while high $R_m$ pushes $\tau_m$ past $25.0\ \mathrm{ms}$. Allowing recording-electrode resistance to climb into the megohm range ($2.5\ \mathrm{M\Omega}$) while neurons retreat to $140\ \mu\mathrm{m}$ lifts quadrature thermal noise past $15.0\ \mu\mathrm{V}$ and drags spike-sorting SNR below $6.00$. Choosing strongly attenuated blue $473\ \mathrm{nm}$ light ($\mu_{\mathrm{eff}} = 5.00\ \mathrm{mm}^{-1}$) caps optogenetic depth below $0.800\ \mathrm{mm}$, while trying to rescue depth by cranking optical power to $8.5\text{–}9.0\ \mathrm{mW}$ breaches the conservative $1.00\ \mathrm{K}$ Pennes bio-heat ceiling! Dropping glymphatic clearance below $0.10\ \mathrm{h}^{-1}$ stretches washout half-life past $3.00\ \mathrm{h}$ and elevates steady interstitial monomer past the $16.0\ \mathrm{nM}$ proteostasis tipping floor! And even when an open-hardware 8-channel biosignal rig clears a $6000\ \mathrm{CU}$ capital BOM ceiling, low annual session utilization ($125$ sessions) pushes amortized per-session cost straight past the $45.0\ \mathrm{CU/session}$ shared-core benchmark!

This optional, ungraded Week 13 capstone project integrates the entire fourteen-week quantitative neuroscience, neural engineering, and brain aging biophysics curriculum—passive cable attenuation and time constants, extracellular monopolar spike-sorting SNR and Johnson–Nyquist thermal noise, Kubelka–Munk optogenetic penetration and Pennes bio-heat thermal budgets, glymphatic plus BBB interstitial clearance kinetics, and open-hardware 8-channel AFE BOM economics—into one five-link multiscale synthetic neural biophysics audit.

Every dataset row, biophysical constant, optical attenuation parameter, clearance rate, and synthetic unitless currency (`CU`) figure in this capstone is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, strictly **computational and synthetic**, and strictly **non-clinical, non-diagnostic, and non-implant**. Clearing all five algebraic screens confers **zero** clinical neurology validity, zero diagnostic EEG/EMG/MRI utility, zero human neurosurgery or neural-implant approval, zero optogenetic gene-therapy authorization, zero IEC 60601 electrical-safety or FDA/IDE/IRB certification, zero university academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python script paired with a concise engineering memo recorded privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` CSV files in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal benchmark configurations (`R_NEURO_1` and `R_NEURO_2`) whose exact step-by-step arithmetic appears in the separate worked reference `assignments/capstone-worked-example.md`. Reconcile your script against both rehearsal rows before evaluating candidates so every SI unit conversion ($\mu\mathrm{m}$ to $\mathrm{m}$, $\mathrm{nA}$ to $\mathrm{A}$, $\mathrm{V}$ to $\mathrm{mV}$, $\mathrm{s}$ to $\mathrm{ms}$, and $\mathrm{W}$ to $\mathrm{K}$) is verified completely.
- `assignments/capstone-candidates.csv` supplies four evaluation configurations (`P_NEURO_1` through `P_NEURO_4`) designed to exercise distinct single- and multi-link biophysical and economic bottlenecks across all five scales.

Both CSV files share twenty-eight columns: `candidate_id`, `data_status`, `cab_a_um`, `cab_Rm_ohm_m2`, `cab_Ri_ohm_m`, `cab_Cm_F_m2`, `cab_xsyn_um`, `rec_Re_ohm`, `rec_df_Hz`, `rec_T_K`, `rec_vAFE_mV`, `rec_I0_nA`, `rec_sigma_S_m`, `rec_r_um`, `opt_I0_W_cm2`, `opt_Ith_W_cm2`, `opt_mueff_mm_inv`, `opt_P_W`, `opt_Rth_K_W`, `age_Sprod_nM_h`, `age_kglym_h_inv`, `age_kbbb_h_inv`, `age_Ccrit_nM`, `cap_BOM_CU`, `var_CU_per_sess`, `annual_sessions`, `core_benchmark_CU`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled synthetic neural biophysics screening equations

Evaluate all five links independently from raw CSV columns and output **separate pass/fail flags per link**. Never collapse independent failure mechanisms into a single weighted composite score: strong optogenetic penetration cannot rescue an electrode drowned in thermal noise or an aged clearance network crossing supersaturation!

### Link 1: Passive dendritic cable attenuation & time constant (`cable`)

Given dendrite radius $a$ (converted from $\mu\mathrm{m}$ via $\times 10^{-6}\ \mathrm{m}$), specific membrane resistance $R_m$ ($\Omega\cdot\mathrm{m}^2$), axial resistivity $R_i$ ($\Omega\cdot\mathrm{m}$), specific capacitance $C_m$ ($\mathrm{C/(V\cdot m^2)}$), and synaptic distance $x_{\mathrm{syn}}$ ($\mu\mathrm{m}$):

$$
\lambda\,(\mu\mathrm{m}) = 10^6\,\sqrt{\frac{a\,R_m}{2\,R_i}}, \qquad V_{\mathrm{frac},\%} = 100\,\exp\!\left(-\frac{x_{\mathrm{syn}}}{\lambda}\right), \qquad \tau_m\,(\mathrm{ms}) = 1000\,R_m\,C_m.
$$

*Synthetic teaching screen 1:* $V_{\mathrm{frac},\%} \ge 45.0\%$ **and** $\tau_m \le 25.0\ \mathrm{ms}$. Both spatial synaptic transfer fidelity and temporal integration speed must pass.

### Link 2: Extracellular spike-sorting SNR & thermal noise floor (`recording`)

Using Boltzmann's constant $k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$, electrode real resistance $R_e$ ($\Omega$), bandwidth $\Delta f$ ($\mathrm{Hz}$), temperature $T$ ($\mathrm{K}$), AFE input-referred noise $v_{\mathrm{AFE}}$ ($\mathrm{mV}$), monopolar sink current $I_0$ ($\mathrm{nA} \times 10^{-9}\ \mathrm{A}$), extracellular conductivity $\sigma_e$ ($\Omega^{-1}\mathrm{m}^{-1}$), and neuron-to-electrode distance $r$ ($\mu\mathrm{m} \times 10^{-6}\ \mathrm{m}$):

$$
v_{n,\mathrm{elec}}\,(\mathrm{mV}) = 1000\,\sqrt{4\,k_B\,T\,R_e\,\Delta f}, \qquad v_{\mathrm{tot}}\,(\mathrm{mV}) = \sqrt{v_{n,\mathrm{elec}}^2 + v_{\mathrm{AFE}}^2},
$$

$$
V_{\mathrm{pk}}\,(\mathrm{mV}) = 1000\,\frac{I_0}{4\pi\,\sigma_e\,r}, \qquad \mathrm{SNR} = \frac{V_{\mathrm{pk}}}{v_{\mathrm{tot}}}.
$$

*Synthetic teaching screen 2:* $\mathrm{SNR} \ge 6.00$ **and** $v_{\mathrm{tot}} \le 0.0150\ \mathrm{mV}$ ($15.0\ \mu\mathrm{V}$).

### Link 3: Optogenetic penetration depth & Pennes bio-heat thermal ceiling (`optogenetics`)

For fiber exit irradiance $I_0$ ($\mathrm{W/cm}^2$), opsin activation threshold $I_{\mathrm{th}}$ ($\mathrm{W/cm}^2$), effective attenuation coefficient $\mu_{\mathrm{eff}}$ ($\mathrm{mm}^{-1}$), steady optical power $P_{\mathrm{opt}}$ ($\mathrm{W}$), and lumped cortical thermal resistance $R_{\mathrm{th}}$ ($\mathrm{K/W}$):

$$
z_{\max}\,(\mathrm{mm}) = \frac{\ln(I_0 / I_{\mathrm{th}})}{\mu_{\mathrm{eff}}}, \qquad \Delta T\,(\mathrm{K}) = P_{\mathrm{opt}}\,R_{\mathrm{th}}.
$$

*Synthetic teaching screen 3:* $z_{\max} \ge 0.800\ \mathrm{mm}$ **and** $\Delta T \le 1.00\ \mathrm{K}$.

### Link 4: Glymphatic + BBB solute clearance & proteostasis margin (`aging_clearance`)

For interstitial monomer production rate $S_{\mathrm{prod}}$ ($\mathrm{nM/h}$), glymphatic clearance $k_{\mathrm{glym}}$ ($\mathrm{h}^{-1}$), BBB transcytosis $k_{\mathrm{BBB}}$ ($\mathrm{h}^{-1}$), and critical supersaturation threshold $C_{\mathrm{crit}}$ ($\mathrm{nM}$):

$$
k_{\mathrm{tot}} = k_{\mathrm{glym}} + k_{\mathrm{BBB}}, \qquad C_{\mathrm{ss}}\,(\mathrm{nM}) = \frac{S_{\mathrm{prod}}}{k_{\mathrm{tot}}}, \qquad t_{1/2}\,(\mathrm{h}) = \frac{\ln 2}{k_{\mathrm{tot}}}.
$$

*Synthetic teaching screen 4:* $C_{\mathrm{ss}} \le C_{\mathrm{crit}}$ **and** $t_{1/2} \le 3.00\ \mathrm{h}$.

### Link 5: Open-hardware 8-channel rig BOM & per-session amortization (`economics`)

For capital BOM $C_{\mathrm{cap}}$ ($\mathrm{CU}$), variable consumables $c_{\mathrm{var}}$ ($\mathrm{CU/session}$), annual sessions $N_{\mathrm{sess}}$, and shared-core benchmark $C_{\mathrm{bench}}$ ($\mathrm{CU/session}$):

$$
C_{\mathrm{sess}} = \frac{C_{\mathrm{cap}}}{N_{\mathrm{sess}}} + c_{\mathrm{var}}.
$$

*Synthetic teaching screen 5:* $C_{\mathrm{cap}} \le 6000\ \mathrm{CU}$ **and** $C_{\mathrm{sess}} \le C_{\mathrm{bench}}$. Always evaluate both sub-conditions independently so a low-utilization bench clearing the $6000\ \mathrm{CU}$ capital cap yet violating per-session amortization is caught immediately!

## Fully worked example

Verify every link end-to-end on rehearsal configuration `R_NEURO_1` from `assignments/capstone-rehearsal.csv` before auditing `P_NEURO_1` through `P_NEURO_4`:

1. **Link 1 (Cable):** $\lambda = 10^6 \sqrt{(1.25 \times 10^{-6})(2.00)/2.00} = 1118.0\ \mu\mathrm{m}$, $V_{\mathrm{frac}} = 100\exp(-600/1118.0) = 58.47\% \ge 45.0\%$, and $\tau_m = 1000(2.00)(0.010) = 20.00\ \mathrm{ms} \le 25.0\ \mathrm{ms}$ (**pass**).
2. **Link 2 (Recording):** $v_{n,\mathrm{elec}} = 1000\sqrt{4(1.380649 \times 10^{-23})(310.15)(400{,}000)(6000)} = 0.006412\ \mathrm{mV}$, $v_{\mathrm{tot}} = \sqrt{0.006412^2 + 0.0060^2} = 0.008781\ \mathrm{mV} \le 0.0150\ \mathrm{mV}$, $V_{\mathrm{pk}} = 1000(36.0 \times 10^{-9}) / (4\pi \times 0.300 \times 80.0 \times 10^{-6}) = 0.11937\ \mathrm{mV}$, and $\mathrm{SNR} = 0.11937 / 0.008781 = 13.59 \ge 6.00$ (**pass**).
3. **Link 3 (Optogenetics):** $z_{\max} = \ln(2.00 / 0.100) / 2.50 = 1.198\ \mathrm{mm} \ge 0.800\ \mathrm{mm}$, and $\Delta T = (0.00500)(140.0) = 0.700\ \mathrm{K} \le 1.00\ \mathrm{K}$ (**pass**).
4. **Link 4 (Aging Clearance):** $k_{\mathrm{tot}} = 0.180 + 0.120 = 0.300\ \mathrm{h}^{-1}$, $C_{\mathrm{ss}} = 3.60 / 0.300 = 12.00\ \mathrm{nM} \le 16.0\ \mathrm{nM}$, and $t_{1/2} = \ln 2 / 0.300 = 2.310\ \mathrm{h} \le 3.00\ \mathrm{h}$ (**pass**).
5. **Link 5 (Economics):** $C_{\mathrm{cap}} = 4200 \le 6000\ \mathrm{CU}$, and $C_{\mathrm{sess}} = 4200/200 + 12.0 = 33.00 \le 45.0\ \mathrm{CU/session}$ (**pass**).

Contrast `R_NEURO_1` against rehearsal configuration `R_NEURO_2`: it passes Link 1 ($58.47\%$, $20.00\ \mathrm{ms}$) and Link 3 ($1.198\ \mathrm{mm}$, $0.700\ \mathrm{K}$), yet its high-impedance, distant probe ($R_e = 2.50\ \mathrm{M\Omega}$, $r = 140\ \mu\mathrm{m}$) lifts $v_{\mathrm{tot}}$ to $0.01712\ \mathrm{mV}$ and collapses SNR to $3.99 < 6.00$ (**fails** Link 2), impaired glymphatic clearance ($k_{\mathrm{tot}} = 0.180\ \mathrm{h}^{-1}$) drives $C_{\mathrm{ss}} = 20.00\ \mathrm{nM} > 16.0\ \mathrm{nM}$ and $t_{1/2} = 3.851\ \mathrm{h} > 3.00\ \mathrm{h}$ (**fails** Link 4), and $7500\ \mathrm{CU}$ CapEx / $55.50\ \mathrm{CU/session}$ **fails** Link 5!

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Complete the five private self-assessment milestones documented in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline build):** Implement all five links with explicit SI conversions and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_NEURO_1` and `R_NEURO_2` against `assignments/capstone-worked-example.md` with independent per-link pass/fail flags.
- **Milestone M3 (Candidate audit):** Screen `P_NEURO_1` through `P_NEURO_4`, confirm `P_NEURO_2` as the unique all-pass configuration, and diagnose every failing candidate's bottlenecks.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb `R_NEURO_1` ($4\times R_e$ + $2\times r$ glial scar, $-25\%$ perivascular radius narrowing, and $+60\%$ optical power boost) as developed in Module 15, and diagnose rank-1 single-concentration nucleation degeneracy.
- **Milestone M5 (Scope & non-clinical limitations memo):** Document at least two biophysical idealizations with computational analytical bounds and explicitly disclaim clinical neurology, diagnostic EEG/MRI, human neurosurgery, implantable neural devices, IEC 60601 / FDA / IRB clearance, academic credit, and HR credentialing.

Watch out for four common unit traps: (1) forgetting to convert `cab_a_um` and `rec_r_um` from $\mu\mathrm{m}$ to $\mathrm{m}$ ($\times 10^{-6}$); (2) forgetting to convert $v_{n,\mathrm{elec}}$ and $V_{\mathrm{pk}}$ from $\mathrm{V}$ to $\mathrm{mV}$ ($\times 1000$) before combining with `rec_vAFE_mV`; (3) adding $v_{n,\mathrm{elec}}$ and $v_{\mathrm{AFE}}$ linearly instead of in quadrature ($\sqrt{v_{n,\mathrm{elec}}^2 + v_{\mathrm{AFE}}^2}$); and (4) skipping the dual-sided Link 5 economics check so `P_NEURO_4` (passing $5000 \le 6000\ \mathrm{CU}$ CapEx yet failing $55.00 > 45.0\ \mathrm{CU/session}$) slips past the screen!

## Out of scope

Never represent any passing synthetic capstone configuration as suitable for clinical neurology, diagnostic EEG/EMG/MRI, human neurosurgery, implantable brain-computer interfaces, or FDA/IDE/IRB regulatory submission. This capstone serves strictly computational mastery of multiscale neural biophysics, unit discipline, coupled scaling trade-offs, and honest model boundaries.
