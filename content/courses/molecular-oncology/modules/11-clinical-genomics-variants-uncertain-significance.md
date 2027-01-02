# Clinical Cancer Genomics & Variants of Uncertain Significance

## Learning aims

Clinical cancer genomics turns sequencing reads into variant calls and variant calls into interpretations. The path is full of thresholds: allele fraction, read depth, strand bias, population frequency, functional evidence, and segregation. This module quantifies the first steps — variant allele fraction, the read depth needed to observe a specified number of alternate reads, and a Bayesian update from prior odds and a likelihood ratio — and then explains why a numerically intermediate posterior often remains a **variant of uncertain significance** (VUS).

## From reads to interpretations

A sequencing assay reports the number of reads supporting the alternate allele and the total depth at a locus. The ratio is the variant allele fraction. In a diploid germline sample, a heterozygous variant is expected near 0.5; in a tumor sample, the fraction depends on tumor purity, copy number, and clonal structure. A low fraction can reflect a subclonal variant, a dilute tumor sample, or an artifact.

Classification frameworks combine evidence into categories such as pathogenic, likely pathogenic, uncertain, likely benign, and benign. The categories are not a continuous probability, but they can be informed by a Bayesian calculation. A prior probability reflects the expected frequency of pathogenic variants in the gene and context; a likelihood ratio summarizes how much the observed evidence favors pathogenicity over benignity. The posterior is then converted back to a probability.

A VUS is not a synonym for "probably benign" or "probably pathogenic." It means the evidence is insufficient to classify. Reporting a VUS as actionable because it lies in a cancer gene is a category error. Actionability depends on the gene, the variant, the tumor type, and the available evidence, not on the gene name alone.

## Derivation: allele fraction, depth, and posterior odds

Let $a$ be alternate reads and $d$ total depth. The variant allele fraction is

$$
\mathrm{VAF} = \frac{a}{d}.
$$

With 42 alternate reads at depth 600, the fraction is $42/600 = 0.07$, or 7.0 percent. To observe at least $n$ alternate reads at a fraction $v$, the required depth is approximately

$$
d \approx \frac{n}{v}.
$$

For $n = 5$ and $v = 0.01$, the required depth is 500 reads. The approximation ignores sampling variability; a more complete treatment uses the binomial or beta-binomial distribution to compute the probability of observing at least $n$ reads.

For the Bayesian update, let $p$ be the prior probability of pathogenicity and $\mathrm{LR}$ the likelihood ratio of the evidence. Prior odds are $p/(1-p)$. Multiplying by the likelihood ratio gives posterior odds, and converting back to a probability gives

$$
P(\text{pathogenic} \mid \text{evidence}) = \frac{p\,\mathrm{LR}}{p\,\mathrm{LR} + 1 - p}.
$$

With $p = 0.10$ and $\mathrm{LR} = 8$, the posterior is

$$
\frac{0.10 \times 8}{0.10 \times 8 + 1 - 0.10} = \frac{0.80}{0.90 + 0.80} = 0.4706,
$$

or 47.06 percent. That posterior is close to one half: the evidence has moved the probability substantially but has not crossed a strong pathogenic threshold. A second variant with prior 0.20 and likelihood ratio 5 gives 55.56 percent, still in the uncertain range under most frameworks.

## Fully worked example

A synthetic variant has 42 alternate reads at depth 600, a prior of 0.10, and a likelihood ratio of 8. The allele fraction is 7.0 percent and the posterior is 47.06 percent. The appropriate summary is a VUS with the quantitative evidence stated, not a pathogenic call.

If the depth were 200 instead of 600, the same 42 alternate reads would give a 21.0 percent allele fraction, which is more consistent with a heterozygous germline variant. If the depth were 1200, the fraction would be 3.5 percent, which could suggest a subclonal tumor variant or a dilute sample. The same read count therefore supports different interpretations depending on depth and context.

For depth planning, 5 alternate reads at 1 percent require about 500 total reads. At 0.5 percent, the requirement rises to 1000 reads. At 0.1 percent, it rises to 5000 reads. The inverse relationship is the reason low-fraction detection is expensive.

## Model limits and scope

The allele fraction is a ratio of reads, not a measurement of tumor biology. Read mapping, duplication, and sequencing error can distort it. The depth approximation ignores randomness, and the Bayesian update assumes that the prior and likelihood ratio are well calibrated. Classification frameworks are more structured than a single likelihood ratio, and they require evidence review by qualified professionals.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No patient sequencing data, variant report, or clinical interpretation is included.
