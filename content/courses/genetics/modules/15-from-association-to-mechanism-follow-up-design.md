# From an association signal to a mechanism: designing the follow-up of a locus

A genome-wide association study ends with a list of regions, not a list of causes. Each region may hold dozens of correlated variants, sits in an unknown cell type and may act on a gene that is not the nearest one. This lesson walks through the follow-up that turns a region into a testable mechanism, using a synthetic locus associated with slower wound closure in a synthetic cohort. It computes the quantities that narrow the candidates, names what each kind of evidence can and cannot show, and ends with the design reasoning that the course case asks you to write. Nothing here is a finding about a real gene, a real cohort or any person.

## Learning objectives

By the end of this lesson, you should be able to:

1. Narrow an association signal to a credible set of candidate variants from approximate Bayes factors, assuming a single causal variant.
2. Quantify allele-specific expression in heterozygous samples and state what an imbalance does and does not show.
3. Design a staged follow-up, from cell type to variant-to-gene link to perturbation with rescue, naming the confounders and the claim each stage can support.

## Stage 1: from a region to candidate variants (fine-mapping)

Variants close together are inherited together due to linkage disequilibrium ($r^2$), so the most significant variant in a region need not be causal. **Fine-mapping** asks how the statistical evidence is distributed over the $M$ candidate variants in the region. Under the simplifying assumption that the region contains **exactly one** causal variant with equal prior probability $\pi_i = 1/M$ for each variant, Bayes' rule gives the **posterior inclusion probability** ($\mathrm{PIP}_i$) of variant $i$ directly from its Bayes factor $\mathrm{BF}_i = P(\text{data} \mid \text{variant } i \text{ causal}) / P(\text{data} \mid \text{null})$:

$$
\mathrm{PIP}_i = \frac{\pi_i\,\mathrm{BF}_i}{\sum_{j=1}^{M} \pi_j\,\mathrm{BF}_j} = \frac{\mathrm{BF}_i}{\sum_{j=1}^{M} \mathrm{BF}_j}, \qquad \sum_{i=1}^{M} \mathrm{PIP}_i = 1.
$$

Ordering variants by descending posterior probability $\mathrm{PIP}_{(1)} \ge \mathrm{PIP}_{(2)} \ge \cdots \ge \mathrm{PIP}_{(M)}$, a **$95\%$ credible set** $C_{0.95}$ is the smallest prefix set whose probabilities sum to at least $0.95$:

$$
C_{0.95} = \big\{(1), (2), \dots, (k^*)\big\}, \qquad k^* = \min\left\{ k : \sum_{r=1}^{k} \mathrm{PIP}_{(r)} \ge 0.95 \right\}.
$$

**Synthetic region:** five variants have Bayes factors $600, 300, 60, 30, 10$, summing to $\sum_{j=1}^5 \mathrm{BF}_j = 1000$.

| Variant | Bayes factor | $\mathrm{PIP}_i$ | Cumulative $\mathrm{PIP}$ |
|---|---:|---:|---:|
| V1 | 600 | 0.60 | 0.60 |
| V2 | 300 | 0.30 | 0.90 |
| V3 | 60 | 0.06 | 0.96 |
| V4 | 30 | 0.03 | 0.99 |
| V5 | 10 | 0.01 | 1.00 |

The top variant has $\mathrm{PIP}_1 = 0.60$: it is the best single candidate, yet there is still probability $1 - 0.60 = 0.40$ that the causal variant is another one in the locus. The $95\%$ credible set requires $k^* = 3$ variants ($\mathrm{V1}, \mathrm{V2}, \mathrm{V3}$, cumulative $\mathrm{PIP} = 0.96$). Where variants are in near-perfect linkage disequilibrium ($r^2 \approx 1$), their Bayes factors are almost equal and the credible set expands; association statistics alone cannot separate them. The assumptions matter: if two variants are independently causal, or if the LD reference panel comes from a different ancestry than the GWAS sample, PIPs can be badly miscalibrated.

## Stage 2: which cell type?

A variant that changes gene regulation must sit in a regulatory element that is active in the relevant cell. Overlaying credible-set variants on maps of open chromatin and histone marks from candidate cell types (for example fibroblasts, keratinocytes and immune cells for wound closure) prioritizes cell types. With only a handful of variants, the overlap is weak evidence: it generates a hypothesis to test, and a variant inside an active element in a given cell type does not show that it affects that element's activity.

## Stage 3: allele-specific expression

If a variant acts in *cis*, then in a person heterozygous for it (or for a transcribed variant on the same haplotype) the two copies of the gene should be expressed unequally while sharing the same nucleus, transcription factors and cellular environment. Counting RNA reads $k$ carrying the reference allele out of $n$ total allele-informative reads tests allelic balance against the null $H_0: p_0 = \frac{1}{2}$ via the binomial normal-approximation $z$-statistic:

$$
z = \frac{k - n p_0}{\sqrt{n p_0 (1 - p_0)}} = \frac{k - n/2}{\sqrt{n/4}} = \frac{2k - n}{\sqrt{n}}.
$$

**Synthetic data:** in a heterozygous cell sample, $k = 140$ of $n = 200$ reads carry the reference allele and $n - k = 60$ carry the alternative allele, giving an allelic ratio of $140 / 60 \approx 2.33$ and test statistic:

$$
z = \frac{140 - 100}{\sqrt{200 \times 0.25}} = \frac{40}{\sqrt{50}} \approx 5.66,
$$

far beyond the two-sided $5\%$ critical threshold $|z| = 1.96$.

The caveats are as important as the number. Reads matching the reference genome align more easily than reads with mismatches, pushing counts toward the reference allele even when true expression is $50:50$. Copy-number changes, imprinting and allele-specific DNA methylation also cause imbalance. Controls include sequencing matched genomic DNA from the same cells (where heterozygotes should show $50:50$), aligning to a personalized or allele-aware reference, and testing multiple independent donors. Finally, an imbalance is a property of the haplotype: it shows that something on the haplotype acts in *cis*, not that the lead variant itself is causal.

## Stage 4: testing the variant itself

To test a single variant, change only that base in an otherwise identical cell, ideally by editing each allele in isogenic cells and comparing with independent clones or reagents, a non-targeting control delivered the same way, and a measured effect on the gene's expression (see the perturbation lesson). If the phenotype of interest can be modelled *in vitro*, such as the closure of a scratch in a cell layer, test whether it follows the edit and whether restoring the gene's activity reverses it. A positive result shows that the variant changes the gene's expression and that expression changes the phenotype **in that cell system**. It does not prove the same in the intact tissue of a person.

## What each stage can claim

| Evidence | Supports the claim |
|---|---|
| Association | A region contains one or more variants correlated with the trait |
| Fine-mapping | A short list of candidate variants, each with a probability under stated assumptions |
| Chromatin overlap | A candidate cell type or regulatory element |
| Allele-specific expression | Something on the haplotype acts in cis on the gene |
| Variant editing | The variant changes expression in this cell system |
| Phenotype and rescue | The gene's activity affects the phenotype in this system |

Confounders to name in a design: ancestry and population structure (which can create spurious associations and distort PIPs), differences in cell-type composition between samples, processing batch, and linkage disequilibrium between the candidate and its neighbours.

## Common mistakes

- Treating the top variant of a locus as the proven causal variant.
- Reading a $\mathrm{PIP}$ as certain when its assumptions (one causal variant, matched linkage reference) are not checked.
- Interpreting allele-specific expression without controlling for reference-allele mapping bias.
- Concluding that the lead variant is causal from an imbalance that shows only that the haplotype acts in *cis*.
- Skipping rescue and independent reagents when moving from expression to phenotype.
- Extending a result from one cell system directly to a person.

## Worked example

**Problem.** A second synthetic locus has Bayes factors $90, 60, 30, 15, 5$, and in a heterozygous sample $k = 62$ of $n = 100$ reads carry the reference allele. What are the PIPs, how large is the $95\%$ credible set, and what does the imbalance add?

**Step 1: PIPs.** The Bayes factors sum to $\sum \mathrm{BF}_j = 90 + 60 + 30 + 15 + 5 = 200$, yielding:

$$
\mathrm{PIP} = (0.450,\; 0.300,\; 0.150,\; 0.075,\; 0.025), \qquad \text{Cumulative PIP} = (0.450,\; 0.750,\; 0.900,\; 0.975,\; 1.000).
$$

**Step 2: credible set.** The cumulative $\mathrm{PIP}$ first reaches $0.95$ at $k^* = 4$ variants ($0.975$), so the $95\%$ credible set contains $4$ variants and the top variant's posterior probability is only $0.450$.

**Step 3: imbalance.** Computing the binomial $z$-statistic against $p_0 = 0.5$:

$$
z = \frac{62 - 50}{\sqrt{100 \times 0.25}} = \frac{12}{5} = 2.40,
$$

just beyond $1.96$. With one sample, possible reference bias and no matched DNA control, this is a lead for replication in additional donors, not a final conclusion.

**Step 4: next stages.** Test the $4$ credible variants in the relevant cell type by isogenic editing, with independent clones and rescue, before naming a causal variant.

## Limits of this lesson

All Bayes factors and read counts are synthetic. Single-causal-variant fine-mapping, a normal approximation for read counts and a one-sample imbalance are teaching simplifications; real analyses allow several causal variants, use beta-binomial models for read counts and combine many donors. The lesson summarizes the logic of follow-up studies without reproducing any specific one.
