# Logistic regression and binary-outcome likelihood

A binary record has two possible values, coded here as $y=1$ or $y=0$. Logistic regression models how the probability of $y=1$ changes with a predictor while keeping every fitted probability between zero and one. This lesson constructs the Bernoulli likelihood directly from six invented records, then takes one transparent Newton step for an intercept and one predictor. The examples describe only synthetic teaching records; they supply no biological, clinical or classifier-performance claim.

## Learning objectives

By the end of this lesson, you should be able to:

1. Convert among log-odds, odds and probability, and construct a binary-outcome likelihood from observed records.
2. Compute the score, Hessian and a Newton update for a small intercept-plus-one-predictor logistic model, including an odds ratio on a stated predictor scale.
3. Bound interpretation for observational associations, case-control sampling and separation, including when no finite maximum-likelihood estimate exists.

## Bernoulli outcomes and the logit link

For one independent record, let $p_i=P(y_i=1\mid x_i)$ under the model. The Bernoulli probability mass is

$$P(y_i\mid p_i)=p_i^{y_i}(1-p_i)^{1-y_i}.$$

Thus a record with $y_i=1$ contributes $p_i$, and one with $y_i=0$ contributes $1-p_i$. For records that are independent conditional on the stated predictors, the likelihood is the product of those contributions, not their sum. A log transformation turns the product into a sum that is easier to differentiate:

$$\ell(\beta)=\sum_i[y_i\log p_i+(1-y_i)\log(1-p_i)].$$

The **odds** are $p/(1-p)$, and the **logit** is $\operatorname{logit}(p)=\log[p/(1-p)]$. Logistic regression sets the log-odds equal to a linear predictor:

$$\eta_i=\beta_0+\beta_1x_i,\qquad \log\frac{p_i}{1-p_i}=\eta_i,\qquad p_i=\frac{e^{\eta_i}}{1+e^{\eta_i}}=\frac{1}{1+e^{-\eta_i}}.$$

For example, $p=0.75$ gives odds $0.75/0.25=3$ and log-odds $\log3=1.099$. Conversely, $\eta=0.25$ gives $p=1/(1+e^{-0.25})=0.562$. Odds of 3 mean three units of probability on the event side per one unit on the non-event side; they do not mean $p=3$ or a risk ratio of 3.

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

At the starting coefficients $\beta_0^{(0)}=0$ and $\beta_1^{(0)}=0$, every row has $\eta_i=0$ and $p_i=1/2$. The likelihood is therefore $(1/2)^6=1/64=0.015625$, and

$$\ell(0,0)=6\log(1/2)=-4.159.$$

This number is not a probability that the model is true. Likelihood values depend on the model and data, and their useful comparisons are usually between parameter values for the same records.

## Score and Hessian from the raw rows

A convenient equivalent log-likelihood is

$$\ell(\beta)=\sum_i[y_i\eta_i-\log(1+e^{\eta_i})].$$

Differentiating once gives the **score**, the gradient of the log-likelihood:

$$U_0=\sum_i(y_i-p_i),\qquad U_1=\sum_ix_i(y_i-p_i).$$

At the zero starting point, $y_i-p_i$ is $-1/2$ for a zero outcome and $+1/2$ for a one outcome. Hence

$$U_0=3-6(1/2)=0,\qquad U_1=\sum x_iy_i-(1/2)\sum x_i=3-(1/2)(4)=1.$$

The Hessian is the matrix of second derivatives. Because $dp_i/d\eta_i=p_i(1-p_i)$,

$$H=-X^TWX,\qquad w_i=p_i(1-p_i),$$

where row $i$ of $X$ is $(1,x_i)$ and $W$ is diagonal with entries $w_i$. At the start every $w_i=1/4$. Using $\sum x_i=4$ and $\sum x_i^2=10$,

$$H^{(0)}=-\frac14\begin{pmatrix}6&4\\4&10\end{pmatrix}=\begin{pmatrix}-1.5&-1\\-1&-2.5\end{pmatrix}.$$

The negative Hessian is consistent with a local maximum. The corresponding information matrix is $I=-H=X^TWX$.

## One Newton update, without hiding the arithmetic

Newton's method solves the linearized score equation. For maximizing $\ell$, the update is

$$\beta^{(k+1)}=\beta^{(k)}-H(\beta^{(k)})^{-1}U(\beta^{(k)})=\beta^{(k)}+I(\beta^{(k)})^{-1}U(\beta^{(k)}).$$

At our start,

$$I^{(0)}=\begin{pmatrix}1.5&1\\1&2.5\end{pmatrix},\qquad \det I^{(0)}=1.5(2.5)-1=2.75,$$

so

$$\beta^{(1)}=\begin{pmatrix}0\\0\end{pmatrix}+\frac1{2.75}\begin{pmatrix}2.5&-1\\-1&1.5\end{pmatrix}\begin{pmatrix}0\\1\end{pmatrix}=\begin{pmatrix}-0.363636\\0.545455\end{pmatrix}.$$

Recomputing all six probabilities at these new coefficients, rather than reusing $p_i=1/2$, gives $\ell(-0.363636,0.545455)=-3.880$. The increase from $-4.159$ supports the direction of this single step, but one step is not declared a converged fit. A real iteration would recompute the score and information and check a stated stopping rule.

## Predictor scale and the odds ratio

A one-unit increase in $x$ adds $\beta_1$ to the log-odds and multiplies the odds by $e^{\beta_1}$. At the one-step value, the one-unit odds ratio is $e^{0.545455}=1.725$. For a two-unit increase, multiply by $e^{2\beta_1}=2.977$, not by $2e^{\beta_1}$. If $x$ were rescaled to $x^*=10x$, the same fitted predictions would require a slope $\beta_1/10$ and a ten-unit-of-$x$ statement would need careful conversion to the new units. An odds ratio is not generally the ratio of probabilities; [lesson 26](26-categorical-outcomes-two-by-two-tables.md) compares those quantities.

## Association, sampling design and separation

**Association is not causation.** If a synthetic DNA-editing audit found that higher monitoring scores were associated with a binary review flag, that coefficient alone would not show that changing the score would change the outcome. Allocation, confounding, measurement and the independent unit remain relevant; the model does not repair the design.

**Case-control sampling limits the intercept.** If cases and controls are sampled at chosen, unequal rates, their sample fraction need not equal population prevalence. An unadjusted intercept therefore need not estimate a population baseline risk or produce calibrated absolute probabilities. Under the usual logistic case-control assumptions, a slope odds ratio can remain transportable while the intercept shifts with sampling. Recovering absolute risks needs external sampling or prevalence information and an appropriate correction.

**Separation can prevent a finite MLE.** Consider four records $(x,y)=(0,0),(0,0),(1,1),(1,1)$. Every positive outcome has larger $x$ than every zero outcome. As the slope grows toward infinity and the intercept moves to keep the boundary between the groups, fitted probabilities approach zero or one and the likelihood approaches its supremum. No finite coefficient pair attains it. A very large estimate, a convergence warning or an enormous standard error is a reason to inspect the data and model, not evidence of an enormous validated effect. More information or a deliberately chosen penalized model may be considered, but those analyses are outside this lesson.

## Common mistakes

- Adding row probabilities instead of multiplying independent Bernoulli contributions.
- Treating log-odds as odds or an odds ratio as a risk ratio.
- Using $-H^{-1}U$ with $H=-X^TWX$ and then also changing the sign of $H$ a second time.
- Reporting $e^{\beta_1}$ for a predictor increment other than one unit.
- Calling one Newton update a converged maximum without checking the score.
- Interpreting an observational coefficient as an intervention effect or a case-control intercept as population prevalence.

## Limits and comparator scope

This is a hand-checkable introduction, not a complete generalized-linear-model unit. Iteration diagnostics, standard-error inference, multiple predictors, regularization, missing outcomes and dependent-data likelihoods are not developed. For dependent or paired units, start with [lesson 9](09-variability-technical-error-and-pseudoreplication.md); do not treat repeated images as independent rows. The [ROC lesson](29-roc-auc-and-held-out-decision-evaluation.md) concerns ranking and held-out decisions rather than fitting this likelihood.

The University of South Carolina [STAT 205 Fall 2011 syllabus and schedule](https://people.stat.sc.edu/hansont/stat205/SyllabusF11.pdf) lists logistic regression on November 22; its schedule and stated Bernoulli/continuous-predictor scope were re-read on 2026-11-28. The MIT OpenCourseWare [18.05 Spring 2022 syllabus](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/syllabus/) and [calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) were also re-read that date: they list likelihood/MLE and linear/multiple regression, but do not list logistic regression or ROC sessions. These links are scope comparators only. All prose, derivations, tables and questions here are original and AI-assisted; no comparator wording, question, figure, note or data was copied or adapted.
