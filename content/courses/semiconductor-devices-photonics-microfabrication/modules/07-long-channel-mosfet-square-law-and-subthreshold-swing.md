# Long-Channel MOSFET Square-Law Model, Transconductance & Subthreshold Swing

## Learning aims

Placing heavily doped $n^+$ source and drain diffusions on opposite edges of the p-substrate MOS capacitor from Module 6 creates the **n-channel metal-oxide-semiconductor field-effect transistor (NMOSFET)**—the workhorse switch and transconductance amplifier of modern electronics. Applying $V_{GS} > V_{th}$ inverts the surface into a continuous electron channel whose conductance is sculpted electrostatically by the gate, while applying $V_{DS} > 0$ drives lateral drift current from drain to source. This lesson derives the classic **gradual-channel square-law MOSFET equations** in both triode and saturation regimes, demonstrates graphical extraction of $k_n$ and $V_{th}$ from $\sqrt{I_D}$ transfer plots, connects overdrive voltage to small-signal transconductance $g_m$ and analog $g_m / I_D$ efficiency, and derives the **subthreshold diffusion swing $S$** along with the fundamental $60\ \mathrm{mV/dec}$ thermal Boltzmann limit at $300\ \mathrm{K}$.

## Gradual-channel approximation and operating regimes

Consider a planar long-channel NMOS transistor of channel width $W$, channel length $L$, effective surface electron mobility $\mu_n$, gate oxide capacitance per unit area $C_{\mathrm{ox}} = \varepsilon_{\mathrm{ox}} / t_{\mathrm{ox}}$, and threshold voltage $V_{th}$. Define the device **transconductance parameter** $k_n$ (in $\mathrm{A/V^2}$ or $\mathrm{mA/V^2}$):

$$
k_n = \mu_n C_{\mathrm{ox}}\,\frac{W}{L}.
$$

Under the **gradual-channel approximation**, vertical gate electric fields vastly exceed lateral source-to-drain electric fields ($\partial \mathcal{E}_y / \partial y \gg \partial \mathcal{E}_x / \partial x$) so the local mobile electron sheet charge density $Q_{\mathrm{inv}}'(x)$ at coordinate $x \in [0, L]$ along the channel depends solely on the local gate-to-channel voltage $V_{GS} - V(x)$, where $V(x)$ rises smoothly from $V(0) = 0$ at the source to $V(L) = V_{DS}$ at the drain:

$$
|Q_{\mathrm{inv}}'(x)| = C_{\mathrm{ox}}\,\left(V_{GS} - V_{th} - V(x)\right) \qquad \text{whenever } V_{GS} - V(x) \ge V_{th}.
$$

Three distinct above-threshold and below-threshold behaviors emerge immediately:
- **Cutoff / Subthreshold ($V_{GS} < V_{th}$):** Strong inversion does not form; small but crucial exponential diffusion leakage flows over the source barrier.
- **Triode / Linear regime ($V_{GS} > V_{th}$ and $V_{DS} < V_{GS} - V_{th}$):** The inversion sheet remains continuous all the way from source to drain, behaving at tiny $V_{DS}$ like a gate-voltage-controlled linear resistor.
- **Saturation regime ($V_{GS} > V_{th}$ and $V_{DS} \ge V_{GS} - V_{th}$):** At $V_{DS} = V_{GS} - V_{th} \equiv V_{\mathrm{ov}}$, the drain-end inversion charge density drops to zero—a condition called **channel pinch-off**. Crucially, pinch-off does **not** cut current to zero! Instead, electrons arriving at the pinch-off boundary are swept almost instantaneously across the narrow high-field drain depletion gap into the drain contact, clamping the voltage across the intact channel at $V_{\mathrm{ov}}$ and saturating drain current.

## Derivation: triode, square-law saturation, transconductance, and subthreshold swing

At position $x$ along the channel, lateral electric field $\mathcal{E}_x = -\mathrm{d}V / \mathrm{d}x$ drives electron drift velocity $v_d = \mu_n (\mathrm{d}V / \mathrm{d}x)$. Multiplying channel width $W$, sheet charge magnitude $|Q_{\mathrm{inv}}'(x)|$, and drift speed gives steady current $I_D$ (constant at every cross-section $x$ by current continuity):

$$
I_D = W\,\mu_n\,C_{\mathrm{ox}}\,\left(V_{GS} - V_{th} - V(x)\right)\frac{\mathrm{d}V}{\mathrm{d}x}.
$$

Separate variables and integrate $x$ from $0$ to $L$ while $V$ runs from $0$ to $V_{DS}$ (valid throughout the triode region $V_{DS} \le V_{GS} - V_{th}$):

$$
I_D \int_0^L \mathrm{d}x = W \mu_n C_{\mathrm{ox}} \int_0^{V_{DS}} \left(V_{GS} - V_{th} - V\right)\,\mathrm{d}V \implies I_D = k_n \left[(V_{GS} - V_{th})V_{DS} - \frac{1}{2}V_{DS}^2\right].
$$

In the deep linear limit ($V_{DS} \ll V_{GS} - V_{th}$), the quadratic $V_{DS}^2 / 2$ term becomes negligible, revealing clean voltage-controlled on-resistance:

$$
R_{\mathrm{on}} = \left(\frac{\partial I_D}{\partial V_{DS}}\right)^{-1}\bigg|_{V_{DS}\to 0} = \frac{1}{k_n\,(V_{GS} - V_{th})}.
$$

Now evaluate the triode expression right at pinch-off ($V_{DS} = V_{GS} - V_{th}$). Beyond pinch-off ($V_{DS} \ge V_{GS} - V_{th}$), neglecting slight shortening of the effective channel length (analyzed in Module 8) holds the drain current constant at the **long-channel MOSFET square-law saturation equation**:

$$
I_D = \frac{1}{2}\,k_n\,(V_{GS} - V_{th})^2 = \frac{1}{2}\,\mu_n C_{\mathrm{ox}}\,\frac{W}{L}\,(V_{GS} - V_{th})^2 \qquad (V_{GS} > V_{th},\; V_{DS} \ge V_{GS} - V_{th}).
$$

Taking the square root of both sides transforms the parabola into a diagnostic straight line for bench parameter extraction:

$$
\sqrt{I_D} = \sqrt{\frac{k_n}{2}}\,(V_{GS} - V_{th}).
$$

Plotting $\sqrt{I_D}$ versus $V_{GS}$ across clean saturation points yields threshold voltage $V_{th}$ directly as the horizontal intercept and transconductance parameter $k_n = 2\,(\text{slope})^2$ from the slope!

Differentiating the saturation law with respect to $V_{GS}$ gives the **small-signal transconductance** $g_m$ and the celebrated analog **transconductance-to-current efficiency** $g_m / I_D$:

$$
g_m = \frac{\partial I_D}{\partial V_{GS}} = k_n\,(V_{GS} - V_{th}) = \sqrt{2 k_n I_D} = \frac{2 I_D}{V_{GS} - V_{th}}, \qquad \frac{g_m}{I_D} = \frac{2}{V_{GS} - V_{th}}.
$$

Lowering overdrive $V_{GS} - V_{th}$ yields more transconductance gain per microampere of bias current, approaching its physical ceiling in weak inversion (subthreshold).

Below strong inversion ($V_{GS} < V_{th}$), surface potential $\phi_s$ tracks gate voltage through the capacitive voltage divider formed by $C_{\mathrm{ox}}$ and silicon depletion capacitance $C_{\mathrm{dep}}$:

$$
\frac{\mathrm{d}\phi_s}{\mathrm{d}V_{GS}} = \frac{C_{\mathrm{ox}}}{C_{\mathrm{ox}} + C_{\mathrm{dep}}} = \frac{1}{m}, \qquad m \equiv 1 + \frac{C_{\mathrm{dep}}}{C_{\mathrm{ox}}} \ge 1,
$$

where $m$ is the dimensionless **body factor** (typically $1.15\text{–}1.50$ in planar bulk MOSFETs, approaching $1.05$ in fully depleted FinFETs/SOI). Because weak-inversion electron density at the source edge follows Boltzmann thermionic statistics $n_s \propto \exp(\phi_s / V_T)$, diffusion current across the channel scales exponentially with $V_{GS}$:

$$
I_D \propto \exp\!\left(\frac{V_{GS}}{m V_T}\right) \qquad (V_{GS} < V_{th},\; V_{DS} \gtrsim 3 V_T).
$$

Defining **subthreshold swing** $S$ as the gate-voltage change required to change subthreshold drain current by one decade (factor of $10$) gives:

$$
S \equiv \left(\frac{\mathrm{d}\log_{10} I_D}{\mathrm{d}V_{GS}}\right)^{-1} = m\,V_T \ln(10) = \left(1 + \frac{C_{\mathrm{dep}}}{C_{\mathrm{ox}}}\right)\frac{k_B T}{q}\ln(10).
$$

At $T = 300\ \mathrm{K}$, $V_T \ln(10) = 59.53\ \mathrm{mV/dec}$. Because $C_{\mathrm{dep}} \ge 0$, no conventional thermionic MOSFET at $300\ \mathrm{K}$ can ever switch steeper than $\approx 60\ \mathrm{mV/dec}$—a fundamental thermodynamic barrier called **Boltzmann tyranny**. Reducing $V_{th}$ by $\Delta V_{th}$ multiplies zero-gate-bias standby leakage $I_{\mathrm{off}}$ exponentially by $10^{\Delta V_{th} / S}$!

## Fully worked example

Evaluate a synthetic long-channel NMOS transistor at $T = 300\ \mathrm{K}$ with $\mu_n C_{\mathrm{ox}} = 200\ \mu\mathrm{A/V^2}$, aspect ratio $W / L = 10.0$ ($k_n = 2.00\ \mathrm{mA/V^2}$), $V_{th} = 0.60\ \mathrm{V}$, and zero channel-length modulation ($\lambda_c = 0$).

1. **Saturation drain current and transfer curve:** At $V_{GS} = 1.60\ \mathrm{V}$ ($V_{\mathrm{ov}} = 1.00\ \mathrm{V}$) and $V_{DS} = 2.50\ \mathrm{V} \ge 1.00\ \mathrm{V}$ (saturation confirmed):
   $$
   I_D = \frac{1}{2}(2.00\ \mathrm{mA/V^2})(1.60 - 0.60\ \mathrm{V})^2 = 1.000\ \mathrm{mA}.
   $$
   Evaluating across three gate biases at $V_{DS} = 3.00\ \mathrm{V}$ traces the exact quadratic transfer curve $I_D = 1.00\,(V_{GS} - 0.60)^2\ \mathrm{mA}$:
   - $V_{GS} = 1.00\ \mathrm{V} \implies I_D = 0.160\ \mathrm{mA}$ ($\sqrt{I_D} = 0.400\ \mathrm{mA}^{1/2}$).
   - $V_{GS} = 1.60\ \mathrm{V} \implies I_D = 1.000\ \mathrm{mA}$ ($\sqrt{I_D} = 1.000\ \mathrm{mA}^{1/2}$).
   - $V_{GS} = 2.60\ \mathrm{V} \implies I_D = 4.000\ \mathrm{mA}$ ($\sqrt{I_D} = 2.000\ \mathrm{mA}^{1/2}$).
   At $V_{GS} = 2.10\ \mathrm{V}$ ($V_{\mathrm{ov}} = 1.50\ \mathrm{V}$), $I_D = 0.5(2.00)(2.25) = 2.250\ \mathrm{mA}$.

2. **Triode drain current:** Keeping $V_{GS} = 1.60\ \mathrm{V}$ ($V_{\mathrm{ov}} = 1.00\ \mathrm{V}$) while lowering drain bias to $V_{DS} = 0.40\ \mathrm{V} < 1.00\ \mathrm{V}$ places the device in the triode region:
   $$
   I_D = 2.00\left[(1.00)(0.40) - \frac{1}{2}(0.40)^2\right] = 2.00\,(0.40 - 0.08) = 0.640\ \mathrm{mA}.
   $$

3. **Small-signal transconductance:** In saturation at $V_{GS} = 1.60\ \mathrm{V}$:
   $$
   g_m = k_n(V_{GS} - V_{th}) = (2.00\ \mathrm{mA/V^2})(1.00\ \mathrm{V}) = 2.00\ \mathrm{mA/V}, \qquad \frac{g_m}{I_D} = 2.00\ \mathrm{V}^{-1}.
   $$

4. **Subthreshold swing and leakage sensitivity:** With capacitive body factor $m = 1.30$ at $300\ \mathrm{K}$:
   $$
   S = 1.30 \times 59.526 = 77.38\ \mathrm{mV/dec}.
   $$
   On a process with $S = 80.0\ \mathrm{mV/dec}$, lowering $V_{th}$ by $0.240\ \mathrm{V}$ ($3$ full decades) multiplies zero-bias standby leakage by $10^{0.240 / 0.080} = 1000\times$!

## Regimes and model breakdown

Four physical deviations limit the ideal long-channel square-law model:

- **Finite channel-length modulation and short-channel velocity saturation:** As $L$ shrinks below $\sim 1\ \mu\mathrm{m}$, the drain depletion zone encroaches significantly into $L$ (creating finite output slope $\lambda_c$) and lateral fields exceed $\mathcal{E}_{\mathrm{crit}}$, bending $I_D(V_{GS})$ from quadratic toward linear (Module 8).
- **Vertical-field mobility degradation and source/drain resistance:** High gate fields push electrons harder against interface roughness while ohmic source/drain resistance $R_s$ feeds back $-I_D R_s$ against $V_{GS}$, visibly depressing high-$V_{GS}$ drain current (Modules 13 and 17).
- **Moderate inversion continuity:** The piecewise transition at $V_{GS} = V_{th}$ between exponential weak inversion and quadratic strong inversion is actually smooth, requiring unified surface-potential or EKV/BSIM compact models in precision analog design.
- **Thermal self-heating:** Sustained high-current dissipation warms the channel, simultaneously lowering mobility $\mu_n$ and shifting $V_{th}$ negatively.

All transistor models and transfer data in this course are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, providing zero foundry PDK tape-out sign-off, cleanroom chemical authorization, electrical safety certification, or academic credit.
