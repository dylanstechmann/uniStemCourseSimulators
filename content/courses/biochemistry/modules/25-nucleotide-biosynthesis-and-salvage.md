# Nucleotide biosynthesis, salvage and deoxyribonucleotides

Cells build nucleotides for $\mathrm{RNA}$, $\mathrm{DNA}$ and many activated cofactors. The ribose-phosphate backbone begins with ribose $5$-phosphate, which can be supplied by the pentose phosphate pathway. Purines and pyrimidines use different construction plans, but both connect carbon, nitrogen, folate chemistry and energy use.

## Learning objectives

By the end of this lesson, you should be able to:

1. Trace de novo purine and pyrimidine synthesis to their first major ribonucleotide products and explain control at branch points.
2. Explain how purine salvage, ribonucleotide reduction and thymidylate synthesis connect nucleotide pools with energy and one-carbon metabolism.
3. Calculate $\mathrm{PRPP}$ use across synthetic de novo purine synthesis and purine salvage, then separately account for $\mathrm{ATP}$ and $\mathrm{GTP}$ used at the $\mathrm{IMP}$ branch point.

## Shared activated ribose and purine assembly

Ribose $5$-phosphate ($\mathrm{R5P}$) is converted to phosphoribosyl pyrophosphate ($\mathrm{PRPP}$) by $\mathrm{PRPP}$ synthetase, transferring a pyrophosphoryl group from $\mathrm{ATP}$ to create an activated ribose donor:

$$
\begin{aligned}
\text{PRPP activation:} &\quad \mathrm{R5P} + \mathrm{ATP} \longrightarrow \mathrm{PRPP} + \mathrm{AMP} \quad (2\;\sim\mathrm{P}\text{ equivalents}), \\
\text{Committed purine step:} &\quad \mathrm{PRPP} + \mathrm{Glutamine} + \mathrm{H_2O} \longrightarrow 5\text{-Phosphoribosylamine} + \mathrm{Glutamate} + \mathrm{PP_i}.
\end{aligned}
$$

$\mathrm{PRPP}$ supports de novo purine synthesis, purine salvage and the attachment step in pyrimidine synthesis. Its supply therefore links the pentose phosphate pathway to nucleotide demand.

Purine biosynthesis builds the ring directly on PRPP. Glutamine donates nitrogen at the committed entry step catalyzed by glutamine-$\mathrm{PRPP}$ amidotransferase. A sequence of additions and rearrangements forms inosine monophosphate ($\mathrm{IMP}$), the first fully formed purine nucleotide in the pathway. Atoms in the purine ring are contributed by glycine, glutamine, aspartate, carbon dioxide and $N^{10}$-formyl-tetrahydrofolate. $\mathrm{IMP}$ then branches reciprocally to $\mathrm{AMP}$ or $\mathrm{GMP}$ using opposing energy currencies:

$$
\begin{aligned}
\text{IMP} \to \text{AMP branch:} &\quad \mathrm{IMP} + \mathrm{Aspartate} + \mathrm{GTP} \longrightarrow \mathrm{AMP} + \mathrm{Fumarate} + \mathrm{GDP} + \mathrm{P_i}, \\
\text{IMP} \to \text{GMP branch:} &\quad \mathrm{IMP} + \mathrm{NAD}^+ + \mathrm{Glutamine} + \mathrm{ATP} + 2\,\mathrm{H_2O} \longrightarrow \mathrm{GMP} + \mathrm{NADH} + \mathrm{H}^+ + \mathrm{Glutamate} + \mathrm{AMP} + \mathrm{PP_i}.
\end{aligned}
$$

$\mathrm{AMP}$ synthesis from $\mathrm{IMP}$ uses aspartate and $\mathrm{GTP}$; $\mathrm{GMP}$ synthesis uses glutamine and $\mathrm{ATP}$. This cross-use of $\mathrm{GTP}$ and $\mathrm{ATP}$ can help balance adenine and guanine nucleotide supply. $\mathrm{IMP}$, $\mathrm{AMP}$ and $\mathrm{GMP}$ also regulate early de novo steps by feedback. Real flux depends on substrate supply, enzyme regulation and cellular demand, not just one nucleotide concentration.

## Pyrimidine assembly follows a different order

Pyrimidine synthesis constructs the ring before attaching it to ribose. In mammalian cells, the multifunctional $\mathrm{CAD}$ enzyme begins with glutamine-derived nitrogen, bicarbonate-derived carbon and $\mathrm{ATP}$ to form carbamoyl phosphate and then carbamoyl aspartate, followed by dihydroorotate, mitochondrial dihydroorotate dehydrogenase ($\mathrm{DHODH}$), and late $\mathrm{PRPP}$ attachment:

$$
\begin{aligned}
\text{Ring assembly (CAD + DHODH):} &\quad \mathrm{Gln} + \mathrm{HCO}_3^- + 2\,\mathrm{ATP} + \mathrm{Asp} \longrightarrow \mathrm{Dihydroorotate} \xrightarrow{\text{mito DHODH}} \mathrm{Orotate}, \\
\text{PRPP attachment + decarboxylation:} &\quad \mathrm{Orotate} + \mathrm{PRPP} \longrightarrow \mathrm{OMP} + \mathrm{PP_i} \xrightarrow{-\mathrm{CO}_2} \mathrm{UMP}, \\
\text{CTP synthetase:} &\quad \mathrm{UTP} + \mathrm{Glutamine} + \mathrm{ATP} + \mathrm{H_2O} \longrightarrow \mathrm{CTP} + \mathrm{Glutamate} + \mathrm{ADP} + \mathrm{P_i}.
\end{aligned}
$$

$\mathrm{UMP}$ is phosphorylated to $\mathrm{UDP}$ and $\mathrm{UTP}$, and $\mathrm{CTP}$ synthetase converts $\mathrm{UTP}$ to $\mathrm{CTP}$ using glutamine and $\mathrm{ATP}$. $\mathrm{UTP}$ and related pyrimidine pools feed back on synthesis, while $\mathrm{PRPP}$ availability and growth demand also matter. Thus, purines assemble onto $\mathrm{PRPP}$, whereas pyrimidines attach an already-built ring to $\mathrm{PRPP}$ at the orotate step.

## Salvage recycles bases; reduction supplies DNA precursors

Salvage pathways recover bases or nucleosides released during $\mathrm{RNA}$ and $\mathrm{DNA}$ turnover: $\mathrm{APRT}$ attaches adenine to $\mathrm{PRPP}$ to form $\mathrm{AMP}$, and $\mathrm{HGPRT}$ attaches hypoxanthine to form $\mathrm{IMP}$ or guanine to form $\mathrm{GMP}$. Salvage avoids reconstructing the base ring, but it still consumes $1\;\mathrm{PRPP}$ per salvaged base, so it is not energetically free. Salvage and de novo synthesis feed shared nucleotide pools.

$$
\begin{aligned}
\text{Purine salvage (APRT / HGPRT):} &\quad \mathrm{Base}\;(\text{Ade / Hyp / Gua}) + \mathrm{PRPP} \longrightarrow \mathrm{NMP}\;(\text{AMP / IMP / GMP}) + \mathrm{PP_i}, \\
\text{Ribonucleotide reductase (RNR):} &\quad \mathrm{NDP} + \mathrm{NADPH} + \mathrm{H}^+ \xrightarrow{\text{Trx / Grx}} \mathrm{dNDP} + \mathrm{NADP}^+ + \mathrm{H_2O}, \\
\text{Thymidylate synthase + DHFR:} &\quad \mathrm{dUMP} + N^5,N^{10}\text{-CH}_2\text{-THF} \longrightarrow \mathrm{dTMP} + \mathrm{DHF}, \\
&\quad \mathrm{DHF} + \mathrm{NADPH} + \mathrm{H}^+ \xrightarrow{\mathrm{DHFR}} \mathrm{THF} + \mathrm{NADP}^+.
\end{aligned}
$$

Ribonucleotide reductase converts ribonucleoside diphosphates ($\mathrm{NDPs}$) to the matching deoxyribonucleoside diphosphates ($\mathrm{dNDPs}$). It uses reducing equivalents delivered through thioredoxin or glutaredoxin systems, which are regenerated using $\mathrm{NADPH}$. This is the central route from ribonucleotide pools toward the deoxyribonucleotides required for $\mathrm{DNA}$.

Thymidylate synthase provides a separate one-carbon connection: it converts $\mathrm{dUMP}$ to $\mathrm{dTMP}$ using 5,10-methylene-tetrahydrofolate as the one-carbon donor, producing dihydrofolate ($\mathrm{DHF}$). Dihydrofolate reductase ($\mathrm{DHFR}$) uses $\mathrm{NADPH}$ to regenerate tetrahydrofolate ($\mathrm{THF}$). Folate therefore supports both purine-ring construction and thymidylate formation through distinct reactions.

## Worked example

**Problem.** A synthetic pathway preparation sends $6\;\mathrm{mol\ IMP}$ through its two branch-point conversions: $4\;\mathrm{mol}$ becomes $\mathrm{AMP}$ and $2\;\mathrm{mol}$ becomes $\mathrm{GMP}$. How much $\mathrm{GTP}$ and $\mathrm{ATP}$ are consumed at those branch steps? Ignore upstream synthesis of $\mathrm{IMP}$, $\mathrm{PRPP}$ formation, and later phosphorylation.

**Reasoning & mixed-route accounting.** Each $\mathrm{mol\ IMP}$ directed to $\mathrm{AMP}$ uses $1\;\mathrm{mol\ GTP}$, and each $\mathrm{mol\ IMP}$ directed to $\mathrm{GMP}$ uses $1\;\mathrm{mol\ ATP}$ at the $\mathrm{XMP}$-to-$\mathrm{GMP}$ step:

$$
\begin{aligned}
\text{Case 1 (6 mol IMP} \to 4\;\mathrm{AMP} + 2\;\mathrm{GMP):} &\quad n_{\mathrm{GTP}} = 4\;\mathrm{mol\ GTP}, \qquad n_{\mathrm{ATP}} = 2\;\mathrm{mol\ ATP}, \\
\text{Case 2 (4 de novo + 3 salvage } \to \text{IMP):} &\quad n_{\mathrm{PRPP}} = 4 + 3 = 7\;\mathrm{mol\ PRPP}, \\
\text{Branching (2 IMP} \to \mathrm{AMP},\; 1\;\mathrm{IMP} \to \mathrm{GMP):} &\quad n_{\mathrm{GTP}} = 2\;\mathrm{mol\ GTP}, \qquad n_{\mathrm{ATP}} = 1\;\mathrm{mol\ ATP}.
\end{aligned}
$$

These are branch-conversion costs only, not the total energy cost of making nucleotides. In the mixed-route preparation ($4\;\mathrm{mol\ IMP}$ de novo plus $3\;\mathrm{mol}$ hypoxanthine salvaged to $\mathrm{IMP}$), $1\;\mathrm{mol\ PRPP}$ is used per $\mathrm{mol\ IMP}$ in each stated route, giving $4 + 3 = 7\;\mathrm{mol\ PRPP}$. Converting $2\;\mathrm{mol\ IMP}$ to $\mathrm{AMP}$ and $1\;\mathrm{mol}$ to $\mathrm{GMP}$ consumes $2\;\mathrm{mol\ GTP}$ and $1\;\mathrm{mol\ ATP}$. Keep the $\mathrm{PRPP}$, $\mathrm{GTP}$ and $\mathrm{ATP}$ ledgers separate; this count omits other pathway costs and does not predict cellular flux.

## Common mistakes

- Saying the purine ring is assembled before ribose attachment; purines are built directly on $\mathrm{PRPP}$.
- Saying the pyrimidine ring is assembled on $\mathrm{PRPP}$; orotate receives $\mathrm{PRPP}$ late in the pathway.
- Reversing the branch-point energy inputs: $\mathrm{IMP}$-to-$\mathrm{AMP}$ uses $\mathrm{GTP}$, while $\mathrm{IMP}$-to-$\mathrm{GMP}$ uses $\mathrm{ATP}$.
- Treating salvage as cost-free; salvage reuses a base but still consumes $\mathrm{PRPP}$.
- Confusing ribonucleotide reductase, which makes $\mathrm{dNDPs}$ from $\mathrm{NDPs}$, with thymidylate synthase, which makes $\mathrm{dTMP}$ from $\mathrm{dUMP}$.
- Treating a pathway branch $\mathrm{ATP}/\mathrm{GTP}$ count as the full energy cost of nucleotide synthesis.
- Omitting $\mathrm{PRPP}$ from purine salvage or combining $\mathrm{PRPP}$ demand with the separate $\mathrm{ATP}/\mathrm{GTP}$ branch ledger.

## Practice and references

The accompanying questions are open formative checks with unlimited retries; responses are not collected or graded. See the link-only [KEGG purine pathway](https://www.kegg.jp/pathway/hsa00230), [KEGG pyrimidine pathway](https://www.kegg.jp/pathway/map00240), and reviewed [Reactome purine](https://reactome.org/content/detail/R-HSA-73817), [pyrimidine](https://reactome.org/content/detail/R-HSA-500753), [purine-salvage](https://reactome.org/content/detail/R-HSA-74217), [ribonucleotide-reduction](https://reactome.org/content/detail/R-HSA-111751) and [thymidylate-synthesis](https://reactome.org/content/detail/R-HSA-73605) entries. No pathway diagram, source text or table is reproduced here.
