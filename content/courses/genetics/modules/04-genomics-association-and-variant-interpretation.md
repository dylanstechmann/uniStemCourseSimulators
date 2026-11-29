# Genomics, association, and variant interpretation

A genome-wide association study (GWAS) tests whether genetic markers covary with a measured trait in a study population. A well-supported association can identify a region worth investigating, but it does not automatically identify the causal variant, explain a mechanism, or predict what will happen to an individual. This lesson uses a synthetic case-control example to connect effect size, uncertainty, population context, and functional evidence.

## Learning objectives

By the end of this lesson, you should be able to:

1. Read an association effect with its uncertainty and population context.
2. Separate statistical association from functional causation.

## Read the effect, not only the p-value

For a binary case-control outcome, a simple 2-by-2 table can summarize the association between a marker and case status. An odds ratio (OR) compares the odds among people with one genotype to the odds among those with another. An OR above 1 means the marker is associated with higher case odds in this sample; it is not a direct measure of absolute probability or risk. For a quantitative trait, a regression coefficient instead describes the expected trait difference per allele under the fitted model and in the model's units.

Consider synthetic counts: among 500 cases, 250 carry a marker allele and 250 do not; among 500 controls, 200 carry it and 300 do not. The estimated OR is (250 × 300)/(250 × 200) = 1.50. A common large-sample standard error for the log OR is sqrt(1/250 + 1/250 + 1/200 + 1/300) ≈ 0.128. The approximate 95% interval is exp(log(1.50) ± 1.96 × 0.128), or about 1.17 to 1.93. Because this interval excludes 1, the synthetic sample is compatible with an association under the simple model. It does not say the marker caused the outcome.

Effect size and uncertainty answer different questions from a p-value. A small p-value can reflect a precisely estimated but modest effect in a large sample. A confidence interval shows the range of effect values reasonably compatible with the model and data; it does not measure the probability that the particular variant is causal. GWAS scan many markers, so the analysis must account for multiple comparisons. A threshold addresses false-positive statistical signals under the chosen testing procedure, not causal mechanism.

## Check population and study context

Association estimates can be distorted if cases and controls differ in ancestry, relatedness, recruitment, or measurement in ways that also correlate with allele frequencies. For example, if two sampled subpopulations differ in both a marker's frequency and the outcome's baseline prevalence, a pooled comparison can show an association even when the marker and outcome are unrelated within each subpopulation. Genetic ancestry and population structure are features of sampled data that require careful modeling; labels alone do not explain biology.

Quality control, appropriate covariates, principal-component or relatedness adjustments, and stratified sensitivity analyses can reduce specific sources of bias. They do not guarantee that every form of confounding has been removed. Replication in an independent, suitably matched cohort helps assess whether the signal is reproducible and whether its effect is similar in the new context. Differences across cohorts can reflect chance, measurement, environment, allele frequency, linkage structure, or genuine context dependence.

## Association points to a region, not necessarily a causal variant

Nearby variants may be inherited together because of linkage disequilibrium (LD). A marker can therefore correlate with a phenotype by tagging a different causal variant on the same haplotype. A significant SNP inside a large LD block supports the conclusion that one or more variants in the region are associated under the study model. It does not, by itself, establish that the reported SNP is causal or that the nearest gene is responsible.

Fine-mapping compares candidate variants using the association data and assumptions about the number of causal signals to form a credible set. A small set narrows the candidates, but each posterior probability is conditional on the model, variant list, and data quality. If the analysis assumes one causal variant when several exist, its ranking can be misleading. The week-14 follow-up lesson develops this step further.

Functional evidence addresses a different layer. A candidate variant may alter expression, splicing, chromatin accessibility, or protein sequence in a particular tissue or cell state. Expression associations and allele-specific measurements can support a molecular consequence but may still point to a linked haplotype. A controlled perturbation of the candidate variant or element, with appropriate controls and a molecular readout, tests whether changing it produces the proposed effect in that model. A perturbation result is strongest when the model matches the biological context and the result is replicated with an independent approach.

## A disciplined interpretation

For a synthetic GWAS result, state the estimated effect and interval, note the study population and model, and say whether the signal replicated. Then identify the region's LD structure and explain what the fine-mapping model can and cannot distinguish. Finally, name the next functional evidence needed to test a proposed mechanism. Keep each claim at its evidence level: association, localization, molecular consequence, and mechanism are related but distinct conclusions.

## Extension: an outcome-coverage audit with unequal evidence

Download the synthetic audit table [outcome-coverage.csv](/api/v1/courses/genetics/resources/labs/outcome-coverage.csv). Every row is invented for this exercise; no row describes a real study, dataset, registry or person. The reference SHA-256 of the distributed CSV is `3b9b41c6a0e7fc5776aaaf136d286d6e3e1b612a467c341db73d68e111fe0741`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Twelve study rows span three invented domains — `metabolic`, `neurodevelopmental` and `hematologic` — with four studies each. A non-empty `recorded_outcome` is a source-recorded finding; an empty one records that no positive finding was recorded. `catalog_row_present` says whether the internal outcome catalog carries a row for the study. `source_reports_absence` marks a source that explicitly reports the outcome as absent or not observed. An empty token is not an explicit negative, and neither is ever a measured zero.

Tally each domain over its full four-study denominator, never over the subset with recorded outcomes:

| Domain | Studies | Recorded outcomes | Fully cataloged | No catalog row | Source-reported absence | Covered share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| metabolic | 4 | 4 | 3 | 1 | 0 | 3/4 (75%) |
| neurodevelopmental | 4 | 2 | 1 | 1 | 2 | 1/4 (25%) |
| hematologic | 4 | 3 | 2 | 1 | 1 | 2/4 (50%) |
| all domains | 12 | 9 | 6 | 3 | 3 | 6/12 (50%) |

"Fully cataloged" means a recorded outcome that also has a catalog row: nine studies record outcomes, and only six of those findings appear in the catalog. The covered share uses the full denominator — 3/4, 1/4, 2/4, and 6/12 overall. A denominator taken over only the nine studies with recorded outcomes would report 6/9 and overstate coverage; the three explicit absences are studies too.

Keep the two flagged categories apart. A recorded finding with no catalog row (G-004, G-006, G-011) is an index gap: the evidence exists and the catalog is incomplete, so the repair is a catalog update. A source-reported absence (G-007, G-008, G-012) is a reported negative result: nothing is missing, and creating a catalog row for an outcome the source says was not observed would misrepresent the evidence. Merging the six flagged rows under one "problem" label would hide that they need two different actions.

### Controlled change

Suppose a curated import repairs the three catalog gaps by adding rows for G-004, G-006 and G-011. Recorded outcomes stay at 9 and explicit absences stay at 3; fully cataloged rises from 6 to 9, and the covered share becomes 4/4, 2/4, 3/4 — 9/12 overall. The three absence rows never move: an explicit negative is not an uncovered finding.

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
