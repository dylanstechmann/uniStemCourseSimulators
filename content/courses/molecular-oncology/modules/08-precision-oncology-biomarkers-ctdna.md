# Precision Oncology, Biomarkers & Circulating Tumor DNA

## Learning aims

Precision oncology matches treatment to a tumor's molecular features. That matching depends on biomarkers, and biomarkers depend on test performance, prevalence, and pre-analytical handling. This module quantifies the two quantities that most often decide whether a biomarker is useful in a given setting: the positive and negative predictive values, and the expected number of mutant molecules in a circulating tumor DNA sample. It also defines tumor mutational burden and explains why panel size matters.

## Sensitivity, specificity, and the prevalence trap

**Sensitivity** is the probability that a test is positive when the condition is present. **Specificity** is the probability that a test is negative when the condition is absent. Both are properties of the test and the population in which it was validated, but they do not by themselves tell a clinician what a positive result means for a particular patient. That is the role of the predictive values.

The **positive predictive value** (PPV) is the probability that the condition is present given a positive test. It depends on prevalence: when the condition is rare, most positive results are false positives even for a test with high specificity. The **negative predictive value** (NPV) is the probability that the condition is absent given a negative test. It also depends on prevalence, but in the opposite direction.

Circulating tumor DNA (ctDNA) adds a sampling problem. A plasma sample contains cell-free DNA from many tissues, and the tumor-derived fraction can be very small. The number of mutant molecules available for detection depends on the amount of cell-free DNA, the variant allele fraction, and the number of genome equivalents in the sample. A negative result can therefore reflect absence of the variant or simply insufficient molecules.

## Derivation: predictive values and mutant copies

Let $\pi$ be prevalence, $\mathrm{Se}$ sensitivity, and $\mathrm{Sp}$ specificity. For a hypothetical cohort of size $N$, the expected counts are:

$$
TP = N\pi\,\mathrm{Se}, \qquad FN = N\pi(1-\mathrm{Se}),
$$
$$
FP = N(1-\pi)(1-\mathrm{Sp}), \qquad TN = N(1-\pi)\mathrm{Sp}.
$$

The predictive values follow:

$$
\mathrm{PPV} = \frac{TP}{TP+FP}, \qquad \mathrm{NPV} = \frac{TN}{TN+FN}.
$$

With $\pi = 0.02$, $\mathrm{Se} = 0.80$, and $\mathrm{Sp} = 0.95$, the PPV is

$$
\mathrm{PPV} = \frac{0.02 \times 0.80}{0.02 \times 0.80 + 0.98 \times 0.05} = 0.2462,
$$

or 24.62 percent, while the NPV is 99.57 percent. The same test in a 20 percent prevalence setting has a PPV of 80.0 percent, because the ratio of true positives to false positives changes dramatically. The test did not improve; the population changed.

For ctDNA, let $W$ be the mass of cell-free DNA in nanograms, $g = 3.3$ picograms the mass of one haploid genome equivalent, and $v$ the variant allele fraction. The expected number of mutant copies is

$$
n_{\mathrm{mut}} = \frac{W}{g} v.
$$

With $W = 30$ nanograms and $v = 0.005$, the number of genome equivalents is about 9091, and the expected mutant copies are 45.45. At $v = 0.0005$, the expected count falls to 4.55, which is below many detection thresholds. The calculation assumes that the variant is heterozygous in tumor cells and that the tumor fraction equals the variant allele fraction, both of which can fail.

## Fully worked example

A synthetic screening test has 2 percent prevalence, 0.80 sensitivity, and 0.95 specificity. The PPV is 24.62 percent and the NPV is 99.57 percent. In a 5 percent prevalence setting with the same sensitivity and specificity, the PPV rises to 45.71 percent. In a 20 percent setting it rises to 80.0 percent. Reporting a PPV without its prevalence is therefore incomplete.

A panel with 240 nonsynonymous mutations over 30 megabases has a TMB of 8.0 mutations per megabase. A whole-exome estimate from the same tumor might be different because the callable region and the variant classes differ. TMB is a panel-specific summary and should be reported with the panel, the callable size, and the inclusion criteria.

For ctDNA, 30 nanograms at 0.5 percent allele fraction gives 45.45 expected mutant copies. At 0.1 percent, the expected count is 9.09, and at 0.05 percent it is 4.55. The steep decline shows why a negative ctDNA result at low tumor fraction is weak evidence of absence. Increasing the input mass to 60 nanograms doubles the expected count, which is one reason plasma volume and extraction efficiency matter.

## Model limits and scope

Predictive values assume that sensitivity and specificity are constant across the population, which is often false when spectrum effects or comorbidities change test behavior. The ctDNA calculation assumes a single diploid genome equivalent mass and a variant allele fraction equal to the tumor fraction; aneuploidy, copy-number changes, and clonal hematopoiesis all violate that assumption. TMB is assay-dependent and is not a universal biomarker.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No patient sample, assay protocol, or clinical decision rule is included.
