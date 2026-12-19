# Competitive Antagonism, Gaddum Balance, and Schild $pA_2$ Regression

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Mutual Exclusivity and the Gaddum Equation

When an agonist $A$ (dissociation constant $K_A$) and a reversible competitive antagonist $B$ (dissociation constant $K_B$) compete for the exact same orthosteric binding pocket, a receptor molecule exists in one of three mutually exclusive states: unbound $R$, agonist-bound $RA$, or antagonist-bound $RB$. Applying the receptor conservation sum $[R]_T = [R] + [RA] + [RB]$ yields the Gaddum competitive occupancy equation:

$$\theta_A = \frac{[RA]}{[R]_T} = \frac{[A]/K_A}{1 + [A]/K_A + [B]/K_B} = \frac{[A]}{[A] + K_A\left(1 + [B]/K_B\right)}.$$

This algebraic form reveals the defining signature of pure competitive antagonism: the antagonist acts as an apparent scalar multiplier $(1 + [B]/K_B)$ on $K_A$ without altering maximal achievable agonist occupancy ($\theta_A \to 1$ as $[A] \to \infty$). Because increasing $[A]$ can always outcompete fixed $[B]$, the antagonism is fully surmountable and shifts logarithmic concentration-response curves rightward in parallel.

## 2. Dose Ratios and the Schild Regression

To achieve the same fractional receptor occupancy $\theta_A$ in the presence of antagonist concentration $[B]$ as obtained at agonist concentration $[A]_0$ in its absence, the required concentration $[A]'$ must satisfy:

$$DR = \frac{[A]'}{[A]_0} = 1 + \frac{[B]}{K_B}.$$

Subtracting unity and taking base-10 logarithms yields the linear Schild equation:

$$\log_{10}(DR - 1) = \log_{10}[B] - \log_{10} K_B = \log_{10}[B] + pA_2,$$

where $pA_2 = -\log_{10} K_B$ represents the negative logarithm of the molar antagonist concentration producing a two-fold rightward shift ($DR = 2$). Crucially, true competitive equilibrium antagonism requires the Schild plot slope of $\log_{10}(DR - 1)$ versus $\log_{10}[B]$ to equal unity ($m = 1.0$) with no depression of maximal response. Slopes differing substantially from $1.0$ signal non-equilibrium mixing, uptake saturation, heterogeneous receptor subtypes, or allosteric cooperativity.

## 3. Competitive Radioligand Displacement: Cheng-Prusoff Relation

In equilibrium competition assays using a fixed concentration $[L]$ of labeled probe (dissociation constant $K_d$) and varying unlabeled competitor $[I]$, the competitor concentration reducing specific probe binding by $50\%$, denoted $\text{IC}_{50}$, depends on probe occupancy:

$$\text{IC}_{50} = K_i\left(1 + \frac{[L]}{K_d}\right) \implies K_i = \frac{\text{IC}_{50}}{1 + [L]/K_d}.$$

Unlike $\text{IC}_{50}$, which drifts upward whenever probe concentration $[L]$ rises, the Cheng-Prusoff $K_i$ recovers the probe-independent intrinsic equilibrium dissociation constant of the competitor.

## 4. Worked Example: Schild $K_B$ and Cheng-Prusoff $K_i$

Suppose an in-vitro agonist preparation exhibits baseline $\text{EC}_{50} = 15.0\text{ nM}$. Adding $60.0\text{ nM}$ of a reversible orthosteric antagonist produces a parallel shift to $\text{EC}_{50}' = 105.0\text{ nM}$ with identical maximal response. The dose ratio is $DR = 105.0 / 15.0 = 7.0$, so $DR - 1 = 6.0$ and:

$$K_B = \frac{[B]}{DR - 1} = \frac{60.0\text{ nM}}{6.0} = 10.0\text{ nM}, \qquad pA_2 = -\log_{10}(1.0 \times 10^{-8}\text{ M}) = 8.00.$$

In a companion radioligand displacement assay using $[L] = 8.0\text{ nM}$ of a probe with $K_d = 4.0\text{ nM}$, the competitor measures $\text{IC}_{50} = 30.0\text{ nM}$. Applying Cheng-Prusoff removes probe competition:

$$K_i = \frac{30.0\text{ nM}}{1 + 8.0/4.0} = \frac{30.0\text{ nM}}{3.0} = 10.0\text{ nM},$$

confirming quantitative agreement across functional Schild and binding assays.

## 5. Model Assumptions and Scope Boundaries

Schild and Cheng-Prusoff analyses require strict thermodynamic equilibrium, negligible ligand depletion, absence of receptor desensitization during exposure, and a single homogeneous binding site. Results apply exclusively to synthetic receptor-ligand models and do not establish therapeutic selectivity or clinical dosing margins.
