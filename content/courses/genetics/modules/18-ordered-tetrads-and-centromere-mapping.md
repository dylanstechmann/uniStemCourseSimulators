# Ordered tetrads and centromere distance: first- and second-division segregation

Unordered tetrads, as in the three-point mapping and tetrad reading, tell you which four spores came from one meiosis but not where each spore sat. Ordered tetrads keep the spores in the sequence set by the meiotic divisions, and that sequence carries information the unordered classes cannot. For a gene linked to its centromere, the arrangement of alleles shows whether the two alleles separated at the first meiotic division or whether a crossover between the gene and the centromere delayed their separation to the second division. This lesson derives a centromere-distance estimate from that pattern, shows how to bound it when no crossover is seen, and states where the estimate fails.

## Learning objectives

By the end of this lesson, you should be able to:

1. Describe how four-spore and eight-spore ordered asci record the products of one meiosis, and which spores are sister products.
2. Classify a centromere-linked gene's ordered asci as first-division or second-division segregation.
3. Convert a count of second-division asci into a recombination frequency and a centromere distance in centimorgans, predict expected counts from a known distance, and bound the distance when no second-division ascus is seen.
4. Explain why the single-exchange estimate underestimates the distance of loci far from the centromere.

## Ordered asci and the meiotic products

An ascus is the sac that holds the products of one meiosis in ascomycete fungi. In budding yeast the four spores lie in no fixed order, which is why yeast tetrads are analysed as unordered classes. In fungi such as *Neurospora crassa* and *Sordaria*, the ascus is long and narrow, the division spindles do not overlap, and the spores stay in the order in which the divisions placed them. That order records how the chromosomes segregated.

In a linear four-spore ascus, the four spores are the four haploid products of meiosis. Meiosis I separates the homologs and sends one *dyad*, a pair of sister chromatids still joined at the centromere, to each end of the ascus. Meiosis II then separates the sisters within each dyad. The two products of one dyad therefore lie next to each other: spores $1$ and $2$ are sister products of one dyad, and spores $3$ and $4$ are sister products of the other.

In an eight-spore ascus, as in *Neurospora*, each of the four meiotic products divides once more by mitosis, so the spores come in adjacent pairs with the same genotype ($1\text{--}2$, $3\text{--}4$, $5\text{--}6$, and $7\text{--}8$). Spores $1$ to $4$ derive from one dyad and spores $5$ to $8$ from the other. The two halves of the ascus correspond to the two dyads, which makes the first-division split easy to read.

## First-division segregation (FDS)

Suppose no exchange occurs between the gene and its centromere. Both chromatids of each dyad then carry the same allele, so one dyad is $A\mid A$ and the other is $a\mid a$. Meiosis I sends the $A$ dyad to one end and the $a$ dyad to the other. In an eight-spore ascus the pattern is `A A A A a a a a`, or the reverse (`a a a a A A A A`), with one allele in each half ($4:4$). In a four-spore ascus it is `A A a a` or `a a A A`. The name refers to the division at which the alleles separated.

## Second-division segregation (SDS)

Now suppose one crossover occurs between the gene and the centromere, between two non-sister chromatids. The chromatids of each dyad then differ at the gene, so each dyad is $A\mid a$, and its alleles separate only at meiosis II. Each half of an eight-spore ascus therefore holds two $A$ and two $a$ spores in adjacent pairs ($2:2:2:2$), as in `A A a a A A a a`, `a a A A a a A A`, `A A a a a a A A`, or `a a A A A A a a`. In a four-spore ascus spores $1$ and $2$ differ, as in `A a A a` or `A a a A` (or their reverses). Which order appears depends on how each dyad was oriented on its meiosis II spindle; every one of them counts as SDS ($M_{II}$).

The SDS pattern is the diagnostic signal. Read a four-spore ascus from one end: if spores $1$ and $2$ are identical, the gene showed first-division segregation ($M_I$); if they differ, at least one exchange occurred between the gene and the centromere ($M_{II}$). The estimate below treats each such ascus as the record of exactly one exchange.

## From SDS asci to centromere distance

Let $M_{II}$ be the number of second-division segregation (SDS) asci among $N = M_I + M_{II}$ total scored asci. Each meiosis with a single exchange in the gene–centromere interval yields an SDS ascus, so the fraction $M_{II} / N$ estimates the frequency of single-exchange meioses. Because a single exchange involves only $2$ of the $4$ chromatids, only half ($\frac{1}{2}$) of the four spores in an SDS ascus are recombinant between the gene and its centromere. The gene–centromere recombination frequency $r$ and map distance $d$ in centimorgans are therefore:

$$
r = \frac{1}{2}\frac{M_{II}}{N}, \qquad d = 100\,r = \frac{1}{2}\frac{M_{II}}{N} \times 100\text{ cM} = 50\,\frac{M_{II}}{N}\text{ cM}.
$$

In plain text, r = ½ × (SDS asci ÷ total asci), and substituting into $d = 100\,r$ gives d = 50 × (SDS asci ÷ total asci). If $20\%$ of asci are SDS ($M_{II}/N = 0.20$), then $r = 0.10$ and the gene lies approximately $d = 10\text{ cM}$ from its centromere.

The same relation runs in reverse to predict expected counts from a known short distance $d$ (in $\text{cM}$):

$$
\mathbb{E}[M_{II}] = 2rN = 2\left(\frac{d}{100}\right)N = \frac{d N}{50}, \qquad \mathbb{E}[M_I] = N - \mathbb{E}[M_{II}].
$$

A gene $d = 12\text{ cM}$ from its centromere should show an SDS fraction of about $2 \times 0.12 = 0.24$. Among $N = 500$ asci, that predicts $\mathbb{E}[M_{II}] = 0.24 \times 500 = 120$ SDS asci and $\mathbb{E}[M_I] = 380$ FDS asci.

## Counts are samples

An SDS fraction from a few hundred asci carries sampling error, so report the count behind every estimate. A count of $M_{II} = 0$ gives a point estimate of $0\text{ cM}$ but does not show that the gene sits on the centromere, because a short interval can produce zero SDS asci by chance. Under a binomial model with true SDS probability $p_{\text{SDS}}$, observing zero SDS asci among $n$ scored asci has probability $(1 - p_{\text{SDS}})^n$. Setting $(1 - p_{\text{SDS}})^n = 0.05$ gives the exact one-sided $95\%$ upper confidence bound and its rule of three approximation ($\ln 20 \approx 2.996 \approx 3$):

$$
p_{\text{SDS},\,0.95} = 1 - 0.05^{1/n} \approx \frac{\ln 20}{n} \approx \frac{3}{n}, \qquad d_{0.95} = 50\,p_{\text{SDS},\,0.95} \approx \frac{150}{n}\text{ cM}.
$$

For $n = 200$ asci with no SDS ascus, the rule of three bound on the SDS fraction is $3 / 200 = 0.015$, giving $d_{0.95} \approx 50 \times 0.015 = 0.75\text{ cM}$ (exact binomial bound: $50(1 - 0.05^{1/200}) = 0.743\text{ cM}$): a gene that far from its centromere would produce zero SDS asci in only about $5\%$ of samples of size $200$.

## Why the estimate underestimates distant genes

The formula assumes that each meiosis has at most one exchange between the gene and its centromere. A second exchange in the same interval can restore the first-division arrangement. Specifically, under no chromatid interference ($1:2:1$ ratio of $2$-strand, $3$-strand, and $4$-strand double crossovers), two exchanges involving the same pair of non-sister chromatids leave both dyads homozygous, which produces a first-division pattern, and so do two exchanges that between them involve all four chromatids; only two-exchange meioses that involve three chromatids ($\frac{2}{4} = \frac{1}{2}$ of doubles) still give SDS. Meioses restored to FDS are invisible to the SDS count, so as distance grows, multiple exchanges cause $M_{II}/N$ to increase more slowly than $d$ and the single-exchange formula underestimates true map distance.

There is also an asymptotic ceiling. If exchanges occur independently and randomize chromatids at a gene very far from its centromere, the two $A$ and two $a$ alleles are distributed uniformly across the four chromatids. Of the $\binom{4}{2} = 6$ equally likely ways to place the two $A$ alleles into two dyads of size $2$, only $2$ arrangements place both $A$ alleles in the same dyad (FDS: $AA\mid aa$ or $aa\mid AA$), while the other $4$ place one $A$ in each dyad (SDS). Consequently, the SDS fraction levels off near two-thirds:

$$
\lim_{d \to \infty} \frac{M_{II}}{N} = \frac{4}{6} = \frac{2}{3}, \qquad \lim_{d \to \infty} d_{\text{app}} = 50 \times \frac{2}{3} = 33.\overline{3}\text{ cM} \approx 33\text{ cM}.
$$

An estimate near $33\text{ cM}$ is therefore a ceiling of the single-exchange method, not a measured distance. Strong crossover interference, which suppresses second exchanges, can push the SDS fraction above $\frac{2}{3}$; that departure is itself evidence about how exchanges are distributed.

The estimate is most reliable for short intervals. For longer ones, analysts either limit the claim or fit an explicit exchange-distribution model. The map-function idea from the three-point mapping reading applies, but the correction for second-division counts differs from Haldane's two-point formula and is not derived here.

## Common mistakes

- Reading the SDS fraction $M_{II}/N$ as the distance itself. The recombination frequency is half the SDS fraction ($r = \frac{1}{2}\frac{M_{II}}{N}$), and the distance in $\text{cM}$ is $100\,r = 50\frac{M_{II}}{N}$.
- Classifying an ascus without checking spore order. In four-spore asci, compare spores $1$ and $2$; in eight-spore asci, tell the $4:4$ pattern (FDS) from the $2:2:2:2$ pattern (SDS).
- Expecting a single SDS arrangement. All four $2:2:2:2$ orders in an eight-spore ascus, and `A a A a`, `A a a A` and their reverses in a four-spore ascus, count as SDS.
- Treating a count of zero as proof that the gene sits on the centromere rather than computing an upper bound ($\approx 150/n\text{ cM}$).
- Applying the single-exchange formula to a distant gene without noting that unseen multiple exchanges, and the two-thirds ceiling, make it an underestimate.

## Worked example

**Problem.** In $N = 240$ four-spore asci from a gene linked to its centromere, $M_{II} = 18$ have spores $1$ and $2$ that differ. Estimate the centromere distance.

**Step 1.** Compute the SDS fraction $\hat{f}_{\text{SDS}}$, recombination frequency $r$, and centromere distance $d$:

$$
\hat{f}_{\text{SDS}} = \frac{18}{240} = 0.075, \qquad r = \frac{1}{2}(0.075) = 0.0375, \qquad d = 100 \times 0.0375 = 3.75\text{ cM}.
$$

**Step 2.** Check the regime and the binomial sampling uncertainty. Because $\hat{f}_{\text{SDS}} = 0.075 \ll \frac{2}{3}$, the interval is short and the single-exchange estimate is adequate; unseen double exchanges would raise the true distance only slightly. Propagating the binomial standard error of $\hat{f}_{\text{SDS}}$ to $d = 50\,\hat{f}_{\text{SDS}}$ gives:

$$
\mathrm{SE}(d) = 50\sqrt{\frac{\hat{f}_{\text{SDS}}(1 - \hat{f}_{\text{SDS}})}{N}} = 50\sqrt{\frac{0.075 \times 0.925}{240}} \approx 0.85\text{ cM}.
$$

Report roughly $3.8 \pm 0.9\text{ cM}$ rather than an overly precise $3.75\text{ cM}$.

## Limits of this lesson

All counts are synthetic. Real ordered-tetrad analysis must handle gene conversion, which yields asci such as $6:2$ or $5:3$ that fit neither pattern, as well as inviable spores and occasional spindle overlap that scrambles spore order, and it usually pools many asci from several crosses. This lesson uses the single-exchange model with a rough sampling bound. It does not treat two-locus ordered-tetrad classes, the correction for multiple exchanges, chromatid interference or the cytology of centromere pairing. The broader course remains partial, unreviewed and formative-only.
