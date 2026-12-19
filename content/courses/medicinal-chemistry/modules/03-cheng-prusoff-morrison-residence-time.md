# Biochemical Assay Conversion: Cheng–Prusoff $K_i$, Tight-Binding Morrison Equation, and Target Residence Time

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Converting $\text{IC}_{50}$ to Intrinsic $K_i$: Cheng–Prusoff Relations

Concentration-response assays routinely report $\text{IC}_{50}$, the inhibitor concentration reducing enzymatic rate or radioligand signal by $50\%$. Unlike thermodynamic $K_i$ (or $K_d$), $\text{IC}_{50}$ depends directly on competing substrate concentration $[S]$ relative to the Michaelis constant $K_m$ and on binding mechanism:
- **Pure competitive inhibition** (inhibitor binds free enzyme $E$ only):
  $$K_i = \frac{\text{IC}_{50}}{1 + \frac{[S]}{K_m}}.$$
  Higher substrate $[S]/K_m$ competitively shifts $\text{IC}_{50}$ upward above $K_i$.
- **Pure uncompetitive inhibition** (inhibitor binds $E\cdot S$ complex only):
  $$K_i' = \frac{\text{IC}_{50}}{1 + \frac{K_m}{[S]}},$$
  where increasing $[S]$ lowers $\text{IC}_{50}$ toward $K_i'$.
- **Pure noncompetitive inhibition** ($K_i = K_i'$): $\text{IC}_{50} = K_i$, independent of $[S]/K_m$.

Comparing $\text{IC}_{50}$ values across assays run at different $[S]/K_m$ ratios without Cheng–Prusoff normalization creates illusory SAR trends.

## 2. Tight-Binding Depletion and the Morrison Equation

Cheng–Prusoff assumes negligible inhibitor depletion ($[I]_{\text{free}} \approx [I]_T$), which breaks down once $K_i^{\text{app}}$ approaches or drops below total enzyme concentration $[E]_T$. No inhibitor can achieve $50\%$ inhibition below $[E]_T/2$ because at least half of the enzyme molecules must be stoichiometrically titrated. Solving exact mass balance ($[E]_T = [E] + [E\cdot I]$, $[I]_T = [I] + [E\cdot I]$) gives the **Morrison tight-binding quadratic equation** for fractional residual velocity $v_i / v_0$:

$$\frac{v_i}{v_0} = 1 - \frac{([E]_T + [I]_T + K_i^{\text{app}}) - \sqrt{([E]_T + [I]_T + K_i^{\text{app}})^2 - 4[E]_T[I]_T}}{2[E]_T},$$

where $K_i^{\text{app}} = K_i(1 + [S]/K_m)$ for a competitive tight binder. Setting $v_i/v_0 = 0.50$ yields the tight-binding assay floor:

$$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2}.$$

## 3. Target Residence Time ($\tau = 1/k_{\text{off}}$)

Equilibrium affinity $K_d = k_{\text{off}} / k_{\text{on}}$ combines association rate $k_{\text{on}}$ (bounded physically by diffusion near $10^7\text{–}10^9\text{ M}^{-1}\text{s}^{-1}$) and dissociation rate $k_{\text{off}}$. In open biological compartments where unbound ligand clears over time, slow dissociation governs durable target engagement. Target **residence time** $\tau$ and complex dissociation half-life $t_{1/2,\text{off}}$ are:

$$\tau = \frac{1}{k_{\text{off}}}, \qquad t_{1/2,\text{off}} = \frac{\ln 2}{k_{\text{off}}} = 0.69315\,\tau.$$

Two ligands with identical $K_d = 1\text{ nM}$ can differ 100-fold in $\tau$ if one pairs rapid $k_{\text{on}}$ with rapid $k_{\text{off}}$ while the other engages a conformational transition that slows $k_{\text{off}}$.

## 4. Worked Example: Cheng–Prusoff, Morrison Tight Binding, and Residence Time

Consider a synthetic competitive enzyme inhibitor with $\text{IC}_{50} = 150\text{ nM}$ measured at $[S] = 4.0\,K_m$ in a dilute assay ($[E]_T = 0.20\text{ nM}$), and independently measured $k_{\text{on}} = 1.50 \times 10^6\text{ M}^{-1}\text{s}^{-1}$:

1. **Intrinsic $K_i$:** $K_i = \frac{150}{1 + 4.0} = 30.0\text{ nM}$.
2. **Dissociation rate and residence time** (taking $K_d \approx K_i = 3.00 \times 10^{-8}\text{ M}$):
   $$k_{\text{off}} = k_{\text{on}} K_d = (1.50 \times 10^6)(3.00 \times 10^{-8}) = 0.0450\text{ s}^{-1}, \qquad \tau = \frac{1}{0.0450} = 22.2\text{ s}.$$
3. **Morrison check if $[E]_T$ were raised to $20.0\text{ nM}$ at $[S] = K_m$ ($K_i^{\text{app}} = 60.0\text{ nM}$, $[I]_T = 40.0\text{ nM}$):**
   $$\frac{v_i}{v_0} = 1 - \frac{(20 + 40 + 60) - \sqrt{120^2 - 4(20)(40)}}{40} = 1 - \frac{120 - 105.830}{40} = 0.6458.$$

## 5. Model Assumptions and Scope Boundaries

Cheng–Prusoff and Morrison equations assume rapid equilibrium relative to assay readout duration; slow-onset inhibitors require pre-incubation time-course fitting so $\text{IC}_{50}$ does not underestimate true potency. All parameters above are nonclinical biochemical models excluding human dosing or clinical pharmacology.
