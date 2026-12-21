# Biogeochemical Cycles, Nitrogen Fixation Energetics, and Microbial Community Diversity

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Redox-Stratified Biogeochemical Cycling (C, N, S, Fe)

Microbial communities couple elemental cycles of carbon, nitrogen, sulfur, iron, and manganese along thermodynamic redox gradients. In stratified aquatic sediments, groundwater plumes, or photosynthetic microbial mats, respiratory guilds deplete available terminal electron acceptors sequentially from highest to lowest standard reduction potential ($\Delta G'^\circ$ magnitude per mole of electrons): aerobic respiration ($\text{O}_2/\text{H}_2\text{O}$), denitrification ($\text{NO}_3^-/\text{N}_2$), manganese and iron oxide reduction ($\text{Mn}^{4+}/\text{Mn}^{2+}$, $\text{Fe}^{3+}/\text{Fe}^{2+}$), dissimilatory sulfate reduction ($\text{SO}_4^{2-}/\text{HS}^-$), and finally methanogenesis ($\text{CO}_2/\text{CH}_4$). Because each higher-potential acceptor supports larger $|\Delta G'|$ and higher growth yield on shared organic donors or $\text{H}_2$, higher-tower guilds outcompete lower-tower guilds (lowering $\text{H}_2$ below the lower guild's thermodynamic threshold) until their preferred acceptor exhausts.

In the **nitrogen cycle**, four specialized enzymatic transformations control the flux between inert atmospheric dinitrogen ($\text{N}_2$) and bioavailable inorganic species:

1. **Biological nitrogen fixation (diazotrophy):** Oxygen-sensitive nitrogenase reduces atmospheric $\text{N}_2$ (breaking the exceptionally stable $945\text{ kJ/mol}$ $\text{N}\equiv\text{N}$ triple bond) to ammonia with obligate $\text{H}_2$ co-evolution and steep ATP expenditure:
   $$\text{N}_2 + 8\,\text{H}^+ + 8\,e^- + 16\,\text{ATP} \longrightarrow 2\,\text{NH}_3 + \text{H}_2 + 16\,\text{ADP} + 16\,\text{P}_i.$$
   Fixing $1\text{ mol N}_2$ thus consumes at least $16\text{ mol ATP}$ ($8\text{ mol ATP}$ per $\text{mol NH}_3$ formed) plus $8$ low-potential electrons supplied by ferredoxin/flavodoxin—and note that $25\%$ of both electrons ($2$ of $8$) and ATP ($4$ of $16$) go mechanistically into obligate $\text{H}_2$ evolution required to prime the $\text{FeMo}$ cofactor for $\text{N}_2$ binding.
2. **Nitrification:** Aerobic chemolithoautotrophic ammonia-oxidizing bacteria and archaea oxidize $\text{NH}_4^+ + \frac{3}{2}\text{O}_2 \to \text{NO}_2^- + \text{H}_2\text{O} + 2\,\text{H}^+$, followed by nitrite-oxidizing bacteria performing $\text{NO}_2^- + \frac{1}{2}\text{O}_2 \to \text{NO}_3^-$ (or complete ammonia-oxidizing comammox *Nitrospira* executing both steps internally), requiring $2.0\text{ mol O}_2$ per $\text{mol NH}_4^+$ oxidized.
3. **Denitrification:** Facultative anaerobes sequentially respire $\text{NO}_3^- \to \text{NO}_2^- \to \text{NO} \to \text{N}_2\text{O} \to \text{N}_2$ under anoxic conditions, returning fixed nitrogen to the atmosphere while oxidizing organic carbon (or inorganic donors such as $\text{H}_2\text{S}$).
4. **Anammox (anaerobic ammonium oxidation):** Planctomycetes couple ammonium oxidation directly to nitrite reduction inside specialized ladderane-lipid anammoxosome compartments via a toxic hydrazine ($\text{N}_2\text{H}_4$) intermediate:
   $$\text{NH}_4^+ + \text{NO}_2^- \longrightarrow \text{N}_2 + 2\,\text{H}_2\text{O} \qquad (\Delta G'^\circ \approx -358\text{ kJ/mol}).$$
   In engineered partial-nitritation/anammox nitrogen removal, only half of the $\text{NH}_4^+$ needs partial aerobic oxidation to $\text{NO}_2^-$ ($0.75\text{ mol O}_2$ per $\text{mol NH}_4^+$ total), cutting aeration energy demand by more than $60\%$ compared to full nitrification–denitrification and eliminating external organic carbon dosing.

## 2. First-Principles Derivation: Syntrophic $\Delta G'$ Thermodynamic Windows and Hill Diversity Theory

### 2.1 Syntrophic Hydrogen Partial-Pressure Ceiling ($p_{\text{H}_2,\max}$) and Window

In anoxic sediments and anaerobic digesters, fermentative **syntrophs** oxidize volatile fatty acids (such as propionate or butyrate) to acetate, $\text{CO}_2$, and $\text{H}_2$. Under biochemical standard conditions ($1\text{ bar H}_2$), these oxidations are strongly endergonic—for example, syntrophic propionate oxidation ($\text{CH}_3\text{CH}_2\text{COO}^- + 3\,\text{H}_2\text{O} \to \text{CH}_3\text{COO}^- + \text{HCO}_3^- + \text{H}^+ + 3\,\text{H}_2$) has $\Delta G'^\circ \approx +76.1\text{ kJ/mol} > 0$, making pure-culture growth thermodynamically impossible!

Consider a general syntrophic reaction releasing $\nu$ moles of $\text{H}_2$ gas per mole of substrate oxidized, with solute activity quotient $Q_{\text{sol}}$ and standard gas pressure $p^\circ = 1.00\text{ bar}$:

$$\Delta G' = \Delta G'^\circ + R\,T\,\ln Q_{\text{sol}} + \nu\,R\,T\,\ln\!\left(\frac{p_{\text{H}_2}}{p^\circ}\right).$$

For the syntroph to grow, $\Delta G'$ must drop below a negative threshold $\Delta G'_{\min} \le 0$ (where $\Delta G'_{\min} = 0$ marks absolute thermodynamic equilibrium and $\Delta G'_{\min} \approx -15\text{ to }-20\text{ kJ/mol}$ marks the minimum biological energy quantum to conserve one translocated ion). Isolating $\ln(p_{\text{H}_2}/p^\circ)$ yields the exact **upper $\text{H}_2$ partial-pressure ceiling** above which the syntroph stalls:

$$\ln\!\left(\frac{p_{\text{H}_2,\max}}{p^\circ}\right) = \frac{\Delta G'_{\min} - \Delta G'^\circ - R\,T\,\ln Q_{\text{sol}}}{\nu\,R\,T} \quad \Longrightarrow \quad p_{\text{H}_2,\max} = p^\circ\,\exp\!\left(\frac{\Delta G'_{\min} - \Delta G'^\circ - R\,T\,\ln Q_{\text{sol}}}{\nu\,R\,T}\right).$$

Meanwhile, the syntroph's partner—a hydrogenotrophic methanogen ($4\,\text{H}_2 + \text{HCO}_3^- + \text{H}^+ \to \text{CH}_4 + 3\,\text{H}_2\text{O}$, $\Delta G'^\circ \approx -135.6\text{ kJ/mol}$)—consumes $\text{H}_2$ as a *reactant*, so its $\Delta G'$ rises toward zero if $p_{\text{H}_2}$ falls too low, imposing a strict **lower floor** $p_{\text{H}_2,\min}$. Together, both guilds can coexist and grow only inside a razor-thin interspecies hydrogen transfer window $p_{\text{H}_2,\min} < p_{\text{H}_2} < p_{\text{H}_2,\max}$, typically spanning just $1\text{–}10\text{ Pa}$ ($10^{-5}\text{–}10^{-4}\text{ bar}$)! Close physical aggregation in granules or flocs minimizes the Fickian interspecies $\text{H}_2$ diffusion distance $d$ so the local $\text{H}_2$ gradient stays inside this narrow thermodynamic corridor.

### 2.2 Unified Hill Numbers ($^q D$), Shannon Entropy ($H'$), and Pielou Evenness ($J'$)

Amplicon sequencing (16S/18S rRNA) and shotgun metagenomics summarize microbial communities by relative abundances $p_i = n_i / N_{\text{reads}}$ across $S$ observed taxa (ASVs/OTUs) satisfying $\sum_{i = 1}^S p_i = 1$. The **Shannon diversity index** $H'$ and **Pielou evenness** $J'$ quantify entropy and balance:

$$H' = -\sum_{i = 1}^{S} p_i\,\ln(p_i), \qquad J' = \frac{H'}{\ln S} \in [0, 1].$$

Maximum entropy $H'_{\max} = \ln S$ occurs when every taxon is equally abundant ($p_i = 1/S$, $J' = 1$). However, raw entropy $H'$ is non-intuitive when comparing communities because combining two completely distinct, equally diverse communities of $S$ species each adds only $+\ln 2 = +0.693$ to $H'$ rather than doubling it. Hill unified richness, Shannon entropy, and Simpson dominance into **effective species numbers** ($^q D$, order $q \ge 0$):

$${}^q D = \left(\sum_{i = 1}^{S} p_i^q\right)^{\!\frac{1}{1 - q}}.$$

Evaluating three canonical orders connects all standard ecological indices:
1. **Order $q = 0$ (Richness):** ${}^0 D = \sum_{i = 1}^S p_i^0 = S$, weighting rare and dominant taxa equally.
2. **Order $q \to 1$ (Exponential Shannon):** Write $\ln({}^q D) = \frac{\ln\left(\sum p_i^q\right)}{1 - q}$ and apply L'Hôpital's rule as $q \to 1$ (using $\frac{d}{dq} p_i^q = p_i^q \ln p_i$ and $\sum p_i = 1$):
   $$\lim_{q \to 1} \ln({}^q D) = \lim_{q \to 1} \frac{\sum_{i = 1}^S p_i^q \ln p_i}{-1 \cdot \sum_{i = 1}^S p_i^q} = -\sum_{i = 1}^S p_i\,\ln p_i = H' \quad \Longrightarrow \quad {}^1 D = e^{H'}.$$
   Thus ${}^1 D = e^{H'}$ equals the exact number of equally abundant taxa that would yield the identical Shannon entropy, and cleanly satisfies the **doubling property**: pooling two disjoint communities with equal ${}^1 D$ yields $2 \cdot {}^1 D$!
3. **Order $q = 2$ (Inverse Simpson):** ${}^2 D = \frac{1}{\sum_{i = 1}^S p_i^2}$, weighting abundant dominant taxa most heavily. For any uneven community, Jensen's inequality guarantees ${}^0 D > {}^1 D > {}^2 D$, with equality across all orders if and only if $J' = 1$.

## 3. Quantitative Scaling and Regime Comparison

The table compares biogeochemical sediment redox zones alongside microbial diversity order scalings:

| Redox Zone or Diversity Metric | Acceptor Couple or Order | Standard $E'^\circ$ ($\text{V}$) or Formula | Typical Free-Energy Yield / Weighting | Dominant Microbial Guild / Property |
| --- | --- | --- | --- | --- |
| Oxic surface sediment | $\text{O}_2 / \text{H}_2\text{O}$ | $+0.816\text{ V}$ | Largest $|\Delta G'^\circ|$ ($\sim 110\text{ kJ/mol } e^-$) | Aerobic heterotrophs, nitrifiers |
| Suboxic nitrate zone | $\text{NO}_3^- / \text{N}_2$ | $+0.749\text{ V}$ | High ($\sim 103\text{ kJ/mol } e^-$) | Facultative denitrifiers, anammox |
| Ferric iron reduction zone | $\text{Fe(OH)}_3 / \text{Fe}^{2+}$ | $\approx 0.0\text{ to }+0.2\text{ V}$ | Intermediate (mineral-crystalline dependent) | Dissimilatory iron reducers (*Geobacter*, *Shewanella*) |
| Sulfate reduction zone | $\text{SO}_4^{2-} / \text{HS}^-$ | $-0.217\text{ V}$ | Modest ($\sim 19\text{ kJ/mol } e^-$ on $\text{H}_2$) | Sulfate-reducing bacteria; marine sediments |
| Methanogenic zone | $\text{CO}_2 / \text{CH}_4$ | $-0.244\text{ V}$ | Smallest ($\sim 17\text{ kJ/mol } e^-$ on $\text{H}_2$) | Syntrophs + methanogenic archaea ($p_{\text{H}_2} \sim 1\text{–}10\text{ Pa}$) |
| Hill richness / Shannon / Simpson | ${}^0 D$, ${}^1 D = e^{H'}$, ${}^2 D$ | $S$, $e^{-\sum p_i\ln p_i}$, $1/\sum p_i^2$ | Rare $\to$ balanced $\to$ dominant sensitivity | ${}^0 D \ge {}^1 D \ge {}^2 D$; linear doubling behavior |

## 4. Worked Example: Nitrogenase Stoichiometry, Syntrophic $\text{H}_2$ Ceiling, and Community Diversity

Consider a synthetic rhizosphere diazotroph fixing $0.300\text{ mol N}_2$, paired with a $4$-taxon synthetic 16S community with proportions $p = [0.60, 0.20, 0.15, 0.05]$:

1. **Nitrogenase ATP and ammonia stoichiometry:**
   $$\text{ATP required} = 16 \times 0.300 = 4.80\text{ mol ATP}, \qquad \text{NH}_3\text{ produced} = 2 \times 0.300 = 0.600\text{ mol NH}_3.$$
2. **Syntrophic $\text{H}_2$ equilibrium ceiling check:** For a synthetic oxidation releasing $\nu = 2\text{ mol H}_2$ with $\Delta G'^\circ = +45.66\text{ kJ/mol}$ at $298.15\text{ K}$ and $Q_{\text{sol}} = 1.00$, setting $\Delta G' = 0$ gives:
   $$p_{\text{H}_2,\max} = 1.00\text{ bar} \times \exp\!\left(\frac{-45.66}{2 \times 8.31446 \times 10^{-3} \times 298.15}\right) = e^{-9.2095} = 1.001 \times 10^{-4}\text{ bar} = 10.0\text{ Pa}.$$
3. **Shannon $H'$, Pielou $J'$, and Hill numbers:** Computing each $-p_i \ln p_i$ term to five decimals avoids intermediate rounding drift:
   $$H' = -(0.60\ln 0.60 + 0.20\ln 0.20 + 0.15\ln 0.15 + 0.05\ln 0.05) = 0.30650 + 0.32189 + 0.28457 + 0.14979 = 1.06274 \approx 1.0627,$$
   $$J' = \frac{1.06274}{\ln 4} = \frac{1.06274}{1.38629} = 0.7666, \qquad {}^1 D = e^{1.06274} = 2.894\text{ effective taxa}, \qquad {}^2 D = \frac{1}{0.60^2 + 0.20^2 + 0.15^2 + 0.05^2} = \frac{1}{0.425} = 2.353.$$
   Note that summing 4-decimal rounded terms gives $1.0628$, whereas full-precision evaluation yields $1.0627$, while $J'$ remains $0.7666$ under both.

## 5. Model Breakdown and Experimental Confounders

Redox-tower stratification and sequencing-based diversity indices break down under five pervasive environmental and measurement confounders:

- **Microscale anoxic microsites and kinetic overlap:** Porous sediment particles and marine snow aggregates can develop anoxic interiors even in well-oxygenated bulk water (just as biofilm $L_{\text{crit}}$ predicts), allowing denitrification, sulfate reduction, and methanogenesis to co-occur within millimeters of oxic niches.
- **Oxygen inactivation of nitrogenase and protective energy overhead:** Because $\text{O}_2$ irreversibly destroys the $\text{FeMo}$ cofactor, aerobic diazotrophs must invest substantial extra respiratory carbon (respiratory protection), differentiate thick-walled heterocysts (cyanobacteria), or restrict $\text{N}_2$ fixation to nocturnal dark periods—pushing real cellular ATP demand well above the stoichiometric $16\text{ ATP}/\text{N}_2$ baseline.
- **16S rRNA gene copy-number and extraction bias:** Bacterial genomes carry anywhere from $1$ to $15$ copies of the 16S rRNA operon, and thick Gram-positive or archaeal cell walls resist enzymatic/bead-beating lysis unequally; raw amplicon read proportions $p_i$ therefore over-represent high-copy, easily lysed taxa relative to true cell abundances.
- **Compositional closure (Aitchison simplex artifact):** Because sequencing produces fixed total read budgets constrained to $\sum p_i = 1$, a $10$-fold absolute bloom of one dominant taxon mathematically forces every other taxon's *relative* proportion $p_j$ downward even if their absolute cell counts per gram of soil never changed! Quantifying true population shifts requires internal spike-in standards or paired total-cell counts.
- **Sequencing depth sensitivity of richness ($^0 D$):** Observed richness $S$ grows monotonically with read depth due to rare biosphere detection and PCR/sequencing chimeras, biasing both $S$ and $J' = H' / \ln S$ unless samples are rarefied or estimated with asymptotic coverage-based estimators (such as Chao1 or Hill interpolation/extrapolation).

## 6. Scope Boundaries

All redox stratification zones, nitrogenase ATP demands, syntrophic $\text{H}_2$ thresholds, and amplicon diversity profiles above are strictly synthetic instructional calculations. Environmental microbial release engineering, agricultural biofertilizer registration, clinical microbiome diagnostics or therapeutics, and wet-lab anaerobic pathogen isolation are strictly excluded from this course.
