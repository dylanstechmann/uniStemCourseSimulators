# High-Frequency Winding Loss: Skin Depth, Dowell Proximity Effect, Litz Wire & Leakage Snubbing

## Learning aims

Sizing a ferrite core cleanly below $B_{\mathrm{sat}}$ with comfortable Steinmetz core loss is only half of high-frequency magnetics engineering. Beginners frequently wind a $100\text{–}400\ \mathrm{kHz}$ transformer or flyback coupled inductor with thick solid copper magnet wire sized generously for low DC resistance $R_{\mathrm{dc}}$, only to watch the copper windings overheat wildly on the bench—sometimes dissipating **three to ten times** the predicted DC $I^2 R_{\mathrm{dc}}$ power! The culprit is eddy-current redistribution inside the copper itself: **skin effect** crowds high-frequency current toward the surface of each conductor, while **proximity effect**—driven by alternating magnetic fields from *all* adjacent winding layers—forces intense opposing circulating currents through inner layers and multiplies AC resistance dramatically as layer count $m$ rises.

Simultaneously, the very magnetic field energy trapped inside the copper winding window and interwinding insulation constitutes **leakage inductance** $L_{\mathrm{lk}}$, which stores uncoupled energy $\frac{1}{2} L_{\mathrm{lk}} I_{\mathrm{pk}}^2$ every cycle and must be safely clamped by an RCD snubber or active clamp in flyback converters. This module derives copper skin depth $\delta(f, T)$, Dowell's one-dimensional multi-layer proximity resistance factor $F_R$, Litz wire strand sizing and DC fill-factor trade-offs, primary–secondary interleaving reductions in both proximity loss and leakage inductance, and exact flyback RCD clamp power dissipation.

## Skin effect, proximity effect, and winding-window MMF geometry

At DC, current distributes uniformly across a copper wire's cross-sectional area $A_{\mathrm{cu}}$, yielding baseline resistance $R_{\mathrm{dc}} = \rho_{\mathrm{Cu}} l_w / A_{\mathrm{cu}}$. Remember first that annealed copper resistivity climbs substantially with temperature ($\alpha_{\mathrm{Cu}} = 0.00393\ \mathrm{K}^{-1}$): from $\rho_{\mathrm{Cu}}(20\ ^\circ\mathrm{C}) = 1.724 \times 10^{-8}\ \Omega\cdot\mathrm{m}$ up to $\rho_{\mathrm{Cu}}(100\ ^\circ\mathrm{C}) = 2.26 \times 10^{-8}\ \Omega\cdot\mathrm{m}$ ($+31\%$ higher!). High-temperature winding designs must ALWAYS evaluate both DC and AC losses at hot operating copper resistivity rather than room temperature.

When an alternating current at frequency $f$ flows inside a conductor, its own time-varying magnetic field induces opposing eddy currents inside the wire core by Faraday's and Lenz's laws, expelling current exponentially toward the outer perimeter over a characteristic length scale called the **electromagnetic skin depth** $\delta$. Worse still, in a multi-layer bobbin winding containing $m$ stacked layers, layer $k$ sits immersed inside the cumulative transverse magnetic field $H_k$ produced by layers $1, 2, \dots, k - 1$ beneath it! By Ampère's law across a winding window of breadth $b_w$, the transverse magnetic field intensity steps upward across every layer carrying current $I$ and turns per layer $N_l$:

$$
H_k = \frac{k\,N_l\,I}{b_w}.
$$

Because eddy-current power dissipation inside a thin copper foil or wire layer scales with the square of the external transverse field ($P_{\mathrm{prox},k} \propto H_k^2 \propto k^2$), outer layers sitting near the peak-MMF interface between primary and secondary windings experience **far heavier** heating than the innermost layer! Summing $k^2$ across $m$ layers grows roughly as $m^3$, which—divided by the $m$-layer DC resistance—makes the **AC-to-DC resistance ratio $F_R = R_{\mathrm{ac}} / R_{\mathrm{dc}}$ scale quadratically with $m^2$**! That is why blindly adding thicker wire or extra layers in a high-frequency transformer can actually *increase* total copper loss!

## Derivation: skin depth, Dowell proximity factor, Litz sizing, and RCD clamp dissipation

### 1. Copper skin depth $\delta$

Solving the one-dimensional magnetic diffusion equation $\nabla^2 \mathbf{H} = (\mu_0 / \rho_{\mathrm{Cu}}) \partial \mathbf{H} / \partial t$ for sinusoidal excitation at angular frequency $\omega = 2\pi f$ gives exponential decay constant $1 / \delta$, defining skin depth:

$$
\delta = \sqrt{\frac{2\rho_{\mathrm{Cu}}}{\omega \mu_0}} = \sqrt{\frac{\rho_{\mathrm{Cu}}}{\pi \mu_0 f}},
$$

where $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{T\cdot m/A}$. Because $\delta \propto 1 / \sqrt{f}$, quadrupling switching frequency halves skin depth. At $100\ ^\circ\mathrm{C}$ ($\rho_{\mathrm{Cu}} = 2.26 \times 10^{-8}\ \Omega\cdot\mathrm{m}$), copper skin depth shrinks to $\delta = 0.2393\ \mathrm{mm}$ at $100\ \mathrm{kHz}$ and $0.1196\ \mathrm{mm}$ at $400\ \mathrm{kHz}$—thinner than standard $24\ \mathrm{AWG}$ wire!

### 2. Dowell's multi-layer AC resistance factor $F_R$

Dowell solved the exact 1D eddy-current boundary-value problem for a winding section of $m$ identical copper foil layers (or round-wire equivalent layers of effective thickness $h$ and porosity factor $\eta_p$) with normalized layer thickness $\Delta = h / \delta$:

$$
F_R \equiv \frac{R_{\mathrm{ac}}}{R_{\mathrm{dc}}} = \Delta\left[\frac{\sinh(2\Delta) + \sin(2\Delta)}{\cosh(2\Delta) - \cos(2\Delta)} + \frac{2(m^2 - 1)}{3}\,\frac{\sinh(\Delta) - \sin(\Delta)}{\cosh(\Delta) + \cos(\Delta)}\right].
$$

Look at the two distinct physical terms inside the brackets: the first term is pure **skin effect** (independent of $m$), while the second term—multiplied by $2(m^2 - 1) / 3$—is **multi-layer proximity effect**! Expanding the hyperbolic and trigonometric functions in Taylor series for thin conductors ($\Delta = h / \delta \lesssim 1$, the regime where sensible high-frequency designs actually operate) produces an extraordinarily insightful closed-form approximation:

$$
F_R \approx 1 + \frac{5 m^2 - 1}{45}\,\Delta^4 \qquad (\Delta \le 1).
$$

Study those two exponents—**$m^2$** and **$\Delta^4$**! Notice two dramatic levers for slashing AC winding loss:
- **Halving conductor thickness $\Delta$** slashes the proximity-excess term $(F_R - 1)$ by **$2^4 = 16\times$**! This motivates **Litz wire**, woven from $N_s$ individually enamel-insulated fine copper strands of diameter $d_s < \delta$ transposed periodically so every strand spends equal length at the inside and outside of the bundle (preventing inter-strand circulating currents). To match required total bare copper area $A_{\mathrm{cu}}$, the needed strand count is:
  $$
  N_s = \frac{A_{\mathrm{cu}}}{\pi d_s^2 / 4} = \frac{4 A_{\mathrm{cu}}}{\pi d_s^2}.
  $$
  Watch the DC trade-off, however: enamel coatings and twist voids lower bare copper fill factor $K_u$ compared with solid wire, increasing $R_{\mathrm{dc}}$! In a low-ripple DC output choke where $I_{\mathrm{dc}} \gg I_{\mathrm{ac,rms}}$, Litz wire can actually *worsen* total loss $I_{\mathrm{dc}}^2 R_{\mathrm{dc}} + I_{\mathrm{ac,rms}}^2 R_{\mathrm{ac}}$.
- **Interleaving primary and secondary windings (P–S–P sandwich):** Splitting the primary winding into two halves flanking the secondary cuts peak interlayer MMF $H_{\max}$ in half and halves effective section layer count $m \to m / 2$, cutting $(5 m^2 - 1)$ roughly **$4\times$** while simultaneously slashing stored leakage inductance $L_{\mathrm{lk}} \propto \int H^2\,dV$ by roughly **$4\times$**! (The engineering trade-off is higher primary-to-secondary interwinding capacitance $C_{ps}$, which increases common-mode EMI coupling unless a Faraday shield foil is inserted.)

### 3. Flyback RCD leakage-inductance clamp snubber dissipation

In a physical flyback converter with primary leakage inductance $L_{\mathrm{lk}}$, peak primary turn-off current $I_{\mathrm{pk}}$, reflected secondary voltage $n V_{\mathrm{out}}$, and clamp capacitor voltage $V_{\mathrm{clamp}} > n V_{\mathrm{out}}$ across the primary winding (so peak MOSFET drain voltage is $V_{\mathrm{in}} + V_{\mathrm{clamp}}$), what power must the clamp resistor $R_{\mathrm{clamp}}$ dissipate? A notorious rookie mistake writes $P_{\mathrm{clamp}} = \frac{1}{2} L_{\mathrm{lk}} I_{\mathrm{pk}}^2 f_{\mathrm{sw}}$—underpredicting real resistor heat by $2\times\text{–}4\times$!

Why? While leakage current $i_{\mathrm{lk}}(t)$ ramps linearly down from $I_{\mathrm{pk}}$ to $0$ over clamp reset interval $t_{\mathrm{reset}}$, the voltage opposing leakage current is NOT $V_{\mathrm{clamp}}$ alone, but the *difference* $(V_{\mathrm{clamp}} - n V_{\mathrm{out}})$ because the secondary winding is simultaneously active at $n V_{\mathrm{out}}$! Thus:

$$
t_{\mathrm{reset}} = \frac{L_{\mathrm{lk}}\,I_{\mathrm{pk}}}{V_{\mathrm{clamp}} - n V_{\mathrm{out}}}.
$$

During that entire reset interval, average current $I_{\mathrm{pk}} / 2$ flows directly into the clamp capacitor held at full voltage $V_{\mathrm{clamp}}$ (carrying energy sourced from BOTH $L_{\mathrm{lk}}$ AND the magnetizing/secondary coupling!). Multiplying $V_{\mathrm{clamp}} \cdot (I_{\mathrm{pk}} / 2) \cdot t_{\mathrm{reset}} \cdot f_{\mathrm{sw}}$ yields the exact steady-state RCD clamp dissipation:

$$
P_{\mathrm{clamp}} = \frac{1}{2}\,L_{\mathrm{lk}}\,I_{\mathrm{pk}}^2\,f_{\mathrm{sw}}\,\frac{V_{\mathrm{clamp}}}{V_{\mathrm{clamp}} - n V_{\mathrm{out}}}.
$$

Choosing $V_{\mathrm{clamp}}$ right near $n V_{\mathrm{out}}$ minimizes MOSFET drain voltage stress yet sends $V_{\mathrm{clamp}} / (V_{\mathrm{clamp}} - n V_{\mathrm{out}}) \to \infty$, burning massive power in the snubber! Practical designs set $V_{\mathrm{clamp}} \approx 1.5\text{–}2.0\,n V_{\mathrm{out}}$ while minimizing $L_{\mathrm{lk}}$ via winding interleaving.

## Fully worked example

Evaluate five high-frequency copper-loss and snubber calculations matching Module 5:

1. **Hot $100\ ^\circ\mathrm{C}$ copper skin depth ($\rho_{\mathrm{Cu}} = 2.26 \times 10^{-8}\ \Omega\cdot\mathrm{m}$):**
   At $f = 100.0\ \mathrm{kHz}$:
   $$
   \delta(100\ \mathrm{kHz}) = \sqrt{\frac{2.26 \times 10^{-8}}{\pi(4\pi \times 10^{-7})(100{,}000)}} = 2.393 \times 10^{-4}\ \mathrm{m} = 0.2393\ \mathrm{mm}.
   $$
   At $f = 400.0\ \mathrm{kHz}$, quadrupling frequency halves skin depth cleanly to $\delta(400\ \mathrm{kHz}) = 0.1196\ \mathrm{mm}$.

2. **Non-interleaved Dowell proximity resistance ($m = 6$ layers, $\Delta = 0.800$, $R_{\mathrm{dc}} = 0.0500\ \Omega$):**
   $$
   F_R(m = 6) = 1 + \frac{5(6)^2 - 1}{45}\,(0.800)^4 = 1 + \frac{179}{45}(0.4096) = 2.6293,
   $$
   $$
   R_{\mathrm{ac}} = 2.6293 \times 0.0500 = 0.1315\ \Omega.
   $$
   At $I_{\mathrm{ac,rms}} = 6.00\ \mathrm{A}$, this non-interleaved winding burns $36 \times 0.1315 = 4.733\ \mathrm{W}$ of AC copper heat!

3. **Interleaved winding MMF audit (splitting $m = 6 \to m = 3$ via P–S–P sandwich at $\Delta = 0.800$, $R_{\mathrm{dc}} = 0.0500\ \Omega$, $I_{\mathrm{ac}} = 6.00\ \mathrm{A}$):**
   $$
   F_R(m = 3) = 1 + \frac{5(3)^2 - 1}{45}\,(0.800)^4 = 1 + \frac{44}{45}(0.4096) = 1.4005,
   $$
   $$
   P_{\mathrm{ac,interleaved}} = (6.00)^2(0.0500)(1.4005) = 2.521\ \mathrm{W},
   $$
   slashing AC copper heating by **$46.7\%$** without changing a single gram of copper!

4. **Litz wire strand count ($A_{\mathrm{cu}} = 2.00\ \mathrm{mm}^2$, strand diameter $d_s = 0.100\ \mathrm{mm}$):**
   Each strand carries area $A_s = \pi (0.100)^2 / 4 = 0.007854\ \mathrm{mm}^2$, requiring:
   $$
   N_s = \frac{2.00}{0.007854} = 254.6 \approx 255\ \text{strands}.
   $$

5. **Flyback RCD clamp snubber dissipation ($L_{\mathrm{lk}} = 3.00\ \mu\mathrm{H}$, $I_{\mathrm{pk}} = 6.00\ \mathrm{A}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $n V_{\mathrm{out}} = 60.0\ \mathrm{V}$, $V_{\mathrm{clamp}} = 90.0\ \mathrm{V}$):**
   Raw stored leakage power is $\frac{1}{2}(3.00 \times 10^{-6})(36.0)(100{,}000) = 5.40\ \mathrm{W}$. Including the clamp multiplier $90.0 / (90.0 - 60.0) = 3.00$:
   $$
   P_{\mathrm{clamp}} = 5.40 \times \frac{90.0}{90.0 - 60.0} = 16.20\ \mathrm{W}.
   $$

## Regimes and model breakdown

Three practical limits bound these 1D winding and snubber formulas:
- **Harmonic superposition for non-sinusoidal PWM currents:** Rectangular or triangular converter currents contain rich odd/even Fourier harmonics $I_n$ at $n f_{\mathrm{sw}}$; each harmonic sees its own thinner skin depth $\delta_n = \delta_1 / \sqrt{n}$ and higher $F_R(n)$, so total winding loss sums orthogonally across DC plus all significant harmonics: $P_{\mathrm{cu}} = I_{\mathrm{dc}}^2 R_{\mathrm{dc}} + \sum_{n=1}^{\infty} I_{n,\mathrm{rms}}^2 R_{\mathrm{dc}} F_R(n)$.
- **2D air-gap fringing eddy losses:** Dowell's 1D formula assumes uniform layer breadth and ignores intense 2D perpendicular magnetic fields bulging from a discrete core air gap; turns placed within two gap lengths of a center-leg gap suffer dramatic localized heating that requires 2D FEA or physical standoffs.
- **Active clamp and nondissipative snubbers:** When $P_{\mathrm{clamp}} = 16.2\ \mathrm{W}$ ruins flyback efficiency, designers replace the lossy RCD resistor with an active-clamp flyback (recycling leakage energy softly into ZVS) or a two-switch flyback that returns leakage energy directly back to the input rail $V_{\mathrm{in}}$.

All winding-loss, Litz-wire, and RCD-snubber models here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
