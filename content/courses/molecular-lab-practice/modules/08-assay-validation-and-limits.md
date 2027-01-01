# Assay Validation and Limits

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency, validate a method or authorize a clinical reportable range. No physical wet-lab execution is claimed.

Validation establishes that a method is fit for a stated purpose. It is not a single experiment and it is not the same as routine quality control. Validation asks whether the method has defined accuracy, precision, specificity, limits and linearity across the intended range; quality control asks whether a given run remained inside those established expectations. A method can be precise and still be inaccurate, or accurate at one concentration and unusable at another.

## Learning objectives

By the end of this lesson you should be able to:

1. Distinguish accuracy, precision, specificity, sensitivity, limit of detection and limit of quantification.
2. Calculate a limit of detection from blank replicates and a coefficient of variation from replicate measurements.
3. Calculate recovery and interpret a linearity or reportable-range result.
4. Explain the role of controls, calibration and proficiency testing in a validated method.
5. Evaluate a synthetic validation package and decide whether it supports release, restriction or rejection.

## Accuracy, precision and the limits

Accuracy describes agreement with a reference or true value; precision describes agreement among repeated measurements. A method can be precise but biased, and a method can be accurate on average but too variable for a clinical decision. Report both. Bias is often estimated with recovery or a reference material; imprecision is often estimated with within-run and between-run replicates.

The limit of detection (LOD) is the lowest amount that can be reliably distinguished from blank. A common teaching approximation is the blank mean plus three standard deviations:

$$
\text{LOD} \approx \bar{x}_{\text{blank}} + 3 s_{\text{blank}}.
$$

The limit of quantification (LOQ) is the lowest amount that can be measured with acceptable precision and accuracy; a common teaching approximation is the blank mean plus ten standard deviations. These are statistical conventions, not universal acceptance criteria. The actual LOD and LOQ depend on the sample matrix, the number of replicates, the confidence level and the intended use.

## Specificity, linearity and range

Specificity is the ability to measure the intended analyte without interference from related substances, other organisms or the sample matrix. It is demonstrated with negative samples, cross-reactivity panels and structural analogues, not by a single negative result. Sensitivity is sometimes used for the true-positive rate of a qualitative test and sometimes for the slope of a calibration; the term must be defined in context.

Linearity describes whether the measured response is proportional to the analyte across the reportable range. A method can be linear over part of its range and non-linear outside it. The reportable range is the interval that has been validated for the intended use; results outside it should be reported as outside the range, not extrapolated silently.

## Controls and proficiency testing

Calibrators assign a response to a known amount. Controls are independent materials with known acceptable ranges; they check the run, not the patient. A blank checks background, a negative control checks specificity and a positive control checks the full process. Proficiency-testing samples are external challenges that compare the laboratory with peers; they are not a substitute for internal validation.

## Fully worked example

A blank has mean **0.08** and standard deviation **0.02** in the assay's response units. The teaching LOD is $0.08 + 3(0.02) = 0.14$ units, and the teaching LOQ is $0.08 + 10(0.02) = 0.28$ units. A control measured at a mean of **50** units with a standard deviation of **2.5** has a coefficient of variation of $(2.5/50) \times 100 = 5.0\%$. A sample with a nominal value of **50** units and a measured value of **48** units has a recovery of $(48/50) \times 100 = 96\%$.

These numbers show internal consistency, not fitness for purpose. A 5% CV may be acceptable for one assay and unacceptable for another; a 96% recovery may be within one laboratory's criteria and outside another's. The acceptance criteria must be defined before the experiment and justified for the intended use.

## Common mistakes

- Reporting precision without accuracy, or accuracy without precision.
- Calculating LOD from a single blank or from a different matrix.
- Treating a 3 SD or 10 SD rule as a universal regulatory requirement.
- Extrapolating beyond the validated reportable range.
- Using a control as if it were a calibrator.
- Treating a proficiency-test pass as complete validation.

## Limits

The values, statistics and acceptance examples are synthetic teaching material. This lesson does not validate a real assay, establish a clinical decision limit or satisfy a regulatory validation requirement. Real validation follows the laboratory's validation plan, the intended-use statement, the applicable guidance and the quality system. Lesson 10 develops the documentation that should preserve the validation evidence, and Lesson 13 integrates validation with the rest of the workflow.

## Sources

CLSI EP17 is a link-only reference for detection-capability concepts. NIST Technical Note 1297 is a link-only reference for combined uncertainty and reporting language. NIST/SEMATECH's e-Handbook is a link-only reference for precision and control-chart concepts. The MIQE guidelines are a link-only reference for qPCR-specific validation reporting. No source text, table or figure is reproduced.
