# Black-Leff Operational Agonism, Partial Agonism, and Receptor Reserve

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Beyond Occupancy: Separating Affinity from Intrinsic Efficacy

Classical occupancy theory assumed response was directly proportional to fractional receptor occupancy ($E / E_{\max} = \theta$), but two pervasive experimental phenomena broke that linear assumption in isolated receptor preparations:
1. **Partial agonism:** Many ligands saturate $100\%$ of orthosteric receptors while producing a submaximal asymptotic effect ($E_{\text{asym}} < E_{\max}$), and act functionally as competitive blockers against stronger full agonists.
2. **Receptor reserve (spare receptors):** Full agonists routinely achieve half-maximal tissue effect ($\text{EC}_{50}$) at concentrations far below their binding dissociation constant ($K_A$), implying that only a small fraction of receptors need be occupied to drive near-maximal signaling.

Black and Leff (1983) resolved both phenomena quantitatively by separating **agonist-receptor binding** (governed by microscopic dissociation constant $K_A$) from **receptor-transducer coupling** (governed by a saturable hyperbolic or cooperative transducer cascade with coupling constant $K_E$).

## 2. First-Principles Derivation: Operational Model, Receptor Reserve, and Affinity Estimation

### 2.1 Deriving the General Black–Leff Operational Equation

Assume agonist $A$ binds a homogeneous receptor population $R_T$ according to the non-depleted Langmuir isotherm:

$$[RA] = \frac{R_T\,[A]}{K_A + [A]}.$$

Next, let the active complex $[RA]$ drive downstream cellular response $E$ through a saturable cooperative transducer function characterized by system maximum $E_m$, transducer sensitivity constant $K_E$ (the concentration of $[RA]$ needed for $0.5\,E_m$), and transducer Hill slope $n > 0$:

$$E = \frac{E_m\,[RA]^n}{K_E^n + [RA]^n}.$$

Substitute $[RA] = R_T [A]/(K_A + [A])$ into the transducer equation and divide both numerator and denominator by $K_E^n$:

$$E = \frac{E_m \left(\frac{R_T}{K_E}\right)^n \left(\frac{[A]}{K_A + [A]}\right)^n}{1 + \left(\frac{R_T}{K_E}\right)^n \left(\frac{[A]}{K_A + [A]}\right)^n}.$$

Define the dimensionless **operational transducer ratio** $\tau = R_T / K_E$ and multiply numerator and denominator by $(K_A + [A])^n$ to arrive at the exact **Black–Leff operational equation**:

$$E = \frac{E_m\,\tau^n\,[A]^n}{(K_A + [A])^n + \tau^n\,[A]^n}, \qquad \tau = \frac{R_T}{K_E}.$$

Notice how cleanly $\tau$ factorizes system-dependent and ligand-dependent contributions: $R_T$ (and baseline amplification capacity) belongs to the tissue or assay system, whereas $1/K_E$ reflects the ligand's intrinsic conformational efficacy for activating the transducer. Thus the exact same compound can behave as a high-reserve full agonist in a high-$R_T$ preparation ($\tau \gg 1$) and as a weak partial agonist in a low-$R_T$ preparation ($\tau < 1$).

### 2.2 Asymptotic Maximum, Exact $\text{EC}_{50}$ Shift, and Receptor Reserve

Taking $[A] \to \infty$ in the operational equation divides out $[A]^n$ and yields the exact asymptotic maximal response $E_{\text{asym}}$:

$$E_{\text{asym}} = \lim_{[A]\to\infty} E = E_m\,\frac{\tau^n}{1 + \tau^n}.$$

To derive the exact half-maximal concentration $\text{EC}_{50}$, set $E(\text{EC}_{50}) = \frac{1}{2} E_{\text{asym}}$:

$$\frac{E_m\,\tau^n\,\text{EC}_{50}^n}{(K_A + \text{EC}_{50})^n + \tau^n\,\text{EC}_{50}^n} = \frac{1}{2}\,\frac{E_m\,\tau^n}{1 + \tau^n}.$$

Canceling $E_m \tau^n$ and cross-multiplying gives $2(1 + \tau^n)\text{EC}_{50}^n = (K_A + \text{EC}_{50})^n + \tau^n \text{EC}_{50}^n$, which simplifies to:

$$\left(\frac{K_A + \text{EC}_{50}}{\text{EC}_{50}}\right)^n = 2 + \tau^n \implies 1 + \frac{K_A}{\text{EC}_{50}} = (2 + \tau^n)^{1/n} \implies \text{EC}_{50} = \frac{K_A}{(2 + \tau^n)^{1/n} - 1}.$$

Evaluating receptor occupancy $\theta_{50} = \text{EC}_{50} / (K_A + \text{EC}_{50})$ at $[A] = \text{EC}_{50}$ yields the exact fractional occupancy required for half-maximal effect:

$$\theta_{50} = \frac{1}{(2 + \tau^n)^{1/n}}.$$

In the canonical hyperbolic transducer case ($n = 1$), these expressions simplify directly to:

$$E = \frac{E_m\,\tau\,[A]}{K_A + (1 + \tau)[A]}, \qquad E_{\text{asym}} = E_m\,\frac{\tau}{1 + \tau}, \qquad \text{EC}_{50} = \frac{K_A}{1 + \tau}, \qquad \theta_{50} = \frac{1}{2 + \tau}.$$

This single equation explains **receptor reserve** without invoking any separate physical class of "spare" molecules: every receptor is chemically identical, yet because the downstream transducer saturates at $[RA] \sim K_E \ll R_T$ whenever $\tau \gg 1$, occupying a tiny fraction $\theta_{50} = 1/(2+\tau) \ll 0.50$ already delivers half-maximal output, pulling $\text{EC}_{50}$ far to the left of $K_A$.

### 2.3 Separating $K_A$ from $\tau$: Furchgott Alkylation and Partial-Agonist Affinity Estimation

A single concentration-response curve for $n = 1$ yields only two empirical observables ($E_{\text{asym}}$ and $\text{EC}_{50}$), which cannot uniquely solve for three parameters ($E_m, \tau, K_A$). Two classic null-method perturbations break this degeneracy:

1. **Furchgott irreversible receptor inactivation:** Irreversibly alkylating fraction $(1 - q)$ of receptors reduces total active pool to $R_T' = q R_T$ (hence $\tau' = q\tau$) without changing $K_A$ or $K_E$. Equating equiactive concentrations $[A]$ (before) and $[A']$ (after inactivation) enforces identical active complex $[RA] = [RA']$:
   $$\frac{R_T [A]}{K_A + [A]} = \frac{q R_T [A']}{K_A + [A']} \implies \frac{K_A}{[A]} + 1 = \frac{1}{q}\!\left(\frac{K_A}{[A']} + 1\right) \implies \frac{1}{[A]} = \frac{1 - q}{q K_A} + \frac{1}{q}\frac{1}{[A']}.$$
   Linear regression of $1/[A]$ against $1/[A']$ yields $\text{slope} = 1/q$ and $\text{intercept} = (1 - q)/(q K_A)$, recovering $K_A$ and $q$ algebraically:
   $$q = \frac{1}{\text{slope}}, \qquad K_A = \frac{\text{slope} - 1}{\text{intercept}}.$$
2. **Barlow–Scott–Stephenson partial-agonist affinity estimation:** To measure a partial agonist's affinity $K_P$ ($\tau_P \lesssim 1$) without alkylating receptors, compare equiactive concentrations of partial agonist $[P]$ and a high-reserve full agonist $[A]$ ($\tau_A \gg \tau_P$) in the same preparation. Equating transducer stimuli ($[RA]/K_{E,A} = [RP]/K_{E,P}$, i.e., $\tau_A [A]/(K_A + [A]) = \tau_P [P]/(K_P + [P])$) and inverting gives:
   $$\frac{1}{[A]} = \frac{\tau_A - \tau_P}{\tau_P K_A} + \frac{\tau_A K_P}{\tau_P K_A}\frac{1}{[P]}.$$
   Dividing slope by vertical intercept gives $\frac{\text{slope}}{\text{intercept}} = \frac{K_P}{1 - \tau_P / \tau_A}$. Whenever the reference full agonist has much higher efficacy ($\tau_A \gg \tau_P$), the denominator approaches unity and $K_P \approx \text{slope} / \text{intercept}$ directly! Furthermore, in the extreme partial-agonist limit ($\tau_P \ll 1$), $\text{EC}_{50,P} = K_P/(1+\tau_P)$ already approximates $K_P$ closely, while co-incubating fixed $[P]$ with full agonist $A$ produces competitive antagonism with apparent $K_B = K_P$ above the partial agonist's own plateau.

## 3. Quantitative Scaling & Regime Comparison

| Efficacy Regime ($n = 1$) | Operational Ratio $\tau = R_T/K_E$ | Asymptote $E_{\text{asym}} / E_m$ | Potency Ratio $K_A / \text{EC}_{50}$ | Occupancy at $\text{EC}_{50}$ ($\theta_{50}$) | Response to $50\%$ Receptor Loss ($q = 0.5$) |
| --- | --- | --- | --- | --- | --- |
| Weak partial agonist | $\tau = 0.25$ | $20.0\%$ | $1.25$ | $44.4\%$ | $E_{\text{asym}}$ drops sharply ($20\% \to 11.1\%$); minor $\text{EC}_{50}$ shift |
| Moderate partial agonist | $\tau = 1.0$ | $50.0\%$ | $2.0$ | $33.3\%$ | $E_{\text{asym}}$ drops ($50\% \to 33.3\%$); $\text{EC}_{50}$ rises $1.33\times$ |
| Borderline full agonist | $\tau = 4.0$ | $80.0\%$ | $5.0$ | $16.7\%$ | Both $E_{\text{asym}}$ ($80\% \to 66.7\%$) and $\text{EC}_{50}$ ($1.67\times$) shift |
| High-reserve full agonist | $\tau = 19.0$ | $95.0\%$ | $20.0$ | $4.8\%$ | $E_{\text{asym}}$ nearly preserved ($95\% \to 90.5\%$); $\text{EC}_{50}$ shifts $1.90\times$ |
| Ultra-high reserve | $\tau = 99.0$ | $99.0\%$ | $100.0$ | $1.0\%$ | Parallel rightward shift ($1.98\times$) with negligible $E_{\text{asym}}$ loss |
| Cooperative transducer ($n = 2$) | $\tau = 3.0$ | $90.0\%$ | $\sqrt{11} - 1 = 2.32$ | $30.2\%$ | Steepened response curve; $\text{EC}_{50}$ follows $K_A / ((2+\tau^n)^{1/n} - 1)$ |

## 4. Worked Example: Operational Reserve, Cooperative Coupling, and Furchgott Recovery

Suppose a synthetic full agonist has $K_A = 300.0\text{ nM}$ and $\tau = 9.0$ in a preparation with hyperbolic coupling ($n = 1$) and $E_m = 100.0$ units.

1. **Baseline operational metrics:**
   $$\text{EC}_{50} = \frac{300.0}{1 + 9.0} = 30.0\text{ nM}, \qquad E_{\text{asym}} = 100.0 \times \frac{9.0}{10.0} = 90.0\text{ units}.$$
   At $[A] = \text{EC}_{50} = 30.0\text{ nM}$, fractional occupancy is only $\theta_{50} = 1/(2 + 9.0) = 0.0909$ ($9.1\%$ occupancy generates $50\%$ of $E_{\text{asym}}$).
2. **Irreversible alkylation and Furchgott inversion:** Reducing functional receptors to $q = 0.25$ scales $\tau' = 0.25(9.0) = 2.25$, raising $\text{EC}_{50}' = 300.0 / 3.25 = 92.31\text{ nM}$ and lowering $E_{\text{asym}}' = 100.0(2.25/3.25) = 69.23\text{ units}$. Double-reciprocal equiactive regression produces $\text{slope} = 1/0.25 = 4.0$ and $\text{intercept} = (1 - 0.25)/(0.25 \times 300.0) = 0.010\text{ nM}^{-1}$, recovering $K_A = (4.0 - 1.0)/0.010 = 300.0\text{ nM}$ exactly.
3. **Effect of cooperative transducer slope ($n = 2$):** If an alternate synthetic pathway has $K_A = 100.0\text{ nM}$, $\tau = 3.0$, and $n = 2$, then $E_{\text{asym}} = E_m(9/10) = 0.90 E_m$ and $\text{EC}_{50} = 100.0 / (\sqrt{2 + 3.0^2} - 1) = 100.0 / (\sqrt{11} - 1) = 43.17\text{ nM}$ (significantly higher than the $n = 1$ value $100.0/4.0 = 25.0\text{ nM}$).

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Unidentified $E_m$ vs. $\tau$ degeneracy:** Fitting a single agonist curve cannot distinguish a partial agonist ($\tau = 1, E_m = 100$) from a lower-ceiling full agonist ($\tau = 3, E_m = 66.7$); global fitting across multiple agonists or receptor-density levels is mandatory.
- **Constitutive receptor activity ($E_0 > 0$):** Basal agonist-independent signaling enables **inverse agonists** ($\tau_{\text{eff}} < \tau_{\text{basal}}$) that depress response below $E_0$, requiring the extended two-state ($R \rightleftharpoons R^*$) or Slack–Hall operational model.
- **Biased signaling (functional selectivity):** A single receptor coupling to two distinct effectors (e.g., G-protein vs. $\beta$-arrestin) assigns different transducer constants $K_{E,1} \neq K_{E,2}$ to each pathway, yielding pathway-specific transduction coefficients $\log(\tau/K_A)$ that cannot be reduced to one scalar efficacy.
- **Double-reciprocal regression weighting noise:** Classic linear Furchgott plots ($1/[A]$ vs. $1/[A']$) amplify errors at small concentrations; modern estimation fits the operational model directly via global nonlinear regression across control and alkylated curves sharing common $K_A$ and $E_m$.

All systems modeled here represent idealized synthetic signaling circuits with no clinical dosing or therapeutic extrapolation.
