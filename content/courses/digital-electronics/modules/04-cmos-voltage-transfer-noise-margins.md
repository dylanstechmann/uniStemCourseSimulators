# Digital Abstraction, Static Voltage Transfer, and CMOS Complementary Networks

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Voltage Discipline and Static Noise Margins

Analog circuit voltages vary continuously, so digital signaling imposes a contractual partition between driver guarantees and receiver tolerances across supply range $[0, V_{DD}]$. Four threshold parameters govern every static logic family:
- $V_{OH}$: minimum voltage guaranteed by a compliant driver when outputting logic `1`.
- $V_{OL}$: maximum voltage guaranteed by a compliant driver when outputting logic `0`.
- $V_{IH}$: minimum voltage accepted by a compliant receiver as valid logic `1`.
- $V_{IL}$: maximum voltage accepted by a compliant receiver as valid logic `0`.

Between $V_{IL}$ and $V_{IH}$ lies the forbidden transition region where output levels are undefined. To restore attenuated signals across cascaded gates despite resistive drops and capacitive coupling, every gate must exhibit voltage gain $|dV_{\text{out}}/dV_{\text{in}}| > 1$ inside the transition band and strictly positive static noise margins:

$$NM_H = V_{OH} - V_{IH} > 0, \qquad NM_L = V_{IL} - V_{OL} > 0, \qquad NM_{\min} = \min(NM_H, NM_L).$$

## 2. Static CMOS Inverter Transfer Curve and Switching Threshold

A complementary metal-oxide-semiconductor (CMOS) inverter places a pull-up PMOS transistor between $V_{DD}$ and $V_{\text{out}}$ in series with a pull-down NMOS transistor between $V_{\text{out}}$ and ground ($\text{GND}$), both driven by $V_{\text{in}}$. When $V_{\text{in}} = 0$, the NMOS is cut off ($V_{GS,n} = 0 < V_{Tn}$) and the PMOS conducts strongly in triode, pulling $V_{\text{out}} = V_{DD}$ with near-zero static current; when $V_{\text{in}} = V_{DD}$, the PMOS cuts off and the NMOS pulls $V_{\text{out}} = 0$. Consequently, rail-to-rail CMOS achieves ideal static levels $V_{OH} = V_{DD}$ and $V_{OL} = 0$.

Using the long-channel quadratic current model ($I_D = \frac{k}{2}(V_{GS} - V_T)^2$ in saturation, where $k_n = \mu_n C_{ox} (W/L)_n$ and $k_p = \mu_p C_{ox} (W/L)_p$), the inverter switching threshold $V_M$ (where $V_{\text{in}} = V_{\text{out}} = V_M$ and both devices saturate) solves $I_{Dn} = I_{Dp}$:

$$V_M = \frac{V_{Tn} + \sqrt{k_p / k_n}\,(V_{DD} - |V_{Tp}|)}{1 + \sqrt{k_p / k_n}}.$$

Because hole mobility $\mu_p$ is roughly $2\text{–}3\times$ lower than electron mobility $\mu_n$, achieving a symmetric threshold $V_M = V_{DD}/2$ (when $V_{Tn} = |V_{Tp}|$) requires sizing the PMOS width-to-length ratio $(W/L)_p = (\mu_n/\mu_p)(W/L)_n$ so that $k_p = k_n$.

## 3. Complementary Pull-Up / Pull-Down Networks and Transistor Sizing

General static CMOS gates construct two dual switch networks between the output node and the rails:
- **Pull-down network (PDN, NMOS):** Series transistors form AND conditions ($A \cdot B$), while parallel transistors form OR conditions ($A + B$). Because the PDN conducts when the output is $0$, every CMOS gate is inherently inverting ($F = \overline{\text{PDN}}$).
- **Pull-up network (PUN, PMOS):** Constructed as the topological dual of the PDN (series $\leftrightarrow$ parallel), guaranteeing that for every static input vector either PUN or PDN conducts—never both simultaneously and never neither.

To ensure worst-case pull-up and pull-down resistances match a reference symmetric inverter (unit NMOS $(W/L)_n = 1$, unit PMOS $(W/L)_p = \beta$, typically $\beta = \mu_n/\mu_p \approx 2$):
- A $k$-input **NAND** places $k$ NMOS devices in series in the PDN (requiring each NMOS width to scale by $k$ to keep series resistance equal to $1$ unit) and $k$ PMOS devices in parallel in the PUN (each stays $\beta$).
- A $k$-input **NOR** places $k$ NMOS devices in parallel (width $1$) and $k$ PMOS devices in series (each PMOS width scales to $k \beta$). This $k \beta$ penalty explains why wide CMOS NOR gates are substantially slower and larger than wide NAND gates.

## 4. Worked Example: Noise Margins, Switching Threshold, and 3-Input NOR Sizing

Evaluate a synthetic $V_{DD} = 1.80\text{ V}$ CMOS family with $V_{Tn} = |V_{Tp}| = 0.40\text{ V}$, $\mu_n/\mu_p = 2.25$, and interface limits $V_{OH} = 1.72\text{ V}$, $V_{IH} = 1.16\text{ V}$, $V_{IL} = 0.64\text{ V}$, $V_{OL} = 0.08\text{ V}$:
1. **Static noise margins:** $NM_H = 1.72 - 1.16 = 0.56\text{ V}$ and $NM_L = 0.64 - 0.08 = 0.56\text{ V}$, yielding $NM_{\min} = 0.560\text{ V}$ and forbidden window width $1.16 - 0.64 = 0.52\text{ V}$.
2. **Inverter threshold under mismatch:** If an inverter is built with equal dimensions $(W/L)_p = (W/L)_n$, then $k_p/k_n = 1/2.25$ and $\sqrt{k_p/k_n} = 1/1.5 = 0.6667$:
   $$V_M = \frac{0.40 + 0.6667(1.80 - 0.40)}{1 + 0.6667} = \frac{1.3333}{1.6667} = 0.800\text{ V},$$
   shifting below $V_{DD}/2 = 0.90\text{ V}$ because the NMOS pull-down dominates.
3. **Worst-case 3-input NOR sizing:** For reference unit NMOS $W_n = 1$ and symmetric inverter PMOS $W_p = 2.25$, a $3$-input NOR gate has three parallel NMOS transistors (each width $1$) and three series PMOS transistors (each width $3 \times 2.25 = 6.75$) so worst-case single-input pull-up resistance matches the unit inverter.

## 5. Model Assumptions and Scope Boundaries

The quadratic current equation omits velocity saturation, channel-length modulation, and subthreshold leakage present in deep-submicron nodes, and $V_{OH}/V_{OL}$ degradation below rails captures resistive drop under synthetic DC load. Foundry PDK simulation is excluded.
