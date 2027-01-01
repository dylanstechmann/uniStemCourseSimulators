# Normal–normal conjugate updating: precision ledger, prior sensitivity and posterior prediction

The existing Beta–Binomial lesson handles a bounded proportion with binary observations. A continuous measured outcome with a normal sampling model requires a different conjugate calculation and a different predictive variance. This lesson develops the known-variance normal–normal update through a precision ledger, compares it with the Beta–Binomial and finite-prior updates, and records the limits of the model. All numbers and tables are invented teaching values.

## Model, prior and precision ledger

Let $Y_1,\dots,Y_n$ be conditionally independent given a common unknown mean $\mu$, each with a normal distribution of mean $\mu$ and a **stipulated known** variance $\sigma^2>0$:

$$
Y_1,\dots,Y_n \mid \mu \stackrel{\text{i.i.d.}}{\sim} \mathcal{N}(\mu,\sigma^2), \qquad \mu \sim \mathcal{N}(m_0,v_0) \quad (v_0>0).
$$

The normal likelihood depends on the observations only through the sample mean $\bar{y}$ and sample size $n$. Expanding $\sum_{i=1}^n (y_i-\mu)^2 = \sum_{i=1}^n (y_i-\bar{y})^2 + n(\mu-\bar{y})^2$ gives

$$
L(\mu) \propto \exp\!\left[-\frac{n(\mu-\bar{y})^2}{2\sigma^2}\right], \qquad p(\mu) \propto \exp\!\left[-\frac{(\mu-m_0)^2}{2v_0}\right].
$$

Multiplying the prior and likelihood adds their negative quadratic exponents. It is cleaner to write **precision**, the inverse variance $\tau=1/v$, rather than variance:

$$
\begin{aligned}
\tau_0 &= \frac{1}{v_0}, \qquad \tau_{\text{data}} = \frac{n}{\sigma^2}, \qquad \tau_n = \tau_0 + \tau_{\text{data}} = \frac{1}{v_0} + \frac{n}{\sigma^2}, \\
v_n &= \frac{1}{\tau_n}, \qquad m_n = \frac{\tau_0 m_0 + \tau_{\text{data}}\,\bar{y}}{\tau_n}.
\end{aligned}
$$

Thus the posterior is $\mu \mid D \sim \mathcal{N}(m_n,v_n)$. Precisions add, variances do not; the posterior mean is the precision-weighted average of the prior mean and the sample mean. The prior share of posterior precision is the number $\tau_0/\tau_n$ between zero and one.

## Worked posterior and posterior predictive for a new observation

Take a synthetic prior mean $m_0=10$ and prior variance $v_0=4$, known observation variance $\sigma^2=16$, sample size $n=4$, and sample mean $\bar{y}=13$. The precision ledger is

$$
\begin{aligned}
\tau_0 &= \frac{1}{4} = 0.25, \qquad \tau_{\text{data}} = \frac{4}{16} = 0.25, \\
\tau_n &= \frac{1}{4} + \frac{4}{16} = \frac{1}{2} = 0.5, \qquad v_n = 2, \\
m_n &= \frac{(1/4)(10) + (1/4)(13)}{1/2} = \frac{10+13}{2} = 11.5.
\end{aligned}
$$

The posterior variance for the mean is $v_n=2$, so the posterior standard deviation is $\sqrt{2}\approx 1.41421$. Notice that the two equal precisions give equal prior and data weights; the posterior mean lies exactly halfway between $10$ and $13$.

A future observation $Y_{\text{new}}$ is not the parameter $\mu$: even after conditioning on the data, it includes a fresh observation error $\varepsilon_{\text{new}}\sim\mathcal{N}(0,\sigma^2)$ independent of $\mu$. Therefore

$$
\begin{aligned}
E[Y_{\text{new}}\mid D] &= E[E[Y_{\text{new}}\mid \mu]\mid D] = m_n = 11.5, \\
\operatorname{Var}(Y_{\text{new}}\mid D) &= E[\operatorname{Var}(Y_{\text{new}}\mid \mu)\mid D] + \operatorname{Var}(E[Y_{\text{new}}\mid \mu]\mid D) \\
&= \sigma^2 + v_n = 16 + 2 = 18,
\end{aligned}
$$

so $Y_{\text{new}}\mid D \sim \mathcal{N}(11.5,18)$. Its standard deviation is $\sqrt{18}\approx 4.24264$, much wider than the posterior standard deviation $\sqrt{2}\approx 1.41421$ for the mean. Using the explicitly supplied rounded normal quantile $1.96$, an approximate $95\%$ predictive interval is

$$
\left[11.5 - 1.96\sqrt{18},\;\; 11.5 + 1.96\sqrt{18}\right] \approx [3.184,\; 19.816].
$$

This interval describes uncertainty about one new observation under the model; it is not a credible interval for $\mu$.

## Prior sensitivity table and a rehearsal

Keep the same synthetic data ($n=4$, $\bar{y}=13$, $\sigma^2=16$, so $\tau_{\text{data}}=0.25$) and prior mean $m_0=10$, but vary the prior variance $v_0$:

| Prior variance $v_0$ | Prior precision $\tau_0$ | Posterior variance $v_n$ | Posterior mean $m_n$ | Prior weight share $\tau_0/\tau_n$ | Predictive variance $\sigma^2+v_n$ | Predictive SD |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0.8 | 10.6 | 0.8 | 16.8 | 4.09878 |
| 4 | 0.25 | 2 | 11.5 | 0.5 | 18 | 4.24264 |
| 16 | 0.0625 | 3.2 | 12.4 | 0.2 | 19.2 | 4.38178 |

A tighter prior ($v_0=1$, larger precision) pulls the posterior mean toward $10$ and lowers the posterior and predictive variances. A looser prior ($v_0=16$) moves the posterior mean toward the sample mean $13$ and increases both variances. The table is a sensitivity check, not a way to select whichever prior gives a preferred answer.

A distinct rehearsal uses $m_0=2$, $v_0=9$, $\sigma^2=9$, $n=9$ and $\bar{y}=5$:

$$
\begin{aligned}
\tau_0 &= \frac{1}{9}, \qquad \tau_{\text{data}} = \frac{9}{9}=1, \qquad \tau_n = \frac{1}{9}+1 = \frac{10}{9}, \\
v_n &= \frac{1}{\tau_n} = \frac{9}{10} = 0.9, \\
m_n &= \frac{(1/9)(2) + 1(5)}{10/9} = \frac{47/9}{10/9} = 4.7, \\
\operatorname{Var}(Y_{\text{new}}\mid D) &= 9 + 0.9 = 9.9.
\end{aligned}
$$

## Comparison with Beta–Binomial and finite-prior updating

The conjugate structure differs by sampling model, not by a universal “add the data” rule:

| Update | Prior | Likelihood / sufficient data | Posterior update | New-observation prediction |
| --- | --- | --- | --- | --- |
| Finite prior (lesson 16) | probabilities $p_j$ on $K$ values | likelihood $L_j$ for each value | $p_j L_j / \sum_k p_k L_k$ | sum over values of likelihood-weighted future outcome |
| Beta–Binomial (lesson 17) | $\theta\sim\operatorname{Beta}(\alpha_0,\beta_0)$ | $s$ successes and $f$ failures | $\operatorname{Beta}(\alpha_0+s,\beta_0+f)$ | beta-binomial integration over a shared $\theta$ |
| Normal–normal (this lesson) | $\mu\sim\mathcal{N}(m_0,v_0)$ | $\bar{y}$ and $n$ with known $\sigma^2$ | $\mathcal{N}(m_n,v_n)$ with precisions added | $\mathcal{N}(m_n,\sigma^2+v_n)$ |

For a synthetic Beta example, a $\operatorname{Beta}(3,3)$ prior updated by $6$ successes and $3$ failures gives $\operatorname{Beta}(9,6)$, posterior mean $9/15=0.6$ and posterior variance $9\cdot 6/(15^2\cdot 16)=0.015$. The Beta posterior adds counts; the normal posterior adds precisions. In both cases the likelihood conditions on a shared parameter, so future observations inherit parameter uncertainty as well as observation noise. The Beta–Binomial predictive for multiple future trials integrates over $\theta$ within $[0,1]$; the normal predictive for one future observation adds $\sigma^2$ to $v_n$ and can take any real value. With a finite prior, updating is weighted normalization with no conjugate functional form at all.

## Interpretation limits and model checks

The derivation is conditional on three strong choices: a normal sampling model with a common mean, **known** observation variance $\sigma^2$, and a normal prior specified before seeing these data. If $\sigma^2$ is unknown, replacing it with a sample variance in the same formula changes the inferential procedure and generally requires a joint normal–inverse-gamma prior whose marginal posterior for $\mu$ is Student-$t$. Unequal variances, clustering, covariates, outliers and drifting means are outside this model. The prior-sensitivity table shows that changing $v_0$ changes quantitative summaries even when the data are fixed; a narrow credible interval cannot validate a misspecified prior or likelihood.

A conditional posterior probability statement such as “approximately $95\%$ posterior mass lies in this credible interval” depends on the declared prior and likelihood. It is not automatically a repeated-sampling coverage guarantee for a fixed true mean. Similarly, a posterior predictive interval for $Y_{\text{new}}$ is a model-based prediction, not an empirical check that the next measurement will follow a normal distribution or that the process is stable. Simulation can verify the algebra and predictive moments under the invented model, but it cannot establish scientific validity or causality.

[MIT OCW 18.05 Spring 2022 Class 14 Reading, *Continuous Data with Continuous Priors*](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class14-prep_pdf/) and Class 15 Reading, *Beta Distributions, Conjugate Priors: Beta and Normal*, are linked only as scope references. This is an original selected normal case with invented data; no source prose, exercise, table or figure is imported. The course remains partial and unreviewed.
