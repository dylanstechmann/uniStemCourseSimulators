# Case Analysis: QSP Model Identifiability, Assay Degeneracies, and Orthogonal Probes

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Structural vs. Practical Identifiability in Translational Models

Mechanistic quantitative systems pharmacology (QSP) and biochemical models routinely exhibit **non-identifiability**: distinct combinations of underlying parameters reproduce a limited experimental observable identically. Distinguishing **structural non-identifiability** (exact algebraic symmetry regardless of data noise) from **practical non-identifiability** (weak sensitivity or narrow experimental range where noise blurs parameters) prevents overinterpreting fitted constants.

Four recurring degeneracies dominate preclinical discovery assays:
1. **Single-concentration enzyme $\text{IC}_{50}$ degeneracy:** A measured $\text{IC}_{50} = K_i(1 + [S]/K_m) + [E]_T/2$ constrains only a single linear/hyperbolic manifold in $(K_i, [E]_T, K_m)$ space unless $[S]$ and $[E]_T$ are varied orthogonally.
2. **Equilibrium-only binding ($K_D = k_{\text{off}}/k_{\text{on}}$):** Matching a single steady-state occupancy $\theta = C_u/(C_u + K_D)$ identifies only the ratio $K_D = k_{\text{off}}/k_{\text{on}}$; multiplying both $k_{\text{on}}$ and $k_{\text{off}}$ by $10\times$ leaves every equilibrium isotherm identical while shrinking residence time $\tau = 1/k_{\text{off}}$ tenfold!
3. **Unbound clearance coupling ($CL_{\text{int,app}} = f_{u,\text{inc}} CL_{\text{int,u}}$):** Depletion slope $k_{\text{dep}} = C_{\text{cell}}\,f_{u,\text{inc}}\,CL_{\text{int,u}}/1000$ identifies only the product $f_{u,\text{inc}} CL_{\text{int,u}}$: doubling intrinsic enzymatic turnover while halving $f_{u,\text{inc}}$ produces the exact same disappearance curve!
4. **High-extraction perfusion ceiling ($E_H \to 1$):** When $f_{u,b} CL_{\text{int,u,total}} \gg Q_H$, observed hepatic extraction $E_H \approx 1$ becomes insensitive to $10$-fold changes in $CL_{\text{int,u}}$, masking enzymatic liabilities behind blood-flow limitation.

## 2. Orthogonal Perturbations That Break Parameter Degeneracy

Every algebraic degeneracy above collapses once an orthogonal experimental perturbation varies the conjugate control variable:
- Varying substrate $[S]/K_m$ separates competitive from uncompetitive/noncompetitive inhibition, while varying enzyme $[E]_T$ separates $[E]_T/2$ titration floor from $K_i^{\text{app}}$.
- Measuring real-time SPR association $k_{\text{obs}} = k_{\text{on}} C + k_{\text{off}}$ across multiple concentrations $C$ (and buffer washout dissociation) breaks the $k_{\text{off}}/k_{\text{on}}$ ratio degeneracy, provided $k_{\text{on}} R_{\max} \ll k_m$.
- Equilibrium dialysis or multi-concentration hepatocyte/microsome dilution ($C_{\text{cell}}$ titration) measures $f_{u,\text{inc}}$ independently of $k_{\text{dep}}$, breaking the $f_{u,\text{inc}} CL_{\text{int,u}}$ product symmetry.
- Co-measuring an orthogonal pathway rescue or upstream/downstream biomarker breaks the $c' + a\,b$ surrogate-mediation ambiguity.

## 3. Worked Example: Synthetic Model Discrimination and Perturbation Design

Two competing kinetic models (`M1` and `M2`) describe a synthetic binder:
- **Model M1:** $k_{\text{on}} = 2.00 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 4.00 \times 10^{-3}\text{ s}^{-1}$.
- **Model M2:** $k_{\text{on}} = 1.00 \times 10^6\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 2.00 \times 10^{-2}\text{ s}^{-1}$.

Both models predict identical equilibrium dissociation constant $K_D = 20.0\text{ nM}$ and therefore identical steady-state occupancy $\theta = 0.500$ at $C_u = 20.0\text{ nM}$ and $\theta = 0.800$ at $C_u = 80.0\text{ nM}$. No equilibrium titration at any concentration can separate `M1` from `M2`! However, an SPR association trace at $C = 50.0\text{ nM}$ yields:
- **M1:** $k_{\text{obs},1} = (2.00 \times 10^5)(5.00 \times 10^{-8}) + 4.00 \times 10^{-3} = 0.0100 + 0.0040 = 0.0140\text{ s}^{-1}$ ($\tau_1 = 250\text{ s}$).
- **M2:** $k_{\text{obs},2} = (1.00 \times 10^6)(5.00 \times 10^{-8}) + 2.00 \times 10^{-2} = 0.0500 + 0.0200 = 0.0700\text{ s}^{-1}$ ($\tau_2 = 50.0\text{ s}$).
Thus a single time-resolved kinetic trace separates the two models by $5.00$-fold ($\Delta k_{\text{obs}} = 0.0560\text{ s}^{-1}$).

Similarly, in hepatocyte clearance, suppose two scaffolds both give $k_{\text{dep}} = 0.0200\text{ min}^{-1}$ at $C_{\text{cell}} = 1.00 \times 10^6\text{ cells/mL}$, so naive $CL_{\text{int,app}} = 20.0\text{ }\mu\text{L/(min}\cdot 10^6\text{ cells)}$ for both. Equilibrium dialysis reveals $f_{u,\text{inc},1} = 0.80$ ($CL_{\text{int,u},1} = 25.0$) versus $f_{u,\text{inc},2} = 0.20$ ($CL_{\text{int,u},2} = 100.0$), uncovering a $4.00$-fold intrinsic metabolic liability difference!

## 4. Model Assumptions and Scope Boundaries

Identifiability analysis demonstrates only whether parameters are uniquely recoverable from ideal noise-free measurements; noisy or censored assay traces still require Fisher information or profile-likelihood confidence intervals. Mathematical identifiability does not validate clinical biomarker surrogacy, regulatory submissions, or human dosing regimens, all of which remain out of scope.
