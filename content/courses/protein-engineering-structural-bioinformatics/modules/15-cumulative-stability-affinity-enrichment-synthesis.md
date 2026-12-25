# Cumulative Synthesis: Coupled Stability, Affinity, Soluble Yield & Screening Enrichment

## Learning aims

Individual modules often analyze folding stability ($\Delta G_u$), receptor-binder affinity ($K_D$), colloidal solubility ($f_{\mathrm{sol}}$), and screening enrichment ($\mathrm{EF}_{1\%}$) one equation at a time. Yet inside any real engineered protein, a single amino-acid substitution perturbs *all* of these biophysical layers simultaneously! A celebrated recurring paradox in affinity maturation illustrates this coupling sharply: introducing hydrophobic interface mutations that tighten $K_D$ ten-fold frequently destabilizes the scaffold core and exposes sticky surface patches, causing the *net* population of folded, soluble, ligand-bound active complexes to **decrease** even though apparent affinity improved dramatically! In this cumulative synthesis module we derive the coupled end-to-end effective functional yield $F_{\mathrm{eff}} = f_N \cdot f_{\mathrm{sol}} \cdot \theta$, compute exact multi-scale logarithmic elasticities, prove the existence of a nonlinear **stability-buffer cliff**, and demonstrate quantitatively how a distal consensus stabilizing rescue mutation plus surface charge rebalancing unlocks genuine net performance gains.

## End-to-end biophysical coupling across folding, solubility, and binding

Consider a benign synthetic scaffold binder (`SynBind-Synth`) expressed in a research system and assayed at working ligand concentration $[L]$ and temperature $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$). To deliver a functional bound complex, a synthesized polypeptide chain must survive three sequential multiplicative gates:
1. **Thermodynamic folding gate ($f_N$):** only the Boltzmann-folded fraction $f_N(\Delta G_u) = \frac{1}{1 + \exp(-\Delta G_u / R T)}$ adopts the native binding-competent tertiary structure.
2. **Colloidal solubility gate ($f_{\mathrm{sol}}$):** among folded chains, only the non-aggregated soluble fraction $f_{\mathrm{sol}} \in (0, 1]$ remains available in solution rather than partitioning into precipitates or inclusion bodies.
3. **Binding occupancy gate ($\theta$):** among folded, soluble binder molecules, only the bound fraction $\theta([L], K_D) = \frac{[L]}{K_D + [L]}$ captures target ligand at concentration $[L]$.

Multiplying all three gates defines the dimensionless **net coupled functional yield** $F_{\mathrm{eff}} \in [0, 1]$:

$$\begin{aligned}
F_{\mathrm{eff}}\!\left(\Delta G_u,\, f_{\mathrm{sol}},\, K_D;\, [L]\right) &= f_N(\Delta G_u) \cdot f_{\mathrm{sol}} \cdot \theta([L], K_D) \\
&= \left(\frac{1}{1 + \exp(-\Delta G_u / R T)}\right) \cdot f_{\mathrm{sol}} \cdot \left(\frac{[L]}{K_D + [L]}\right).
\end{aligned}$$

This single expression exposes why greedy single-trait optimization fails: every factor enters multiplicatively, so cutting $f_{\mathrm{sol}}$ in half wipes out a $2\times$ gain in $\theta$, and burning through the scaffold's folding stability buffer collapses $f_N$ exponentially once $\Delta G_u$ approaches $R T$!

## Derivation: Multi-scale logarithmic elasticities and the stability-buffer cliff

To understand local sensitivity—and precisely *where* local linear intuition fails catastrophically—differentiate $\ln F_{\mathrm{eff}} = \ln f_N + \ln f_{\mathrm{sol}} + \ln \theta$ with respect to each biophysical parameter to obtain the exact **logarithmic elasticities**:

### 1. Affinity elasticity with respect to $K_D$

Differentiating $\ln \theta = \ln[L] - \ln(K_D + [L])$ with respect to $\ln K_D$:

$$\begin{aligned}
\varepsilon_{F, K_D} &= \frac{\partial \ln F_{\mathrm{eff}}}{\partial \ln K_D} = -\frac{K_D}{K_D + [L]} = -\big(1 - \theta\big).
\end{aligned}$$

Notice the **diminishing-returns saturation ceiling**: when a binder is weakly bound ($\theta = 0.10$), tightening $K_D$ by $10\%$ boosts $F_{\mathrm{eff}}$ by $+9.0\%$ ($\varepsilon = -0.90$); once a binder is already strongly saturated ($\theta = 0.8333$ at $[L] = 5 K_D$), tightening $K_D$ further yields an elasticity of just $\varepsilon_{F, K_D} = -0.1667$! Paying a steep stability or solubility tax to push $K_D$ well below $[L]$ buys almost zero additional occupancy while severely damaging $f_N$ and $f_{\mathrm{sol}}$.

### 2. Solubility elasticity

Because $F_{\mathrm{eff}}$ scales linearly in $f_{\mathrm{sol}}$, its logarithmic elasticity is identically unity across every regime:

$$\begin{aligned}
\varepsilon_{F, f_{\mathrm{sol}}} &= \frac{\partial \ln F_{\mathrm{eff}}}{\partial \ln f_{\mathrm{sol}}} = +1.00.
\end{aligned}$$

A $50\%$ drop in soluble yield *always* cuts functional yield by $50\%$, with zero buffering!

### 3. Folding stability elasticity and the nonlinear stability-buffer cliff

Differentiating $\ln f_N = -\ln(1 + \exp(-\Delta G_u / R T))$ with respect to $\ln \Delta G_u$:

$$\begin{aligned}
\frac{\partial \ln f_N}{\partial \Delta G_u} &= \frac{1}{R T}\left(\frac{\exp(-\Delta G_u / R T)}{1 + \exp(-\Delta G_u / R T)}\right) = \frac{1 - f_N}{R T}, \\
\varepsilon_{F, \Delta G_u} &= \frac{\partial \ln F_{\mathrm{eff}}}{\partial \ln \Delta G_u} = \frac{\Delta G_u}{R T}\,\big(1 - f_N\big).
\end{aligned}$$

Examine the stunning behavior of $\varepsilon_{F, \Delta G_u}$ across two regimes:
- **Buffered high-stability plateau ($\Delta G_u = 14.0\ \mathrm{kJ/mol} \approx 5.65\,R T$):** Here $f_N = 0.9965$ and $1 - f_N = 0.0035$, so $\varepsilon_{F, \Delta G_u} = 5.65 \times 0.0035 = +0.020$! Losing the *first* $5.0\ \mathrm{kJ/mol}$ of stability (from $14.0$ to $9.0\ \mathrm{kJ/mol}$) barely nudges $f_N$ from $99.65\%$ down to $97.42\%$ (only a $2.2\%$ drop). This creates the famous **stability threshold buffer** (Bloom et al.): well-stabilized wild-type proteins appear locally insensitive to destabilizing functional mutations!
- **Collapsed cliff regime ($\Delta G_u = 3.5\ \mathrm{kJ/mol} \approx 1.41\,R T$):** Losing a *second* $5.0\ \mathrm{kJ/mol}$ (pushing $\Delta G_u$ from $3.5$ down to $-1.5\ \mathrm{kJ/mol}$) plunges $f_N$ from $80.4\%$ all the way down to $35.3\%$—a catastrophic $56\%$ collapse! Extrapolating locally from the buffered WT plateau misses this sigmoidal cliff completely, explaining why adding a **distal consensus stabilizing mutation** (or hyper-stable starting scaffold) acts as a universal evolutionary capacitor enabling otherwise lethal affinity or catalytic mutations!

## Fully worked example

Trace a three-variant benign engineering trajectory of synthetic binder `SynBind-Synth` assayed at $[L] = 25.0\ \mathrm{nM}$ and $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$):

1. **Wild-type baseline (`WT`):** $\Delta G_u = 14.0\ \mathrm{kJ/mol}$, $f_{\mathrm{sol}} = 0.800$, $K_D = 50.0\ \mathrm{nM}$:

$$\begin{aligned}
f_{N,\mathrm{wt}} &= \frac{1}{1 + \exp(-14.0 / 2.47897)} = \frac{1}{1 + 0.003526} = 0.99649\ (99.65\%), \\
\theta_{\mathrm{wt}} &= \frac{25.0}{50.0 + 25.0} = 0.33333\ (33.33\%), \\
F_{\mathrm{eff,wt}} &= 0.99649 \times 0.800 \times 0.33333 = 0.2657.
\end{aligned}$$

2. **Greedy affinity-only double mutant (`AffMut`):** introduces two hydrophobic interface mutations tightening $K_D$ $10$-fold to $5.00\ \mathrm{nM}$ ($\Delta\Delta G^\circ_{\mathrm{bind}} = -5.71\ \mathrm{kJ/mol}$), yet destabilizing the fold by $-10.5\ \mathrm{kJ/mol}$ ($\Delta G_u = 3.50\ \mathrm{kJ/mol}$) and dropping soluble fraction to $f_{\mathrm{sol}} = 0.350$:

$$\begin{aligned}
f_{N,\mathrm{aff}} &= \frac{1}{1 + \exp(-3.50 / 2.47897)} = \frac{1}{1 + 0.24369} = 0.80406\ (80.41\%), \\
\theta_{\mathrm{aff}} &= \frac{25.0}{5.00 + 25.0} = 0.83333\ (83.33\%), \\
F_{\mathrm{eff,aff}} &= 0.80406 \times 0.350 \times 0.83333 = 0.2345.
\end{aligned}$$

   Despite a $10$-fold tighter $K_D$ and a $2.50\times$ occupancy jump, net functional yield **dropped by $11.7\%$** below WT ($0.2345 < 0.2657$)! Checking the local occupancy elasticity at `AffMut` confirms diminishing returns:

$$\begin{aligned}
\varepsilon_{\theta, K_D} &= -(1 - 0.83333) = -0.1667.
\end{aligned}$$

3. **Distal stability + surface-charge rescued triple mutant (`Rescued`):** adds a distal consensus stabilizing mutation ($+8.50\ \mathrm{kJ/mol}$, restoring $\Delta G_u = 12.0\ \mathrm{kJ/mol}$) and rebalances exposed hydrophobic surface charge ($f_{\mathrm{sol}} = 0.720$), accepting mild epistatic affinity relaxation to $K_D = 6.25\ \mathrm{nM}$:

$$\begin{aligned}
f_{N,\mathrm{res}} &= \frac{1}{1 + \exp(-12.0 / 2.47897)} = \frac{1}{1 + 0.007901} = 0.99216\ (99.22\%), \\
\theta_{\mathrm{res}} &= \frac{25.0}{6.25 + 25.0} = 0.80000\ (80.00\%), \\
F_{\mathrm{eff,res}} &= 0.99216 \times 0.720 \times 0.80000 = 0.5715.
\end{aligned}$$

   Accepting a trivial $25\%$ relaxation in $K_D$ ($5.00 \to 6.25\ \mathrm{nM}$, costing only $3.3$ percentage points of occupancy!) in exchange for restoring stability and solubility boosts net functional yield **$2.15\times$ over WT** and **$2.44\times$ over the greedy affinity mutant**!

## Regimes, model breakdown and biosafety/non-clinical scope

The multiplicative steady-state coupling model $F_{\mathrm{eff}} = f_N \cdot f_{\mathrm{sol}} \cdot \theta$ assumes equilibrium partitioning without kinetic ligand-induced folding stabilization (where tight ligand binding itself shifts the $U \rightleftharpoons N \rightleftharpoons NL$ equilibrium toward folded complex via linked-function thermodynamics: $\Delta G_{u,\mathrm{app}}([L]) = \Delta G_u + R T \ln(1 + [L]/K_D)$!). It also omits host cellular chaperones, protease degradation thresholds, and nonlinear concentration-dependent aggregation kinetics. Even with those refinements, the qualitative design lesson remains universal: **maintaining a thermodynamic stability margin and colloidal solubility floor is indispensable for exploiting high-affinity or high-catalysis mutations**.

All variant trajectories, stability margins, and functional yields in this synthesis module are strictly benign `synthetic-original` teaching abstractions. This package is unreviewed, formative-only, non-clinical, and non-GMP; it carries zero wet-lab protocols, therapeutic claims, or hazardous agent design content.
