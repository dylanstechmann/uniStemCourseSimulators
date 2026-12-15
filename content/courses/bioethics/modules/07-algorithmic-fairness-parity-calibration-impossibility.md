# Algorithmic Fairness in Biomedical Models: Parity, Calibration, and Impossibility Bounds

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical decision-support validation, FDA/EMA software-as-a-medical-device clearance, or hospital deployment claims.

## 1. Sources of Algorithmic Disparity in Biomedical Prediction

Automated risk scores, imaging classifiers, and polygenic predictors increasingly triage research cohorts and surrogate endpoints. Even when protected demographic attributes are omitted from input features, models inherit disparities through **unequal subgroup sample sizes**, **proxy correlation**, **measurement error** (e.g., pulse-oximetry or dermatology sensor bias), and **label bias** (training on healthcare utilization rather than true biological need).

Evaluating fairness requires computing explicit confusion-matrix metrics across subgroups $g \in \{A, B\}$ with true outcome $Y \in \{0, 1\}$ and predicted positive classification $\hat{Y} \in \{0, 1\}$:

- **Base rate (prevalence):** $p_g = P(Y = 1 \mid G = g)$.
- **Positive Prediction Rate (PPR):** $\text{PPR}_g = P(\hat{Y} = 1 \mid G = g)$.
- **True Positive Rate (TPR / sensitivity):** $\text{TPR}_g = P(\hat{Y} = 1 \mid Y = 1, G = g)$.
- **False Positive Rate (FPR):** $\text{FPR}_g = P(\hat{Y} = 1 \mid Y = 0, G = g)$.
- **Positive Predictive Value (PPV / calibration):** $\text{PPV}_g = P(Y = 1 \mid \hat{Y} = 1, G = g)$.

## 2. Fairness Criteria and Chouldechova's Impossibility Identity

Three widely used formal criteria capture distinct normative commitments:

1. **Demographic Parity (Statistical Parity):** Equal positive prediction rates across groups, $|\text{PPR}_A - \text{PPR}_B| \le \tau$.
2. **Equal Opportunity / Equalized Odds:** Equal sensitivity across groups ($|\text{TPR}_A - \text{TPR}_B| \le \tau$), and for full equalized odds also equal false positive rates ($|\text{FPR}_A - \text{FPR}_B| \le \tau$).
3. **Predictive Parity (Calibration within Groups):** Equal positive predictive value across groups ($\text{PPV}_A = \text{PPV}_B = \text{PPV}$), meaning a positive score carries identical posterior probability regardless of subgroup.

Applying Bayes' theorem inside any subgroup $g$ yields **Chouldechova's identity**, linking $\text{FPR}_g$, $\text{TPR}_g$, $\text{PPV}_g$, and prevalence $p_g$:

$$\text{FPR}_g = \frac{p_g}{1 - p_g}\,\frac{1 - \text{PPV}_g}{\text{PPV}_g}\,\text{TPR}_g.$$

This exact algebraic identity proves a profound **impossibility theorem**: whenever two subgroups have **unequal base rates** ($p_A \neq p_B$) and the classifier is **imperfect** ($\text{PPV} < 1$, $\text{TPR} > 0$), **calibration ($\text{PPV}_A = \text{PPV}_B$) and error-rate balance ($\text{TPR}_A = \text{TPR}_B$ and $\text{FPR}_A = \text{FPR}_B$) cannot hold simultaneously!** Enforcing equal $\text{PPV}$ and equal $\text{TPR}$ across groups with $p_A > p_B$ mathematically forces $\text{FPR}_A > \text{FPR}_B$.

Similarly, if a model reports equal $\text{PPV}$, equal $\text{TPR}$, and equal $\text{FPR}$ on subgroups with different prevalences, one of those reported statistics is mathematically inconsistent or mismeasured.

## 3. Worked Example: Auditing Calibration vs. Error-Rate Balance

Consider a synthetic biomarker screening classifier evaluated on two groups with prevalences $p_A = 0.20$ and $p_B = 0.40$. Suppose the classifier is calibrated at $\text{PPV}_A = \text{PPV}_B = 0.75$ and satisfies equal opportunity at $\text{TPR}_A = \text{TPR}_B = 0.84$:

1. **Implied FPR in Group $A$:**
   $$\text{FPR}_A = \frac{0.20}{0.80} \times \frac{0.25}{0.75} \times 0.84 = 0.25 \times \frac{1}{3} \times 0.84 = 0.0700.$$
2. **Implied FPR in Group $B$:**
   $$\text{FPR}_B = \frac{0.40}{0.60} \times \frac{0.25}{0.75} \times 0.84 = \frac{2}{3} \times \frac{1}{3} \times 0.84 = 0.1867.$$
3. **FPR Disparity:** $|\text{FPR}_B - \text{FPR}_A| = 0.1867 - 0.0700 = 0.1167$ ($11.67$ percentage points). Even though the classifier is perfectly calibrated and achieves identical sensitivity across groups, the higher-prevalence group necessarily experiences $2.67\times$ higher false-positive rate.
4. **Positive Prediction Rates:** $\text{PPR}_g = p_g\,\text{TPR}_g + (1 - p_g)\,\text{FPR}_g$, giving $\text{PPR}_A = 0.20(0.84) + 0.80(0.0700) = 0.2240$ and $\text{PPR}_B = 0.40(0.84) + 0.60(0.1867) = 0.4480$, so demographic parity disparity is $0.2240$.

## 4. Model Assumptions and Scope Boundaries

Chouldechova's identity applies to binary thresholded classifiers without group-specific score recalibration and assumes accurately observed ground-truth labels $Y$. When $Y$ itself reflects differential diagnostic ascertainment across groups, apparently "unequal" base rates may partly be label-measurement artifacts that require upstream data-collection remediation rather than post-hoc threshold tuning. All scenarios are synthetic analytical exercises; regulatory medical-device software evaluation and clinical triage deployment are excluded.
