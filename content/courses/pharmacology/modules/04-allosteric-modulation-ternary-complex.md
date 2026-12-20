# Allosteric Modulation and the Ternary Complex Model

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Simultaneous Co-Binding and Thermodynamic Reciprocity

Unlike orthosteric competitive antagonists that sterically exclude agonists from a shared pocket, allosteric modulators $B$ bind topographically distinct sites on the receptor macromolecule $R$. Because both pockets can be occupied simultaneously, the receptor populates four distinct thermodynamic species: free $R$, orthosteric binary complex $RA$, allosteric binary complex $RB$, and ternary complex $ARB$.

The Stockton–Ehlert **Allosteric Ternary Complex Model (ATCM)** parameterizes this four-state closed cycle through two microscopic dissociation constants ($K_A$ for $A$ binding $R$, $K_B$ for $B$ binding $R$) and a dimensionless **binding cooperativity factor** $\alpha > 0$:

$$K_{A|B} = \frac{[RB][A]}{[ARB]} = \frac{K_A}{\alpha}, \qquad K_{B|A} = \frac{[RA][B]}{[ARB]} = \frac{K_B}{\alpha}.$$

Because Gibbs free energy is a state function, free-energy changes around the closed loop $R \to RA \to ARB \leftarrow RB \leftarrow R$ must sum identically to zero:

$$\Delta G_A^\circ + \Delta G_{B|A}^\circ = \Delta G_B^\circ + \Delta G_{A|B}^\circ \implies K_A K_{B|A} = K_B K_{A|B}.$$

Thus thermodynamic **reciprocity** is exact: modulator $B$ alters the binding affinity of orthosteric ligand $A$ by the exact same factor $\alpha$ with which $A$ alters the binding affinity of $B$, with coupling free energy $\Delta\Delta G_{\text{coop}}^\circ = -RT \ln \alpha$. Values $\alpha > 1$ represent positive binding cooperativity (PAM of binding), $0 < \alpha < 1$ represent negative binding cooperativity (NAM of binding), $\alpha = 1$ denotes neutral binding cooperativity, and the limiting case $\alpha \to 0$ collapses the ternary complex $ARB$ to zero—recovering pure competitive orthosteric antagonism as a boundary limit of the ATCM!

## 2. First-Principles Derivation: Stockton–Ehlert ATCM, Operational $\beta$, Ceiling Shifts, and Probe Dependence

### 2.1 Four-State Partition Function and Saturable Affinity Ceiling

Express each receptor species relative to unbound receptor $[R]$:

$$[RA] = [R]\frac{[A]}{K_A}, \qquad [RB] = [R]\frac{[B]}{K_B}, \qquad [ARB] = [R]\,\alpha\,\frac{[A][B]}{K_A K_B}.$$

Summing all four species gives total receptor concentration $[R]_T = [R]\,Z([A],[B])$, where the dimensionless binding polynomial (partition function) is:

$$Z([A], [B]) = 1 + \frac{[A]}{K_A} + \frac{[B]}{K_B} + \alpha\,\frac{[A][B]}{K_A K_B} = \left(1 + \frac{[B]}{K_B}\right) + \frac{[A]}{K_A}\!\left(1 + \alpha\frac{[B]}{K_B}\right).$$

Total orthosteric occupancy counts *both* agonist-bound states ($[RA] + [ARB]$):

$$\theta_A = \frac{[RA] + [ARB]}{[R]_T} = \frac{\frac{[A]}{K_A}\left(1 + \alpha\frac{[B]}{K_B}\right)}{\left(1 + \frac{[B]}{K_B}\right) + \frac{[A]}{K_A}\left(1 + \alpha\frac{[B]}{K_B}\right)} = \frac{[A]}{[A] + K_{A,\text{app}}([B])},$$

where the modulator-dependent apparent orthosteric dissociation constant is:

$$K_{A,\text{app}}([B]) = K_A\,\frac{1 + [B]/K_B}{1 + \alpha\,[B]/K_B}.$$

Compare the binding shift ratio $K_{A,\text{app}}([B]) / K_A$ against a competitive antagonist ($\alpha = 0$):
- When $\alpha = 0$, $K_{A,\text{app}}([B])/K_A = 1 + [B]/K_B$ grows without bound as $[B] \to \infty$.
- Whenever $\alpha > 0$, dividing numerator and denominator by $[B]/K_B$ reveals a finite **saturable binding ceiling**:

$$\lim_{[B]\to\infty} K_{A,\text{app}}([B]) = \frac{K_A}{\alpha}, \qquad \lim_{[B]\to\infty} \frac{K_{A,\text{app}}([B])}{K_A} = \frac{1}{\alpha}.$$

Once the allosteric site approaches saturation ($[B] \gg K_B / \min(1, \alpha)$), adding still more modulator produces zero additional shift in agonist affinity. For a NAM ($\alpha < 1$), this bends a Schild plot $\log_{10}(\text{DR} - 1)$ versus $\log_{10}[B]$ away from unit slope onto a horizontal plateau at $\log_{10}(1/\alpha - 1)$.

### 2.2 Operational ATCM: Coupling Binding ($\alpha$) and Efficacy ($\beta$) Cooperativity

Allosteric conformational transitions often reshape downstream effector coupling independently of orthosteric binding affinity. Incorporating Black–Leff operational transduction ($n = 1$) assigns transducer efficiency $\tau_A = R_T/K_{E,A}$ to $RA$, intrinsic allosteric agonism $\tau_B = R_T/K_{E,B}$ to $RB$, and modulated efficacy $\beta \tau_A$ to ternary complex $ARB$, where $\beta > 0$ is the dimensionless **efficacy cooperativity factor** ($\beta > 1$ enhances efficacy; $0 < \beta < 1$ attenuates efficacy).

Writing total transducer stimulus $S = \frac{[RA]}{K_{E,A}} + \frac{[RB]}{K_{E,B}} + \frac{\beta [ARB]}{K_{E,A}}$ and passing through $E = E_m S / (1 + S)$ yields the complete operational allosteric model:

$$E = \frac{E_m\left(\tau_A\frac{[A]}{K_A}\left(1 + \alpha\beta\frac{[B]}{K_B}\right) + \tau_B\frac{[B]}{K_B}\right)}{\left(1 + \frac{[B]}{K_B}\right) + \tau_B\frac{[B]}{K_B} + \frac{[A]}{K_A}\left(1 + \alpha\frac{[B]}{K_B} + \tau_A\left(1 + \alpha\beta\frac{[B]}{K_B}\right)\right)}.$$

For a pure modulator devoid of direct allosteric agonism ($\tau_B = 0$), dividing numerator and denominator by $(1 + \alpha[B]/K_B)$ collapses this expression neatly into standard Black–Leff form with modulator-dependent parameters:

$$E = \frac{E_m\,\tau_{\text{eff}}([B])\,[A]}{K_{A,\text{app}}([B]) + \left(1 + \tau_{\text{eff}}([B])\right)[A]}, \qquad \tau_{\text{eff}}([B]) = \tau_A\,\frac{1 + \alpha\beta\,[B]/K_B}{1 + \alpha\,[B]/K_B}.$$

### 2.3 Functional Potency Ceiling and Limiting Fold-Shifts

Combining $K_{A,\text{app}}([B])$ and $\tau_{\text{eff}}([B])$ yields the exact modulator-dependent functional potency $\text{EC}_{50}([B]) = K_{A,\text{app}}([B]) / (1 + \tau_{\text{eff}}([B]))$:

$$\text{EC}_{50}([B]) = K_A\,\frac{1 + [B]/K_B}{(1 + \tau_A) + \alpha(1 + \beta\tau_A)[B]/K_B}.$$

Taking the saturating modulator limit ($[B] \to \infty$) reveals the **functional ceiling potency** and maximum achievable potency fold-shift:

$$\text{EC}_{50}(\infty) = \frac{K_A / \alpha}{1 + \beta \tau_A}, \qquad \frac{\text{EC}_{50}(0)}{\text{EC}_{50}(\infty)} = \frac{\alpha\,(1 + \beta\tau_A)}{1 + \tau_A}, \qquad E_{\text{asym}}(\infty) = E_m\,\frac{\beta\tau_A}{1 + \beta\tau_A}.$$

Look closely at the two operational limits of this fold-shift ceiling:
- **Weak partial agonist limit ($\tau_A \ll 1$):** Potency fold-shift approaches $\alpha$ (governed primarily by binding cooperativity), while maximal response shifts strongly according to $\beta$.
- **High-reserve full agonist limit ($\tau_A \gg 1$):** Because $E_{\text{asym}}$ is already near $E_m$, efficacy cooperativity $\beta$ converts directly into a left- or right-shift in potency, driving the ceiling fold-shift to the product $\alpha\beta$! Consequently, a **pure efficacy PAM** ($\alpha = 1, \beta > 1$) shifts functional $\text{EC}_{50}$ leftward by factor $\beta$ in high-reserve tissues even while leaving equilibrium radioligand binding $K_{A,\text{app}}$ completely unchanged.

### 2.4 Probe-Dependence Limits

Because $\alpha$ and $\beta$ encode the conformational free energy of the *specific* ternary assembly $ARB$, substituting a second orthosteric probe $A_2$ changes both cooperativity factors ($\alpha_{A_1,B} \neq \alpha_{A_2,B}$, $\beta_{A_1,B} \neq \beta_{A_2,B}$) while keeping $K_B$ fixed (since $K_B$ describes $R + B \rightleftharpoons RB$ in the absence of orthosteric ligand). Thus:
- A compound acting as a PAM toward an endogenous synthetic agonist $A_1$ ($\alpha\beta > 1$) can behave as a NAM ($\alpha\beta < 1$) or a **silent allosteric ligand (SAL/SAM, $\alpha = \beta = 1$)** toward a synthetic screening probe $A_2$.
- Even a neutral SAM ($\alpha = \beta = 1$) still occupies the allosteric pocket with affinity $K_B$, and therefore competitively antagonizes active PAMs or NAMs sharing that allosteric site according to a standard Schild shift in $[B_{\text{SAM}}]/K_{B,\text{SAM}}$.

## 3. Quantitative Scaling & Regime Comparison

| Modulator Phenotype ($\tau_B = 0$) | Cooperativity $(\alpha, \beta)$ | Binding Ceiling $K_{A,\text{app}}(\infty)$ | Functional Potency Shift $\text{EC}_{50}(0)/\text{EC}_{50}(\infty)$ | Asymptote $E_{\text{asym}}(\infty)/E_m$ | Distinguishing Experimental Test |
| --- | --- | --- | --- | --- | --- |
| Competitive orthosteric blocker | $\alpha = 0$ (no $ARB$) | $\infty$ (unbounded) | $0$ (unbounded rightward shift) | Invariant ($E_{\text{asym}}(0)$) | Linear Schild plot ($m = 1$) with no ceiling |
| Pure binding PAM | $\alpha > 1,\ \beta = 1$ | $K_A / \alpha$ | $\alpha$ (independent of $\tau_A$) | Invariant | Identical ceiling shift in binding and function |
| Pure efficacy PAM | $\alpha = 1,\ \beta > 1$ | $K_A$ (unchanged) | $(1 + \beta\tau_A)/(1 + \tau_A) \to \beta$ | Increases toward $\beta\tau_A/(1+\beta\tau_A)$ | Functional leftward/upward shift with flat binding |
| Mixed PAM ($\alpha > 1, \beta > 1$) | $\alpha > 1,\ \beta > 1$ | $K_A / \alpha$ | $\alpha(1 + \beta\tau_A)/(1 + \tau_A) \to \alpha\beta$ | Increases | Functional ceiling shift exceeds binding ceiling shift |
| Pure efficacy NAM (insurmountable) | $\alpha = 1,\ 0 < \beta < 1$ | $K_A$ (unchanged) | $(1 + \beta\tau_A)/(1 + \tau_A) < 1$ | Depressed toward $E_m \beta\tau_A/(1+\beta\tau_A)$ | Depresses $E_{\max}$ to nonzero floor without shifting $K_d$ |
| Silent allosteric ligand (SAM) | $\alpha = 1,\ \beta = 1$ | $K_A$ (unchanged) | $1.0$ (no direct shift) | Invariant | Right-shifts active PAM/NAM potency competitively |

## 4. Worked Example: Ternary Ceiling and Operational Efficacy Shift

Consider an orthosteric agonist with $K_A = 100.0\text{ nM}$ and $\tau_A = 1.0$, paired with a silent PAM ($\tau_B = 0$) having $K_B = 50.0\text{ nM}$, $\alpha = 4.0$, and $\beta = 2.5$. Baseline metrics without modulator are $\text{EC}_{50}(0) = 100.0/(1 + 1.0) = 50.0\text{ nM}$ and $E_{\text{asym}}(0) = E_m(1/2) = 0.500 E_m$.

1. **Finite modulator concentration ($[B] = 150.0\text{ nM}$, so $[B]/K_B = 3.0$):**
   $$K_{A,\text{app}} = 100.0\,\frac{1 + 3.0}{1 + 4.0(3.0)} = 100.0\,\frac{4.0}{13.0} = 30.77\text{ nM},$$
   $$\tau_{\text{eff}} = 1.0\,\frac{1 + (4.0)(2.5)(3.0)}{1 + 4.0(3.0)} = \frac{31.0}{13.0} = 2.385.$$
   Consequently, $E_{\text{asym}}$ rises to $E_m(2.385 / 3.385) = 0.705 E_m$ and functional potency tightens to $\text{EC}_{50} = 30.77 / 3.385 = 9.09\text{ nM}$.
2. **Saturating ceiling ($[B] \to \infty$):** Binding affinity saturates at $K_{A,\text{app}}(\infty) = 100.0 / 4.0 = 25.0\text{ nM}$, effective transduction plateaus at $\tau_{\text{eff}}(\infty) = \beta \tau_A = 2.5$, asymptotic effect caps at $E_m(2.5 / 3.5) = 0.714 E_m$, and functional potency reaches its ceiling:
   $$\text{EC}_{50}(\infty) = \frac{25.0}{1 + 2.5} = 7.14\text{ nM}, \qquad \frac{\text{EC}_{50}(0)}{\text{EC}_{50}(\infty)} = \frac{4.0(1 + 2.5)}{1 + 1.0} = 7.00.$$
   Notice that the $7.00$-fold functional potency ceiling exceeds the $4.00$-fold binding ceiling because $\beta = 2.5$ amplifies signaling simultaneously.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Allosteric agonism ($\tau_B > 0$):** Many PAMs are actually *ago-PAMs* that elevate baseline response even at $[A] = 0$; ignoring $\tau_B$ biases fitted $\alpha$ and $\beta$ upward.
- **Kinetic alteration of $k_{\text{off},A}$:** Allosteric ligands frequently slow orthosteric dissociation $k_{\text{off},A}$ by orders of magnitude (closing the binding lid), causing severe under-equilibration artifacts in fixed-time competition assays that masquerade as steep NAM shifts.
- **Orthosteric–allosteric bitopic ligands:** Chimeric ligands bridging both pockets simultaneously violate independent $(K_A, K_B)$ factorization and exhibit mixed competitive-allosteric signatures.
- **Screening with non-native probes:** Ranking allosteric hits solely against a high-affinity radiolabeled antagonist probe can discard strong efficacy PAMs ($\alpha = 1, \beta \gg 1$) or invert PAM/NAM polarity due to probe dependence.

All models represent theoretical molecular pharmacology frameworks without clinical translation, safety, or regulatory claims.
