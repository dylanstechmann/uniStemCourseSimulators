# Case Analysis: Structural Flip-Flop, Operational Degeneracy, and Parameter Identifiability

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Structural Non-Identifiability in Compartmental and Receptor Models

Matching a single synthetic time course or concentration-response curve does not uniquely identify underlying mechanistic parameters. Two classical degeneracies arise routinely in quantitative pharmacology:

1. **Bateman Flip-Flop Symmetry:** In the first-order absorption-elimination equation $C(t) = \frac{F M_0 k_a}{V(k_a - k_e)}(e^{-k_e t} - e^{-k_a t})$, swapping $(k_a, k_e) \leftrightarrow (k_e, k_a)$ produces the **exact same normalized curve shape** and identical peak time $t_{\max} = \ln(k_a/k_e)/(k_a - k_e)$. Only the prefactor $k_a/(V(k_a - k_e))$ changes sign and magnitude: matching observed peak height requires scaling apparent volume $V/F$ by ratio $k_a / k_e$. Thus, from an extravascular-like trace alone without known $F$ or $V$, one cannot tell whether the slow terminal slope represents elimination $k_e$ or slow input $k_a$ (flip-flop kinetics).
2. **Operational $(\tau, K_A)$ Degeneracy:** In the Black-Leff operational model, observing a single agonist curve gives only two summary observables: $E_{\text{asym}} = E_{\max} \tau/(1 + \tau)$ and $\text{EC}_{50} = K_A/(1 + \tau)$. Because three unknowns $(E_{\max}, \tau, K_A)$ map onto two observables, infinitely many triples generate the exact same concentration-response curve!

## 2. Breaking Degeneracies via Orthogonal Perturbations

Resolving structural non-identifiability requires experiments that break the underlying algebraic symmetry:
- **Resolving flip-flop kinetics:** Inject an impulse mass directly into the central chamber ($V$, eliminating the $k_a$ reservoir) to measure true $k_e$ and $CL$ independently.
- **Resolving operational $(\tau, K_A)$:** Apply Furchgott irreversible receptor inactivation (scaling $\tau \to q\tau$ while holding $K_A, E_{\max}$ fixed) or measure orthogonal equilibrium binding displacement.
- **Resolving Hill vs. allosteric shift:** Perturb modulator concentration $[B]$ across multiple decades to test whether apparent $\text{EC}_{50}$ hits a saturable ceiling $K_A/\alpha$ (allosteric) or grows linearly without limit (competitive Schild).

## 3. Worked Example: Quantitative Flip-Flop and Operational Degeneracy

Compare Parameterization A ($k_a = 1.20\text{ h}^{-1}, k_e = 0.30\text{ h}^{-1}$) and Parameterization B ($k_a = 0.30\text{ h}^{-1}, k_e = 1.20\text{ h}^{-1}$) for $F M_0 = 100.0\text{ mg}$. Both share identical $t_{\max} = \ln(4.0)/0.90 = 1.540\text{ h}$ and identical normalized time-course shape $(e^{-0.30 t} - e^{-1.20 t})$. However, Parameterization A has prefactor $1.20/(0.90 V_A)$ while B has $0.30/(0.90 V_B)$: matching identical observed concentration requires $V_A / V_B = 1.20 / 0.30 = 4.0$.

Similarly, Operational Model 1 ($E_{\max} = 100.0, \tau = 3.0, K_A = 40.0\text{ nM}$) and Operational Model 2 ($E_{\max} = 125.0, \tau = 1.5, K_A = 25.0\text{ nM}$) both yield $E_{\text{asym}} = 75.0$ and $\text{EC}_{50} = 10.0\text{ nM}$, making them indistinguishable until receptor density $R_T$ is perturbed.

## 4. Model Assumptions and Scope Boundaries

Identifiability conclusions apply strictly to deterministic noiseless synthetic ODEs and algebraic receptor models. Real experimental noise introduces practical confidence-interval trade-offs beyond structural identifiability, and no clinical equivalence or therapeutic claims are made.
