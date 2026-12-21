# Pericyclic Reactions II: Diels–Alder FMO Gaps, Endo Selectivity & Sigmatropic Shifts

**Module:** 3 (`organic-chemistry-2-3`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [OpenStax 14.4](https://openstax.org/books/organic-chemistry/pages/14-4-the-diels-alder-cycloaddition-reaction), and [OpenStax 30.1](https://openstax.org/books/organic-chemistry/pages/30-1-molecular-orbitals-of-conjugated-pi-systems).

## 1. [4+2] Cycloaddition Symmetry & Klopman–Salem FMO Perturbation

The Diels–Alder reaction is a concerted thermal $[4\pi_s + 2\pi_s]$ cycloaddition between a conjugated 1,3-diene (in the *s-cis* conformation) and a substituted alkene or alkyne dienophile. Under Woodward–Hoffmann rules, six $\pi$-electrons ($4n+2$, $n=1$) reacting suprafacially on both components constitute a Hückel-aromatic transition state, making thermal $[4+2]$ cycloaddition symmetry-allowed whereas thermal $[2\pi_s + 2\pi_s]$ cycloaddition ($4n$, $n=1$) is symmetry-forbidden.

Quantitative reactivity and regioselectivity in Diels–Alder cycloadditions follow the second-order **Klopman–Salem frontier molecular orbital (FMO)** perturbation expression for donor–acceptor stabilization between frontier orbitals $A$ and $B$:

$$\Delta E_{\text{FMO}} \propto -\frac{(c_{1A}c_{1B} + c_{4A}c_{2B})^2 \beta_{\text{TS}}^2}{|E_{\text{HOMO}} - E_{\text{LUMO}}|}.$$

Two complementary electronic regimes emerge immediately from the denominator $|E_{\text{HOMO}} - E_{\text{LUMO}}|$:

- **Normal Electron-Demand Diels–Alder (NEDDA):** Electron-donating groups (EDGs, such as $-\text{OMe}, -\text{NR}_2, -\text{Me}$) on the diene raise $E_{\text{HOMO,diene}}$, while electron-withdrawing groups (EWGs, such as $-\text{CHO}, -\text{CO}_2\text{Me}, -\text{CN}, -\text{NO}_2$) on the dienophile lower $E_{\text{LUMO,dienophile}}$. Thus, $|E_{\text{HOMO,diene}} - E_{\text{LUMO,dienophile}}| < |E_{\text{HOMO,dienophile}} - E_{\text{LUMO,diene}}|$, and the diene-HOMO / dienophile-LUMO interaction dominates.
- **Inverse Electron-Demand Diels–Alder (IEDDA):** An electron-poor diene (bearing EWGs or electronegative ring nitrogens, e.g., tetrazines) paired with an electron-rich dienophile (e.g., enamine or vinyl ether) reverses the gap so that $|E_{\text{HOMO,dienophile}} - E_{\text{LUMO,diene}}|$ is smaller and controls the rate.

Because the transition-state stabilization $\Delta E_{\text{FMO}}$ scales inversely with the frontier gap $\Delta E_{\text{gap}}$, reducing $\Delta E_{\text{gap}}$ lowers $\Delta G^\ddagger$ and accelerates cycloaddition exponentially.

## 2. First-Principles Derivation: FMO Regioselectivity Proof, Activation Strain & *s-cis* Pre-Equilibrium

### 2.1 Rayleigh–Schrödinger Perturbation Proof of the "Ortho/Para" Rule

Expanding the interaction energy of two approaching closed-shell $\pi$-systems $D$ (diene) and $A$ (dienophile) to second order in their intermolecular resonance coupling $\hat{V}$ yields the **Klopman–Salem equation**:

$$\Delta E_{\text{int}} = \underbrace{-\sum_{a,b}\left(q_a + q_b\right)\beta_{ab} S_{ab}}_{\text{Pauli closed-shell repulsion}} + \underbrace{\sum_{r < s}\frac{Q_r Q_s}{\varepsilon R_{rs}}}_{\text{Coulombic}} - \underbrace{2\sum_{i \in \text{occ}(D)}\sum_{j \in \text{unocc}(A)}\frac{\left(\sum_{a,b} c_{ai}c_{bj}\beta_{ab}\right)^2}{E_j - E_i} - 2\sum_{m \in \text{occ}(A)}\sum_{n \in \text{unocc}(D)}\frac{\left(\sum_{a,b} c_{am}c_{bn}\beta_{ab}\right)^2}{E_n - E_m}}_{\text{Donor–acceptor charge-transfer stabilization}}.$$

Because the denominator $E_j - E_i$ is smallest for the closest occupied–unoccupied pair (the **frontier** HOMO–LUMO pair), truncating the double sum to the dominant frontier pair recovers the FMO stabilization term. Now test the two competing regioisomeric alignments of an unsymmetrical diene (terminal HOMO magnitudes $|c_L| > |c_S|$) and an unsymmetrical dienophile (terminal LUMO magnitudes $|c'_L| > |c'_S|$), assuming comparable initial bond-forming resonance integrals $\beta_{11} \approx \beta_{42} \approx \beta_{\text{TS}}$:

- **Matched (large–large + small–small) alignment:** Numerator $N_{\text{match}} = (c_L c'_L + c_S c'_S)^2$.
- **Mismatched (large–small + small–large) alignment:** Numerator $N_{\text{mis}} = (c_L c'_S + c_S c'_L)^2$.

Taking their exact algebraic difference immediately factors out the cross terms:

$$N_{\text{match}} - N_{\text{mis}} = \left(c_L^2 c'^2_L + 2 c_L c_S c'_L c'_S + c_S^2 c'^2_S\right) - \left(c_L^2 c'^2_S + 2 c_L c_S c'_L c'_S + c_S^2 c'^2_L\right) = \left(c_L^2 - c_S^2\right)\left(c'^2_L - c'^2_S\right) > 0.$$

Since $|c_L| > |c_S|$ and $|c'_L| > |c'_S|$, both parenthesized factors are strictly positive, proving mathematically that **large-to-large frontier coefficient alignment always yields larger FMO stabilization** than mismatched alignment. For example, if a polarized 1-EDG diene has $|c_4| = 0.58 > |c_1| = 0.36$ and an EWG-alkene LUMO has $|c_{\beta}| = 0.62 > |c_{\alpha}| = 0.41$, then $N_{\text{match}} = (0.58 \times 0.62 + 0.36 \times 0.41)^2 = 0.2573$ versus $N_{\text{mis}} = (0.58 \times 0.41 + 0.36 \times 0.62)^2 = 0.2125$ (difference $+0.0447 = (0.58^2 - 0.36^2)(0.62^2 - 0.41^2)$), locking in **1,2 ("ortho")** regioselectivity for 1-EDG dienes and **1,4 ("para")** regioselectivity for 2-EDG dienes.

### 2.2 Activation-Strain Model and *s-trans* $\rightleftharpoons$ *s-cis* Curtin–Hammett Kinetics

FMO stabilization alone cannot predict absolute Diels–Alder activation barriers because bending the planar $sp^2$ reactants into pyramidalized transition-state geometries costs energy. The **Activation-Strain (Distortion–Interaction) Model** decomposes the potential energy surface along the reaction coordinate $\zeta$:

$$\Delta E(\zeta) = \Delta E_{\text{strain}}(\zeta) + \Delta E_{\text{int}}(\zeta),$$

where $\Delta E_{\text{strain}}(\zeta) > 0$ is the energy needed to distort the diene and dienophile from their equilibrium structures into their transition-state geometries, and $\Delta E_{\text{int}}(\zeta) < 0$ is the Klopman–Salem interaction energy between those distorted fragments.

Furthermore, acyclic 1,3-dienes reside predominantly in the lower-energy *s-trans* conformation, whereas concerted $[4+2]$ cycloaddition requires the *s-cis* conformation. Under rapid conformational interconversion ($k_{\text{rot}} \gg k_{\text{DA}}$, the Curtin–Hammett regime), the equilibrium fraction of reactive *s-cis* diene is:

$$K_{s\text{-cis}} = \frac{[\text{diene}_{s\text{-cis}}]}{[\text{diene}_{s\text{-trans}}]} = \exp\!\left(-\frac{\Delta G^\circ_{s\text{-trans}\to s\text{-cis}}}{R T}\right), \qquad f_{s\text{-cis}} = \frac{K_{s\text{-cis}}}{1 + K_{s\text{-cis}}} = \frac{1}{1 + \exp\!\left(\Delta G^\circ_{s\text{-trans}\to s\text{-cis}} / R T\right)}.$$

Consequently, the apparent bimolecular rate constant for an acyclic diene is attenuated to $k_{\text{eff}} = f_{s\text{-cis}} k_{\text{intrinsic}}$. Locking a diene permanently in the *s-cis* geometry inside a 5-membered ring (such as cyclopentadiene, $f_{s\text{-cis}} = 1$) eliminates this conformational pre-equilibrium penalty entirely, giving a pure conformational rate boost of:

$$\frac{k_{\text{locked}}}{k_{\text{acyclic}}} = \frac{1}{f_{s\text{-cis}}} = 1 + \exp\!\left(\frac{\Delta G^\circ_{s\text{-trans}\to s\text{-cis}}}{R T}\right).$$

For a typical acyclic conformational penalty $\Delta G^\circ_{s\text{-trans}\to s\text{-cis}} = +11.40\text{ kJ/mol}$ at $298.15\text{ K}$, $f_{s\text{-cis}} = 0.00996$, so locking the diene *s-cis* accelerates cycloaddition by a factor of $100.4$ even before accounting for reduced geometric distortion strain.

## 3. Regioselectivity, Endo Stereoselectivity & [3,3]-Sigmatropic Rearrangements

Stereochemically, cyclic and acyclic Diels–Alder reactions obey three conservation rules:

1. **Stereospecific *syn* addition:** *Cis*-disubstituted dienophiles preserve their *cis* relationship in the cyclohexene product; *trans* dienophiles preserve *trans* geometry.
2. **Diene out/in mapping:** When a diene reacts in its *s-cis* conformation, the two "outer" terminal substituents end up *cis* to one another on the cyclohexene ring, and the two "inner" substituents end up *cis* to each other.
3. **Alder Endo Rule:** When the dienophile bears an unsaturated EWG (such as $-\text{C=O}$ or $-\text{CN}$), the **endo** transition state—which tucks the EWG *underneath* the $\pi$-system of the diene—experiences stabilizing **secondary orbital overlap** (alongside favorable electrostatic and dispersion interactions) between the $\pi^*$ orbital of the EWG carbonyl carbon and $C_2/C_3$ of the diene HOMO. Although the *exo* adduct is typically less sterically congested (thermodynamically favored), the *endo* adduct has a lower activation barrier ($\Delta G^\ddagger_{\text{endo}} < \Delta G^\ddagger_{\text{exo}}$) and dominates under kinetic control:
   $$\frac{[\text{endo}]}{[\text{exo}]} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{exo}} - \Delta G^\ddagger_{\text{endo}}}{R T}\right).$$

A **sigmatropic rearrangement** migrates a $\sigma$-bond flanked by one or more $\pi$-systems to a new position, indexed $[i, j]$ by counting atoms along each fragment from the breaking $\sigma$-bond ($1, 1'$) to the forming $\sigma$-bond ($i, j$). Thus, the **Cope rearrangement** of a 1,5-diene and the **Claisen rearrangement** of an allyl vinyl ether are concerted thermal **[3,3]-sigmatropic rearrangements** ($6\pi$ electrons, 6-membered Hückel-aromatic chair-like transition state):

- **Stereochemical Chair Control:** Because the 6-membered chair transition state lies roughly $20\text{–}25\text{ kJ/mol}$ below the competing boat transition state (minimizing flagpole eclipsing and 4-electron central repulsion) and places large substituents in pseudo-equatorial positions, $(E)$- vs. $(Z)$-double-bond geometry maps stereospecifically onto product alkene geometry and vicinal stereocenters. At $450\text{ K}$, $\Delta\Delta G^\ddagger_{\text{boat-chair}} = 22\text{ kJ/mol}$ produces a chair:boat selectivity of $\exp(22 / 3.74) \approx 360:1$.
- **Activation Entropy Signature:** Concerted bimolecular Diels–Alder cycloadditions lose three translational and three rotational degrees of freedom, exhibiting strongly negative activation entropies ($\Delta S^\ddagger \approx -120\text{ to }-160\text{ J/(mol}\cdot\text{K)}$); unimolecular [3,3]-sigmatropic shifts restrict internal bond rotations into a cyclic chair, giving moderately negative $\Delta S^\ddagger \approx -40\text{ to }-60\text{ J/(mol}\cdot\text{K)}$.
- **Thermodynamic Driving Forces:** A degenerate unsubstituted Cope rearrangement has $\Delta G^\circ = 0$, whereas the **Claisen rearrangement** gains roughly $60\text{–}85\text{ kJ/mol}$ of thermodynamic driving force by converting a $\text{C=C}$ $\pi$-bond and $\text{C–O}$ $\sigma$-bond into a stronger $\text{C=O}$ carbonyl bond. Similarly, the **anionic oxy-Cope rearrangement** (deprotonating a 3-hydroxy-1,5-diene with base) lowers $\Delta G^\ddagger$ by $40\text{–}70\text{ kJ/mol}$ via $n_{\text{O}^-} \to \sigma^*_{C3\text{–}C4}$ hyperconjugative weakening and drives the reaction irreversibly to an enolate/ketone product.

## 4. Quantitative Scaling and Regime Comparison

The table below contrasts key cycloaddition and [3,3]-sigmatropic regimes across electronic demand, conformational pre-equilibrium, and stereochemical selectivity at $T = 298.15\text{ K}$:

| Pericyclic regime | Controlling orbital / geometric driver | Representative energy parameter | Quantitative kinetic / equilibrium scaling | Typical selectivity / rate signature |
| --- | --- | --- | --- | --- |
| NEDDA (EDG diene + EWG alkene) | $|E_{\text{HOMO,diene}} - E_{\text{LUMO,alkene}}|$ | $\Delta E_{\text{gap}} \approx 330\text{–}380\text{ kJ/mol}$ | $\Delta E_{\text{FMO}} \propto -\Delta E_{\text{gap}}^{-1}$ | 1,2 ("ortho") / 1,4 ("para"); kinetic *endo* |
| IEDDA (EWG diene + EDG alkene) | $|E_{\text{HOMO,alkene}} - E_{\text{LUMO,diene}}|$ | $\Delta E_{\text{gap}} \approx 250\text{–}310\text{ kJ/mol}$ | Reversed gap dominates perturbation | Fast bioorthogonal / heterocyclic cycloadditions |
| Locked *s-cis* vs. acyclic diene | Conformational pre-equilibrium $f_{s\text{-cis}}$ | $\Delta G^\circ_{s\text{-trans}\to s\text{-cis}} = 11.4\text{ kJ/mol}$ | $k_{\text{locked}}/k_{\text{acyclic}} = 1 + e^{\Delta G^\circ/RT}$ | $100.4\times$ acceleration from conformation alone |
| Unsubstituted Cope vs. Claisen | $\text{C=C}/\text{C–O} \to \text{C=O}$ bond gain | $\Delta G^\circ_{\text{Claisen}} \approx -65\text{ kJ/mol}$ | Chair favored by $\Delta\Delta G^\ddagger \approx 22\text{ kJ/mol}$ | Reversible Cope vs. irreversible Claisen |
| Anionic oxy-Cope | $n_{\text{O}^-} \to \sigma^*_{C3\text{–}C4}$ + enolate trap | $\Delta\Delta G^\ddagger \approx 45\text{ kJ/mol}$ | $\exp(45.0 / 2.47896) = 7.65 \times 10^{7}$ | Rate acceleration $>10^{7}\text{–}10^{12}$-fold |

## 5. Worked Numerical Example

Consider synthetic diene–dienophile pair **SynthDA-3** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **FMO Gap Comparison (NEDDA vs. IEDDA):** Suppose diene $D$ has $E_{\text{HOMO}} = -560.0\text{ kJ/mol}$ and $E_{\text{LUMO}} = -95.0\text{ kJ/mol}$, while dienophile $A$ has $E_{\text{HOMO}} = -645.0\text{ kJ/mol}$ and $E_{\text{LUMO}} = -195.0\text{ kJ/mol}$.
   - Normal-demand gap: $|E_{\text{HOMO},D} - E_{\text{LUMO},A}| = |-560.0 - (-195.0)| = 365.0\text{ kJ/mol}$.
   - Inverse-demand gap: $|E_{\text{HOMO},A} - E_{\text{LUMO},D}| = |-645.0 - (-95.0)| = 550.0\text{ kJ/mol}$.
   Because $365.0 < 550.0\text{ kJ/mol}$, the reaction is **normal electron demand**.
2. **Endo:Exo Kinetic Selectivity:** If secondary orbital overlap lowers $\Delta G^\ddagger_{\text{endo}}$ relative to $\Delta G^\ddagger_{\text{exo}}$ by $\Delta\Delta G^\ddagger = 6.20\text{ kJ/mol}$ at $298.15\text{ K}$:
   $$\frac{[\text{endo}]}{[\text{exo}]} = \exp\!\left(\frac{6.20}{2.47896}\right) = \exp(2.50105) = 12.195,$$
   corresponding to an endo diastereomeric fraction of $12.195 / 13.195 = 0.9242$ ($92.4\%$).
3. **Oxy-Cope Rate Acceleration:** If converting a neutral oxy-Cope hydroxyl to its potassium alkoxide lowers $\Delta G^\ddagger$ by $45.0\text{ kJ/mol}$ at $298.15\text{ K}$, the rate constant increases by $\exp(45.0 / 2.47896) = 7.65 \times 10^{7}$.

## 6. Model Breakdown and Experimental Confounders

Simple single-gap FMO and kinetic *endo* rules break down in four mechanistic regimes:

- **Retro-Diels–Alder thermodynamic equilibration:** In reversible cycloadditions (notably furan + maleic anhydride), the kinetic *endo* adduct forms rapidly at low temperature, but prolonged heating enables retro-Diels–Alder cleavage and re-addition into the less strained, thermodynamically favored *exo* adduct—inverting the Alder rule completely.
- **Extreme push–pull polarization and stepwise zwitterions:** Pairing an ultra-electron-rich diene with an ultra-electron-poor dienophile (e.g., tetracyanoethylene) makes the two forming $\sigma$-bonds strongly asynchronous; in polar solvents the reaction can abandon concertedness entirely and pass through a discrete zwitterionic intermediate, scrambling *cis/trans* dienophile stereochemistry.
- **Distortion-controlled anomalies and Lewis-acid catalysis:** Coordinating a Lewis acid ($\text{BF}_3, \text{AlCl}_3$) to a carbonyl dienophile simultaneously lowers $E_{\text{LUMO}}$, polarizes terminal orbital coefficients (sharpening ortho/para and *endo* selectivity), and increases asynchronicity; meanwhile, bulky diene substituents can raise $\Delta E_{\text{strain}}$ so sharply that *exo* outcompetes *endo* even under strict kinetic control.
- **Boat-preferred [3,3]-sigmatropic shifts:** When severe 1,3-diaxial steric clashes or cyclic ring tethers prevent a 1,5-diene from adopting a chair geometry, the Cope rearrangement diverts through the boat transition state, reversing the predicted product $(E)/(Z)$ or *syn/anti* stereochemistry.

## 7. Assumptions and Scope Boundaries

FMO perturbation assumes synchronous or moderately asynchronous concerted bond formation without competing radical or ionic chain pathways. Activation-strain and conformational pre-equilibrium expressions assume rapid *s-trans/s-cis* interconversion relative to cycloaddition. All values are synthetic theoretical parameters without wet-lab solvent/thermal procedures.
