# Preclinical Experimental Units, Pseudoreplication, and Winner's Curse Attrition

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Experimental Units vs. Technical Subsamples (Pseudoreplication)

Preclinical discovery studies almost always exhibit hierarchical nesting: $N$ independent **experimental units**—the smallest physical entities independently randomized to treatment versus vehicle (such as separate biological passages, independent organoid batches, or distinct randomized experimental runs)—each assayed across $m$ **technical subsamples** (multiple microplate wells, microscope fields of view, or LC-MS injections from the same lysate). Treating the $N \times m$ correlated subsamples as independent observations—a pervasive error termed **pseudoreplication**—artificially inflates statistical degrees of freedom, shrinks nominal standard errors, and floods hit lists with unreplicable false positives.

Let observation $Y_{ij}$ (batch $i \in \{1, \dots, N\}$, technical well $j \in \{1, \dots, m\}$) decompose into a true arm mean $\mu$, an independent biological-unit random effect $b_i \sim (0, \sigma_b^2)$, and independent within-unit technical noise $w_{ij} \sim (0, \sigma_w^2)$:

$$Y_{ij} = \mu + b_i + w_{ij}.$$

Total single-well variance is $\sigma_{\text{tot}}^2 = \sigma_b^2 + \sigma_w^2$, and the **intraclass correlation coefficient** ($\text{ICC}$ or $\rho$) measures the fraction of total variance shared within each biological unit:

$$\text{ICC} = \rho = \frac{\sigma_b^2}{\sigma_b^2 + \sigma_w^2} \in [0, 1].$$

## 2. First-Principles Derivation: Cluster Design Effect, Optimal Budget Allocation, Truncated-Normal Winner's Curse, and Portfolio Stage-Gate Probability

### 2.1 Covariance Derivation of $\text{DEFF}$, $N_{\text{eff}}$, and Type-I Error Inflation

To derive the exact variance of the grand arm mean $\bar{Y}_{\cdot\cdot} = \frac{1}{N m}\sum_{i=1}^N \sum_{j=1}^m Y_{ij}$, observe that pairs of wells in *different* biological batches ($i \neq i'$) have zero covariance, whereas distinct wells in the *same* batch ($i = i'$, $j \neq k$) share $b_i$ and therefore have $\text{Cov}(Y_{ij}, Y_{ik}) = \sigma_b^2 = \rho\,\sigma_{\text{tot}}^2$. Expanding $\text{Var}(\bar{Y}_{\cdot\cdot}) = \frac{1}{N}\text{Var}(\bar{Y}_{i\cdot})$ using the within-batch average $\bar{Y}_{i\cdot} = \mu + b_i + \bar{w}_{i\cdot}$ gives

$$\text{Var}(\bar{Y}_{\cdot\cdot}) = \frac{\sigma_b^2}{N} + \frac{\sigma_w^2}{N m} = \frac{\sigma_{\text{tot}}^2}{N m}\left(\frac{m\,\sigma_b^2 + \sigma_w^2}{\sigma_b^2 + \sigma_w^2}\right) = \frac{\sigma_{\text{tot}}^2}{N m}\big[1 + (m - 1)\rho\big].$$

Defining the **cluster design effect** $\text{DEFF}$ and **effective sample size** $N_{\text{eff}}$:

$$\text{DEFF} = 1 + (m - 1)\rho, \qquad N_{\text{eff}} = \frac{N m}{\text{DEFF}} = \frac{N m}{1 + (m - 1)\rho}.$$

Notice two dramatic consequences:
1. **Asymptotic variance floor ($m \to \infty$):** Holding biological batches $N$ fixed while pipetting infinitely many technical wells yields $\lim_{m \to \infty} \text{Var}(\bar{Y}_{\cdot\cdot}) = \sigma_b^2 / N > 0$ (and $N_{\text{eff}} \to N / \rho$). Technical replication reduces $\sigma_w^2 / m$ but *never* reduces biological-unit variance $\sigma_b^2 / N$.
2. **Exploding Type-I error under pseudoreplication:** A naive analyst treating all $N m$ wells as independent reports $\text{SE}_{\text{naive}} = \sigma_{\text{tot}} / \sqrt{N m} = \text{SE}_{\text{true}} / \sqrt{\text{DEFF}}$, inflating every $Z$-statistic by $\sqrt{\text{DEFF}}$. Under a true null hypothesis ($\delta = 0$), rejecting whenever $|Z_{\text{naive}}| > z_{1 - \alpha/2}$ is equivalent to $|Z_{\text{true}}| > z_{1 - \alpha/2} / \sqrt{\text{DEFF}}$, inflating actual two-sided false-positive rate to
   $$\alpha_{\text{actual}} = 2\!\left[1 - \Phi\!\left(\frac{z_{1 - \alpha/2}}{\sqrt{\text{DEFF}}}\right)\right].$$
   At nominal $\alpha = 0.05$ ($z_{0.975} = 1.960$) and $\text{DEFF} = 4.20$ ($\sqrt{\text{DEFF}} = 2.049$), $\alpha_{\text{actual}} = 2\,[1 - \Phi(0.956)] = 0.339$—a nearly $7$-fold explosion in false positives!

### 2.2 Budget-Constrained Optimal Allocation of Technical Wells per Biological Batch ($m^*$)

Suppose preparing each independent biological batch costs $c_b$ resource units and assaying each technical well costs $c_w$ resource units, subject to a fixed experiment budget $B = N(c_b + m c_w)$. Substituting $N = \frac{B}{c_b + m c_w}$ into the exact mean variance gives

$$\text{Var}(\bar{Y}_{\cdot\cdot}) = \frac{(c_b + m c_w)}{B}\left(\sigma_b^2 + \frac{\sigma_w^2}{m}\right) = \frac{1}{B}\left(c_b \sigma_b^2 + c_w \sigma_w^2 + m c_w \sigma_b^2 + \frac{c_b \sigma_w^2}{m}\right).$$

Differentiating with respect to $m$ and setting $\frac{d}{dm}\text{Var}(\bar{Y}_{\cdot\cdot}) = 0$ (equivalently applying Cauchy–Schwarz / AM–GM to $m c_w \sigma_b^2 + \frac{c_b \sigma_w^2}{m}$) yields the exact optimal number of technical wells per biological batch:

$$c_w \sigma_b^2 = \frac{c_b \sigma_w^2}{(m^*)^2} \implies m^* = \sqrt{\frac{c_b}{c_w}\cdot\frac{\sigma_w^2}{\sigma_b^2}} = \sqrt{\frac{c_b}{c_w}\cdot\frac{1 - \rho}{\rho}}.$$

When biological variance dominates ($\rho \to 1$) or batch cost is modest relative to well cost, $m^*$ shrinks toward $1\text{–}3$ wells per batch so the budget buys more independent biological batches $N$ instead of redundant technical wells.

### 2.3 Two-Arm Power Scaling and Integral Derivation of Truncated-Normal Winner's Curse

For a balanced two-arm comparison of $N$ independent experimental units per arm (unit standard deviation $\sigma_{\text{unit}}$, standardized effect size $d = |\mu_1 - \mu_0| / \sigma_{\text{unit}}$), the difference of arm means has variance $\text{Var}(\bar{Y}_1 - \bar{Y}_0) = \frac{2\sigma_{\text{unit}}^2}{N}$, so achieving power $1 - \beta$ at two-sided significance $\alpha$ requires $\frac{d}{\sqrt{2/N}} \ge z_{1 - \alpha/2} + z_{1 - \beta}$, giving the quadratic sample-size law:

$$N \approx \frac{2\,(z_{1 - \alpha/2} + z_{1 - \beta})^2}{d^2}.$$

Halving the anticipated true effect size $d$ quadruples the required biological replicates $N$!

When exploratory screens run severely underpowered ($N = 3$, power $25\text{–}40\%$) and advance only candidates crossing a selection threshold $\hat{\delta} > c$, the selected estimates suffer upward selection inflation known as the **Winner's curse**. Let $\hat{\delta} = \delta + \sigma_{\text{SE}}\,Z$ where $Z \sim \mathcal{N}(0, 1)$, and set standardized threshold $z_c = (c - \delta) / \sigma_{\text{SE}}$. Conditioning on $Z > z_c$ and using the identity $\frac{d}{dz}\phi(z) = -z\,\phi(z)$ for the standard normal PDF $\phi(z) = (2\pi)^{-1/2} e^{-z^2/2}$:

$$\mathbb{E}[Z \mid Z > z_c] = \frac{\int_{z_c}^{\infty} z\,\phi(z)\,dz}{P(Z > z_c)} = \frac{\big[-\phi(z)\big]_{z_c}^{\infty}}{1 - \Phi(z_c)} = \frac{\phi(z_c)}{1 - \Phi(z_c)}.$$

Multiplying by $\sigma_{\text{SE}}$ and adding $\delta$ yields the exact **truncated-normal Mills-ratio formula**:

$$\mathbb{E}[\hat{\delta} \mid \hat{\delta} > c] = \delta + \sigma_{\text{SE}}\,\frac{\phi(z_c)}{1 - \Phi(z_c)}, \qquad z_c = \frac{c - \delta}{\sigma_{\text{SE}}}.$$

Because the inverse Mills ratio $\lambda_M(z_c) = \frac{\phi(z_c)}{1 - \Phi(z_c)} > \max(0, z_c)$ is strictly positive for all finite $z_c$, noisy selected hits systematically overestimate true potency and shrink by $30\text{–}60\%$ upon adequately powered replication.

### 2.4 Synthetic Portfolio Probability-of-Success Product and Expected Value of Preclinical Replication

Across $S$ independent preclinical triage gates (for example, target rescue, clean counter-screen, permeability/efflux, hepatocyte stability, and replicated biological efficacy) with stage-specific conditional success probabilities $p_s$, cumulative portfolio transition probability multiplies: $P_{\text{cum}} = \prod_{s=1}^S p_s$. Before committing cost $C_{\text{next}}$ to an expensive downstream synthetic characterization stage of conditional payoff $V_{\text{pass}}$ (expected value $p_0 V_{\text{pass}} - C_{\text{next}}$), investing $C_{\text{rep}}$ in an adequately powered replication assay that separates true hits ($P(\text{pass rep} \mid H_1) = 1 - \beta_{\text{rep}}$) from Winner's-curse artifacts ($P(\text{pass rep} \mid H_0) = \alpha_{\text{rep}}$) yields positive **expected value of information (EVOI)** whenever the avoided downstream expenditure on false positives $(1 - p_0)(1 - \alpha_{\text{rep}}) C_{\text{next}}$ exceeds the replication cost $C_{\text{rep}}$ plus false-negative attrition $p_0 \beta_{\text{rep}}(V_{\text{pass}} - C_{\text{next}})$.

## 3. Quantitative Scaling and Regime Comparison

The table below holds total well count constant at $N \times m = 24$ wells per arm (with $\sigma_b = 8.0$, $\sigma_w = 6.0$, $\sigma_{\text{tot}} = 10.0$, $\text{ICC} = \rho = 0.640$) to demonstrate how shifting wells from technical replicates ($m$) to biological batches ($N$) transforms statistical precision and false-positive control.

| Allocation $(N \text{ batches} \times m \text{ wells})$ | Cluster $\text{DEFF}$ | Effective $N_{\text{eff}}$ | True $\text{SE}_{\text{true}}$ | Naive $\text{SE}_{\text{naive}}$ | SE underestimation | Naive $\alpha_{\text{actual}}$ at nominal $0.05$ | Design quality |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| $N = 2,\; m = 12$ | $8.04$ | $2.99$ | $5.788$ | $2.041$ | $2.84\times$ | $0.489$ | Severe pseudoreplication; nearly $50\%$ false positives |
| $N = 4,\; m = 6$ (worked example) | $4.20$ | $5.71$ | $4.183$ | $2.041$ | $2.05\times$ | $0.339$ | Strong clustering; must analyze at batch level |
| $N = 6,\; m = 4$ | $2.92$ | $8.22$ | $3.488$ | $2.041$ | $1.71\times$ | $0.251$ | Moderate improvement over $(4, 6)$ at identical wells |
| $N = 12,\; m = 2$ | $1.64$ | $14.6$ | $2.614$ | $2.041$ | $1.28\times$ | $0.126$ | High efficiency; close to optimal low-$m$ regime |
| $N = 24,\; m = 1$ | $1.00$ | $24.0$ | $2.041$ | $2.041$ | $1.00\times$ | $0.050$ | Zero clustering penalty; maximal information per well |

## 4. Worked Example: Synthetic Nested Variance and Winner's Curse Shrinkage

Suppose a synthetic phenotypic assay measures $N = 4$ independent biological batches per arm with $m = 6$ technical wells per batch ($\sigma_b = 8.0\text{ units}$, $\sigma_w = 6.0\text{ units}$):
1. **ICC, $\text{DEFF}$, $N_{\text{eff}}$, and true standard error:** Total single-well variance is $\sigma_{\text{tot}}^2 = 64.0 + 36.0 = 100.0$, so
   $$\text{ICC} = \frac{64.0}{100.0} = 0.640, \qquad \text{DEFF} = 1 + (6 - 1)(0.640) = 4.20, \qquad N_{\text{eff}} = \frac{24}{4.20} = 5.714.$$
   True variance of the arm mean is $\frac{64.0}{4} + \frac{36.0}{24} = 16.0 + 1.50 = 17.50$, giving $\text{SE}_{\text{true}} = \sqrt{17.50} = 4.183$. A naive pseudoreplicated analysis treating all $24$ wells as independent reports $\text{SE}_{\text{naive}} = \sqrt{100.0 / 24} = 2.041$, understating uncertainty by $\sqrt{4.20} = 2.049\times$ and pushing actual Type-I error to $33.9\%$! Notice also that if batch preparation costs $c_b = 160$ units and each well costs $c_w = 10.0$ units, optimal allocation gives $m^* = \sqrt{(160 / 10.0) \times (0.360 / 0.640)} = \sqrt{9.00} = 3.00$ wells per batch—half the technical wells used above.
2. **Winner's curse inflation check:** Suppose true signal shift is $\delta = 10.0$ with $\sigma_{\text{SE}} = 5.00$, and a hit gate selects runs with $\hat{\delta} > c = 10.0$ ($z_c = 0.00$, where $\phi(0) = 1 / \sqrt{2\pi} = 0.39894$ and $1 - \Phi(0) = 0.500$). The expected observed effect among selected hits is
   $$\mathbb{E}[\hat{\delta} \mid \hat{\delta} > 10.0] = 10.0 + 5.00 \times \frac{0.39894}{0.500} = 10.0 + 3.989 = 13.99,$$
   a $+39.9\%$ upward inflation before any experimental replication! If a replication team sizes its follow-up study using the inflated $\hat{d} = 1.40\,d$ rather than shrinking toward $d$, its sample size will be undersized by $1.40^2 \approx 2$-fold, inviting a false replication failure.

## 5. Model Breakdown and Experimental Confounders

1. **Misidentifying the randomized experimental unit:** Whenever an intervention is applied to an entire culture flask, multi-well plate, incubator shelf, or animal housing cage simultaneously, the *flask/plate/cage*—not individual dissociated cells or tissue slices harvested from it—is the experimental unit ($N$). Collapsing subsamples to unit means (or fitting a linear mixed-effects model with unit random intercepts) prevents silent pseudoreplication.
2. **Unbalanced clusters and small-$N$ degrees of freedom:** The simple formula $\text{DEFF} = 1 + (m - 1)\rho$ assumes equal cluster size $m$ and known variances; when cluster sizes vary or $N \le 8$, normal $z$-quantiles understate tail width and Satterthwaite or Kenward–Roger $t$-degrees of freedom are required.
3. **Post-hoc $p$-hacking and flexible stopping:** The truncated-normal Winner's curse formula models a *single* pre-specified selection gate $\hat{\delta} > c$. Selecting the best of multiple unadjusted time points, dropping outlier wells selectively, or stopping data collection when $p$ crosses $0.05$ compounds selection bias well beyond the analytical Mills-ratio prediction.
4. **Heavy-tailed batch contamination:** Non-Gaussian batch failures (e.g., transient mycoplasma contamination or incubator $\text{CO}_2$ drift) violate normality in both power formulas and truncated-normal shrinkage; pre-registered exclusion rules and non-parametric / robust mixed models guard against single-batch leverage.

## 6. Model Assumptions and Scope Boundaries

Cluster variance decomposition assumes balanced nested clusters, homoscedastic technical noise across biological units, and zero cross-well optical or evaporation spillover. Two-arm power, truncated-normal Winner's curse, and portfolio EVOI formulas assume normally distributed summary statistics, independent stages, and pre-specified decision thresholds. All models govern synthetic preclinical experimental rigor and educational study design only and make no clinical trial enrollment, regulatory submission, prescribing, medical-advice, commercialization, or human dosing claims.
