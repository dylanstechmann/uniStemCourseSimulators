# Maintenance Strategy: Preventive vs Corrective, Delay-Time Reasoning and Condition-Based Thresholds

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not authorize maintenance or operational decisions.

Maintenance strategy determines when intervention occurs. Corrective maintenance acts after failure, preventive maintenance acts before failure on a schedule or condition, and condition-based maintenance acts when an indicator crosses a justified threshold. Each strategy carries assumptions about degradation, inspection effectiveness and consequences.

## Learning objectives

By the end of this lesson you should be able to:

1. Contrast preventive, corrective and condition-based maintenance strategies in synthetic asset management.
2. Apply delay-time and condition-threshold arithmetic to expected failures and predicted indicators.
3. Evaluate maintenance strategy claims against assumptions about inspection effectiveness and failure prevention.

## Delay time and threshold arithmetic

Delay time is the interval between a detectable defect and functional failure. If inspections occur within that window, maintenance can intervene before failure; if not, the defect becomes a functional failure. For a synthetic constant-rate illustration, expected failures over interval $T$ are

$$
E[N(T)]=\lambda T.
$$

A condition indicator with baseline $x_0$ and drift $v$ per unit time is projected as

$$
x_{\text{pred}}(T)=x_0+vT.
$$

A threshold is useful only if the drift relationship and measurement noise are understood. Crossing a threshold triggers action; it does not by itself prove imminent failure.

## Comparing strategies

A preventive policy trades planned downtime and replacement cost against avoided failures. It can fail to help if replacement introduces infant-mortality risk or if the assumed wear-out age is wrong. Corrective maintenance can be appropriate for inexpensive, non-critical items where monitoring costs more than failure consequences. Condition-based maintenance needs reliable indicators, appropriate thresholds and a response plan for alarm crossings.

## Fully worked example

A synthetic asset has assumed rate 0.005 per hour over a 400-hour interval, giving expected failures $0.005\times 400=2.0$. A condition indicator begins at 1.5 percent and drifts at 0.02 percentage points per day; after 60 days the predicted value is $1.5+0.02\times 60=2.7$ percent. In a synthetic maintenance comparison, 14 corrective failures with 6 hours downtime each produce 84 hours of downtime, while a preventive policy with 4 scheduled services of 3 hours plus 3 corrective failures of 6 hours produces $4\times 3+3\times 6=30$ hours. The table favors prevention under those stated assumptions, but it does not prove optimality because inspection effectiveness and failure prevention are assumed.

## Common mistakes

- Assuming preventive replacement always reduces failures.
- Choosing a condition threshold without linking it to degradation or measurement noise.
- Ignoring downtime, secondary damage and logistics in corrective cost.
- Treating a single interval comparison as proof of an optimal policy.
- Confusing delay-time inspection logic with guaranteed defect detection.

## Limits

All rates, indicators, thresholds, downtimes and policies are synthetic teaching data. The arithmetic does not establish real maintenance effectiveness, optimal intervals, certification or safe operation. Real maintenance decisions require asset data, consequence analysis and qualified engineering review. Lessons 6 and 8 connect availability and failure-mode scoring.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Assessing Product Reliability chapter and Process or Product Monitoring and Control chapter, MIT OCW 16.842 systems engineering syllabus (link-only references and comparators). No source text, table, figure or dataset is reproduced.
