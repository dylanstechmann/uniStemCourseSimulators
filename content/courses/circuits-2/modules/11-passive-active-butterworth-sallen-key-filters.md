# Passive and Active Butterworth and Sallen-Key Filters

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Impedance/Frequency Scaling and Passive vs. Active Synthesis Boundaries

Filter design begins from a normalized prototype having unit cutoff $\omega_c = 1\text{ rad/s}$ and unit termination $R = 1\ \Omega$, then scales every passive element to target impedance level $R' = k_m R$ and target cutoff frequency $\omega_c' = k_f \omega_c$ using two orthogonal factors: **magnitude (impedance) scale** $k_m = R'/R$ and **frequency scale** $k_f = \omega_c'/\omega_c$:

$$R' = k_m R, \qquad L' = \frac{k_m}{k_f} L, \qquad C' = \frac{C}{k_m k_f}.$$

Verify directly that every scaled branch impedance satisfies $\mathbf{Z}'(j k_f \omega) = k_m \mathbf{Z}(j\omega)$: for an inductor, $j(k_f\omega)L' = j k_f\omega\frac{k_m}{k_f}L = k_m(j\omega L)$; for a capacitor, $\frac{1}{j(k_f\omega)C'} = \frac{k_m k_f}{j k_f\omega C} = k_m\frac{1}{j\omega C}$. Consequently, any dimensionless transfer ratio $H'(j k_f \omega) = H(j\omega)$ shifts rigidly in frequency without altering passband shape, pole $Q$, or termination match!

Why do audio and instrumentation filters below $\sim 100\text{ kHz}$ turn to **active $RC$ op-amp filters** rather than passive $LC$ or passive $RC$ ladders? Passive $LC$ ladders require bulky, lossy inductors at low frequencies, whereas **any passive $RC$ network without inductors or active gain has all driving-point and natural poles confined strictly to the negative real axis** ($\zeta \ge 1$, hence $Q \le 0.5$)! Realizing complex-conjugate Butterworth or Chebyshev poles ($Q > 0.5$) without inductors therefore strictly requires controlled active feedback.

## 2. First-Principles Derivation: Sallen-Key Nodal Proof, Butterworth Pole Pairing, Sensitivity, and Finite-GBW Distortion

### 2.1 Active Sallen-Key Biquad Nodal Derivation

Consider the canonical second-order **Sallen-Key low-pass biquad**: input $V_{\mathrm{in}}$ passes through resistor $R_1$ to intermediate node $V_x$, then through resistor $R_2$ to the op-amp non-inverting terminal $V_+$; capacitor $C_1$ feeds back from the op-amp output $V_{\mathrm{out}}$ to node $V_x$, while capacitor $C_2$ shunts node $V_+$ to ground. The op-amp is configured as a non-inverting voltage-controlled voltage source (VCVS) of closed-loop DC gain $K = 1 + R_f / R_a \ge 1$, so with ideal op-amp input impedance ($I_+ = 0$) we have $V_+ = V_{\mathrm{out}} / K$.

Write exact $s$-domain KCL at the two passive nodes $V_+$ and $V_x$:
1. **Node $V_+$:** $\frac{V_+ - V_x}{R_2} + s C_2 V_+ = 0 \implies V_x = V_+\bigl(1 + s R_2 C_2\bigr) = \frac{V_{\mathrm{out}}}{K}\bigl(1 + s R_2 C_2\bigr)$.
2. **Node $V_x$:** $\frac{V_x - V_{\mathrm{in}}}{R_1} + \frac{V_x - V_+}{R_2} + s C_1\bigl(V_x - V_{\mathrm{out}}\bigr) = 0$.

Substitute $V_+ = V_{\mathrm{out}}/K$ and $V_x = \frac{V_{\mathrm{out}}}{K}(1 + s R_2 C_2)$ into the $V_x$ equation, noting $V_x - V_+ = s R_2 C_2 V_{\mathrm{out}}/K$ and $V_x - V_{\mathrm{out}} = \frac{V_{\mathrm{out}}}{K}(1 - K + s R_2 C_2)$:

$$\frac{V_{\mathrm{in}}}{R_1} = \frac{V_{\mathrm{out}}}{K}\left[\frac{1 + s R_2 C_2}{R_1} + s C_2 + s C_1(1 - K + s R_2 C_2)\right].$$

Multiplying through by $R_1$ and dividing by $R_1 R_2 C_1 C_2$ yields the exact **Sallen-Key transfer function**:

$$H(s) = \frac{V_{\mathrm{out}}(s)}{V_{\mathrm{in}}(s)} = \frac{K\,\omega_0^2}{s^2 + \left(\frac{1}{R_1 C_1} + \frac{1}{R_2 C_1} + \frac{1 - K}{R_2 C_2}\right)s + \omega_0^2}, \qquad \omega_0 = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}.$$

Two classical design specializations emerge immediately:
- **Equal-component design ($R_1 = R_2 = R$, $C_1 = C_2 = C$):** $\omega_0 = 1/(RC)$ and the damping coefficient collapses to $(3 - K)\omega_0$, giving
  $$Q_{\mathrm{SK}} = \frac{1}{3 - K}, \qquad \zeta_{\mathrm{SK}} = \frac{3 - K}{2}, \qquad K = 3 - \frac{1}{Q_{\mathrm{SK}}}.$$
  Observe the positive-feedback stability threshold: as $K \to 3^-$, $Q_{\mathrm{SK}} \to \infty$ and the poles cross the $j\omega$ axis into the RHP ($K \ge 3$ turns the filter into a Wien-like oscillator!).
- **Unity-gain follower design ($K = 1$, $R_1 = R_2 = R$):** The $(1 - K)$ term vanishes completely, leaving $Q_{\mathrm{unity}} = \frac{1}{2}\sqrt{C_1 / C_2}$—unconditionally stable for all positive $(R, C_1, C_2)$ at the cost of a large capacitor spread $C_1/C_2 = 4 Q^2$.

### 2.2 $n$-th Order Butterworth Maximally-Flat Pole Pairing ($Q_k$)

An $n$-th order **Butterworth low-pass filter** enforces maximal flatness at DC (its first $2n - 1$ derivatives of $|H(j\omega)|^2$ vanish at $\omega = 0$):

$$|H(j\omega)|^2 = \frac{K^2}{1 + (\omega / \omega_c)^{2n}}, \qquad |H(j\omega_c)| = \frac{K}{\sqrt{2}} \quad (-3.01\text{ dB}).$$

To synthesize the causal stable $H(s)$, analytically continue $\omega = s / j$ into $H(s)H(-s) = \frac{K^2}{1 + (-s^2/\omega_c^2)^n}$, whose $2n$ poles satisfy $(-1)^n (s/\omega_c)^{2n} = -1 = e^{j\pi(2k - 1)}$:

$$s_k = \omega_c\,\exp\!\left(j\frac{\pi(2k + n - 1)}{2n}\right), \qquad k = 1, 2, \dots, n \quad (\text{LHP roots only}).$$

All $n$ causal poles lie symmetrically spaced by angle $\pi/n$ around the left semicircle of radius $\omega_c$. Measuring the angle $\theta_k = \frac{(2k - 1)\pi}{2n}$ of each conjugate pole pair from the negative real axis, $(s - s_k)(s - s_k^*) = s^2 + (2\omega_c \cos\theta_k)s + \omega_c^2$, proving the exact **Butterworth biquad quality-factor formula**:

$$Q_k = \frac{1}{2\cos\theta_k} = \frac{1}{2\cos\!\left(\frac{(2k - 1)\pi}{2n}\right)}, \qquad k = 1, \dots, \lfloor n/2 \rfloor$$

(plus one real pole $s = -\omega_c$ when $n$ is odd). Thus $n = 2$ uses a single biquad with $Q_1 = \frac{1}{2\cos(\pi/4)} = 0.7071$ ($K = 1.5858$); $n = 3$ pairs a real pole with $Q_1 = \frac{1}{2\cos(\pi/3)} = 1.000$ ($K = 2.000$); and $n = 4$ cascades two biquads with $Q_1 = \frac{1}{2\cos(\pi/8)} = 0.5412$ ($K_1 = 1.1522$) and $Q_2 = \frac{1}{2\cos(3\pi/8)} = 1.3066$ ($K_2 = 2.2346$).

### 2.3 Component Sensitivity ($S_K^Q$) vs. Finite Op-Amp GBW $Q$-Enhancement Distortion

Define the normalized Bode **sensitivity** of parameter $y$ to element $x$ as $S_x^y \triangleq \frac{x}{y}\frac{\partial y}{\partial x} \approx \frac{\Delta y / y}{\Delta x / x}$. For equal-component Sallen-Key ($Q = (3 - K)^{-1}$, $\omega_0 = 1/(RC)$):

$$S_R^{\omega_0} = S_C^{\omega_0} = -\frac{1}{2}, \qquad S_K^{\omega_0} = 0, \qquad S_K^Q = \frac{K}{Q}\frac{dQ}{dK} = \frac{K}{(3 - K)} = K Q = 3 Q - 1.$$

Crucially, gain drift $\Delta K / K$ (from feedback resistor tolerance $R_f / R_a$) leaves $\omega_0$ **strictly invariant** ($S_K^{\omega_0} = 0$) while magnifying $Q$ error by $3Q - 1$ (at $Q = 10$, $S_K^Q = 29$, so a $+1\%$ drift in $K$ inflates $Q$ by $+29\%$!).

Now contrast resistor-tolerance sensitivity with a **finite op-amp gain-bandwidth product** ($\mathrm{GBW} = \omega_t / (2\pi)$). Modeling the op-amp open-loop gain by a dominant integrator pole $A(s) = \omega_t / s$ replaces the constant gain $K$ with the frequency-dependent closed-loop gain $K_{\mathrm{eff}}(s) = \frac{A(s)}{1 + A(s)/K} = \frac{K}{1 + K s / \omega_t}$. Setting normalized frequency $u = s/\omega_0$ and dimensionless small parameter $\varepsilon \triangleq K \omega_0 / \omega_t \ll 1$, substituting $K_{\mathrm{eff}}(u) = K/(1 + \varepsilon u)$ into the equal-component characteristic equation $u^2 + \bigl(3 - K_{\mathrm{eff}}(u)\bigr)u + 1 = 0$ and clearing $(1 + \varepsilon u)$ yields the **exact third-order characteristic polynomial**:

$$\varepsilon u^3 + (1 + 3\varepsilon)u^2 + (3 - K + \varepsilon)u + 1 = 0.$$

Perturb the nominal complex pole $u = u_0 + \delta u$, where $u_0^2 + \frac{1}{Q}u_0 + 1 = 0$ (which implies the exact algebraic reduction $u_0^3 + 3u_0^2 + u_0 = \bigl(3 - \frac{1}{Q}\bigr)u_0^2 = K u_0^2$!). Keeping first-order terms in $\varepsilon$ gives

$$\left(2 u_0 + \frac{1}{Q}\right)\delta u + \varepsilon K u_0^2 = 0 \implies \delta u = -\frac{\varepsilon K u_0^2}{j 2\sqrt{1 - \frac{1}{4Q^2}}}.$$

Evaluating the radial shift $\Delta\omega_0 / \omega_0 = \operatorname{Re}\{u_0^*\,\delta u\}$ and real-part damping shift $\Delta\sigma / \sigma = -\operatorname{Re}\{\delta u\} / \bigl(\frac{1}{2Q}\bigr)$ proves the exact first-order **finite-GBW distortion laws**:

$$\frac{\Delta\omega_0}{\omega_0} \approx -\frac{K^2}{2}\frac{\omega_0}{\omega_t} < 0, \qquad \frac{\Delta Q}{Q} \approx +\frac{K^2}{2}\frac{\omega_0}{\omega_t} > 0 \qquad (\text{equal-component Sallen-Key}),$$

and for the unity-gain Sallen-Key ($K = 1, C_1/C_2 = 4Q^2$), the identical perturbation with $2Q\varepsilon u_0^2$ yields $\frac{\Delta\omega_0}{\omega_0} \approx -Q\frac{\omega_0}{\omega_t}$ and $\frac{\Delta Q}{Q} \approx +Q\frac{\omega_0}{\omega_t}$. Notice the decisive diagnostic signature separating the two physical error mechanisms: **resistor gain tolerance shifts $Q$ and DC gain $K$ at fixed $\omega_0$, whereas finite op-amp GBW preserves DC gain $K$ while simultaneously depressing $\omega_0$ downward and boosting $Q$ upward ($Q$-enhancement)!**

## 3. Quantitative Scaling & Regime Comparison Table

| Filter Topology / Section | Pole $Q$ Realizability | Sensitivity $S_K^Q$ | Finite-GBW First-Order Shifts | Roll-Off & Practical Design Niche |
| --- | --- | --- | --- | --- |
| Passive $RC$ cascade ($n$ stages) | $Q \le 0.50$ (real poles only) | N/A (passive) | None (no op-amp) | $-20n\text{ dB/dec}$; soft knee, heavy interstage loading |
| Passive doubly-terminated $LC$ ladder | Arbitrary $Q$ (limited by coil $Q_u$) | Low ($\sim 0.5$ in passband) | None (no op-amp) | Best RF/power filter; inductors bulky below $\sim 50\text{ kHz}$ |
| Equal-component Sallen-Key ($K = 3 - 1/Q$) | $0.5 < Q \lesssim 3$ practically | $K Q = 3Q - 1$ (severe at high $Q$) | $\Delta\omega_0/\omega_0 \approx -\frac{K^2}{2}\frac{\omega_0}{\omega_t}$, $\Delta Q/Q > 0$ | Compact 1-op-amp Butterworth/Bessel stages ($K < 3$) |
| Unity-gain Sallen-Key ($K = 1$, $C_1 = 4Q^2 C_2$) | $0.5 < Q \lesssim 5$ | $0$ (unity follower) | $\Delta\omega_0/\omega_0 \approx -Q\frac{\omega_0}{\omega_t}$, $\Delta Q/Q \approx +Q\frac{\omega_0}{\omega_t}$ | Unconditionally stable; large capacitor spread at high $Q$ |
| 4th-order Butterworth cascade ($2$ biquads) | $Q_1 = 0.541$, $Q_2 = 1.307$ | $S_{K_2}^{Q_2} = 2.92$ (equal-comp.) | Requires $\omega_t / \omega_0 \gtrsim 50 Q_2$ | $-80\text{ dB/dec}$ stopband; order lower-$Q$ stage first to prevent clipping |

## 4. Worked Example: Second-Order Sallen-Key Butterworth Filter

Design and evaluate an equal-component Sallen-Key low-pass filter using $R_1 = R_2 = 10.0\text{ k}\Omega$, $C_1 = C_2 = 15.915\text{ nF}$, and non-inverting gain $K = 1.586$.

1. **Corner frequency and quality factor:**
   $$f_0 = \frac{1}{2\pi (10.0 \times 10^3)(15.915 \times 10^{-9})} = 1000.0\text{ Hz}, \qquad Q = \frac{1}{3 - 1.586} = 0.7072.$$
2. **Stopband attenuation at $f = 3 f_0 = 3000\text{ Hz}$:** With normalized frequency $u = f/f_0 = 3.00$:
   $$|H(j3f_0)| = \frac{1.586}{\sqrt{(1 - 9.00)^2 + (3.00/0.7072)^2}} = \frac{1.586}{\sqrt{64.00 + 18.00}} = \frac{1.586}{\sqrt{82.00}} = 0.17515,$$
   which equals $-19.14\text{ dB}$ relative to passband gain $K = 1.586$ (matching exact Butterworth $-10\log_{10}(1 + 3^4) = -19.14\text{ dB}$).
3. **Sensitivity and GBW margin check:** Gain sensitivity is $S_K^Q = 1.586 \times 0.7072 = 1.122$ (benign for $Q = 0.707$). Using an op-amp with $f_t = 1.00\text{ MHz}$ ($f_t/f_0 = 1000$), the finite-GBW shifts are only $\Delta f_0/f_0 \approx -\frac{1.586^2}{2 \times 1000} = -0.126\%$ and $\Delta Q/Q \approx +0.126\%$, confirming ideal-op-amp validity at $1\text{ kHz}$.

## 5. Model Breakdown & Bench Confounders

1. **Stopband Feedthrough via Finite Op-Amp Output Impedance ($Z_o$):** At high frequencies ($f \gg f_0$), the op-amp's closed-loop output impedance rises inductively as $Z_o(j\omega) \approx R_o(1 + j K \omega / \omega_t)$. High-frequency input signals leak directly through $R_1$ and feedback capacitor $C_1$ across $Z_o$ to the output, causing Sallen-Key stopband attenuation to *turn back upward* instead of falling at $-40\text{ dB/dec}$.
2. **Slew-Rate Limiting and Dynamic-Range Clipping:** Large-amplitude high-frequency inputs exceed the op-amp's maximum output slew rate ($SR = |dv_{\mathrm{out}}/dt|_{\max}$), turning sinusoidal outputs into triangle waves; in multi-stage cascades, placing the high-$Q$ biquad *first* amplifies near-cutoff tones by $Q$ and clips before the low-$Q$ stage can attenuate them.
3. **Capacitor Dielectric Nonlinearity (X7R / Y5V Ceramics vs. C0G/NP0):** High-permittivity ceramic capacitors change capacitance by $10\%\text{–}50\%$ with applied DC/AC voltage and temperature, warping filter cutoff and introducing harmonic distortion; precision active filters require C0G/NP0 ceramic or polypropylene film capacitors.
4. **Source Impedance Adding Directly to $R_1$:** Driving a Sallen-Key input from a non-negligible source resistance $R_{\mathrm{src}}$ replaces $R_1$ by $R_1 + R_{\mathrm{src}}$, simultaneously lowering $\omega_0$ and altering $Q$ unless buffered beforehand.

All filter prototypes and active biquad models in this module are original synthetic teaching examples carrying no EMC compliance, PCB manufacturing qualification, or clinical biomedical instrumentation (IEC 60601 / FDA) claims.
