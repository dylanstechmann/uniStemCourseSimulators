# Normal conjugacy and shared predictive uncertainty

The existing Beta–Binomial lesson updates a probability from binary observations. A continuous measured outcome requires a different likelihood. Here an unknown normal mean $\mu$ receives a normal prior while the observation variance $\sigma^2 > 0$ is stipulated to be known. Completing the square in the exponent derives the exact conjugate normal posterior, and a separate variance ledger distinguishes uncertainty about the parameter $\mu$ from variation of future observations and future averages. All numerical inputs are invented teaching values.

## Declare the conditional model and prior

Let $Y_1, \dots, Y_n$ be conditionally independent given a common unknown mean $\mu$, each normally distributed with mean $\mu$ and known variance $\sigma^2 > 0$, and place a normal prior on $\mu$ specified before observing the data:

$$
Y_1, \dots, Y_n \mid \mu \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(\mu, \sigma^2), \qquad \mu \sim \mathcal{N}(m_0, v_0) \quad (v_0 > 0).
$$

The unknown parameter $\mu$ is shared across all observations rather than redrawn independently for each observation. Expanding $\sum_{i=1}^n (y_i - \mu)^2 = \sum_{i=1}^n (y_i - \bar{y})^2 + n(\mu - \bar{y})^2$ shows that the likelihood depends on the data only through the sample mean $\bar{y}$ and sample size $n$:

$$
p(y_1, \dots, y_n \mid \mu) \propto \exp\!\left[-\frac{n(\mu - \bar{y})^2}{2\sigma^2}\right], \qquad p(\mu) \propto \exp\!\left[-\frac{(\mu - m_0)^2}{2 v_0}\right].
$$

Multiplying prior and likelihood adds their negative quadratic exponents. Collecting the $\mu^2$ and $\mu$ terms and completing the square yields the conjugate normal posterior $\mu \mid D \sim \mathcal{N}(m_n, v_n)$:

$$
\begin{aligned}
\frac{(\mu - m_0)^2}{2 v_0} + \frac{n(\mu - \bar{y})^2}{2\sigma^2} &= \frac{1}{2}\!\left(\frac{1}{v_0} + \frac{n}{\sigma^2}\right)\mu^2 - \left(\frac{m_0}{v_0} + \frac{n\bar{y}}{\sigma^2}\right)\mu + C_0 = \frac{(\mu - m_n)^2}{2 v_n} + C_1, \\
\frac{1}{v_n} &= \frac{1}{v_0} + \frac{n}{\sigma^2} \implies v_n = \left(\frac{1}{v_0} + \frac{n}{\sigma^2}\right)^{-1}, \\
m_n &= v_n\!\left(\frac{m_0}{v_0} + \frac{n\bar{y}}{\sigma^2}\right).
\end{aligned}
$$

Notice that **precision** is inverse variance ($\tau_0 = 1/v_0$, $\tau_{\text{data}} = n/\sigma^2$, $\tau_n = 1/v_n = \tau_0 + \tau_{\text{data}}$)—never inverse standard deviation. The posterior mean $m_n$ is the precision-weighted convex combination of $m_0$ and $\bar{y}$. A higher prior precision pulls $m_n$ more strongly toward $m_0$ under this model; it does not make a misspecified prior scientifically valid.

## Worked posterior and a new observation

Choose prior mean $m_0 = 5$ and prior variance $v_0 = 9$, known observation variance $\sigma^2 = 9$, sample size $n = 4$, and sample mean $\bar{y} = 8$. Evaluating posterior precision, variance, mean, and the predictive variance of one new observation gives

$$
\begin{aligned}
\frac{1}{v_n} &= \frac{1}{9} + \frac{4}{9} = \frac{5}{9} \implies v_n = \frac{9}{5} = 1.8, \qquad \operatorname{SD}(\mu \mid D) = \sqrt{1.8} \approx 1.34164, \\
m_n &= \frac{9}{5}\!\left(\frac{5}{9} + \frac{4 \times 8}{9}\right) = \frac{5 + 32}{5} = \frac{37}{5} = 7.4, \\
\operatorname{Var}(Y_{\text{new}} \mid D) &= \sigma^2 + v_n = 9 + \frac{9}{5} = \frac{54}{5} = 10.8, \qquad \operatorname{SD}(Y_{\text{new}} \mid D) = \sqrt{10.8} \approx 3.28634.
\end{aligned}
$$

The extra $\sigma^2$ term follows directly from the Law of Total Variance applied to $Y_{\text{new}} = \mu + \varepsilon_{\text{new}}$ (with $\varepsilon_{\text{new}} \sim \mathcal{N}(0, \sigma^2)$ independent of $\mu$):

$$
\begin{aligned}
E[Y_{\text{new}} \mid D] &= E\!\bigl[E[Y_{\text{new}} \mid \mu] \mid D\bigr] = E[\mu \mid D] = m_n, \\
\operatorname{Var}(Y_{\text{new}} \mid D) &= E\!\bigl[\operatorname{Var}(Y_{\text{new}} \mid \mu) \mid D\bigr] + \operatorname{Var}\!\bigl(E[Y_{\text{new}} \mid \mu] \mid D\bigr) = \sigma^2 + v_n.
\end{aligned}
$$

Thus $Y_{\text{new}} \mid D \sim \mathcal{N}(m_n,\, \sigma^2 + v_n)$. A credible interval for $\mu$ and a predictive interval for a single noisy future measurement share the same center $m_n = 7.4$ but have very different widths ($\sqrt{1.8}$ versus $\sqrt{10.8}$).

## Distinct rehearsal and a future average

Now work a distinct rehearsal with $m_0 = 4$, $v_0 = 4$, known observation variance $\sigma^2 = 16$, $n = 3$, and sample mean $\bar{y} = 6$:

$$
\begin{aligned}
\frac{1}{v_n} &= \frac{1}{4} + \frac{3}{16} = \frac{7}{16} \implies v_n = \frac{16}{7}, \qquad m_n = \frac{16}{7}\!\left(\frac{4}{4} + \frac{3 \times 6}{16}\right) = \frac{16 + 18}{7} = \frac{34}{7}, \\
\operatorname{Var}(Y_{\text{new}} \mid D) &= 16 + \frac{16}{7} = \frac{128}{7}, \qquad \operatorname{SD}(Y_{\text{new}} \mid D) = \sqrt{\frac{128}{7}} \approx 4.27618, \\
\operatorname{Var}\!\left(\bar{Y}_{\text{new},\,2} \;\middle|\; D\right) &= \frac{16}{2} + \frac{16}{7} = 8 + \frac{16}{7} = \frac{72}{7}, \qquad \operatorname{SD}\!\left(\bar{Y}_{\text{new},\,2} \;\middle|\; D\right) = \sqrt{\frac{72}{7}} \approx 3.20713.
\end{aligned}
$$

The variance $72/7$ quantifies prospective uncertainty for the average of $m = 2$ future observations *before* they are collected. It is not the updated posterior variance of $\mu$ *after* collecting two new measurements and conditioning on them.

A central approximate $95\%$ normal credible interval for $\mu$, using the explicitly supplied rounded normal quantile $1.96$, is

$$
\left[m_n - 1.96\sqrt{v_n},\;\; m_n + 1.96\sqrt{v_n}\right] = \left[\frac{34}{7} - 1.96\sqrt{\frac{16}{7}},\;\; \frac{34}{7} + 1.96\sqrt{\frac{16}{7}}\right] \approx [1.894,\; 7.820].
$$

Under this prior and likelihood, its conditional posterior probability is approximately $0.95$. That probability statement about $\mu$ given the observed data is distinct from a frequentist repeated-sampling coverage claim for a fixed true parameter.

## Future observations share parameter uncertainty

Conditional on a fixed value of $\mu$, two future observations $Y_{\text{new},1}$ and $Y_{\text{new},2}$ are independent. Once $\mu$ is integrated out over its posterior $\mathcal{N}(m_n, v_n)$, both share the same uncertain mean $\mu$, creating positive marginal covariance and correlation:

$$
\begin{aligned}
\operatorname{Cov}(Y_{\text{new},1},\, Y_{\text{new},2} \mid D) &= \operatorname{Cov}(\mu + \varepsilon_1,\, \mu + \varepsilon_2 \mid D) = \operatorname{Var}(\mu \mid D) = v_n = \frac{16}{7}, \\
\operatorname{Corr}(Y_{\text{new},1},\, Y_{\text{new},2} \mid D) &= \frac{v_n}{\sigma^2 + v_n} = \frac{16/7}{128/7} = \frac{1}{8}, \\
\operatorname{Var}\!\left(\bar{Y}_{\text{new},\,m} \;\middle|\; D\right) &= \frac{1}{m^2}\!\left[m(\sigma^2 + v_n) + m(m - 1)v_n\right] = \frac{\sigma^2}{m} + v_n.
\end{aligned}
$$

Treating future observations as marginally independent would drop the $m(m - 1)v_n$ covariance terms and wrongly claim that the variance of a future average shrinks to $(\sigma^2 + v_n)/m \to 0$. In reality, as $m \to \infty$, averaging $m$ prospective observations removes only observation noise $\sigma^2/m$, leaving the irreducible floor $v_n$ set by current uncertainty in $\mu$. Once new data are actually observed, updating the posterior reduces $v_n$ itself. Averaging prospective values under the current posterior and updating on realized observations are distinct operations.

## Model checks and boundaries

Stipulating known $\sigma^2$ is a strong modeling assumption. Replacing $\sigma^2$ by an empirical sample variance $s^2$ and keeping the exact same normal posterior formula changes the inferential procedure and requires explicit justification (for example, a joint normal–inverse-gamma prior leading to a Student-$t$ marginal posterior). Unknown variance, unequal conditional variances, clustering, covariates, and drifting means all require richer models. The existing nested-design lab explains why repeated subsamples do not automatically behave as conditionally independent units.

Retain the completed-square algebra, explicit variance units, and a sensitivity check against a second pre-specified prior. Simulation can verify conditional predictive moments numerically, but simulated coverage under an invented model never validates that model for real empirical measurements. Neither posterior concentration nor a narrow credible interval proves causality, unbiased sampling, or scientific importance.

[MIT OCW 18.05 Spring 2022 calendar](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/calendar/) classes 14–16 identify continuous-data/prior, conjugacy, and probability-interval scope. This is an original selected normal case, not the full Bayesian curriculum; no source text, exercise, or data is imported. The course remains partial and unreviewed.
