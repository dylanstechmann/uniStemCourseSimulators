# Cumulative Synthesis: An Integrated Molecular Workflow Audit

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a release decision. No physical wet-lab execution is claimed.

A molecular result is the product of connected steps: sample handling, extraction, quantitation, amplification, sequencing or detection, analysis and records. A failure at any step can look like a failure at another. The purpose of this cumulative lesson is to audit the whole chain, not to re-teach each technique. The audit asks whether the evidence supports the intended claim, whether the controls are adequate and whether the record can reconstruct the work.

## Learning objectives

By the end of this lesson you should be able to:

1. Combine yield, purity, amplification efficiency, library quality, coverage and control evidence into one decision.
2. Identify which single observation most strongly limits a synthetic workflow.
3. Distinguish a sample-specific failure from a system-level failure.
4. Calculate a yield, an efficiency-corrected fold change and a recovery in an integrated scenario.
5. Specify a bounded release, rework or rejection decision with the evidence that supports it.

## The audit frame

A defensible audit has four layers. The **materials** layer checks sample identity, consent or approval, storage and chain of custody. The **measurement** layer checks concentration, purity, integrity and instrument status. The **analytical** layer checks amplification efficiency, controls, library quality, coverage and analysis settings. The **record** layer checks attribution, raw data, deviations and approval. A failure at a lower layer cannot be repaired by a better result at a higher layer.

For a synthetic audit, use explicit acceptance windows. Examples include a UV concentration window, an $A_{260}/A_{280}$ window, an $A_{260}/A_{230}$ window, a qPCR efficiency window, a library molarity minimum, a coverage minimum and a no-template-control limit. These windows are teaching choices, not universal criteria. The point is to make the decision rule visible before the data are inspected.

## Combining evidence without averaging it away

It is tempting to assign a score to each metric and average the scores. That can hide a hard failure. A sample with excellent yield but a positive no-template control is not "80% acceptable"; the contamination invalidates the run. Similarly, a library with high molarity but the wrong index cannot be rescued by a good coverage number.

A better pattern is a gate: first check identity and controls, then check the measurement and analytical windows, then decide whether the remaining evidence supports release, restriction or rework. Within a gate, multiple metrics can be reported together, but a failed critical gate stops the process.

## Efficiency-corrected fold change

When the amplification efficiency is not 100%, the relative fold change is $(1+E)^{-\Delta\Delta C_q}$. At $E=0.92$, a $\Delta\Delta C_q$ of 2.0 gives $(1.92)^{-2} \approx 0.271$, or about **27%** of the control. The uncorrected $2^{-2} = 0.25$ would understate the remaining signal. Report the efficiency and the model, and do not mix corrected and uncorrected values in one comparison.

## Combining the quantities

The audit uses the same mass and fold-change relations developed earlier:

$$
m = C V, \qquad \text{fold change} = (1+E)^{-\Delta\Delta C_q}.
$$

A release decision combines these quantities with the gates in the next section; the arithmetic alone does not authorize release.

## Fully worked example

A synthetic DNA sample is diluted **1:10** and gives $A_{260}=0.30$, so $C = 0.30 \times 10 \times 50 = 150\ \text{ng}\ \mu\text{L}^{-1}$. A **50 µL** eluate therefore contains $150 \times 50 = 7500\ \text{ng}$, or **7.5 µg**. The 260/280 ratio is $0.30/0.18 = 1.67$, the 260/230 ratio is $0.30/0.15 = 2.0$, the qPCR efficiency is **92%**, the library is **60 nM**, the planned coverage is **1.2×** and the no-template control is negative.

The yield and the 260/230 ratio pass the synthetic windows, but the 260/280 ratio is below the 1.75 lower bound. The sample is not an automatic reject: it may be re-purified, re-quantified or accepted with a documented deviation if the downstream assay is insensitive to the residual protein. The audit should say which option is chosen and why, not simply report a pass.

## Common mistakes

- Averaging a critical control failure into a composite score.
- Checking the sample result before the controls.
- Mixing efficiency-corrected and uncorrected fold changes.
- Treating a single metric as a release decision.
- Ignoring the record layer because the analytical result looks good.
- Reporting a bounded result as if it were a definitive one.

## Limits

The acceptance windows, sample values and candidate outcomes are synthetic teaching choices. This lesson does not provide a validated decision rule for a real laboratory, and it does not authorize a clinical or regulatory release. Real decisions follow the laboratory's validation, quality-control and medical-review procedures. The project guide in Lesson 14 turns this frame into a self-assessment audit with synthetic candidates.

## Sources

CLSI EP17 is a link-only reference for detection-capability concepts. The MIQE guidelines are a link-only reference for qPCR efficiency and reporting. NIST Technical Note 1297 is a link-only reference for uncertainty and reporting language. No source text, table or figure is reproduced.
