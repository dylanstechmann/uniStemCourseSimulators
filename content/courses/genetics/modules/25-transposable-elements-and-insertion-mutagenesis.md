# Transposable elements and insertion mutagenesis

Some DNA moves. Insertion sequences and their composite transposons hop between genomic sites, disrupt genes when they land, and mark their own exits when they leave. This original reading adds transposition mechanics, insertion mutagenesis and revertant analysis to the existing microbial-exchange and mapping material. Every element, operon, frequency and count here is an invented teaching parameter, not a real mobile element, a wet-lab protocol or a measured strain.

## An insertion sequence is a small mobile cassette

Stipulate a compact insertion sequence ($\mathrm{IS}$): a transposase coding region bracketed at both ends by inverted repeats ($\mathrm{IR}$), the DNA sites recognized by the element's own transposase. The structural bookkeeping used here counts $N_{\text{IR}}(\mathrm{IS}) = 2$ inverted-repeat pairs per element (one pair at each end). Two $\mathrm{IS}$ cassettes flanking a selectable marker gene form a composite transposon, carrying $2$ $\mathrm{IS}$ copies (and $4$ inverted-repeat pairs in total) that move as one unit and drag the internal marker along. The marker is incidental to the transposition mechanics; it simply makes movement easy to count on a selective plate. The lesson's counts are stipulated structural invariants, not observed measurements: two inverted-repeat pairs per insertion sequence, and two insertion-sequence copies in the composite.

## Two mechanisms, two copy-number signatures

Transposition leaves a diagnostic copy-number signature across $k$ independent events starting from initial genomic copy number $C_0$:

$$
C_k = \begin{cases}
C_0, & \text{cut-and-paste (conservative) transposition}, \\
C_0 + k, & \text{replicative transposition}.
\end{cases}
$$

A **cut-and-paste** element excises from its donor site and reinserts elsewhere: the element's copy number stays constant ($C_1 = C_0$), and the donor site is left to be repaired. A **replicative** element instead copies itself into a new site while the original stays behind, often through a briefly joined cointegrate intermediate: the copy number increases by one per event ($C_1 = C_0 + 1$). Starting from $C_0 = 1$ genomic copy, one replicative event leaves $C_1 = 2$ copies, whereas one cut-and-paste event leaves $C_1 = 1$ copy. A hybridization-style band count of element copies therefore distinguishes the two mechanisms without observing an event directly. The same logic that separated recombination from mutation in earlier microbial lessons applies here: choose the model that the band count can test, and state what the count cannot decide.

## Insertion mutagenesis and polarity

An element landing inside a coding region disrupts that gene's function, but in a polycistronic operon the disruption can propagate downstream. Stipulate a three-gene operon ($\text{gene }1 \to \text{gene }2 \to \text{gene }3$) transcribed as one mRNA, and an element carrying a transcription terminator that inserts into gene $2$. Relative to wild-type transcript levels ($E_i^{\text{WT}}$), expression across the three genes becomes:

$$
\frac{E_1}{E_1^{\text{WT}}} = 1.00 \; (100\%), \qquad \frac{E_2}{E_2^{\text{WT}}} = 0 \text{ (direct coding disruption)}, \qquad \frac{E_3}{E_3^{\text{WT}}} = 0.020 \; (2.0\%).
$$

Upstream gene $1$ expression stays at $100\%$, while downstream gene $3$ collapses to $2.0\%$ of wild type. The insertion is **polar**: it never touches gene $3$'s sequence, yet gene $3$'s product disappears because transcription terminates prematurely inside gene $2$. Classifying an insertion series therefore requires two distinct observations—which gene's coding sequence is directly disrupted, and what happens to every downstream transcript—and mistaking a polar effect for a direct hit is a real mapping error. A complementing plasmid supplying gene $3$ that rescues a gene-$3$ phenotype does not by itself tell you whether the insertion landed in gene $3$ or polarly upstream in gene $2$.

## Counting insertion mutants

Suppose a culture of $N_{\text{cells}}$ cells undergoes transposition at frequency $f_{\text{trans}}$ events per cell, distributed uniformly across $G$ equally sized target genes. The expected total mutant count $\Lambda$, per-gene mean $\lambda_g$, and Poisson probability that any given gene receives zero insertions ($K_g = 0$) are:

$$
\Lambda = N_{\text{cells}}\,f_{\text{trans}}, \qquad \lambda_g = \frac{\Lambda}{G}, \qquad P(K_g = 0) = e^{-\lambda_g}.
$$

Stipulating $N_{\text{cells}} = 10^9$ cells, $f_{\text{trans}} = 2.0 \times 10^{-7}$ events per cell, and $G = 50$ target genes gives:

$$
\Lambda = 10^9 \times (2.0 \times 10^{-7}) = 200\text{ mutants}, \qquad \lambda_g = \frac{200}{50} = 4.0\text{ per gene}, \qquad P(K_g = 0) = e^{-4} \approx 0.0183 \;(1.83\%).
$$

Equivalently, the expected probability that a specific gene is hit at least once is $P(K_g \ge 1) = 1 - e^{-\lambda_g} \approx 98.17\%$, and achieving target per-gene hit probability $P_{\text{hit}}$ across $G$ equal genes requires $\Lambda = -G\ln(1 - P_{\text{hit}})$ expected insertions. The same Poisson zero-class arithmetic that drives the fluctuation test in the mutation lesson reappears here: expected counts per gene are small enough that seeing zero insertions in a gene is a statement about sampling coverage, not proof of the gene's immunity or essentiality. Coverage is a number, not an adjective.

## Reversion: excision or suppression

A revertant colony does not announce its mechanism. Compare the stipulated rates of two competing routes to phenotypic reversion:

- **Precise excision** removes the element cleanly and restores the wild-type DNA sequence, at stipulated rate $r_{\text{exc}} = 1 \times 10^{-9}$ ($1$ revertant per billion progeny).
- **Second-site suppression** leaves the insertion intact and compensates for the phenotype elsewhere, at stipulated rate $r_{\text{sup}} = 0.5 \times 10^{-6} = 500 \times 10^{-9}$ ($500$ revertants per billion progeny).

Their rate ratio quantifies the diagnostic imbalance:

$$
\frac{r_{\text{sup}}}{r_{\text{exc}}} = \frac{500 \times 10^{-9}}{1 \times 10^{-9}} = 500.
$$

Suppression is $500$ times more frequent than precise excision under these parameters, so the overwhelming majority ($500/501 \approx 99.8\%$) of phenotypically wild-type revertants still carry the inserted element. PCR, sequencing, or physical product evidence separates excision from suppression; phenotype alone cannot, and a revertant retaining the insertion is a suppressor until proved otherwise.

## Comparator and boundaries

The [MIT OCW 7.03 Genetics, Fall 2004 calendar](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/calendar/) schedules transposition as lecture 12, "Bacterial Genetics: Transposition"; it is a link-only scope comparator. Detailed transposition chemistry, broad phage life cycles, genome-targeting applications and cancer genetics remain deliberately deferred strands of this package. All constructs, frequencies and revertants here are original and AI-assisted; no source text, figure, problem or dataset is imported.

## Common mistakes

Do not call every insertion polar: polarity requires downstream transcription to be reduced, not just disruption of the landing gene. Do not infer mechanism from phenotype: a revertant may be second-site suppression ($r_{\text{sup}}$) rather than precise excision ($r_{\text{exc}}$). Do not read expected counts ($\Lambda = 200$) as guaranteed counts; Poisson sampling leaves $e^{-4} \approx 1.83\%$ of equally sized genes unhit on average. Do not treat a complementing plasmid as a map: rescue says the phenotype is rescuable, not which lesion caused it.

## Limits of this lesson

Every element, operon and frequency is synthetic. Nothing here predicts the behavior of any real transposon, authorizes genome manipulation, or constitutes biological validation. The package remains partial, unreviewed and formative-only.
