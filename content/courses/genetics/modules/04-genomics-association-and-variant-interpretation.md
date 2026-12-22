# Genomics, association, and variant interpretation

A genome-wide association study (GWAS) tests whether genetic markers covary with a measured trait in a study population. A well-supported association can identify a region worth investigating, but it does not automatically identify the causal variant, explain a mechanism, or predict what will happen to an individual. This lesson uses a synthetic case-control example to connect effect size, uncertainty, population context, and functional evidence.

## Learning objectives

By the end of this lesson, you should be able to:

1. Read an association effect with its uncertainty and population context.
2. Separate statistical association from functional causation.

## Read the effect, not only the p-value

For a binary case-control outcome, a $2 \times 2$ contingency table summarizes marker carrier counts $(a, b)$ among cases and $(c, d)$ among controls:

$$
\widehat{\mathrm{OR}} = \frac{a / b}{c / d} = \frac{ad}{bc}.
$$

An odds ratio ($\mathrm{OR}$) compares the odds among people with one genotype to the odds among those with another. An $\mathrm{OR} > 1$ means the marker is associated with higher case odds in this sample; it is not a direct measure of absolute probability or risk. For a quantitative trait $Y$ regressed on allele dosage $G \in \{0, 1, 2\}$ with covariates $\mathbf{X}$, a linear model $Y = \beta_0 + \beta_G G + \boldsymbol{\gamma}^\top \mathbf{X} + \varepsilon$ estimates $\hat{\beta}_G$, the expected trait difference per allele copy in the trait's units.

Consider synthetic counts: among $500$ cases, $a = 250$ carry a marker allele and $b = 250$ do not; among $500$ controls, $c = 200$ carry it and $d = 300$ do not. Using Woolf's large-sample variance on the natural log scale, $\mathrm{Var}(\ln \widehat{\mathrm{OR}}) \approx \frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{1}{d}$, we obtain:

$$
\begin{aligned}
\widehat{\mathrm{OR}} &= \frac{250 \times 300}{250 \times 200} = 1.50, \\
\mathrm{SE}(\ln \widehat{\mathrm{OR}}) &= \sqrt{\frac{1}{250} + \frac{1}{250} + \frac{1}{200} + \frac{1}{300}} = \sqrt{0.01633} \approx 0.1278.
\end{aligned}
$$

Exponentiating the symmetric log-scale $95\%$ confidence interval $\ln \widehat{\mathrm{OR}} \pm 1.96\,\mathrm{SE}(\ln \widehat{\mathrm{OR}})$ yields the approximate 95% interval on the odds-ratio scale:

$$
\mathrm{CI}_{95\%}(\mathrm{OR}) = \exp\!\Big(\ln(1.50) \pm 1.96 \times 0.1278\Big) \approx \big[\,1.17,\; 1.93\,\big].
$$

Because this interval excludes the null value $\mathrm{OR} = 1$, the synthetic sample is compatible with an association under the simple model. It does not say the marker caused the outcome.

Effect size and uncertainty answer different questions from a $p$-value. A small $p$-value can reflect a precisely estimated but modest effect in a large sample. A confidence interval shows the range of effect values reasonably compatible with the model and data; it does not measure the probability that the particular variant is causal. GWAS scan $M \sim 10^6$ markers simultaneously, so the analysis must account for multiple comparisons (for example, the conventional genome-wide significance threshold $p < 5 \times 10^{-8}$, corresponding to a Bonferroni correction of $\alpha = 0.05$ over roughly $10^6$ effectively independent common tests). A threshold addresses false-positive statistical signals under the chosen testing procedure, not causal mechanism.

## Check population and study context

Association estimates can be distorted if cases and controls differ in ancestry, relatedness, recruitment, or measurement in ways that also correlate with allele frequencies. For example, if two sampled subpopulations differ in both a marker's frequency and the outcome's baseline prevalence, a pooled comparison can show an association even when the marker and outcome are unrelated within each subpopulation. Genetic ancestry and population structure are features of sampled data that require careful modeling; labels alone do not explain biology.

Quality control, appropriate covariates, principal-component or relatedness adjustments, and stratified sensitivity analyses can reduce specific sources of bias. They do not guarantee that every form of confounding has been removed. Replication in an independent, suitably matched cohort helps assess whether the signal is reproducible and whether its effect is similar in the new context. Differences across cohorts can reflect chance, measurement, environment, allele frequency, linkage structure, or genuine context dependence.

## Association points to a region, not necessarily a causal variant

Nearby variants may be inherited together because of linkage disequilibrium (LD). For two biallelic loci with alleles $A/a$ (frequency $p_A$) and $B/b$ (frequency $p_B$) and haplotype frequency $p_{AB}$, the covariance measure of linkage disequilibrium $D$ and the squared allelic correlation $r^2$ are defined by:

$$
D = p_{AB} - p_A p_B, \qquad r^2 = \frac{D^2}{p_A(1 - p_A)\,p_B(1 - p_B)} \in [0, 1].
$$

Under random mating without selection, recombination at rate $c$ between the two loci erodes disequilibrium geometrically each generation according to $D_t = (1 - c)^t D_0$, leaving tight local blocks where $c$ is very small. When a tag marker is correlated with a true causal variant at squared correlation $r^2$, the marker's expected GWAS association test statistic scales in proportion to $r^2$ (specifically, $\mathbb{E}[\chi^2_{\text{tag}}] \approx r^2\,\mathbb{E}[\chi^2_{\text{causal}}]$). A marker can therefore correlate strongly with a phenotype by tagging a different causal variant on the same haplotype. A significant SNP inside a large LD block supports the conclusion that one or more variants in the region are associated under the study model. It does not, by itself, establish that the reported SNP is causal or that the nearest gene is responsible.

Fine-mapping compares candidate variants using the association data and assumptions about the number of causal signals to form a credible set. A small set narrows the candidates, but each posterior probability is conditional on the model, variant list, and data quality. If the analysis assumes one causal variant when several exist, its ranking can be misleading. The week-14 follow-up lesson develops this step further.

Functional evidence addresses a different layer. A candidate variant may alter expression, splicing, chromatin accessibility, or protein sequence in a particular tissue or cell state. Expression associations and allele-specific measurements can support a molecular consequence but may still point to a linked haplotype. A controlled perturbation of the candidate variant or element, with appropriate controls and a molecular readout, tests whether changing it produces the proposed effect in that model. A perturbation result is strongest when the model matches the biological context and the result is replicated with an independent approach.

## A disciplined interpretation

For a synthetic GWAS result, state the estimated effect and interval, note the study population and model, and say whether the signal replicated. Then identify the region's LD structure ($D$ and $r^2$) and explain what the fine-mapping model can and cannot distinguish. Finally, name the next functional evidence needed to test a proposed mechanism. Keep each claim at its evidence level: association, localization, molecular consequence, and mechanism are related but distinct conclusions.

## Extension: an outcome-coverage audit with unequal evidence

Download the synthetic audit table [outcome-coverage.csv](/api/v1/courses/genetics/resources/labs/outcome-coverage.csv). Every row is invented for this exercise; no row describes a real study, dataset, registry or person. The reference SHA-256 of the distributed CSV is `3b9b41c6a0e7fc5776aaaf136d286d6e3e1b612a467c341db73d68e111fe0741`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Twelve study rows span three invented domains — `metabolic`, `neurodevelopmental` and `hematologic` — with four studies each. A non-empty `recorded_outcome` is a source-recorded finding; an empty one records that no positive finding was recorded. `catalog_row_present` says whether the internal outcome catalog carries a row for the study. `source_reports_absence` marks a source that explicitly reports the outcome as absent or not observed. An empty token is not an explicit negative, and neither is ever a measured zero.

For each domain $d$ with total study count $N_d$, recorded-outcome count $R_d$, fully cataloged count $C_d$, catalog-gap count $G_d = R_d - C_d$, and source-reported absence count $A_d = N_d - R_d$, the full-denominator covered share satisfies the partition identity:

$$
N_d = C_d + G_d + A_d, \qquad \text{Covered share}_d = \frac{C_d}{N_d} \le \frac{C_d}{R_d}.
$$

Tally each domain over its full four-study denominator, never over the subset with recorded outcomes:

| Domain | Studies | Recorded outcomes | Fully cataloged | No catalog row | Source-reported absence | Covered share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| metabolic | 4 | 4 | 3 | 1 | 0 | 3/4 (75%) |
| neurodevelopmental | 4 | 2 | 1 | 1 | 2 | 1/4 (25%) |
| hematologic | 4 | 3 | 2 | 1 | 1 | 2/4 (50%) |
| all domains | 12 | 9 | 6 | 3 | 3 | 6/12 (50%) |

"Fully cataloged" means a recorded outcome that also has a catalog row: nine studies record outcomes, and only six of those findings appear in the catalog. The covered share uses the full denominator — 3/4, 1/4, 2/4, and 6/12 overall. A denominator taken over only the nine studies with recorded outcomes would report 6/9 ($66.7\%$) and overstate coverage; the three explicit absences are studies too.

Keep the two flagged categories apart. A recorded finding with no catalog row (G-004, G-006, G-011) is an index gap: the evidence exists and the catalog is incomplete, so the repair is a catalog update. A source-reported absence (G-007, G-008, G-012) is a reported negative result: nothing is missing, and creating a catalog row for an outcome the source says was not observed would misrepresent the evidence. Merging the six flagged rows under one "problem" label would hide that they need two different actions.

### Controlled change

Suppose a curated import repairs the three catalog gaps by adding rows for G-004, G-006 and G-011 ($G_d \to 0$, $C_d \to R_d$). Recorded outcomes stay at 9 and explicit absences stay at 3; fully cataloged rises from 6 to 9, and the covered share becomes 4/4, 2/4, 3/4 — 9/12 overall ($75\%$). The three absence rows never move: an explicit negative is not an uncovered finding.

### Self-check

Report, per domain and overall: the study count, recorded outcomes, fully cataloged findings, catalog gaps, explicit absences, and the covered share over full denominators; then the repaired-catalog branch with its changed and unchanged tallies. Use "0" or "none" explicitly rather than leaving a cell blank.

This is a descriptive audit of an invented table. It carries no odds ratios, p-values, population inference or clinical interpretation, and it says nothing about any real study, person or registry. The [association lab](../labs/01-association-study-and-population-structure.md) develops the study-level analysis; this extension audits only whether an evidence index describes its sources honestly. The [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) keeps the covered denominator explicit ([statistics-9](#/course/statistics/lesson/statistics-9)), and the [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) separates an empty token from an explicit zero at the parsing boundary ([programming-8](#/course/programming/lesson/programming-8)). These are separate synthetic exercises and no data crosses between them.

## Common reasoning errors

- Treating statistical significance as a measure of importance or proof of causality.
- Interpreting an odds ratio as an absolute probability or as the effect of changing the allele.
- Naming the nearest gene as causal without variant-level or functional evidence.
- Ignoring ancestry differences, relatedness, recruitment, or multiple comparisons.
- Assuming replication proves mechanism or that a result transfers unchanged to a different population or tissue.
- Calling a credible set a list of proven causal variants rather than candidates under a specified model.

## Limits of this lesson

All counts are synthetic and have no clinical meaning. The simple OR interval assumes independent observations and a large-sample approximation; real GWAS analyses require models suited to their design, covariates, and sampling. Association and functional evidence can each be biased or context-specific. This lesson does not interpret anyone's genetic data, estimate anyone's risk, recommend treatment, or provide medical advice. The course remains partial, unreviewed, formative-only, and not evidence of semester equivalence.
