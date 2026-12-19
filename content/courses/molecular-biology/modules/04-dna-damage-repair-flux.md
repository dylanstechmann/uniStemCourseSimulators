# DNA Damage Kinetics, Excision Repair, Proofreading, and DSB Pathway Flux

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Spontaneous Chemical Decay and Lesion Accumulation Kinetics

DNA is chemically unstable in warm aqueous solution. Two major spontaneous hydrolytic lesions occur continuously even without exogenous mutagens:
- **Depurination:** Hydrolysis of the $N$-glycosidic bond releases guanine or adenine, creating an abasic (AP) site.
- **Cytosine deamination:** Hydrolytic loss of the exocyclic amino group converts cytosine into uracil ($\text{C} \to \text{U}$), which base-pairs with adenine during replication unless repaired, fixing a $\text{C:G} \to \text{T:A}$ transition.

If spontaneous lesion formation occurs at first-order per-base rate $k_{\text{dam}}\ (\text{s}^{-1})$ across $N_{\text{target}}$ susceptible bases and repair clears lesions at first-order rate $k_{\text{rep}}\ (\text{s}^{-1})$, the steady-state lesion count $L_{\text{ss}}$ satisfies:

$$\frac{dL}{dt} = k_{\text{dam}} N_{\text{target}} - k_{\text{rep}} L \implies L_{\text{ss}} = \frac{k_{\text{dam}} N_{\text{target}}}{k_{\text{rep}}}.$$

Because $k_{\text{rep}} \gg k_{\text{dam}}$ in intact cells, steady-state lesion load stays tiny despite thousands of daily lesions per diploid genome; however, inhibiting $k_{\text{rep}}$ raises $L_{\text{ss}}$ proportionally.

## 2. Excision Repair Pathways: BER, NER, and MMR Discrimination

Different lesion geometries engage distinct excision mechanisms:
1. **Base Excision Repair (BER):** Handles small, non-helix-distorting base modifications (uracil, 8-oxoG, alkylated bases). Lesion-specific DNA glycosylases flip out damaged bases, AP endonuclease incises the backbone, and Pol $\beta$ / ligase seals the short patch ($1\text{–}10\text{ nt}$).
2. **Nucleotide Excision Repair (NER):** Recognizes bulky, helix-distorting lesions (pyrimidine dimers, bulky adducts) that destabilize local base pairing. A dual-incision complex excises a $\sim 24\text{–}32\text{ nt}$ single-stranded oligonucleotide patch across the lesion.
3. **Mismatch Repair (MMR):** Corrects replication insertion/slippage errors ($\text{G:T}$ mismatches, small insertion–deletion loops) immediately post-replication. Crucially, MMR must identify the **newly synthesized daughter strand** rather than the parental template—using hemimethylated GATC sites (MutH in *E. coli*) or pre-existing single-strand nicks / Okazaki $5'$ ends (eukaryotes). Without strand discrimination, MMR repairs the wrong strand $50\%$ of the time, converting transient errors into permanent mutations.

## 3. Kinetic Proofreading vs. Thermodynamic Discrimination

Why is replication error $\sim 10^{-5}$ to $10^{-7}$ when the thermodynamic free-energy difference $\Delta\Delta G^\circ$ between a correct $\text{A:T}$ pair and a mismatched $\text{G:T}$ pair is only $\sim 2\text{–}3\text{ kcal/mol}$ ($3.3\text{–}5.0\,k_B T$)?

At thermodynamic equilibrium, the Boltzmann error ratio cannot drop below:

$$f_{\text{eq}} = \exp\!\left(-\frac{\Delta\Delta G^\circ}{RT}\right).$$

For $\Delta\Delta G^\circ = 3.0\text{ kcal/mol}$ at $310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$), $f_{\text{eq}} = \exp(-4.87) = 7.7 \times 10^{-3}$—nearly $1000\times$ worse than polymerase accuracy!

**Hopfield–Ninio kinetic proofreading** breaks the equilibrium limit by coupling an **irreversible energy-consuming step** (dNTP cleavage releasing $\text{PP}_i$, or conformational clamping followed by $3'\to 5'$ exonuclease excision) so the wrong substrate faces the discrimination barrier $\Delta\Delta G^\circ$ **twice** in series:

$$f_{\text{proof}} \approx f_{\text{eq}}^2 = \exp\!\left(-\frac{2\,\Delta\Delta G^\circ}{RT}\right),$$

at the energetic cost of discarding some fraction of correct nucleotides during proofreading cycles.

## 4. Double-Strand Break Repair: NHEJ vs. HR Flux Partitioning

Double-strand breaks (DSBs) threaten chromosome integrity and are repaired primarily by two competing pathways:
- **Non-Homologous End Joining (NHEJ):** Ku70/Ku80 binds exposed DNA ends throughout the cell cycle, recruiting DNA-PKcs and Ligase IV to re-ligate ends directly, often introducing small indels.
- **Homologous Recombination (HR):** MRN and CtIP/Exo1 resect $5'$ ends to expose $3'$ ssDNA overhangs coated by RPA and RAD51, invading an intact sister chromatid template—restricted predominantly to S and G2 phases when CDK1 activates end resection.

In a kinetic competition model where DSB ends undergo NHEJ commitment at effective rate $k_{\text{NHEJ}}$ and $5'$-end resection (HR commitment) at rate $k_{\text{HR}}$, total clearance rate is $k_{\text{tot}} = k_{\text{NHEJ}} + k_{\text{HR}}$, mean break persistence time is $\tau_{\text{DSB}} = 1 / k_{\text{tot}}$, and the **HR branching fraction** is:

$$f_{\text{HR}} = \frac{k_{\text{HR}}}{k_{\text{NHEJ}} + k_{\text{HR}}}, \qquad f_{\text{NHEJ}} = 1 - f_{\text{HR}}.$$

Notice that disabling Ku70 ($k_{\text{NHEJ}} \downarrow$) both increases $f_{\text{HR}}$ and prolongs $\tau_{\text{DSB}}$, whereas in G1 ($k_{\text{HR}} \approx 0$), $f_{\text{NHEJ}} \to 1$.

## 5. Worked Example: Steady-State Lesions, Proofreading, and DSB Branching

Suppose a synthetic genome model `SynthRepair-4A` has $N_{\text{C}} = 1.20 \times 10^9$ cytosines undergoing spontaneous deamination at $k_{\text{dam}} = 2.00 \times 10^{-12}\text{ s}^{-1}$ per cytosine, cleared by uracil-DNA glycosylase BER at $k_{\text{rep}} = 4.00 \times 10^{-3}\text{ s}^{-1}$.

1. **Daily lesion formation rate:**
   $$R_{\text{dam}} = (2.00 \times 10^{-12}\text{ s}^{-1})(1.20 \times 10^9)(86400\text{ s/day}) = 207.4\text{ deaminations/day}.$$
2. **Steady-state unrepaired uracils:**
   $$L_{\text{ss}} = \frac{(2.00 \times 10^{-12})(1.20 \times 10^9)}{4.00 \times 10^{-3}} = \frac{2.40 \times 10^{-3}}{4.00 \times 10^{-3}} = 0.600\text{ lesions/cell}.$$
3. **Proofreading discrimination:** If a base pair mismatch has $\Delta\Delta G^\circ = 3.70\text{ kcal/mol}$ at $RT = 0.616\text{ kcal/mol}$, the single-step Boltzmann limit is $f_{\text{eq}} = \exp(-3.70 / 0.616) = 2.46 \times 10^{-3}$, whereas ideal two-step proofreading lowers the floor to $f_{\text{eq}}^2 = 6.07 \times 10^{-6}$.
4. **DSB flux partitioning:** In S phase with $k_{\text{NHEJ}} = 0.45\text{ h}^{-1}$ and $k_{\text{HR}} = 0.30\text{ h}^{-1}$, total repair rate is $0.75\text{ h}^{-1}$ ($\tau_{\text{DSB}} = 1.333\text{ h}$) and HR branching fraction is $f_{\text{HR}} = 0.30 / 0.75 = 0.400$ ($40.0\%$).

## 6. Model Assumptions and Non-Operational Boundaries

First-order repair models assume non-saturating repair enzymes (valid only when lesions are sparse relative to enzyme copy number) and neglect chromatin compaction barriers to resection or microhomology-mediated end joining (MMEJ). All rates and lesion counts are synthetic mathematical models; no clinical radiation dosimetry, carcinogen risk thresholds, or DNA-repair inhibitor dosing regimens are included.
