# Genetics of cancer: oncogenes, tumor suppressors, two hits and age

Cancer is a genetic disease of somatic cells. A lineage of cells acquires changes, in its own DNA, that free it from the controls on division and death, and its descendants inherit those changes. Inherited alleles can raise the chance that this happens, but most of the changes arise during life, in the way the [somatic mutation lesson](13-mutation-rates-fluctuation-test-and-somatic-mutation.md) describes. This lesson separates the two kinds of cancer gene, follows Knudson's two-hit reasoning with Poisson statistics, uses the multistage model to connect the number of required changes to the steep rise of cancer incidence with age, and lists the ways the second copy of a gene is lost.

## Learning objectives

By the end of this lesson, you should be able to:

1. Distinguish oncogenes from tumor suppressor genes by the effect of a mutation in one cell, and explain why an inherited tumor suppressor allele behaves as a dominant predisposition with incomplete penetrance in families.
2. Use Poisson statistics to compute the fractions of carriers with no, unilateral and bilateral tumors from a mean number of tumors, and compare one-hit with two-hit kinetics.
3. Use the multistage model to relate the slope of log incidence against log age to the number of rate-limiting steps, and show how a mutator phenotype or clonal expansion raises the expected number of completed lineages.
4. List the routes to loss of heterozygosity and use copy number and marker patterns to distinguish them.

## Two kinds of cancer gene

An **oncogene** is a gene whose gain of function drives division or survival. One mutant copy is enough, so the mutation is dominant at the level of the cell. Activation can come from a point mutation that locks a signalling protein on, from amplification of the gene, or from a [translocation](28-chromosome-rearrangements.md) that places it next to a strong promoter or fuses it to another gene. A **tumor suppressor gene** restrains division, repairs damage or triggers death. A cell must lose both copies before the restraint is gone, so the mutation is recessive at the level of the cell. Genes that maintain the genome, such as [DNA repair genes](../../cell-biology/modules/06b-dna-damage-and-repair-evidence.md), act indirectly: losing them raises the rate of every later mutation.

The cell-level and family-level views differ. A person who inherits one inactive copy of a tumor suppressor gene has it in every cell, and with millions of cells each at risk of losing the second copy, the chance that at least one does is high. In a pedigree the predisposition therefore looks dominant with incomplete [penetrance](01-segregation-penetrance-and-probability.md), although in the cell it is recessive.

## Knudson's two hits

From observations on 48 cases of retinoblastoma and published reports, Knudson (1971) proposed that the tumor requires two mutational events. In the inherited form one is inherited and the second occurs in a somatic cell; in the non-inherited form both occur in somatic cells. He estimated that carriers develop an average of three tumors, and showed with Poisson statistics that this one number accounts for carriers with no tumor, with tumors in one eye and with tumors in both.

If tumors arise independently across a carrier's two retinas as a Poisson process with total mean $m$ per carrier (mean $m/2$ per eye), then each eye is tumor-free independently with probability $q_{\text{eye}} = e^{-m/2}$, yielding the exact unaffected, unilateral, and bilateral fractions:

$$
\begin{aligned}
P(\text{no tumor}) &= q_{\text{eye}}^2 = e^{-m}, \\
P(\text{unilateral}) &= 2\,q_{\text{eye}}\,(1 - q_{\text{eye}}) = 2e^{-m/2}\big(1 - e^{-m/2}\big), \\
P(\text{bilateral}) &= (1 - q_{\text{eye}})^2 = \big(1 - e^{-m/2}\big)^2.
\end{aligned}
$$

With mean $m = 3$ per carrier ($m/2 = 1.5$ per eye), the fraction of carriers with none is e^(−3) = 0.0498 ($e^{-3} \approx 0.0498$), so about $95\%$ develop at least one. Each eye is tumor-free with probability e^(−1.5) = 0.223 ($e^{-1.5} \approx 0.223$). Then both eyes are affected in (1 − 0.223)² = 0.604 of carriers, one eye in 2 × 0.223 × 0.777 = 0.347, and neither in 0.223² = 0.0498. Run backwards, an observed tumor-free fraction $p_0 = e^{-m}$ recovers the mean via $m = -\ln p_0$, the same zero-class reasoning as the mutation-rate lesson.

**One hit against two.** Model the target as $N = 10^6$ cells, each losing a given copy independently at rate $\mu = 10^{-6}\text{ yr}^{-1}$ over a window $t = 3\text{ yr}$ ($\mu t \ll 1$). The exact probability that a given allele copy is hit by time $t$ is $1 - e^{-\mu t} \approx \mu t$. Because either copy can be hit first in a non-carrier, the expected tumor counts in carriers (one somatic hit needed) versus non-carriers (two independent hits in the same cell) are:

$$
\begin{aligned}
\mathbb{E}[K_{\text{carrier}}] &= N\big(1 - e^{-\mu t}\big) \approx N\mu t = 10^6 \times 10^{-6} \times 3 = 3, \\
\mathbb{E}[K_{\text{non-carrier}}] &= N\big(1 - e^{-\mu t}\big)^2 \approx N(\mu t)^2 = 10^6 \times (3 \times 10^{-6})^2 = 9 \times 10^{-6}.
\end{aligned}
$$

In plain text, Nμt = 10⁶ × 10⁻⁶ × 3 = 3, matching the carrier mean above, while for a non-carrier N(μt)² = 10⁶ × (3 × 10⁻⁶)² = 9 × 10⁻⁶, or 9.00 per million people. One-hit expectations scale linearly with $t$ and two-hit expectations scale quadratically with $t^2$, which is why non-inherited cases are rare, usually present as a single unilateral tumor, and tend to appear later. These parameters are invented to reproduce the mean of three; they are not Knudson's estimates.

## Many hits and the rise of cancer with age

Most adult cancers need more than two changes. Armitage and Doll (1954) proposed a multistage theory to account for the age distribution of cancer. In its standard form, if a lineage must pass through $k$ ordered rate-limiting steps, each occurring at small constant rate $\lambda_i$, the cumulative probability $F(t)$ of completing all $k$ steps by age $t$ grows as $t^k$, and the age-specific incidence rate $I(t) = dF/dt$ grows as a power law $t^{k-1}$:

$$
I(t) = C\,t^{k-1} \implies \ln I(t) = \ln C + (k - 1)\ln t, \qquad \frac{I(t_2)}{I(t_1)} = \left(\frac{t_2}{t_1}\right)^{k-1}.
$$

On a log–log plot of $\ln I(t)$ against $\ln t$, the slope is $\frac{d\ln I}{d\ln t} = k - 1$.

**Synthetic incidence:** a cancer with $12$ new cases per $100{,}000$ people per year at age $40$ and 384 at age 80 rises by a factor of 32 when age doubles ($t_2/t_1 = 2$). Since 2^5 = 32 ($\log_2 32 = 5$), the log–log slope is $k - 1 = 5$ and the model infers k = 6 steps. Under the same power-law scaling, incidence at age $70$ relative to age $50$ is:

$$
\frac{I(70)}{I(50)} = \left(\frac{70}{50}\right)^5 = (1.4)^5 \approx 5.38,
$$

in plain text (70/50)^5 = 5.38 times that at age $50$. A process with $k = 5$ steps would give a factor of 2^4 = 16 per doubling of age. This is one way to read the strong age dependence of many cancers: not that aging itself is a step, but that each lineage needs time to accumulate several rate-limiting changes.

Two biological mechanisms dramatically accelerate multistage progression:

1. **Mutator phenotype:** loss of mismatch repair or proofreading multiplies every mutational step rate $\mu$ by a factor $F > 1$, multiplying the $k$-step completion probability by $F^k$. For $k = 2$ hits and $F = 8$, an eightfold rise in μ gives a 64-fold rise ($8^2 = 64$).
2. **Clonal expansion:** if the first hit grants a selective growth advantage so that the intermediate clone expands exponentially as $N_1(\tau) = e^{r\tau}$ cells at time $\tau$, the expected number of second hits accumulated over $[0, t]$ integrates the growing target-cell pool:

$$
\mathbb{E}[\text{second hits}] = \int_0^t \mu\,e^{r\tau}\,d\tau = \frac{\mu\big(e^{rt} - 1\big)}{r} \quad \text{versus} \quad \mu t \text{ without expansion.}
$$

With net expansion rate $r = 0.3\text{ yr}^{-1}$ over $t = 20\text{ yr}$ ($rt = 6$), the integrated cell-years of exposure are:

$$
\int_0^{20} e^{0.3\tau}\,d\tau = \frac{e^{6} - 1}{0.3} \approx 1341\text{ cell-years}, \qquad \frac{1341}{20} \approx 67.
$$

In plain text, this is (e^6 − 1)/0.3 = 1341 cell-years of exposure instead of $20$, about 67 times as many. The expansions of [clonal hematopoiesis](../../geroscience/modules/03b-clonal-hematopoiesis-and-circulating-factors.md) are this process caught in a tissue where most clones never become cancers.

## How the second copy is lost

The second hit to a tumor suppressor gene often removes the remaining normal allele by a route that leaves a signature. At markers where the person is heterozygous, the tumor becomes homozygous or hemizygous: **loss of heterozygosity (LOH)**. Copy number and the extent of the loss distinguish the routes:

| Route | Copy number in the region | Markers |
| --- | --- | --- |
| Point mutation of the second allele | 2 | heterozygosity kept |
| Interstitial deletion | 1 over the deleted segment | LOH over the segment only |
| Mitotic recombination | 2 | LOH distal to the exchange, heterozygosity proximal |
| Chromosome loss (nondisjunction) | 1 for the whole chromosome | LOH along the whole chromosome |
| Loss followed by reduplication | 2 | LOH along the whole chromosome, copy-neutral |

The mechanisms are those of the [aneuploidy](12-nondisjunction-aneuploidy-and-maternal-age.md) and [rearrangement](28-chromosome-rearrangements.md) lessons occurring in a somatic cell, in a division followed by [checkpoint failure](../../cell-biology/modules/12a-cell-cycle-checkpoints-and-mitosis.md) rather than in meiosis.

## Common mistakes

- Calling an inherited tumor suppressor allele dominant at the level of the cell.
- Expecting every carrier of a predisposing allele to develop a tumor; with a Poisson mean of $m = 3$, about $5\%$ ($e^{-3} = 0.0498$) develop none.
- Reading a straight line on a log–log incidence plot as proof that exactly $k$ mutations are required; other processes can produce similar slopes.
- Forgetting that a mutator raises a $k$-step probability by $F^k$, not by $F$.
- Treating loss of heterozygosity as one mechanism; copy number separates deletion and chromosome loss from mitotic recombination and reduplication.

## Worked example

**Problem.** In a synthetic family study, $8\%$ of carriers of an inherited allele never develop a tumor ($p_0 = 0.08$). Assuming tumors arise independently, what is the mean number per carrier, and what fraction have tumors in both eyes if the mean divides equally between them?

**Step 1: mean.** Inverting $p_0 = e^{-m}$ gives m = −ln 0.08 = 2.53 tumors per carrier:

$$
m = -\ln(0.08) \approx 2.526 \approx 2.53, \qquad \frac{m}{2} \approx 1.263 \approx 1.26\text{ per eye.}
$$

**Step 2: per eye.** The mean per eye is $1.26$, so each eye is tumor-free with probability e^(−1.26) = 0.283 ($q_{\text{eye}} = e^{-1.263} \approx 0.283$).

**Step 3: bilateral and unilateral fractions.**

$$
P(\text{bilateral}) = (1 - 0.283)^2 = 0.514, \qquad P(\text{unilateral}) = 2(0.283)(0.717) = 0.406.
$$

In plain text, both eyes are affected in (1 − 0.283)² = 0.514 of carriers, and one eye in 2 × 0.283 × 0.717 = 0.406.

**Step 4: reading the result.** A lower mean $m$ gives more unaffected and unilateral carriers. In a pedigree this appears as lower penetrance, but the cellular mechanism—two hits with the first inherited—is unchanged.

## Limits of this lesson

All rates, counts and incidence figures are synthetic. The retinoblastoma numbers follow the summary of Knudson's 1971 paper, which was checked for its record and abstract; the 1954 multistage paper was checked for its record and title, but its scanned text was not read for this lesson, which states the model in its standard textbook form. Real incidence curves also reflect exposures, detection and competing causes of death, and a power-law slope does not by itself identify the number or nature of the steps. The lesson describes mechanisms, not the risk to any person or family, and gives no genetic-counselling or medical advice.
