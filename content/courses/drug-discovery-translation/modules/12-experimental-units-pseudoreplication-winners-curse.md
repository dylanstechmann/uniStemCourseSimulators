# Preclinical Experimental Units, Pseudoreplication, and Winner's Curse Attrition

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Experimental Units vs. Technical Subsamples (Pseudoreplication)

Preclinical discovery experiments frequently exhibit hierarchical nesting: $N$ independent biological replicates (e.g., separate cell passages, organoid batches, or experimental runs) each measured across $m$ technical wells or fields of view. Treating the $N \times m$ technical measurements as independent observations—a pervasive statistical error known as **pseudoreplication**—artificially inflates degrees of freedom and shrinks standard errors whenever cluster correlation exists.

Let observation $Y_{ij} = \mu + b_i + w_{ij}$ decompose into biological-unit random effect $b_i \sim (0, \sigma_b^2)$ and within-unit technical noise $w_{ij} \sim (0, \sigma_w^2)$. The intraclass correlation coefficient ($\text{ICC}$) quantifies variance clustering:

$$\text{ICC} = \rho = \frac{\sigma_b^2}{\sigma_b^2 + \sigma_w^2}.$$

The true variance of the overall arm mean $\bar{Y}_{\cdot\cdot}$ across $N$ biological units with $m$ technical wells each is

$$\text{Var}(\bar{Y}_{\cdot\cdot}) = \frac{\sigma_b^2}{N} + \frac{\sigma_w^2}{N\,m} = \frac{\sigma_{\text{tot}}^2}{N\,m}\,\big[1 + (m - 1)\rho\big],$$

where $\text{DEFF} = 1 + (m - 1)\rho$ is the cluster design effect and $N_{\text{eff}} = \frac{N\,m}{1 + (m - 1)\rho}$ is the effective sample size. Notice that as $m \to \infty$ at fixed biological $N$, $\text{Var}(\bar{Y}_{\cdot\cdot}) \to \sigma_b^2 / N$, NOT zero: technical pipetting replicates can reduce $\sigma_w^2 / m$ but can never reduce biological-batch variance $\sigma_b^2 / N$.

## 2. Statistical Power, Two-Arm Sample Size, and Winner's Curse Bias

For a balanced two-arm comparison of independent experimental units ($N$ per arm) targeting standardized effect size $d = |\mu_1 - \mu_0| / \sigma_{\text{unit}}$ at two-sided significance $\alpha$ and power $1 - \beta$, the normal-approximation sample size per arm is

$$N \approx \frac{2\,(z_{1-\alpha/2} + z_{1-\beta})^2}{d^2}.$$

Underpowered preclinical screens ($1 - \beta \approx 0.25\text{–}0.40$ with small $N = 3$) suffer from a severe selection bias called the **Winner's curse**: conditional on crossing a statistical threshold $|T| > t_{\text{crit}}$ (so $\hat{d} > t_{\text{crit}}\,\text{SE}$), the selected observed effect size $\hat{d}$ systematically overestimates the true effect $d$. For a standardized estimator $\hat{\delta} \sim \mathcal{N}(\delta, \sigma_{\text{SE}}^2)$ selected only when $\hat{\delta} > c$, the conditional expectation follows the truncated-normal Mills-ratio formula:

$$\mathbb{E}[\hat{\delta} \mid \hat{\delta} > c] = \delta + \sigma_{\text{SE}}\,\frac{\phi(z_c)}{1 - \Phi(z_c)}, \qquad z_c = \frac{c - \delta}{\sigma_{\text{SE}}},$$

where $\phi$ and $\Phi$ are the standard normal PDF and CDF. Consequently, when an exploratory screen picks top hits from noisy $N = 3$ experiments, follow-up replication at larger $N$ routinely shrinks apparent efficacy by $30\text{–}60\%$ purely through regression to the mean.

## 3. Worked Example: Synthetic Nested Variance and Winner's Curse Shrinkage

Suppose a synthetic phenotypic assay measures $N = 4$ independent biological batches per arm with $m = 6$ technical wells per batch ($\sigma_b = 8.0\text{ units}$, $\sigma_w = 6.0\text{ units}$):
1. **ICC and true standard error of the arm mean:** Total single-well variance is $\sigma_{\text{tot}}^2 = 64.0 + 36.0 = 100.0$, so
   $$\text{ICC} = \frac{64.0}{100.0} = 0.640, \qquad \text{DEFF} = 1 + (6 - 1)(0.640) = 4.20, \qquad N_{\text{eff}} = \frac{24}{4.20} = 5.714.$$
   True variance of the mean is $\frac{64.0}{4} + \frac{36.0}{24} = 16.0 + 1.50 = 17.50$, giving $\text{SE}_{\text{true}} = \sqrt{17.50} = 4.183$. A naive analysis treating all $24$ wells as independent reports $\text{SE}_{\text{naive}} = \sqrt{100.0 / 24} = 2.041$, understating uncertainty by $\sqrt{4.20} = 2.049\times$!
2. **Winner's curse inflation check:** Suppose true signal shift is $\delta = 10.0$ with $\sigma_{\text{SE}} = 5.00$, and a hit gate selects runs with $\hat{\delta} > c = 10.0$ ($z_c = 0.00$, where $\phi(0) = 0.39894$ and $1 - \Phi(0) = 0.500$). The expected observed effect among selected hits is
   $$\mathbb{E}[\hat{\delta} \mid \hat{\delta} > 10.0] = 10.0 + 5.00 \times \frac{0.39894}{0.500} = 10.0 + 3.989 = 13.99,$$
   a $+39.9\%$ upward inflation before any experimental replication!

## 4. Model Assumptions and Scope Boundaries

Cluster variance decomposition assumes balanced nested clusters, homoscedastic technical noise across batches, and zero cross-well spillover on the microplate. Sample-size and Winner's curse formulas assume normally distributed summary statistics and fixed pre-specified thresholds (without post-hoc $p$-hacking). These statistical design rules govern preclinical experimental rigor only and make no clinical trial enrollment, regulatory, or human dosing claims.
