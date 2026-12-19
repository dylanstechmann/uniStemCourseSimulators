# Resistive Reduction, Loaded Voltage/Current Dividers, and Delta-Wye Transformations

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Series and Parallel Equivalent Resistance

When resistors share identical branch current (zero intermediate node tap), KVL sums their voltage drops so $R_{\text{eq}} = \sum_{k} R_k$. When resistors share the exact same node pair, KCL sums their branch currents through Ohm's law $i_k = v / R_k = G_k v$, so conductances add:

$$G_{\text{eq}} = \sum_{k} G_k, \qquad R_{\text{eq}} = \left(\sum_{k} \frac{1}{R_k}\right)^{-1}.$$

For two parallel resistors $R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}$, the equivalent resistance is always strictly smaller than the smallest individual branch resistance.

## 2. Loaded Voltage and Current Dividers

An unloaded two-resistor voltage divider across source $V_s$ places $R_1$ in series with $R_2$, producing open-circuit output $v_{\text{oc}} = V_s \frac{R_2}{R_1 + R_2}$. Attaching a finite load $R_L$ in parallel with $R_2$ reduces the lower-branch resistance to $R_{2,\text{eff}} = R_2 \parallel R_L = \frac{R_2 R_L}{R_2 + R_L}$, shifting the output voltage downward to

$$v_L = V_s \frac{R_2 \parallel R_L}{R_1 + (R_2 \parallel R_L)} = V_s \frac{R_2 R_L}{R_1 R_2 + R_1 R_L + R_2 R_L}.$$

Dividing numerator and denominator by $R_L$ exposes the **loading error**: $v_L$ approaches the unloaded ratio only when $R_L \gg R_1 \parallel R_2$. Dually, when an ideal current source $I_s$ feeds two parallel conductances $G_1$ and $G_2$, the current in branch 1 follows the conductance ratio:

$$i_1 = I_s \frac{G_1}{G_1 + G_2} = I_s \frac{R_2}{R_1 + R_2}.$$

## 3. Three-Terminal Delta-Wye ($\Delta$–Y) Equivalence

Bridge networks and ladder meshes often contain three-terminal resistor triangles ($\Delta$) or stars (Y) that are neither strictly in series nor strictly in parallel. Equating terminal-pair resistances measured between every pair of terminals $(a,b)$, $(b,c)$, and $(c,a)$ with the third terminal open-circuited yields an exact algebraic equivalence:

- **$\Delta \to \text{Y}$ conversion** (given triangle resistors $R_{ab}, R_{bc}, R_{ca}$ opposite nodes $c, a, b$ respectively):
  $$R_a = \frac{R_{ab} R_{ca}}{R_{ab} + R_{bc} + R_{ca}}, \quad R_b = \frac{R_{ab} R_{bc}}{R_{ab} + R_{bc} + R_{ca}}, \quad R_c = \frac{R_{bc} R_{ca}}{R_{ab} + R_{bc} + R_{ca}}.$$
- **$\text{Y} \to \Delta$ conversion** (given star resistors $R_a, R_b, R_c$):
  $$R_{ab} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_c}, \quad R_{bc} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_a}, \quad R_{ca} = \frac{R_a R_b + R_b R_c + R_c R_a}{R_b}.$$

In the balanced special case ($R_{\Delta} = R_{ab} = R_{bc} = R_{ca}$), symmetry gives $R_Y = R_{\Delta} / 3$ and $R_{\Delta} = 3 R_Y$. Note that $\Delta$–Y equivalence preserves only external terminal voltages and currents; internal dissipated power distributes differently inside the transformed subnetwork.

## 4. Worked Example: Bridge Reduction via $\Delta$–Y

Consider a synthetic unbalanced bridge connected between top node $T$ and bottom node $B$, with upper $\Delta$ formed by $R_{Ta} = 30.0\ \Omega$, $R_{Tb} = 60.0\ \Omega$, and horizontal bridge resistor $R_{ab} = 10.0\ \Omega$, while lower legs $R_{aB} = 40.0\ \Omega$ and $R_{bB} = 20.0\ \Omega$ connect nodes $a$ and $b$ to $B$.

1. **Convert the upper $\Delta$ ($T, a, b$) to a Y** with sum $S = 30.0 + 60.0 + 10.0 = 100.0\ \Omega$:
   $$R_T = \frac{30.0 \times 60.0}{100.0} = 18.0\ \Omega, \qquad R_a = \frac{30.0 \times 10.0}{100.0} = 3.00\ \Omega, \qquad R_b = \frac{60.0 \times 10.0}{100.0} = 6.00\ \Omega.$$
2. **Combine series/parallel branches below the star center $O$:**
   - Left branch from $O$ to $B$: $R_{\text{left}} = R_a + R_{aB} = 3.00 + 40.0 = 43.0\ \Omega$.
   - Right branch from $O$ to $B$: $R_{\text{right}} = R_b + R_{bB} = 6.00 + 20.0 = 26.0\ \Omega$.
   - Parallel combination: $R_{OB} = \frac{43.0 \times 26.0}{43.0 + 26.0} = \frac{1118}{69.0} = 16.203\ \Omega$.
3. **Total resistance across $T$–$B$:** $R_{TB} = R_T + R_{OB} = 18.0 + 16.203 = 34.203\ \Omega$.

## 5. Model Assumptions and Scope Boundaries

All resistors are assumed linear, ohmic, and constant-valued, neglecting contact resistance and self-heating temperature rise. Voltage-divider formulas apply strictly to resistive networks without dependent sources inside the reduced subnetwork; active loads require full nodal or Thévenin treatment.
