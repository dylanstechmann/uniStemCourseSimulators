# Central Catabolism, Fermentation Stoichiometry, and Redox Electron Balances

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Glycolytic Diversity: EMP, Entner-Doudoroff, and Pentose Phosphate

Heterotrophic bacteria and fungi oxidize hexoses through distinct central pathways that trade ATP yield for NADPH supply and enzyme protein cost:
- **Embden-Meyerhof-Parnas (EMP) pathway:** Cleaves one glucose into two pyruvate molecules, netting $2\text{ ATP}$ (substrate-level phosphorylation) and $2\text{ NADH}$ per glucose.
- **Entner-Doudoroff (ED) pathway:** Common in strict aerobes and pseudomonads lacking phosphofructokinase; produces $1\text{ ATP}$, $1\text{ NADH}$, and $1\text{ NADPH}$ per glucose at lower proteome investment.
- **Pentose phosphate pathway (PPP):** Generates cytosolic $\text{NADPH}$ for reductive biosynthesis plus ribose-5-phosphate and erythrose-4-phosphate precursors for nucleotides and aromatic amino acids.

## 2. Anaerobic Fermentation Stoichiometry and Electron Closure

In the absence of an external terminal electron acceptor, cells must re-oxidize all catabolic $\text{NADH}$ back to $\text{NAD}^+$ using internal organic intermediates so net intracellular redox balance closes exactly. Representative fermentation stoichiometries per mole of glucose ($\text{C}_6\text{H}_{12}\text{O}_6$, $M = 180.156\text{ g/mol}$) include:
- **Homolactic fermentation:** $\text{C}_6\text{H}_{12}\text{O}_6 \to 2\,\text{CH}_3\text{CH(OH)COOH}$ ($M = 90.08\text{ g/mol}$), yielding $2\text{ ATP}$ and zero net $\text{CO}_2$ or $\text{NADH}$ excess.
- **Ethanolic fermentation:** $\text{C}_6\text{H}_{12}\text{O}_6 \to 2\,\text{C}_2\text{H}_5\text{OH} + 2\,\text{CO}_2$ ($M_{\text{EtOH}} = 46.068\text{ g/mol}$), yielding $2\text{ ATP}$ (or $1\text{ ATP}$ in ED-utilizing *Zymomonas*).
- **Mixed-acid fermentation:** Splits pyruvate via pyruvate formate-lyase into acetate, ethanol, formate (or $\text{H}_2 + \text{CO}_2$), and succinate to balance $\text{NADH}/\text{NAD}^+$ while gaining an extra acetate-kinase ATP whenever acetyl-CoA goes to acetate instead of ethanol.

If a fraction $f_p$ of consumed glucose (mass concentration $\Delta S$ in $\text{g/L}$) enters product pathway $p$ with stoichiometric molar yield $\nu_{p/S}$ (e.g., $\nu = 2\text{ mol product/mol glucose}$), product mass concentration is:

$$P = \frac{\Delta S}{M_S}\,f_p\,\nu_{p/S}\,M_P \quad [\text{g/L}].$$

## 3. Macroscopic Carbon, Biomass Yield, and Oxygen Uptake Balances

For quantitative aerobic culture mass balances, define observed biomass yield on substrate $Y_{X/S} = \Delta X / \Delta S$ ($\text{g biomass / g substrate}$), volumetric oxygen uptake rate $\text{OUR} = q_{\text{O}_2}\,X$ ($\text{mmol O}_2\text{/(L}\cdot\text{h)}$), and respiratory quotient:

$$\text{RQ} = \frac{q_{\text{CO}_2}}{q_{\text{O}_2}} = \frac{\Delta \text{CO}_2}{\Delta \text{O}_2}.$$

Pure aerobic oxidation of glucose yields $\text{RQ} = 1.00$ ($\text{C}_6\text{H}_{12}\text{O}_6 + 6\text{O}_2 \to 6\text{CO}_2 + 6\text{H}_2\text{O}$), whereas substrates more reduced than carbohydrate (alkanes, lipids) give $\text{RQ} < 1.00$ and overflow fermentative $\text{CO}_2$ production pushes $\text{RQ} > 1.00$. Carbon recovery checks mass conservation across biomass (typically $45\text{–}50\text{ wt\% C}$), $\text{CO}_2$, and soluble byproducts:

$$R_C = \frac{n_{C,\text{biomass}} + n_{C,\text{CO}_2} + n_{C,\text{products}}}{n_{C,\text{substrate}}} \times 100\%.$$

Similarly, degree-of-reduction ($\gamma$, available electrons per C-atom relative to $\text{CO}_2, \text{H}_2\text{O}, \text{NH}_3$) enforces electron conservation across reactants and products, flagging unmeasured byproducts or gas-stripping losses when recovery departs significantly from $100\%$.

## 4. Worked Example: Ethanolic Fermentation and Aerobic Carbon Balance

Suppose a synthetic anaerobic culture consumes $\Delta S = 60.0\text{ g/L}$ glucose ($M = 180.156\text{ g/mol}$), routing $f_{\text{EtOH}} = 0.850$ to ethanolic fermentation ($M_{\text{EtOH}} = 46.068\text{ g/mol}$) and the remaining $15.0\%$ to biomass and glycerol:

1. **Ethanol concentration:**
   $$P_{\text{EtOH}} = \frac{60.0}{180.156} \times 0.850 \times 2 \times 46.068 = 26.077\text{ g/L}.$$
2. **Aerobic respiration check:** In a separate aerobic batch at biomass concentration $X = 3.50\text{ g/L}$ with specific oxygen uptake $q_{\text{O}_2} = 7.20\text{ mmol/(g}\cdot\text{h)}$, $\text{OUR} = 3.50 \times 7.20 = 25.2\text{ mmol/(L}\cdot\text{h)}$. Consuming $15.0\text{ g/L}$ glucose ($0.4996\text{ mol C/L}$) to produce $6.60\text{ g/L}$ biomass ($48.0\text{ wt\% C} \implies 0.2638\text{ mol C/L}$) and $0.220\text{ mol/L}$ $\text{CO}_2$ gives carbon recovery $(0.2638 + 0.220)/0.4996 = 96.8\%$ and $Y_{X/S} = 6.60/15.0 = 0.440\text{ g/g}$.

## 5. Model Assumptions and Scope Boundaries

Macroscopic stoichiometry assumes pseudo-steady intracellular metabolite pools and constant biomass elemental composition ($48\text{ wt\% C}$ here). These calculations are synthetic bioprocess exercises and do not authorize food-beverage production, pharmaceutical fermentation, clinical diagnostics, or physical biohazard handling.
