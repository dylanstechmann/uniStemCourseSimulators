# Digital Abstraction, Static Voltage Transfer, and CMOS Complementary Networks

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Voltage Discipline and Static Noise Margins

Analog circuit voltages vary continuously, so digital signaling imposes a contractual partition between driver guarantees and receiver tolerances across supply range $[0, V_{DD}]$. Four threshold parameters govern every static logic family:
- $V_{OH}$: minimum voltage guaranteed by a compliant driver when outputting logic `1`.
- $V_{OL}$: maximum voltage guaranteed by a compliant driver when outputting logic `0`.
- $V_{IH}$: minimum voltage accepted by a compliant receiver as valid logic `1`.
- $V_{IL}$: maximum voltage accepted by a compliant receiver as valid logic `0`.

Between $V_{IL}$ and $V_{IH}$ lies the forbidden transition region where output levels are undefined. To restore attenuated signals across cascaded gates despite resistive drops and capacitive coupling, every gate must exhibit voltage gain $|dV_{\text{out}}/dV_{\text{in}}| > 1$ inside the transition band and strictly positive static noise margins:

$$NM_H = V_{OH} - V_{IH} > 0, \qquad NM_L = V_{IL} - V_{OL} > 0, \qquad NM_{\min} = \min(NM_H, NM_L).$$

## 2. Static CMOS Inverter Transfer Curve and Switching Threshold

A complementary metal-oxide-semiconductor (CMOS) inverter places a pull-up PMOS transistor between $V_{DD}$ and $V_{\text{out}}$ in series with a pull-down NMOS transistor between $V_{\text{out}}$ and ground ($\text{GND}$), both driven by $V_{\text{in}}$. When $V_{\text{in}} = 0$, the NMOS is cut off ($V_{GS,n} = 0 < V_{tn}$) and the PMOS conducts strongly in triode, pulling $V_{\text{out}} = V_{DD}$ with near-zero static current; when $V_{\text{in}} = V_{DD}$, the PMOS cuts off and the NMOS pulls $V_{\text{out}} = 0$. Consequently, rail-to-rail CMOS achieves ideal static levels $V_{OH} = V_{DD}$ and $V_{OL} = 0$.

Using the long-channel quadratic current model ($I_D = \frac{k}{2}(V_{GS} - V_T)^2$ in saturation, where $k_n = \mu_n C_{ox} (W/L)_n$ and $k_p = \mu_p C_{ox} (W/L)_p$), the inverter switching threshold $V_M$ (where $V_{\text{in}} = V_{\text{out}} = V_M$ and both devices saturate) solves $I_{Dn} = I_{Dp}$:

$$V_M = \frac{V_{DD} - |V_{tp}| + V_{tn}\sqrt{k_n / k_p}}{1 + \sqrt{k_n / k_p}} = \frac{V_{tn} + \sqrt{k_p / k_n}\,(V_{DD} - |V_{tp}|)}{1 + \sqrt{k_p / k_n}}.$$

Because hole mobility $\mu_p$ is roughly $2\text{–}3\times$ lower than electron mobility $\mu_n$, achieving a symmetric threshold $V_M = V_{DD}/2$ (when $V_{tn} = |V_{tp}|$) requires sizing the PMOS width-to-length ratio $(W/L)_p = (\mu_n/\mu_p)(W/L)_n$ so that $k_p = k_n$.

## 3. Complementary Pull-Up / Pull-Down Networks and Transistor Sizing

General static CMOS gates construct two dual switch networks between the output node and the rails:
- **Pull-down network (PDN, NMOS):** Series transistors form AND conditions ($A \cdot B$), while parallel transistors form OR conditions ($A + B$). Because the PDN conducts when the output is $0$, every CMOS gate is inherently inverting ($F = \overline{\text{PDN}}$).
- **Pull-up network (PUN, PMOS):** Constructed as the topological dual of the PDN (series $\leftrightarrow$ parallel), guaranteeing that for every static input vector either PUN or PDN conducts—never both simultaneously and never neither.

To ensure worst-case pull-up and pull-down resistances match a reference symmetric inverter (unit NMOS $(W/L)_n = 1$, unit PMOS $(W/L)_p = \beta$, typically $\beta = \mu_n/\mu_p \approx 2$):
- A $k$-input **NAND** places $k$ NMOS devices in series in the PDN (requiring each NMOS width to scale by $k$ to keep series resistance equal to $1$ unit) and $k$ PMOS devices in parallel in the PUN (each stays $\beta$).
- A $k$-input **NOR** places $k$ NMOS devices in parallel (width $1$) and $k$ PMOS devices in series (each PMOS width scales to $k \beta$). This $k \beta$ penalty explains why wide CMOS NOR gates are substantially slower and larger than wide NAND gates.

## 4. First-Principles Derivation

### A. Square-Law CMOS Inverter Switching Threshold $V_M$

In the Shichman–Hodges long-channel MOSFET model, an enhancement-mode NMOS ($V_{GSn} = V_{\text{in}}$, $V_{DSn} = V_{\text{out}}$) saturates when $V_{GSn} \ge V_{tn}$ and $V_{DSn} \ge V_{GSn} - V_{tn}$, while the pull-up PMOS ($|V_{GSp}| = V_{DD} - V_{\text{in}}$, $|V_{DSp}| = V_{DD} - V_{\text{out}}$) saturates when $|V_{GSp}| \ge |V_{tp}|$ and $|V_{DSp}| \ge |V_{GSp}| - |V_{tp}|$. At the switching threshold $V_{\text{in}} = V_{\text{out}} = V_M$ (assuming $V_{tn} < V_M < V_{DD} - |V_{tp}|$), we immediately verify both pinch-off inequalities:

$$V_{DSn} = V_M > V_M - V_{tn} = V_{GSn} - V_{tn}, \qquad |V_{DSp}| = V_{DD} - V_M > V_{DD} - V_M - |V_{tp}| = |V_{GSp}| - |V_{tp}|.$$

Hence both transistors operate simultaneously in saturation! Neglecting channel-length modulation ($\lambda = 0$) and equating steady-state drain currents $I_{Dn} = I_{Dp}$ at zero DC output load yields:

$$\frac{k_n}{2}(V_M - V_{tn})^2 = \frac{k_p}{2}(V_{DD} - V_M - |V_{tp}|)^2.$$

Because both overdrive voltages are strictly positive, taking the positive square root of both sides linearizes the equation:

$$\sqrt{\frac{k_n}{k_p}}\,(V_M - V_{tn}) = V_{DD} - V_M - |V_{tp}| \implies V_M\!\left(1 + \sqrt{\frac{k_n}{k_p}}\right) = V_{DD} - |V_{tp}| + V_{tn}\sqrt{\frac{k_n}{k_p}},$$

which solves directly to the exact switching threshold:

$$V_M = \frac{V_{DD} - |V_{tp}| + V_{tn}\sqrt{k_n / k_p}}{1 + \sqrt{k_n / k_p}}.$$

Dividing numerator and denominator by $\sqrt{k_n/k_p}$ gives the equivalent form with $\sqrt{k_p/k_n}$. Notice how $V_M$ shifts smoothly toward $V_{tn}$ as $k_n / k_p \to \infty$ (strong NMOS skew) and toward $V_{DD} - |V_{tp}|$ as $k_n / k_p \to 0$ (strong PMOS skew).

### B. Exact Unity-Gain VTC Breakpoints ($V_{IL}, V_{IH}$) and Noise Margins

Standard static noise-margin definitions anchor $V_{IL}$ and $V_{IH}$ at the two points on the voltage transfer characteristic (VTC) where small-signal voltage gain reaches unity: $dV_{\text{out}} / dV_{\text{in}} = -1$. At $V_{\text{in}} = V_{IL}$, the output remains high near $V_{DD}$, placing the NMOS in saturation ($V_{\text{out}} > V_{\text{in}} - V_{tn}$) and the PMOS in linear triode ($V_{DD} - V_{\text{out}} < V_{DD} - V_{\text{in}} - |V_{tp}|$). For a symmetric matched inverter ($k_n = k_p$, $V_{tn} = |V_{tp}| = V_t$), equating $I_{Dn,\text{sat}} = I_{Dp,\text{tri}}$ yields:

$$\frac{1}{2}(V_{\text{in}} - V_t)^2 = (V_{DD} - V_{\text{in}} - V_t)(V_{DD} - V_{\text{out}}) - \frac{1}{2}(V_{DD} - V_{\text{out}})^2.$$

Differentiate both sides implicitly with respect to $V_{\text{in}}$ and substitute $dV_{\text{out}}/dV_{\text{in}} = -1$ (so $\frac{d}{dV_{\text{in}}}(V_{DD} - V_{\text{out}}) = +1$):

$$V_{\text{in}} - V_t = -(V_{DD} - V_{\text{out}}) + (V_{DD} - V_{\text{in}} - V_t) - (V_{DD} - V_{\text{out}}) = 2 V_{\text{out}} - V_{DD} - V_{\text{in}} - V_t.$$

The threshold $V_t$ cancels identically, leaving the exact geometric locus $V_{\text{out}} = V_{\text{in}} + \frac{V_{DD}}{2}$, or $V_{DD} - V_{\text{out}} = \frac{V_{DD}}{2} - V_{\text{in}}$. Substituting $V_{DD} - V_{\text{out}} = \frac{V_{DD}}{2} - V_{\text{in}}$ back into the current-balance equation and multiplying by $2$ gives:

$$(V_{\text{in}} - V_t)^2 = \left(\frac{V_{DD}}{2} - V_{\text{in}}\right)\!\left(\frac{3}{2}V_{DD} - V_{\text{in}} - 2V_t\right).$$

Expanding both sides cancels $V_{\text{in}}^2$ identically and isolates $V_{\text{in}}$ linearly:

$$(2V_{DD} - 4V_t)\,V_{\text{in}} = \frac{1}{4}\bigl(3V_{DD}^2 - 4V_{DD}V_t - 4V_t^2\bigr) = \frac{1}{4}(V_{DD} - 2V_t)(3V_{DD} + 2V_t).$$

Assuming $V_{DD} > 2V_t$, dividing by $2(V_{DD} - 2V_t)$ produces the exact closed-form breakpoints and rail-to-rail noise margins ($V_{OH} = V_{DD}$, $V_{OL} = 0$):

$$V_{IL} = \frac{3V_{DD} + 2V_t}{8}, \qquad V_{IH} = V_{DD} - V_{IL} = \frac{5V_{DD} - 2V_t}{8}, \qquad NM_L = NM_H = \frac{3V_{DD} + 2V_t}{8}.$$

The forbidden transition width is $V_{IH} - V_{IL} = \frac{V_{DD} - 2V_t}{4}$, shrinking proportionally as $V_{DD}$ approaches $2V_t$ while maintaining high symmetric margins ($> 0.41\,V_{DD}$ for $V_t \approx 0.2 V_{DD}$).

### C. Regenerative Small-Signal Gain Proof at $V_M$

Restoring degraded voltage levels across an arbitrarily long chain of gates requires high inverting gain $|A_v| = |dV_{\text{out}}/dV_{\text{in}}| \gg 1$ inside $[V_{IL}, V_{IH}]$ so that $|dV_{\text{out}}/dV_{\text{in}}| < 1$ across the valid logic bands $[0, V_{IL}]$ and $[V_{IH}, V_{DD}]$. Including finite channel-length modulation $\lambda_n, \lambda_p > 0$ at $V_{\text{in}} = V_{\text{out}} = V_M$, the NMOS and PMOS small-signal transconductances and output conductances are:

$$g_{mn} = \frac{2 I_D}{V_M - V_{tn}}, \qquad g_{mp} = \frac{2 I_D}{V_{DD} - V_M - |V_{tp}|}, \qquad g_{dsn} = \lambda_n I_D, \qquad g_{dsp} = \lambda_p I_D.$$

Applying small-signal KCL at the output node ($g_{mn} v_{\text{in}} + g_{mp} v_{\text{in}} + (g_{dsn} + g_{dsp}) v_{\text{out}} = 0$) cancels $I_D$ and yields the transition-region voltage gain:

$$A_v = \left.\frac{dV_{\text{out}}}{dV_{\text{in}}}\right|_{V_M} = -\frac{g_{mn} + g_{mp}}{g_{dsn} + g_{dsp}} = -\frac{2}{\lambda_n + \lambda_p}\left(\frac{1}{V_M - V_{tn}} + \frac{1}{V_{DD} - V_M - |V_{tp}|}\right).$$

For a symmetric inverter ($V_M = V_{DD}/2$, $V_{tn} = |V_{tp}| = V_t$), this simplifies to $A_v = -\frac{8}{(\lambda_n + \lambda_p)(V_{DD} - 2V_t)}$. With typical long-channel $\lambda_n + \lambda_p \approx 0.2\text{ V}^{-1}$ and $V_{DD} - 2V_t = 1.0\text{ V}$, $|A_v| \approx 40 \gg 1$. Conversely, for an input perturbation $\delta v$ inside $[0, V_{IL}]$, the output perturbation satisfies $|\delta v_{\text{out}}| \le \max_{[0, V_{IL}]} |dV_{\text{out}}/dV_{\text{in}}|\,|\delta v| < |\delta v|$, proving that noise attenuates geometrically across cascaded stages and establishing the physical basis of digital abstraction.

## 5. Quantitative Scaling & Regime Comparison

| CMOS Gate / Logic Topology | Static Rail Levels ($V_{OH}, V_{OL}$) | Static DC Power | Switching Threshold $V_M$ | Worst-Case Width Scaling ($k$ inputs) | Noise Margin & Regenerative Behavior |
| --- | --- | --- | --- | --- | --- |
| Symmetric CMOS inverter ($k_p = k_n$) | $V_{DD},\; 0$ | Near zero (leakage only) | $V_{DD}/2$ | $W_n = 1,\; W_p = \beta$ | Maximum balanced $NM_H = NM_L = (3V_{DD}+2V_t)/8$ |
| Minimum-area CMOS ($W_p = W_n$) | $V_{DD},\; 0$ | Near zero (leakage only) | Shifts below $V_{DD}/2$ | $W_n = 1,\; W_p = 1$ | Asymmetric margins ($NM_L < NM_H$), higher rising delay |
| Pseudo-NMOS / ratioed load | $V_{DD},\; V_{OL} > 0$ | Continuous DC current at `0` | Depends on $\beta_n / \beta_p$ | $1$ PMOS load + PDN | Degraded $NM_L$; static power precludes dense VLSI |
| Static CMOS $k$-input NAND | $V_{DD},\; 0$ | Near zero (leakage only) | Pattern-dependent ($1$ vs $k$ parallel PMOS) | $W_n = k,\; W_p = \beta$ | Compact area ($k + \beta$ per input); preferred wide gate |
| Static CMOS $k$-input NOR | $V_{DD},\; 0$ | Near zero (leakage only) | Shifts down under parallel NMOS | $W_n = 1,\; W_p = k\beta$ | Severe $k\beta$ PMOS area/capacitance penalty for $k > 3$ |

## 6. Worked Example: Noise Margins, Switching Threshold, and 3-Input NOR Sizing

Evaluate a synthetic $V_{DD} = 1.80\text{ V}$ CMOS family with $V_{tn} = |V_{tp}| = 0.40\text{ V}$, $\mu_n/\mu_p = 2.25$, and interface limits $V_{OH} = 1.72\text{ V}$, $V_{IH} = 1.16\text{ V}$, $V_{IL} = 0.64\text{ V}$, $V_{OL} = 0.08\text{ V}$:
1. **Static noise margins:** $NM_H = 1.72 - 1.16 = 0.56\text{ V}$ and $NM_L = 0.64 - 0.08 = 0.56\text{ V}$, yielding $NM_{\min} = 0.560\text{ V}$ and forbidden window width $1.16 - 0.64 = 0.52\text{ V}$.
2. **Inverter threshold under mismatch:** If an inverter is built with equal dimensions $(W/L)_p = (W/L)_n$, then $k_p/k_n = 1/2.25$ and $\sqrt{k_p/k_n} = 1/1.5 = 0.6667$:
   $$V_M = \frac{0.40 + 0.6667(1.80 - 0.40)}{1 + 0.6667} = \frac{1.3333}{1.6667} = 0.800\text{ V},$$
   shifting below $V_{DD}/2 = 0.90\text{ V}$ because the NMOS pull-down dominates.
3. **Worst-case 3-input NOR sizing:** For reference unit NMOS $W_n = 1$ and symmetric inverter PMOS $W_p = 2.25$, a $3$-input NOR gate has three parallel NMOS transistors (each width $1$) and three series PMOS transistors (each width $3 \times 2.25 = 6.75$) so worst-case single-input pull-up resistance matches the unit inverter.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Velocity Saturation (Alpha-Power Law) in Short-Channel Transistors:** Below $\sim 180\text{ nm}$ channel lengths, lateral electric fields saturate carrier drift velocity, changing drain current from quadratic $(V_{GS} - V_t)^2$ to roughly linear $(V_{GS} - V_t)^\alpha$ ($\alpha \approx 1.2\text{–}1.4$). This softens peak transition gain $|A_v|$ and makes $V_M$ less sensitive to $\sqrt{k_n/k_p}$ ratioing than predicted by pure square-law equations.
2. **Body Effect in Series Transistor Stacks:** In a $k$-input NAND pull-down chain, upper NMOS devices sit at nonzero source-to-body voltage $V_{SB} > 0$, raising their threshold voltage via $V_t = V_{t0} + \gamma(\sqrt{|2\phi_F| + V_{SB}} - \sqrt{|2\phi_F|})$. Consequently, top-input transitions switch slower and exhibit a shifted effective trip point relative to bottom-input transitions.
3. **Simultaneous Switching Noise (Ground Bounce) and IR Rail Droop:** Package lead inductance $L_{\text{pkg}}$ produces transient rail voltage spikes $\Delta V = L_{\text{pkg}}\,dI/dt$ when wide parallel output buses switch simultaneously, dynamically shrinking $NM_L$ and $NM_H$ far below DC datasheet margins.
4. **Input-Pattern-Dependent VTC Shifting:** Because a $3$-input NAND has three parallel PMOS pull-up paths, driving all three inputs low together triples effective $k_p$ compared to a single low input—shifting the gate's switching threshold $V_M$ upward during multi-input switching and reducing noise immunity on the low side.

The quadratic current equation omits velocity saturation, channel-length modulation, and subthreshold leakage present in deep-submicron nodes, and $V_{OH}/V_{OL}$ degradation below rails captures resistive drop under synthetic DC load. Foundry PDK simulation, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are excluded.
