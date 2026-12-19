# Potency, Cheng–Prusoff Relationships, and Tight-Binding Morrison Kinetics

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Assay-Dependent $\text{IC}_{50}$ vs. Intrinsic $K_i$: The Cheng–Prusoff Equation

Half-maximal inhibitory concentration ($\text{IC}_{50}$) is an empirical, assay-specific parameter whose value shifts with substrate concentration $[S]$ and inhibition mechanism. Under rapid-equilibrium Michaelis–Menten enzyme kinetics in the free-ligand regime ($[E]_T \ll K_i^{\text{app}}$), the Cheng–Prusoff relations convert observed $\text{IC}_{50}$ to the intrinsic dissociation constant $K_i$ of the inhibitor–enzyme complex:
- **Pure competitive inhibition** (inhibitor binds only free enzyme $E$, competing with substrate $S$):
  $$\text{IC}_{50} = K_i\!\left(1 + \frac{[S]}{K_m}\right), \qquad K_i = \frac{\text{IC}_{50}}{1 + [S]/K_m}.$$
  Screening at $[S] = K_m$ yields $\text{IC}_{50} = 2 K_i$, whereas screening at $[S] = 10 K_m$ (for example, physiological millimolar ATP in kinase assays) shifts $\text{IC}_{50} = 11 K_i$.
- **Uncompetitive inhibition** (inhibitor binds exclusively to the $ES$ complex with constant $K_i'$):
  $$\text{IC}_{50} = K_i'\!\left(1 + \frac{K_m}{[S]}\right).$$
  Notice the opposite $[S]$-dependence: raising substrate concentration makes uncompetitive inhibitors *more* potent (lower $\text{IC}_{50}$), whereas competitive inhibitors become *less* potent!
- **Pure noncompetitive inhibition** ($K_i = K_i'$ equal affinity for $E$ and $ES$):
  $$\text{IC}_{50} = K_i,$$
  independent of $[S]/K_m$. Plotting $\text{IC}_{50}$ versus $[S]/K_m$ across $0.2\,K_m \le [S] \le 10\,K_m$ cleanly distinguishes competitive, uncompetitive, and noncompetitive modes.

## 2. Tight-Binding Inhibition and the Morrison Equation

When medicinal chemistry optimization drives $K_i^{\text{app}}$ down toward or below the total active enzyme concentration $[E]_T$ required for measurable catalytic signal, the standard approximation $[I]_{\text{free}} \approx [I]_T$ fails because enzyme-bound inhibitor depletes free inhibitor. This tight-binding regime ($[E]_T / K_i^{\text{app}} \gtrsim 0.1$) hits an inescapable assay floor: no inhibitor can achieve $\text{IC}_{50} < [E]_T / 2$, because half of the enzyme sites must be stoichiometrically occupied for $50\%$ inhibition!

Solving the exact mass-balance quadratic $[E]_T = [E] + [EI]$ and $[I]_T = [I] + [EI]$ produces the Morrison equation for fractional velocity $v_i / v_0$:

$$\frac{v_i}{v_0} = 1 - \frac{([E]_T + [I]_T + K_i^{\text{app}}) - \sqrt{([E]_T + [I]_T + K_i^{\text{app}})^2 - 4\,[E]_T\,[I]_T}}{2\,[E]_T},$$

where $K_i^{\text{app}} = K_i (1 + [S]/K_m)$ for a competitive tight binder. Evaluating $v_i / v_0 = 0.50$ directly shows the exact relationship between $\text{IC}_{50}$, enzyme floor, and apparent $K_i^{\text{app}}$:

$$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2}.$$

Ignoring tight-binding depletion creates an artificial potency wall at $\text{IC}_{50} \approx [E]_T/2$ where nanomolar and picomolar leads look indistinguishable.

## 3. Potency Shifts, $p\text{IC}_{50}$, and Schild Agonist–Antagonist Analysis

Because potency spans orders of magnitude, SAR tracking converts molar $\text{IC}_{50}$ or $\text{EC}_{50}$ into logarithmic scale: $p\text{IC}_{50} = -\log_{10}(\text{IC}_{50}/\text{M}) = 9 - \log_{10}(\text{IC}_{50,\text{nM}})$. For competitive receptor antagonists tested against a full agonist, measuring agonist $\text{EC}_{50}'$ in the presence of antagonist concentration $[B]$ yields the dose ratio $DR = \text{EC}_{50}' / \text{EC}_{50}$ and the Schild equation:

$$\log_{10}(DR - 1) = \log_{10}[B] - \log_{10} K_B = \log_{10}[B] + pA_2.$$

Linear regression of $\log_{10}(DR - 1)$ against $\log_{10}[B]$ yields a unit slope ($1.0$) for simple reversible competitive antagonism, identifying $pA_2 = -\log_{10} K_B$.

## 4. Worked Example: Synthetic Tight-Binding and Cheng–Prusoff Deconvolution

Suppose a synthetic kinase assay runs at $[E]_T = 40.0\text{ nM}$, $[S] = 200\text{ }\mu\text{M}$, and $K_m = 50.0\text{ }\mu\text{M}$ ($[S]/K_m = 4.00$):
1. **Competitive free-ligand compound A** exhibits $\text{IC}_{50} = 300\text{ nM}$ ($[E]_T \ll \text{IC}_{50}$):
   $$K_i = \frac{300}{1 + 4.00} = 60.0\text{ nM}, \qquad pK_i = 9 - \log_{10}(60.0) = 7.2218.$$
2. **Tight-binding compound B** has true $K_i = 2.00\text{ nM}$. Its apparent constant is $K_i^{\text{app}} = 2.00\,(1 + 4.00) = 10.0\text{ nM}$, so the observed Morrison $\text{IC}_{50}$ is
   $$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2} = 10.0 + \frac{40.0}{2} = 30.0\text{ nM}.$$
   Two-thirds of the observed $30.0\text{ nM}$ $\text{IC}_{50}$ comes purely from the enzyme titration floor $[E]_T/2 = 20.0\text{ nM}$! Applying naive Cheng–Prusoff without subtracting $[E]_T/2$ would overestimate $K_i$ as $30.0/5.0 = 6.00\text{ nM}$ ($3\times$ error).
3. **Schild shift check:** A competitive receptor antagonist at $[B] = 100\text{ nM}$ shifts agonist $\text{EC}_{50}$ from $5.00\text{ nM}$ to $55.0\text{ nM}$ ($DR = 11.0$), yielding $K_B = [B]/(DR - 1) = 100 / 10.0 = 10.0\text{ nM}$ ($pA_2 = 8.00$).

## 5. Model Assumptions and Scope Boundaries

Cheng–Prusoff and Morrison equations assume rapid reversible binding equilibrium relative to assay incubation time; slow-binding or covalent inhibitors require progress-curve $k_{\text{inact}}/K_I$ analysis instead of fixed-time $\text{IC}_{50}$. Active enzyme concentration $[E]_T$ must be verified by active-site titration rather than nominal Bradford protein mass. All models are synthetic biochemical baselines and exclude clinical efficacy or human dosing.
