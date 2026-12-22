# Linkage and recombination mapping

This lesson uses a synthetic two-locus testcross to estimate linkage from progeny. Linkage means that loci on the same chromosome tend to be inherited together; crossing over between them can create recombinant allele combinations. Recombination counts support a relative genetic map, not a direct measurement of DNA length.

## Learning objectives

By the end of this lesson, you should be able to:

1. Estimate recombination frequency from progeny counts.
2. Explain why recombination fraction is a distance proxy with limits.

## Identify parental phase before counting

Write both alleles at each locus on the two homologous chromosome copies. In a coupling (*cis*) arrangement, the heterozygote is $AB/ab$ (`AB/ab`), so $AB$ and $ab$ are the parental combinations while $Ab$ and $aB$ are recombinant combinations. In a repulsion (*trans*) arrangement, the heterozygote is $Ab/aB$, so $Ab$ and $aB$ are parental while $AB$ and $ab$ are recombinant. A class is called recombinant by comparing it with the parent's phase, not by whether it looks unusual or rare in isolation.

A testcross pairs the heterozygote with an individual homozygous recessive at both loci ($ab/ab$). That tester contributes only $ab$ gametes with probability $1$. Under this model, each progeny's two-locus phenotype therefore identifies the exact gamete transmitted by the heterozygous parent, allowing progeny counts to directly estimate the recombinant gamete fraction $r$. If the tester is not informative or parental phase is unknown, the classes cannot be assigned reliably without additional evidence.

## Calculate the recombination fraction

Let $R$ be the total number of progeny in the recombinant classes and $N$ be the total number of progeny scored. The maximum-likelihood sample estimate of the recombination fraction is:

$$
\hat{r} = \frac{R}{N} = \frac{\text{recombinant progeny}}{\text{all progeny}}, \qquad 0 \le \hat{r} \le 0.5.
$$

For example, suppose a synthetic testcross yields $N = 400$ offspring and $R = 72$ are recombinant. Then:

$$
\hat{r} = \frac{72}{400} = 0.18 \quad (18\%).
$$

For a sufficiently short interval where multiple crossovers are negligible, the conventional approximation sets $1\%$ recombination $\approx 1\text{ centimorgan (cM)}$ (or $d \approx 100\,\hat{r}\text{ cM}$), so this result is often reported as approximately $18\text{ cM}$. The percent form of $r$ and the approximate centimorgan distance share the same number only under this short-interval linear approximation.

Because progeny counts are finite samples, $\hat{r}$ varies from cross to cross. Modeling the $N$ progeny as independent $\mathrm{Bernoulli}(r)$ trials gives $R \sim \mathrm{Binomial}(N, r)$ with variance $\mathrm{Var}(\hat{r}) = \frac{r(1-r)}{N}$ and approximate standard error:

$$
\mathrm{SE}(\hat{r}) = \sqrt{\frac{\hat{r}(1 - \hat{r})}{N}}.
$$

Substituting $\hat{r} = 0.18$ and $N = 400$:

$$
\mathrm{SE}(\hat{r}) = \sqrt{\frac{0.18 \times 0.82}{400}} = \sqrt{0.000369} \approx 0.0192,
$$

or about $1.9$ percentage points (giving an approximate $95\%$ interval $\hat{r} \pm 1.96\,\mathrm{SE}(\hat{r}) \approx 0.18 \pm 0.038$, or $14.2\%$ to $21.8\%$). This describes sampling uncertainty under the binomial model; it does not account for viability differences, scoring errors, or a poor cross design.

## When map units approximate distance

Crossovers between nearby loci are uncommon, so a recombinant endpoint usually reflects a single crossover within the interval. In that short-interval setting, a recombination fraction of $0.06$ is approximately $6\text{ cM}$. For example, $R = 12$ recombinant offspring among $N = 200$ scored give:

$$
\hat{r} = \frac{12}{200} = 0.06 \implies d \approx 100 \times 0.06 = 6.0\text{ cM}.
$$

The linear approximation breaks down as intervals grow. Suppose crossovers along a chromatid occur as a Poisson process with mean number of exchanges $d$ (in Morgans, where $1\text{ M} = 100\text{ cM}$) and no crossover interference. An even number of crossovers ($0, 2, 4, \dots$) restores the parental allele arrangement at the two endpoints, whereas only an odd number of crossovers ($1, 3, 5, \dots$) produces a recombinant gamete. Summing the odd Poisson probabilities yields Haldane's relation between map distance $d$ and expected recombination fraction $r$:

$$
r(d) = \sum_{k=0}^{\infty} \frac{e^{-2d}(2d)^{2k+1}}{(2k+1)!} \cdot \frac{1}{2} \cdot 2 = \frac{1 - e^{-2d}}{2}, \qquad \lim_{d \to \infty} r(d) = \frac{1}{2} = 0.5.
$$

Expanding $e^{-2d} = 1 - 2d + 2d^2 - \cdots$ shows why $r(d) = d - d^2 + \mathcal{O}(d^3)$ is close to $d$ only when $d$ is small: double crossovers between the loci restore the parental endpoint arrangement, hiding those events from a two-locus count. The measured recombination fraction therefore undercounts crossover events, tends to underestimate map distance for larger intervals, and saturates at $0.5$. At $r = 0.5$, half the progeny appear recombinant and the two loci assort as if unlinked; a result near $0.5$ cannot distinguish loci on different chromosomes from far-separated loci on the same chromosome using only this two-locus cross.

For longer intervals, geneticists use additional markers, multi-point crosses, or map functions that invert $r(d)$ under explicit models of crossover placement and interference (developed in the three-point mapping lesson). Those corrections depend on assumptions about crossover interference. The present two-point calculation estimates a local relationship and should not be stretched into a precise physical distance or a reliable long-range map.

## A short analysis workflow

1. Record the heterozygote's phase and identify its two parental allele combinations.
2. Use the tester genotype or other design information to identify which progeny classes report the heterozygote's gametes.
3. Add the counts for all recombinant classes to obtain $R$, then divide by the total number scored $N$.
4. Report $\hat{r} = R/N$ as a fraction or percentage alongside $\mathrm{SE}(\hat{r})$. Convert it to $\text{cM}$ only with an explicit short-interval qualification.
5. Check whether the estimate is clearly below $0.5$ and discuss sampling and design limitations.

## Common reasoning errors

- Counting the rarest classes as recombinant without first identifying parental phase.
- Dividing recombinant counts by the number of recombinant classes instead of by all scored progeny $N$.
- Reporting $18\%$ recombination as an exact $18\text{ cM}$ physical separation.
- Assuming a measured fraction near $0.5$ proves the loci are on different chromosomes.
- Ignoring progeny viability, sampling variation, genotype-scoring error, or an uninformative tester.

## Limits of this lesson

All counts are synthetic. The examples assume correct phase, informative markers, accurate genotype calls, and no segregation distortion or class-specific viability difference. The standard-error calculation additionally treats progeny outcomes as independent binomial observations. A two-locus recombination fraction cannot reveal the number of hidden crossovers, and the short-distance conversion is not a physical-distance scale. These examples teach mapping concepts and say nothing about any real organism or person; the course remains partial, unreviewed, and formative-only.
