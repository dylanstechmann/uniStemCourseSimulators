# Black-Leff Operational Agonism, Partial Agonism, and Receptor Reserve

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Beyond Occupancy: Separating Affinity from Intrinsic Efficacy

Pure occupancy theory failed to explain two empirical observations in isolated receptor preparations: partial agonists saturate receptors without reaching tissue maximum $E_{\max}$, and full agonists often achieve half-maximal effect ($\text{EC}_{50}$) at concentrations far below their equilibrium dissociation constant ($K_A$). Black and Leff resolved both phenomena by coupling agonist binding $[RA] = R_T [A]/(K_A + [A])$ to a hyperbolic cellular transducer cascade characterized by transducer dissociation constant $K_E$:

$$E = \frac{E_{\max}\,[RA]}{K_E + [RA]} = \frac{E_{\max}\,\tau\,[A]}{K_A + (1 + \tau)[A]}, \qquad \tau = \frac{R_T}{K_E}.$$

Here $\tau$ is the dimensionless operational efficacy ratio combining system receptor density $R_T$ and intrinsic agonist-transducer coupling efficiency $1/K_E$.

## 2. Asymptotic Maximum, Potency Shift, and Spare Receptors

Inspection of the Black-Leff expression reveals two key algebraic consequences for first-order transducer coupling:

$$E_{\text{asym}} = \lim_{[A]\to\infty} E([A]) = E_{\max}\,\frac{\tau}{1 + \tau}, \qquad \text{EC}_{50} = \frac{K_A}{1 + \tau}.$$

When $\tau \gg 1$ (a strong full agonist or abundant receptor density), $E_{\text{asym}} \approx E_{\max}$ and $\text{EC}_{50} \ll K_A$. At $[A] = \text{EC}_{50}$, fractional receptor occupancy is only $\theta = 1/(2 + \tau) \ll 0.50$, leaving a large pool of spare receptors (receptor reserve). Conversely, when $\tau \lesssim 1$, the ligand acts as a partial agonist: even at $100\%$ receptor occupancy, response caps below $E_{\max}$, and $\text{EC}_{50}$ approaches $K_A$. Reducing functional receptor pool $R_T$ linearly scales $\tau$: partial agonists lose maximal response immediately, whereas high-reserve full agonists initially shift rightward before maximal response declines.

## 3. Furchgott Irreversible Receptor Inactivation Method

To measure an agonist's true dissociation constant $K_A$ independent of $\tau$, Furchgott's method irreversibly alkylates a fraction $(1 - q)$ of receptors, leaving active fraction $q = R_T' / R_T$ without altering $K_A$ or $K_E$. Equating equal responses before ($[A]$) and after ($[A']$) partial receptor inactivation forces equal active complex $[RA] = [RA']$:

$$\frac{R_T [A]}{K_A + [A]} = \frac{q R_T [A']}{K_A + [A']} \implies \frac{1}{[A]} = \frac{1 - q}{q K_A} + \frac{1}{q [A']}.$$

Plotting $1/[A]$ versus $1/[A']$ yields a straight line with $\text{slope} = 1/q$ and $\text{intercept} = (1 - q)/(q K_A)$, giving the exact algebraic recovery:

$$K_A = \frac{\text{slope} - 1}{\text{intercept}}, \qquad q = \frac{1}{\text{slope}}.$$

## 4. Worked Example: Operational Reserve and Furchgott Recovery

Suppose a synthetic full agonist has $K_A = 300.0\text{ nM}$ and $\tau = 9.0$ in a preparation with $E_{\max} = 100.0$ units. Its operational potency and asymptote are:

$$\text{EC}_{50} = \frac{300.0}{1 + 9.0} = 30.0\text{ nM}, \qquad E_{\text{asym}} = 100.0 \times \frac{9.0}{10.0} = 90.0\text{ units}.$$

At $[A] = \text{EC}_{50} = 30.0\text{ nM}$, fractional occupancy is $\theta = 30.0 / (300.0 + 30.0) = 0.0909$ ($9.1\%$ occupancy yields $50\%$ of $E_{\text{asym}}$). If irreversible alkylation reduces functional receptors to $q = 0.25$, then $\tau' = 2.25$, raising $\text{EC}_{50}' = 300.0 / 3.25 = 92.31\text{ nM}$ and lowering $E_{\text{asym}}' = 100.0 \times 2.25 / 3.25 = 69.23\text{ units}$. Double-reciprocal equiactive regression recovers $\text{slope} = 4.0$ and $\text{intercept} = 0.010\text{ nM}^{-1}$, yielding $K_A = (4.0 - 1.0)/0.010 = 300.0\text{ nM}$.

## 5. Model Assumptions and Scope Boundaries

The Black-Leff operational model assumes hyperbolic transducer coupling ($n = 1$ in the basic form), constitutive silence ($E_0 = 0$), and uniform irreversible alkylation that leaves remaining receptors unaltered. All systems represent idealized synthetic signaling circuits with no clinical or therapeutic extrapolation.
