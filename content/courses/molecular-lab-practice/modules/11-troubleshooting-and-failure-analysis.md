# Troubleshooting and Failure Analysis

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a root-cause conclusion. No physical wet-lab execution is claimed.

Troubleshooting is structured uncertainty reduction. A failed assay is a symptom, not a diagnosis. The first step is to preserve the evidence: the run file, the raw data, the reagent lots, the instrument log and the record of what changed. The second step is to separate a sample problem from a reagent problem, an instrument problem and an operator problem. The third step is to test the smallest change that distinguishes the competing explanations.

## Learning objectives

By the end of this lesson you should be able to:

1. Frame a failure as a question with competing hypotheses and controls that distinguish them.
2. Use control results, standard curves, recovery and replicate patterns to localise a fault.
3. Calculate an expected $C_q$ shift from a dilution and an efficiency, and compare it with the observed shift.
4. Recognise when a result is invalid rather than merely unexpected.
5. Specify a corrective action, a verification step and a record update.

## A diagnostic order

Start with the controls. A failed positive control points to reagents, instrument or thermal programme; a failed negative control points to contamination; a failed no-reverse-transcriptase control points to DNA carry-over. If the controls pass, the sample is the next suspect: inhibition, degradation, low input or a matrix effect. If the sample is adequate, the analysis pipeline is the next suspect: threshold, baseline, reference gene or mapping.

Change one variable at a time. If two variables are changed together and the result improves, the cause is still unknown. Repeat the failed condition with a known-good sample and the known-good condition with the failed sample; the pattern localises the fault. Keep the failed data; deleting it destroys the evidence.

## Quantitative clues

For a tenfold dilution, the expected $C_q$ shift is $1/\log_{10}(1+E)$ cycles. At 100% efficiency, $E=1$ and the shift is $1/\log_{10}(2) \approx 3.32$ cycles. At 90% efficiency, the shift is $1/\log_{10}(1.9) \approx 3.59$ cycles. A larger observed shift suggests inhibition or a dilution error; a smaller shift suggests contamination, a plateau or a threshold problem.

Recovery compares the measured amount with the expected amount:

$$
\text{recovery} = \frac{\text{measured}}{\text{expected}} \times 100\%.
$$

A recovery of 80% may be acceptable for one method and unacceptable for another. The acceptance criterion must be defined before the run.

## Fully worked example

A qPCR assay with efficiency **90%** should show a shift of $1/\log_{10}(1.90) \approx 3.59$ cycles for each tenfold dilution. If the observed shift is **4.5** cycles, the assay is losing more signal than the efficiency model predicts. Possible causes include inhibition in the more concentrated sample, inaccurate dilution or a standard-curve problem. The next experiment should test a dilution series of a known-good template in the same matrix and compare the observed shift with 3.59 cycles.

A sample expected to contain **90 ng** yields **72 ng**. Recovery is $(72/90) \times 100 = 80\%$. If the acceptance criterion is 85–115%, the result fails and the sample should be re-extracted or the failure investigated; it should not be reported as if it passed.

## Common mistakes

- Changing several variables at once and declaring the last one responsible.
- Discarding the failed run before the cause is understood.
- Interpreting a failed control as a sample problem.
- Comparing $C_q$ values across runs without a calibration or an efficiency check.
- Reporting a recovery outside the predefined criteria as acceptable.
- Closing a deviation without a verification step.

## Limits

The efficiencies, $C_q$ shifts, recoveries and failure scenarios are synthetic teaching values. This lesson does not provide a universal troubleshooting tree, a validated corrective action or a root-cause determination for a real laboratory. Real investigations follow the laboratory's deviation and corrective-action procedures, with the evidence preserved and the conclusions reviewed. Lesson 10 develops the records that make this possible.

## Sources

The MIQE guidelines are a link-only reference for qPCR efficiency and control interpretation. CLSI EP17 is a link-only reference for detection-capability and precision concepts. MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for laboratory troubleshooting practice. No source text, table or figure is reproduced.
