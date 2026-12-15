# Alcohols, Ethers, Epoxides & Chemoselective Redox Bookkeeping

**Module:** 6 (`organic-chemistry-2-6`) | **Scope:** Theoretical & synthetic oxidation-state and selectivity modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 17.1](https://openstax.org/books/organic-chemistry/pages/17-1-naming-alcohols-and-phenols).

## 1. Carbon Oxidation-State Bookkeeping

In organic redox accounting, each bond attached to carbon is partitioned by electronegativity: a $\text{C–C}$ bond contributes $0$, a $\text{C–H}$ bond contributes $-1$ to carbon (because C is more electronegative than H), and each bond to a more electronegative heteroatom ($\text{O, N, halogen}$) contributes $+1$ to carbon. Summing over all four bonds gives the formal **carbon oxidation state** $\text{Ox}(C)$:

- Alkane carbon ($\text{R–CH}_3$): $-3$ ($\text{CH}_4$ is $-4$).
- Primary alcohol carbon ($\text{R–CH}_2\text{OH}$): $-2 + 1 = -1$.
- Aldehyde carbon ($\text{R–CHO}$): $-1 + 2 = +1$ ($\Delta\text{Ox} = +2$, a $2e^-$ oxidation).
- Ketone carbon ($\text{R}_2\text{C=O}$): $+2$ (from secondary alcohol at $0$, $\Delta\text{Ox} = +2$).
- Carboxylic acid / ester carbon ($\text{R–CO}_2\text{H}$): $+3$ (from primary alcohol, $\Delta\text{Ox} = +4$, a $4e^-$ oxidation).

Stoichiometric balancing tracks exact electron equivalents. Because each $\text{Cr(VI)} \to \text{Cr(III)}$ reduction accepts $3$ electrons whereas oxidizing $1\text{ mol}$ of primary alcohol to an aldehyde transfers $2$ electrons (and to a carboxylic acid transfers $4$ electrons), balancing $\text{RCH}_2\text{OH} \to \text{RCO}_2\text{H}$ requires $4/3\text{ mol}$ of $\text{Cr(VI)}$ per mole of alcohol.

## 2. Chemoselective Oxidation: Halting at Aldehydes vs. Full Oxidation

Controlling the oxidation level of a primary alcohol ($\text{Ox} = -1 \to +1$ vs. $+3$) hinges on whether water or nucleophilic hydrate formation occurs during the mechanism:

- **Aqueous/protic $\text{Cr(VI)}$ ($\text{H}_2\text{CrO}_4$):** Oxidizes a primary alcohol to the aldehyde, which in water reversibly forms a tetrahedral **gem-diol (hydrate)** $\text{RCH(OH)}_2$. A second chromate esterification and $\text{E2}$-like elimination rapidly oxidizes the hydrate onward to the carboxylic acid ($\Delta\text{Ox} = +4$).
- **Anhydrous, water-free oxidants (Swern oxidation, Dess–Martin periodinane [DMP], or PCC):** Avoid water so no aldehyde hydrate forms. In the **Swern** model, activated dimethylsulfoxide forms an alkoxysulfonium intermediate that undergoes intramolecular/base-promoted elimination to yield the aldehyde cleanly ($\Delta\text{Ox} = +2$). **DMP** uses hypervalent $\text{I(V)} \to \text{I(III)}$ periodinane ligand exchange and intramolecular $\alpha$-proton abstraction, halting strictly at the aldehyde or ketone.

## 3. Chemoselective Hydride Reduction & Stoichiometric Counting

Complex metal hydrides deliver nucleophilic $\text{H}^-$ equivalents ($\text{Ox}$ change $-2$ per hydride addition) with sharply differentiated reactivity:

| Reagent | Reactive toward | Unreactive toward (standard model) | Deliverable $\text{H}^-$ per mol |
| --- | --- | --- | --- |
| $\text{NaBH}_4$ | Aldehydes, ketones, acyl chlorides | Esters, carboxylic acids, amides | $4$ (for carbonyl reduction) |
| $\text{LiAlH}_4$ | Aldehydes, ketones, esters, acids, amides, nitriles, epoxides | Isolated alkenes/alkynes, ethers | $4$ |
| $\text{DIBAL-H}$ ($1\text{ equiv}$, low $T$) | Esters $\to$ aldehydes, nitriles $\to$ aldehydes (via tetrahedral adduct) | Unactivated alkenes | $1$ |

When counting **minimum molar hydride demand** for $\text{LiAlH}_4$ reductions of polyfunctional substrates, you must account for **both** irreversible acid–base deprotonation of protic functional groups (releasing $\text{H}_2$ gas and consuming $1\text{ H}^-$ per acidic $\text{–OH}$, $\text{–CO}_2\text{H}$, or $\text{–NH}$) **and** nucleophilic reduction equivalents ($1\text{ H}^-$ for aldehyde/ketone/epoxide; $2\text{ H}^-$ for ester or carboxylate reduction to alcohol; $2\text{ H}^-$ for amide/nitrile reduction to amine):

- Reducing $1\text{ mol}$ of a ketone consumes $1\text{ mol H}^-$ ($0.25\text{ mol LiAlH}_4$).
- Reducing $1\text{ mol}$ of an ester consumes $2\text{ mol H}^-$ ($0.50\text{ mol LiAlH}_4$).
- Reducing $1\text{ mol}$ of a carboxylic acid ($\text{RCO}_2\text{H}$) consumes $1\text{ mol H}^-$ for initial deprotonation ($\to \text{H}_2$) plus $2\text{ mol H}^-$ for reduction ($\to \text{RCH}_2\text{O}^-$), totaling **$3\text{ mol H}^-$** ($0.75\text{ mol LiAlH}_4$).

## 4. Epoxide Ring-Opening Regioselectivity (Acid vs. Base)

Strained three-membered epoxides ($\sim 115\text{ kJ/mol}$ ring strain) open stereospecifically with **anti** nucleophilic attack (inversion at the attacked carbon), but the **regiochemical site** flips between basic and acidic conditions:

- **Basic/anionic nucleophiles ($\text{RO}^-, \text{RMgX}, \text{LiAlH}_4, \text{CN}^-$):** Follow a clean $S_N2$ transition state governed by steric hindrance; attack occurs selectively at the **less substituted** epoxide carbon.
- **Brønsted/Lewis acid catalysis ($\text{H}^+/\text{ROH}$ or $\text{HX}$):** Protonation of the epoxide oxygen weakens the $\text{C–O}$ bonds asynchronously. In the loose $S_N2$-like ($S_N1$-character) transition state, the bond to the **more substituted** (or benzylic/allylic) carbon lengthens further because that carbon better stabilizes partial positive charge ($\delta^+$). Consequently, weak nucleophiles attack the **more substituted** carbon with stereochemical inversion!

When two competing epoxide ring-opening transition states differ in activation free energy by $\Delta\Delta G^\ddagger = \Delta G^\ddagger_{\text{minor}} - \Delta G^\ddagger_{\text{major}}$, the major regioisomer mole fraction is:

$$f_{\text{major}} = \frac{\exp(\Delta\Delta G^\ddagger / RT)}{1 + \exp(\Delta\Delta G^\ddagger / RT)}.$$

## 5. Worked Numerical Example

Evaluate synthetic bifunctional molecule **SynthRedox-6** ($20.0\text{ mmol}$ of a substrate containing **one ketone**, **one methyl ester**, and **one phenolic $\text{–OH}$**) treated with $\text{LiAlH}_4$ in a theoretical stoichiometric accounting model:

1. **Hydride-Equivalent & Reagent Demand:**
   - Phenolic $\text{–OH}$ acid–base deprotonation: $1\text{ equiv H}^-$.
   - Ketone $\to$ secondary alcohol: $1\text{ equiv H}^-$.
   - Methyl ester $\to$ primary alcohol: $2\text{ equiv H}^-$.
   - Total hydride demand $= 1 + 1 + 2 = 4\text{ equiv H}^-$ per mole of substrate ($4 \times 20.0 = 80.0\text{ mmol H}^-$). Because $1\text{ mol LiAlH}_4$ delivers $4\text{ mol H}^-$, the theoretical minimum stoichiometry is $80.0 / 4 = 20.0\text{ mmol LiAlH}_4$.
2. **Oxidation-Number Accounting:** Converting the ketone carbon ($\text{Ox} = +2$) to a secondary alcohol ($\text{Ox} = 0$) gives $\Delta\text{Ox} = -2$; converting the methyl ester acyl carbon ($\text{Ox} = +3$) to a primary alcohol ($\text{Ox} = -1$) gives $\Delta\text{Ox} = -4$.
3. **Epoxide Selectivity:** If acid-catalyzed opening at the tertiary vs. primary carbon of an unsymmetrical epoxide has $\Delta\Delta G^\ddagger = 8.40\text{ kJ/mol}$ at $298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$), the major regioisomer ratio is $\exp(8.40 / 2.47896) = 29.62$, corresponding to $29.62 / 30.62 = 0.9673$ ($96.7\%$).

## 6. Assumptions and Scope Boundaries

Stoichiometric hydride accounting assumes ideal reactivity of all four $\text{Al–H}$ bonds without steric clustering or adventitious moisture. Regioisomer ratios assume purely kinetic irreversible ring opening. No wet-lab quenching, pyrophoric reagent handling, solvent-drying procedures, or operational safety instructions are included.
