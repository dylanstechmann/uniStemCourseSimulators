# MOSFET Square-Law Physics, Channel-Length Modulation, and DC Biasing

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using long-channel square-law device equations for analog circuit analysis.

## 1. Inversion Threshold, Triode Region, and Saturation Region

In an enhancement-mode $n$-channel MOSFET (NMOS), applying gate–source voltage $V_{GS} > V_{th}$ inverts the $p$-type substrate beneath the gate oxide to form a conducting electron channel. Defining the overdrive voltage $V_{ov} = V_{GS} - V_{th}$ and transconductance parameter $k_n = \mu_n C_{ox} (W/L)$, the drain current divides into three regimes:

- **Cutoff ($V_{GS} \le V_{th}$):** $I_D \approx 0$ in the square-law model (weak-inversion subthreshold exponential current is treated as a boundary refinement).
- **Triode / Linear ($V_{GS} > V_{th}$ and $V_{DS} < V_{ov}$):** The channel remains continuous from source to drain:
  $$I_D = k_n \left[\left(V_{GS} - V_{th}\right)V_{DS} - \frac{1}{2} V_{DS}^2\right], \qquad R_{on} \approx \frac{1}{k_n V_{ov}} \text{ for } V_{DS} \ll V_{ov}.$$
- **Saturation ($V_{GS} > V_{th}$ and $V_{DS} \ge V_{ov}$):** Channel pinch-off near the drain yields nearly constant current modified by channel-length modulation parameter $\lambda \propto 1/L$:
  $$I_D = \frac{1}{2} k_n V_{ov}^2 \left(1 + \lambda V_{DS}\right).$$

When the source sits at potential $V_{SB} > 0$ above the bulk substrate, the threshold voltage increases via the body effect: $V_{th} = V_{th0} + \gamma\left(\sqrt{2\phi_f + V_{SB}} - \sqrt{2\phi_f}\right)$.

## 2. DC Biasing Topologies and Operating-Region Verification

Because gate DC current is zero ($I_G = 0$), a four-resistor voltage divider $(R_1, R_2)$ fixes $V_G = V_{DD}\frac{R_2}{R_1+R_2}$ without base-current loading. Adding a source degeneration resistor $R_S$ establishes negative DC feedback: if $I_D$ rises, $V_S = I_D R_S$ rises, shrinking $V_{GS} = V_G - I_D R_S$ and stabilizing the bias current against $V_{th}$ and $k_n$ process spread. Neglecting $\lambda$ for the initial Q-point solve produces a quadratic equation in $I_D$ (or $V_{ov}$):

$$V_G - I_D R_S - V_{th} = \sqrt{\frac{2 I_D}{k_n}} \implies \frac{1}{2} k_n R_S^2 I_D^2 \text{ or solving directly for } V_{ov} > 0.$$

Alternatively, diode-connecting a MOSFET ($V_{DG} = 0 \implies V_{DS} = V_{GS} > V_{GS} - V_{th}$ for $V_{th} > 0$) guarantees saturation whenever $I_D > 0$, making diode-connected loads and reference branches foundational to CMOS biasing.

## 3. Subthreshold Conduction and Velocity-Saturation Limits

Below threshold ($V_{GS} < V_{th}$), carrier diffusion dominates over drift, giving exponential current $I_D \propto e^{V_{GS}/(n V_T)}$ with subthreshold slope factor $n \approx 1.3\text{–}1.5$ and high $g_m / I_D$ efficiency at nanowatt bias. Conversely, in short-channel devices at large $V_{ov}$, carrier velocity saturates at $v_{\text{sat}}$, flattening $I_D$ from quadratic $V_{ov}^2$ toward linear $V_{ov}$ scaling.

## 4. Worked Example: Source-Degenerated NMOS Bias and Region Check

Consider a synthetic NMOS transistor with $V_{th} = 0.800\text{ V}$, $k_n = \mu_n C_{ox}(W/L) = 2.00\text{ mA/V}^2$, and $\lambda = 0$ in a divider bias network with $V_{DD} = 10.0\text{ V}$, $R_1 = 600\text{ k}\Omega$, $R_2 = 400\text{ k}\Omega$, $R_D = 2.50\text{ k}\Omega$, and $R_S = 1.50\text{ k}\Omega$:

1. **Gate voltage:** $V_G = 10.0 \times \frac{400}{600 + 400} = 4.000\text{ V}$.
2. **Solve for overdrive $V_{ov} = V_{GS} - V_{th} > 0$:** From $V_G - V_{th} = V_{ov} + \frac{1}{2}k_n R_S V_{ov}^2$, substitute $3.200 = V_{ov} + 1.50 V_{ov}^2$:
   $$1.50 V_{ov}^2 + V_{ov} - 3.200 = 0 \implies V_{ov} = \frac{-1 + \sqrt{1 + 19.20}}{3.00} = \frac{3.4944}{3.00} = 1.1648\text{ V}.$$
3. **Drain current and terminal voltages:** $I_D = \frac{1}{2}(2.00)(1.1648)^2 = 1.3568\text{ mA}$, $V_S = 1.3568(1.50) = 2.035\text{ V}$, $V_D = 10.0 - 1.3568(2.50) = 6.608\text{ V}$, so $V_{DS} = 4.573\text{ V}$.
4. **Saturation check:** Since $V_{DS} = 4.573\text{ V} \ge V_{ov} = 1.165\text{ V}$, saturation is confirmed.

## 5. Model Assumptions and Scope Boundaries

The analytical quadratic Q-point solution neglects $\lambda V_{DS}$ during initial bias solving (an error below $5\%$ when $\lambda V_{DS} \ll 1$) and assumes $V_{th}$ is constant unless $V_{SB}$ body-effect iteration is explicitly included. Foundry BSIM short-channel mobility degradation and gate leakage models are deferred to advanced IC CAD workflows.
