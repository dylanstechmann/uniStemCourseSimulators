# Chromatin, Epigenetic Silencing & Transcriptional Dependencies

## Learning aims

Cancer cells do not only mutate DNA; they also reorganize the chromatin that decides which genes are available. Promoter DNA methylation, histone modification, nucleosome positioning, and enhancer activity can silence tumor suppressors, activate oncogenes, and create dependencies on chromatin-modifying enzymes. This module introduces the quantitative descriptions used in cancer epigenetics: methylation beta values, Hill-style repression of expression, and fold changes relative to an unmethylated state. It then connects those descriptions to writers, erasers, readers, and the limits of chromatin-directed therapy.

## Methylation, histones, and enhancer architecture

In mammals, cytosine methylation at CpG dinucleotides is deposited by DNMT3A and DNMT3B and maintained by DNMT1 during replication. Dense CpG islands at promoters are usually unmethylated in normal cells, while intergenic repeats are heavily methylated. Cancer genomes often show focal hypermethylation of CpG island promoters and global hypomethylation of repetitive regions. A hypermethylated promoter can silence a tumor suppressor without any change in its coding sequence, which is why methylation is sometimes called a second hit.

Histone modifications add another layer. Acetylation neutralizes lysine charge and is associated with open chromatin; methylation can be activating or repressive depending on the residue and the number of methyl groups. Writers add marks, erasers remove them, and readers interpret them. Enhancer hijacking occurs when a structural rearrangement moves a strong enhancer next to an oncogene, producing overexpression without amplification or mutation. Super-enhancers can concentrate transcriptional machinery at key oncogenes, creating a dependency that small molecules can exploit.

Chromatin states are plastic. A silenced promoter can be re-expressed after drug treatment, and a cell can switch between states without a new DNA mutation. That plasticity is both a therapeutic opportunity and a resistance mechanism. It also means that a single methylation measurement is a snapshot, not a permanent property of the lineage.

## Derivation: beta values, repression, and fold change

An array probe reports methylated signal $M$ and unmethylated signal $U$. The stabilized beta value is

$$
\beta = \frac{M}{M + U + \alpha},
$$

where $\alpha$ is a positive offset that prevents division by zero and damps small-signal noise. With $M = 1800$, $U = 600$ and $\alpha = 100$, the beta value is

$$
\beta = \frac{1800}{1800 + 600 + 100} = 0.72.
$$

Beta values lie between zero and one, but their variance is not constant: probes near zero or one have much smaller variance than probes near one half. The logit transform, or $M$-value, is often used for differential analysis because it stabilizes that variance.

For a simple repression model, let $m$ be the methylation fraction at a promoter, $K$ the half-repression constant, and $n$ the Hill coefficient. The expressed fraction is

$$
f_{\mathrm{expr}} = \frac{1}{1 + (m/K)^n}.
$$

With $m = 0.80$, $K = 0.40$ and $n = 2$, the ratio is 2, the squared ratio is 4, and the expressed fraction is $1/(1+4) = 0.20$, or 20.0 percent. The repression fold relative to the unmethylated state is the reciprocal:

$$
\text{fold} = 1 + (m/K)^n = 5.0.
$$

The Hill form is a phenomenological fit, not a mechanism. A value of $n$ greater than one indicates cooperativity in the fitted response, but it does not identify which proteins cooperate.

## Fully worked example

A synthetic promoter has methylation 0.80, half-repression constant 0.40, and Hill coefficient 2. The expressed fraction is 20.0 percent, and the repression fold is 5.0. If methylation falls to 0.40, the ratio is 1, the expressed fraction is 50.0 percent, and the fold is 2.0. The model therefore predicts a large expression change for a modest methylation change near the half-repression point, which is why small assay errors matter most in that range.

A second calculation illustrates the beta value. A probe with methylated signal 1800, unmethylated signal 600, and offset 100 has beta 0.72. If the offset were omitted, the value would be $1800/2400 = 0.75$; the offset shifts the estimate toward one half and reduces the influence of very small signals. Neither value is "the true methylation"; both are summaries of an assay with its own calibration.

A dependency example uses the same logic at the pathway level. If a tumor has silenced a DNA-repair gene by promoter methylation, it may become dependent on a parallel repair pathway. Inhibiting that parallel pathway is synthetic lethality: the combination of two defects is lethal even though either defect alone is tolerated. The arithmetic is a viability comparison across genotypes, not a methylation formula, but the underlying logic is the same dose-threshold reasoning.

## Model limits and scope

Beta values are assay-specific and are not directly comparable across platforms without normalization. The Hill repression model ignores chromatin heterogeneity, allele-specific effects, and feedback. A correlation between methylation and expression does not establish that methylation caused the expression change. Chromatin-directed drugs often have multiple targets, and a response in one model does not establish a class effect.

All promoters, probes, and values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No wet-lab methylation protocol or clinical assay is included.
