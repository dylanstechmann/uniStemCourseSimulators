# Algorithmic Fairness in Biomedical Models: Parity, Calibration, and Impossibility Bounds

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical decision-support validation, FDA/EMA software-as-a-medical-device clearance, or hospital deployment claims.

## 1. Sources of Algorithmic Disparity in Biomedical Prediction

Automated risk scores, imaging classifiers, and polygenic predictors increasingly triage research cohorts and surrogate endpoints. Even when protected demographic attributes are omitted from input features ("fairness through unawareness"), models inherit disparities through **unequal subgroup sample sizes**, **proxy correlation**, **measurement error** (e.g., pulse-oximetry or dermatology sensor bias), and **label bias** (training on healthcare utilization rather than true biological need).

Evaluating fairness requires computing explicit confusion-matrix metrics across subgroups $g \in \{A, B\}$ with true outcome $Y \in \{0, 1\}$ and predicted positive classification $\hat{Y} \in \{0, 1\}$:

- **Base rate (prevalence):** $p_g = P(Y = 1 \mid G = g)$.
- **Positive Prediction Rate (PPR):** $\text{PPR}_g = P(\hat{Y} = 1 \mid G = g) = p_g\,\text{TPR}_g + (1 - p_g)\,\text{FPR}_g$.
- **True Positive Rate (TPR / sensitivity):** $\text{TPR}_g = P(\hat{Y} = 1 \mid Y = 1, G = g)$, with $\text{FNR}_g = 1 - \text{TPR}_g$.
- **False Positive Rate (FPR):** $\text{FPR}_g = P(\hat{Y} = 1 \mid Y = 0, G = g)$, with $\text{TNR}_g = 1 - \text{FPR}_g$.
- **Positive Predictive Value (PPV / calibration):** $\text{PPV}_g = P(Y = 1 \mid \hat{Y} = 1, G = g)$, with Negative Predictive Value $\text{NPV}_g = P(Y = 0 \mid \hat{Y} = 0, G = g)$.

Three widely used formal fairness criteria capture distinct normative commitments:

1. **Demographic Parity (Statistical Parity):** Equal positive prediction rates across groups, $|\text{PPR}_A - \text{PPR}_B| \le \tau$.
2. **Equal Opportunity / Equalized Odds:** Equal sensitivity across groups ($|\text{TPR}_A - \text{TPR}_B| \le \tau$), and for full equalized odds also equal false positive rates ($|\text{FPR}_A - \text{FPR}_B| \le \tau$).
3. **Predictive Parity (Calibration within Groups):** Equal positive predictive value across groups ($\text{PPV}_A = \text{PPV}_B = \text{PPV}$), meaning a positive flag carries identical posterior probability regardless of subgroup.

## 2. First-Principles Formal Derivation: Chouldechova's Impossibility Theorem, Kleinberg Score Balance, and Cost Thresholds

### 2.1 Confusion-Matrix Proof of Chouldechova's Identity and Calibration-Error Impossibility

Inside any subgroup $g$ of size $N_g$, expected confusion-matrix cell counts satisfy $\text{TP}_g = N_g\,p_g\,\text{TPR}_g$ and $\text{FP}_g = N_g\,(1 - p_g)\,\text{FPR}_g$. By Bayes' theorem, positive predictive value is the ratio of true positives to all positive predictions:

$$\text{PPV}_g = \frac{\text{TP}_g}{\text{TP}_g + \text{FP}_g} = \frac{p_g\,\text{TPR}_g}{p_g\,\text{TPR}_g + (1 - p_g)\,\text{FPR}_g}.$$

Cross-multiplying and isolating $\text{FPR}_g$ yields:

$$\text{PPV}_g\,(1 - p_g)\,\text{FPR}_g = (1 - \text{PPV}_g)\,p_g\,\text{TPR}_g \quad \Longrightarrow \quad \text{FPR}_g = \frac{p_g}{1 - p_g}\,\frac{1 - \text{PPV}_g}{\text{PPV}_g}\,\text{TPR}_g.$$

This exact algebraic relation is **Chouldechova's identity**. Taking the ratio of $\text{FPR}_g / \text{TPR}_g$ between two groups $B$ and $A$ under **predictive parity** ($\text{PPV}_A = \text{PPV}_B = \text{PPV} \in (0, 1)$) cancels $\frac{1 - \text{PPV}}{\text{PPV}}$ identically:

$$\frac{\text{FPR}_B / \text{TPR}_B}{\text{FPR}_A / \text{TPR}_A} = \frac{p_B / (1 - p_B)}{p_A / (1 - p_A)} = \text{OR}_{\text{base}}(B, A).$$

This immediately proves the **impossibility theorem**: whenever two subgroups have **unequal base rates** ($p_A \neq p_B$, so $\text{OR}_{\text{base}} \neq 1$) and predictions are **imperfect** ($\text{PPV} < 1$, $\text{TPR} > 0$), **calibration ($\text{PPV}_A = \text{PPV}_B$) and full error-rate balance ($\text{TPR}_A = \text{TPR}_B$ and $\text{FPR}_A = \text{FPR}_B$) cannot hold simultaneously!**

- If a designer enforces **equal PPV and equal TPR** across groups with $p_B > p_A$, mathematics forces $\text{FPR}_B / \text{FPR}_A = \text{OR}_{\text{base}}(B, A) > 1$ (higher false-positive burden on the higher-prevalence group).
- Conversely, if a designer enforces **equalized odds** ($\text{TPR}_A = \text{TPR}_B$ and $\text{FPR}_A = \text{FPR}_B$), Bayes' theorem forces $\text{PPV}_B > \text{PPV}_A$—a positive flag means a lower posterior probability in the lower-prevalence group!

A symmetric proof holds for continuous risk scores $S \in [0, 1]$ (**Kleinberg–Mullainathan–Raghavan impossibility**). If score $S$ is calibrated within each group ($P(Y = 1 \mid S = s, G = g) = s$ for all $s$), the law of total expectation forces $E[S \mid G = g] = E[P(Y = 1 \mid S, G = g) \mid G = g] = p_g$. Partitioning $E[S \mid G = g]$ by the true binary label $Y \in \{0, 1\}$ yields:

$$p_g\,E[S \mid Y = 1, G = g] + (1 - p_g)\,E[S \mid Y = 0, G = g] = p_g.$$

Solving for the negative-class mean score $E[S \mid Y = 0, G = g] = \frac{p_g}{1 - p_g}\left(1 - E[S \mid Y = 1, G = g]\right)$ proves that whenever $p_A \neq p_B$ and predictions are imperfect ($E[S \mid Y = 1] < 1$), calibration cannot coexist with simultaneous balance for the positive class ($E[S \mid Y = 1, A] = E[S \mid Y = 1, B]$) and balance for the negative class ($E[S \mid Y = 0, A] = E[S \mid Y = 0, B]$). Moreover, any published audit claiming equal $\text{PPV}$, equal $\text{TPR}$, and equal $\text{FPR}$ on unequal-prevalence subgroups is **algebraically inconsistent** and signals measurement error or misreporting.

### 2.2 Cost-Weighted Decision Thresholds and Proxy Label-Bias Distortion

Why does choosing between calibration and equalized odds carry explicit normative stakes? Suppose a binary decision incurs false-positive harm $c_{\text{FP}} > 0$ and false-negative harm $c_{\text{FN}} > 0$. For an individual with calibrated risk score $s = P(Y = 1 \mid X)$, flagging $\hat{Y} = 1$ incurs expected cost $(1 - s)\,c_{\text{FP}}$ while abstaining ($\hat{Y} = 0$) incurs expected cost $s\,c_{\text{FN}}$. Minimizing total expected harm sets the **Bayes-optimal threshold** $\tau^*$:

$$(1 - \tau^*)\,c_{\text{FP}} = \tau^*\,c_{\text{FN}} \quad \Longrightarrow \quad \tau^* = \frac{c_{\text{FP}}}{c_{\text{FP}} + c_{\text{FN}}}.$$

Applying one common threshold $\tau^*$ across calibrated scores treats identical false-positive and false-negative harms symmetrically across groups, preserving calibration while allowing $\text{FPR}$ to diverge when $p_A \neq p_B$. Adjusting group-specific thresholds ($\tau_A \neq \tau_B$) to force equalized odds or demographic parity implicitly assigns different effective harm ratios $c_{\text{FP},g} / c_{\text{FN},g}$ to different subgroups—a normative choice that governance boards must justify openly rather than hiding inside software defaults.

Finally, distinguish true biological prevalence differences from **upstream label-ascertainment bias**. Suppose true condition $Y = 1$ is recorded in an electronic proxy label $\tilde{Y} = 1$ (such as historical testing or billing utilization) with subgroup-dependent capture probability $\gamma_g = P(\tilde{Y} = 1 \mid Y = 1, G = g) \le 1$ and negligible false recording. Apparent subgroup prevalence then collapses to:

$$\tilde{p}_g = \gamma_g\,p_g.$$

If underserved Group $B$ has equal true biological prevalence ($p_B = p_A$) yet lower ascertainment ($\gamma_B = 0.50 < \gamma_A = 0.90$), a classifier calibrated perfectly to $\tilde{Y}$ systematically under-predicts Group $B$'s true risk by nearly half! Post-hoc threshold shifting cannot repair missing biological ground truth; only auditing and correcting upstream label ascertainment removes the distortion.

## 3. Quantitative Scaling and Regime Comparison

The table compares five fairness-design regimes evaluated on two synthetic subgroups with prevalences $p_A = 0.20$ and $p_B = 0.40$ ($\text{OR}_{\text{base}} = (0.40/0.60)/(0.20/0.80) = 2.667$):

| Synthetic Fairness Regime | Group $A$ ($\text{TPR}, \text{FPR}, \text{PPV}$) | Group $B$ ($\text{TPR}, \text{FPR}, \text{PPV}$) | $|\Delta\text{TPR}|$ & $|\Delta\text{FPR}|$ | $|\Delta\text{PPV}|$ & $|\Delta\text{PPR}|$ | Normative Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Calibrated + equal opportunity | $(0.84, 0.070, 0.750)$ | $(0.84, 0.187, 0.750)$ | $0.000$, $0.117$ | $0.000$, $0.224$ | Equal meaning of positive flag; $2.67\times$ higher $\text{FPR}_B$ |
| Strict equalized odds ($\text{TPR}=0.80, \text{FPR}=0.10$) | $(0.80, 0.100, 0.667)$ | $(0.80, 0.100, 0.842)$ | $0.000$, $0.000$ | $0.175$, $0.140$ | Equal error rates; $17.5$ pp calibration gap |
| Demographic parity ($\text{PPR}_A = \text{PPR}_B = 0.30$) | $(0.75, 0.188, 0.500)$ | $(0.60, 0.100, 0.800)$ | $0.150$, $0.088$ | $0.300$, $0.000$ | Equal flag volume; lowers sensitivity for high-risk $B$ |
| Perfect oracle classifier (unachievable limit) | $(1.00, 0.000, 1.000)$ | $(1.00, 0.000, 1.000)$ | $0.000$, $0.000$ | $0.000$, $0.200$ | Only zero-error limit satisfies calibration + equalized odds |
| Ascertainment-biased proxy ($\gamma_B = 0.50$ on $p=0.40$) | Appears $p_A = 0.40$ | Appears $\tilde{p}_B = 0.20$ | Masked in $\tilde{Y}$ | Severe under-triage in $Y$ | Post-hoc fairness metrics fail; must fix label definition |

Whenever $p_A \neq p_B$ and classification error is nonzero, every feasible operating point sacrifices at least one mathematical fairness criterion—making explicit harm-asymmetry reasoning unavoidable.

## 4. Worked Example: Auditing Calibration vs. Error-Rate Balance

Consider a synthetic biomarker screening classifier evaluated on two groups with prevalences $p_A = 0.20$ and $p_B = 0.40$. Suppose the classifier is calibrated at $\text{PPV}_A = \text{PPV}_B = 0.75$ and satisfies equal opportunity at $\text{TPR}_A = \text{TPR}_B = 0.84$:

1. **Implied FPR in Group $A$:**
   $$\text{FPR}_A = \frac{0.20}{0.80} \times \frac{0.25}{0.75} \times 0.84 = 0.25 \times \frac{1}{3} \times 0.84 = 0.0700.$$
2. **Implied FPR in Group $B$:**
   $$\text{FPR}_B = \frac{0.40}{0.60} \times \frac{0.25}{0.75} \times 0.84 = \frac{2}{3} \times \frac{1}{3} \times 0.84 = 0.1867.$$
3. **FPR Disparity and Odds-Ratio Check:** $|\text{FPR}_B - \text{FPR}_A| = 0.1867 - 0.0700 = 0.1167$ ($11.67$ percentage points). Notice $\text{FPR}_B / \text{FPR}_A = 0.1867 / 0.0700 = 2.667$, matching the exact base-rate odds ratio $\frac{0.40/0.60}{0.20/0.80} = 2.667$!
4. **Positive Prediction Rates and Equalized-Odds Contrast:** Using $\text{PPR}_g = p_g\,\text{TPR}_g + (1 - p_g)\,\text{FPR}_g$ gives $\text{PPR}_A = 0.20(0.84) + 0.80(0.0700) = 0.2240$ and $\text{PPR}_B = 0.40(0.84) + 0.60(0.1867) = 0.4480$ (demographic parity gap $0.2240$). If instead we force equalized odds at $\text{TPR} = 0.80$ and $\text{FPR} = 0.10$ for both groups, Bayes' rule forces $\text{PPV}_A = \frac{0.20(0.80)}{0.20(0.80) + 0.80(0.10)} = 0.6667$ versus $\text{PPV}_B = \frac{0.40(0.80)}{0.40(0.80) + 0.60(0.10)} = 0.8421$—trading an $11.7$ pp FPR gap for a $17.5$ pp PPV calibration gap!

## 5. Model Breakdown and Governance Confounders

Binary subgroup confusion-matrix audits miss five critical failure modes in translational biomedical AI:

- **Intersectional subgroup masking:** A classifier can satisfy equal opportunity marginally across sex and marginally across ancestry while failing severely on an intersectional stratum (e.g., older females in an underrepresented ancestry group) whose small sample size also widens estimation variance.
- **Construct and label-proxy mismatch:** As derived above, calibrating to historical utilization ($\tilde{Y}$) rather than biological state ($Y$) makes a biased algorithm look perfectly calibrated on retrospective test splits.
- **Distribution shift across sites and instruments:** Calibration established at one academic center degrades under scanner drift, assay batch shifts, or changing cohort case mix—breaking both $\text{PPV}$ parity and threshold optimality upon external transfer.
- **Feedback loops and performative prediction:** When positive flags trigger follow-up assays while negative flags receive no confirmatory verification, future training sets only observe ground truth for flagged cohorts, amplifying ascertainment bias over successive model retrains.
- **Ignoring individual counterfactual and causal structure:** Group statistical metrics (PPR, TPR, FPR, PPV) cannot distinguish whether an input feature reflects a genuine biological mechanism versus a spurious socio-environmental proxy; causal graph audits are needed alongside confusion matrices.

## 6. Scope Boundaries

All subgroup prevalences, confusion matrices, calibration disparities, and cost ratios above are synthetic analytical exercises. Clinical decision-support deployment, hospital triage policy, regulatory medical-device software evaluation (FDA/EMA SaMD clearance), and legal anti-discrimination adjudication are strictly excluded from this course.
