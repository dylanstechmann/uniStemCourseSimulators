# Precision-Recall, F-Scores & Thresholding Under Severe Class Imbalance

## Learning aims

In scientific screening—identifying rare active catalysts in a combinatorial library, rare mitotic defects in microscopy tiles, or rare instrument faults—positive events often constitute only $0.1\%$ to $2\%$ of all samples. Under severe class imbalance, raw classification accuracy becomes completely uninformative: a trivial constant classifier predicting "negative" for every compound achieves $99.5\%$ accuracy while discovering zero hits. This module develops confusion-matrix metrics, precision-recall (PR) trade-offs versus receiver operating characteristic (ROC) curves, the $F_\beta$ harmonic family, Bayes-optimal cost-sensitive probability thresholds, and prevalence-adjusted performance diagnostics.

## Confusion matrix fundamentals and the accuracy paradox

Given binary ground-truth labels $y \in \{0, 1\}$ and thresholded predictions $\hat{y} = \mathbb{I}[\hat{p} \ge \tau]$, test outcomes partition into true positives ($\mathrm{TP}$), false positives ($\mathrm{FP}$), false negatives ($\mathrm{FN}$), and true negatives ($\mathrm{TN}$), with positive prevalence $\pi = (\mathrm{TP} + \mathrm{FN})/N$. Four core rates govern scientific screening evaluation:

$$\begin{aligned}
\mathrm{Precision}\ (P) &= \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP}}, & \mathrm{Recall\ / TPR}\ (R) &= \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FN}}, \\
\mathrm{FPR} &= \frac{\mathrm{FP}}{\mathrm{FP} + \mathrm{TN}}, & \mathrm{Specificity} &= 1 - \mathrm{FPR} = \frac{\mathrm{TN}}{\mathrm{TN} + \mathrm{FP}}.
\end{aligned}$$

Notice a critical structural asymmetry: $\mathrm{TPR}$ and $\mathrm{FPR}$ condition on the true class, so an ROC curve ($\mathrm{TPR}$ versus $\mathrm{FPR}$) is mathematically invariant to class prevalence $\pi$. By contrast, **precision depends explicitly on prevalence** through Bayes' theorem:

$$P = \frac{\pi \cdot \mathrm{TPR}}{\pi \cdot \mathrm{TPR} + (1 - \pi) \cdot \mathrm{FPR}}.$$

When $\pi = 0.005$ (1 hit per 200 compounds), even an impressive classifier with $\mathrm{TPR} = 0.90$ and $\mathrm{FPR} = 0.05$ (yielding an ROC point near the upper-left corner) produces precision

$$P = \frac{0.005 \times 0.90}{0.005 \times 0.90 + 0.995 \times 0.05} = \frac{0.0045}{0.05425} = 0.08295\ (8.3\%).$$

Over $91\%$ of follow-up wet-lab confirmations would be wasted on false hits! Thus, for rare-event scientific discovery, reporting AUROC alone conceals false-discovery burden; precision-recall curves (PR-AUC / Average Precision) and precision at fixed screening budget ($P@k$) directly reflect experimental hit-confirmation efficiency.

## Derivation: $F_\beta$ harmonic weighting and Bayes-optimal cost-sensitive thresholds

To summarize precision and recall in a single scalar that penalizes collapse of either term, define the weighted harmonic mean $F_\beta$ ($\beta > 0$):

$$\frac{1}{F_\beta} = \frac{1}{1 + \beta^2}\left(\frac{1}{P} + \frac{\beta^2}{R}\right) \implies F_\beta = \frac{(1 + \beta^2) P R}{\beta^2 P + R}.$$

Setting $\beta = 1$ yields the standard $F_1$ score:

$$F_1 = \frac{2 P R}{P + R} = \frac{2\,\mathrm{TP}}{2\,\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}.$$

Unlike the arithmetic mean $(P + R)/2$, which stays above $0.5$ even when recall approaches zero at $P = 1$, the harmonic mean $F_1 \le 2\min(P, R)$ collapses to zero whenever either precision or recall collapses. Setting $\beta = 2$ ($F_2$) weights recall four times as strongly as precision (appropriate when missing a critical failure or rare active hit is far costlier than re-testing a false alarm); setting $\beta = 0.5$ ($F_{0.5}$) weights precision four times as strongly as recall (appropriate when confirmatory synthesis is expensive and only high-purity hits should advance).

Now derive the exact Bayes-optimal decision threshold $\tau^*$ under asymmetric misclassification costs. Let $C_{\mathrm{FP}} > 0$ be the cost of a false positive (e.g., running an unnecessary confirmatory assay) and $C_{\mathrm{FN}} > 0$ be the cost of a false negative (e.g., discarding a true active hit), with zero cost for correct classifications. Given a **well-calibrated** posterior probability $p = P(y = 1 \mid \mathbf{x})$, the expected costs of predicting $\hat{y} = 1$ versus $\hat{y} = 0$ are

$$\begin{aligned}
\mathbb{E}[\mathrm{Cost} \mid \hat{y} = 1, \mathbf{x}] &= (1 - p)\, C_{\mathrm{FP}}, \\
\mathbb{E}[\mathrm{Cost} \mid \hat{y} = 0, \mathbf{x}] &= p\, C_{\mathrm{FN}}.
\end{aligned}$$

Predicting positive minimizes expected cost whenever $(1 - p)C_{\mathrm{FP}} \le p C_{\mathrm{FN}}$, which rearranges immediately to

$$p \ge \tau^* = \frac{C_{\mathrm{FP}}}{C_{\mathrm{FP}} + C_{\mathrm{FN}}}.$$

Two consequences follow directly. First, the default threshold $\tau = 0.5$ is Bayes-optimal **only** when $C_{\mathrm{FP}} = C_{\mathrm{FN}}$. If missing a rare active hit costs $9$ times as much as a follow-up confirmation ($C_{\mathrm{FN}} = 9 C_{\mathrm{FP}}$), the optimal threshold drops to $\tau^* = 1 / (1 + 9) = 0.10$. Second, if a practitioner oversamples the minority class during training to equalize class proportions (changing training prevalence from $\pi_{\mathrm{true}}$ to $\pi_{\mathrm{train}} = 0.5$), the raw predicted probabilities become shifted in log-odds! Recovering calibrated deployment probabilities requires the exact prior-odds correction:

$$\operatorname{logit}(p_{\mathrm{true}}) = \operatorname{logit}(p_{\mathrm{train}}) + \ln\!\left(\frac{\pi_{\mathrm{true}}}{1 - \pi_{\mathrm{true}}}\right) - \ln\!\left(\frac{\pi_{\mathrm{train}}}{1 - \pi_{\mathrm{train}}}\right).$$

Failing to undo training-set resampling bias before applying $\tau^*$ causes massive over-flagging on real prevalence plates.

## Fully worked example

A synthetic library of $N = 10{,}000$ candidate materials contains $100$ true high-conductivity hits ($\pi = 0.010$). At threshold $\tau = 0.25$, a classifier achieves $\mathrm{TP} = 80$, $\mathrm{FP} = 120$, $\mathrm{FN} = 20$, and $\mathrm{TN} = 9{,}780$. Compute accuracy, precision, recall, FPR, $F_1$, $F_2$, and the Bayes-optimal threshold if a false negative costs $4.0$ times a false positive ($C_{\mathrm{FN}} = 4 C_{\mathrm{FP}}$).

1. **Accuracy vs. baseline:** $\mathrm{Acc} = (80 + 9780) / 10000 = 0.9860$ ($98.60\%$), which is actually **lower** than the $99.00\%$ accuracy of a useless all-negative classifier!
2. **Precision and recall:**

$$P = \frac{80}{80 + 120} = \frac{80}{200} = 0.4000\ (40.0\%), \qquad R = \frac{80}{80 + 20} = \frac{80}{100} = 0.8000\ (80.0\%).$$

3. **False positive rate:** $\mathrm{FPR} = 120 / (120 + 9780) = 120 / 9900 = 0.01212$ ($1.21\%$). Notice how a tiny $1.21\%$ FPR still cuts precision down to $40.0\%$ at $1\%$ prevalence.
4. **$F_1$ and $F_2$ scores:**

$$F_1 = \frac{2(0.40)(0.80)}{0.40 + 0.80} = \frac{0.64}{1.20} = 0.5333, \qquad F_2 = \frac{5(0.40)(0.80)}{4(0.40) + 0.80} = \frac{1.60}{2.40} = 0.6667.$$

5. **Cost-sensitive threshold:** $\tau^* = \frac{1}{1 + 4} = 0.200$. Because the operating threshold $0.25$ exceeds $0.200$, lowering the threshold slightly to $0.20$ will reduce expected assay cost—provided the model's probabilities are genuinely calibrated around $p \approx 0.20$.

## Regimes and model breakdown

Precision-recall analysis and cost-sensitive thresholding rely on two crucial assumptions: that the evaluation prevalence matches the deployment prevalence, and that predicted probabilities are calibrated near $\tau^*$. If prevalence shifts between pilot plates and production libraries, precision changes nonlinearly even when $\mathrm{TPR}$ and $\mathrm{FPR}$ remain unchanged. Likewise, tuning $\tau$ on the test set leaks evaluation information and inflates reported $F_1$; thresholds must be locked on a held-out validation fold. Finally, resampling techniques (SMOTE or naive oversampling) must never be applied before splitting folds, or duplicate/interpolated minority points will leak across train and validation splits (Lesson 13). All metrics here represent synthetic educational screens, not clinical diagnostic triage rules.
