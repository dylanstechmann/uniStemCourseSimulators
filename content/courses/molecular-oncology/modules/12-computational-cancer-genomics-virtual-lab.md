# Computational Cancer Genomics & the Virtual Response Lab

## Learning aims

Cancer genomics is computational as well as biological. Expression tables, mutation calls, copy-number segments, and clinical annotations must be normalized, filtered, and modeled before any biological claim is possible. This module covers three operations that appear in almost every analysis: counts-per-million normalization, log2 fold change, and Benjamini-Hochberg false-discovery control. It then applies them to a synthetic two-table virtual lab and records the data-hygiene decisions that determine whether the result is reproducible.

## Normalization, effect size, and multiple testing

Sequencing depth varies across libraries. A gene with 2500 counts in a 50-million-read library is not directly comparable to the same gene with 2500 counts in a 20-million-read library. Counts-per-million normalization divides each count by the library size in millions, producing a value that is comparable across libraries of different depth. It does not correct for gene length or composition, so it is not the same as TPM or FPKM.

A fold change compares two group means. The log2 transform makes equal multiplicative changes symmetric: a doubling is +1 and a halving is -1. That symmetry is convenient for visualization and for linear models. A log2 fold change of 2.0 means a fourfold increase; a value of -2.0 means a fourfold decrease.

Multiple testing is unavoidable when thousands of genes are tested. The Benjamini-Hochberg procedure controls the false discovery rate by ranking p-values and comparing each to a threshold that depends on its rank and the number of tests. The adjusted value, or q-value, estimates the expected proportion of false discoveries among the calls at that threshold. A q-value of 0.1333 does not mean that the gene has a 13.33 percent chance of being false; it means that about 13 percent of calls at that threshold are expected to be false.

Batch effects and missing data are the two most common reasons a computational result does not replicate. Batch effects arise when samples are processed in groups that differ systematically. Randomization and batch-aware models reduce the risk. Missing data must be recorded as missing, not silently replaced with zero, because zero is a real measurement in expression data.

## Derivation: CPM, log2 fold change, and BH q-value

For a gene with $c$ counts in a library of $L$ million reads, counts per million are

$$
\mathrm{CPM} = \frac{c}{L}.
$$

With $c = 2500$ and $L = 50$ million, the CPM is $2500/50 = 50.0$. For a tumor mean $T$ and normal mean $N$, the log2 fold change is

$$
\ell = \log_2\!\left(\frac{T}{N}\right).
$$

With $T = 1200$ and $N = 300$, the ratio is 4 and $\ell = 2.0$. The log2 scale compresses large ratios: a ratio of 100 is 6.64, and a ratio of 1000 is 9.97.

For Benjamini-Hochberg, sort the $m$ p-values in ascending order and let $r$ be the rank of a test. The adjusted value is

$$
q_{(r)} = \min_{j \ge r}\left(\frac{m\,p_{(j)}}{j}\right).
$$

For a single test at rank 30 of 10000 with $p = 0.0004$, the unadjusted ratio is $0.0004 \times 10000/30 = 0.1333$. The monotone minimum step can only reduce the value, so the reported q-value is at most 0.1333. A threshold of 0.05 would not call this gene significant on its own.

## Fully worked example

The synthetic response table contains vehicle and treated samples with raw counts and library sizes. For V1, $2600/50 = 52$ CPM; for V2, $2400/50 = 48$ CPM; for V3, $2500/50 = 50$ CPM. The vehicle mean is 50.0 CPM. For T1, $10000/50 = 200$ CPM; for T2, $12000/50 = 240$ CPM; for T3, $9000/50 = 180$ CPM. The treated mean is 206.67 CPM, and the log2 fold change is about 2.05.

The table also contains a vehicle sample with a blank count and a treated sample flagged for low library complexity. The blank remains missing and is excluded from the mean. The flagged sample is quarantined from the primary comparison and the exclusion is reported. A pipeline that zero-fills the blank or rescales the flagged sample would produce a different and less defensible result.

The biomarker contingency table is analyzed separately. At 2 percent prevalence, 0.80 sensitivity, and 0.95 specificity, the PPV is 24.62 percent. At 20 percent prevalence the PPV is 80.0 percent. The table must therefore be interpreted with its prevalence, not transported to a new setting without recalculation.

## Model limits and scope

CPM does not correct for gene length or RNA composition. Log2 fold changes are unstable when the denominator is near zero. Benjamini-Hochberg assumes independence or positive dependence among tests, which is often violated in gene-expression data. Batch correction can remove real biological signal if the design is confounded. Missing data handling changes the effective sample size and must be reported.

All tables and values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No patient or cell-line dataset is included or required.
