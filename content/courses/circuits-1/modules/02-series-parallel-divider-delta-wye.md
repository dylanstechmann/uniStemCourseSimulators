# Resistive Reduction, Loaded Voltage/Current Dividers, and Delta-Wye Transformations

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Series and Parallel Equivalent Resistance

Resistive reduction replaces subnetworks composed purely of linear two-terminal ohmic resistors ($v_k = R_k i_k$ or $i_k = G_k v_k$, with $G_k = 1/R_k > 0$) by a single equivalent resistance $R_{\text{eq}}$ preserving the external port $v$–$i$ relation. When $M$ resistors are connected in **series** (zero intermediate node taps, forcing identical current $i$ through every branch), KVL sums their voltage drops so resistances add:

$$R_{\text{eq,ser}} = \sum_{k=1}^{M} R_k.$$

When $M$ resistors are connected in **parallel** (sharing the exact same node pair, forcing identical terminal voltage $v$), KCL sums their branch currents through Ohm's law so conductances add:

$$G_{\text{eq,par}} = \sum_{k=1}^{M} G_k, \qquad R_{\text{eq,par}} = \left(\sum_{k=1}^{M} \frac{1}{R_k}\right)^{-1}.$$

For two parallel positive resistors $R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}$, the equivalent resistance is always strictly smaller than $\min(R_1, R_2)$ because adding any positive parallel conductance provides an additional current pathway at fixed voltage.

## 2. Loaded Voltage and Current Dividers

An unloaded two-resistor voltage divider across source $V_s$ places $R_1$ in series with $R_2$, producing open-circuit output $v_{\text{oc}} = V_s \frac{R_2}{R_1 + R_2}$. Attaching a finite load resistor $R_L$ in parallel with $R_2$ reduces the lower-branch resistance to $R_{2,\text{eff}} = R_2 \parallel R_L = \frac{R_2 R_L}{R_2 + R_L}$, pulling the loaded terminal voltage downward to

$$v_L = V_s \frac{R_2 \parallel R_L}{R_1 + (R_2 \parallel R_L)} = V_s \frac{R_2 R_L}{R_1 R_2 + R_1 R_L + R_2 R_L}.$$

Dually, when an ideal current source $I_s$ drives two parallel conductances $G_1$ and $G_2$, the branch currents partition directly by conductance (inversely by resistance):

$$i_1 = I_s \frac{G_1}{G_1 + G_2} = I_s \frac{R_2}{R_1 + R_2}, \qquad i_2 = I_s \frac{G_2}{G_1 + G_2} = I_s \frac{R_1}{R_1 + R_2}.$$

## 3. First-Principles Derivation: Resistance-Conductance Duality, Divider Output Impedance, and Kennelly $\Delta$–Y Equivalence

### 3.1 Exact Series-Parallel Conductance Duality

Consider $M$ resistors in series carrying common current $i$ across total voltage $v = \sum_{k=1}^M v_k$. Substituting $v_k = R_k i$ gives $v = \left(\sum_{k=1}^M R_k\right)i$, so $R_{\text{eq}} = \sum R_k$ and $G_{\text{eq}} = \left(\sum G_k^{-1}\right)^{-1}$. Now swap voltage and current ($v \leftrightarrow i$), KVL and KCL, and resistance and conductance ($R_k \leftrightarrow G_k$): $M$ parallel branches sharing common voltage $v$ draw total current $i = \sum_{k=1}^M i_k = \left(\sum_{k=1}^M G_k\right)v$, yielding $G_{\text{eq}} = \sum G_k$ and $R_{\text{eq}} = \left(\sum R_k^{-1}\right)^{-1}$. Furthermore, for two parallel resistors, power splits directly by conductance:

$$p_1 = v^2 G_1 = P_{\text{tot}}\frac{G_1}{G_1 + G_2} = P_{\text{tot}}\frac{R_2}{R_1 + R_2},$$

whereas for two series resistors, power splits directly by resistance: $p_1 = i^2 R_1 = P_{\text{tot}} \frac{R_1}{R_1 + R_2}$.

### 3.2 Loaded Voltage/Current Divider Output Impedance and Fractional Droop

Divide numerator and denominator of the loaded voltage divider formula by $(R_1 + R_2)$:

$$v_L = V_s\,\frac{\frac{R_2}{R_1 + R_2}\,R_L}{\frac{R_1 R_2}{R_1 + R_2} + R_L} = v_{\text{oc}}\,\frac{R_L}{R_{\text{out}} + R_L}, \qquad R_{\text{out}} = R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}.$$

This factorization reveals that a loaded voltage divider behaves identically to its open-circuit voltage $v_{\text{oc}}$ in series with an effective **divider output impedance** $R_{\text{out}} = R_1 \parallel R_2$! Defining the fractional **loading droop** $\epsilon_{\text{load}}$ as the relative drop below $v_{\text{oc}}$ immediately gives a closed-form sizing law:

$$\epsilon_{\text{load}} \equiv \frac{v_{\text{oc}} - v_L}{v_{\text{oc}}} = 1 - \frac{R_L}{R_{\text{out}} + R_L} = \frac{R_{\text{out}}}{R_{\text{out}} + R_L} \iff R_L = R_{\text{out}}\left(\frac{1 - \epsilon_{\text{load}}}{\epsilon_{\text{load}}}\right).$$

To hold loading droop below $1\%$, the attached load must satisfy $R_L \ge 99\,R_{\text{out}}$—not merely $R_L \gg R_2$! Note that for a fixed divider ratio $\alpha = R_2/(R_1 + R_2)$, $R_{\text{out}} = \alpha(1 - \alpha)(R_1 + R_2)$ is maximized at $\alpha = 0.5$ ($R_1 = R_2$), where $R_{\text{out}} = R_2 / 2$.

By exact duality, placing a finite series load resistance $R_L$ in series with the output branch $G_2$ of a two-branch current divider ($I_s$ feeding parallel $G_1$ and $G_2$, so unloaded short-circuit output current is $i_{\text{sc}} = I_s \frac{G_2}{G_1 + G_2}$) yields a reduced branch conductance $G_{2,\text{eff}} = \frac{G_2}{1 + G_2 R_L}$ and loaded output current

$$i_L = I_s\,\frac{G_{2,\text{eff}}}{G_1 + G_{2,\text{eff}}} = I_s\,\frac{G_2}{G_1 + G_2 + G_1 G_2 R_L} = i_{\text{sc}}\,\frac{1}{1 + G_{\text{out}} R_L} = i_{\text{sc}}\,\frac{R_{\text{shunt}}}{R_{\text{shunt}} + R_L},$$

where the effective parallel output conductance is $G_{\text{out}} = \frac{G_1 G_2}{G_1 + G_2} = (R_1 + R_2)^{-1}$ (so $R_{\text{shunt}} = R_1 + R_2$). Thus, a stiff current divider requires $R_L \ll R_1 + R_2$, the exact dual of $R_L \gg R_1 \parallel R_2$.

### 3.3 Exact Three-Terminal Kennelly ($\Delta \leftrightarrow \text{Y}$) Equivalence Proof

Bridge and lattice networks contain three-terminal resistor triangles ($\Delta$, branches $R_{ab}, R_{bc}, R_{ca}$ connecting terminals $a, b, c$) or stars (Y, branches $R_a, R_b, R_c$ radiating from an internal node $o$ to $a, b, c$) that resist series-parallel reduction. A three-terminal linear resistive network is completely determined at its external terminals by its $2 \times 2$ symmetric port resistance matrix (three independent scalar parameters). Consequently, a $\Delta$ and a Y network are externally indistinguishable for *all* external excitations if and only if the three pairwise resistances measured between each terminal pair with the third terminal open-circuited match identically:

$$R_a + R_b = R_{ab} \parallel (R_{bc} + R_{ca}) = \frac{R_{ab}(R_{bc} + R_{ca})}{S},$$

$$R_b + R_c = R_{bc} \parallel (R_{ca} + R_{ab}) = \frac{R_{bc}(R_{ca} + R_{ab})}{S},$$

$$R_c + R_a = R_{ca} \parallel (R_{ab} + R_{bc}) = \frac{R_{ca}(R_{ab} + R_{bc})}{S},$$

where $S \equiv R_{ab} + R_{bc} + R_{ca}$ is the triangle perimeter sum. To isolate $R_a$, add the first and third equations and subtract the second:

$$2 R_a = \frac{R_{ab} R_{bc} + R_{ab} R_{ca} + R_{ca} R_{ab} + R_{ca} R_{bc} - R_{bc} R_{ca} - R_{bc} R_{ab}}{S} = \frac{2 R_{ab} R_{ca}}{S}.$$

Dividing by $2$ and applying cyclic permutation of $(a, b, c)$ proves the exact **Kennelly $\Delta \to \text{Y}$ transformation**:

$$R_a = \frac{R_{ab} R_{ca}}{R_{ab} + R_{bc} + R_{ca}}, \qquad R_b = \frac{R_{ab} R_{bc}}{R_{ab} + R_{bc} + R_{ca}}, \qquad R_c = \frac{R_{bc} R_{ca}}{R_{ab} + R_{bc} + R_{ca}}.$$

To invert ($\text{Y} \to \Delta$), form the symmetric sum of pairwise products $P_Y \equiv R_a R_b + R_b R_c + R_c R_a$ directly from the $\Delta \to \text{Y}$ expressions:

$$P_Y = \frac{R_{ab}^2 R_{bc} R_{ca} + R_{ab} R_{bc}^2 R_{ca} + R_{ab} R_{bc} R_{ca}^2}{S^2} = \frac{R_{ab} R_{bc} R_{ca}\,(R_{ab} + R_{bc} + R_{ca})}{S^2} = \frac{R_{ab} R_{bc} R_{ca}}{S}.$$

Dividing $P_Y$ by $R_c = R_{bc} R_{ca} / S$ immediately cancels $R_{bc}, R_{ca}$, and $S$ to recover $R_{ab}$, establishing the exact **$\text{Y} \to \Delta$ transformation**:

$$R_{ab} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_c}, \qquad R_{bc} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_a}, \qquad R_{ca} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_b}.$$

Setting $R_{ab} = R_{bc} = R_{ca} = R_\Delta$ immediately yields the balanced identity $R_Y = R_\Delta / 3 \iff R_\Delta = 3 R_Y$. Crucially, while external terminal voltages, external terminal currents, and *total* power entering the three-terminal block are strictly invariant under $\Delta \leftrightarrow \text{Y}$, the internal topology and individual internal resistor dissipations are *not* identical (e.g., if terminals $a$ and $b$ are at equal potential while $c$ differs, $R_{ab}$ in $\Delta$ carries zero current and dissipates zero power, whereas all three legs of the Y carry nonzero current).

## 4. Quantitative Scaling and Regime Comparison

| Resistive Topology / Loading Regime | Key Ratio Parameter | Voltage / Current Transfer | Loading Error or Scaling Law | Practical Design Interpretation |
| --- | --- | --- | --- | --- |
| Stiff voltage divider | $R_L / R_{\text{out}} \ge 100$ | $v_L \approx v_{\text{oc}}$ | $\epsilon_{\text{load}} \le 0.99\%$ | Good passive reference bias; high quiescent divider current |
| Moderately loaded divider | $R_L / R_{\text{out}} = 10$ | $v_L = 0.909\,v_{\text{oc}}$ | $\epsilon_{\text{load}} = 9.09\%$ | Noticeable sag; consider op-amp unity-gain buffer |
| Matched divider port | $R_L / R_{\text{out}} = 1$ | $v_L = 0.500\,v_{\text{oc}}$ | $\epsilon_{\text{load}} = 50.0\%$ | Maximizes load power; unsuitable for voltage regulation |
| Heavy shunt loading | $R_L / R_{\text{out}} \ll 1$ | $v_L \approx v_{\text{oc}}(R_L / R_{\text{out}})$ | $\epsilon_{\text{load}} \to 100\%$ | Approaches Norton short-circuit current $v_{\text{oc}} / R_{\text{out}}$ |
| Balanced $\Delta \leftrightarrow \text{Y}$ | $R_{ab} = R_{bc} = R_{ca} = R_\Delta$ | $R_Y = R_\Delta / 3$ | Exact external invariance | Factor-of-3 resistance scaling; internal power differs |
| Unbalanced bridge with $\Delta$–Y | $R_{Ta} R_{bB} \neq R_{Tb} R_{aB}$ | Nonzero cross-current in $R_{ab}$ | $R_{TB} = R_T + [(R_a + R_{aB}) \parallel (R_b + R_{bB})]$ | Collapses 5-resistor non-series/parallel bridge analytically |

## 5. Worked Example: Bridge Reduction via $\Delta$–Y

Consider a synthetic unbalanced bridge connected between top node $T$ and bottom node $B$, with upper $\Delta$ formed by $R_{Ta} = 30.0\ \Omega$, $R_{Tb} = 60.0\ \Omega$, and horizontal bridge resistor $R_{ab} = 10.0\ \Omega$, while lower legs $R_{aB} = 40.0\ \Omega$ and $R_{bB} = 20.0\ \Omega$ connect nodes $a$ and $b$ to $B$.

1. **Verify non-balance:** $R_{Ta} R_{bB} = 30.0 \times 20.0 = 600\ \Omega^2 \neq R_{Tb} R_{aB} = 60.0 \times 40.0 = 2400\ \Omega^2$, so $R_{ab}$ carries nonzero current and cannot be deleted or shorted.
2. **Convert the upper $\Delta$ ($T, a, b$) to a Y** with triangle sum $S = 30.0 + 60.0 + 10.0 = 100.0\ \Omega$:
   $$R_T = \frac{30.0 \times 60.0}{100.0} = 18.0\ \Omega, \qquad R_a = \frac{30.0 \times 10.0}{100.0} = 3.00\ \Omega, \qquad R_b = \frac{60.0 \times 10.0}{100.0} = 6.00\ \Omega.$$
3. **Combine series and parallel branches below star center $O$:**
   - Left leg from $O$ to $B$: $R_{\text{left}} = R_a + R_{aB} = 3.00 + 40.0 = 43.0\ \Omega$.
   - Right leg from $O$ to $B$: $R_{\text{right}} = R_b + R_{bB} = 6.00 + 20.0 = 26.0\ \Omega$.
   - Parallel combination: $R_{OB} = \frac{43.0 \times 26.0}{43.0 + 26.0} = \frac{1118}{69.0} = 16.203\ \Omega$.
4. **Total resistance across $T$–$B$:** $R_{TB} = R_T + R_{OB} = 18.0 + 16.203 = 34.203\ \Omega$. Because nodes $T$, $a$, $b$, and $B$ retain their exact external voltages, individual currents and powers in the untouched lower legs $R_{aB}$ and $R_{bB}$ are preserved exactly, whereas currents inside $R_{Ta}, R_{Tb}, R_{ab}$ must be recovered back in the original $\Delta$ using the solved potentials $e_T, e_a, e_b$.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Finite instrument input resistance loading high-impedance dividers:** Probing a $1.00\text{ M}\Omega / 1.00\text{ M}\Omega$ divider ($R_{\text{out}} = 500\text{ k}\Omega$) with a standard $10.0\text{ M}\Omega$ digital multimeter introduces a systematic $\epsilon_{\text{load}} = 0.50 / 10.50 = 4.76\%$ downward bias even when the divider itself is nominally "unloaded."
2. **Contact and lead resistance on low-ohm shunts:** Two-wire bench measurements of a $0.10\ \Omega$ current-sense resistor easily include $0.05\text{–}0.20\ \Omega$ of clip-lead and contact resistance, causing $50\%\text{–}200\%$ errors unless four-wire Kelvin sensing separates current-forcing and voltage-sensing paths.
3. **Self-heating and temperature coefficient of resistance (TCR):** Real resistors drift as $R(T) = R_0\,[1 + \alpha_{\text{TCR}}(T - T_0)]$. Unequal Joule heating across the two legs of a precision divider ($\alpha_{\text{TCR}} \approx 100\text{ ppm/K}$ for thick-film parts) shifts the divider ratio dynamically with applied voltage.
4. **Dependent sources inside a reduced subnetwork:** Series-parallel and $\Delta$–Y rules assume purely passive ohmic branches; if a dependent source's controlling voltage or current lies inside the subnetwork being transformed, reducing that subnetwork destroys the controlling variable and invalidates the equations.

### 6.2 Scope Boundaries

All resistor values and bridge networks above are synthetic, constant-valued linear teaching models. Nonlinear varistor/diode load lines, PCB power-plane thermal management, UL/IEC clearance ratings, mains voltage dividers, and clinical measurement hardware are explicitly out of scope.
