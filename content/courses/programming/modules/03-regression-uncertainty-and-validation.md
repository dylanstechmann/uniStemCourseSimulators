# Regression, uncertainty, and validation

Regression estimates a relationship between predictors and observations under a chosen model and loss function. For a simple line $\hat{y}_i=\hat{\beta}_0+\hat{\beta}_1 x_i$, ordinary least squares chooses the coefficients $(\hat{\beta}_0, \hat{\beta}_1)$ to minimize the sum of squared residuals $S(\beta_0, \beta_1) = \sum_{i=1}^n r_i^2$, where $r_i = y_i - \hat{y}_i$. Setting $\partial S/\partial \beta_0 = 0$ and $\partial S/\partial \beta_1 = 0$ yields the closed-form normal-equation solution:

$$
\hat{\beta}_1 = \frac{\sum_{i=1}^n (x_i - \bar{x})(y_i - \bar{y})}{\sum_{i=1}^n (x_i - \bar{x})^2} = \frac{S_{xy}}{S_{xx}}, \qquad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1 \bar{x},
$$

provided $S_{xx} = \sum_{i=1}^n (x_i - \bar{x})^2 > 0$. A small training residual sum describes fit to those observations; it does not show how well the model will predict new samples or whether the fitted relationship is causal.

## Residual scatter and uncertainty

Residuals $r_i = y_i - \hat{y}_i$ are observed differences between outcomes and fitted values. Their pattern can reveal curvature, changing variance, outliers, time dependence or unmodeled groups. A residual standard error summarizes their typical scale under the fitted model. With $n$ observations and $p$ estimated parameters (leaving $n - p$ residual degrees of freedom), an unbiased estimator of the error variance $\sigma^2$ under independent homoscedastic noise gives

$$
s=\sqrt{\frac{\sum_{i=1}^n r_i^2}{n-p}}.
$$

For residuals $0.1,-0.2,0.1,0,0$, the sum of squares is $\sum_{i=1}^5 r_i^2 = 0.01 + 0.04 + 0.01 + 0 + 0 = 0.06$. With $n=5$ and $p=2$, the residual standard error is $s = \sqrt{0.06/3} = \sqrt{0.02} \approx 0.1414$ in the outcome's units. This estimates scatter around the fitted model under its assumptions. It is not the standard error of every coefficient and is not, by itself, an uncertainty interval for one future observation.

Parameter uncertainty describes how uncertain the estimated coefficients and mean response $\hat{y}(x_0)$ are under a sampling model. Predictive uncertainty for a single new outcome $y_{\text{new}}(x_0)$ also includes irreducible residual variation $\sigma^2$, so under the classical linear model with independent errors of variance $\sigma^2$,

$$
\mathrm{SE}\!\left(\hat{y}(x_0)\right) = s\sqrt{\frac{1}{n} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}, \qquad \mathrm{SE}_{\text{pred}}\!\left(y_{\text{new}}(x_0)\right) = s\sqrt{1 + \frac{1}{n} + \frac{(x_0 - \bar{x})^2}{S_{xx}}}.
$$

Because of the leading $1$ under the square root, predictive uncertainty is strictly wider than uncertainty about the fitted mean — and both widen quadratically in $(x_0 - \bar{x})$ as $x_0$ moves away from the training centroid $\bar{x}$. Both depend on the design, noise assumptions and independence structure; a formula cannot repair a misspecified model or a biased sample.

## Validation must match the prediction target

Training error is optimistically tied to data used to fit the coefficients. A held-out set or cross-validation estimates performance on data excluded from fitting, provided every learned step is kept inside the training partition. For a partition into $G$ disjoint independent units (such as donors) $\mathcal{D}_1, \dots, \mathcal{D}_G$, the group cross-validation loss evaluates each unit using a pipeline $\mathcal{T}^{(-g)}$ and predictor $\hat{f}^{(-g)}$ fit strictly on $\mathcal{D} \setminus \mathcal{D}_g$:

$$
\widehat{\mathrm{Err}}_{\text{GCV}} = \frac{1}{G}\sum_{g=1}^{G} \frac{1}{|\mathcal{D}_g|} \sum_{i \in \mathcal{D}_g} \mathcal{L}\!\left(y_i,\; \hat{f}^{(-g)}\!\left(\mathcal{T}^{(-g)}(x_i)\right)\right).
$$

Scaling, imputation, feature selection and threshold choice must be fit or selected using training data only, then applied unchanged to that fold's held-out data. Looking at held-out results to revise the pipeline makes that data part of selection.

Rows are not always independent units. If several measurements come from one donor and the target is prediction for a new donor, keep all rows from a donor together in one split. A random row split can place the same donor on both sides, allowing donor-specific information to inflate apparent validation performance. Grouping should follow the intended use: a future-time target needs temporal separation, while a new-site target needs site-aware evidence. None of these splits alone proves external validity.

Report the split unit, preprocessing fit, model choices, metric and its denominator, and the uncertainty from limited independent groups. Examine residual patterns as well as one summary score. A lower held-out error is evidence under that validation design, not proof of causal mechanism or future performance in every population. The week-13 lesson develops grouped validation and threshold reporting with a constructed classifier example; neither lesson evaluates a real model or dataset.
