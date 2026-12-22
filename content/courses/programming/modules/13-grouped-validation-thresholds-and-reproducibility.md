# Grouped validation, thresholds and reproducible reports

**Status:** original formative instruction with substantial AI assistance. All donors, labels, scores and decisions below are synthetic. This lesson connects the preserved regression reading to the classifier case. It describes evidence needed for a computational comparison, not deployment or a clinical recommendation.

## Learning objectives

1. Compute classification metrics with explicit denominators and a stated threshold rule.
2. Identify group and preprocessing leakage relative to a chosen prediction target.
3. Plan a reproducible report that distinguishes model selection from final evaluation.

## Define what a held-out unit means

A row can be a measurement while a donor is the independent unit for a generalization question. If multiple rows come from each donor, a random row split can put the same donor in training and evaluation. A flexible model may use donor-specific information that would not be available for a new donor. Such a split estimates performance for its own information setting; it does not automatically estimate performance on unseen donors.

For a target of unseen-donor prediction, enforce disjoint donor sets $\mathcal{G}_{\text{train}} \cap \mathcal{G}_{\text{eval}} = \emptyset$ so every donor sits entirely in one split. For a future-time target, retain temporal order ($t_{\text{train}} < t_{\text{eval}}$) and avoid using future observations while constructing earlier features. Group separation alone does not prevent temporal leakage. Batch, device and site identities can also define dependence or a relevant shift. The target determines which separation is needed.

Data cleaning rules selected from the full dataset can leak information even when model fitting uses only training rows. Under a training-only preprocessing contract, a centering or scaling transform applied to held-out input $x$ uses statistics fit strictly on $\mathcal{D}_{\text{train}}$:

$$
\tilde{x} = \frac{x - \mu_{\text{train}}}{\sigma_{\text{train}}}, \qquad \mu_{\text{train}} = \frac{1}{|\mathcal{D}_{\text{train}}|}\sum_{i \in \mathcal{D}_{\text{train}}} x_i,
$$

rather than global statistics across $\mathcal{D}_{\text{train}} \cup \mathcal{D}_{\text{eval}}$. For example, training values $[0, 2]$ have $\mu_{\text{train}} = 1$; pooling held-out values $[100, 102]$ gives global mean $\mu_{\text{all}} = 51$. A transform trained on all four records is numerically reproducible, but does not follow a training-only preprocessing contract.

## Metrics are conditional counts

Given continuous score $s_i$ and threshold $\tau$, define the predicted label $\hat{y}_i(\tau) = \mathbf{1}\{s_i \ge \tau\}$. Specify equality at the threshold, label encoding ($y_i \in \{0, 1\}$) and the observation unit. True positives ($\mathrm{TP}$) are positive labels predicted positive; false positives ($\mathrm{FP}$) are negative labels predicted positive; false negatives ($\mathrm{FN}$) are positive labels predicted negative; true negatives ($\mathrm{TN}$) are negative labels predicted negative, with total count $N = \mathrm{TP} + \mathrm{FP} + \mathrm{FN} + \mathrm{TN}$.

With explicit denominators, the core threshold metrics are

$$
\mathrm{Sens} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FN}}, \qquad
\mathrm{Prec} = \frac{\mathrm{TP}}{\mathrm{TP} + \mathrm{FP}}, \qquad
\mathrm{Spec} = \frac{\mathrm{TN}}{\mathrm{TN} + \mathrm{FP}}, \qquad
\mathrm{Acc} = \frac{\mathrm{TP} + \mathrm{TN}}{N}, \qquad
F_1 = \frac{2\,\mathrm{TP}}{2\,\mathrm{TP} + \mathrm{FP} + \mathrm{FN}}.
$$

These denominators answer different questions. When a denominator is zero (such as $\mathrm{TP} + \mathrm{FP} = 0$), report the metric as undefined under the declared rule rather than silently inventing a value. A library may offer conventions for that case, but a report must identify the convention.

Because precision depends on the positive prevalence $\pi = (\mathrm{TP} + \mathrm{FN})/N$ via Bayes' rule,

$$
\mathrm{Prec} = \frac{\pi \cdot \mathrm{Sens}}{\pi \cdot \mathrm{Sens} + (1 - \pi)(1 - \mathrm{Spec})},
$$

high accuracy at low prevalence can hide total failure on positives. A majority-negative classifier on $N = 1000$ observations with $10$ positive labels ($\pi = 0.01$) achieves $\mathrm{Acc} = 990/1000 = 99\%$, $\mathrm{Sens} = 0/10 = 0$, and undefined precision ($0/0$) because it predicts no positives. High accuracy therefore coexists with missing every positive. The preserved case asks for additional metrics and validation checks for exactly this reason. Neither a more elaborate algorithm nor another decimal place in accuracy solves the denominator problem.

## Thresholds belong to the selection process

Changing $\tau$ trades false positives against false negatives. Compare thresholds using training/validation information appropriate to the intended decision, then lock the selected rule $\tau^*$ before final evaluation. Selecting the best threshold on the final test set and reporting that same set as untouched overstates the independence of the estimate. Repeating this across many candidate models compounds selection effects.

Nested evaluation or a separate untouched test set can separate selection from evaluation. Cross-validation folds still need group and time rules consistent with the target. Stratification addresses label balance; it does not prevent the same donor appearing on both sides. A split can be perfectly reproducible and inappropriate for the question.

Calibration is also different from classification accuracy. It asks whether stated probabilities align with observed frequencies across relevant conditions ($\mathbb{P}(Y = 1 \mid \hat{p} = p) \approx p$). Ranking metrics, threshold metrics and calibration assess different aspects of prediction. A score of $0.8$ is not automatically an $80\%$ validated probability just because it lies in $[0, 1]$.

## Worked example

Eight synthetic observations have labels $y = [1, 0, 1, 0, 0, 1, 0, 0]$ and scores $s = [0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2]$. At threshold $\tau = 0.5$ with equality positive ($s_i \ge 0.5$), $(\mathrm{TP}, \mathrm{FP}, \mathrm{FN}, \mathrm{TN}) = (2, 3, 1, 2)$, giving

$$
\mathrm{Sens} = \frac{2}{3}, \qquad \mathrm{Prec} = \frac{2}{5}, \qquad \mathrm{Spec} = \frac{2}{5}, \qquad \mathrm{Acc} = \frac{4}{8} = 0.5, \qquad F_1 = \frac{4}{4 + 3 + 1} = 0.5.
$$

At threshold $\tau = 0.7$, $\mathrm{TP} = 2$ stays unchanged while $\mathrm{FP}$ drops to $1$, $\mathrm{FN} = 1$, and $\mathrm{TN}$ rises to $4$: accuracy becomes $6/8 = 0.75$, precision becomes $2/3$, and $F_1 = 4/6 = 2/3$. This synthetic comparison illustrates threshold effects; it supplies no decision cost or validated threshold for a real setting. Choosing $\tau = 0.7$ only because this small evaluation table looks better would turn the table into selection data.

Now assign two adjacent records to each of four donors ($G = 4$). A split placing each donor's first record in training and second in evaluation has $|\mathcal{G}_{\text{train}} \cap \mathcal{G}_{\text{eval}}| = 4$ overlapping donors, even though row identifiers are unique. A split keeping donors $1$ and $2$ in training and donors $3$ and $4$ in evaluation satisfies $\mathcal{G}_{\text{train}} \cap \mathcal{G}_{\text{eval}} = \emptyset$ (zero donor overlap). It has fewer independent groups than rows, and does not establish generalization to another site or future time.

## Reproducibility is a chain of artifacts

Record immutable raw inputs, parsing and exclusion rules, split assignments, training-only transformations, code revision, dependency versions, candidate-selection procedure and final threshold $\tau^*$. A pseudorandom seed alone does not specify the algorithm, software version or order of inputs. Preserve split identifiers directly when exact reconstruction matters. A plot should expose counts, units, threshold and grouping rather than present a single score without context.

Keep the final evaluation report separate from exploratory selection reports. If the final set is consulted to change the model, disclose that use and treat its later score accordingly. Reproducible leakage is still leakage; provenance allows it to be detected, not excused.

## Common mistakes

Equating accuracy with usefulness, treating dependent rows as independent donors, fitting preprocessing on the full file and hiding undefined precision are common failures. Another is using the final score to tune a threshold while still calling the set untouched. Report what information was available at each stage.

## Limits of this lesson

Small constructed counts do not establish clinical utility, transportability or uncertainty intervals. Choices assess selected evidence decisions, not implementation or essay quality. The official [scikit-learn grouped cross-validation guidance](https://scikit-learn.org/stable/modules/cross_validation.html) is link-only. Original counts and explanations are CC BY 4.0. The package remains partial and unreviewed; no third-party dataset or example was imported.
