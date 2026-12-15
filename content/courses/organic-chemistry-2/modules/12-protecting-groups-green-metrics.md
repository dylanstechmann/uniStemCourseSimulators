# Protecting-Group Orthogonality, Chemoselective FGI & Quantitative Synthesis Metrics

**Module:** 12 (`organic-chemistry-2-12`) | **Scope:** Theoretical & synthetic protecting-group logic and mass-efficiency accounting (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [UCI Chem 51C](https://open.uci.edu/courses/chem_51c_organic_chemistry.html).

## 1. Protecting-Group Orthogonality Matrices

In multifunctional organic synthesis, two functional groups may share overlapping nucleophilic or electrophilic reactivity (for instance, an alcohol $-\text{OH}$ quenching a Grignard reagent intended for a ketone, or an amine competing during an ester coupling). When chemoselective reagents cannot differentiate two groups directly, a **protecting group (PG)** temporarily masks one group, survives all intervening transformations, and cleaves selectively without disturbing other protecting groups or product bonds.

Two protecting groups are **orthogonal** when each can be installed and removed using a distinct chemical trigger (acid, base, fluoride, hydrogenolysis, or oxidation/reduction) that leaves the other untouched:

| Functional group | Protecting group | Stable toward | Selective cleavage trigger |
| --- | --- | --- | --- |
| Alcohol ($\text{–OH}$) | **TBS** (*tert*-butyldimethylsilyl ether) | Strong bases, organometallics, hydrides, mild oxidants | Fluoride ($\text{Bu}_4\text{NF}$ / $\text{HF}\cdot\text{py}$) or strong acid |
| Alcohol ($\text{–OH}$) | **Bn** (benzyl ether) | Strong acids, strong bases, hydrides, fluoride | Catalytic hydrogenolysis ($\text{H}_2/\text{Pd}$) or oxidative $\text{DDQ}$ (for PMB) |
| Aldehyde/Ketone | **1,3-Dioxolane** (cyclic acetal) | Strong bases, $\text{LiAlH}_4$, Grignards, Wittig ylides | Aqueous Brønsted acid ($\text{H}_3\text{O}^+$) |
| Amine ($\text{–NH}_2$) | **Boc** (*tert*-butyloxycarbonyl carbamate) | Bases, catalytic hydrogenolysis, nucleophiles | Strong anhydrous acid (e.g., $\text{TFA}$) |
| Amine ($\text{–NH}_2$) | **Fmoc** (fluorenylmethyloxycarbonyl) | Strong acids (orthogonal to Boc!), mild oxidants | Mild secondary amine base (piperidine, $E1\text{cB}$) |
| Amine ($\text{–NH}_2$) | **Cbz** (benzyloxycarbonyl) | Acid (mild), base, nucleophiles | Hydrogenolysis ($\text{H}_2/\text{Pd}$) |

Consider a tri-functional target bearing a ketone, a secondary alcohol, and a primary amine. Masking the ketone as a **cyclic acetal** (acid-labile), the alcohol as a **TBS ether** (fluoride-labile), and the amine as an **Fmoc carbamate** (base-labile) creates a three-way orthogonal set: each mask can be removed in any desired order! By contrast, pairing an acid-labile THP ether with an acid-labile Boc carbamate lacks clean orthogonality because acidic cleavage removes both simultaneously.

## 2. Step-Yield Compounding, Atom Economy, RME & Process Mass Intensity

Protecting groups carry a severe quantitative penalty: every protection–deprotection loop adds **two extra synthetic steps** plus extra stoichiometric reagents and purification mass. Four standard metrics quantify this cost across a synthetic transformation or multistep route:

1. **Overall Route Yield ($Y_{\text{overall}}$):** For $N$ sequential steps with fractional yields $y_1, y_2, \dots, y_N$:
   $$Y_{\text{overall}} = \prod_{i=1}^{N} y_i.$$
   Even at $90\%$ yield per step, adding two protecting-group steps reduces yield by a factor of $0.90^2 = 0.81$ ($19\%$ loss of advanced material).
2. **Atom Economy ($\text{AE}$):** Ideal stoichiometric incorporation of reactant molar masses into the target product (assuming $100\%$ yield and ignoring solvents/excesses):
   $$\text{AE} = \frac{MW_{\text{target}}}{\sum_{\text{reactants}} \nu_j MW_j} \times 100\%.$$
   A Diels–Alder cycloaddition has $\text{AE} = 100\%$ (every reactant atom resides in the adduct), whereas a Wittig olefination loses triphenylphosphine oxide ($MW = 278.28\text{ g/mol}$) as stoichiometric waste, depressing $\text{AE}$ dramatically.
3. **Reaction Mass Efficiency ($\text{RME}$):** Captures both atom economy and actual yield/stoichiometric excess of reactants:
   $$\text{RME} = \frac{m_{\text{isolated product}}}{\sum m_{\text{all reactants}}} \times 100\%.$$
4. **Process Mass Intensity ($\text{PMI}$) and Environmental Factor ($E$):** Accounts for **every input mass** (reactants, catalysts, solvents, workup/purification auxiliaries) per unit mass of isolated product:
   $$\text{PMI} = \frac{m_{\text{total inputs}}}{m_{\text{isolated product}}}, \qquad E\text{-factor} = \text{PMI} - 1 = \frac{m_{\text{waste}}}{m_{\text{isolated product}}}.$$

## 3. Worked Numerical Example

Compare synthetic olefination and multistep route accounting **SynthMetric-12**:

1. **Atom Economy Contrast (Diels–Alder vs. Wittig):**
   - Synthetic Diels–Alder: diene ($MW = 68.12\text{ g/mol}$) + dienophile ($MW = 98.06\text{ g/mol}$) $\to$ bicyclic adduct ($MW = 166.18\text{ g/mol}$). Every atom is retained: $\text{AE} = (166.18 / 166.18) \times 100\% = 100.0\%$.
   - Synthetic Wittig olefination producing alkene ($MW = 180.25\text{ g/mol}$) alongside $\text{Ph}_3\text{P=O}$ ($MW = 278.28\text{ g/mol}$) from aldehyde ($MW = 106.12\text{ g/mol}$) + ylide ($MW = 352.41\text{ g/mol}$):
     $$\text{AE} = \frac{180.25}{106.12 + 352.41} \times 100\% = \frac{180.25}{458.53} \times 100\% = 39.31\%.$$
2. **RME and PMI Accounting:** Suppose a synthetic coupling consumes $1.20\text{ kg}$ of substrate + $1.80\text{ kg}$ of coupling partner + $22.0\text{ kg}$ of total solvent/workup media to isolate $1.25\text{ kg}$ of target product:
   $$\text{RME} = \frac{1.25}{1.20 + 1.80} \times 100\% = 41.67\%, \qquad \text{PMI} = \frac{1.20 + 1.80 + 22.0}{1.25} = \frac{25.0}{1.25} = 20.0,$$
   giving an $E$-factor of $20.0 - 1 = 19.0$.
3. **Protecting-Group Step Penalty:** Replacing a 2-step TBS protection/deprotection ($y = 0.88$ each) with a direct chemoselective step increases overall yield across the sequence by a factor of $1 / (0.88)^2 = 1.2913$ ($+29.1\%$ more product).

## 4. Assumptions and Scope Boundaries

$\text{AE}$ and $\text{RME}$ evaluate single-pass stoichiometry without solvent recycling credits; $\text{PMI}$ treats all unrecovered solvent as input mass unless closed-loop recovery fractions are explicitly specified. All routes and metrics are synthetic mass-balance models with zero wet-lab solvent-handling, purification, or disposal procedures.
