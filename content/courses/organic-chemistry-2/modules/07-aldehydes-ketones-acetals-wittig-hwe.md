# Aldehydes, Ketones, Acetals, Imines & Wittig / Horner–Wadsworth–Emmons Stereocontrol

**Module:** 7 (`organic-chemistry-2-7`) | **Scope:** Theoretical & synthetic carbonyl equilibria and olefination modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 19.1](https://openstax.org/books/organic-chemistry/pages/19-1-naming-aldehydes-and-ketones).

## 1. Hydration & Acetal Equilibria: Electronic and Steric Drivers

Nucleophilic addition to a $\text{C=O}$ bond converts a trigonal planar $sp^2$ carbonyl carbon ($120^\circ$) into a tetrahedral $sp^3$ adduct ($109.5^\circ$). Consequently, both **steric crowding** and **electronic polarization** govern equilibrium constants:

- **Hydration ($K'_{\text{hyd}} = [\text{R}_2\text{C(OH)}_2] / [\text{R}_2\text{C=O}]$ in aqueous reference):**
  - Formaldehyde ($\text{H}_2\text{C=O}$, minimal sterics, zero inductive stabilization of $\text{C=O}$) is $>99.9\%$ hydrated ($K'_{\text{hyd}} \approx 2.0 \times 10^{3}$).
  - Acetaldehyde ($\text{CH}_3\text{CHO}$) has $K'_{\text{hyd}} \approx 1.06$ ($f_{\text{hyd}} = 51\%$), whereas acetone ($(\text{CH}_3)_2\text{C=O}$) drops to $K'_{\text{hyd}} \approx 1.4 \times 10^{-3}$ ($f_{\text{hyd}} = 0.14\%$) because two alkyl donors stabilize the $sp^2$ carbonyl and crowd the $sp^3$ hydrate.
  - Strong electron-withdrawing groups ($\text{CF}_3\text{CHO}$ or chloral $\text{Cl}_3\text{CCHO}$) destabilize the partial positive carbonyl carbon ($\delta^+$) and stabilize the gem-diol inductively, driving $f_{\text{hyd}} \to 100\%$.
  Given standard hydration free energy $\Delta G^\circ_{\text{hyd}}$ at $T$, the equilibrium constant and hydrate fraction are:
  $$K'_{\text{hyd}} = \exp\!\left(-\frac{\Delta G^\circ_{\text{hyd}}}{R T}\right), \qquad f_{\text{hyd}} = \frac{K'_{\text{hyd}}}{1 + K'_{\text{hyd}}}.$$
- **Acetal Formation & Protecting-Group Thermodynamics:** Converting a ketone + $2$ equivalents of alcohol (or $1$ equiv of ethylene glycol) into a cyclic acetal + $\text{H}_2\text{O}$ requires **acid catalysis** (protonating the hemiacetal $\text{–OH}$ to depart as $\text{H}_2\text{O}$ via an oxocarbenium intermediate). Because $\Delta G^\circ$ for acyclic acetalization of ketones is slightly positive or near zero, high conversion relies on mass-action removal of $\text{H}_2\text{O}$ (or intramolecular entropic advantage of 5-membered 1,3-dioxolanes). Acetals remain kinetically inert to strong bases, nucleophiles, and hydrides because $\text{RO}^-$ is a poor leaving group without protonation.

## 2. Imine & Enamine Formation: Bell-Shaped pH–Rate Profile

Reaction of a carbonyl compound with a primary amine ($\text{RNH}_2$) proceeds through two stages: (i) nucleophilic attack to a neutral carbinolamine, followed by (ii) acid-catalyzed dehydration to the imine ($\text{R}_2\text{C=NR}'$). Secondary amines cannot lose an $\text{N–H}$ proton from the iminium ion and instead deprotonate at the $\alpha$-carbon to yield an **enamine**.

This two-stage mechanism produces a classic **bell-shaped pH–rate profile**:
- **At too low pH ($\text{pH} \ll 3$):** Almost all amine is protonated ($\text{RNH}_3^+$, non-nucleophilic), starving Stage (i) of free nucleophile.
- **At too high pH ($\text{pH} \gg 7$):** Free $\text{RNH}_2$ is abundant, but proton concentration is too low to protonate the carbinolamine $\text{–OH}$ for water departure in Stage (ii), making dehydration rate-limiting.
- **Optimal pH ($\text{pH}_{\text{opt}} \approx 4.5\text{–}5.5$):** Balances free nucleophilic amine fraction against acid-catalyzed carbinolamine dehydration. In a simplified symmetric Brønsted/Henderson model where rate scales with $[\text{RNH}_2][\text{H}^+] / ([\text{H}^+] + K_{aH})$ or reaches a midpoint between amine $\text{p}K_{aH}$ and carbinolamine/buffer $\text{p}K_a$:
  $$\text{pH}_{\text{opt}} = \frac{1}{2}\left(\text{p}K_{aH,\text{amine}} + \text{p}K_{a,\text{acid}}\right) \quad \text{(in two-p}K_a\text{ crossover kinetics)}.$$

## 3. Wittig & Horner–Wadsworth–Emmons (HWE) Olefination Stereocontrol

Phosphorus-stabilized carbanion reagents convert aldehydes and ketones into alkenes with predictable regiochemistry (the $\text{C=C}$ double bond forms strictly at the former $\text{C=O}$ carbon) and controllable $(E)/(Z)$ stereochemistry:

1. **Non-Stabilized Wittig Ylides ($\text{R}_3\text{P}^+\text{–C}^-\text{HR}'$, $R'$ = alkyl):** Undergo rapid, irreversible $[2+2]$-like cycloaddition via a puckered transition state that minimizes steric clash by placing substituents *cis* in the **oxaphosphetane** intermediate. Stereospecific syn elimination of $\text{Ph}_3\text{P=O}$ yields predominantly the **$(Z)$-alkene** (kinetic control).
2. **Stabilized Wittig Ylides ($\text{R}_3\text{P}^+\text{–C}^-\text{H(EWG)}$, $\text{EWG} = \text{CO}_2\text{Me}, \text{CN}$):** React through a later, product-like planar transition state where dipole/steric minimization favors the *trans*-oxaphosphetane, yielding predominantly the **$(E)$-alkene**.
3. **Horner–Wadsworth–Emmons (HWE) Reaction:** Employs phosphonate-stabilized carbanions $((\text{RO})_2\text{P(=O)C}^-\text{H–EWG})$, which are more nucleophilic than stabilized Wittig ylides and yield water-soluble phosphate byproducts instead of $\text{Ph}_3\text{P=O}$. Reversible initial addition followed by stereoselective elimination favors the thermodynamically more stable **$(E)$-alkene** cleanly (unless Still–Gennari fluorinated phosphonates are used to trap the kinetic $(Z)$-isomer).

## 4. Worked Numerical Example

Analyze synthetic carbonyl manifold **SynthCarb-7** at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Hydrate Fraction:** Suppose synthetic fluorinated aldehyde **SynthAld-7** has $\Delta G^\circ_{\text{hyd}} = -6.80\text{ kJ/mol}$ at $298.15\text{ K}$. Then:
   $$K'_{\text{hyd}} = \exp\!\left(\frac{6.80}{2.47896}\right) = 15.535, \qquad f_{\text{hyd}} = \frac{15.535}{1 + 15.535} = 0.9395\ (94.0\%).$$
2. **HWE $(E):(Z)$ Stereocontrol:** If an HWE olefination transition state favors the $(E)$-pathway over $(Z)$ by $\Delta\Delta G^\ddagger = 7.80\text{ kJ/mol}$ at $298.15\text{ K}$, then:
   $$\frac{[E]}{[Z]} = \exp\!\left(\frac{7.80}{2.47896}\right) = 23.254, \qquad f_E = \frac{23.254}{24.254} = 0.9588\ (95.9\%\ E).$$
3. **Imine Optimal pH Crossover:** In a two-state crossover model pairing hydroxylamine ($\text{p}K_{aH} = 6.00$) with an acid catalyst ($\text{p}K_a = 3.60$), the kinetic optimum sits at $\text{pH}_{\text{opt}} = \frac{1}{2}(6.00 + 3.60) = 4.80\text{ pH}$.

## 5. Assumptions and Scope Boundaries

Apparent $K'_{\text{hyd}}$ absorbs solvent water activity into the standard state. Oxaphosphetane stereochemical models neglect lithium-salt aggregation effects (salt-free vs. LiBr-present Wittig conditions, which can erode $(Z)$-selectivity). All parameters are synthetic theoretical models with zero operational synthesis protocols.
