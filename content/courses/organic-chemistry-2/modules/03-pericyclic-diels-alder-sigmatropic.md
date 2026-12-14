# Pericyclic Reactions II: Diels–Alder FMO Gaps, Endo Selectivity & Sigmatropic Shifts

**Module:** 3 (`organic-chemistry-2-3`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [OpenStax 14.4](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction), and [OpenStax 30.1](https://openstax.org/books/organic-chemistry/pages/30-1-molecular-orbitals-of-conjugated-pi-systems).

## 1. [4+2] Cycloaddition Symmetry & Klopman–Salem FMO Perturbation

The Diels–Alder reaction is a concerted thermal $[4\pi_s + 2\pi_s]$ cycloaddition between a conjugated 1,3-diene (in the *s-cis* conformation) and a substituted alkene or alkyne dienophile. Under Woodward–Hoffmann rules, six $\pi$-electrons ($4n+2$, $n=1$) reacting suprafacially on both components constitute a Hückel-aromatic transition state, making thermal $[4+2]$ cycloaddition symmetry-allowed whereas thermal $[2\pi_s + 2\pi_s]$ cycloaddition ($4n$, $n=1$) is symmetry-forbidden.

Quantitative reactivity and regioselectivity in Diels–Alder cycloadditions follow the second-order **Klopman–Salem frontier molecular orbital (FMO)** perturbation expression for donor–acceptor stabilization between frontier orbitals $A$ and $B$:

$$\Delta E_{\text{FMO}} \propto -\frac{(c_{1A}c_{1B} + c_{4A}c_{2B})^2 \beta_{\text{TS}}^2}{|E_{\text{HOMO}} - E_{\text{LUMO}}|}.$$

Two complementary electronic regimes emerge immediately from the denominator $|E_{\text{HOMO}} - E_{\text{LUMO}}|$:

- **Normal Electron-Demand Diels–Alder (NEDDA):** Electron-donating groups (EDGs, such as $-\text{OMe}, -\text{NR}_2, -\text{Me}$) on the diene raise $E_{\text{HOMO,diene}}$, while electron-withdrawing groups (EWGs, such as $-\text{CHO}, -\text{CO}_2\text{Me}, -\text{CN}, -\text{NO}_2$) on the dienophile lower $E_{\text{LUMO,dienophile}}$. Thus, $|E_{\text{HOMO,diene}} - E_{\text{LUMO,dienophile}}| < |E_{\text{HOMO,dienophile}} - E_{\text{LUMO,diene}}|$, and the diene-HOMO / dienophile-LUMO interaction dominates.
- **Inverse Electron-Demand Diels–Alder (IEDDA):** An electron-poor diene (bearing EWGs or electronegative ring nitrogens, e.g., tetrazines) paired with an electron-rich dienophile (e.g., enamine or vinyl ether) reverses the gap so that $|E_{\text{HOMO,dienophile}} - E_{\text{LUMO,diene}}|$ is smaller and controls the rate.

Because the transition-state stabilization $\Delta E_{\text{FMO}}$ scales inversely with the frontier gap $\Delta E_{\text{gap}}$, reducing $\Delta E_{\text{gap}}$ lowers $\Delta G^\ddagger$ and accelerates cycloaddition exponentially.

## 2. Regioselectivity & Endo Stereoselectivity

For an unsymmetrically substituted diene and dienophile, the numerator $(c_{1A}c_{1B} + c_{4A}c_{2B})^2$ maximizes when the **largest terminal orbital coefficients** of the dominant HOMO and LUMO pair align at the same forming $\sigma$-bond. Practically, a 1-substituted EDG diene + EWG dienophile favors the **1,2 ("ortho")** cyclohexene adduct, while a 2-substituted EDG diene + EWG dienophile favors the **1,4 ("para")** adduct—never the 1,3 ("meta") isomer as the major kinetic product.

Stereochemically, cyclic and acyclic dienes exhibit three conservation rules:
1. **Stereospecific *syn* addition:** *Cis*-disubstituted dienophiles preserve their *cis* relationship in the cyclohexene product; *trans* dienophiles preserve *trans* geometry.
2. **Diene out/in mapping:** When a diene reacts in its *s-cis* conformation, the two "outer" terminal substituents end up *cis* to one another on the cyclohexene ring, and the two "inner" substituents end up *cis* to each other.
3. **Alder Endo Rule:** When the dienophile bears an unsaturated EWG (such as $-\text{C=O}$ or $-\text{CN}$), the **endo** transition state—which tucks the EWG *underneath* the $\pi$-system of the diene—experiences stabilizing **secondary orbital overlap** between the $\pi^*$ orbital of the EWG carbonyl carbon and $C_2/C_3$ of the diene HOMO. Although the *exo* adduct is typically less sterically congested (thermodynamically favored), the *endo* adduct has a lower activation barrier ($\Delta G^\ddagger_{\text{endo}} < \Delta G^\ddagger_{\text{exo}}$) and dominates under kinetic control:
   $$\frac{[\text{endo}]}{[\text{exo}]} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{exo}} - \Delta G^\ddagger_{\text{endo}}}{R T}\right).$$

## 3. [3,3]-Sigmatropic Rearrangements: Cope, Oxy-Cope & Claisen

A **sigmatropic rearrangement** migrates a $\sigma$-bond flanked by one or more $\pi$-systems to a new position, indexed $[i, j]$ by counting atoms along each fragment from the breaking $\sigma$-bond ($1, 1'$) to the forming $\sigma$-bond ($i, j$). Thus, the **Cope rearrangement** of a 1,5-diene and the **Claisen rearrangement** of an allyl vinyl ether are concerted thermal **[3,3]-sigmatropic rearrangements** ($6\pi$ electrons, 6-membered chair-like transition state):

- **Stereochemical Chair Control:** Because the 6-membered chair transition state minimizes eclipsing interactions and places large substituents in pseudo-equatorial positions, $(E)$- vs. $(Z)$-double-bond geometry in the 1,5-diene or allyl vinyl ether maps stereospecifically onto the product alkene geometry and vicinal stereocenters.
- **Thermodynamic Driving Forces:** A degenerate unsubstituted Cope rearrangement has $\Delta G^\circ = 0$, whereas the **Claisen rearrangement** gains roughly $60\text{–}85\text{ kJ/mol}$ of thermodynamic driving force by converting a $\text{C=C}$ $\pi$-bond and $\text{C–O}$ $\sigma$-bond into a stronger $\text{C=O}$ carbonyl bond. Similarly, the **anionic oxy-Cope rearrangement** (deprotonating a 3-hydroxy-1,5-diene with base) lowers $\Delta G^\ddagger$ by $40\text{–}70\text{ kJ/mol}$ via oxyanion $\sigma$-bond weakening and drives the reaction irreversibly to an enolate/ketone product.

## 4. Worked Numerical Example

Consider synthetic diene–dienophile pair **SynthDA-3** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **FMO Gap Comparison (NEDDA vs. IEDDA):** Suppose diene $D$ has $E_{\text{HOMO}} = -560.0\text{ kJ/mol}$ and $E_{\text{LUMO}} = -95.0\text{ kJ/mol}$, while dienophile $A$ has $E_{\text{HOMO}} = -645.0\text{ kJ/mol}$ and $E_{\text{LUMO}} = -195.0\text{ kJ/mol}$.
   - Normal-demand gap: $|E_{\text{HOMO},D} - E_{\text{LUMO},A}| = |-560.0 - (-195.0)| = 365.0\text{ kJ/mol}$.
   - Inverse-demand gap: $|E_{\text{HOMO},A} - E_{\text{LUMO},D}| = |-645.0 - (-95.0)| = 550.0\text{ kJ/mol}$.
   Because $365.0 < 550.0\text{ kJ/mol}$, the reaction is **normal electron demand**.
2. **Endo:Exo Kinetic Selectivity:** If secondary orbital overlap lowers $\Delta G^\ddagger_{\text{endo}}$ relative to $\Delta G^\ddagger_{\text{exo}}$ by $\Delta\Delta G^\ddagger = 6.20\text{ kJ/mol}$ at $298.15\text{ K}$:
   $$\frac{[\text{endo}]}{[\text{exo}]} = \exp\!\left(\frac{6.20}{2.47896}\right) = \exp(2.50105) = 12.195,$$
   corresponding to an endo diastereomeric fraction of $12.195 / 13.195 = 0.9242$ ($92.4\%$).
3. **Oxy-Cope Rate Acceleration:** If converting a neutral oxy-Cope hydroxyl to its potassium alkoxide lowers $\Delta G^\ddagger$ by $45.0\text{ kJ/mol}$ at $298.15\text{ K}$, the rate constant increases by $\exp(45.0 / 2.47896) = 7.65 \times 10^{7}$.

## 5. Assumptions and Scope Boundaries

FMO perturbation neglects transition-state distortion energy (captured more fully in Distortion–Interaction / Activation-Strain models) and steric clashes that can invert *endo/exo* selectivity or force stepwise biradical/zwitterionic pathways in highly polarized pairs. All values are synthetic theoretical parameters without wet-lab solvent/thermal procedures.
