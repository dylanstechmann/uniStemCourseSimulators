# Logistic regression and binary-outcome likelihood

A binary record has two possible values, coded here as $y = 1$ or $y = 0$. Logistic regression models how the probability of $y = 1$ changes with a predictor while keeping every fitted probability strictly between zero and one. This lesson constructs the Bernoulli likelihood directly from six invented records, then derives the score, Hessian, and one transparent Newton–Raphson step for an intercept and one predictor. The examples describe only synthetic teaching records; they supply no biological, clinical, or classifier-performance claim.

## Learning objectives

By the end of this lesson, you should be able to:

1. Convert among log-odds, odds and probability, and construct a binary-outcome likelihood from observed records.
2. Compute the score, Hessian and a Newton update for a small intercept-plus-one-predictor logistic model, including an odds ratio on a stated predictor scale.
3. Bound interpretation for observational associations, case-control sampling and separation, including when no finite maximum-likelihood estimate exists.

## Bernoulli outcomes and the logit link

For one independent binary record $i$, let $p_i = P(y_i = 1 \mid x_i) \in (0, 1)$ under the model. The Bernoulli probability mass function, the joint likelihood over conditionally independent records, and its natural logarithm are

$$
\begin{aligned}
P(y_i \mid p_i) &= p_i^{y_i}(1 - p_i)^{1 - y_i}, \\
L(\beta) &= \prod_{i=1}^{n} p_i^{y_i}(1 - p_i)^{1 - y_i}, \\
\ell(\beta) &= \ln L(\beta) = \sum_{i=1}^{n} \bigl[y_i \ln p_i + (1 - y_i)\ln(1 - p_i)\bigr].
\end{aligned}
$$

Thus a record with $y_i = 1$ contributes $p_i$ to the product, and one with $y_i = 0$ contributes $1 - p_i$. For conditionally independent records, the joint likelihood is the product of those row probabilities, never their sum; taking logarithms turns that product into an additive log-likelihood that is far easier to differentiate.

The **odds** are $p / (1 - p)$, and the **logit** (log-odds) link is $\operatorname{logit}(p) = \ln[p / (1 - p)]$. Logistic regression equates the log-odds to a linear predictor $\eta_i$, and inverting the logit maps any real $\eta_i \in (-\infty, \infty)$ smoothly into $(0, 1)$:

$$
\begin{aligned}
\eta_i &= \beta_0 + \beta_1 x_i = \ln\frac{p_i}{1 - p_i}, \\
\operatorname{odds}_i &= \frac{p_i}{1 - p_i} = e^{\eta_i}, \qquad p_i = \frac{e^{\eta_i}}{1 + e^{\eta_i}} = \frac{1}{1 + e^{-\eta_i}}.
\end{aligned}
$$

For example, $p = 0.75$ gives odds $0.75 / 0.25 = 3$ and log-odds $\ln 3 \approx 1.099$. Conversely, $\eta = 0.25$ gives $p = 1/(1 + e^{-0.25}) \approx 0.562$. Odds of $3$ mean three units of probability on the event side per one unit on the non-event side; they do not mean $p = 3$ or a risk ratio of $3$.

## Six records and their likelihood

Suppose a synthetic organoid image audit records a centered score $x$ and a binary review flag $y$. The names are teaching context only, and the values are invented:

| Record | $x$ | $y$ |
| --- | ---: | ---: |
| a | −1 | 0 |
| b | 0 | 0 |
| c | 0 | 1 |
| d | 1 | 1 |
| e | 2 | 1 |
| f | 2 | 0 |

At the starting coefficients $\beta^{(0)} = (\beta_0^{(0)}, \beta_1^{(0)})^{\top} = (0, 0)^{\top}$, every row has $\eta_i = 0$ and $p_i = 1/2$. Evaluating the joint likelihood and log-likelihood gives

$$
\begin{aligned}
L(0, 0) &= \left(\frac{1}{2}\right)^6 = \frac{1}{64} = 0.015625, \\
\ell(0, 0) &= 6 \ln\!\left(\frac{1}{2}\right) = -6 \ln 2 \approx -4.159.
\end{aligned}
$$

This value is not a probability that the model is true. Likelihood values depend on the model and sample size, and their meaningful comparisons are between candidate parameter vectors evaluated on the exact same dataset.

## Score and Hessian from the raw rows

Substituting $p_i = e^{\eta_i}/(1 + e^{\eta_i})$ and $1 - p_i = 1/(1 + e^{\eta_i})$ into $\ell(\beta)$ simplifies the log-likelihood to canonical exponential-family form, from which the **score vector** $U(\beta) = \nabla_\beta \ell(\beta)$ follows immediately using $\frac{d}{d\eta}\ln(1 + e^\eta) = p$:

$$
\begin{aligned}
\ell(\beta) &= \sum_{i=1}^{n}\bigl[y_i \eta_i - \ln(1 + e^{\eta_i})\bigr], \\
U_0(\beta) &= \frac{\partial \ell}{\partial \beta_0} = \sum_{i=1}^{n}(y_i - p_i), \qquad U_1(\beta) = \frac{\partial \ell}{\partial \beta_1} = \sum_{i=1}^{n} x_i(y_i - p_i), \\
U(\beta) &= X^{\top}(y - p).
\end{aligned}
$$

At $\beta^{(0)} = (0, 0)^{\top}$, every $p_i = 1/2$, so $y_i - p_i = -1/2$ for $y_i = 0$ and $+1/2$ for $y_i = 1$. With $\sum y_i = 3$, $\sum x_i = 4$, and $\sum x_i y_i = 0 + 1 + 2 = 3$,

$$
U_0(0, 0) = 3 - 6\!\left(\frac{1}{2}\right) = 0, \qquad U_1(0, 0) = \sum_{i=1}^{6} x_i y_i - \frac{1}{2}\sum_{i=1}^{6} x_i = 3 - \frac{1}{2}(4) = 1.
$$

Differentiating a second time via $\frac{dp_i}{d\eta_i} = p_i(1 - p_i) \equiv w_i$ yields the **Hessian matrix** $H(\beta) = \nabla^2_\beta \ell(\beta)$ and the **observed information matrix** $I(\beta) = -H(\beta)$:

$$
\begin{aligned}
H(\beta) &= -X^{\top} W X = -\begin{pmatrix} \sum_i w_i & \sum_i x_i w_i \\ \sum_i x_i w_i & \sum_i x_i^2 w_i \end{pmatrix}, \qquad W = \operatorname{diag}(w_1, \dots, w_n), \\
H^{(0)} &= -\frac{1}{4}\begin{pmatrix} 6 & 4 \\ 4 & 10 \end{pmatrix} = \begin{pmatrix} -1.5 & -1 \\ -1 & -2.5 \end{pmatrix}, \qquad I^{(0)} = -H^{(0)} = \begin{pmatrix} 1.5 & 1 \\ 1 & 2.5 \end{pmatrix},
\end{aligned}
$$

using $w_i = (1/2)(1/2) = 1/4$, $\sum x_i = 4$, and $\sum x_i^2 = (-1)^2 + 0 + 0 + 1^2 + 2^2 + 2^2 = 10$. Because every weight $w_i > 0$ and the design matrix $X$ has full column rank, $I(\beta)$ is symmetric positive definite and $H(\beta)$ is negative definite, ensuring strict concavity of $\ell(\beta)$.

## One Newton update, without hiding the arithmetic

Newton–Raphson solves the linearized score equation $U(\beta^{(k)}) + H(\beta^{(k)})(\beta^{(k+1)} - \beta^{(k)}) = 0$:

$$
\begin{aligned}
\beta^{(k+1)} &= \beta^{(k)} - H(\beta^{(k)})^{-1} U(\beta^{(k)}) = \beta^{(k)} + I(\beta^{(k)})^{-1} U(\beta^{(k)}), \\
\det I^{(0)} &= (1.5)(2.5) - 1^2 = 3.75 - 1 = 2.75, \\
\beta^{(1)} &= \begin{pmatrix} 0 \\ 0 \end{pmatrix} + \frac{1}{2.75}\begin{pmatrix} 2.5 & -1 \\ -1 & 1.5 \end{pmatrix}\begin{pmatrix} 0 \\ 1 \end{pmatrix} = \begin{pmatrix} -1 / 2.75 \\ 1.5 / 2.75 \end{pmatrix} = \begin{pmatrix} -4/11 \\ 6/11 \end{pmatrix} \approx \begin{pmatrix} -0.363636 \\ 0.545455 \end{pmatrix}.
\end{aligned}
$$

Recomputing all six linear predictors $\eta_i^{(1)} = -4/11 + (6/11)x_i$ and probabilities $p_i^{(1)} = (1 + e^{-\eta_i^{(1)}})^{-1}$—rather than reusing $p_i = 1/2$—gives $\ell(-0.363636, 0.545455) \approx -3.880$. The increase from $-4.159$ to $-3.880$ confirms that the Newton step ascends $\ell(\beta)$, but one step is not declared a converged maximum-likelihood fit. Full estimation iterates until the score norm $\|U(\beta^{(k)})\|$ and step size $\|\beta^{(k+1)} - \beta^{(k)}\|$ satisfy a stated convergence criterion.

## Predictor scale and the odds ratio

Increasing $x$ by $\Delta x$ adds $\beta_1 \Delta x$ to the log-odds and therefore multiplies the odds by $e^{\beta_1 \Delta x}$:

$$
\begin{aligned}
\operatorname{OR}(\Delta x) &= \frac{\operatorname{odds}(x + \Delta x)}{\operatorname{odds}(x)} = \frac{\exp\bigl(\beta_0 + \beta_1(x + \Delta x)\bigr)}{\exp(\beta_0 + \beta_1 x)} = e^{\beta_1 \Delta x}, \\
\Delta x = 1 &: \quad e^{0.545455} \approx 1.725, \\
\Delta x = 2 &: \quad e^{2(0.545455)} = (1.725)^2 \approx 2.977 \ne 2\,e^{0.545455}.
\end{aligned}
$$

If $x$ is rescaled to $x^* = 10x$, keeping the fitted linear predictor invariant ($\beta_1^* x^* = \beta_1 x$) forces $\beta_1^* = \beta_1 / 10$, so any reported odds ratio must state the exact predictor increment and units. Remember that an odds ratio is not generally a ratio of probabilities; [lesson 26](26-categorical-outcomes-two-by-two-tables.md) contrasts those two scales.

## Association, sampling design and separation

**Association is not causation.** If a synthetic DNA-editing audit found that higher monitoring scores were associated with a binary review flag, that coefficient alone would not show that changing the score would change the outcome. Allocation, confounding, measurement, and the independent unit remain relevant; the logistic model does not repair the study design.

**Case-control sampling limits the intercept.** If cases ($y = 1$) and controls ($y = 0$) are sampled at investigator-chosen rates, the sample fraction need not match population prevalence. An unadjusted intercept $\hat{\beta}_0$ therefore shifts by the log sampling-rate ratio and does not yield calibrated population probabilities. Under standard logistic case-control assumptions, the slope log-odds ratio $\beta_1$ remains transportable while absolute risks require external prevalence or sampling weights.

**Separation can prevent a finite MLE.** Consider four synthetic records $(x, y) \in \{(0, 0), (0, 0), (1, 1), (1, 1)\}$, where every $y = 1$ record has strictly larger $x$ than every $y = 0$ record. Parameterizing the separating boundary midpoint at $x = 1/2$ by $\beta_0 = -k/2$ and $\beta_1 = k$ gives $\eta = -k/2$ at $x = 0$ and $\eta = +k/2$ at $x = 1$:

$$
\ell\!\left(-\frac{k}{2},\; k\right) = -4\ln\!\left(1 + e^{-k/2}\right) < 0, \qquad \lim_{k \to \infty} \ell\!\left(-\frac{k}{2},\; k\right) = 0.
$$

Every finite $(\beta_0, \beta_1)$ yields strictly interior probabilities $p_i \in (0, 1)$ and therefore $\ell(\beta_0, \beta_1) < 0$, whereas the log-likelihood increases monotonically toward its supremum $0$ as $k \to \infty$. No finite coefficient pair attains it. A huge slope estimate, a convergence warning, or an enormous Wald standard error is a signal to inspect the data for complete or quasi-complete separation—not evidence of an enormous validated effect. Additional data or a deliberately chosen penalized likelihood may be considered, though those methods lie outside this lesson.

## Common mistakes

- Adding row probabilities instead of multiplying independent Bernoulli contributions.
- Treating log-odds as odds, or treating an odds ratio as a risk ratio.
- Writing $\beta^{(k+1)} = \beta^{(k)} - H^{-1} U$ with $H = -X^{\top} W X$ and accidentally flipping the sign a second time.
- Reporting $e^{\beta_1}$ for a predictor increment other than one unit, or multiplying $e^{\beta_1}$ by $2$ instead of squaring it for a two-unit change.
- Calling one Newton update a converged maximum without verifying that $U(\beta) \approx 0$.
- Interpreting an observational logistic slope as an intervention effect or a case-control intercept as population prevalence.

## Limits and comparator scope

This is a hand-checkable introduction, not a complete generalized-linear-model unit. Iteration diagnostics, standard-error inference, multiple predictors, regularization, missing outcomes, and dependent-data likelihoods are not developed. For dependent or paired units, start with [lesson 9](09-variability-technical-error-and-pseudoreplication.md); do not treat repeated images as independent rows. The [ROC lesson](29-roc-auc-and-held-out-decision-evaluation.md) concerns ranking and held-out decisions rather than fitting this likelihood.

The University of South Carolina [STAT 205 Fall 2011 syllabus and schedule](https://people.stat.sc.edu/hansont/stat205/SyllabusF11.pdf) lists logistic regression on November 22; its schedule and stated Bernoulli/continuous-predictor scope were re-read on 2026-11-28. The MIT OpenCourseWare [18.05 Spring 2022 syllabus](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) were also re-read that date: they list likelihood/MLE and linear/multiple regression, but do not list logistic regression or ROC sessions. These links are scope comparators only. All prose, derivations, tables, and questions here are original and AI-assisted; no comparator wording, question, figure, note, or data was copied or adapted.
