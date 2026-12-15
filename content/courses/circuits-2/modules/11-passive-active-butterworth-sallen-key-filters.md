# Passive and Active Butterworth and Sallen-Key Filters

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Magnitude/Frequency Scaling and $n$-th Order Butterworth Synthesis

Filter design commonly begins from a normalized $1\text{ rad/s}$ prototype terminated in $1\ \Omega$ and transforms it to any target cutoff $\omega_c$ and impedance level $R_{\text{target}}$ via two orthogonal scaling factors: **impedance scale** $k_m = R'/R$ and **frequency scale** $k_f = \omega_c'/\omega_c$:

$$R' = k_m R, \qquad L' = \frac{k_m}{k_f} L, \qquad C' = \frac{C}{k_m k_f}.$$

Notice that $k_m$ raises $R$ and $L$ while lowering $C$ (leaving $\omega_c = 1/\sqrt{LC}$ invariant), whereas $k_f$ divides both $L$ and $C$ equally to shift poles radially without altering impedance ratios or $Q$.

An $n$-th order **Butterworth low-pass filter** achieves maximally flat passband magnitude near $\omega = 0$ (zero first $2n-1$ derivatives of $|H(j\omega)|^2$):

$$|H(j\omega)| = \frac{K}{\sqrt{1 + \left(\omega / \omega_c\right)^{2n}}}, \qquad |H(j\omega_c)| = \frac{K}{\sqrt{2}} \quad (-3.01\text{ dB}).$$

Its $n$ left-half-plane poles lie equally spaced at angle $\pi/n$ around a semicircle of radius $\omega_c$: $s_k = \omega_c e^{j\pi(2k + n - 1)/(2n)}$ for $k = 1,\dots,n$. For $n=2$, the normalized denominator is $s^2 + \sqrt{2}s + 1$, corresponding to damping $\zeta = 1/\sqrt{2} = 0.7071$ and quality factor $Q = 1/\sqrt{2} \approx 0.7071$. Cascading $n$ passive $RC$ stages *cannot* realize complex Butterworth poles (since passive $RC$ poles are confined to the negative real axis with $Q \le 0.5$); realizing $Q > 0.5$ without inductors requires active feedback!

## 2. Active Sallen-Key Topology, $Q$ Sensitivity, and Oscillation Threshold

The **Sallen-Key second-order low-pass filter** uses two resistors ($R_1, R_2$), two capacitors ($C_1, C_2$), and a non-inverting op-amp stage of DC gain $K = 1 + R_f / R_a$ ($K=1$ for unity-gain follower). Writing KCL at the intermediate node and non-inverting input gives the exact transfer function:

$$H(s) = \frac{K\,\omega_0^2}{s^2 + \left(\frac{1}{R_1 C_1} + \frac{1}{R_2 C_1} + \frac{1 - K}{R_2 C_2}\right)s + \frac{1}{R_1 R_2 C_1 C_2}}, \qquad \omega_0 = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}.$$

In the common **equal-component design** ($R_1 = R_2 = R$, $C_1 = C_2 = C$), $\omega_0 = \frac{1}{RC}$ and the damping term simplifies to $(3 - K)\omega_0$, giving:

$$Q_{\text{SK}} = \frac{1}{3 - K}, \qquad \zeta_{\text{SK}} = \frac{3 - K}{2}.$$

This reveals an essential active-circuit sensitivity boundary:
- **Butterworth ($Q = 1/\sqrt{2} \approx 0.7071$):** requires $K = 3 - \sqrt{2} = 1.5858$.
- **Instability / Oscillation threshold ($K \ge 3$):** as $K \to 3^-$, $Q_{\text{SK}} \to \infty$ and the poles cross the $j\omega$ axis into the RHP, turning the filter into an oscillator! Because $Q$ depends on the difference $(3 - K)$, high-$Q$ bandpass/low-pass sections ($Q > 5$) become violently sensitive to resistor tolerance in equal-component Sallen-Key form and are better built with unity-gain Sallen-Key ($K=1$, $C_1/C_2 = 4Q^2$) or multi-op-amp state-variable/Tow-Thomas biquads.

## 3. Worked Example: Second-Order Sallen-Key Butterworth Filter

Design and evaluate an equal-component Sallen-Key low-pass filter using $R_1 = R_2 = 10.0\text{ k}\Omega$, $C_1 = C_2 = 15.915\text{ nF}$, and non-inverting gain $K = 1.586$.

1. **Corner frequency and quality factor:**
   $$f_0 = \frac{1}{2\pi (10.0 \times 10^3)(15.915 \times 10^{-9})} = 1000.0\text{ Hz}, \qquad Q = \frac{1}{3 - 1.586} = 0.7072.$$
2. **Stopband attenuation at $f = 3 f_0 = 3000\text{ Hz}$:** With normalized frequency $u = f/f_0 = 3.00$:
   $$|H(j3f_0)| = \frac{1.586}{\sqrt{(1 - 9.00)^2 + (3.00/0.7072)^2}} = \frac{1.586}{\sqrt{64.00 + 18.00}} = \frac{1.586}{\sqrt{82.00}} = 0.17515,$$
   which equals $-19.14\text{ dB}$ relative to the passband gain $K = 1.586$ (matching the exact Butterworth $-10\log_{10}(1 + 3^4) = -19.14\text{ dB}$).

## 4. Model Assumptions and Scope Boundaries

Ideal Sallen-Key formulas assume infinite op-amp gain-bandwidth product (GBW $\gg Q f_0$), zero output impedance, and linear operation inside supply rails. High-frequency feedthrough through $C_1$ when op-amp output impedance rises limits real stopband attenuation; board-level EMI layout and clinical medical-filter qualification are out of scope.
