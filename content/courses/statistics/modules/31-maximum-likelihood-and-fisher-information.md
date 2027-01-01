# Maximum likelihood and Fisher information: observed curvature, Wald intervals and boundaries

A likelihood compares candidate parameter values using a fixed sampling model; a log-likelihood turns products into sums and exposes derivatives. This lesson develops maximum-likelihood estimation (MLE) for Bernoulli and known-variance normal-mean models, distinguishes observed from expected Fisher information, constructs asymptotic standard errors and Wald intervals, and records small-sample, boundary and Bayesian-contrast limits. All examples are synthetic.

## Likelihood and log-likelihood for a Bernoulli proportion

Stipulate $n$ conditionally independent Bernoulli trials with common success probability $p\in(0,1)$. For $s$ observed successes and $n-s$ failures, the likelihood and log-likelihood (with the binomial coefficient retained in $L$ and absorbed into a constant in $\ell$) are

$$
\begin{aligned}
L(p) &= \binom{n}{s} p^s(1-p)^{n-s}, \\
\ell(p) &= \ln L(p) = \ln\binom{n}{s} + s\ln p + (n-s)\ln(1-p).
\end{aligned}
$$

Both are functions of the parameter $p$ for fixed observed data, not probability distributions over $p$. Use the synthetic sample $n=25$ and $s=17$. The kernel ignored for derivatives is $\ell_0(p)=17\ln p + 8\ln(1-p)$.

Differentiating gives the score, stationary equation and second derivative:

$$
\begin{aligned}
\ell'(p) &= \frac{s}{p} - \frac{n-s}{1-p} = \frac{17}{p} - \frac{8}{1-p}, \\
\ell'(p) &= 0 \implies 17(1-p) = 8p \implies \hat{p} = \frac{17}{25} = 0.68, \\
\ell''(p) &= -\frac{s}{p^2} - \frac{n-s}{(1-p)^2} < 0 \qquad \text{for all } p\in(0,1).
\end{aligned}
$$

Because $\ell''(p)<0$ everywhere on $(0,1)$, the log-likelihood is strictly concave and $\hat{p}=0.68$ is the unique maximizer on the open interval. The endpoint likelihoods are zero because both $s>0$ and $n-s>0$. At the maximum, the score is zero and the log-likelihood kernel is

$$
\ell_0(0.68) = 17\ln(0.68) + 8\ln(0.32) \approx -15.672,
$$

whereas at $p=0.5$ the same kernel is $17\ln(0.5)+8\ln(0.5)\approx -17.329$. The maximum is therefore higher on the log scale; the likelihood ratio against $p=0.5$ is $\exp(1.657)\approx 5.24$, a relative-support statement about two fixed parameter values under this model.

## Normal-mean model with known variance

For synthetic independent observations $Y_1,\dots,Y_n\mid\mu\sim\mathcal{N}(\mu,\sigma^2)$ with known $\sigma^2$, the log-likelihood is quadratic in $\mu$:

$$
\ell(\mu) = \text{constant} - \frac{1}{2\sigma^2}\sum_{i=1}^n (y_i-\mu)^2 = \text{constant} - \frac{n(\mu-\bar{y})^2}{2\sigma^2}.
$$

Differentiating gives $\ell'(\mu)=n(\bar{y}-\mu)/\sigma^2$, so $\hat{\mu}=\bar{y}$, and $\ell''(\mu)=-n/\sigma^2<0$. With $n=16$, $\bar{y}=7.2$ and stipulated $\sigma^2=9$, the MLE is $\hat{\mu}=7.2$, the observed curvature is $\ell''(\hat{\mu})=-16/9\approx -1.77778$, and the inverse-curvature standard error is

$$
\widehat{\operatorname{SE}}(\hat{\mu}) = \sqrt{\frac{\sigma^2}{n}} = \frac{3}{4} = 0.75.
$$

A test point such as $\mu=7$ does not maximize the likelihood unless it equals $\bar{y}$; the likelihood is not a posterior density because no prior has been specified.

## Observed versus expected Fisher information

The **observed Fisher information** is the negative second derivative of the log-likelihood evaluated at the estimate, $J(\hat{\theta})=-\ell''(\hat{\theta})$. The **expected Fisher information** averages the same curvature over hypothetical data generated at a parameter value, $I_n(\theta)=n\,E_\theta[-\partial^2\ln f(Y;\theta)/\partial\theta^2]$. For the Bernoulli model,

$$
\begin{aligned}
J(p) &= -\ell''(p) = \frac{s}{p^2} + \frac{n-s}{(1-p)^2}, \\
I_n(p) &= \frac{n}{p(1-p)}.
\end{aligned}
$$

At the MLE $\hat{p}=s/n=0.68$ the two agree:

$$
J(\hat{p}) = I_n(\hat{p}) = \frac{25}{0.68\cdot 0.32} = \frac{15{,}625}{136} \approx 114.89.
$$

Away from the MLE they need not agree. Using the same synthetic counts $s=17$, $n=25$:

| Candidate $p$ | Observed $J(p)$ | Expected $I_n(p)$ |
| ---: | ---: | ---: |
| 0.50 | 100.00 | 100.00 |
| 0.60 | 97.22 | 104.17 |
| 0.68 (MLE) | 114.89 | 114.89 |

Observed information uses the actual successes and failures; expected information uses the model's average at $p$. For the normal-mean model with known variance, both reduce to the constant $n/\sigma^2=16/9$ because the curvature does not depend on the data. Replacing a known $\sigma^2$ with a sample variance or relying on expected information under a misspecified model changes the procedure and its guarantees.

## Asymptotic standard error and Wald intervals

Under regularity conditions, the MLE is approximately normally distributed around the true parameter with variance $1/I_n(\theta)$, estimated in practice by $1/J(\hat{\theta})$. The inverse-curvature asymptotic standard error and Wald interval are

$$
\widehat{\operatorname{SE}}(\hat{\theta}) = \frac{1}{\sqrt{J(\hat{\theta})}}, \qquad \hat{\theta} \pm z_{1-\alpha/2}\,\widehat{\operatorname{SE}}(\hat{\theta}).
$$

For the Bernoulli sample, $\widehat{\operatorname{SE}}(\hat{p})=1/\sqrt{114.89}\approx 0.09330$, and with the supplied rounded $z=1.96$ the approximate $95\%$ Wald interval is

$$
0.68 \pm 1.96(0.09330) \approx [0.497,\; 0.863].
$$

For the normal-mean model, $0.75$ gives $7.2\pm 1.96(0.75)\approx [5.73,\; 8.67]$. These are local quadratic approximations to the likelihood, not exact finite-sample coverage statements. A Wald interval is symmetric around the estimate and can extend outside the parameter space.

## Small-sample and boundary caveats

Take a smaller synthetic sample $n=5$, $s=4$. Then $\hat{p}=0.8$ and the Wald standard error is $\sqrt{0.8(0.2)/5}\approx 0.17889$, producing the approximate $95\%$ interval

$$
0.8 \pm 1.96(0.17889) \approx [0.449,\; 1.151].
$$

The upper endpoint exceeds $1$, which is impossible for a probability. Exact binomial or Wilson score intervals are preferable for such small samples; the normal approximation behind the Wald interval is weak here.

Boundary samples are more severe. If $s=0$ or $s=n$, the likelihood kernel is strictly monotone on $(0,1)$: there is no interior stationary point. On the open parameter space $(0,1)$ the maximum is not attained, only approached as $p\to 0$ or $p\to 1$; declaring $\hat{p}=0$ or $1$ requires extending the parameter space to include the boundary as a modeling decision. The observed-information formula $s/p^2+(n-s)/(1-p)^2$ is infinite or undefined at that boundary, and the usual asymptotic normal approximation fails. More generally, parameters on a boundary, weak identification, small samples, dependent observations and model misspecification require different methods; a reported Fisher-information standard error does not by itself verify any of them.

## Contrast with finite-prior and conjugate Bayesian updates

The likelihood and Fisher-information summaries are not posterior probabilities. For the same synthetic Bernoulli data, a $\operatorname{Beta}(2,2)$ prior updated by $17$ successes and $8$ failures gives $\operatorname{Beta}(19,10)$:

$$
E[\theta\mid D] = \frac{19}{29} \approx 0.655, \qquad \text{posterior mode} = \frac{18}{27} \approx 0.667, \qquad \operatorname{SD}(\theta\mid D) = \sqrt{\frac{19\cdot 10}{29^2\cdot 30}} \approx 0.0868.
$$

The MLE is $0.68$, whereas the posterior mean is shrunk toward the prior mean $0.5$; a different prior or a finite-prior model from lesson 16 produces a different posterior. In the normal-mean example, a prior $\mu\sim\mathcal{N}(6,4)$ with the same $n=16$, $\bar{y}=7.2$, $\sigma^2=9$ gives posterior mean $7.052$ and variance $0.493$, compared with the MLE $7.2$; the derivation is the precision ledger of lesson 30. A Bayesian interval reports posterior probability conditional on a prior and likelihood, while a Wald interval is a repeated-sampling approximation. Neither is automatically a p-value, and a likelihood ratio is not a posterior odds ratio without a prior.

The synthetic examples show the calculations cleanly, but they do not establish that a Bernoulli or normal model fits a real experiment, that an asymptotic interval covers at the nominal rate, or that an association is causal. Retain the likelihood, log-likelihood, parameter space, score, curvature, information convention and assumptions in any report.

[MIT OCW 18.05 Spring 2022 Class 10b Reading, *Maximum Likelihood Estimates*](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/resources/mit18_05_s22_class10-prep-b_pdf/) is linked only as a scope reference. This is an original selected treatment with invented data; no source prose, exercise, table or figure is imported. The course remains partial and unreviewed.
