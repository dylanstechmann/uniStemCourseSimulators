# ROC, AUC and held-out decision evaluation

A score can rank synthetic iris images, drone alerts, organoid review flags or monitoring events without itself specifying a decision. A receiver operating characteristic (ROC) display summarizes the true-positive and false-positive rates as a threshold moves. The area under that curve (AUC) summarizes ranking, not calibration, prevalence, decision cost or readiness for deployment. This lesson derives both the area and the positive/negative-pair interpretation from one small invented table, then separates model and threshold selection from final held-out evaluation.

## Learning objectives

By the end of this lesson, you should be able to:

1. Construct empirical ROC threshold points with an explicit equality and tie convention, and compute AUC by area and exhaustive pair concordance.
2. Explain reversed scores, discrimination versus calibration, and why AUC alone does not choose a threshold, predictive value or decision-cost trade-off.
3. Separate threshold/model selection from final held-out evaluation and identify independent groups and scenario-transfer limits.

## Scores, labels and one threshold rule

The following eight independent synthetic units belong to a Research Desk teaching exercise. The labels and scores are invented and describe no real classifier or workflow. Larger scores are intended to indicate label $y=1$.

| Unit | $y$ | Score $s$ |
| --- | ---: | ---: |
| a | 1 | 0.9 |
| b | 0 | 0.8 |
| c | 1 | 0.8 |
| d | 1 | 0.6 |
| e | 0 | 0.6 |
| f | 0 | 0.4 |
| g | 1 | 0.4 |
| h | 0 | 0.2 |

Use the rule **predict positive when $s\ge t$**. At $t=0.8$, units a, b and c are positive calls: two are true positives and one is a false positive. The other two positives are false negatives and the other three negatives are true negatives. Thus

$$TPR=\frac{TP}{P}=\frac24=0.500,\qquad FPR=\frac{FP}{N}=\frac14=0.250.$$

A confusion-matrix primer and additional threshold calculations appear in [Programming lesson 13](../../programming/modules/13-grouped-validation-thresholds-and-reproducibility.md) ([programming-13](#/course/programming/lesson/programming-13)); this lesson focuses on the full ROC path and what its area does and does not measure.

## Empirical ROC points and ties

Start at a threshold above every score, where no unit is called positive, giving $(FPR,TPR)=(0,0)$. Lower the threshold through each **distinct** score and include every unit equal to that score at the same time. End below every score at $(1,1)$. There are four positives and four negatives.

| Threshold action | Newly included units | TPR | FPR |
| --- | --- | ---: | ---: |
| Above 0.9 | none | 0.00 | 0.00 |
| $t=0.9$ | a | 0.25 | 0.00 |
| $t=0.8$ | b, c | 0.50 | 0.25 |
| $t=0.6$ | d, e | 0.75 | 0.50 |
| $t=0.4$ | f, g | 1.00 | 0.75 |
| $t=0.2$ | h | 1.00 | 1.00 |

At a mixed-label tie, no row order should create extra threshold-dependent points. For example, b and c enter together at 0.8. Connecting the listed vertices with straight segments gives the empirical ROC convention used here. The vertical move at FPR 0 and horizontal move at TPR 1 have zero width or zero height change respectively, but a final horizontal segment at TPR 1 still contributes its height times its width to area.

## AUC as geometric area

Sum trapezoids between adjacent FPR coordinates. The segment from $(0,0.25)$ to $(0.25,0.50)$ has area $0.25(0.25+0.50)/2=0.09375$. The next two sloping segments have areas $0.25(0.50+0.75)/2=0.15625$ and $0.25(0.75+1.00)/2=0.21875$. The final segment from $(0.75,1)$ to $(1,1)$ contributes $0.25(1)=0.25$. Vertical segments contribute zero. Therefore

$$AUC=0.09375+0.15625+0.21875+0.25=0.71875=\frac{23}{32}.$$

This is a descriptive value for these eight invented records, not an estimate with a reported uncertainty interval.

## AUC as positive/negative pair concordance

There is an independent check. Form every one-positive/one-negative pair: there are $4\times4=16$. Award 1 when the positive unit has the larger score, 0 when it has the smaller score, and $1/2$ for a tie.

| Positive score | Credit against negative scores 0.8, 0.6, 0.4, 0.2 | Row total |
| ---: | --- | ---: |
| 0.9 | 1, 1, 1, 1 | 4.0 |
| 0.8 | 0.5, 1, 1, 1 | 3.5 |
| 0.6 | 0, 0.5, 1, 1 | 2.5 |
| 0.4 | 0, 0, 0.5, 1 | 1.5 |

The total credit is $11.5$, so $AUC=11.5/16=0.71875$, exactly matching the geometric area. A random ordering under the pair model has expected AUC $1/2$; perfect positive-above-negative ordering has AUC 1. Reversing every score interchanges concordant and discordant pairs while preserving tie credit, so the reversed-score AUC is $1-0.71875=0.28125$. A low AUC can therefore carry ranking information if the direction was accidentally reversed, but silently flipping a score after inspecting final results is another selection step that must be disclosed and evaluated honestly.

## Discrimination is not calibration

**Discrimination** concerns whether positive units tend to receive higher scores than negative units. **Calibration** concerns whether records assigned a score such as 0.7 actually have event frequencies near that stated probability in an appropriate evaluation population. Any strictly increasing transformation, such as replacing $s$ by $2s$ or by a logit transformation, leaves every ordering and every tie unchanged. ROC and AUC therefore stay the same, while the numerical scores and a fixed numeric threshold can change.

AUC also does not select an operating threshold. At $t=0.8$ our table has positive predictive value $PPV=TP/(TP+FP)=2/3=0.667$, but PPV depends on the positive and negative mix as well as threshold behavior. The base-rate distinction in [lesson 14](14-base-rates-positive-predictive-value-and-replication.md) remains essential. Decision costs matter too: a missed monitoring alert and a false review request need not have equal consequences. Choosing a threshold requires an explicit decision goal and evaluation population; maximizing AUC or choosing the visually appealing ROC point does not supply either.

## Keep selection separate from final held-out evaluation

Suppose researchers compare score models on a bioprinting simulation and try several thresholds. Every comparison on a dataset can inform selection. Once the model and threshold have been chosen using development data, evaluate that frozen rule on a held-out set not used for those choices. If the held-out results cause another model or threshold change, that set has entered selection and is no longer an untouched final evaluation. A new independent evaluation is then needed for an unbiased final assessment under the intended design.

Independence follows the unit that should generalize. Multiple frames from one drone flight, repeated wells from one organoid batch or several edits from one donor are grouped records, not automatically independent held-out units. Keep groups disjoint between development and final evaluation when group-level transfer is the target. [Statistics lesson 9](09-variability-technical-error-and-pseudoreplication.md) develops dependent/paired-unit reasoning; the programming link above addresses grouped splitting mechanics. Splitting rows while the same group appears on both sides can leak shared information.

Finally, held-out does not mean universally transferable. A rule evaluated on one synthetic monitoring scenario need not transfer to another site, instrument, donor mix, prevalence or future time. Small tables cannot establish that transfer. Report the evaluation units, grouping, prevalence, threshold, selection history and target scenario together with ROC/AUC.

## Common mistakes

- Resolving tied scores in an arbitrary row order to manufacture extra ROC vertices.
- Computing pair concordance without half credit for positive/negative ties.
- Reporting AUC as accuracy, calibration, PPV or a selected threshold.
- Assuming reversing scores leaves AUC unchanged rather than changing it to $1-AUC$ when ties are handled consistently.
- Tuning on the final held-out set and still describing the result as untouched evaluation.
- Splitting correlated frames across development and evaluation, or transferring a threshold to a new scenario without evidence.

## Limits and comparator scope

This lesson covers empirical binary ROC geometry and pair concordance only. Confidence intervals for AUC, partial AUC, multi-class extensions, calibration-model fitting, cost curves and formal decision analysis remain outside scope. The numeric examples are exact for the displayed synthetic tables and imply no real performance or clinical benefit.

The University of South Carolina [STAT 205 Fall 2011 syllabus and schedule](https://people.stat.sc.edu/hansont/stat205/SyllabusF11.pdf) lists sensitivity, specificity and ROC curves on December 1; those rows were re-read on 2026-11-28. The MIT OpenCourseWare [18.05 Spring 2022 syllabus](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/), re-read on the same date, do not list ROC sessions. These are link-only comparisons. All wording, tables, calculations and practice are original and AI-assisted; no comparator prose, questions, figures, notes or data were imported.
