# Aldehydes, Ketones, Acetals, Imines & Wittig / Horner–Wadsworth–Emmons Stereocontrol

**Module:** 7 (`organic-chemistry-2-7`) | **Scope:** Theoretical & synthetic carbonyl equilibria and olefination modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 19.1](https://openstax.org/books/organic-chemistry/pages/19-1-naming-aldehydes-and-ketones).

## 1. Hydration & Acetal Equilibria: Electronic and Steric Drivers

Nucleophilic addition to a $\text{C=O}$ bond converts a trigonal planar $sp^2$ carbonyl carbon ($120^\circ$) into a tetrahedral $sp^3$ adduct ($109.5^\circ$). Consequently, both **steric crowding** and **electronic polarization** govern equilibrium constants:

- **Hydration ($K'_{\text{hyd}} = [\text{R}_2\text{C(OH)}_2] / [\text{R}_2\text{C=O}]$ in aqueous reference):**
  - Formaldehyde ($\text{H}_2\text{C=O}$, minimal sterics, zero inductive stabilization of $\text{C=O}$) is $>99.9\%$ hydrated ($K'_{\text{hyd}} \approx 2.0 \times 10^{3}$).
  - Acetaldehyde ($\text{CH}_3\text{CHO}$) has $K'_{\text{hyd}} \approx 1.06$ ($f_{\text{hyd}} = 51\%$), whereas acetone ($(\text{CH}_3)_2\text{C=O}$) drops to $K'_{\text{hyd}} \approx 1.4 \times 10^{-3}$ ($f_{\text{hyd}} = 0.14\%$) because two alkyl donors stabilize the $sp^2$ carbonyl and crowd the $sp^3$ hydrate.
  - Strong electron-withdrawing groups ($\text{CF}_3\text{CHO}$ or chloral $\text{Cl}_3\text{CCHO}$) destabilize the partial positive carbonyl carbon ($\delta^+$) and stabilize the gem-diol inductively, driving $f_{\text{hyd}} \to 100\%$.
  Given standard hydration free energy $\Delta G^\circ_{\text{hyd}}$ at $T$, the equilibrium constant and hydrate fraction are:
  $$K'_{\text{hyd}} = \exp\!\left(-\frac{\Delta G^\circ_{\text{hyd}}}{R T}\right), \qquad f_{\text{hyd}} = \frac{K'_{\text{hyd}}}{1 + K'_{\text{hyd}}}.$$
- **Acetal Formation & Protecting-Group Thermodynamics:** Converting a ketone + $2$ equivalents of alcohol (or $1$ equiv of ethylene glycol) into a cyclic acetal + $\text{H}_2\text{O}$ requires **acid catalysis** (protonating the hemiacetal $\text{–OH}$ to depart as $\text{H}_2\text{O}$ via an oxocarbenium intermediate). Because $\Delta G^\circ$ for acyclic acetalization of ketones is slightly positive or near zero, high conversion relies on mass-action removal of $\text{H}_2\text{O}$ (or intramolecular entropic advantage of 5-membered 1,3-dioxolanes). Acetals remain kinetically inert to strong bases, nucleophiles, and hydrides because $\text{RO}^-$ is a poor leaving group without protonation.

## 2. First-Principles Derivation: Imine Steady-State Bell Curve, Cyclic Acetal Mass Action & Curtin–Hammett Olefination

### 2.1 Exact Steady-State Proof of the Bell-Shaped Imine pH–Rate Maximum

Model imine condensation between a carbonyl $C$ and a primary amine pool $[\text{B}]_{\text{tot}} = [\text{RNH}_2] + [\text{RNH}_3^+]$ via rapid amine protonation equilibrium ($K_{aH} = [\text{RNH}_2][\text{H}^+] / [\text{RNH}_3^+]$), reversible nucleophilic attack forming carbinolamine $I$ ($k_1, k_{-1}$), and acid-catalyzed dehydration to the imine ($k_2[\text{H}^+]$):

$$C + \text{RNH}_2 \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} I \xrightarrow{k_2[\text{H}^+]} \text{Imine} + \text{H}_2\text{O}.$$

Applying the steady-state approximation to carbinolamine $I$ ($d[I]/dt = 0$) and substituting the free-amine fraction $[\text{RNH}_2] = [\text{B}]_{\text{tot}} K_{aH} / (K_{aH} + [\text{H}^+])$ yields the exact rate law:

$$v\left([\text{H}^+]\right) = k_2[\text{H}^+][I] = \frac{k_1 k_2 K_{aH} [C][\text{B}]_{\text{tot}}\,[\text{H}^+]}{\left(K_{aH} + [\text{H}^+]\right)\left(k_{-1} + k_2[\text{H}^+]\right)}.$$

Define the kinetic crossover acidity constant $K_{\text{cross}} \equiv k_{-1} / k_2$ (the $[\text{H}^+]$ at which carbinolamine reversion equals forward dehydration, so $\text{p}K_{\text{cross}} = -\log_{10}(k_{-1}/k_2)$). Factoring $k_2$ out of the denominator gives:

$$v\left([\text{H}^+]\right) = k_1 K_{aH}[C][\text{B}]_{\text{tot}} \cdot \frac{[\text{H}^+]}{\left(K_{aH} + [\text{H}^+]\right)\left(K_{\text{cross}} + [\text{H}^+]\right)}.$$

To locate the exact kinetic optimum, differentiate $\ln v$ with respect to $[\text{H}^+]$ and set it to zero:

$$\frac{d \ln v}{d [\text{H}^+]} = \frac{1}{[\text{H}^+]} - \frac{1}{K_{aH} + [\text{H}^+]} - \frac{1}{K_{\text{cross}} + [\text{H}^+]} = 0 \implies \left(K_{aH} + [\text{H}^+]\right)\left(K_{\text{cross}} + [\text{H}^+]\right) = [\text{H}^+]\left(K_{aH} + K_{\text{cross}} + 2[\text{H}^+]\right).$$

Canceling the linear terms leaves $[\text{H}^+]_{\text{opt}}^2 = K_{aH} K_{\text{cross}}$, proving rigorously from first principles that the maximum rate occurs at the exact geometric mean of $[\text{H}^+]$—which is the arithmetic midpoint in $\text{pH}$:

$$[\text{H}^+]_{\text{opt}} = \sqrt{K_{aH} K_{\text{cross}}} \implies \text{pH}_{\text{opt}} = \frac{1}{2}\left(\text{p}K_{aH} + \text{p}K_{\text{cross}}\right).$$

Notice the two asymptotic wings visible directly from the rate law:
- For $[\text{H}^+] \gg K_{aH}, K_{\text{cross}}$ (very low $\text{pH}$): $v \propto [\text{H}^+]^{-1}$ (nucleophilic attack rate-limiting; amine protonation starves free $\text{RNH}_2$).
- For $[\text{H}^+] \ll K_{aH}, K_{\text{cross}}$ (high $\text{pH}$): $v \propto [\text{H}^+]$ (acid-catalyzed carbinolamine dehydration rate-limiting).

### 2.2 Cyclic Acetal Equilibrium Quadratic and Water-Removal Scaling

For 1:1 cyclic acetalization ($\text{Ketone} + \text{Diol} \rightleftharpoons \text{Acetal} + \text{H}_2\text{O}$) starting from initial concentrations $C_K$ and $C_D$ with zero initial acetal or water, mass action $x^2 / ((C_K - x)(C_D - x)) = K_{\text{eq}}$ rearranges to the quadratic:

$$(K_{\text{eq}} - 1)x^2 - K_{\text{eq}}(C_K + C_D)x + K_{\text{eq}} C_K C_D = 0.$$

At $K_{\text{eq}} = 2.50$ and equimolar $C_K = C_D = 1.00\text{ M}$, conversion stalls at $x = 0.6126\text{ M}$ ($61.3\%$); doubling the diol ($C_D = 2.00\text{ M}$) raises conversion to $79.2\%$, while maintaining a fixed residual water concentration $[\text{H}_2\text{O}]_{\text{ss}}$ reduces the equilibrium condition to linear partitioning $[\text{Acetal}]/[\text{Ketone}] = K_{\text{eq}} [\text{Diol}] / [\text{H}_2\text{O}]_{\text{ss}}$, allowing conversion $> 99\%$ whenever $[\text{H}_2\text{O}]_{\text{ss}} \ll K_{\text{eq}}[\text{Diol}]$.

### 2.3 Curtin–Hammett Stereocontrol in Reversible HWE vs. Irreversible Wittig Olefination

In Horner–Wadsworth–Emmons (HWE) olefination, nucleophilic addition of a phosphonate-stabilized carbanion to an aldehyde reversibly forms two diastereomeric oxyanion/oxaphosphetane intermediates—*erythro* (leading via *syn*-elimination to the $(Z)$-alkene at rate $k_Z$) and *threo* (leading to the $(E)$-alkene at rate $k_E$). When reversible retro-addition equilibrates the two intermediates faster than irreversible phosphate elimination ($k_{\text{rev}} \gg k_E, k_Z$), the **Curtin–Hammett principle** governs product stereochemistry:

$$\frac{[E]}{[Z]} = \frac{k_E[\text{threo}]}{k_Z[\text{erythro}]} = K_{\text{eq}}\,\frac{k_E}{k_Z} = \exp\!\left(-\frac{\Delta G^\circ_{\text{threo}-\text{erythro}}}{R T}\right)\exp\!\left(\frac{\Delta G^\ddagger_{\text{elim},Z} - \Delta G^\ddagger_{\text{elim},E}}{R T}\right) = \exp\!\left(\frac{G^\ddagger_Z - G^\ddagger_E}{R T}\right).$$

Critically, the ground-state intermediate energy cancels out of the absolute transition-state difference $G^\ddagger_Z - G^\ddagger_E$! Even if *erythro* is more stable than *threo* at equilibrium ($\Delta G^\circ_{\text{threo}-\text{erythro}} = +2.20\text{ kJ/mol} \implies K_{\text{eq}} = 0.412 < 1$), a lower *trans*-oxaphosphetane elimination barrier ($\Delta G^\ddagger_{\text{elim},Z} - \Delta G^\ddagger_{\text{elim},E} = +8.80\text{ kJ/mol}$, giving $k_E / k_Z = 34.81$) produces an overall ratio $[E]/[Z] = 0.4117 \times 34.809 = \exp((8.80 - 2.20)/2.47896) = 14.33$ ($93.5\%\ E$).

## 3. Imine/Enamine Mechanisms & Wittig / HWE Stereochemical Selection

Reaction of a carbonyl compound with a primary amine ($\text{RNH}_2$) yields an imine ($\text{R}_2\text{C=NR}'$), whereas secondary amines ($\text{R}'_2\text{NH}$) form an iminium ion lacking an $\text{N–H}$ proton and instead lose an $\alpha$-proton to form a nucleophilic **enamine** ($\text{C=C–NR}'_2$).

Phosphorus-stabilized carbanions convert aldehydes and ketones into regio-pure alkenes with predictable $(E)/(Z)$ stereocontrol:

1. **Non-Stabilized Wittig Ylides ($\text{R}_3\text{P}^+\text{–C}^-\text{HR}'$, $R'$ = alkyl):** Undergo rapid, **irreversible** $[2+2]$-like cycloaddition via a puckered transition state that minimizes steric clash by placing substituents *cis* in the **oxaphosphetane** intermediate. Stereospecific *syn* elimination of $\text{Ph}_3\text{P=O}$ yields predominantly the **$(Z)$-alkene** (kinetic addition control).
2. **Stabilized Wittig Ylides ($\text{R}_3\text{P}^+\text{–C}^-\text{H(EWG)}$, $\text{EWG} = \text{CO}_2\text{Me}, \text{CN}$):** React through a later, product-like planar transition state where dipole and steric minimization favors the *trans*-oxaphosphetane, yielding predominantly the **$(E)$-alkene**.
3. **Horner–Wadsworth–Emmons (HWE) Reaction:** Employs phosphonate-stabilized carbanions $((\text{RO})_2\text{P(=O)C}^-\text{H–EWG})$, which are more nucleophilic than stabilized Wittig ylides and produce water-soluble dialkyl phosphate byproducts instead of $\text{Ph}_3\text{P=O}$. Curtin–Hammett reversible addition + selective elimination favors the **$(E)$-alkene** cleanly, whereas fluorinated Still–Gennari phosphonates ($(\text{CF}_3\text{CH}_2\text{O})_2\text{P(=O)CH}_2\text{EWG}$) accelerate irreversible *cis*-oxaphosphetane collapse to invert stereoselectivity to the **$(Z)$-alkene**.

## 4. Quantitative Scaling and Regime Comparison

The table below compares carbonyl equilibrium, imine pH-crossover, cyclic acetal mass action, and Curtin–Hammett HWE olefination scaling at $298.15\text{ K}$:

| Carbonyl / olefination regime | Governing equation | Representative parameters | Quantitative output | Controlling mechanism |
| --- | --- | --- | ---: | --- |
| Formaldehyde hydration | $f_{\text{hyd}} = K'/(1 + K')$ | $K'_{\text{hyd}} = 2.0 \times 10^{3}$ | $f_{\text{hyd}} = 0.9995$ | Minimal sterics, zero alkyl donor |
| Acetone hydration | $f_{\text{hyd}} = K'/(1 + K')$ | $K'_{\text{hyd}} = 1.4 \times 10^{-3}$ | $f_{\text{hyd}} = 0.0014$ | Two alkyl donors stabilize $sp^2$ C=O |
| Cyclic acetal ($1:1$ vs. $1:5$ diol) | Quadratic mass action ($K_{\text{eq}} = 2.50$) | $C_D = 1.00\text{ M} \to 5.00\text{ M}$ | $61.3\% \to 91.8\%$ | Le Chatelier excess shifts conversion |
| Imine bell-curve optimum | $\text{pH}_{\text{opt}} = \frac{1}{2}(\text{p}K_{aH} + \text{p}K_{\text{cross}})$ | $\text{p}K_{aH} = 6.40, \text{p}K_{\text{cross}} = 3.20$ | $\text{pH}_{\text{opt}} = 4.80$ | Balances free $\text{RNH}_2$ vs. acid dehydration |
| HWE Curtin–Hammett ($E/Z$) | $[E]/[Z] = K_{\text{eq}}(k_E/k_Z)$ | $\Delta G^\circ = +2.20, \Delta\Delta G^\ddagger = +8.80\text{ kJ/mol}$ | $[E]/[Z] = 14.33$ ($93.5\%\ E$) | Absolute TS difference overrides $K_{\text{eq}} < 1$ |

## 5. Worked Numerical Example

Analyze synthetic carbonyl manifold **SynthCarb-7** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Hydrate Fraction:** Suppose synthetic fluorinated aldehyde **SynthAld-7** has $\Delta G^\circ_{\text{hyd}} = -6.80\text{ kJ/mol}$ at $298.15\text{ K}$. Then:
   $$K'_{\text{hyd}} = \exp\!\left(\frac{6.80}{2.47896}\right) = 15.535, \qquad f_{\text{hyd}} = \frac{15.535}{1 + 15.535} = 0.9395\ (94.0\%).$$
2. **HWE $(E):(Z)$ Stereocontrol:** If an HWE olefination transition state favors the $(E)$-pathway over $(Z)$ by $\Delta\Delta G^\ddagger = 7.80\text{ kJ/mol}$ at $298.15\text{ K}$, then:
   $$\frac{[E]}{[Z]} = \exp\!\left(\frac{7.80}{2.47896}\right) = 23.254, \qquad f_E = \frac{23.254}{24.254} = 0.9588\ (95.9\%\ E).$$
3. **Imine Optimal pH Crossover:** In a two-state crossover model pairing hydroxylamine ($\text{p}K_{aH} = 6.00$) with an acid catalyst crossover ($\text{p}K_{\text{cross}} = 3.60$), the kinetic optimum sits at $\text{pH}_{\text{opt}} = \frac{1}{2}(6.00 + 3.60) = 4.80\text{ pH}$.

## 6. Model Breakdown and Experimental Confounders

Idealized carbonyl equilibrium and olefination stereocontrol models encounter four key confounders:

- **Lithium-salt aggregation in Wittig olefination:** High $(Z)$-selectivity of non-stabilized Wittig ylides requires **salt-free** conditions (typically $\text{KHMDS}$ or $\text{NaHMDS}$ counterions). Soluble $\text{Li}^+$ halides coordinate oxyanions strongly, slowing ring closure and opening reversible betaine/oxaphosphetane equilibration ("Schlosser drift") that erodes $(Z)$-selectivity toward $(E)$-rich mixtures.
- **General acid/base buffer catalysis in imine kinetics:** The two-$\text{p}K_a$ bell-curve derivation tracks only specific hydronium catalysis ($k_2[\text{H}^+]$). At high buffer concentrations, undissociated buffer acid $\text{HA}$ catalyzes carbinolamine dehydration directly ($k_{\text{HA}}[\text{HA}]$), broadening the rate peak and shifting $\text{pH}_{\text{opt}}$ away from the exact arithmetic midpoint.
- **Hemiacetal oligomerization and steric blockade:** Formaldehyde and simple aldehydes polymerize reversibly into linear polyoxymethylene oligomers or cyclic trimers (trioxane) at high concentration, deviating from simple monomeric $K'_{\text{hyd}}$ stoichiometry; conversely, severely hindered ketones (e.g., di-*tert*-butyl ketone) resist acetalization and Wittig olefination kinetically despite favorable thermodynamic $\text{P=O}$ bond formation.
- **Hydrolytic instability of unsubstituted imines:** Simple aliphatic aldimines often hydrolyze rapidly back to carbonyl + amine upon aqueous contact, whereas oximes ($\text{C=N–OH}$) and hydrazones ($\text{C=N–NR}_2$) gain strong $n_{\text{O/N}} \to \pi^*_{\text{C=N}}$ resonance stabilization that drives $K_{\text{eq}}$ overwhelmingly toward condensation.

## 7. Assumptions and Scope Boundaries

Apparent $K'_{\text{hyd}}$ absorbs solvent water activity into the standard state. Oxaphosphetane stereochemical models neglect lithium-salt aggregation unless explicitly parameterized. All parameters are synthetic theoretical models with zero operational synthesis protocols or solvent-handling recipes.
