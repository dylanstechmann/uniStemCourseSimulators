# Operational Amplifiers: Virtual Short, Standard Topologies, and Finite-Gain Error

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Ideal Op-Amp Model and Negative Feedback

An operational amplifier (op-amp) is a high-gain differential voltage-controlled voltage source modeled linearly by $v_{\text{out}} = A_{\text{ol}}(v_+ - v_-)$ inside its unsaturated output range $-V_{\text{sat}} \le v_{\text{out}} \le +V_{\text{sat}}$. In the **ideal** limit, open-loop gain $A_{\text{ol}} \to \infty$, input resistance $R_{\text{in}} \to \infty$, and output resistance $R_{\text{out}} \to 0$.

These physical limits yield two golden rules *when and only when* negative feedback stabilizes the loop:
1. **Zero input current:** $i_+ = i_- = 0$ (because $R_{\text{in}} \to \infty$).
2. **Virtual short:** $v_+ = v_-$ (because finite $v_{\text{out}}$ divided by $A_{\text{ol}} \to \infty$ forces $v_+ - v_- \to 0$).

Without negative feedback (open loop or positive feedback), the op-amp saturates at $\pm V_{\text{sat}}$ and the virtual-short rule is invalid.

## 2. Canonical Single-Stage Ideal Topologies

Applying KCL at the inverting node ($i_- = 0$) with $v_- = v_+$ gives exact closed-loop gains:
- **Inverting amplifier** ($v_+ = 0$, input $v_{\text{in}}$ via $R_1$, feedback $R_f$):
  $$G_{\text{inv}} = \frac{v_{\text{out}}}{v_{\text{in}}} = -\frac{R_f}{R_1}, \qquad R_{\text{in,port}} = R_1.$$
- **Non-inverting amplifier** ($v_+ = v_{\text{in}}$, feedback divider $R_f, R_g$ to ground):
  $$G_{\text{non}} = \frac{v_{\text{out}}}{v_{\text{in}}} = 1 + \frac{R_f}{R_g}, \qquad R_{\text{in,port}} \to \infty.$$
- **Weighted summing amplifier** (inputs $v_1, v_2$ via $R_1, R_2$ into virtual ground $v_- = 0$):
  $$v_{\text{out}} = -R_f\left(\frac{v_1}{R_1} + \frac{v_2}{R_2}\right).$$
- **Difference amplifier** ($v_-$ via $R_1$ from $v_1$ and $R_f$ from $v_{\text{out}}$; $v_+$ via divider $R_3, R_4$ from $v_2$):
  When matched ($R_f / R_1 = R_4 / R_3$), $v_{\text{out}} = \frac{R_f}{R_1}(v_2 - v_1)$.

## 3. Finite Open-Loop Gain Error

When $A_{\text{ol}}$ is large but finite, $v_+ - v_- = v_{\text{out}} / A_{\text{ol}} \neq 0$. Defining feedback factor $\beta = \frac{R_g}{R_f + R_g}$ for the non-inverting stage (or equivalently $R_1 / (R_1 + R_f)$ for the inverting noise gain), KCL yields:

$$A_{\text{cl,non}} = \frac{A_{\text{ol}}}{1 + A_{\text{ol}}\beta} = \frac{1}{\beta}\,\frac{1}{1 + \frac{1}{A_{\text{ol}}\beta}}, \qquad A_{\text{cl,inv}} = -\frac{R_f}{R_1}\,\frac{1}{1 + \frac{1 + R_f/R_1}{A_{\text{ol}}}}.$$

The product $L_0 = A_{\text{ol}}\beta$ is the **loop gain**. Relative fractional gain error scales inversely with loop gain as $\approx -1 / (A_{\text{ol}}\beta)$.

## 4. Worked Example: Finite-Gain Error in an Inverting Amplifier

An inverting stage uses $R_1 = 2.00\text{ k}\Omega$, $R_f = 38.0\text{ k}\Omega$, and finite open-loop gain $A_{\text{ol}} = 2000$ with $v_{\text{in}} = 0.500\text{ V}$.

1. **Ideal closed-loop gain and output:**
   $$G_{\text{ideal}} = -\frac{38.0}{2.00} = -19.00, \qquad v_{\text{out,ideal}} = -9.500\text{ V}.$$
2. **Noise gain and loop gain:** $1 / \beta = 1 + R_f / R_1 = 1 + 19.00 = 20.00$, so loop gain $A_{\text{ol}}\beta = 2000 / 20.00 = 100.0$.
3. **Actual finite-gain output:**
   $$A_{\text{cl}} = \frac{-19.00}{1 + 20.00 / 2000} = \frac{-19.00}{1.010} = -18.812, \qquad v_{\text{out}} = -18.812 \times 0.500 = -9.406\text{ V}.$$
   The fractional gain error is $(18.812 - 19.00) / 19.00 = -0.990\%$.

## 5. Model Assumptions and Scope Boundaries

This static model omits input bias currents, input offset voltages, slew-rate limits, gain-bandwidth product roll-off, and common-mode rejection ratios; sensor-interface conditioning and ADC anti-aliasing are treated separately in `circuits`.
