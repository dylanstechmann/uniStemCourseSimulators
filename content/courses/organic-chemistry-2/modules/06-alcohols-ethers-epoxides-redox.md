# Alcohols, Ethers, Epoxides & Chemoselective Redox Bookkeeping

**Module:** 6 (`organic-chemistry-2-6`) | **Scope:** Theoretical & synthetic oxidation-state and selectivity modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax 17.1](https://openstax.org/books/organic-chemistry/pages/17-1-naming-alcohols-and-phenols).

## 1. Carbon Oxidation-State Bookkeeping

In organic redox accounting, each bond attached to carbon is partitioned by electronegativity: a $\text{C–C}$ bond contributes $0$, a $\text{C–H}$ bond contributes $-1$ to carbon (because C is more electronegative than H), and each bond to a more electronegative heteroatom ($\text{O, N, halogen}$) contributes $+1$ to carbon. Summing over all four bonds gives the formal **carbon oxidation state** $\text{Ox}(C)$:

- Alkane carbon ($\text{R–CH}_3$): $-3$ ($\text{CH}_4$ is $-4$).
- Primary alcohol carbon ($\text{R–CH}_2\text{OH}$): $-2 + 1 = -1$.
- Aldehyde carbon ($\text{R–CHO}$): $-1 + 2 = +1$ ($\Delta\text{Ox} = +2$, a $2e^-$ oxidation).
- Ketone carbon ($\text{R}_2\text{C=O}$): $+2$ (from secondary alcohol at $0$, $\Delta\text{Ox} = +2$).
- Carboxylic acid / ester carbon ($\text{R–CO}_2\text{H}$): $+3$ (from primary alcohol, $\Delta\text{Ox} = +4$, a $4e^-$ oxidation).

Stoichiometric balancing tracks exact electron equivalents. Because each $\text{Cr(VI)} \to \text{Cr(III)}$ reduction accepts $3$ electrons whereas oxidizing $1\text{ mol}$ of primary alcohol to an aldehyde transfers $2$ electrons (and to a carboxylic acid transfers $4$ electrons), balancing $\text{RCH}_2\text{OH} \to \text{RCO}_2\text{H}$ requires $4/3\text{ mol}$ of $\text{Cr(VI)}$ per mole of alcohol.

## 2. First-Principles Derivation: Redox Half-Cell Coupling, Hydrate Over-Oxidation Kinetics & Epoxide Branching

### 2.1 Electron-Conservation Balancing and Nernst Free-Energy Coupling

For any organic redox half-reaction transferring $n_e = \sum_i \Delta\text{Ox}(C_i)$ electrons per mole of substrate against an inorganic oxidant accepting $n_{\text{ox}}$ electrons per formula unit (such as $\text{Cr(VI)} \to \text{Cr(III)}$ with $n_{\text{ox}} = 3$, $\text{I(V)} \to \text{I(III)}$ in DMP with $n_{\text{ox}} = 2$, or $\text{S(IV)} \to \text{S(II)}$ in Swern with $n_{\text{ox}} = 2$), strict electron conservation fixes the minimum stoichiometric ratio:

$$\nu_{\text{ox}} = \frac{n_e}{n_{\text{ox}}}.$$

Coupling the organic oxidation half-cell ($E^\circ_{\text{org}}$) to the oxidant reduction half-cell ($E^\circ_{\text{ox}}$) yields the standard thermodynamic driving force via Faraday's constant ($F = 96.4853\text{ kJ/(mol}\cdot\text{V)}$):

$$\Delta G^\circ_{\text{redox}} = -n_e F \Delta E^\circ = -n_e F\left(E^\circ_{\text{ox}} - E^\circ_{\text{org}}\right).$$

For a representative $2e^-$ alcohol-to-aldehyde oxidation with $\Delta E^\circ = +0.55\text{ V}$, $\Delta G^\circ = -2(96.4853)(0.55) = -106.1\text{ kJ/mol}$, while full $4e^-$ oxidation to a carboxylic acid with $\Delta E^\circ = +0.62\text{ V}$ releases $\Delta G^\circ = -4(96.4853)(0.62) = -239.3\text{ kJ/mol}$—showing quantitatively that **both** oxidation stages are overwhelmingly exergonic and that halting cleanly at the aldehyde is a **kinetic** control problem, not a thermodynamic limit.

### 2.2 Steady-State Kinetic Proof of Aqueous Over-Oxidation vs. Anhydrous Arrest

Why can aqueous $\text{H}_2\text{CrO}_4$ not stop at an aliphatic aldehyde, whereas anhydrous Swern or DMP oxidations halt quantitatively at the aldehyde? Model the sequential oxidation $\text{RCH}_2\text{OH}\ (A) \xrightarrow{k_{\text{alc}}} \text{RCHO}\ (B) \rightleftharpoons \text{RCH(OH)}_2\ (B_{\text{hyd}}) \xrightarrow{k_{\text{hyd}}} \text{RCO}_2\text{H}\ (C)$ under rapid hydration pre-equilibrium $K'_{\text{hyd}} = [B_{\text{hyd}}] / [B]$ (absorbing water activity into $K'_{\text{hyd}}$):

$$[B_{\text{hyd}}] = f_{\text{hyd}}\,[B]_{\text{tot}}, \qquad f_{\text{hyd}} = \frac{K'_{\text{hyd}}}{1 + K'_{\text{hyd}}}.$$

Because $\text{Cr(VI)}$ esterifies hydroxyl groups rather than unhydrated $\text{C=O}$ bonds, the rate of over-oxidation of total aldehyde pool $[B]_{\text{tot}} = [B] + [B_{\text{hyd}}]$ is:

$$r_{\text{over-ox}} = k_{\text{hyd}}[\text{Cr(VI)}][B_{\text{hyd}}] = \underbrace{\left(k_{\text{hyd}}\,\frac{K'_{\text{hyd}}}{1 + K'_{\text{hyd}}}\right)}_{k_{\text{eff,ald}}}[\text{Cr(VI)}][B]_{\text{tot}}.$$

Comparing the apparent second-order rate constant for aldehyde consumption ($k_{\text{eff,ald}}$) against primary alcohol consumption ($k_{\text{alc}}$) yields the dimensionless over-oxidation selectivity ratio:

$$\kappa \equiv \frac{k_{\text{eff,ald}}}{k_{\text{alc}}} = \frac{k_{\text{hyd}}}{k_{\text{alc}}}\,\frac{K'_{\text{hyd}}}{1 + K'_{\text{hyd}}}.$$

In standard consecutive kinetics $A \xrightarrow{k_{\text{alc}}} B_{\text{tot}} \xrightarrow{k_{\text{eff,ald}}} C$, the maximum attainable fraction of intermediate aldehyde $B_{\text{tot}}$ is $f_{B,\max} = \kappa^{\kappa / (1 - \kappa)}$. When aqueous hydration is appreciable (e.g., $K'_{\text{hyd}} = 1.20 \implies f_{\text{hyd}} = 0.5455$) and the gem-diol oxidizes faster than the starting alcohol ($k_{\text{hyd}}/k_{\text{alc}} = 6.00$), $\kappa = 3.273$, capping maximum transient aldehyde yield at just $3.273^{3.273 / (-2.273)} = 0.181$ ($18.1\%$) before over-oxidation consumes it! By contrast, strictly anhydrous oxidants (Swern, DMP, PCC) enforce $[\text{H}_2\text{O}] = 0 \implies K'_{\text{hyd}} = 0 \implies \kappa = 0$, driving theoretical aldehyde selectivity toward $100\%$.

### 2.3 Stoichiometric Hydride Conservation and Epoxide Kinetic Partitioning

For complex metal hydride reductions ($\text{LiAlH}_4$, delivering $4\text{ mol H}^-$ per mole of reagent) acting on a polyfunctional molecule containing $n_j$ copies of functional group $j$ with exact hydride requirement $s_j$ ($s_{\text{OH}} = s_{\text{NH}} = 1$ for irreversible protic $\text{H}_2$ evolution; $s_{\text{C=O}} = s_{\text{epox}} = 1$; $s_{\text{ester}} = s_{\text{amide}} = s_{\text{nitrile}} = 2$; $s_{\text{CO}_2\text{H}} = 1_{\text{acid}} + 2_{\text{red}} = 3$), exact hydride conservation requires:

$$n_{\text{LiAlH}_4,\min} = \frac{n_{\text{sub}}}{4}\sum_{j} s_j n_j.$$

Separately, for an unsymmetrical epoxide undergoing irreversible competing ring opening at the less-substituted ($C_{\text{less}}$) vs. more-substituted ($C_{\text{more}}$) carbon with parallel first-order rate constants $k_{\text{major}}$ and $k_{\text{minor}}$, integrating $d[P_{\text{major}}]/d[P_{\text{minor}}] = k_{\text{major}}/k_{\text{minor}}$ gives the exact kinetic regioisomer ratio and mole fraction:

$$\frac{[P_{\text{major}}]}{[P_{\text{minor}}]} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{minor}} - \Delta G^\ddagger_{\text{major}}}{R T}\right) = \exp\!\left(\frac{\Delta\Delta G^\ddagger}{R T}\right), \qquad f_{\text{major}} = \frac{\exp(\Delta\Delta G^\ddagger / RT)}{1 + \exp(\Delta\Delta G^\ddagger / RT)}.$$

## 3. Chemoselective Oxidation, Hydride Reduction & Epoxide Regioselectivity

Controlling organic functional-group transformations relies on matching reagent electronics and mechanism to the target oxidation state:

- **Aqueous/protic $\text{Cr(VI)}$ ($\text{H}_2\text{CrO}_4$):** Oxidizes a primary alcohol to the aldehyde, which reversibly hydrates in water to a gem-diol $\text{RCH(OH)}_2$ that undergoes rapid second chromate esterification and $E2$-like elimination to the carboxylic acid ($\Delta\text{Ox} = +4$).
- **Anhydrous, water-free oxidants (Swern oxidation, Dess–Martin periodinane [DMP], or PCC):** Exclude water so no aldehyde hydrate forms. In the **Swern** model, activated dimethylsulfoxide forms an alkoxysulfonium intermediate that undergoes base-promoted elimination to yield the aldehyde cleanly ($\Delta\text{Ox} = +2$). **DMP** uses hypervalent $\text{I(V)} \to \text{I(III)}$ periodinane ligand exchange and intramolecular $\alpha$-proton abstraction, halting strictly at the aldehyde or ketone.

Complex metal hydrides deliver nucleophilic $\text{H}^-$ equivalents ($\Delta\text{Ox} = -2$ per hydride transfer) with sharply differentiated reactivity:

| Reagent | Reactive toward | Unreactive toward (standard model) | Deliverable $\text{H}^-$ per mol |
| --- | --- | --- | --- |
| $\text{NaBH}_4$ | Aldehydes, ketones, acyl chlorides | Esters, carboxylic acids, amides | $4$ (for carbonyl reduction) |
| $\text{LiAlH}_4$ | Aldehydes, ketones, esters, acids, amides, nitriles, epoxides | Isolated alkenes/alkynes, ethers | $4$ |
| $\text{DIBAL-H}$ ($1\text{ equiv}$, low $T$) | Esters $\to$ aldehydes, nitriles $\to$ aldehydes (via stable tetrahedral adduct) | Unactivated alkenes | $1$ |

Strained three-membered epoxides ($\sim 115\text{ kJ/mol}$ ring strain) open stereospecifically with **anti** nucleophilic attack (inversion at the attacked carbon), flipping regioselectivity cleanly between basic and acidic regimes:

- **Basic/anionic nucleophiles ($\text{RO}^-, \text{RMgX}, \text{LiAlH}_4, \text{CN}^-$):** Follow a tight $S_N2$ transition state governed by steric hindrance; attack occurs selectively at the **less substituted** epoxide carbon.
- **Brønsted/Lewis acid catalysis ($\text{H}^+/\text{ROH}$ or $\text{HX}$):** Protonation of the epoxide oxygen weakens the $\text{C–O}$ bonds asynchronously. In the loose $S_N2$-like ($S_N1$-character) transition state, the bond to the **more substituted** (or benzylic/allylic) carbon lengthens further because that carbon better stabilizes partial positive charge ($\delta^+$). Consequently, weak nucleophiles attack the **more substituted** carbon while retaining stereochemical inversion.

## 4. Quantitative Scaling and Regime Comparison

The table below compares redox electron equivalents, hydrate-driven over-oxidation selectivity ($\kappa$ at $k_{\text{hyd}}/k_{\text{alc}} = 6.0$), and epoxide regioselectivity across mechanistic regimes at $298.15\text{ K}$:

| Mechanistic regime | Controlling parameter | Quantitative metric | Computed value | Synthetic selectivity outcome |
| --- | --- | --- | ---: | --- |
| Anhydrous DMP / Swern ($1^\circ$ ROH) | $K'_{\text{hyd}} = 0$ (water absent) | $\kappa = k_{\text{eff,ald}}/k_{\text{alc}}$ | $0.000$ | Halts cleanly at aldehyde ($\Delta\text{Ox} = +2$) |
| Weakly hydrated aldehyde (trace water) | $K'_{\text{hyd}} = 0.05$ ($f_{\text{hyd}} = 0.0476$) | $\kappa = 6.0 \times 0.0476$ | $0.286$ | Moderate aldehyde accumulation; partial acid |
| Aqueous $\text{Cr(VI)}$ aliphatic ROH | $K'_{\text{hyd}} = 1.20$ ($f_{\text{hyd}} = 0.5455$) | $\kappa = 6.0 \times 0.5455$ | $3.273$ | Rapid over-oxidation to $\text{RCO}_2\text{H}$ ($\Delta\text{Ox} = +4$) |
| Aqueous $\text{Cr(VI)}$ activated aldehyde | $K'_{\text{hyd}} = 2000$ ($f_{\text{hyd}} = 0.9995$) | $\kappa = 6.0 \times 0.9995$ | $5.997$ | Immediate quantitative carboxylic acid |
| Epoxide opening ($\Delta\Delta G^\ddagger = 8.40\text{ kJ/mol}$) | $T = 298.15\text{ K}$ ($RT = 2.479\text{ kJ/mol}$) | $f_{\text{major}} = e^{\Delta\Delta G^\ddagger/RT}/(1 + e^{\Delta\Delta G^\ddagger/RT})$ | $0.9673$ | $96.7\%$ major regioisomer with inversion |

## 5. Worked Numerical Example

Evaluate synthetic bifunctional molecule **SynthRedox-6** ($20.0\text{ mmol}$ of a substrate containing **one ketone**, **one methyl ester**, and **one phenolic $\text{–OH}$**) treated with $\text{LiAlH}_4$ in a theoretical stoichiometric accounting model:

1. **Hydride-Equivalent & Reagent Demand:**
   - Phenolic $\text{–OH}$ acid–base deprotonation: $1\text{ equiv H}^-$.
   - Ketone $\to$ secondary alcohol: $1\text{ equiv H}^-$.
   - Methyl ester $\to$ primary alcohol: $2\text{ equiv H}^-$.
   - Total hydride demand $= 1 + 1 + 2 = 4\text{ equiv H}^-$ per mole of substrate ($4 \times 20.0 = 80.0\text{ mmol H}^-$). Because $1\text{ mol LiAlH}_4$ delivers $4\text{ mol H}^-$, the theoretical minimum stoichiometry is $80.0 / 4 = 20.0\text{ mmol LiAlH}_4$.
2. **Oxidation-Number Accounting:** Converting the ketone carbon ($\text{Ox} = +2$) to a secondary alcohol ($\text{Ox} = 0$) gives $\Delta\text{Ox} = -2$; converting the methyl ester acyl carbon ($\text{Ox} = +3$) to a primary alcohol ($\text{Ox} = -1$) gives $\Delta\text{Ox} = -4$.
3. **Epoxide Selectivity:** If acid-catalyzed opening at the tertiary vs. primary carbon of an unsymmetrical epoxide has $\Delta\Delta G^\ddagger = 8.40\text{ kJ/mol}$ at $298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$), the major regioisomer ratio is $\exp(8.40 / 2.47896) = 29.62$, corresponding to $29.62 / 30.62 = 0.9673$ ($96.7\%$).

## 6. Model Breakdown and Experimental Confounders

Idealized chemoselective redox and epoxide models break down under four physical confounders:

- **Non-equivalent hydride delivery in $\text{LiAlH}_4$:** Although $\text{AlH}_4^-$ nominally carries four $\text{H}^-$ equivalents, substituting alkoxide ligands onto aluminum progressively alters reactivity: $\text{AlH}_4^- \to \text{AlH}_3(\text{OR})^- \to \text{AlH}_2(\text{OR})_2^- \to \text{AlH}(\text{OR})_3^-$. Sterically congested alkoxide intermediates react far more slowly than the first hydride transfer, so stoichiometric minimum calculations represent a lower bound rather than an empirical kinetic equivalence.
- **DIBAL-H over-reduction at elevated temperature:** Selective ester-to-aldehyde reduction by DIBAL-H relies on kinetic persistence of the tetrahedral aluminum hemiacetal intermediate at low thermal energy; if thermal energy permits premature elimination of $\text{RO}^-$ to the free aldehyde in the presence of excess hydride, immediate second reduction to the primary alcohol occurs.
- **Borderline $S_N1$ racemization in benzylic/tertiary epoxides:** When an acid-protonated epoxide bears a strongly resonance-stabilized benzylic or allylic carbocation site, the $\text{C–O}$ bond can cleave completely prior to nucleophilic capture, eroding *anti* stereochemical inversion into partial racemization or triggering Meinwald 1,2-hydride/alkyl shift to a carbonyl rearrangement product.
- **Conjugate 1,4- vs. 1,2-hydride selectivity:** With $\alpha,\beta$-unsaturated ketones (enones), unassisted $\text{NaBH}_4$ often delivers mixed 1,2- (allylic alcohol) and 1,4- (saturated ketone/alcohol) hydride addition; lanthanide Lewis-acid additives (Luche $\text{CeCl}_3$ model) harden the carbonyl electrophile to restore selective 1,2-reduction.

## 7. Assumptions and Scope Boundaries

Stoichiometric hydride accounting assumes ideal reactivity of all four $\text{Al–H}$ bonds without steric clustering or adventitious moisture. Regioisomer ratios assume purely kinetic irreversible ring opening without competing Meinwald rearrangement. No wet-lab quenching, pyrophoric reagent handling, solvent-drying procedures, or operational safety instructions are included.
