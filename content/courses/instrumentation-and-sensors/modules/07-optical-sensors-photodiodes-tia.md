# Optical Sensors, Photodiodes, and Transimpedance Amplifiers

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Photodiode Responsivity, Biasing Modes, and Beer–Lambert Sensing

A semiconductor $p\text{-}n$ or PIN photodiode converts incident optical power $P_{\text{opt}}$ at wavelength $\lambda$ into photocurrent $I_{\text{ph}}$ when photon energy $E_{\text{ph}} = hc / \lambda$ exceeds the semiconductor bandgap. Defining external quantum efficiency $\eta(\lambda)$ as collected electrons per incident photon yields spectral responsivity $\mathcal{R}(\lambda)$ [A/W]:

$$\mathcal{R}(\lambda) = \frac{\eta\,q\,\lambda}{h\,c}, \qquad I_{\text{ph}} = \mathcal{R}(\lambda)\,P_{\text{opt}},$$

where $h = 6.62607 \times 10^{-34}\text{ J}\cdot\text{s}$, $c = 2.99792 \times 10^8\text{ m/s}$, and $q = 1.60218 \times 10^{-19}\text{ C}$. Two operating modes trade dark current against speed:
- **Photovoltaic mode ($V_{\text{bias}} = 0\text{ V}$):** Zero reverse bias suppresses dark leakage current $I_{\text{dark}}$ and $1/f$ noise for ultra-low-light DC photometry, at the expense of larger junction capacitance $C_j$ and slower speed.
- **Photoconductive mode ($V_{\text{rev}} > 0$):** Reverse bias widens the depletion region, sharply lowering $C_j$ and accelerating carrier sweep-out at the cost of higher $I_{\text{dark}}$ (which roughly doubles every $8\text{–}10\text{ K}$).

In optical absorbance cuvettes, monochromatic transmittance obeys the Beer–Lambert relation $A = -\log_{10}(I/I_0) = \varepsilon_\lambda \ell c$, though stray light and polychromatic sources cause high-absorbance rollover.

## 2. Transimpedance Amplifier (TIA) Gain, Stability, and Noise

Feeding $I_{\text{ph}}$ into the summing junction of an inverting op-amp with feedback resistor $R_f$ produces $V_{\text{out}} = -I_{\text{ph}} R_f$ while holding the diode near zero volts across its terminals, linearizing response across decades of irradiance. However, total input capacitance $C_{\text{in}} = C_j + C_{\text{amp}}$ creates a feedback pole that reduces phase margin against the op-amp's gain-bandwidth product $f_{\text{GBW}}$. Placing a small compensation capacitor $C_f$ in parallel with $R_f$ stabilizes the loop (maximally flat Butterworth response near $45^\circ\text{–}65^\circ$ phase margin) when:

$$C_f \ge \sqrt{\frac{C_{\text{in}}}{2\pi R_f f_{\text{GBW}}}}, \qquad f_{-3\text{dB}} = \frac{1}{2\pi R_f C_f}.$$

Two fundamental noise densities compete at the TIA input: **shot noise** from discrete charge arrival $i_{n,\text{shot}} = \sqrt{2 q (I_{\text{ph}} + I_{\text{dark}})}$ and **Johnson–Nyquist thermal noise** from the feedback resistor $i_{n,R_f} = \sqrt{4 k_B T / R_f}$. Notice a crucial scaling advantage: quadrupling $R_f$ increases signal voltage $4\times$ while doubling thermal noise voltage ($V_{n,R_f} = \sqrt{4 k_B T R_f B}$), raising thermal-limited SNR by $2\times$ until shot noise or dark current dominates.

## 3. Worked Example: Synthetic Silicon Photodiode TIA

Consider a synthetic photodiode at $\lambda = 650\text{ nm}$ with $\eta = 0.78$, $I_{\text{dark}} = 1.50\text{ nA}$, and $C_{\text{in}} = 32.0\text{ pF}$, paired with an op-amp having $f_{\text{GBW}} = 8.00\text{ MHz}$ and $R_f = 500\text{ k}\Omega$ at $T = 300\text{ K}$:
1. **Responsivity and output:** $\mathcal{R} = \frac{0.78 \times 1.60218 \times 10^{-19} \times 650 \times 10^{-9}}{6.62607 \times 10^{-34} \times 2.99792 \times 10^8} = 0.4090\text{ A/W}$. Receiving $P_{\text{opt}} = 12.0\ \mu\text{W}$ generates $I_{\text{ph}} = 4.908\ \mu\text{A}$ and $|V_{\text{out}}| = 2.454\text{ V}$.
2. **Stabilizing $C_f$ and bandwidth:** $C_{f,\min} = \sqrt{\frac{32.0 \times 10^{-12}}{2\pi (5.00 \times 10^5)(8.00 \times 10^6)}} = 1.128\text{ pF}$, giving $f_{-3\text{dB}} = \frac{1}{2\pi (5.00\times 10^5)(1.128\times 10^{-12})} = 282.1\text{ kHz}$.
3. **Total input noise over $B = 10.0\text{ kHz}$:** $i_{n,\text{shot}}^2 = 2 q (4.9095 \times 10^{-6}) = 1.573 \times 10^{-24}\text{ A}^2/\text{Hz}$ and $i_{n,R_f}^2 = 4 k_B (300) / (5.00 \times 10^5) = 3.314 \times 10^{-26}\text{ A}^2/\text{Hz}$, yielding $I_{n,\text{rms}} = \sqrt{1.606 \times 10^{-24} \times 10^4} = 126.7\text{ pA}$ (shot-noise limited).

## 4. Model Assumptions and Scope Boundaries

Equations assume linear photodiode quantum yield below optical saturation, negligible op-amp input voltage-noise peaking ($e_{n,\text{amp}}$ term), and monochromatic illumination. Clinical pulse oximetry diagnostic algorithms and FDA-regulated optical diagnostic hardware are outside the scope of this unit.
