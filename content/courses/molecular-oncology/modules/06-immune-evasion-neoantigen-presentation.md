# Immune Evasion, Neoantigens & Tumor Immunology

## Learning aims

The immune system can recognize and kill malignant cells, and tumors evolve mechanisms to avoid that recognition. This module builds the arithmetic behind three common claims: that a tumor carries a certain number of predicted neoantigens, that a given effector-to-target ratio kills a certain fraction of targets in a given time, and that a checkpoint or engineered-cell therapy changes that fraction. The aim is to keep prediction, recognition, and killing as separate steps, because conflating them is the most common source of overstatement in cancer immunology.

## Antigens, presentation, and escape

A **neoantigen** is a peptide produced by a tumor-specific alteration and presented on an HLA molecule. Prediction pipelines combine expression, proteasomal processing, peptide-HLA binding affinity, and stability. Each step is uncertain, so a predicted neoantigen is a candidate, not a validated target. Validation requires evidence that a T cell recognizes the peptide in the relevant HLA context.

Tumors escape immune pressure through several routes. They can lose HLA class I expression, impair antigen processing, lose the neoantigen itself, express inhibitory checkpoint ligands, recruit suppressive myeloid or regulatory T cells, or exclude effector cells from the tumor bed. Each mechanism acts at a different step, so a single biomarker rarely captures the whole state.

Checkpoint blockade releases inhibitory signals that limit T-cell activation. It does not create antigen, and it does not kill tumor cells directly. Engineered-cell therapies such as CAR-T cells redirect specificity to a chosen surface antigen and can kill through direct contact. Both approaches depend on target expression, trafficking, and the local microenvironment, and both have toxicity profiles that are outside the scope of this arithmetic module.

## Derivation: neoantigen count and kill fraction

Let $M$ be the number of coding mutations and $p$ the fraction predicted to yield a presented neoantigen. The expected candidate count is

$$
N_{\mathrm{neo}} = M p.
$$

With 3600 coding mutations and $p = 0.015$, the count is $3600 \times 0.015 = 54$ candidates. The number is an expectation; the actual count is a random variable, and the prediction pipeline has false positives and false negatives.

A simple killing model treats effectors and targets as well mixed. Let $k$ be the per-effector per-hour killing rate constant, $E$ the effector-to-target ratio, and $t$ the duration in hours. Under a constant ratio and no target proliferation, the surviving fraction follows

$$
S = e^{-k E t},
$$

so the killed fraction is $1 - e^{-k E t}$. With $k = 0.004$ per effector per hour, $E = 5$, and $t = 24$ hours, the exponent is $0.004 \times 5 \times 24 = 0.48$, and the killed fraction is $1 - e^{-0.48} = 0.3812$, or 38.12 percent.

Solving for the ratio required to reach a target killed fraction $1 - S$ gives

$$
E = -\frac{\ln S}{k t}.
$$

For 90 percent killing, $S = 0.10$, and the required ratio is $-\ln(0.10)/(0.004 \times 24) = 23.99$ effectors per target. That number is a model output, not a dosing recommendation.

## Fully worked example

A synthetic tumor has 3600 coding mutations and a predicted presentation fraction of 1.5 percent, giving 54 candidates. If the presentation fraction were 0.5 percent, the count would be 18; if it were 3 percent, the count would be 108. The linear dependence makes the prediction sensitive to the least certain step in the pipeline.

For killing, $k = 0.004$, $E = 5$, and $t = 24$ hours give 38.12 percent killed. Doubling the effector ratio to 10 raises the exponent to 0.96 and the killed fraction to 61.71 percent. Doubling the duration instead has the same effect, because the exponent depends on the product $E t$. The model therefore predicts that time and ratio are interchangeable, which is a strong assumption that fails when effectors exhaust or targets proliferate.

The required ratio for 90 percent killing at $k = 0.004$ and $t = 24$ hours is 23.99. If $k$ is halved to 0.002, the required ratio doubles to 47.97. A tumor that reduces per-contact killing efficiency therefore needs disproportionately more effectors, which is one quantitative reason why microenvironmental suppression is so consequential.

## Model limits and scope

The neoantigen count assumes independence and a fixed presentation fraction. The kill model assumes well-mixed effectors, a constant ratio, no target proliferation, and a single rate constant. Real tumors are spatially structured, effectors can be exhausted, and target expression can be heterogeneous. A predicted neoantigen is not a validated antigen, and a killing fraction in a model is not a clinical response rate.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No patient immunology, HLA typing, or cell-therapy protocol is included.
