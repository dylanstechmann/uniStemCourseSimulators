# QC Arithmetic: Mean, SD, Z-Scores, Control Limits, and Limits of Rules

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with a QC regulation or quality-system standard and supplies no acceptance criteria. No physical wet-lab execution is claimed.

Statistical quality control is arithmetic plus judgement. The arithmetic turns replicate measurements into a mean, a standard deviation, control limits and z-scores. The judgement decides whether a run is accepted, rejected or held, and it recognizes that a statistical rule is a signal rather than an explanation. This lesson works through the calculations using synthetic replicates from `labs/qc-run-results-synthetic.csv` and then examines what the numbers cannot prove.

## Learning objectives

By the end of this lesson you should be able to:

1. Calculate mean, sample standard deviation, z-scores and control limits from synthetic QC replicates.
2. Accept or reject a synthetic run using stated statistical rules and explain the decision.
3. Explain what statistical QC rules cannot prove about cause, validity or error.

## Mean, standard deviation and control limits

For replicate measurements $x_1, \ldots, x_n$, the mean is

$$
\bar{x} = \frac{1}{n}\sum_{i=1}^{n} x_i,
$$

and the sample standard deviation is

$$
s = \sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i - \bar{x})^2}.
$$

The denominator $n-1$ is used when the replicates are a sample used to estimate process variability. Control limits are often written as $\bar{x} \pm k s$, with $k=2$ for warning limits and $k=3$ for rejection limits in many teaching examples. The z-score of a later measurement $x$ is

$$
z = \frac{x - \bar{x}}{s}.
$$

A z-score of 2.0 means the measurement lies two estimated standard deviations above the mean. It does not say whether the cause is reagent degradation, calibration drift, a transcription error or random variation.

## Accepting or rejecting a synthetic run

A run decision combines control measurements with predefined rules. Under illustrative rules, a measurement beyond 3SD is rejected, a 2_2s pattern or a 4_1s pattern can also trigger rejection, and a single 1_2s result is usually a warning that prompts inspection. Different laboratories choose different rule sets, and the rules must be defined before results are reviewed. A run that is rejected should be investigated and documented; repeating only the control until it passes, or widening limits to include the outlier, hides the signal.

The practice graph in this lesson plots mean control values across four synthetic runs. The means are 22, 22, 24 and 19 for runs 1 through 4. Run 3 is elevated and run 4 is low; whether either triggers a rule depends on the stated SD and rule set. Plotting the means makes the pattern visible but does not by itself establish cause or clinical significance.

## Limits of statistical rules

Statistical rules have real limits. They flag patterns and do not identify root cause. Repeated comparisons increase the chance of a false rejection, so a single marginal event must be interpreted with context. Rules assume stable control materials and an appropriate target and SD; if the control material is degrading or the target is wrong, the rule may mislead. A passing rule does not prove clinical validity, and a failing rule does not prove that patient results are wrong. The rules are a screening layer inside a larger quality system.

## Fully worked example

Synthetic replicates are **20, 24, 20, 24 and 22**. Their mean is $(20+24+20+24+22)/5 = 110/5 = 22$. The squared deviations from 22 are 4, 4, 4, 4 and 0, summing to 16; dividing by $n-1 = 4$ gives 4, and the sample standard deviation is $\sqrt{4} = 2.0$. The mean plus or minus 2SD limits are $22 \pm 4$, or **18 to 26**, and the mean plus or minus 3SD limits are $22 \pm 6$, or **16 to 28**. A later run measures **26**, giving $z = (26 - 22)/2.0 = 2.0$, which sits at the plus 2SD warning boundary. Under the illustrative rules, the analyst evaluates the full rule pattern and context before release; 26 alone is not beyond 3SD and is not automatic proof of a failed method.

## Common mistakes

- Dividing by $n$ instead of $n-1$ when calculating a sample standard deviation from few replicates.
- Computing a mean after silently dropping an inconvenient replicate.
- Treating a warning as an automatic rejection without checking the rule set.
- Treating a passing run as proof that patient results are clinically valid.
- Setting control limits after seeing the data to make the run pass.
- Reporting a z-score without stating the mean, SD and rule used.

## Limits

The replicate values, limits, run means and decisions are synthetic. This lesson teaches descriptive statistics and rule interpretation at awareness level; it does not provide a validated QC rule set or establish compliance with CLIA, GLP or another framework. Real laboratories define and validate their own control procedures.

## Sources

ASCP BOC MB credential page (link-only scope comparator), the CMS CLIA proficiency-testing page (link-only awareness reference), and the WHO Laboratory Quality Management System Handbook (link-only reference for process control). No source text, table, regulation or figure is reproduced.
