# Series and Parallel Resonance, Quality Factor $Q$, and Bandwidth Scaling

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Resonant Frequency, Energy-Based Quality Factor $Q$, and Topology Duality

In a second-order $RLC$ network, **resonance** occurs at the angular frequency $\omega_0$ where driving-point reactance or susceptance vanishes ($\operatorname{Im}\{\mathbf{Z}(j\omega_0)\} = 0$), rendering the port purely resistive (unity power factor) with equal time-averaged magnetic energy in $L$ and electric energy in $C$:

$$\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}.$$

From fundamental energetics, the **quality factor** $Q$ is defined universally as $2\pi$ times the ratio of peak energy stored in the resonant tank to energy dissipated per sinusoidal cycle at resonance:

$$Q \triangleq 2\pi\,\frac{W_{\mathrm{stored,peak}}}{W_{\mathrm{diss/cycle}}} = \omega_0\,\frac{W_{\mathrm{stored,peak}}}{P_{\mathrm{avg}}}.$$

Evaluating this ratio for canonical series and parallel topologies yields exact dual expressions:
- **Series $RLC$ ($R, L, C$ in series, driven by $V_s$):** Peak stored magnetic energy is $W_{\mathrm{peak}} = \frac{1}{2}L I_m^2$ while average dissipation is $P_{\mathrm{avg}} = \frac{1}{2}I_m^2 R$, giving
  $$Q_s = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}.$$
  At $\omega = \omega_0$, impedance drops to its global minimum $\mathbf{Z}(j\omega_0) = R$, current peaks at $I_{\max} = V_s/R$, and reactive branch voltages magnify by $Q_s$: $|\mathbf{V}_L(\omega_0)| = |\mathbf{V}_C(\omega_0)| = Q_s V_s$.
- **Parallel $RLC$ ($R_p, L, C$ in parallel, driven by $I_s$):** Peak stored electric energy is $W_{\mathrm{peak}} = \frac{1}{2}C V_m^2$ while $P_{\mathrm{avg}} = \frac{1}{2}V_m^2 / R_p$, giving
  $$Q_p = \omega_0 R_p C = \frac{R_p}{\omega_0 L} = R_p\sqrt{\frac{C}{L}}.$$
  At $\omega = \omega_0$, impedance peaks at $\mathbf{Z}(j\omega_0) = R_p$ and circulating reactive branch currents magnify by $Q_p$: $|\mathbf{I}_L(\omega_0)| = |\mathbf{I}_C(\omega_0)| = Q_p I_s$.

Notice the universal link to transient damping from Module 06: in both topologies, $Q = \frac{\omega_0}{2\alpha} = \frac{1}{2\zeta}$.

## 2. First-Principles Derivation: Exact Bandwidth Proof, Geometric Symmetry, and Loaded vs. Unloaded Tank $Q_L$

### 2.1 Exact Half-Power Bandwidth ($BW = \omega_0 / Q$) and Geometric-Mean Symmetry ($\omega_0 = \sqrt{\omega_1 \omega_2}$)

Consider a series $RLC$ circuit with driving-point impedance $\mathbf{Z}(j\omega) = R + j\!\left(\omega L - \frac{1}{\omega C}\right)$. At resonance, average power delivered by a fixed-amplitude source $V_s$ is $P_{\max} = V_{s,\mathrm{rms}}^2 / R$. The **half-power ($-3.01\text{ dB}$) frequencies** $\omega_1 < \omega_0 < \omega_2$ are defined where average power falls to exactly $\frac{1}{2}P_{\max}$, which requires $|\mathbf{I}(j\omega)| = I_{\max}/\sqrt{2} \iff |\mathbf{Z}(j\omega)| = \sqrt{2}\,R$:

$$R^2 + \left(\omega L - \frac{1}{\omega C}\right)^2 = 2 R^2 \iff \omega L - \frac{1}{\omega C} = \pm R.$$

Taking the negative sign for $\omega_1 < \omega_0$ (capacitive side, phase $-45^\circ$) and the positive sign for $\omega_2 > \omega_0$ (inductive side, phase $+45^\circ$), multiply each equation by $\omega / L$ and substitute $\omega_0^2 = 1/(LC)$:

$$\omega_1^2 + \frac{R}{L}\omega_1 - \omega_0^2 = 0, \qquad \omega_2^2 - \frac{R}{L}\omega_2 - \omega_0^2 = 0.$$

Selecting the unique positive root of each quadratic proves the exact half-power frequencies for **all** $Q_s > 0$ (with zero high-$Q$ approximation!):

$$\omega_1 = -\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2} = \omega_0\!\left(\sqrt{1 + \frac{1}{4Q_s^2}} - \frac{1}{2Q_s}\right),$$

$$\omega_2 = +\frac{R}{2L} + \sqrt{\left(\frac{R}{2L}\right)^2 + \omega_0^2} = \omega_0\!\left(\sqrt{1 + \frac{1}{4Q_s^2}} + \frac{1}{2Q_s}\right).$$

Subtracting and multiplying $\omega_1$ and $\omega_2$ immediately prove two exact universal identities:
1. **Exact Bandwidth:** The radical cancels identically, leaving
   $$BW \triangleq \omega_2 - \omega_1 = \frac{R}{L} = \frac{\omega_0}{Q_s} \qquad \left(B_{\mathrm{Hz}} = \frac{f_0}{Q_s}\right).$$
2. **Exact Geometric-Mean Symmetry:** Expanding the difference of squares gives
   $$\omega_1 \omega_2 = \omega_0^2\!\left[\left(1 + \frac{1}{4Q_s^2}\right) - \frac{1}{4Q_s^2}\right] = \omega_0^2 \implies \omega_0 = \sqrt{\omega_1 \omega_2}.$$

Repeating the dual derivation on a parallel $RLC$ tank ($|\mathbf{Y}(j\omega)| = \sqrt{2}/R_p \iff \omega C - \frac{1}{\omega L} = \pm\frac{1}{R_p}$) yields the exact dual equations with $\frac{R}{L}$ replaced by $\frac{1}{R_p C} = \frac{\omega_0}{Q_p}$, confirming $BW = \frac{1}{R_p C} = \frac{\omega_0}{Q_p}$ and $\omega_0 = \sqrt{\omega_1 \omega_2}$ identically! Only when $Q \gg 10$ does the arithmetic midpoint $\frac{1}{2}(\omega_1 + \omega_2) = \omega_0\sqrt{1 + 1/(4Q^2)}$ approach $\omega_0$ (differing by $\frac{1}{8Q^2}$, or $1.24\%$ at $Q = 3$ and $0.125\%$ at $Q = 10$).

### 2.2 Off-Resonance Peak Frequencies of Reactive Branch Voltages

While series current $|\mathbf{I}(j\omega)|$ and resistor voltage $|\mathbf{V}_R(j\omega)|$ peak strictly at $\omega = \omega_0$, the capacitor voltage transfer ratio $H_C(j\omega) = \mathbf{V}_C/\mathbf{V}_s = \frac{1}{(1 - u^2) + j u/Q_s}$ ($u = \omega/\omega_0$) is a second-order low-pass response with $\zeta = 1/(2Q_s)$. Applying Module 09's exact peak derivation shows that $|\mathbf{V}_C|$ actually achieves its global maximum slightly **below** $\omega_0$, whereas $|\mathbf{V}_L| = u^2 |\mathbf{V}_C|$ peaks symmetrically **above** $\omega_0$ (for $Q_s > 1/\sqrt{2}$):

$$\omega_{p,C} = \omega_0\sqrt{1 - \frac{1}{2Q_s^2}}, \qquad \omega_{p,L} = \frac{\omega_0}{\sqrt{1 - \frac{1}{2Q_s^2}}}, \qquad V_{C,\max} = V_{L,\max} = \frac{Q_s V_s}{\sqrt{1 - \frac{1}{4Q_s^2}}}.$$

Notice that $\omega_{p,C}\,\omega_{p,L} = \omega_0^2$ preserves geometric symmetry, and for $Q_s \ge 5$, $V_{C,\max}$ exceeds $Q_s V_s$ by less than $0.5\%$.

### 2.3 Series-to-Parallel Coil Transformation and Loaded vs. Unloaded Tank $Q_L$

Physical inductors carry winding series resistance $R_s$ inside the coil branch $\mathbf{Z}_{\mathrm{coil}} = R_s + j\omega L$, placed in parallel with a low-loss capacitor $C$ and an external load/source resistance $R_{\mathrm{ext}}$. To analyze the practical parallel tank exactly, rationalize the coil branch admittance:

$$\mathbf{Y}_{\mathrm{coil}}(j\omega) = \frac{1}{R_s + j\omega L} = \frac{R_s - j\omega L}{R_s^2 + (\omega L)^2} = \frac{R_s}{R_s^2 + (\omega L)^2} + \frac{1}{j\omega L\!\left(1 + \frac{R_s^2}{\omega^2 L^2}\right)} \triangleq \frac{1}{R_p(\omega)} + \frac{1}{j\omega L_p(\omega)}.$$

Defining the intrinsic **unloaded coil quality factor** $Q_{\mathrm{coil}} \triangleq \frac{\omega L}{R_s}$ proves the exact narrowband series-to-parallel transformation identities:

$$R_p = R_s\!\left(1 + Q_{\mathrm{coil}}^2\right), \qquad L_p = L\!\left(1 + \frac{1}{Q_{\mathrm{coil}}^2}\right).$$

Now solve for the exact **practical tank resonant frequency** $\omega_{0,\mathrm{tank}}$ where total tank susceptance $\omega C - \frac{1}{\omega L_p(\omega)} = 0$:

$$\omega C = \frac{\omega L}{R_s^2 + \omega^2 L^2} \implies R_s^2 + \omega_{0,\mathrm{tank}}^2 L^2 = \frac{L}{C} \implies \omega_{0,\mathrm{tank}} = \omega_0\sqrt{1 - \frac{R_s^2 C}{L}} = \omega_0\sqrt{1 - \frac{1}{Q_0^2}},$$

where $Q_0 = \frac{1}{R_s}\sqrt{L/C}$. Thus finite coil resistance pulls tank resonance downward—and if $R_s \ge \sqrt{L/C}$ ($Q_0 \le 1$), **the practical parallel tank has no real resonant frequency at all**! When $Q_{\mathrm{coil}} \ge 10$, $\omega_{0,\mathrm{tank}}$ matches $\omega_0$ within $0.5\%$, $L_p \approx L$ within $1\%$, and $R_p \approx Q_{\mathrm{coil}}^2 R_s$.

Finally, shunt the practical tank (unloaded quality factor $Q_u \approx Q_{\mathrm{coil}} = R_p / (\omega_0 L)$) with an external load/source resistance $R_{\mathrm{ext}}$. Because parallel conductances add directly, $R_{\mathrm{tot}} = R_p \parallel R_{\mathrm{ext}} = \frac{R_p R_{\mathrm{ext}}}{R_p + R_{\mathrm{ext}}}$, proving the **reciprocal loaded-$Q$ addition law**:

$$Q_L = \frac{R_{\mathrm{tot}}}{\omega_0 L} \implies \frac{1}{Q_L} = \frac{1}{Q_u} + \frac{1}{Q_{\mathrm{ext}}}, \qquad Q_{\mathrm{ext}} \triangleq \frac{R_{\mathrm{ext}}}{\omega_0 L}, \qquad B_{L,\mathrm{Hz}} = \frac{f_0}{Q_L} = \frac{1}{2\pi R_{\mathrm{tot}} C}.$$

Consequently, attaching an external load always **lowers** $Q_L < Q_u$ and **widens** the $-3\text{ dB}$ bandwidth linearly with $1/R_{\mathrm{ext}}$. Measuring $1/Q_L$ across two known shunt test resistances $R_{\mathrm{ext}}$ separates internal coil loss ($1/Q_u$, the $1/R_{\mathrm{ext}} \to 0$ intercept) cleanly from external circuit loading!

## 3. Quantitative Scaling & Regime Comparison Table

| Resonant Regime | Quality Factor $Q$ | Exact Bandwidth $BW / \omega_0$ | Half-Power Ratio $\omega_2 / \omega_1$ | Midpoint Error $\frac{\omega_1+\omega_2}{2\omega_0} - 1$ | Reactive Voltage/Current Magnification |
| --- | --- | --- | --- | --- | --- |
| Broadband / low-$Q$ | $Q = 1.00$ | $1.000$ ($100\%$) | $2.618$ (asymmetric) | $+11.8\%$ | $1.00\times$ at $\omega_0$ ($1.15\times$ peak at $0.707\omega_0$) |
| Moderate selectivity | $Q = 5.00$ | $0.200$ ($20\%$) | $1.221$ | $+0.50\%$ | $5.00\times$ source voltage/current |
| High-$Q$ IF / RF bandpass | $Q = 50.0$ | $0.0200$ ($2.0\%$) | $1.0202$ | $+0.0050\%$ | $50.0\times$ (insulation stress risk in series!) |
| Very high-$Q$ air/litz tank | $Q = 250$ | $0.00400$ ($0.40\%$) | $1.0040$ | $+2 \times 10^{-6}$ | $250\times$; tank bandwidth ultra-sensitive to $R_{\mathrm{ext}}$ |

## 4. Worked Example: High-$Q$ Parallel Tank with Series Coil Loss

Consider a synthetic tank circuit with capacitor $C = 100\text{ pF}$ in parallel with a practical inductor of $L = 25.0\ \mu\text{H}$ and series winding resistance $R_s = 2.00\ \Omega$.

1. **Resonant frequency and unloaded coil $Q$:** With $Q_0 = \frac{1}{2.00}\sqrt{25.0 \times 10^{-6} / (100 \times 10^{-12})} = 250.0 \gg 10$, the resonant shift $\sqrt{1 - 250^{-2}}$ is under $0.001\%$, so
   $$\omega_0 = \frac{1}{\sqrt{25.0 \times 10^{-6} \times 100 \times 10^{-12}}} = 2.000 \times 10^7\text{ rad/s}, \qquad f_0 = \frac{\omega_0}{2\pi} = 3.1831\text{ MHz}.$$
   Coil quality factor at $\omega_0$ is $Q_{\mathrm{coil}} = \frac{2.000 \times 10^7 \times 25.0 \times 10^{-6}}{2.00} = 250.0$.
2. **Equivalent parallel resistance and unloaded bandwidth:** Converting series loss gives
   $$R_p = R_s\!\left(1 + Q_{\mathrm{coil}}^2\right) = 2.00\,(1 + 62{,}500) = 125.002\text{ k}\Omega.$$
   With no external load ($R_{\mathrm{ext}} \to \infty$), the unloaded $-3\text{ dB}$ bandwidth is $B_{u,\mathrm{Hz}} = \frac{f_0}{Q_u} = \frac{3.1831\text{ MHz}}{250.0} = 12.73\text{ kHz}$.
3. **Loaded $Q$ impact:** Connecting an external $50.0\text{ k}\Omega$ amplifier input impedance across this tank drops net resistance to $R_{\mathrm{tot}} = 125.002 \parallel 50.0 = 35.71\text{ k}\Omega$, cutting $Q_L$ from $250.0$ down to $71.43$ and widening the bandwidth $3.5\times$ to $44.56\text{ kHz}$!

## 5. Model Breakdown & Bench Confounders

1. **Skin Effect and Core Loss Increasing $R_s(\omega)$:** Above tens of kilohertz, high-frequency current crowds onto conductor surfaces (skin depth $\delta_s \propto 1/\sqrt{f}$), making AC winding resistance $R_s(f)$ much larger than DC ohmmeter resistance and depressing measured $Q_u$ well below DC-based predictions (as seen in virtual-lab record `CK04`).
2. **Inductor Self-Resonant Frequency (SRF) and Stray Capacitance:** Distributed inter-turn winding capacitance $C_w$ resonates with $L$ on its own at $f_{\mathrm{SRF}} = 1/(2\pi\sqrt{L C_w})$; near or above $f_{\mathrm{SRF}}$, the inductor behaves capacitively and shifts tank resonance unpredictably.
3. **Source and Probe Loading Confounding Unloaded $Q_u$:** Measuring a high-$Q$ parallel tank directly with a $50\ \Omega$ network analyzer or $10\text{ pF}$ oscilloscope probe collapses $Q_L$ and detunes $f_0$; high-impedance weak coupling (small series coupling capacitors or inductive tap links) is needed to extract true $Q_u$.
4. **High-Voltage Dielectric Breakdown in High-$Q$ Series Resonance:** Because $|\mathbf{V}_C(\omega_0)| = Q_s V_s$, even a modest $10\text{ V}_{\mathrm{rms}}$ bench drive across a $Q_s = 100$ series circuit generates $1000\text{ V}_{\mathrm{rms}}$ across $C$ and $L$, exceeding component voltage ratings and driving dielectric nonlinearities.

All resonant tanks, $Q$-factors, and bandwidth calculations in this module are original synthetic teaching models carrying no RF regulatory emission, utility-ferroresonance protection, or clinical hardware safety claims.
