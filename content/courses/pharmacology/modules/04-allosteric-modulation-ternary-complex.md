# Allosteric Modulation and the Ternary Complex Model

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Simultaneous Co-Binding and Thermodynamic Reciprocity

Unlike competitive antagonists that sterically exclude orthosteric ligands, allosteric modulators $B$ bind topographically distinct sites to form a ternary complex $ARB$. Thermodynamic cycle closure requires two binding dissociation constants ($K_A$ for orthosteric $A$, $K_B$ for modulator $B$) and a dimensionless binding cooperativity factor $\alpha$:

$$K_{A|B} = \frac{K_A}{\alpha}, \qquad K_{B|A} = \frac{K_B}{\alpha}.$$

Because free-energy changes around the closed $R \to RA \to ARB \leftarrow RB \leftarrow R$ loop sum to zero, $B$ modulates the affinity of $A$ by the exact same factor $\alpha$ with which $A$ modulates the affinity of $B$. When $\alpha > 1$, $B$ acts as a positive allosteric modulator (PAM) of binding; when $0 < \alpha < 1$, $B$ acts as a negative allosteric modulator (NAM) of binding; and when $\alpha = 1$, binding is neutral.

## 2. Saturable Ceiling Shift and Probe Dependence

Applying conservation $[R]_T = [R] + [RA] + [RB] + [ARB]$ yields total orthosteric occupancy (sum of $[RA] + [ARB]$) at fixed modulator $[B]$:

$$\theta_A([A], [B]) = \frac{[A]}{[A] + K_{A,\text{app}}([B])}, \qquad K_{A,\text{app}}([B]) = K_A\,\frac{1 + [B]/K_B}{1 + \alpha [B]/K_B}.$$

Whereas a competitive antagonist drives $\text{EC}_{50}'$ upward without bound, an allosteric modulator exhibits a finite **saturable ceiling**:

$$\lim_{[B]\to\infty} K_{A,\text{app}}([B]) = \frac{K_A}{\alpha}.$$

Even at infinite modulator concentration, the apparent affinity shifts at most by factor $\alpha$. Moreover, because $\alpha$ depends on the conformational energetics of the specific ternary pair $(A, B)$, a modulator can exhibit strong positive cooperativity toward one orthosteric agonist while behaving neutrally or negatively toward a second probe—a hallmark known as **probe dependence**.

## 3. Operational Allosteric Efficacy Factor $\beta$

Modulators frequently alter downstream signaling efficacy independently of binding affinity via an efficacy cooperativity factor $\beta$ (where $ARB$ couples with transducer efficacy $\beta \tau_A$). Assuming a silent allosteric modulator ($\tau_B = 0$) and unit Hill slope, the operational allosteric equation gives:

$$E = \frac{E_{\max}\,\tau_{\text{eff}}([B])\,[A]}{K_{A,\text{app}}([B]) + (1 + \tau_{\text{eff}}([B]))[A]}, \qquad \tau_{\text{eff}}([B]) = \tau_A\,\frac{1 + \alpha\beta [B]/K_B}{1 + \alpha [B]/K_B}.$$

Thus a PAM-agonist or pure efficacy PAM ($\alpha = 1, \beta > 1$) amplifies agonist maximal response and potency even without altering radioligand binding affinity.

## 4. Worked Example: Ternary Ceiling and Operational Efficacy Shift

Consider an orthosteric agonist with $K_A = 100.0\text{ nM}$ and $\tau_A = 1.0$, paired with a silent PAM having $K_B = 50.0\text{ nM}$, $\alpha = 4.0$, and $\beta = 2.5$. At $[B] = 150.0\text{ nM}$ ($[B]/K_B = 3.0$):

$$K_{A,\text{app}} = 100.0\,\frac{1 + 3.0}{1 + 4.0(3.0)} = 100.0\,\frac{4.0}{13.0} = 30.77\text{ nM}.$$

As $[B] \to \infty$, $K_{A,\text{app}}$ saturates at $100.0 / 4.0 = 25.0\text{ nM}$ rather than dropping toward zero. Simultaneously, effective transduction increases to:

$$\tau_{\text{eff}} = 1.0\,\frac{1 + (4.0)(2.5)(3.0)}{1 + 4.0(3.0)} = \frac{31.0}{13.0} = 2.385,$$

lifting asymptotic maximal effect from $E_{\max}(1/2) = 0.50 E_{\max}$ to $E_{\max}(2.385/3.385) = 0.705 E_{\max}$.

## 5. Model Assumptions and Scope Boundaries

The ternary complex formulation assumes rapid thermodynamic equilibrium among four receptor states, absence of direct allosteric agonism when $\tau_B = 0$, and non-depleted ligand pools. All examples represent theoretical molecular pharmacology models without clinical translation claims.
