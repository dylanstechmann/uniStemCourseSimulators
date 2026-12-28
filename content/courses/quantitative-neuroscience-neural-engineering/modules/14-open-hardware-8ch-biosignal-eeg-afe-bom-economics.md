# Open-Hardware 8-Channel Biosignal / EEG Analog Front-End & Electrophysiology Rig BOM Economics

## Learning aims

Translating quantitative neurophysiology from differential equations into reproducible university or hobby-bench computational acquisition systems requires confronting analog circuit physics and hardware economics simultaneously. Scalp electroencephalography (EEG) rhythms span merely $10\text{–}100\ \mu\mathrm{V}$ ($0.010\text{–}0.100\ \mathrm{mV}$) and extracellular single-unit spikes span $50\text{–}300\ \mu\mathrm{V}$, yet ambient room wiring couples $50\text{–}200\ \mathrm{mV}$ of common-mode $50/60\ \mathrm{Hz}$ power-line interference onto every unshielded body or bath—an interference signal **a thousand times larger** than the neural signal! Modern open-hardware biosignal acquisition boards (built around integrated 8-channel 24-bit Sigma-Delta analog front-end ICs with programmable-gain instrumentation amplifiers, driven-right-leg active common-mode feedback, and battery-powered optical/magnetic galvanic isolation) make benchtop phantom/synthetic electrophysiology rigs remarkably accessible compared to proprietary commercial turnkey systems—provided engineers respect noise floors, anti-aliasing filters, isolation safety, and honest amortization economics!

This module develops the analog circuit equations and synthetic bill-of-materials (BOM) economics of an open-hardware 8-channel biosignal/EEG acquisition rig: **Common-Mode Rejection Ratio (CMRR)** and $50/60\ \mathrm{Hz}$ mains residual leakage, **quadrature total input-referred noise** combining electrode resistance and AFE noise ($v_{\mathrm{tot}} = \sqrt{v_e^2 + v_a^2}$), **24-bit Sigma-Delta ADC quantization** and **Nyquist anti-aliasing** filtering, serial SPI data-rate budgets across 8 channels, **galvanic battery/optical isolation** principles, and capital-versus-session **break-even horizons** plus **amortized per-session cost** in arbitrary synthetic unitless currency (`CU`).

Every circuit benchmark, BOM figure, and `CU` cost in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly **non-clinical and non-diagnostic**: it provides **zero** IEC 60601 medical-electrical safety certification, zero human-subject EEG recording or wiring instructions, zero diagnostic neurology or seizure-monitoring claims, zero implanted hardware designs, and zero live commercial vendor quotes.

## Architecture of an 8-channel biosignal analog front-end (AFE)

A disciplined 8-channel biosignal acquisition chain moves weak differential microvolt voltages through five sequential stages before reaching digital storage:

1. **Electrode–skin / saline-bath interface & passive protection:** Series current-limiting resistors and transient-voltage clamping diodes protect front-end inputs against electrostatic discharge while keeping added series Johnson–Nyquist resistance small relative to electrode impedance.
2. **Low-noise differential instrumentation amplifier (INA) & Driven-Right-Leg (DRL) loop:** Amplifies the tiny differential signal $V_{\mathrm{diff}} = V_+ - V_-$ by programmable gain $G$ (typically $12\times\text{–}24\times$) while rejecting huge common-mode power-line interference $V_{\mathrm{cm}} = (V_+ + V_-)/2$. A **Driven-Right-Leg (DRL)** inverting feedback amplifier senses the average common-mode voltage across all 8 channels and drives a tiny inverted correction current back into a reference electrode, slashing $V_{\mathrm{cm}}$ by an extra $20\text{–}40\ \mathrm{dB}$!
3. **Analog anti-aliasing low-pass filter:** Attenuates frequency energy above the Nyquist frequency $f_N = f_s / 2$ *before* discrete sampling so high-frequency radio-frequency (RF) and electromyographic (EMG) noise never fold down into the $1\text{–}100\ \mathrm{Hz}$ EEG or $300\text{–}6000\ \mathrm{Hz}$ spike passband! (Digital filters applied *after* sampling can never remove aliased energy once folded!)
4. **Simultaneous 24-bit Sigma-Delta ADCs:** High-resolution oversampled Sigma-Delta converters digitize microvolt biosignals alongside $\pm 200\ \mathrm{mV}$ slow DC electrode half-cell offset potentials without saturating the analog front end—eliminating bulky low-frequency DC-blocking capacitors!
5. **Battery power & digital galvanic isolation:** In benchtop biosignal engineering, the analog front end and ADC must be completely isolated from earth-referenced mains AC outlets (powered via isolated battery and communicating over optical or capacitive digital SPI isolators) to prevent dangerous ground loops and mains fault leakage!

## Derivation: CMRR mains leakage, quadrature noise, SPI throughput & synthetic BOM break-even

### 1. Common-Mode Rejection Ratio (CMRR) and electrode-impedance mismatch

An instrumentation amplifier with differential gain $A_d$ and residual common-mode gain $A_{\mathrm{cm}}$ has linear Common-Mode Rejection Ratio $\mathrm{CMRR} = A_d / A_{\mathrm{cm}}$ (or $\mathrm{CMRR}_{\mathrm{dB}} = 20\log_{10}(\mathrm{CMRR})$). A common-mode $60\ \mathrm{Hz}$ interference amplitude $V_{\mathrm{cm}}$ leaks into the differential output as an equivalent input-referred residual artifact:

$$
V_{\mathrm{res}} = \frac{V_{\mathrm{cm}}}{\mathrm{CMRR}}.
$$

Notice a famous practical trap (**the potential-divider effect**)! Even if an IC datasheet boasts $\mathrm{CMRR}_{\mathrm{IC}} = 110\ \mathrm{dB}$, unequal source impedances $|Z_{e1} - Z_{e2}| = \Delta Z_e$ across differential leads convert common-mode voltage directly into a differential voltage before the IC ever sees it, capping **effective system CMRR** at:

$$
\mathrm{CMRR}_{\mathrm{eff}} \approx \frac{|Z_{\mathrm{in}}|}{\Delta Z_e} \qquad \text{(when } |Z_{\mathrm{in}}|/\Delta Z_e \ll \mathrm{CMRR}_{\mathrm{IC}}\text{)}.
$$

Matched low-impedance electrodes ($\Delta Z_e$ small) paired with ultra-high amplifier input impedance ($|Z_{\mathrm{in}}| \ge 100\ \mathrm{M\Omega}$) are therefore indispensable for clean $100\ \mathrm{dB}$ mains rejection!

### 2. Quadrature input-referred noise floor

Because thermal noise generated by electrode resistance ($v_e$, Module 9) and intrinsic transistor thermal plus $1/f$ flicker noise inside the analog front-end IC ($v_a$) originate from physically independent microscopic fluctuations, their noise powers add—yielding **quadrature RMS summation**:

$$
v_{\mathrm{tot}} = \sqrt{v_e^2 + v_a^2}.
$$

Notice the practical systems-engineering corollary: once electrode noise ($v_e \approx 10\ \mu\mathrm{V}$) dominates an already quiet AFE ($v_a \approx 2\ \mu\mathrm{V}$), paying tenfold more for a $0.5\ \mu\mathrm{V}$ amplifier barely budges $v_{\mathrm{tot}}$ (from $10.20\ \mu\mathrm{V}$ to $10.01\ \mu\mathrm{V}$); real SNR gains come from lowering electrode resistance!

### 3. 8-channel serial SPI data rate and ADC quantization

For $N_{\mathrm{ch}}$ simultaneous channels sampled at rate $f_s$ with $B$ bits per sample (plus framing overhead), minimum continuous serial bit rate is $R_{\mathrm{bit}} = N_{\mathrm{ch}}\,f_s\,B$. For a $B$-bit bipolar ADC spanning full-scale voltage $V_{\mathrm{FS}}$ preceded by gain $G$, input-referred quantization step equals $V_{\mathrm{LSB,in}} = V_{\mathrm{FS}} / (G \cdot 2^B)$.

### 4. Synthetic BOM break-even horizon & per-session amortization (`CU`)

Compare an open-hardware 8-channel biosignal/EEG bench (upfront capital BOM $C_{\mathrm{cap,OH}}$ in synthetic unitless currency `CU`, consumable gel/disposable supplies $c_{\mathrm{OH}}$ per session) against a shared-core or turnkey commercial rental bench (upfront capital $C_{\mathrm{cap,com}}$, higher per-session fee $c_{\mathrm{com}}$). Setting total cumulative cost equal across $N$ sessions gives the **break-even session count** $N_{\mathrm{BE}}$ and **amortized per-session cost** $C_{\mathrm{sess}}$ over $N_{\mathrm{sess}}$ annual sessions:

$$
N_{\mathrm{BE}} = \frac{C_{\mathrm{cap,OH}} - C_{\mathrm{cap,com}}}{c_{\mathrm{com}} - c_{\mathrm{OH}}}, \qquad C_{\mathrm{sess}} = \frac{C_{\mathrm{cap,OH}}}{N_{\mathrm{sess}}} + c_{\mathrm{OH}}.
$$

Just as in our Module 15 Capstone Link 5, evaluating *both* upfront capital budget AND amortized per-session cost prevents an under-utilized rig from quietly blowing past shared-core session costs!

## Fully worked example

Evaluate four synthetic open-hardware 8-channel biosignal AFE and BOM economics benchmarks:

1. **CMRR $60\ \mathrm{Hz}$ mains residual leakage ($V_{\mathrm{cm}} = 200.0\ \mathrm{mV}$) at degraded $80\ \mathrm{dB}$ ($\mathrm{CMRR} = 10{,}000$) vs. matched $100\ \mathrm{dB}$ ($\mathrm{CMRR} = 100{,}000$):**
   With impedance-mismatched electrodes degrading system CMRR to $10{,}000$ ($80\ \mathrm{dB}$):
   $$
   V_{\mathrm{res}}(80\ \mathrm{dB}) = \frac{200.0\ \mathrm{mV}}{10{,}000} = 0.0200\ \mathrm{mV} \quad (20.0\ \mu\mathrm{V},\ \text{comparable to alpha EEG!}).
   $$
   Restoring matched gel contact to achieve $\mathrm{CMRR} = 100{,}000$ ($100\ \mathrm{dB}$) slashes mains leakage tenfold to:
   $$
   V_{\mathrm{res}}(100\ \mathrm{dB}) = \frac{200.0\ \mathrm{mV}}{100{,}000} = 0.00200\ \mathrm{mV} \quad (2.00\ \mu\mathrm{V}).
   $$

2. **Total input-referred quadrature RMS noise ($v_e = 0.00600\ \mathrm{mV}$, $v_a = 0.00800\ \mathrm{mV}$):**
   $$
   v_{\mathrm{tot}} = \sqrt{(0.00600)^2 + (0.00800)^2} = \sqrt{3.60 \times 10^{-5} + 6.40 \times 10^{-5}} = 0.01000\ \mathrm{mV} \quad (10.0\ \mu\mathrm{V}).
   $$

3. **Open-hardware 8-channel rig vs. shared-core session break-even audit ($C_{\mathrm{cap,OH}} = 2400\ \mathrm{CU}$, $c_{\mathrm{OH}} = 12.0\ \mathrm{CU/session}$; commercial rental $C_{\mathrm{cap,com}} = 0\ \mathrm{CU}$, $c_{\mathrm{com}} = 52.0\ \mathrm{CU/session}$):**
   $$
   N_{\mathrm{BE}} = \frac{2400 - 0}{52.0 - 12.0} = \frac{2400}{40.0} = 60.0\ \text{sessions}.
   $$
   Beyond $60$ bench phantom/teaching sessions, the open-hardware board saves $40.0\ \mathrm{CU}$ per session; below $60$ sessions, renting existing shared-core bench time carries lower total `CU` outlay!

4. **Annualized per-session amortization check ($C_{\mathrm{cap}} = 4200\ \mathrm{CU}$, $c_{\mathrm{var}} = 12.0\ \mathrm{CU/session}$, $N_{\mathrm{sess}} = 200$):**
   $$
   C_{\mathrm{sess}} = \frac{4200}{200} + 12.0 = 21.0 + 12.0 = 33.00\ \mathrm{CU/session} \quad (\le 45.0\ \mathrm{CU}\ \text{core benchmark!}).
   $$

## Regimes and model breakdown

Three operational and regulatory boundaries govern open-hardware biosignal rigs strictly:

- **Hidden engineering labor & calibration maintenance:** Pure component BOM sheets exclude PCB assembly debugging, enclosure shielding, phantom signal-generator verification, and software driver maintenance—making true total cost higher than raw chip pricing unless engineering time is budgeted explicitly.
- **Motion artifact & electrode half-cell drift:** Even a $24$-bit Sigma-Delta AFE cannot prevent mechanical cable tug or skin-stretch potentials (millivolt half-cell shifts) from contaminating low-frequency delta/theta bands—bridging directly into the artifact-discrimination audit of Module 16!
- **Strict non-clinical, non-diagnostic & electrical-safety scope:** All BOM budgets (`CU`) and circuit specifications here are strictly `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning STEM project. Never connect uncertified home-built electronics to human subjects or AC mains; this package provides zero IEC 60601 electrical-safety approval, zero clinical diagnostic EEG certification, zero human implant hardware guidance, and zero FDA/IRB authorization.
