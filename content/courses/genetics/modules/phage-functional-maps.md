# Phage functional maps: complementation, recombination and suppression

The microbial-transfer lesson asks how DNA moves between cells. A different question is whether two mutations disrupt the same functional unit. A third question is how far apart two DNA changes lie. Phages make these distinctions especially clear: genomes sharing one host can supply products to one another, while recombination can produce a new genome with a new combination of alleles. Growth restored during a mixed infection and a heritable wild-type recombinant are different observations.

This is an inference lesson using fictional counts and stipulated host restrictions. It gives no culture, infection or genetic-engineering procedure. Review the [microbial exchange reading](16-microbial-genetic-exchange-and-complementation.md) and [gene-interaction reading](10-gene-interaction-epistasis-and-complementation.md) first.

## What does the assay observe?

Suppose a permissive host supports either mutant and a restrictive host supports a functional wild-type genotype but not either mutant alone. Under a declared complementation assay, two mutants share a host and the observable is restoration of the missing function in that shared environment. If mutant $U$ lacks product $X$ but supplies $Y$, and mutant $V$ lacks $Y$ but supplies $X$, their products can act together while each genome retains its original mutation. This is complementation in *trans*.

For a clean recessive, diffusible-product model, non-complementation ($\sim$) defines an equivalence relation partitioning mutants into disjoint functional units (cistrons):

$$
m_i \sim m_j \iff \text{mixed infection }(m_i, m_j)\text{ fails to complement }(-).
$$

Failure to complement suggests mutations in the same functional unit; complementation ($+$) supports different units. The interpretation needs controls: each mutant alone, wild type, matched host background and evidence that the assay does not merely amplify rare recombinants. A dominant interfering product, a *cis*-acting DNA requirement, polar effects on another gene or intragenic complementation can violate transitivity and break the simple grouping rule. A negative result is not automatically a physical statement that both lesions occupy the same stretch of DNA.

Consider four fictional mutants with a symmetric result table. A plus ($+$) means the pair restores the specified function during the shared-host assay; a minus ($-$) means it does not.

| Pair | Result |
| --- | --- |
| A with B | + |
| A with C | − |
| A with D | + |
| B with C | + |
| B with D | − |
| C with D | + |

Under the simple model, the functional partition is $\{A, C\}$ and $\{B, D\}$ ($2$ complementation groups). Check every pair against that partition instead of grouping only the first two rows. The table identifies two groups; it does not order $A$ relative to $C$ on a chromosome or prove that their proteins never interact. If a new mutant $E$ failed with both $A$ and $B$ while $A$ complemented $B$, transitivity would fail and a forced partition would hide a model failure—a deletion spanning two genes is one possible explanation worth testing.

## Recombinants are inherited combinations

Let two parental haploid genomes carry mutations at different sites: one is `a +`, the other `+ b`. A reciprocal exchange between the sites can yield `+ +` and `a b`. On the permissive host all four classes are recoverable under the stipulated equal-recovery model; only `+ +` has the selected wild-type function on the restrictive host. If $W$ counts that single recovered wild-type recombinant class out of $N$ total progeny, the single-class fraction is $\hat{f} = W/N$ and the total recombination frequency estimator doubles $\hat{f}$ to include the unobserved reciprocal double-mutant class:

$$
\hat{f} = \frac{W}{N}, \qquad \widehat{r} = 2\hat{f} = \frac{2W}{N}.
$$

The factor of $2$ accounts for the unobserved reciprocal `a b` class and is justified only when that class is equally frequent and comparably viable. If both recombinant classes were measured directly, sum them and do not double again. If restrictive and permissive counts come from different sample volumes or dilutions, scale them to the same population before dividing. Here all supplied counts already share the same denominator.

For a short interval, $100\,\widehat{r}$ gives approximate map units (centimorgans). This is not a base-pair conversion. Multiple exchanges, unequal recovery, selection and background wild-type contamination can change the estimate. A recombination event can occur between two sites in the same gene (intragenic recombination), so recombination does not require complementation. Conversely, complementation can restore function in *trans* without creating a heritable wild-type genome.

## Worked mapping and uncertainty example

A fictional normalized progeny sample contains $W = 18$ wild-type recombinants among $N = 2400$ total progeny:

$$
\hat{f} = \frac{18}{2400} = 0.0075, \qquad \widehat{r} = 2\hat{f} = 0.015 \quad (1.50\text{ short-interval map units}).
$$

Reporting $0.75$ map units would omit the reciprocal `a b` class; reporting $3.00$ would double twice.

Under a simple binomial model on the observed wild-type class ($W \sim \mathrm{Binomial}(N, f)$), the standard error of $\hat{f} = W/N$ scales by $2$ when propagated to $\widehat{r} = 2\hat{f}$:

$$
\mathrm{SE}(\hat{f}) = \sqrt{\frac{\hat{f}(1 - \hat{f})}{N}}, \qquad \mathrm{SE}(\widehat{r}) = 2\,\mathrm{SE}(\hat{f}) = 2\sqrt{\frac{\hat{f}(1 - \hat{f})}{N}}.
$$

Substituting $\hat{f} = 0.0075$ and $N = 2400$ gives $\mathrm{SE}(\widehat{r}) = 2\sqrt{\frac{0.0075 \times 0.9925}{2400}} \approx 0.00352$. This approximation treats counted particles as independent and $N$ as fixed; shared infection ancestry and normalization error can invalidate it, and a normal interval is poor when $W$ is very small.

If $W = 0$, the point estimate is zero, yet the true probability $f$ need not be zero. Solving $(1 - f)^N = 0.05$ gives the exact one-sided $95\%$ upper confidence bound and its rule-of-three approximation ($f_{0.95} \approx 3/N$), which doubles to bound total recombination $r = 2f$:

$$
f_{0.95} = 1 - 0.05^{1/N} \approx \frac{3}{N} \implies r_{0.95} = 2f_{0.95} \approx \frac{6}{N}.
$$

This remains a model-based sampling bound, not proof that two sites occupy the same base pair.

At a hypothetical second pair with $W = 6$ and $N = 1200$, we obtain $\hat{f} = 6/1200 = 0.005$, $\widehat{r} = 0.010$, and approximately $1.00$ map unit. If $W = 0$ wild-type progeny were observed in a separate $N = 1500$ sample, the rule-of-three upper bound on total $r$ is:

$$
r_{0.95} \approx \frac{6}{1500} = 0.004 \quad (0.400\text{ map units}).
$$

Do not substitute that upper bound for an observed distance.

## Reversion and suppression answer different questions

A restored phenotype can arise by precise reversal of the original mutation, another change within the same gene (intragenic suppression), or an alteration in a different gene that compensates for the defect (extragenic suppression). Phenotypic rescue alone cannot identify which happened. A backcross or segregation analysis that separates the original lesion from the suppressor can distinguish extragenic suppression; sequence evidence answers whether the original base change remains.

For a stipulated coding sequence, an insertion of $+1$ nucleotide shifts the downstream reading frame. A nearby deletion of $-1$ nucleotide restores the original reading frame downstream of the second site because the net nucleotide change satisfies modular frame conservation:

$$
\Delta n = (+1) + (-1) = 0 \equiv 0 \pmod{3}.
$$

The segment between the two lesions still encodes altered amino acids, may contain a premature stop codon, or may disrupt folding. Restoring reading frame is therefore weaker evidence than restoring the original wild-type protein. A nonsense-suppressor mutation in a tRNA or translation factor can act across many transcripts and has a different biological interpretation from repairing one DNA site. Do not infer a general benefit from rescue of one fictional phenotype.

## Build an evidence ledger

For each claim, name the observation, its assumptions and the alternative it leaves open. Shared-host rescue supports functional complementation under the assay model. Recovery of a heritable `+ +` genome supports recombination or another heritable correction and requires background controls. A surviving original lesion plus a second change supports suppression rather than precise reversion. A short recombination interval supports close genetic linkage, not a protein-domain boundary or exact physical separation.

Common errors include using a complementation table as a linear map, forgetting the hidden reciprocal class (factor of $2$), calling zero observed recombinants a zero distance, and calling a suppressor a repaired original sequence. The [functional-genetics assignment](../assignments/coursework-01-functional-genetics.md) asks for a new table, a differently sized count sample and a report separating these claims.

## Sources and boundaries

MIT OCW [7.03 Genetics, Fall 2004 calendar](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/calendar/) and [lecture-note index](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/lecture-notes/) are link-only scope/concept references for phage fine structure and mutation/suppressor reasoning. The prose, labels, tables and inputs here are original, developed with substantial AI assistance. No source exercise, diagram or experimental procedure was imported. The reciprocal-recovery and binomial assumptions are stipulated. Detailed phage life cycles, deletion mapping, transposition and molecular recombination mechanisms remain outside this selected reading; the course remains partial and unreviewed.
