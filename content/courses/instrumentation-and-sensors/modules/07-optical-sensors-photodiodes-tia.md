# Optical Sensors, Photodiodes, and Transimpedance Amplifiers

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Photodiode Operation Modes and Optical Absorbance Sensing

A semiconductor $p\text{-}n$ or PIN photodiode absorbs incident photons whose energy $E_{\text{ph}} = h c / \lambda$ exceeds the material bandgap ($E_g \approx 1.12\text{ eV}$ for silicon, cutoff $\lambda_{\max} \approx 1107\text{ nm}$; $\sim 0.75\text{ eV}$ for InGaAs up to $1700\text{ nm}$), separating electron–hole pairs across the depletion region into an external photocurrent $I_{\text{ph}}$ strictly linear over six to eight decades of irradiance when the terminal voltage is held constant.

Two biasing modes balance dark noise against high-speed bandwidth:
- **Photovoltaic mode ($V_{\text{bias}} = 0\text{ V}$):** Zero reverse voltage suppresses DC dark leakage current $I_{\text{dark}}$ and low-frequency $1/f$ noise—ideal for precision low-light photometry—at the cost of a narrow depletion layer with high junction capacitance $C_j$.
- **Photoconductive mode ($V_{\text{rev}} > 0$):** Reverse bias widens the depletion region, dropping $C_j$ dramatically and accelerating carrier transit time at the cost of higher $I_{\text{dark}}$ (which roughly doubles for every $8\text{–}10\text{ K}$ temperature rise) and increased shot noise.

In monochromatic cuvette photometry, optical transmittance $T_{\text{opt}} = I / I_0$ follows the Beer–Lambert law $A = -\log_{10}(I / I_0) = \varepsilon_\lambda \ell c$, where stray light and spectral bandwidth cause high-absorbance rollover above $A \approx 2.5\text{–}3$.

## First-Principles Derivation

### Quantum Efficiency and Spectral Responsivity

Consider monochromatic optical power $P_{\text{opt}}$ [W] at wavelength $\lambda$ striking a photodiode. Each photon carries energy $E_{\text{ph}} = h c / \lambda$, so the incident photon arrival rate is $\Phi_{\text{ph}} = P_{\text{opt}} / E_{\text{ph}} = P_{\text{opt}} \lambda / (h c)$ [photons/s]. Defining the **external quantum efficiency** $\eta(\lambda) \in (0, 1)$ as the fraction of incident photons producing a collected electron–hole pair at the terminals, the photocurrent $I_{\text{ph}} = \eta q \Phi_{\text{ph}}$ yields the spectral responsivity $\mathcal{R}(\lambda)$ [A/W]:

$$\mathcal{R}(\lambda) \equiv \frac{I_{\text{ph}}}{P_{\text{opt}}} = \frac{\eta\,q\,\lambda}{h\,c},$$

with $q = 1.60218 \times 10^{-19}\text{ C}$, $h = 6.62607 \times 10^{-34}\text{ J}\cdot\text{s}$, and $c = 2.99792 \times 10^8\text{ m/s}$. Notice the clean numerical form: $\mathcal{R}(\lambda) \approx \eta \cdot \frac{\lambda\,[\mu\text{m}]}{1.2398}\text{ A/W}$. Longer sub-cutoff wavelengths carry fewer joules per photon, so at constant $\eta$ a watt of $850\text{ nm}$ light yields $1.7\times$ more electrons per second than a watt of $500\text{ nm}$ light until $\lambda$ approaches the bandgap cutoff where absorption depth exceeds the depletion width and $\eta(\lambda)$ collapses.

### Transimpedance Amplifier (TIA) Loop Stability and Compensation Capacitor $C_f$

Connecting the photodiode directly across a load resistor $R_L$ shifts diode voltage by $I_{\text{ph}} R_L$, forward-biasing the diode logarithmically and slowing rise time to $R_L C_j$. Feeding $I_{\text{ph}}$ instead into the inverting summing junction of an op-amp with feedback resistor $R_f$ pins the anode at virtual ground ($0\text{ V}$), delivering linear output $V_{\text{out}} = -I_{\text{ph}} R_f$.

However, total shunt capacitance at the inverting node $C_{\text{in}} = C_j + C_{\text{amp,diff}} + C_{\text{amp,cm}} + C_{\text{stray}}$ interacts with $R_f$ to create a phase-lag pole in the feedback factor $\beta(s)$! Modeling the op-amp with single-pole open-loop gain $A_{\text{OL}}(s) \approx \frac{\omega_{\text{GBW}}}{s}$ ($\omega_{\text{GBW}} = 2\pi f_{\text{GBW}}$) and placing compensation capacitor $C_f$ in parallel with $R_f$ gives feedback impedance $Z_f(s) = \frac{R_f}{1 + s R_f C_f}$ and input impedance $Z_{\text{in}}(s) = \frac{1}{s C_{\text{in}}}$, so the feedback factor is:

$$\beta(s) = \frac{Z_{\text{in}}(s)}{Z_{\text{in}}(s) + Z_f(s)} = \frac{1 + s R_f C_f}{1 + s R_f (C_{\text{in}} + C_f)}.$$

Notice that $1 / \beta(s)$ (the **noise gain**) starts at unity at DC, rises with a zero at $f_z = \frac{1}{2\pi R_f (C_{\text{in}} + C_f)}$ at $+20\text{ dB/decade}$, and flattens at $1 + C_{\text{in}}/C_f$ above $f_p = \frac{1}{2\pi R_f C_f}$. Forming the loop gain $T(s) = A_{\text{OL}}(s)\,\beta(s)$ gives the closed-loop transimpedance denominator:

$$1 + T(s) = 0 \implies s^2\!\left(\frac{R_f(C_{\text{in}} + C_f)}{\omega_{\text{GBW}}}\right) + s\!\left(R_f C_f + \frac{1}{\omega_{\text{GBW}}}\right) + 1 = 0.$$

Identifying canonical second-order natural frequency $\omega_n = \sqrt{\frac{\omega_{\text{GBW}}}{R_f (C_{\text{in}} + C_f)}}$ and damping ratio $\zeta = \frac{1}{2}\left(R_f C_f + \omega_{\text{GBW}}^{-1}\right)\omega_n$ (neglecting tiny $\omega_{\text{GBW}}^{-1}$ and taking $C_{\text{in}} \gg C_f$):

$$\zeta \approx \frac{1}{2} R_f C_f \sqrt{\frac{\omega_{\text{GBW}}}{R_f C_{\text{in}}}} = \frac{C_f}{2}\sqrt{\frac{2\pi R_f f_{\text{GBW}}}{C_{\text{in}}}}.$$

Enforcing a critically flat **Butterworth closed-loop response** ($\zeta \ge 1/\sqrt{2}$, yielding $\sim 65^\circ$ phase margin and preventing high-frequency noise-gain peaking) sets $2\zeta^2 \ge 1$, giving $\frac{1}{2} C_f^2 \frac{2\pi R_f f_{\text{GBW}}}{C_{\text{in}}} \ge 1$—or at the $\sim 45^\circ$–$65^\circ$ stability boundary ($f_p \le \sqrt{f_z f_{\text{GBW}}}$, i.e., $\zeta \ge 0.5$ to $0.707$):

$$C_f \ge \sqrt{\frac{C_{\text{in}}}{2\pi R_f f_{\text{GBW}}}}, \qquad f_{-3\text{dB}} = \frac{1}{2\pi R_f C_f}.$$

(Using the factor $\sqrt{C_{\text{in}} / (2\pi R_f f_{\text{GBW}})}$ corresponds directly to placing the feedback pole $f_p$ at the geometric mean $\sqrt{f_z f_{\text{GBW}}}$, giving $\zeta = 0.5$ and $\approx 45^\circ$ phase margin; multiplying $C_f$ by $\sqrt{2}$ achieves maximally flat $\zeta = 0.707$ Butterworth damping.) Without $C_f$, $1/\beta$ intersects $A_{\text{OL}}$ at a $40\text{ dB/decade}$ rate of closure, causing severe peaking or sustained oscillation!

### Shot-Noise vs. Johnson-Noise Crossover Current $I_{\text{cross}}$

Two fundamental white current-noise densities compete at the TIA summing junction:
- **Quantum shot noise** from Poissonian arrival of discrete electrons in signal plus dark current: $S_{i,\text{shot}} = 2 q (I_{\text{ph}} + I_{\text{dark}})$ [$\text{A}^2/\text{Hz}$].
- **Feedback-resistor Johnson–Nyquist noise:** $S_{i,R_f} = \frac{4 k_B T}{R_f}$ [$\text{A}^2/\text{Hz}$].

Equating these two noise power densities defines the **shot-to-Johnson crossover current** $I_{\text{cross}}$:

$$2 q I_{\text{cross}} = \frac{4 k_B T}{R_f} \implies I_{\text{cross}} = \frac{2 k_B T}{q R_f} = \frac{2 V_T}{R_f},$$

where $V_T \equiv k_B T / q \approx 25.85\text{ mV}$ at $T = 300\text{ K}$ is the thermal voltage. Multiplying both sides by $R_f$ reveals a remarkable **universal design rule**:

$$|V_{\text{out,cross}}| = I_{\text{cross}} R_f = 2 V_T \approx 51.7\text{ mV}\quad (\text{at } 300\text{ K}),$$

completely independent of $R_f$! Whenever the DC TIA output voltage exceeds $\approx 52\text{ mV}$, quantum shot noise exceeds feedback-resistor thermal noise (provided op-amp voltage-noise peaking stays subdominant). Conversely, below $52\text{ mV}$, enlarging $R_f$ boosts thermal-limited SNR as $\sqrt{R_f}$ (signal $\propto R_f$, thermal noise voltage $\propto \sqrt{R_f}$) until $I_{\text{ph}} R_f$ crosses $2 V_T$ or bandwidth collapses.

## Quantitative Scaling & Regime Comparison

| TIA Operating Regime | Governing Condition | Dominant Noise Source | Signal-to-Noise Scaling | Key Engineering Action |
| --- | --- | --- | --- | --- |
| Johnson-limited (ultra-low light) | $I_{\text{tot}} < 2 V_T / R_f$ ($|V_{\text{out}}| < 51.7\text{ mV}$) | Feedback resistor $4 k_B T / R_f$ | $\text{SNR} \propto I_{\text{ph}}\sqrt{R_f / B}$ | Increase $R_f$ (up to bandwidth or rail limit) |
| Shot-limited (quantum floor) | $I_{\text{tot}} > 2 V_T / R_f$ ($|V_{\text{out}}| > 51.7\text{ mV}$) | Photocurrent shot $2 q I_{\text{ph}}$ | $\text{SNR} = \sqrt{I_{\text{ph}} / (2 q B)}$ | Fundamental optical limit; narrow $B$ or raise $P_{\text{opt}}$ |
| Dark-current-limited | $I_{\text{dark}} > I_{\text{ph}}$ | Dark-current shot $2 q I_{\text{dark}}$ | $\text{SNR} \propto I_{\text{ph}} / \sqrt{I_{\text{dark}}}$ | Switch to $0\text{ V}$ photovoltaic mode or cool diode |
| Voltage-noise peaked ($e_n C_{\text{in}}$) | High $f > f_z = (2\pi R_f C_{\text{in}})^{-1}$ | Op-amp $e_{n,\text{amp}}\cdot 2\pi f C_{\text{in}}$ | Noise density rises as $+20\text{ dB/decade}$ | Minimize $C_j$ (reverse bias, small area), choose low $e_n$ |
| Under-compensated loop | $C_f < \sqrt{C_{\text{in}} / (2\pi R_f f_{\text{GBW}})}$ | Resonant noise-gain peak | Severe ringing / instability | Add $C_f$ to restore $45^\circ\text{–}65^\circ$ phase margin |

## 3. Worked Example: Synthetic Silicon Photodiode TIA

Consider a synthetic photodiode at $\lambda = 650\text{ nm}$ with $\eta = 0.78$, $I_{\text{dark}} = 1.50\text{ nA}$, and $C_{\text{in}} = 32.0\text{ pF}$, paired with an op-amp ($f_{\text{GBW}} = 8.00\text{ MHz}$) and $R_f = 500\text{ k}\Omega$ at $T = 300\text{ K}$:

1. **Responsivity and output:** $\mathcal{R} = \frac{0.78 \times 1.60218 \times 10^{-19} \times 650 \times 10^{-9}}{6.62607 \times 10^{-34} \times 2.99792 \times 10^8} = 0.4090\text{ A/W}$. Incident $P_{\text{opt}} = 12.0\ \mu\text{W}$ generates $I_{\text{ph}} = 4.908\ \mu\text{A}$ and $|V_{\text{out}}| = 2.454\text{ V}$.
2. **Stabilizing $C_f$ and bandwidth:** $C_{f,\min} = \sqrt{\frac{32.0 \times 10^{-12}}{2\pi (5.00 \times 10^5)(8.00 \times 10^6)}} = 1.128\text{ pF}$, giving $f_{-3\text{dB}} = \frac{1}{2\pi (5.00 \times 10^5)(1.128 \times 10^{-12})} = 282.1\text{ kHz}$.
3. **Crossover check and RMS noise over $B = 10.0\text{ kHz}$:** Crossover current is $I_{\text{cross}} = \frac{2(0.025852)}{5.00 \times 10^5} = 103.4\text{ nA}$. Since $I_{\text{ph}} = 4.908\ \mu\text{A} \gg 103.4\text{ nA}$, shot noise dominates ($i_{n,\text{shot}}^2 = 2 q (4.9095 \times 10^{-6}) = 1.573 \times 10^{-24}\text{ A}^2/\text{Hz}$ vs. $i_{n,R_f}^2 = 3.314 \times 10^{-26}\text{ A}^2/\text{Hz}$), yielding $I_{n,\text{rms}} = \sqrt{1.606 \times 10^{-24} \times 10^4} = 126.7\text{ pA}$.

## Model Breakdown & Hardware Confounders

Real optical front ends exhibit critical non-idealities beyond the basic shot-plus-Johnson model:

- **High-frequency $e_n C_{\text{in}}$ noise-gain differentiation:** Op-amp input voltage noise $e_{n,\text{amp}}$ sees closed-loop gain $1 + j\omega R_f C_{\text{in}}$ between $f_z$ and $f_p$, creating a rising "+20 dB/decade" noise triangle that dominates wideband ($>\!100\text{ kHz}$) TIA RMS noise unless an external post-TIA low-pass filter rolls off above the signal band.
- **Stray PCB capacitance across $R_f$:** A standard surface-mount resistor and PCB pads carry $0.2\text{–}0.5\text{ pF}$ of parasitic parallel capacitance, capping $f_{-3\text{dB}}$ on gigaohm TIAs below $1\text{ kHz}$ regardless of nominal $C_f$.
- **Optical saturation and ambient stray light:** Intense background illumination generates large DC shot noise and pushes the TIA output into the supply rail; optical bandpass filters plus chopped lock-in detection reject ambient light.
- **Temperature-driven dark-current runaway:** In photoconductive mode, $I_{\text{dark}}$ doubles roughly every $8\text{–}10\text{ K}$, degrading low-light dynamic range rapidly inside uncooled enclosures.

All photodiode and amplifier parameters above are synthetic instructional models; clinical pulse oximetry diagnostic algorithms and regulated optical diagnostic hardware lie outside course scope.
