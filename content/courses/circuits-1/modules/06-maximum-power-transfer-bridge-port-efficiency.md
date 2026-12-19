# Maximum Power Transfer, Efficiency Trade-Offs, and Wheatstone Bridge Diagnostics

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Maximum Power Transfer Theorem (DC Resistive Case)

Suppose a linear DC source network reduced to its Thévenin equivalent $(V_{\text{th}}, R_{\text{th}})$ with $R_{\text{th}} > 0$ drives a variable resistive load $R_L \ge 0$. The power delivered to the load is

$$P_L(R_L) = i_L^2 R_L = V_{\text{th}}^2 \frac{R_L}{(R_{\text{th}} + R_L)^2}.$$

Differentiating with respect to $R_L$ yields

$$\frac{dP_L}{dR_L} = V_{\text{th}}^2 \frac{(R_{\text{th}} + R_L)^2 - 2 R_L (R_{\text{th}} + R_L)}{(R_{\text{th}} + R_L)^4} = V_{\text{th}}^2 \frac{R_{\text{th}} - R_L}{(R_{\text{th}} + R_L)^3}.$$

Setting $\frac{dP_L}{dR_L} = 0$ confirms a unique global maximum at **matched load** $R_L = R_{\text{th}}$, where load power reaches

$$P_{L,\text{max}} = \frac{V_{\text{th}}^2}{4 R_{\text{th}}}.$$

Crucially, if instead $R_L$ is fixed and $R_{\text{th}}$ can be varied, $P_L$ is maximized by making $R_{\text{th}} \to 0$ (not $R_{\text{th}} = R_L$).

## 2. Power Transfer vs. Energy Efficiency

Under matched load $R_L = R_{\text{th}}$, the external Thévenin efficiency $\eta_{\text{th}} = \frac{P_L}{P_L + P_{\text{int}}} = \frac{R_L}{R_{\text{th}} + R_L}$ equals exactly $50\%$: half of the Thévenin source power is lost as heat inside $R_{\text{th}}$. Consequently, signal-extraction links (RF receivers, sensor transducers) often target $R_L = R_{\text{th}}$ to maximize weak signal power, whereas power-distribution buses intentionally operate at $R_L \gg R_{\text{th}}$ so that $\eta_{\text{th}} \to 100\%$ and thermal losses remain small. Moreover, $\eta_{\text{th}} = 50\%$ measures loss only in the reduced Thévenin model, not the internal dissipation of the original multi-loop circuit.

## 3. Wheatstone Bridge Balance and Port Thévenin Sensitivity

A Wheatstone bridge places excitation $V_s$ across top and bottom rails, with left voltage divider $(R_1, R_2)$ feeding port terminal $A$ and right voltage divider $(R_3, R_4)$ feeding port terminal $B$. The open-circuit bridge voltage is

$$v_{AB} = V_s \left(\frac{R_2}{R_1 + R_2} - \frac{R_4}{R_3 + R_4}\right),$$

which vanishes (**null balance**) if and only if $R_1 R_4 = R_2 R_3$. Seen from port $(A, B)$ with $V_s$ shorted, the Thévenin resistance across the detector terminals is

$$R_{\text{th},AB} = (R_1 \parallel R_2) + (R_3 \parallel R_4).$$

When a detector or load resistor $R_D$ bridges $A$ and $B$, the loaded bridge current is immediately $i_D = v_{AB} / (R_{\text{th},AB} + R_D)$ without re-solving four-node KCL equations.

## 4. Worked Example: Unbalanced Bridge Power Delivery

A Wheatstone bridge powered by $V_s = 12.0\text{ V}$ uses $R_1 = 100\ \Omega$, $R_2 = 150\ \Omega$, $R_3 = 200\ \Omega$, and $R_4 = 100\ \Omega$.

1. **Open-circuit bridge voltage:**
   $$V_{\text{th}} = 12.0\left(\frac{150}{100 + 150} - \frac{100}{200 + 100}\right) = 12.0\left(0.600 - \frac{1}{3}\right) = 3.20\text{ V}.$$
2. **Thévenin port resistance:**
   $$R_{\text{th}} = (100 \parallel 150) + (200 \parallel 100) = 60.0 + 66.667 = 126.67\ \Omega.$$
3. **Maximum deliverable power to a matched detector $R_D = 126.67\ \Omega$:**
   $$P_{\text{max}} = \frac{(3.20)^2}{4(126.67)} = \frac{10.24}{506.67} = 0.02021\text{ W} = 20.21\text{ mW}.$$

## 5. Model Assumptions and Scope Boundaries

Maximum power transfer assumes $R_{\text{th}} > 0$. If dependent-source feedback produces $R_{\text{th}} \le 0$, passive load power can grow unboundedly in the linear model until physical power-supply rails saturate.
