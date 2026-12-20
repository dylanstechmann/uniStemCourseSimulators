# Biochemical Assay Conversion: Cheng–Prusoff $K_i$, Tight-Binding Morrison Equation, and Target Residence Time

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Converting $\text{IC}_{50}$ to Intrinsic $K_i$ and Kinetic Regimes

Biochemical assays routinely report $\text{IC}_{50}$, the total inhibitor concentration reducing enzymatic rate or radioligand signal by $50\%$. Unlike intrinsic dissociation constant $K_i$ (or $K_d$), $\text{IC}_{50}$ shifts with competing substrate ratio $[S]/K_m$, inhibition mode, enzyme concentration $[E]_T$ under tight binding, and pre-incubation time for slow-onset ligands. Comparing unnormalized $\text{IC}_{50}$ values across assay conditions generates artificial SAR trends.

In the dilute rapid-equilibrium limit ($[E]_T \ll K_i^{\text{app}}$), **Cheng–Prusoff equations** recover intrinsic $K_i$ across competitive ($K_i = \text{IC}_{50}/(1 + [S]/K_m)$), uncompetitive ($K_i' = \text{IC}_{50}/(1 + K_m/[S])$), and noncompetitive ($\text{IC}_{50} = K_i$) mechanisms. Once $K_i^{\text{app}}$ approaches $[E]_T$, stoichiometric depletion enforces the **Morrison tight-binding quadratic equation** and an assay floor at $[E]_T / 2$. Independently, because $K_d = k_{\text{off}}/k_{\text{on}}$ combines association and dissociation kinetics, **target residence time** $\tau = 1/k_{\text{off}}$ controls sustained engagement in open biological compartments.

## 2. First-Principles Derivations

### 2.1 Exact Cheng–Prusoff Relations Across Reversible Mechanisms

Consider a general mixed inhibitor binding free enzyme $E$ ($K_i = [E][I]/[EI]$) and enzyme–substrate complex $ES$ ($K_i' = [ES][I]/[ESI]$), with Michaelis constant $K_m = [E][S]/[ES]$ and catalytic velocity $v_i = k_{\text{cat}}[ES]$. Enzyme mass conservation gives:

$$[E]_T = [E] + [ES] + [EI] + [ESI] = [ES]\left[\frac{K_m}{[S]}\left(1 + \frac{[I]}{K_i}\right) + \left(1 + \frac{[I]}{K_i'}\right)\right].$$

Normalizing inhibited rate $v_i$ by uninhibited velocity $v_0 = V_{\max}[S]/(K_m + [S])$ under negligible depletion ($[I] \approx [I]_T$) yields:

$$\frac{v_i}{v_0} = \frac{K_m + [S]}{K_m\!\left(1 + \dfrac{[I]}{K_i}\right) + [S]\!\left(1 + \dfrac{[I]}{K_i'}\right)} = \frac{1}{1 + \dfrac{[I]}{K_i^{\text{app}}}}, \qquad K_i^{\text{app}} = \frac{K_m + [S]}{\dfrac{K_m}{K_i} + \dfrac{[S]}{K_i'}}.$$

Setting $v_i / v_0 = 1/2$ defines $\text{IC}_{50} = K_i^{\text{app}}$, immediately yielding the three **Cheng–Prusoff limits**:
1. **Competitive ($K_i' \to \infty$):** $\text{IC}_{50} = K_i(1 + [S]/K_m) \iff K_i = \text{IC}_{50} / (1 + [S]/K_m)$.
2. **Uncompetitive ($K_i \to \infty$):** $\text{IC}_{50} = K_i'(1 + K_m/[S]) \iff K_i' = \text{IC}_{50} / (1 + K_m/[S])$.
3. **Pure noncompetitive ($K_i' = K_i$):** $\text{IC}_{50} = K_i$, invariant to $[S]/K_m$.

Varying $[S]/K_m$ therefore separates competitive (upward shift), uncompetitive (downward shift), and noncompetitive (flat) modes cleanly.

### 2.2 Tight-Binding Morrison Quadratic Equation Under Enzyme Depletion

When $K_i^{\text{app}} \lesssim 10\,[E]_T$, inhibitor bound to enzyme is no longer negligible. Letting $[E]_{\text{act}} = [E] + [ES]$ and $x \equiv [E]_{\text{inh}} = [EI] + [ESI]$, the exact apparent equilibrium between active and inhibited enzyme pools is:

$$\frac{[E]_{\text{act}}\,[I]_{\text{free}}}{[E]_{\text{inh}}} = K_i^{\text{app}} = \frac{K_m + [S]}{\dfrac{K_m}{K_i} + \dfrac{[S]}{K_i'}}.$$

Substituting exact mass conservation $[E]_{\text{act}} = [E]_T - x$ and $[I]_{\text{free}} = [I]_T - x$ gives $([E]_T - x)\,([I]_T - x) = K_i^{\text{app}} x$, which expands into the quadratic equation:

$$x^2 - \left([E]_T + [I]_T + K_i^{\text{app}}\right) x + [E]_T [I]_T = 0.$$

Selecting the unique physical root ($x \le \min([E]_T, [I]_T)$) and using $v_i / v_0 = 1 - x / [E]_T$ yields the exact **Morrison tight-binding equation**:

$$\frac{v_i}{v_0} = 1 - \frac{\left([E]_T + [I]_T + K_i^{\text{app}}\right) - \sqrt{\left([E]_T + [I]_T + K_i^{\text{app}}\right)^2 - 4[E]_T [I]_T}}{2[E]_T}.$$

Inverting the mass balance for total inhibitor $[I]_\alpha$ giving fractional inhibition $\alpha = x / [E]_T = 1 - v_i/v_0$ yields $[I]_{\text{free}} = K_i^{\text{app}}\,\alpha/(1 - \alpha)$, hence:

$$[I]_\alpha = \frac{\alpha}{1 - \alpha}\,K_i^{\text{app}} + \alpha\,[E]_T.$$

Evaluating at $\alpha = 0.50$ proves the **tight-binding $\text{IC}_{50}$ floor**:

$$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2} = K_i\left(1 + \frac{[S]}{K_m}\right) + \frac{[E]_T}{2} \quad (\text{competitive}).$$

Even as $K_i^{\text{app}} \to 0$, $\text{IC}_{50}$ cannot drop below $[E]_T / 2$. Evaluating the exact $10\%\text{–}90\%$ concentration span ratio from $[I]_\alpha$ demonstrates why tight-binding curves appear anomalously steep:

$$\frac{[I]_{0.90}}{[I]_{0.10}} = \frac{9\,K_i^{\text{app}} + 0.90\,[E]_T}{\frac{1}{9}\,K_i^{\text{app}} + 0.10\,[E]_T} = \frac{81 + 8.1\,([E]_T / K_i^{\text{app}})}{1 + 0.9\,([E]_T / K_i^{\text{app}})}.$$

In the classical dilute limit ($[E]_T / K_i^{\text{app}} \to 0$), this ratio equals $81$ (corresponding to an ideal Hill slope $n_H = 1.0$). In the stoichiometric titration wall ($[E]_T / K_i^{\text{app}} \gg 1$), the span collapses to $8.1 / 0.9 = 9.0$ (apparent Hill slope $n_H = \log(81)/\log(9) = 2.0$), mimicking cooperative aggregation unless distinguished by $[E]_T$ dilution and detergent controls.

### 2.3 Target Residence Time ($\tau = 1 / k_{\text{off}}$) and Open-System Engagement Decay

For one-step binding $E + I \underset{k_{\text{off}}}{\overset{k_{\text{on}}}{\rightleftharpoons}} E\cdot I$ ($K_d = k_{\text{off}} / k_{\text{on}}$), fractional occupancy $\theta(t) = [EI]\!(t) / [E]_T$ satisfies:

$$\frac{d\theta}{dt} = k_{\text{on}}[I]\!(t)\,\left(1 - \theta(t)\right) - k_{\text{off}}\,\theta(t).$$

Following rapid washout ($[I]\!(t) = 0$) from initial occupancy $\theta_0$, integrating $d\theta/dt = -k_{\text{off}}\,\theta$ yields exponential engagement decay with mean **residence time** $\tau$ and dissociation half-life $t_{1/2,\text{off}}$:

$$\theta(t) = \theta_0\,e^{-k_{\text{off}} t} = \theta_0\,e^{-t / \tau}, \qquad \tau = \frac{1}{k_{\text{off}}}, \qquad t_{1/2,\text{off}} = \frac{\ln 2}{k_{\text{off}}} = 0.69315\,\tau.$$

For two-step induced fit $E + I \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} EI \underset{k_{-2}}{\overset{k_2}{\rightleftharpoons}} EI^*$ ($k_2 \gg k_{-2}$), steady-state partitioning of $EI$ yields overall affinity and effective residence time:

$$K_d^* = \frac{K_d}{1 + k_2 / k_{-2}}, \qquad k_{\text{off}}^{\text{eff}} = \frac{k_{-1}\,k_{-2}}{k_{-1} + k_2 + k_{-2}}, \qquad \tau_{\text{eff}} \approx \frac{1}{k_{-2}}\left(1 + \frac{k_2}{k_{-1}}\right).$$

In an open compartment where unbound ligand clears as $[I]\!(t) = I_0 e^{-k_{\text{el}} t}$ ($\tau_{\text{el}} = 1/k_{\text{el}}$), the dimensionless Copeland ratio $\tau / \tau_{\text{el}} = k_{\text{el}} / k_{\text{off}}$ determines whether occupancy tracks instantaneous free ligand ($\tau \ll \tau_{\text{el}}$) or persists after ligand clearance ($\tau \gg \tau_{\text{el}}$).

## 3. Quantitative Scaling & Regime Comparison

| Assay / Kinetic Regime | Dimensionless Control Parameter | Governing Relation | Diagnostic Experimental Signature |
| --- | --- | --- | --- |
| Competitive Cheng–Prusoff | $[E]_T / K_i^{\text{app}} \ll 0.1$ | $\text{IC}_{50} = K_i(1 + [S]/K_m)$ | Linear upward shift with $[S]/K_m$; intercept $= K_i$ |
| Uncompetitive Cheng–Prusoff | $[E]_T / K_i^{\text{app}} \ll 0.1$ | $\text{IC}_{50} = K_i'(1 + K_m/[S])$ | $\text{IC}_{50}$ decreases as $[S]/K_m$ rises; asymptote $= K_i'$ |
| Noncompetitive Cheng–Prusoff | $K_i = K_i'$, $[E]_T \ll K_i$ | $\text{IC}_{50} = K_i$ | Flat $\text{IC}_{50}$ across $[S]/K_m$; $V_{\max}$ drops, $K_m$ fixed |
| Morrison tight-binding floor | $[E]_T / K_i^{\text{app}} \gtrsim 1$ | $\text{IC}_{50} = K_i^{\text{app}} + [E]_T/2$ | Linear $\text{IC}_{50}$ vs. $[E]_T$ (slope $0.5$); $\text{IC}_{90}/\text{IC}_{10} \to 9$ |
| Rapid-equilibration open system | $\tau / \tau_{\text{el}} \ll 1$ | $\theta(t) \approx \dfrac{[I]\!(t)}{[I]\!(t) + K_d}$ | Occupancy tracks free $[I]\!(t)$ with zero hysteresis |
| Residence-time-driven system | $\tau / \tau_{\text{el}} \gg 1$ | $\theta(t) \approx \theta_0\,e^{-t/\tau}$ | Engagement outlasts free clearance; slow jump-dilution recovery |

## 4. Worked Example: Cheng–Prusoff, Morrison Tight Binding, and Residence Time

Consider a synthetic competitive inhibitor with $\text{IC}_{50} = 150\text{ nM}$ at $[S] = 4.0\,K_m$ in a dilute assay ($[E]_T = 0.20\text{ nM}$) and $k_{\text{on}} = 1.50 \times 10^6\text{ M}^{-1}\text{s}^{-1}$:

1. **Intrinsic $K_i$:** $K_i = 150 / (1 + 4.0) = 30.0\text{ nM}$.
2. **Dissociation rate and residence time** ($K_d \approx K_i = 3.00 \times 10^{-8}\text{ M}$):
   $$k_{\text{off}} = (1.50 \times 10^6)(3.00 \times 10^{-8}) = 0.0450\text{ s}^{-1}, \qquad \tau = \frac{1}{0.0450} = 22.2\text{ s}, \qquad t_{1/2,\text{off}} = 15.4\text{ s}.$$
3. **Morrison check at $[E]_T = 20.0\text{ nM}$, $[S] = K_m$ ($K_i^{\text{app}} = 60.0\text{ nM}$, $[I]_T = 40.0\text{ nM}$):**
   $$\frac{v_i}{v_0} = 1 - \frac{(20 + 40 + 60) - \sqrt{120^2 - 4(20)(40)}}{40} = 1 - \frac{120 - 105.830}{40} = 0.6458.$$
4. **Inverting tight-binding $\text{IC}_{50}$:** If an optimized analog measures $\text{IC}_{50} = 19.6\text{ nM}$ at $[E]_T = 16.0\text{ nM}$ and $[S] = 3.0\,K_m$, subtracting $[E]_T/2 = 8.0\text{ nM}$ gives $K_i^{\text{app}} = 11.6\text{ nM}$ and intrinsic $K_i = 11.6 / 4.0 = 2.90\text{ nM}$ (ignoring depletion would misreport $4.90\text{ nM}$, a $69\%$ error). At $[E]_T / K_i^{\text{app}} = 16.0 / 11.6 = 1.38$, the predicted $10\%\text{–}90\%$ span shrinks from $81$ down to $(81 + 11.17)/(1 + 1.24) = 41.1$-fold.
5. **Open-system residence-time contrast:** If a slow-off analog maintains the same $K_d = 30.0\text{ nM}$ via an induced-fit conformational transition that lowers $k_{\text{off}}$ $100$-fold to $4.50 \times 10^{-4}\text{ s}^{-1}$, its residence time expands to $\tau = 2222\text{ s}$ ($37.0\text{ min}$, $t_{1/2,\text{off}} = 25.7\text{ min}$), sustaining $37\%$ target occupancy after $37\text{ min}$ of complete washout whereas the rapid-off parent drops below $10^{-40}$ in the same interval.

## 5. Model Breakdown & Experimental Confounders

- **Slow-onset equilibration lag:** When $t_{1/2,\text{off}}$ exceeds pre-incubation duration, $k_{\text{obs}} = k_{\text{on}}[I] + k_{\text{off}}$ lags at low $[I]$, causing $\text{IC}_{50}$ to drift downward with time and underestimating true potency unless progress curves are fit.
- **Active-site enzyme calibration:** Nominal protein mass overstates active $[E]_T$ whenever enzyme is partially denatured; stoichiometric titration with an ultra-tight reference probe is required for accurate Morrison fits.
- **Local rebinding and target turnover:** Diffusion-restricted compartments allow rapid rebinding that extends apparent residence time above SPR $1/k_{\text{off}}$, whereas fast intracellular protein degradation ($k_{\text{deg,target}}$) caps effective engagement at $\tau_{\text{eff}}^{-1} \ge k_{\text{off}} + k_{\text{deg,target}}$.
- **Substrate depletion:** Consuming $> 10\%$ substrate mid-assay lowers effective $[S]/K_m$ and biases Cheng–Prusoff conversion factors.

All parameters above are nonclinical biochemical models excluding human dosing, clinical pharmacology, or regulatory claims.
