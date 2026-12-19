# MOSFET Square-Law Physics, Channel-Length Modulation, and DC Biasing

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using long-channel square-law and weak-inversion equations for analog circuit analysis.

## 1. Inversion Threshold, Triode Region, and Saturation Region

In an enhancement-mode $n$-channel MOSFET (NMOS), raising gate–source voltage $V_{GS}$ above threshold $V_{th}$ creates an electron inversion layer beneath the gate oxide of capacitance per unit area $C_{ox} = \varepsilon_{ox} / t_{ox}$. Defining overdrive voltage $V_{ov} = V_{GS} - V_{th}$ and transconductance parameter $k_n = \mu_n C_{ox}(W/L)$, long-channel drain current spans three regions:

- **Cutoff ($V_{GS} \le V_{th}$):** $I_D \approx 0$ in the square-law model (weak-inversion diffusion current is treated below).
- **Triode / Linear ($V_{GS} > V_{th}$ and $V_{DS} < V_{ov}$):** The inversion channel runs continuously from source to drain:
  $$I_D = k_n\left[(V_{GS} - V_{th})V_{DS} - \frac{1}{2}V_{DS}^2\right], \qquad R_{\text{on}} \approx \frac{1}{k_n V_{ov}}\text{ for }V_{DS} \ll V_{ov}.$$
- **Saturation ($V_{GS} > V_{th}$ and $V_{DS} \ge V_{ov}$):** Pinch-off near the drain yields nearly flat current modulated by channel-length modulation parameter $\lambda \propto 1/L$:
  $$I_D = \frac{1}{2} k_n V_{ov}^2\left(1 + \lambda V_{DS}\right).$$

When the source rises by $V_{SB} > 0$ above the $p$-type bulk substrate, the widened substrate depletion charge increases threshold voltage via the body effect: $V_{th} = V_{th0} + \gamma\left(\sqrt{2\phi_f + V_{SB}} - \sqrt{2\phi_f}\right)$.

## 2. DC Biasing Topologies and Operating-Region Verification

Because static gate current is zero ($I_G = 0$), a resistive divider $(R_1, R_2)$ fixes $V_G = V_{DD}\frac{R_2}{R_1 + R_2}$ without gate loading. Inserting a source degeneration resistor $R_S$ provides negative DC feedback: if $I_D$ tries to climb, $V_S = I_D R_S$ increases, compressing $V_{GS} = V_G - I_D R_S$ and stabilizing the Q-point against $V_{th}$ and $k_n$ process spread. Neglecting $\lambda$ initially turns $V_G - V_{th} = V_{ov} + I_D R_S$ into a single quadratic in $V_{ov} > 0$:

$$\frac{1}{2} k_n R_S V_{ov}^2 + V_{ov} - (V_G - V_{th}) = 0.$$

Alternatively, diode-connecting a MOSFET ($V_{DG} = 0 \implies V_{DS} = V_{GS} > V_{GS} - V_{th}$ for $V_{th} > 0$) guarantees saturation whenever $I_D > 0$, underpinning CMOS current mirrors and active reference branches.

## First-Principles Derivation

### A. Gradual-Channel Approximation and Square-Law Saturation Current

Model a long-channel NMOS transistor of width $W$ and channel length $L$ along coordinate $y \in [0, L]$ from source ($V(0) = 0$) to drain ($V(L) = V_{DS}$). Under the gradual-channel approximation (GCA), the vertical gate-oxide electric field greatly exceeds the lateral channel field ($|E_x| \gg |E_y|$), so the mobile inversion sheet charge density at position $y$ depends only on the local gate-to-channel overdrive:

$$Q_{\text{inv}}'(y) = -C_{ox}\left[V_{GS} - V_{th} - V(y)\right], \qquad V(y) \le V_{GS} - V_{th}.$$

Electrons drift toward the drain at velocity $v_y(y) = -\mu_n E_y(y) = +\mu_n \frac{dV}{dy}$, producing steady-state channel current $I_D = -W Q_{\text{inv}}'(y) v_y(y)$ that must remain constant at every slice $y$ by current continuity:

$$I_D = \mu_n C_{ox} W \left[V_{GS} - V_{th} - V(y)\right]\frac{dV}{dy}.$$

Separating variables and integrating from $y = 0$ ($V = 0$) to $y = L$ ($V = V_{DS}$) yields the exact triode law:

$$\int_0^L I_D\,dy = \mu_n C_{ox} W \int_0^{V_{DS}} \left(V_{GS} - V_{th} - V\right)dV \implies I_D = \mu_n C_{ox}\frac{W}{L}\left[(V_{GS} - V_{th})V_{DS} - \frac{1}{2}V_{DS}^2\right].$$

Setting $\partial I_D / \partial V_{DS} = 0$ locates the pinch-off boundary $V_{DS,\text{sat}} = V_{GS} - V_{th} = V_{ov}$, where $Q_{\text{inv}}'(L) \to 0$ and the current reaches $I_{D,\text{sat}} = \frac{1}{2}\mu_n C_{ox}\frac{W}{L} V_{ov}^2$. For $V_{DS} > V_{ov}$, excess voltage $V_{DS} - V_{ov}$ drops across a drain depletion region of length $\Delta L$, shortening the conducting channel to $L_{\text{eff}} = L - \Delta L$. Expanding $1 / L_{\text{eff}} = L^{-1}(1 - \Delta L / L)^{-1} \approx L^{-1}(1 + \lambda V_{DS})$ yields the channel-length-modulated saturation current:

$$I_D = \frac{1}{2}\mu_n C_{ox}\frac{W}{L}\left(V_{GS} - V_{th}\right)^2\left(1 + \lambda V_{DS}\right), \qquad \lambda \approx \frac{1}{L}\frac{d(\Delta L)}{dV_{DS}} \propto \frac{1}{L}.$$

### B. Overdrive $V_{ov}$ vs. Transconductance Efficiency $g_m / I_D$ Trade-Off

Differentiating the saturation current with respect to $V_{GS}$ (neglecting the small $\lambda V_{DS}$ factor) yields $g_m = \mu_n C_{ox}\frac{W}{L} V_{ov}$. Dividing by $I_D = \frac{1}{2}\mu_n C_{ox}\frac{W}{L} V_{ov}^2$ proves the fundamental strong-inversion CMOS transconductance efficiency identity:

$$\frac{g_m}{I_D} = \frac{2}{V_{ov}}.$$

Expressing device aspect ratio $W/L$ and intrinsic speed $f_T$ directly in terms of $V_{ov}$ exposes the central analog CMOS design trade-off:

$$\frac{W}{L} = \frac{2 I_D}{\mu_n C_{ox} V_{ov}^2} = \frac{I_D}{2\mu_n C_{ox}}\left(\frac{g_m}{I_D}\right)^2, \qquad f_T \approx \frac{g_m}{2\pi \left(\frac{2}{3} W L C_{ox}\right)} = \frac{3\mu_n V_{ov}}{4\pi L^2}.$$

Lowering $V_{ov}$ at fixed bias current $I_D$ boosts $g_m/I_D$ linearly (improving current efficiency and intrinsic gain $A_0 = g_m r_o = 2/(\lambda V_{ov})$), yet forces $W/L$ and gate capacitance $C_{gs} \approx \frac{2}{3} W L C_{ox}$ to grow as $1/V_{ov}^2$ while cutting transit frequency $f_T$ proportionally to $V_{ov}$.

### C. Subthreshold Weak-Inversion Exponential Scaling

When $V_{GS} < V_{th}$, surface inversion is weak and lateral carrier transport switches from drift to diffusion across the source–channel barrier. Gate voltage divides capacitively between oxide capacitance $C_{ox}$ and substrate depletion capacitance $C_{\text{dep}}$, modulating surface potential as $\Delta \psi_s = \Delta V_{GS} / n$ where $n = 1 + C_{\text{dep}}/C_{ox} \approx 1.2\text{–}1.5$. Solving Fick's diffusion law across channel length $L$ with Boltzmann boundary densities $n(0) \propto e^{\psi_s / V_T}$ and $n(L) = n(0) e^{-V_{DS}/V_T}$ yields the weak-inversion exponential current law:

$$I_D = I_{D0}\frac{W}{L}\exp\!\left(\frac{V_{GS} - V_{th}}{n V_T}\right)\left(1 - e^{-V_{DS}/V_T}\right).$$

Once $V_{DS} \gtrsim 4 V_T \approx 100\text{ mV}$, the transistor saturates with a much smaller headroom requirement than strong inversion. Differentiating with respect to $V_{GS}$ proves the universal room-temperature transconductance efficiency ceiling and subthreshold swing:

$$\left(\frac{g_m}{I_D}\right)_{\text{subth}} = \frac{1}{n V_T} \le \frac{1}{V_T} \approx 38.7\text{ V}^{-1}, \qquad S = \left(\frac{d\log_{10} I_D}{dV_{GS}}\right)^{-1} = n V_T \ln(10) \ge 59.5\text{ mV/dec at }300\text{ K}.$$

Thus $g_m / I_D$ transitions smoothly from $1/(n V_T)$ in weak inversion through moderate inversion down to $2/V_{ov}$ in strong inversion.

## Quantitative Scaling & Regime Comparison

| MOSFET Operating Regime | Bias Boundary | Drain Current $I_D$ Scaling | Transconductance Efficiency $g_m / I_D$ | Saturation Voltage / Speed Trade-Off |
| --- | --- | --- | --- | --- |
| Weak inversion (subthreshold) | $V_{GS} < V_{th}$, $V_{DS} \gtrsim 4 V_T$ | $I_{D0}(W/L)e^{(V_{GS}-V_{th})/(n V_T)}$ | Maximum: $1/(n V_T) \approx 25\text{–}30\text{ V}^{-1}$ | Tiny $V_{DS,\text{sat}} \approx 0.1\text{ V}$; lowest $f_T$, largest $W/L$ |
| Moderate inversion | $V_{GS} \approx V_{th}$ ($V_{ov} \sim 50\text{–}150\text{ mV}$) | Smooth interpolation (drift + diffusion) | Intermediate: $10\text{–}20\text{ V}^{-1}$ | Optimal power–bandwidth–gain compromise in analog AFE |
| Strong-inversion saturation | $V_{ov} \gtrsim 0.2\text{ V}$, $V_{DS} \ge V_{ov}$ | $\frac{1}{2}\mu_n C_{ox}(W/L) V_{ov}^2(1 + \lambda V_{DS})$ | $2 / V_{ov}$ (declines as $1/V_{ov}$) | High $f_T \propto V_{ov}/L^2$; consumes $V_{ov}$ headroom |
| Deep triode (linear switch) | $V_{GS} > V_{th}$, $V_{DS} \ll V_{ov}$ | $k_n V_{ov} V_{DS}$ (linear resistor) | Minimal $g_m$; acts as $R_{\text{on}} = 1/(k_n V_{ov})$ | Analog switch / tunable resistor; negligible output resistance |
| Velocity-saturated short-channel | $V_{ov}/L \gtrsim E_{\text{crit}}$ | $W C_{ox} v_{\text{sat}} V_{ov}$ (linear in $V_{ov}$) | $1 / V_{ov}$ (half square-law value) | $g_m$ saturates at $W C_{ox} v_{\text{sat}}$; lower $V_{DS,\text{sat}}$ |

## 3. Worked Example: Source-Degenerated NMOS Bias and Region Check

Consider a synthetic NMOS transistor with $V_{th} = 0.800\text{ V}$, $k_n = \mu_n C_{ox}(W/L) = 2.00\text{ mA/V}^2$, and $\lambda = 0$ in a divider bias network with $V_{DD} = 10.0\text{ V}$, $R_1 = 600\text{ k}\Omega$, $R_2 = 400\text{ k}\Omega$, $R_D = 2.50\text{ k}\Omega$, and $R_S = 1.50\text{ k}\Omega$:

1. **Gate voltage:** $V_G = 10.0 \times \frac{400}{600 + 400} = 4.000\text{ V}$.
2. **Solve for overdrive $V_{ov} > 0$:** Substituting into $V_G - V_{th} = V_{ov} + \frac{1}{2}k_n R_S V_{ov}^2$ yields $1.50 V_{ov}^2 + V_{ov} - 3.200 = 0$:
   $$V_{ov} = \frac{-1 + \sqrt{1 + 19.20}}{3.00} = \frac{3.4944}{3.00} = 1.1648\text{ V}.$$
3. **Drain current and voltages:** $I_D = \frac{1}{2}(2.00)(1.1648)^2 = 1.3568\text{ mA}$, $V_S = 1.3568(1.50) = 2.035\text{ V}$, $V_D = 10.0 - 1.3568(2.50) = 6.608\text{ V}$, giving $V_{DS} = 4.573\text{ V}$.
4. **Saturation and $g_m/I_D$ check:** Since $V_{DS} = 4.573\text{ V} \ge V_{ov} = 1.165\text{ V}$, saturation is verified, and $g_m / I_D = 2 / 1.1648 = 1.717\text{ V}^{-1}$ ($g_m = 2.330\text{ mS}$).

## Model Breakdown & Hardware Confounders

- **Velocity saturation and vertical-field mobility degradation:** In sub-micrometer channels, lateral electric fields exceed $E_{\text{crit}} \approx 1\text{–}2\text{ V}/\mu\text{m}$, capping carrier velocity at $v_{\text{sat}} \approx 10^7\text{ cm/s}$ and flattening $I_D$ from quadratic $V_{ov}^2$ to linear $V_{ov}$ scaling; simultaneously, strong vertical gate fields scatter carriers at the $\text{Si–SiO}_2$ interface, lowering effective $\mu_n$.
- **Drain-induced barrier lowering (DIBL):** At short channel lengths, the drain electric field penetrates the source barrier, pulling $V_{th}$ downward as $V_{DS}$ rises and degrading output resistance $r_o$ far beyond classical channel-length modulation.
- **Unmodeled body-effect iteration in source-degenerated stages:** If the NMOS bulk is tied to ground rather than the source ($V_{SB} = I_D R_S > 0$), $V_{th}$ rises with $I_D$, requiring iterative substitution of $V_{th}(V_{SB})$ into the quadratic Q-point equation.
- **Gate-oxide tunneling and junction leakage:** Ultra-thin gate oxides permit direct tunneling current $I_G \neq 0$, violating ideal infinite DC gate resistance in nanometer CMOS processes.

All device parameters above are long-channel synthetic teaching values; foundry BSIM compact models, short-channel process corner decks, and physical IC manufacturing specifications are excluded.
