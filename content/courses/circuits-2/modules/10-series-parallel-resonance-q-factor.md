# Series and Parallel Resonance, Quality Factor $Q$, and Bandwidth Scaling

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Resonant Frequency, Quality Factor $Q$, and Exact Half-Power Bandwidth

In a second-order $RLC$ network, **resonance** occurs at the angular frequency $\omega_0$ where input impedance becomes purely real (zero reactive power exchange between $L$ and $C$, so stored magnetic energy equals stored electric energy on average):

$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}.$$

The **quality factor** $Q$ measures energy stored per cycle relative to energy dissipated per radian at resonance: $Q = 2\pi \frac{W_{\text{stored,peak}}}{W_{\text{dissipated/cycle}}}$. Evaluating $Q$ in terms of circuit elements distinguishes series and parallel resonance:

- **Series $RLC$ ($R$ in series with $L$ and $C$):**
  $$Q_s = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}.$$
  At $\omega = \omega_0$, series impedance drops to its minimum $\mathbf{Z}(\omega_0) = R$, current peaks at $I_{\max} = V_s/R$, and reactive branch voltages magnify by $Q_s$: $|\mathbf{V}_L(\omega_0)| = |\mathbf{V}_C(\omega_0)| = Q_s V_s$ (which can dramatically exceed the source voltage!).
- **Parallel $RLC$ ($R_p$ in parallel with $L$ and $C$):**
  $$Q_p = \frac{R_p}{\omega_0 L} = \omega_0 R_p C = R_p\sqrt{\frac{C}{L}}.$$
  At $\omega = \omega_0$, parallel impedance peaks at $\mathbf{Z}(\omega_0) = R_p$, and branch currents magnify by $Q_p$: $|\mathbf{I}_L(\omega_0)| = |\mathbf{I}_C(\omega_0)| = Q_p I_s$.

Notice that $Q$ links directly to the damping ratio via $Q = \frac{1}{2\zeta}$. Defining the **half-power ($-3.01\text{ dB}$) frequencies** $\omega_1 < \omega_0 < \omega_2$ where delivered power drops to half its resonant peak ($|Z_{\text{series}}| = \sqrt{2}R$ or $|Z_{\text{parallel}}| = R_p/\sqrt{2}$), solving the quadratic gives exact geometric symmetry $\omega_0 = \sqrt{\omega_1 \omega_2}$ and exact **bandwidth** $BW = \omega_2 - \omega_1$:

$$\omega_{1,2} = \omega_0\left(\sqrt{1 + \frac{1}{4Q^2}} \mp \frac{1}{2Q}\right), \qquad BW = \omega_2 - \omega_1 = \frac{\omega_0}{Q} \quad (\text{or } B_{\text{Hz}} = \frac{f_0}{Q}).$$

Unlike the arithmetic approximation $\omega_0 \mp BW/2$ (valid only when $Q \gg 10$), the exact formula holds for *every* $Q > 0$.

## 2. Practical Tank Circuits: Series-to-Parallel Coil Conversion

Real inductors carry winding resistance $R_s$ in series with $L$, which sits in parallel with capacitor $C$ in an RF or bandpass tank. Converting the series coil branch $R_s + j\omega L$ into an equivalent parallel admittance $\frac{1}{R_p} + \frac{1}{j\omega L_p}$ around a narrow frequency band yields:

$$Q_{\text{coil}} = \frac{\omega L}{R_s}, \qquad R_p = R_s\left(1 + Q_{\text{coil}}^2\right), \qquad L_p = L\left(1 + \frac{1}{Q_{\text{coil}}^2}\right).$$

When $Q_{\text{coil}} \ge 10$, $L_p \approx L$ within $1\%$ and $R_p \approx Q_{\text{coil}}^2 R_s$, transforming a tiny series coil loss into a large parallel damping resistor whose loaded $Q_{\text{loaded}} = \frac{R_p \parallel R_{\text{ext}}}{\omega_0 L}$ sets the true tank bandwidth.

## 3. Worked Example: High-$Q$ Parallel Tank with Series Coil Loss

Consider a synthetic tank circuit with capacitor $C = 100\text{ pF}$ in parallel with a practical inductor of $L = 25.0\ \mu\text{H}$ and series winding resistance $R_s = 2.00\ \Omega$.

1. **Resonant frequency and coil $Q$:** Assuming high $Q$ ($L_p \approx L$):
   $$\omega_0 = \frac{1}{\sqrt{25.0 \times 10^{-6} \times 100 \times 10^{-12}}} = 2.000 \times 10^7\text{ rad/s}, \qquad f_0 = \frac{\omega_0}{2\pi} = 3.1831\text{ MHz}.$$
   Coil quality factor at $\omega_0$ is $Q_{\text{coil}} = \frac{2.000 \times 10^7 \times 25.0 \times 10^{-6}}{2.00} = 250.0$.
2. **Equivalent parallel resistance and bandwidth:** Converting the series loss gives
   $$R_p = R_s\left(1 + Q_{\text{coil}}^2\right) = 2.00\,(1 + 62{,}500) = 125.002\text{ k}\Omega.$$
   With no external load, the unloaded $-3\text{ dB}$ bandwidth is $B_{\text{Hz}} = \frac{f_0}{Q} = \frac{3.1831\text{ MHz}}{250.0} = 12.73\text{ kHz}$.

## 4. Model Assumptions and Scope Boundaries

Series-to-parallel tank equivalence is frequency-dependent and strictly local to a narrow band near $\omega_0$; if external source/load resistances are comparable to $R_p$, loaded $Q$ drops accordingly. Distributed parasitic winding capacitance (self-resonance) and RF skin-effect resistance variations are outside this lumped model.
