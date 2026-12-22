# Allele frequencies, Hardy–Weinberg expectations and what a departure can mean

Population genetics starts with a bookkeeping question: given a sample of genotypes, how common is each allele, and what genotype counts would we expect if alleles combined at random? The Hardy–Weinberg model answers the second part. Its value is less that real populations obey it than that departures from it are informative: they can point to genotyping error, population structure, inbreeding or selection. This lesson works through the arithmetic with a synthetic sample and then uses the same model to estimate carrier frequency for a recessive condition, stating the assumptions each step needs.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute allele frequencies and Hardy–Weinberg expected genotype counts from observed genotype counts.
2. Test and interpret a departure from Hardy–Weinberg proportions, including the heterozygote deficit summarized by F.
3. Estimate carrier frequency for a recessive trait from its incidence and state the assumptions behind the estimate.

## Counting alleles

For one locus with alleles $A$ and $a$, each diploid individual carries two copies. With observed genotype counts $n_{AA}$, $n_{Aa}$, and $n_{aa}$ in $N = n_{AA} + n_{Aa} + n_{aa}$ individuals ($2N$ allele copies in total), the sample allele frequencies are:

$$
p = \frac{2n_{AA} + n_{Aa}}{2N} = f_{AA} + \frac{1}{2}f_{Aa}, \qquad q = \frac{n_{Aa} + 2n_{aa}}{2N} = 1 - p,
$$

where $f_{AA} = n_{AA}/N$ and $f_{Aa} = n_{Aa}/N$ are observed genotype proportions. Counting alleles needs no equilibrium model; it is an exact description of the sample. Note that the denominator is the number of allele copies ($2N$), not the number of individuals ($N$).

## The Hardy–Weinberg expectation

If the two alleles an individual receives are drawn independently from the population's allele pool, the joint genotype probabilities expand $(p + q)^2 = 1$:

$$
P(AA) = p^2, \qquad P(Aa) = 2pq, \qquad P(aa) = q^2, \qquad p^2 + 2pq + q^2 = 1,
$$

yielding expected counts $E_{AA} = Np^2$, $E_{Aa} = 2Npq$, and $E_{aa} = Nq^2$ in a sample of size $N$. The assumptions behind independence are random mating with respect to this locus, no selection on it between conception and sampling, no migration or mutation large enough to matter over a generation, a large population (negligible drift), and a sample that represents one homogeneous population. None holds exactly; the question is whether departures are large enough to detect.

## A synthetic sample

**Synthetic teaching data:** $N = 1000$ individuals genotyped at one biallelic marker: $n_{AA} = 420$, $n_{Aa} = 360$, $n_{aa} = 220$.

$$
p = \frac{2(420) + 360}{2(1000)} = \frac{1200}{2000} = 0.60, \qquad q = 1 - 0.60 = 0.40.
$$

The Hardy–Weinberg expected counts are $E_{AA} = 1000(0.60)^2 = 360$, $E_{Aa} = 1000 \cdot 2(0.60)(0.40) = 480$, and $E_{aa} = 1000(0.40)^2 = 160$. The sample has fewer heterozygotes ($360$ vs $480$) and more of both homozygotes ($420$ vs $360$ and $220$ vs $160$) than expected.

## Testing the departure

Pearson's goodness-of-fit $\chi^2$ statistic compares observed counts $O_i$ and expected counts $E_i$ across the three genotype classes:

$$
\chi^2 = \sum_{i \in \{AA, Aa, aa\}} \frac{(O_i - E_i)^2}{E_i}.
$$

With $k = 3$ genotype classes, one total-count constraint, and one parameter ($p$) estimated from the data, the test has $\mathrm{df} = k - 1 - 1 = 1$ degree of freedom. Evaluating our synthetic sample:

$$
\chi^2 = \frac{(420 - 360)^2}{360} + \frac{(360 - 480)^2}{480} + \frac{(220 - 160)^2}{160} = 10.0 + 30.0 + 22.5 = 62.5.
$$

This value is far above $3.84$, the $5\%$ critical value for $\mathrm{df} = 1$. The departure is not plausibly sampling noise at $N = 1000$.

A useful dimensionless summary of a heterozygote deficit is Wright's fixation index $F$, defined from the observed heterozygote fraction $H_{\text{obs}} = n_{Aa}/N$ and expected heterozygote fraction $H_{\text{exp}} = 2pq$:

$$
F = 1 - \frac{H_{\text{obs}}}{H_{\text{exp}}} = \frac{H_{\text{exp}} - H_{\text{obs}}}{H_{\text{exp}}}.
$$

Notice that for a single biallelic locus, $\chi^2$ and $F$ satisfy the exact algebraic identity $\chi^2 = N F^2$. Here $H_{\text{obs}} = 360/1000 = 0.36$ and $H_{\text{exp}} = 2(0.60)(0.40) = 0.48$, giving:

$$
F = 1 - \frac{0.36}{0.48} = 0.25, \qquad N F^2 = 1000(0.25)^2 = 62.5 = \chi^2.
$$

## What a departure can mean

A significant $\chi^2$ says the sample does not fit random union of gametes; it does not say why. Candidate explanations predict different patterns:

- **Genotyping error**, for example heterozygotes called as homozygotes when one allele drops out, produces a heterozygote deficit ($F > 0$) at that marker only. This is why genetic association studies routinely use Hardy–Weinberg tests in control samples as a quality filter.
- **Population structure** (the Wahlund effect): pooling subpopulations with different allele frequencies $p_k$ (weights $w_k$, overall mean $\bar{p} = \sum_k w_k p_k$) produces a deficit of heterozygotes even when each subpopulation is in exact equilibrium. Structure affects many markers across the genome simultaneously.
- **Inbreeding** raises homozygosity across the whole genome, not only at one locus.
- **Selection** at the locus can shift genotype frequencies in either direction, but usually needs large effects to be seen in one sample.

Mathematically, the Wahlund heterozygote deficit follows from applying Jensen's inequality to the concave function $2p(1 - p)$ across subpopulations:

$$
H_{\text{obs}} = \sum_k w_k \cdot 2p_k(1 - p_k) = 2\bar{p}(1 - \bar{p}) - 2\,\mathrm{Var}(p) \implies F = \frac{\mathrm{Var}(p)}{\bar{p}(1 - \bar{p})} \ge 0.
$$

Distinguishing these needs more data: other markers, the sampling design, and re-genotyping. One locus and one test cannot decide between them.

## Carrier frequency from incidence

For a fully penetrant recessive condition, affected individuals have genotype $aa$. Under Hardy–Weinberg proportions, $q^2$ equals the trait incidence $I$, so $q = \sqrt{I}$ and the carrier frequency is $2pq = 2\sqrt{I}(1 - \sqrt{I})$. With a synthetic incidence of $I = \frac{1}{2500} = 4 \times 10^{-4}$:

$$
q = \sqrt{\frac{1}{2500}} = 0.02, \qquad p = 0.98, \qquad 2pq = 2(0.98)(0.02) = 0.0392 \approx \frac{1}{25.5},
$$

about $1$ in $26$. Most copies of a rare recessive allele are carried by heterozygotes who are unaffected.

The estimate inherits every assumption above. Consanguinity ($F > 0$) raises affected incidence to $q^2 + Fpq$ for a given $q$ and so inflates the naive $\sqrt{I}$ estimate of $q$; several different alleles at the same gene (allelic heterogeneity) do not change the aggregate arithmetic but do change what "$q$" counts; incomplete penetrance means affected counts understate true $aa$ frequency.

## Common mistakes

- Dividing by the number of people ($N$) instead of the number of allele copies ($2N$) when computing an allele frequency.
- Running the $\chi^2$ test on frequencies or percentages instead of raw counts.
- Using the wrong degrees of freedom: here one allele frequency ($p$) was estimated from the data, so $\mathrm{df} = 1$, not $2$.
- Reading a significant departure as proof of selection, when genotyping error and population structure come first.
- Applying the square-root-of-incidence carrier estimate when consanguinity or incomplete penetrance is likely.

## Worked example

**Problem.** Two synthetic villages of $500$ people each are individually in Hardy–Weinberg proportions, with allele $A$ at frequency $p_1 = 0.8$ in the first and $p_2 = 0.2$ in the second. A study pools them without recording village. What heterozygote deficit does the pooled sample show?

**Step 1: each village.** Village 1 has $(AA, Aa, aa) = (320, 160, 20)$; village 2 has $(20, 160, 320)$. Each fits its own Hardy–Weinberg expectation exactly ($H_1 = H_2 = 0.32$).

**Step 2: pool.** The pooled counts are $(340, 320, 340)$ in $N = 1000$ people, so the pooled allele frequency is $\bar{p} = 0.50$, the expected heterozygote fraction is $H_{\text{exp}} = 2\bar{p}\bar{q} = 0.50$, and the observed fraction is $H_{\text{obs}} = 320/1000 = 0.32$.

**Step 3: summarize.** Computing $F$ directly and checking against the Wahlund variance formula ($\mathrm{Var}(p) = \frac{1}{2}(0.8 - 0.5)^2 + \frac{1}{2}(0.2 - 0.5)^2 = 0.09$):

$$
F = 1 - \frac{0.32}{0.50} = 0.36 = \frac{\mathrm{Var}(p)}{\bar{p}\bar{q}} = \frac{0.09}{0.50 \times 0.50}.
$$

Nobody inbred and no genotype was miscalled; the deficit comes entirely from mixing two populations with different allele frequencies. Every marker whose frequency differs between the villages would show a similar deficit, which is how structure is recognized and why association studies adjust for ancestry.

## Limits of this lesson

All counts are synthetic. The lesson covers a single biallelic locus in a diploid population and does not address sex-linked loci, exact tests for small samples, or linkage disequilibrium between loci.
