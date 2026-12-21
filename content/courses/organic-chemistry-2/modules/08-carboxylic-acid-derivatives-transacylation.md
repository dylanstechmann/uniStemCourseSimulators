# Carboxylic Acid Derivatives, Leaving-Group $\text{p}K_a$ Ladders & Transacylation Equilibria

**Module:** 8 (`organic-chemistry-2-8`) | **Scope:** Theoretical & synthetic acyl-transfer kinetics and equilibria (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 21.1](https://openstax.org/books/organic-chemistry/pages/21-1-naming-carboxylic-acid-derivatives).

## 1. Nucleophilic Acyl Substitution & Tetrahedral-Intermediate Partitioning

Carboxylic acid derivatives ($\text{R–C(=O)–Y}$) react with nucleophiles ($\text{Nu}^-$ or $\text{NuH}$) via a two-step **addition–elimination** sequence passing through an $sp^3$ **tetrahedral intermediate** $\text{R–C(O}^-\text{)(Nu)(Y)}$. Because both the incoming nucleophile $\text{Nu}$ and the resident group $\text{Y}$ can depart from the tetrahedral intermediate, the overall rate and thermodynamic feasibility are governed by two coupled factors: (i) ground-state resonance stabilization of the acyl derivative and (ii) the **leaving-group $\text{p}K_a$ ladder** determining tetrahedral collapse partitioning.

| Acyl derivative | Leaving group ($\text{HY}$) | Conjugate acid $\text{p}K_a(\text{HY})$ | Relative reactivity (basic acyl transfer) |
| --- | --- | --- | --- |
| Acyl chloride ($\text{RCOCl}$) | $\text{Cl}^-$ ($\text{HCl}$) | $-7$ | Highest |
| Acid anhydride ($\text{(RCO)}_2\text{O}$) | $\text{RCO}_2^-$ ($\text{RCO}_2\text{H}$) | $4.8$ | High |
| Thioester ($\text{RCOSR}'$) | $\text{R}'\text{S}^-$ ($\text{R}'\text{SH}$) | $10$ | Moderate–high |
| Ester ($\text{RCO}_2\text{R}'$) | $\text{R}'\text{O}^-$ ($\text{R}'\text{OH}$) | $16$ | Moderate |
| Amide ($\text{RCONR}'_2$) | $\text{R}'_2\text{N}^-$ ($\text{R}'_2\text{NH}$) | $38$ | Lowest |
| Carboxylate ($\text{RCO}_2^-$) | $\text{O}^{2-}$ (unprotonated) | $>40$ | Inert to anionic $\text{Nu}^-$ |

Notice why reactivity drops precipitously down the ladder:
1. **Leaving-Group Basicity:** In the tetrahedral intermediate, the better leaving group (weaker base, **lower $\text{p}K_a(\text{HY})$**) departs preferentially. Under a Brønsted linear free-energy model with leaving-group sensitivity $\beta_{\text{lg}}$ (typically $0.3\text{–}0.6$):
   $$\log_{10}\!\left(\frac{k_{\text{elim},Y}}{k_{\text{elim},Nu}}\right) = \beta_{\text{lg}}\left(\text{p}K_{a,\text{NuH}} - \text{p}K_{a,\text{YH}}\right).$$
   Thus, an alkoxide ($\text{p}K_a \approx 16$) attacking an acyl chloride ($\text{p}K_a(\text{HCl}) = -7$) faces $\Delta\text{p}K_a = 23$, making $\text{Cl}^-$ expulsion essentially irreversible; conversely, $\text{Cl}^-$ attacking an ester almost always re-expels $\text{Cl}^-$ back to reactants.
2. **Ground-State Resonance ($n_Y \to \pi^*_{C=O}$):** Nitrogen lone-pair donation into $\pi^*_{C=O}$ stabilizes planar amides by roughly $70\text{–}85\text{ kJ/mol}$ (creating a high $\text{C–N}$ rotational barrier and reduced carbonyl electrophilicity), whereas $\text{Cl}$ ($3p$–$2p$ mismatch) and $\text{SR}$ ($3p$–$2p$ mismatch) provide far weaker $\pi$-donation.

## 2. First-Principles Derivation: Steady-State Acyl Kinetics, Curved Brønsted Plots & Fischer Asymptotics

### 2.1 Steady-State Derivation of Commitment to Product and the Brønsted Breakpoint

Write the two-step addition–elimination mechanism explicitly with second-order nucleophilic attack ($k_1$), reverse expulsion of $\text{Nu}^-$ ($k_{-1}$), and forward expulsion of leaving group $\text{Y}^-$ ($k_2$):

$$\text{R–C(=O)–Y} + \text{Nu}^- \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \left[\text{R–C(O}^-\text{)(Nu)(Y)}\right] \xrightarrow{k_2} \text{R–C(=O)–Nu} + \text{Y}^-.$$

Applying the steady-state approximation to the high-energy tetrahedral intermediate $T^-$ ($d[T^-]/dt = k_1[\text{Acyl}][\text{Nu}^-] - (k_{-1} + k_2)[T^-] = 0$) yields the observed bimolecular acyl-transfer rate constant $k_{\text{obs}}$:

$$k_{\text{obs}} = \frac{k_1 k_2}{k_{-1} + k_2} = k_1 \cdot \underbrace{\frac{k_2 / k_{-1}}{1 + k_2 / k_{-1}}}_{f_{\text{prod}}}.$$

Here $f_{\text{prod}} \equiv k_{\text{obs}} / k_1$ is the **fractional commitment to product** (the probability that once $T^-$ forms, it collapses forward to product rather than reverting to reactants). Substituting the Brønsted partitioning relation $k_2 / k_{-1} = 10^{\beta_{\text{lg}}(\text{p}K_{a,\text{NuH}} - \text{p}K_{a,\text{YH}})}$ gives an exact closed-form expression for the transition across regimes:

$$f_{\text{prod}} = \frac{k_{\text{obs}}}{k_1} = \frac{1}{1 + 10^{-\beta_{\text{lg}}\left(\text{p}K_{a,\text{NuH}} - \text{p}K_{a,\text{YH}}\right)}}, \qquad \log_{10} k_{\text{obs}} = \log_{10} k_1 - \log_{10}\!\left(1 + 10^{-\beta_{\text{lg}}\Delta\text{p}K_a}\right).$$

Differentiating $\log_{10} k_{\text{obs}}$ with respect to $\text{p}K_{a,\text{NuH}}$ (at fixed leaving group $\text{Y}$) reveals the famous **curved Brønsted plot** characteristic of stepwise tetrahedral intermediates:

1. **Strongly basic nucleophile ($\text{p}K_{a,\text{NuH}} \gg \text{p}K_{a,\text{YH}}$, $\Delta\text{p}K_a > +3$):** $k_2 / k_{-1} \gg 1 \implies f_{\text{prod}} \to 1$ and $k_{\text{obs}} \approx k_1$. Attack is rate-determining, yielding a shallow Brønsted slope ($\beta_{\text{nuc}} \approx 0.2\text{–}0.3$).
2. **Symmetry breakpoint ($\text{p}K_{a,\text{NuH}} = \text{p}K_{a,\text{YH}}$, $\Delta\text{p}K_a = 0$):** For symmetric identity exchange ($k_2 = k_{-1}$), exactly $f_{\text{prod}} = 0.500$, producing a sharp downward bend in $\log_{10} k_{\text{obs}}$.
3. **Weakly basic nucleophile ($\text{p}K_{a,\text{NuH}} \ll \text{p}K_{a,\text{YH}}$, $\Delta\text{p}K_a < -3$):** $k_2 / k_{-1} \ll 1 \implies f_{\text{prod}} \approx k_2 / k_{-1}$ and $k_{\text{obs}} \approx (k_1/k_{-1})k_2 = K_1 k_2$. Tetrahedral collapse is rate-determining, steepening the Brønsted slope sharply ($\beta_{\text{nuc}} \approx 0.8\text{–}1.0$).

By contrast, a **concerted** single-step acyl substitution lacking any discrete tetrahedral intermediate exhibits a strictly **linear** Brønsted plot with no breakpoint at $\Delta\text{p}K_a = 0$—turning Brønsted curvature into an experimental proof of tetrahedral-intermediate existence.

### 2.2 Exact Fischer Esterification Quadratic Root and Excess-Alcohol Asymptotics

For reversible Fischer esterification ($\text{RCO}_2\text{H} + \text{R}'\text{OH} \rightleftharpoons \text{RCO}_2\text{R}' + \text{H}_2\text{O}$) starting from initial acid concentration $C_A$, alcohol concentration $C_B \ge C_A$, and zero initial products, mass action gives:

$$K_{\text{eq}} = \frac{x^2}{(C_A - x)(C_B - x)} \implies (K_{\text{eq}} - 1)x^2 - K_{\text{eq}}(C_A + C_B)x + K_{\text{eq}} C_A C_B = 0.$$

Selecting the physical root satisfying $0 < x < C_A$ yields (for $K_{\text{eq}} \neq 1$):

$$x = \frac{K_{\text{eq}}(C_A + C_B) - \sqrt{K_{\text{eq}}^2(C_A - C_B)^2 + 4 K_{\text{eq}} C_A C_B}}{2(K_{\text{eq}} - 1)},$$

and in the special thermoneutral case $K_{\text{eq}} = 1$, the quadratic term cancels identically to give $x = C_A C_B / (C_A + C_B)$. Defining excess ratio $\gamma = C_B / C_A > 1$ and fractional unreacted acid $\epsilon = 1 - x/C_A \ll 1$, substituting $x = C_A(1 - \epsilon)$ into the mass-action law yields the clean Le Chatelier asymptotic residual:

$$\frac{(1 - \epsilon)^2}{\epsilon(\gamma - 1 + \epsilon)} = K_{\text{eq}} \implies \epsilon \approx \frac{1}{K_{\text{eq}}(\gamma - 1)} \qquad (\gamma \gg 1 + K_{\text{eq}}^{-1}).$$

Thus, doubling the stoichiometric alcohol excess halves the remaining unreacted acid, whereas **basic saponification** bypasses equilibrium constraints completely by coupling ester hydrolysis to irreversible deprotonation of the resulting carboxylic acid ($\text{RCO}_2\text{H} + \text{R}'\text{O}^- \to \text{RCO}_2^- + \text{R}'\text{OH}$), contributing $\Delta G^\circ_{\text{deprot}} = -RT\ln(10)(16.0 - 4.8) = -63.9\text{ kJ/mol}$ ($K_{\text{deprot}} \approx 1.6 \times 10^{11}$).

## 3. Thermodynamically Downhill vs. Uphill Transacylation & Activation

Converting a less reactive acyl derivative to a more reactive one—such as converting a carboxylic acid ($\text{p}K_a(\text{OH}^-) \approx 15.7$) directly into an amide with a neutral amine—cannot proceed by simple nucleophilic addition–elimination because deprotonation yields an unreactive carboxylate salt ($\text{RCO}_2^- + \text{R}'\text{NH}_3^+$) with $\Delta G^\circ > 0$ for unactivated dehydration. Synthetic peptide/amide coupling overcomes this barrier by converting the hydroxyl into a **good leaving group** ($\text{p}K_a \approx 4\text{–}7$, e.g., $O$-acylisourea or HOBt/HOAt active ester, or acyl chloride), rendering amine attack thermodynamically downhill.

## 4. Quantitative Scaling and Regime Comparison

The table below maps tetrahedral commitment efficiency ($f_{\text{prod}}$ at $\beta_{\text{lg}} = 0.50$) and Fischer esterification conversion ($K_{\text{eq}} = 4.00, C_A = 1.00\text{ M}$) across key parameter regimes:

| Acyl-transfer / Fischer regime | Control variable ($\Delta\text{p}K_a$ or $\gamma = C_B/C_A$) | Exact ratio or conversion | Asymptotic / limiting insight | Rate-limiting step or yield driver |
| --- | ---: | ---: | --- | --- |
| Breakdown-limited acyl transfer | $\Delta\text{p}K_a = -6.0$ | $k_2/k_{-1} = 1.00 \times 10^{-3}$, $f_{\text{prod}} = 0.0010$ | $99.9\%$ reverts to reactants | Tetrahedral collapse ($k_2$) rate-limiting |
| Near-threshold aryl ester attack | $\Delta\text{p}K_a = -1.2$ | $k_2/k_{-1} = 0.251$, $f_{\text{prod}} = 0.2008$ | Mixed-control curvature zone | Comparable $k_{-1}$ and $k_2$ barriers |
| Symmetric identity breakpoint | $\Delta\text{p}K_a = 0.0$ | $k_2/k_{-1} = 1.000$, $f_{\text{prod}} = 0.5000$ | Exact Brønsted slope inflection | Equal reversion and product collapse |
| Addition-limited acyl transfer | $\Delta\text{p}K_a = +6.0$ | $k_2/k_{-1} = 1000$, $f_{\text{prod}} = 0.9990$ | $k_{\text{obs}} \approx k_1$ (irreversible collapse) | Nucleophilic attack ($k_1$) rate-limiting |
| Equimolar Fischer esterification | $\gamma = 1.0$ ($C_B = 1.00\text{ M}$) | $x = 0.6667\text{ M}$ ($66.7\%$) | Equilibrium ceiling without excess | Thermoneutral $\Delta G^\circ$ |
| Moderate excess Fischer | $\gamma = 3.0$ ($C_B = 3.00\text{ M}$) | $x = 0.9028\text{ M}$ ($90.3\%$) | Asymptote $1 - \epsilon = 87.5\%$ | Mass-action shift |
| Large excess Fischer | $\gamma = 10.0$ ($C_B = 10.0\text{ M}$) | $x = 0.9737\text{ M}$ ($97.4\%$) | Asymptote $1 - \epsilon = 97.2\%$ | High alcohol PMI trade-off |

## 5. Worked Numerical Example

Analyze synthetic acyl-transfer system **SynthAcyl-8** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Tetrahedral Partitioning Ratio:** Suppose a phenoxide nucleophile ($\text{p}K_{a,\text{ArOH}} = 10.0$) adds to a trifluoroethyl ester ($\text{p}K_{a,\text{CF}_3\text{CH}_2\text{OH}} = 12.4$) vs. an ethyl ester ($\text{p}K_{a,\text{EtOH}} = 16.0$) with Brønsted sensitivity $\beta_{\text{lg}} = 0.50$. For the ethyl ester:
   $$\log_{10}\!\left(\frac{k_{\text{elim,EtO}}}{k_{\text{elim,ArO}}}\right) = 0.50(10.0 - 16.0) = -3.00 \implies \frac{k_{\text{fwd}}}{k_{\text{rev}}} = 10^{-3.00} = 1.00 \times 10^{-3}$$
   (meaning $99.9\%$ collapses back to starting ethyl ester). For the trifluoroethyl ester, $\Delta\text{p}K_a = 10.0 - 12.4 = -2.4 \implies k_{\text{fwd}}/k_{\text{rev}} = 10^{-1.20} = 0.0631$, giving steady-state product commitment $f_{\text{prod}} = 0.0631 / 1.0631 = 0.0594$.
2. **Fischer Esterification Equilibrium Conversion:** With $C_A = 1.00\text{ M}$ carboxylic acid, $C_B = 3.00\text{ M}$ alcohol, and $K_{\text{eq}} = 4.00$:
   $$3x^2 - 16.0x + 12.0 = 0 \implies x = \frac{16.0 - \sqrt{256.0 - 144.0}}{6} = \frac{16.0 - 10.5830}{6} = 0.9028\text{ M},$$
   corresponding to $90.3\%$ conversion of the limiting carboxylic acid.

## 6. Model Breakdown and Experimental Confounders

Simple leaving-group $\text{p}K_a$ and ideal Fischer mass-action models break down under four experimental confounders:

- **Concerted acyl transfer with ultra-good leaving groups:** When leaving-group $\text{p}K_a$ drops extremely low (e.g., 2,4-dinitrophenoxide or acylpyridinium ions), the lifetime of $T^-$ shrinks below a single bond vibration ($\sim 10^{-13}\text{ s}$), collapsing the two-step surface into a concerted $S_N2$-like displacement with no Brønsted curvature.
- **General-base catalysis and proton-transfer timing:** Neutral nucleophiles ($\text{RNH}_2, \text{ROH}$) initially form a zwitterionic tetrahedral intermediate $T^{\pm}$ whose proton-transfer rate can become rate-limiting; second molecules of amine or buffer bases catalyze proton shuttling (producing third-order kinetics $v \propto [\text{Ester}][\text{RNH}_2]^2$) and shifting effective $\beta_{\text{lg}}$.
- **Elimination–addition (ketene) and $A_{\text{AL}}1$ cleavage anomalies:** Acyl chlorides carrying an $\alpha$-proton in the presence of strong tertiary amine bases can eliminate $\text{HCl}$ to a reactive **ketene** ($\text{RCH=C=O}$) rather than proceeding through $T^-$; likewise, *tert*-butyl esters hydrolyze in strong acid via $A_{\text{AL}}1$ carbocation cleavage ($\text{O–CMe}_3$ fission) rather than acyl-oxygen $A_{\text{AC}}2$ attack.
- **Non-ideal activity coefficients and $\alpha$-racemization in peptide coupling:** At high alcohol concentrations ($\gamma = 10$), solution dielectric constant and water activity deviate sharply from dilute-solution $K_{\text{eq}}$. In chiral amino-acid couplings, over-activated acyl intermediates cyclize reversibly into **oxazolones**, scrambling $\alpha$-stereocenters unless suppressed by mild HOBt/HOAt active esters.

## 7. Assumptions and Scope Boundaries

The leaving-group $\text{p}K_a$ ladder applies to uncatalyzed/anionic tetrahedral intermediates; general-acid or general-base catalysis shifts effective $\beta_{\text{lg}}$ and proton-transfer timing. Fischer esterification mass-action assumes constant activity coefficients across molar concentrations. All parameters are synthetic theoretical models without wet-lab coupling protocols.
