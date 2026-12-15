# Biogeochemical Cycles, Nitrogen Fixation Energetics, and Microbial Community Diversity

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Redox-Stratified Biogeochemical Cycling (C, N, S, Fe)

Microbial guilds drive global elemental cycling along thermodynamic redox gradients. In stratified aquatic sediments or microbial mats, organisms deplete terminal electron acceptors strictly in order of decreasing reduction potential ($\Delta G'^\circ$ magnitude): aerobic respiration ($\text{O}_2/\text{H}_2\text{O}$), denitrification ($\text{NO}_3^-/\text{N}_2$), manganese/iron reduction ($\text{Mn}^{4+}/\text{Fe}^{3+}$), sulfate reduction ($\text{SO}_4^{2-}/\text{HS}^-$), and methanogenesis ($\text{CO}_2/\text{CH}_4$).

In the **nitrogen cycle**, four distinct microbial transformations govern bioavailable nitrogen:
1. **Nitrogen fixation (diazotrophy):** Anaerobic or oxygen-protected nitrogenase reduces atmospheric $\text{N}_2$ ($N\equiv N$ bond $945\text{ kJ/mol}$) to ammonia with obligate $\text{H}_2$ co-evolution and high ATP hydrolysis cost:
   $$\text{N}_2 + 8\,\text{H}^+ + 8\,e^- + 16\,\text{ATP} \longrightarrow 2\,\text{NH}_3 + \text{H}_2 + 16\,\text{ADP} + 16\,\text{P}_i.$$
   Thus fixing $1\text{ mol N}_2$ consumes $16\text{ mol ATP}$ ($8\text{ mol ATP}$ per $\text{mol NH}_3$ formed).
2. **Nitrification:** Aerobic chemolithoautotrophic ammonia-oxidizing bacteria/archaea convert $\text{NH}_4^+ \to \text{NO}_2^-$ and nitrite-oxidizing bacteria convert $\text{NO}_2^- \to \text{NO}_3^-$ (or comammox *Nitrospira* performs both steps).
3. **Denitrification:** Facultative anaerobes reduce $\text{NO}_3^- \to \text{NO}_2^- \to \text{NO} \to \text{N}_2\text{O} \to \text{N}_2$ when $\text{O}_2$ is depleted.
4. **Anammox:** Planctomycetes oxidize $\text{NH}_4^+$ anaerobically using $\text{NO}_2^-$ directly to $\text{N}_2$ ($\text{NH}_4^+ + \text{NO}_2^- \to \text{N}_2 + 2\,\text{H}_2\text{O}$) via a hydrazine intermediate inside anammoxosome ladderane membranes.

## 2. Quantitative Community Diversity Metrics (Shannon $H'$ and Pielou $J'$)

Amplicon sequencing (16S rRNA) and shotgun metagenomics summarize taxonomic community structure using relative abundances $p_i = n_i / N_{\text{reads}}$ across $S$ detected operational taxonomic units (OTUs/ASVs) with $\sum_{i=1}^S p_i = 1$. The **Shannon diversity index** $H'$ and **Pielou evenness** $J'$ quantify richness and abundance balance:

$$H' = -\sum_{i=1}^{S} p_i\,\ln(p_i), \qquad J' = \frac{H'}{\ln S} \in [0, 1].$$

Maximum diversity $H'_{\max} = \ln S$ occurs when all $S$ taxa have equal relative abundance ($p_i = 1/S$, $J' = 1$). Notice that PCR primer bias, variable 16S gene copy number per genome, and DNA extraction efficiency mean relative read counts reflect compositional proportions rather than absolute cell counts without spike-in calibration.

## 3. Worked Example: Nitrogen Fixation Stoichiometry and Diversity Profile

Consider a synthetic rhizosphere diazotroph fixing $0.300\text{ mol N}_2$ alongside a $4$-taxon synthetic amplicon community with proportions $p = [0.60, 0.20, 0.15, 0.05]$:

1. **Nitrogenase ATP and electron demand:**
   $$\text{ATP required} = 16 \times 0.300 = 4.80\text{ mol ATP}, \qquad \text{NH}_3\text{ produced} = 2 \times 0.300 = 0.600\text{ mol NH}_3.$$
2. **Shannon $H'$ and Pielou $J'$:**
   $$H' = -(0.60\ln 0.60 + 0.20\ln 0.20 + 0.15\ln 0.15 + 0.05\ln 0.05) = 0.3065 + 0.3219 + 0.2846 + 0.1498 = 1.0628,$$
   $$J' = \frac{1.0628}{\ln 4} = \frac{1.0628}{1.3863} = 0.7666.$$

## 4. Model Assumptions and Scope Boundaries

Thermodynamic electron-tower sequences neglect kinetic enzyme inhibition, mineral surface adsorption, and microscale spatial heterogeneity; amplicon diversity indices assume unbiased sampling and constant rRNA operon copy numbers. All examples are synthetic conceptual calculations with no environmental-release engineering, agricultural regulatory claims, or clinical microbiome interventions.
