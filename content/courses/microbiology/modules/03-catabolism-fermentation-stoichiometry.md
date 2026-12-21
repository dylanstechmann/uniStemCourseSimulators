# Central Catabolism, Fermentation Stoichiometry, and Redox Electron Balances

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Glycolytic Diversity: EMP, Entner-Doudoroff, and Pentose Phosphate

Heterotrophic bacteria, archaea, and fungi funnel hexoses through distinct central carbon routes that navigate a fundamental trade-off among net ATP yield, reducing cofactor speciation ($\text{NADH}$ vs. $\text{NADPH}$), thermodynamic driving force, and total catalytic protein mass:

- **Embden-Meyerhof-Parnas (EMP) pathway:** Phosphorylates glucose and cleaves fructose-1,6-bisphosphate into two triose phosphates, netting $2\text{ ATP}$ (substrate-level phosphorylation) and $2\text{ NADH}$ per glucose converted to $2$ pyruvate. Because several EMP reactions (such as aldolase and triose-phosphate isomerase) operate close to thermodynamic equilibrium ($\Delta G' \approx 0$), sustaining high forward flux requires elevated enzyme concentrations.
- **Entner-Doudoroff (ED) pathway:** Widespread in strict aerobes, marine bacteria, and pseudomonads lacking phosphofructokinase; oxidizes glucose-6-phosphate to 6-phosphogluconate, dehydrates it to 2-keto-3-deoxy-6-phosphogluconate (KDPG), and cleaves KDPG into one pyruvate and one glyceraldehyde-3-phosphate, netting $1\text{ ATP}$, $1\text{ NADH}$, and $1\text{ NADPH}$ per glucose. Because ED reactions drop more free energy per step, quantitative enzyme-cost models show ED requires roughly $3\text{–}4\times$ less catalytic protein mass than EMP at equal glucose flux—an attractive proteome savings whenever aerobic respiration supplies ample oxidative ATP anyway.
- **Pentose phosphate pathway (PPP):** Diverts glucose-6-phosphate through oxidative decarboxylation to supply cytosolic $\text{NADPH}$ for reductive biosynthesis (lipids, amino acids, glutathione/thioredoxin redox defense) alongside non-oxidative sugar-phosphate rearrangements generating ribose-5-phosphate (nucleotides) and erythrose-4-phosphate (aromatic amino acids).

## 2. Anaerobic Fermentation Stoichiometry and Electron Closure

When no external terminal electron acceptor ($\text{O}_2, \text{NO}_3^-, \text{SO}_4^{2-}$) is available, the cytoplasmic $\text{NAD}^+$ pool is finite and small ($\sim 1\text{–}3\text{ mM}$). Continuous glycolysis therefore requires exact **intracellular redox closure**: every mole of $\text{NADH}$ generated during substrate oxidation must be re-oxidized back to $\text{NAD}^+$ by reducing internal organic intermediates derived from pyruvate. Representative stoichiometries per mole of glucose ($\text{C}_6\text{H}_{12}\text{O}_6$, $M_S = 180.156\text{ g/mol}$) include:

- **Homolactic fermentation:** $\text{C}_6\text{H}_{12}\text{O}_6 \to 2\,\text{CH}_3\text{CH(OH)COOH}$ ($M_{\text{lactate}} = 90.08\text{ g/mol}$), yielding $2\text{ ATP}$ and zero net $\text{CO}_2$ or $\text{NADH}$ excess.
- **Ethanolic fermentation:** $\text{C}_6\text{H}_{12}\text{O}_6 \to 2\,\text{C}_2\text{H}_5\text{OH} + 2\,\text{CO}_2$ ($M_{\text{EtOH}} = 46.068\text{ g/mol}$), yielding $2\text{ ATP}$ via EMP (yeast) or $1\text{ ATP}$ via ED (*Zymomonas*).
- **Mixed-acid fermentation:** Cleaves pyruvate via pyruvate formate-lyase ($\text{PFL}$) without producing extra $\text{NADH}$, splitting acetyl-CoA between ethanol (which consumes $2\text{ NADH}$ to close redox balance) and acetate (which yields $1$ extra substrate-level ATP via phosphotransacetylase and acetate kinase). Balancing both branches produces $1\text{ acetate} + 1\text{ ethanol} + 2\text{ formate}$ per glucose, lifting net ATP yield from $2$ to $3\text{ ATP/glucose}$.

If a molar fraction $f_p$ of consumed substrate (mass concentration $\Delta S$ in $\text{g/L}$) enters product pathway $p$ with stoichiometric molar ratio $\nu_{p/S}$ ($\text{mol product / mol substrate}$), product mass concentration is:

$$P = \frac{\Delta S}{M_S}\,f_p\,\nu_{p/S}\,M_P \quad [\text{g/L}].$$

## 3. First-Principles Derivation: Degree of Reduction ($\gamma$), Electron Conservation, and Aerobic Respiratory Quotient

Macroscopic bioprocess stoichiometry does not require knowing every intracellular enzyme flux: elemental and electron conservation alone place exact algebraic constraints on biomass yield, product yield, oxygen demand, and $\text{CO}_2$ evolution. Normalize every organic species to a $1\text{-C-mol}$ empirical formula $\text{CH}_h\text{O}_o\text{N}_n$ (for example, glucose $\text{C}_6\text{H}_{12}\text{O}_6$ normalizes to $\text{CH}_2\text{O}$; ethanol $\text{C}_2\text{H}_6\text{O}$ normalizes to $\text{CH}_3\text{O}_{0.5}$; typical bacterial biomass normalizes near $\text{CH}_{1.8}\text{O}_{0.5}\text{N}_{0.2}$).

Define the **degree of reduction** $\gamma$ as the number of equivalents of available electrons per carbon atom transferred to $\text{O}_2$ upon complete combustion to the reference states $\text{CO}_2$ ($0$), $\text{H}_2\text{O}$ ($0$), and $\text{NH}_3$ ($0$). Assigning formal electron counts $\text{C} = +4$, $\text{H} = +1$, $\text{O} = -2$, and $\text{N} = -3$ (so $\text{CO}_2 = 4 - 4 = 0$, $\text{H}_2\text{O} = 2 - 2 = 0$, $\text{NH}_3 = -3 + 3 = 0$) gives:

$$\gamma = 4 + h - 2o - 3n.$$

Check representative values directly:
- Glucose ($\text{CH}_2\text{O}$): $\gamma_S = 4 + 2 - 2(1) = 4.00$.
- Ethanol ($\text{CH}_3\text{O}_{0.5}$): $\gamma_P = 4 + 3 - 2(0.5) = 6.00$.
- Glycerol ($\text{CH}_{8/3}\text{O}$): $\gamma = 4 + 8/3 - 2 = 4.667$.
- Typical dry biomass ($\text{CH}_{1.8}\text{O}_{0.5}\text{N}_{0.2}$): $\gamma_X = 4 + 1.8 - 2(0.5) - 3(0.2) = 4.20$.
- Molecular oxygen ($\text{O}_2$): accepts $4$ electrons per molecule ($\gamma_{\text{O}_2} = -4$).

Now write the macroscopic $1\text{-C-mol}$ growth equation with ammonia as nitrogen source:

$$\text{CH}_{h_S}\text{O}_{o_S} + a\,\text{O}_2 + b\,\text{NH}_3 \longrightarrow y_{X/S}\,\text{CH}_{h_X}\text{O}_{o_X}\text{N}_{n_X} + y_{P/S}\,\text{CH}_{h_P}\text{O}_{o_P} + y_{C/S}\,\text{CO}_2 + d\,\text{H}_2\text{O}.$$

Here $y_{X/S}$, $y_{P/S}$, and $y_{C/S}$ are carbon yields ($\text{C-mol per C-mol substrate}$), and $a$ is molar $\text{O}_2$ demand ($\text{mol O}_2\text{ per C-mol substrate}$). Conservation of carbon and conservation of available electrons immediately yield two coupled linear identities:

$$1 = y_{X/S} + y_{P/S} + y_{C/S} \qquad (\text{carbon balance}),$$

$$\gamma_S - 4\,a = y_{X/S}\,\gamma_X + y_{P/S}\,\gamma_P \qquad (\text{electron / degree-of-reduction balance}).$$

Two striking predictions follow directly without invoking any intracellular pathway details:

1. **Thermodynamic/stoichiometric ceiling on anaerobic fermentation yield:** Setting $a = 0$ (no oxygen) and $y_{X/S} \to 0$ (pure resting-cell conversion) forces $y_{P/S,\max} = \gamma_S / \gamma_P$. For glucose ($\gamma_S = 4$) to ethanol ($\gamma_P = 6$), $y_{P/S,\max} = 4/6 = 2/3$ of input carbon—leaving $y_{C/S} = 1/3$ obligately lost as $\text{CO}_2$, which is exactly $2\text{ mol EtOH} + 2\text{ mol CO}_2$ per $6\text{-C}$ glucose! Converting to mass yield gives $(2 \times 46.068)/180.156 = 0.5114\text{ g EtOH / g glucose}$, an unbreakable Gay-Lussac conservation limit. Moreover, if biomass forms anaerobically with $\gamma_X = 4.20 > \gamma_S = 4.00$, synthesizing biomass consumes net electrons, creating a small excess of $\text{NADH}$ that yeast balances by secreting reduced glycerol ($\gamma = 4.667$).
2. **Exact aerobic respiratory quotient ($\text{RQ}$) with biomass synthesis:** In pure aerobic growth without soluble byproducts ($y_{P/S} = 0$), solving the two balances gives $y_{C/S} = 1 - y_{X/S}$ and $a = (\gamma_S - y_{X/S}\,\gamma_X) / 4$. Dividing $\text{CO}_2$ evolved by $\text{O}_2$ consumed yields the exact respiratory quotient:
   $$\text{RQ} = \frac{q_{\text{CO}_2}}{q_{\text{O}_2}} = \frac{y_{C/S}}{a} = \frac{4\,(1 - y_{X/S})}{\gamma_S - y_{X/S}\,\gamma_X}.$$
   Notice what happens as $y_{X/S} \to 0$ (pure maintenance respiration): $\text{RQ} \to 4/\gamma_S$, recovering $\text{RQ} = 1.00$ for glucose ($\gamma_S = 4$), $\text{RQ} = 4/6 = 0.667$ for ethanol, and $\text{RQ} \approx 0.70$ for long-chain fatty acids ($\gamma_S \approx 5.75$). Yet during rapid aerobic growth on glucose ($y_{X/S} = 0.50$, $\gamma_X = 4.20$), because biomass is slightly *more reduced* than glucose, $\text{RQ} = 4(0.50)/(4.00 - 2.10) = 1.053 > 1.00$ even with zero fermentation! Conversely, onset of overflow ethanolic fermentation ($y_{P/S} > 0$, $\text{CO}_2$ released without $\text{O}_2$ uptake) drives $\text{RQ}$ steeply above $1.2\text{–}2.0$, providing a real-time off-gas diagnostic of Crabtree or overflow metabolism.

## 4. Macroscopic Biomass Yield, Carbon Recovery, and Oxygen Uptake

In engineering mass units, observed biomass yield is $Y_{X/S} = \Delta X / \Delta S$ ($\text{g biomass / g substrate}$), volumetric oxygen uptake rate is $\text{OUR} = q_{\text{O}_2}\,X$ ($\text{mmol O}_2\text{/(L}\cdot\text{h)}$), and percentage carbon recovery across biomass (typically $45\text{–}50\text{ wt\% C}$), $\text{CO}_2$, and soluble byproducts audits data closure:

$$R_C = \frac{n_{C,\text{biomass}} + n_{C,\text{CO}_2} + n_{C,\text{products}}}{n_{C,\text{substrate}}} \times 100\%.$$

Pairing carbon recovery $R_C$ with degree-of-reduction (electron) recovery $R_\gamma = \frac{y_{X/S}\gamma_X + y_{P/S}\gamma_P + 4a}{\gamma_S} \times 100\%$ isolates missing measurements: if $R_C = 92\%$ while $R_\gamma = 92\%$ as well, the unmeasured carbon has $\gamma \approx \gamma_S$ (e.g., extracellular polysaccharide or acetate); if $R_\gamma$ drops much lower than $R_C$, a highly reduced volatile compound such as ethanol ($\gamma = 6$) or $\text{H}_2$ is escaping undetected in the exhaust gas.

## 5. Quantitative Scaling and Regime Comparison

The table compares central catabolic routes and macroscopic stoichiometry across substrates and aeration regimes:

| Catabolic Pathway / Regime | Substrate $\gamma_S$ | Net ATP / mol Hexose | Theoretical Max Mass Yield | Characteristic $\text{RQ}$ | Primary Proteome / Redox Feature |
| --- | ---: | ---: | --- | --- | --- |
| EMP homolactic fermentation | $4.00$ | $2$ | $1.000\text{ g lactate/g glc}$ | N/A (anoxic, no $\text{CO}_2$) | Exact redox closure via lactate dehydrogenase |
| EMP ethanolic fermentation | $4.00$ | $2$ | $0.511\text{ g EtOH/g glc}$ | $\infty$ ($\text{CO}_2$, no $\text{O}_2$) | $1/3$ of carbon obligately lost as $\text{CO}_2$ |
| ED ethanolic fermentation | $4.00$ | $1$ | $0.511\text{ g EtOH/g glc}$ | $\infty$ | Lower enzyme mass; $1\text{ NADH} + 1\text{ NADPH}$ |
| Mixed-acid (acetate + EtOH) | $4.00$ | $3$ | Variable branch split | N/A | Extra acetate-kinase ATP offset by EtOH sink |
| Aerobic glucose growth ($y_{X/S}=0.50$) | $4.00$ | $\sim 26\text{–}32$ | $\sim 0.50\text{ g/g}$ | $1.053$ ($\gamma_X = 4.20$) | High oxidative ATP; slight $\text{RQ} > 1$ from biomass |
| Aerobic lipid/alkane oxidation ($y_{X/S}=0$) | $5.75\text{–}6.13$ | High | High ($> 0.8\text{ g/g}$ possible) | $0.65\text{–}0.70$ | High $\text{O}_2$ demand per C-mol; strong heat load |

## 6. Worked Example: Ethanolic Fermentation and Aerobic Carbon-Electron Balance

Suppose a synthetic anaerobic culture consumes $\Delta S = 60.0\text{ g/L}$ glucose ($M_S = 180.156\text{ g/mol}$), routing $f_{\text{EtOH}} = 0.850$ to ethanolic fermentation ($M_{\text{EtOH}} = 46.068\text{ g/mol}$) and the remaining $15.0\%$ to biomass and glycerol:

1. **Ethanol concentration:**
   $$P_{\text{EtOH}} = \frac{60.0}{180.156} \times 0.850 \times 2 \times 46.068 = 26.083\text{ g/L}.$$
   (Full precision: $26.0826\text{ g/L}$, corresponding to $85.0\%$ of the $30.685\text{ g/L}$ theoretical Gay-Lussac maximum.)
2. **Aerobic respiration and carbon recovery:** In a separate aerobic batch at biomass concentration $X = 3.50\text{ g/L}$ with specific oxygen uptake $q_{\text{O}_2} = 7.20\text{ mmol/(g}\cdot\text{h)}$, $\text{OUR} = 3.50 \times 7.20 = 25.2\text{ mmol/(L}\cdot\text{h)}$. Consuming $15.0\text{ g/L}$ glucose ($n_{C,\text{substrate}} = 6 \times 15.0 / 180.156 = 0.49957\text{ mol C/L}$) to produce $6.60\text{ g/L}$ biomass ($48.0\text{ wt\% C} \implies 6.60 \times 0.480 / 12.011 = 0.26376\text{ mol C/L}$) and $0.220\text{ mol/L}$ $\text{CO}_2$ yields:
   $$R_C = \frac{0.26376 + 0.220}{0.49957} \times 100\% = 96.8\%, \qquad Y_{X/S} = \frac{6.60}{15.0} = 0.440\text{ g/g}.$$
3. **Degree-of-reduction $\text{RQ}$ check:** Using $y_{X/S} = 0.26376 / 0.49957 = 0.5280\text{ C-mol/C-mol}$ and $\gamma_X = 4.20$ with zero soluble byproducts predicts $a = (4.00 - 0.5280 \times 4.20)/4 = 0.4456\text{ mol O}_2/\text{C-mol}$, $y_{C/S} = 1 - 0.5280 = 0.4720$, and $\text{RQ} = 0.4720 / 0.4456 = 1.059$.

## 7. Model Breakdown and Experimental Confounders

Macroscopic carbon and degree-of-reduction balances fail silently when five experimental confounders are overlooked:

- **Volatile product stripping:** Vigorous air sparging strips volatile ethanol, acetaldehyde, acetone, or organic acids into the exhaust gas; measuring only liquid HPLC samples produces $R_C < 100\%$ and an even sharper drop in electron recovery $R_\gamma$.
- **Dissolved $\text{CO}_2$ and bicarbonate buffering:** At neutral or alkaline $\text{pH}$, substantial metabolically generated $\text{CO}_2$ dissolves as $\text{HCO}_3^-$ rather than exiting immediately to the off-gas analyzer. Transient $\text{pH}$ titration with acid or base releases or traps $\text{CO}_2$, causing apparent $\text{RQ}$ spikes unrelated to true cellular metabolism.
- **Dynamic biomass elemental composition:** Assuming fixed $\text{CH}_{1.8}\text{O}_{0.5}\text{N}_{0.2}$ ($48\text{ wt\% C}$, $\gamma_X = 4.20$) breaks down under nitrogen limitation when cells accumulate carbon-rich storage polymers such as polyhydroxybutyrate ($\text{PHB}$, $\gamma = 4.50$) or glycogen ($\gamma = 4.00$), or when ash content shifts dry-weight calibration.
- **Nitrate vs. ammonia nitrogen source:** Switching from $\text{NH}_3$ ($\text{N}$ oxidation state $-3$, reference $0$) to $\text{NO}_3^-$ ($\text{N}$ oxidation state $+5$) requires $8$ extra reducing equivalents per mole of assimilated nitrogen, altering $\gamma_X$ from $4.20$ to $4.20 + 8(0.2) = 5.80$ relative to nitrate and markedly shifting $\text{RQ}$.
- **Overflow metabolism and anaplerotic fixation:** Fast-growing cells often excrete unmonitored organic acids (acetate, pyruvate, succinate) even under excess dissolved $\text{O}_2$ due to proteome-allocation limits on respiratory complexes, whereas carboxylation reactions (PEP carboxylase) assimilate external $\text{CO}_2$ and distort naive $\text{RQ}$ ratios.

## 8. Scope Boundaries

All catabolic yields, off-gas rates, and carbon balances above are synthetic pedagogical models. Industrial food or beverage fermentation licensing, pharmaceutical bioprocessing, clinical metabolic testing, and wet-lab pathogen culturing are strictly excluded from this course.
