# Bipolar Junction Transistor Physics, Operating Regions, and Bias Stabilization

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; all device parameters represent idealized pedagogical NPN/PNP transistors.

## 1. Carrier Injection, Operating Regimes, and Early Effect

An NPN bipolar junction transistor (BJT) sandwiches a lightly doped, narrow $p$-type base between a heavily doped $n^+$ emitter and a moderately doped $n$-type collector. Under forward-active bias ($V_{BE} > 0$, $V_{BC} \le 0$ so $V_{CE} \ge V_{CE,\text{sat}}$), electrons injected from emitter to base diffuse across base width $W_B$ and are swept into the collector depletion field. Collector and base currents obey:

$$I_C = I_S e^{V_{BE}/V_T}\left(1 + \frac{V_{CE}}{V_A}\right), \qquad I_B = \frac{I_C}{\beta_F\left(1 + V_{CE}/V_A\right)} \approx \frac{I_C}{\beta_F}, \qquad I_E = I_C + I_B = \frac{\beta_F + 1}{\beta_F} I_C,$$

where $\alpha_F = \beta_F / (\beta_F + 1)$ is the common-base current gain and $V_A$ is the Early voltage modeling base-width modulation as $V_{CE}$ rises. When $V_{BE} < 0.5\text{ V}$, the BJT enters cutoff ($I_C \approx 0$). When both junctions are forward-biased ($V_{BC} > 0$, typically $V_{CE} < V_{CE,\text{sat}} \approx 0.2\text{ V}$), the collector injects holes back into the base, forcing the device into saturation where $I_C < \beta_F I_B$ and incremental collector gain collapses.

## 2. Sensitivity of Simple Fixed-Base Biasing vs. Emitter Degeneration

Biasing a common-emitter stage with a single base resistor $R_B$ from $V_{CC}$ sets $I_B = (V_{CC} - V_{BE})/R_B$, making $I_C = \beta_F I_B$ directly proportional to $\beta_F$. Because unit-to-unit $\beta_F$ easily spans a $2\times$ to $3\times$ range and $V_{BE}$ drifts by $-2\text{ mV/K}$, simple fixed-base bias cannot hold a stable collector Q-point against process or thermal shifts.

Standard four-resistor voltage-divider biasing uses $(R_1, R_2)$ to establish a Thevenin base source $V_{BB} = V_{CC}\frac{R_2}{R_1+R_2}$ and $R_B = R_1 \parallel R_2$, paired with an emitter degeneration resistor $R_E$. Solving the base–emitter KVL loop yields:

$$I_E = \frac{V_{BB} - V_{BE}}{R_E + R_B / (\beta_F + 1)}, \qquad I_C = \frac{\beta_F}{\beta_F + 1} I_E.$$

Making $R_E \gg R_B / (\beta_F + 1)$ desensitizes $I_C$ to $\beta_F$, while choosing $V_{BB} - V_{BE} \gg |\Delta V_{BE}|$ suppresses temperature drift. Note the fundamental bias–headroom trade-off: larger voltage drop $I_E R_E$ stabilizes $I_C$ against thermal runaway, yet reduces the maximum available collector voltage swing before saturation.

## 3. Thermal Stability and Verification Sequence

Every BJT DC analysis must assume forward-active operation, solve for $I_C$ and $V_{CE} = V_{CC} - I_C R_C - I_E R_E$, and explicitly verify $V_{CE} > V_{CE,\text{sat}}$. If the computed $V_{CE} \le 0.2\text{ V}$, the active assumption fails: one must re-solve with $V_{CE} = V_{CE,\text{sat}}$ and check forced $\beta_{\text{forced}} = I_C / I_B < \beta_F$.

## 4. Worked Example: Four-Resistor Bias Stabilization Check

Consider a synthetic NPN BJT biased from $V_{CC} = 12.0\text{ V}$ with $R_1 = 36.0\text{ k}\Omega$, $R_2 = 12.0\text{ k}\Omega$, $R_C = 2.40\text{ k}\Omega$, $R_E = 1.00\text{ k}\Omega$, $V_{BE} = 0.700\text{ V}$, and nominal $\beta_F = 100$:

1. **Thevenin base network:** $V_{BB} = 12.0 \times \frac{12.0}{36.0 + 12.0} = 3.000\text{ V}$ and $R_B = 36.0 \parallel 12.0 = 9.00\text{ k}\Omega$.
2. **Active-mode currents:** $I_E = \frac{3.000 - 0.700}{1.00\text{ k}\Omega + 9.00\text{ k}\Omega / 101} = \frac{2.300}{1.08911\text{ k}\Omega} = 2.1118\text{ mA}$, so $I_C = \frac{100}{101}(2.1118) = 2.0909\text{ mA}$.
3. **Collector–emitter headroom:** $V_{CE} = 12.0 - 2.0909(2.40) - 2.1118(1.00) = 12.0 - 5.0182 - 2.1118 = 4.870\text{ V} > 0.2\text{ V}$ (active verified).
4. **$\beta_F$ sensitivity:** If $\beta_F$ doubles to $200$, $I_C$ rises only to $2.1904\text{ mA}$ ($+4.76\%$ shift for a $+100\%$ $\beta_F$ jump).

## 5. Model Assumptions and Scope Boundaries

This bias formulation neglects base-spreading resistance $r_b$, reverse leakage $I_{CBO}$, and self-heating coupling where $V_{BE}(T_J)$ decreases as $P_D = I_C V_{CE}$ heats the die. High-current power switching devices and thermal-runaway protection circuits with external thermistors are outside the present synthetic model.
