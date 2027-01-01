# Real-Time PCR and RT-qPCR

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a clinical quantification. No physical wet-lab execution is claimed.

Real-time PCR measures product accumulation during each cycle, so the cycle at which the signal crosses a threshold ($C_q$) becomes the primary observation. Quantification depends on a calibration model, on amplification efficiency and on controls that separate target signal from contamination and from reverse-transcription artefacts. A $C_q$ without its standard curve, efficiency and control results is an incomplete measurement.

## Learning objectives

By the end of this lesson you should be able to:

1. Estimate amplification efficiency from a standard-curve slope and interpret its deviation from 100%.
2. Convert a mass of double-stranded DNA into a copy number for a stated amplicon length.
3. Calculate a relative fold change from $\Delta\Delta C_q$ and explain how efficiency correction changes it.
4. Interpret melt curves, no-template controls and no-reverse-transcriptase controls.
5. Apply MIQE-style reporting expectations to a synthetic qPCR experiment.

## Efficiency and the standard curve

A tenfold dilution series should produce a constant $C_q$ increment when amplification is perfectly efficient. The slope $s$ of $C_q$ against $\log_{10}(\text{quantity})$ is related to efficiency $E$ by

$$
E = 10^{-1/s} - 1, \qquad \text{percent efficiency} = 100E.
$$

A slope of $-3.32$ gives $E \approx 1.00$, or 100%. A slope of $-3.45$ gives $E \approx 0.949$, or about 94.9%. A shallower slope indicates higher efficiency; a steeper slope indicates lower efficiency. The standard curve should bracket the unknown, use independent dilutions and include replicates.

Efficiency is not a fixed property of a primer pair. Inhibitors, poor pipetting, degraded template, primer-dimers and competition can all change it. Report the slope, the $R^2$, the dynamic range and the efficiency, not only the $C_q$.

## Copy number and relative quantification

For double-stranded DNA of length $L$ base pairs and concentration $C$ in nanograms per microlitre, the copy number per microlitre is approximately

$$
N = \frac{C \times 6.022 \times 10^{23}}{L \times 660 \times 10^{9}},
$$

where 660 g mol⁻¹ is the average molar mass of a base pair and $10^9$ converts nanograms to grams. The formula assumes a pure double-stranded template of the stated length; it is an estimate, not a replacement for a calibrated standard.

Relative quantification compares a target with a reference gene. With equal efficiencies, the fold change is $2^{-\Delta\Delta C_q}$. With efficiency $E$, the efficiency-corrected form is $(1+E)^{-\Delta\Delta C_q}$. If the target and reference efficiencies differ materially, the simple $2^{-\Delta\Delta C_q}$ model is not appropriate without validation.

## Controls and melt curves

A no-template control (NTC) should not amplify. A late, low-level NTC signal can indicate contamination or primer-dimers; a strong NTC signal invalidates the run. A no-reverse-transcriptase control checks whether a signal in an RNA assay comes from residual DNA. A positive control checks the reagents and the thermal programme, and a reference gene checks the RNA input and reverse-transcription step.

A melt curve distinguishes products by their melting behaviour. A single sharp peak supports a single product; a broad or multi-peak curve suggests non-specific amplification or primer-dimers. The melt curve does not prove sequence identity, and a single peak does not prove that the product is the intended target.

## Fully worked example

A standard curve has slope $-3.45$. Then $E = 10^{-1/(-3.45)} - 1 = 10^{0.2899} - 1 \approx 0.949$, so the efficiency is **94.9%**. If a treated sample has $\Delta C_q = 2.0$ and the control has $\Delta C_q = 0.5$, then $\Delta\Delta C_q = 1.5$ and the uncorrected fold change is $2^{-1.5} \approx 0.354$, a decrease to about **35%** of the control. Efficiency correction with $E=0.949$ gives $(1.949)^{-1.5} \approx 0.365$, or about **37%**, which is close but not identical; report the model you used.

A **10 ng/µL** double-stranded DNA sample with a **500 bp** amplicon has approximately $1.82 \times 10^{10}$ copies per microlitre. A 1:100 dilution therefore contains about $1.82 \times 10^{8}$ copies per microlitre before any aliquot volume is applied.

## Common mistakes

- Reporting $C_q$ without the standard curve, efficiency or $R^2$.
- Using a standard curve that does not bracket the unknown.
- Applying $2^{-\Delta\Delta C_q}$ when target and reference efficiencies differ.
- Ignoring a late NTC signal or a no-RT signal.
- Treating a single melt peak as sequence confirmation.
- Forgetting that copy-number estimates depend on amplicon length and template purity.

## Limits

The slopes, efficiencies, concentrations and fold changes are synthetic teaching values. This lesson does not validate a qPCR instrument, a primer pair, a reference gene or a clinical cutoff. MIQE-style reporting is introduced as a documentation standard, not as a claim that this package satisfies it. Real quantification follows the laboratory's validated assay, calibration and quality-control procedures. Lesson 7 develops contamination control, and Lesson 8 develops validation and limits of detection.

## Sources

The MIQE guidelines are a link-only reference for efficiency, standard-curve and reporting expectations. MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for real-time PCR laboratory practice. NIST/SEMATECH's e-Handbook is a link-only reference for the measurement-variation language used in the interpretation. No source text, table or figure is reproduced.
