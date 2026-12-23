# Protein purification as quantitative evidence: selectivity, recovery and specific activity

Protein purification is a sequence of decisions about which properties can separate the target from the material around it. A fraction that looks enriched is not automatically pure, and a step that loses activity is not automatically useless. This lesson combines the charge and isoelectric-point model from week 2 with protein-binding ideas and enzyme activity measurements. All fraction values below are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Choose a protein-separation method from evidence about charge relative to $\mathrm{pI}$, molecular size or a selective binding interaction, and state its limits.
2. Calculate total protein, total activity, specific activity, recovery and fold enrichment from fraction data, and distinguish enrichment from a claim of homogeneity.

## Match the separation to the property

**Ion exchange** separates molecules by net charge $Z(\mathrm{pH})$ under the chosen buffer conditions:

$$
\begin{aligned}
\mathrm{pH} > \mathrm{pI} &\implies Z(\mathrm{pH}) < 0 \implies \text{binds positively charged anion exchanger}, \\
\mathrm{pH} < \mathrm{pI} &\implies Z(\mathrm{pH}) > 0 \implies \text{binds negatively charged cation exchanger}.
\end{aligned}
$$

The exchanger name describes the ions the matrix binds. If a fictional protein has $\mathrm{pI} = 6.2$ and remains stable at $\mathrm{pH}\;7.5$, an anion exchanger is a reasonable first choice. This does not guarantee binding: surface charge patches, salt concentration, the sample’s other proteins and the matrix all affect separation. A $\mathrm{pH}$ outside the protein’s stability range is a poor choice even if the predicted charge is favorable.

**Size-exclusion chromatography (SEC)** separates by hydrodynamic size, parameterized by the gel-phase partition coefficient $K_{\mathrm{av}}$ between the column void volume $V_0$ and total column volume $V_t$:

$$
K_{\mathrm{av}} = \frac{V_e - V_0}{V_t - V_0}, \qquad 0 \le K_{\mathrm{av}} \le 1,
$$

where $V_e$ is the elution volume. Within a column’s useful fractionation range, larger particles enter fewer pores (smaller $K_{\mathrm{av}}$) and elute earlier; smaller molecules enter more pore volume (larger $K_{\mathrm{av}}$) and elute later. SEC can separate proteins of sufficiently different sizes or remove small molecules from a protein fraction, but it has little resolving power for proteins of similar hydrodynamic size. Shape and oligomerization can change hydrodynamic size, so elution volume is not a direct molecular-mass measurement without an appropriate calibration.

**Affinity chromatography** uses a ligand that binds the target, such as a substrate-like ligand, antibody or engineered tag partner. The selective interaction can separate a target from many unrelated proteins in one step. Selectivity depends on the ligand and conditions: a buried tag, weak binding, nonspecific matrix interactions or a condition that disrupts target activity can reduce useful recovery. An affinity step is not evidence that all contaminants are gone.

These methods answer different questions. Ion exchange asks whether molecules differ in charge under the selected conditions; SEC asks whether they differ in hydrodynamic size; affinity asks whether one molecule binds a chosen ligand. A convincing purification strategy uses orthogonal properties rather than repeating the same weak separation. A denaturing $\text{SDS-PAGE}$ gel can show an approximate subunit-size pattern and reveal some contaminants, but bands can co-migrate and the treatment does not preserve native complexes or demonstrate enzyme activity.

## Read a purification table

For an enzyme, define one activity unit ($1\;\mathrm{U}$) as $1\;\mu\mathrm{mol}$ of product formed per minute under one fixed, stated assay condition. For each fraction $k$ with volume $V_k$ ($\mathrm{mL}$), total protein concentration $c_k$ ($\mathrm{mg/mL}$), and volumetric activity $a_k$ ($\mathrm{U/mL}$), relative to starting extract ($k = 0$):

$$
\begin{aligned}
M_k &= V_k \cdot c_k \quad (\text{total protein, mg}), & A_k &= V_k \cdot a_k \quad (\text{total activity, U}), \\
\mathrm{SA}_k &= \frac{A_k}{M_k} = \frac{a_k}{c_k} \quad (\text{specific activity, U/mg}), & \mathrm{Recovery}_k &= \frac{A_k}{A_0} \times 100\%, \\
\mathrm{Fold}_k &= \frac{\mathrm{SA}_k}{\mathrm{SA}_0} = \frac{A_k / A_0}{M_k / M_0}.
\end{aligned}
$$

| Fraction | Volume (mL) | Protein (mg/mL) | Activity (U/mL) | Total protein (mg) | Total activity (U) | Specific activity (U/mg) | Recovery (%) | Fold enrichment |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Crude extract | 50 | 2.00 | 120 | 100 | 6,000 | 60 | 100 | 1.00 |
| Ion-exchange pool | 20 | 0.80 | 210 | 16 | 4,200 | 262.5 | 70 | 4.375 |
| Affinity pool | 8 | 0.10 | 420 | 0.8 | 3,360 | 4,200 | 56 | 70 |

Checking the ion-exchange and affinity pools explicitly confirms how enrichment couples activity recovery to protein removal:

$$
\begin{aligned}
\text{Ion-exchange:} &\quad M_1 = 20 \times 0.80 = 16\;\mathrm{mg}, \quad A_1 = 20 \times 210 = 4{,}200\;\mathrm{U}, \\
&\quad \mathrm{SA}_1 = \frac{4{,}200}{16} = 262.5\;\mathrm{U/mg}, \quad \mathrm{Recovery}_1 = \frac{4{,}200}{6{,}000} \times 100\% = 70\%, \quad \mathrm{Fold}_1 = \frac{262.5}{60} = 4.375, \\
\text{Affinity:} &\quad M_2 = 8 \times 0.10 = 0.8\;\mathrm{mg}, \quad A_2 = 8 \times 420 = 3{,}360\;\mathrm{U}, \\
&\quad \mathrm{SA}_2 = \frac{3{,}360}{0.8} = 4{,}200\;\mathrm{U/mg}, \quad \mathrm{Recovery}_2 = \frac{3{,}360}{6{,}000} \times 100\% = 56\%, \quad \mathrm{Fold}_2 = \frac{4{,}200}{60} = 70.
\end{aligned}
$$

Notice the identity $\mathrm{Fold}_2 = (0.56)/(0.8/100) = 0.56/0.008 = 70$: achieving $70$-fold enrichment at $56\%$ activity recovery requires removing $99.2\%$ of the starting protein mass. The rise in specific activity is evidence of enrichment only if the same assay remains comparable across fractions and the measured activity belongs to the target. It does not establish a single-protein preparation: an inhibitor removed during purification can raise measured activity, a target can lose activity, and a contaminant can contribute to the assay. Orthogonal evidence, such as a gel plus a target-specific assay, strengthens the claim but still has its own detection limits.

Recovery and enrichment are different goals. A step may sharply reduce total activity yet greatly increase activity per milligram. That trade-off may be acceptable if the goal is a clean mechanistic assay and enough active material remains; it may be unacceptable if the next experiment requires a large yield. When activity drops, consider target loss, denaturation, oxidation, inhibitor carryover, assay interference and dilution before deciding that the target protein was physically lost. Compare fractions using the same assay definition, blank correction and dilution range.

## Worked example

**Problem.** A synthetic affinity fraction has a volume of $12\;\mathrm{mL}$, a total-protein concentration of $0.25\;\mathrm{mg/mL}$, and an activity concentration of $90\;\mathrm{U/mL}$. The starting extract had $6{,}000\;\mathrm{U}$ total activity and $60\;\mathrm{U/mg}$ specific activity. Calculate total protein, total activity, recovery and fold enrichment.

**Step 1–4: compute fraction totals, recovery, specific activity, and enrichment.**

$$
\begin{aligned}
M &= 12\;\mathrm{mL} \times 0.25\;\mathrm{mg/mL} = 3.0\;\mathrm{mg}, \\
A &= 12\;\mathrm{mL} \times 90\;\mathrm{U/mL} = 1{,}080\;\mathrm{U}, \\
\mathrm{Recovery} &= \frac{1{,}080\;\mathrm{U}}{6{,}000\;\mathrm{U}} \times 100\% = 18\%, \\
\mathrm{SA} &= \frac{1{,}080\;\mathrm{U}}{3.0\;\mathrm{mg}} = 360\;\mathrm{U/mg}, \qquad \mathrm{Fold} = \frac{360\;\mathrm{U/mg}}{60\;\mathrm{U/mg}} = 6\text{-fold}.
\end{aligned}
$$

The result describes the activity recovered under the specified assay and the increase in activity per measured protein. It does not say that $18\%$ of all target molecules remain, because inactive target molecules are not counted as activity.

## Common mistakes

- Calling an anion exchanger a negative matrix; it is positively charged and binds negatively charged species.
- Assuming SEC always separates by exact molecular mass, even when shape or aggregation changes hydrodynamic size.
- Treating specific activity as a direct purity measurement without checking assay comparability or co-migrating contaminants.
- Reporting recovery from protein mass when the table defines recovery from total enzyme activity.
- Concluding that lower activity proves the protein was lost instead of considering inactivation or assay interference.

## Practice boundaries and references

The accompanying items use the same synthetic fraction table and permit unlimited retries; they are not collected or graded. No laboratory procedure is provided. For optional method background, see Cytiva’s [protein purification strategies handbook](https://cdn.cytivalifesciences.com/api/public/content/digi-15680-pdf), [ion-exchange chromatography handbook](https://cdn.cytivalifesciences.com/api/public/content/digi-13101-original), and [size-exclusion chromatography handbook](https://cdn.cytivalifesciences.com/api/public/content/digi-11639-original). These are link-only technical references; no handbook text, table or figure is reproduced here.
