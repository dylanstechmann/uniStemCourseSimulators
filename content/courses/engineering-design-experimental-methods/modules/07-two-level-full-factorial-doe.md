# Two-Level Full Factorial Designs (2^k): Yates Contrasts, Main Effects, Interactions, and ANOVA

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Why Factorial Designs Outperform One-Factor-at-a-Time (OFAT)

Traditional One-Factor-at-a-Time (OFAT) testing varies one input while holding all others fixed, requiring separate experimental blocks per factor yet fundamentally failing to detect **factor interactions**—physical regimes where the slope of factor $A$ reverses or amplifies depending on the level of factor $B$. A two-level full factorial design ($2^k$) tests every corner of the $k$-dimensional coded hypercube $x_i \in \{-1, +1\}$ across $2^k$ treatment combinations, replicated $n$ times ($N = n\,2^k$ total independent runs).

Because every column of the $2^k$ design matrix—including interaction columns formed by element-wise multiplication ($x_{AB} = x_A x_B$)—is **balanced and mutually orthogonal** ($\sum_{u} x_{i,u} x_{j,u} = 0$ for $i \neq j$), every main effect and interaction estimate uses *all* $N$ observations simultaneously ("hidden replication") and achieves minimum possible variance $\text{Var}(\hat{E}) = 4\sigma^2 / N$.

## 2. Coded Contrasts, Effects, Regression Coefficients, and Sums of Squares

For any effect $X$ (main or interaction) with coded sign column $c_{X,u} \in \{-1, +1\}$ and cell totals $T_u = \sum_{r=1}^{n} y_{u,r}$, the **Yates contrast** is $C_X = \sum_{u=1}^{2^k} c_{X,u} T_u$. Dividing by half the total run count gives the **factorial effect** (mean response change across the full coded span from $-1$ to $+1$), half the effect gives the coded **regression slope** $\hat{\beta}_X$, and squaring gives the exact orthogonal **ANOVA sum of squares** $SS_X$:

$$\hat{E}_X = \bar{y}_{X,+} - \bar{y}_{X,-} = \frac{C_X}{n\,2^{k-1}}, \qquad \hat{\beta}_X = \frac{\hat{E}_X}{2}, \qquad SS_X = \frac{C_X^2}{n\,2^k} = \frac{n\,2^k}{4}\,\hat{E}_X^2.$$

With $n \ge 2$ **true replicates** (independent experimental setups randomized in run order, *not* repeated sensor sub-readings on the same specimen!), pure error sum of squares is $SS_{PE} = \sum_{u=1}^{2^k} \sum_{r=1}^{n} (y_{u,r} - \bar{y}_u)^2$ with $\nu_{PE} = 2^k(n - 1)$ degrees of freedom, yielding the exact $F$-ratio $F_X = MS_X / MS_{PE} = SS_X / (SS_{PE} / \nu_{PE})$.

## 3. Center Points and Quadratic Curvature Detection

A two-level $2^k$ design estimates a multilinear model with interactions ($y = \beta_0 + \sum \beta_i x_i + \sum \beta_{ij} x_i x_j + \dots$) but cannot estimate pure quadratic terms $\beta_{ii} x_i^2$ because $x_i^2 = +1$ identically at every corner. Augmenting the corners with $n_C$ replicated **center points** at $\mathbf{x} = \mathbf{0}$ accomplishes two goals without disturbing factorial orthogonality: (1) it provides pure-error variance $MS_{PE}$ with $\nu_{PE} = n_C - 1$ degrees of freedom even when corners are unreplicated ($n = 1$), and (2) comparing the corner mean $\bar{y}_F$ against the center mean $\bar{y}_C$ directly tests overall quadratic curvature $\sum_{i=1}^{k} \beta_{ii}$ via a single-degree-of-freedom sum of squares:

$$SS_{\text{curv}} = \frac{n_F\,n_C\,(\bar{y}_F - \bar{y}_C)^2}{n_F + n_C}, \qquad (\nu_{\text{curv}} = 1),$$

where $n_F = n\,2^k$ is the total count of factorial corner runs. A large $F_{\text{curv}} = SS_{\text{curv}} / MS_{PE}$ signals significant surface curvature and triggers transition to a second-order Response Surface Design (Module 9).

## 4. First-Principles Derivation: Orthogonal OLS, Two-Sample Power Sizing, and RCBD Variance Reduction

### 4.1 Orthogonal Design Matrix, OLS Equivalence, and Exact Variance Decomposition

Write the saturated $2^k$ linear model over all $N = n\,2^k$ runs as $\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$ with $\boldsymbol{\varepsilon} \sim \mathcal{N}(\mathbf{0}, \sigma^2 \mathbf{I}_N)$, where column $0$ of $\mathbf{X}$ is $\mathbf{1}_N$ and every remaining column $\mathbf{x}_X \in \{-1, +1\}^N$ has equal counts of $+1$ and $-1$ and satisfies $\mathbf{x}_X^T \mathbf{x}_Y = 0$ for $X \neq Y$. Because every column has squared norm $\mathbf{x}_X^T \mathbf{x}_X = N$, the information matrix is strictly diagonal:

$$\mathbf{X}^T\mathbf{X} = N\,\mathbf{I}_{2^k} \implies (\mathbf{X}^T\mathbf{X})^{-1} = \frac{1}{N}\,\mathbf{I}_{2^k}.$$

Substituting into ordinary least squares yields immediate closed-form decoupled estimates and covariances:

$$\hat{\boldsymbol{\beta}} = (\mathbf{X}^T\mathbf{X})^{-1}\mathbf{X}^T\mathbf{y} = \frac{1}{N}\mathbf{X}^T\mathbf{y} \implies \hat{\beta}_X = \frac{C_X}{N}, \qquad \hat{E}_X = 2\hat{\beta}_X = \frac{2 C_X}{N},$$

$$\text{Cov}(\hat{\boldsymbol{\beta}}) = \sigma^2 (\mathbf{X}^T\mathbf{X})^{-1} = \frac{\sigma^2}{N}\,\mathbf{I}_{2^k} \implies \text{Var}(\hat{E}_X) = \text{Var}(2\hat{\beta}_X) = \frac{4\sigma^2}{N}.$$

Crucially, zero off-diagonal covariance means dropping an insignificant term from the fitted model **does not alter a single remaining coefficient** $\hat{\beta}_X$! Furthermore, applying Pythagoras' theorem to orthogonal projections gives the exact ANOVA variance partition:

$$SS_{\text{total}} = \sum_{u,r}(y_{u,r} - \bar{y})^2 = \sum_{X \neq I} N\,\hat{\beta}_X^2 + SS_{PE} = \sum_{X \neq I} \frac{C_X^2}{N} + SS_{PE}.$$

### 4.2 Two-Sample Statistical Power and Sample-Size Derivation

Before executing runs, engineers must verify whether total run count $N$ provides adequate statistical power ($1 - \beta$, commonly $0.80$ or $0.90$) to detect a physically meaningful effect $\delta = |E_X|$ against noise standard deviation $\sigma$ at two-sided significance level $\alpha$ (commonly $0.05$). Because $\hat{E}_X = \bar{y}_{X,+} - \bar{y}_{X,-}$ is the exact difference of two balanced group means each averaging $n_{\text{per}} = N/2 = n\,2^{k-1}$ independent observations, its standard error is $\sigma_{\hat{E}} = \sqrt{\frac{\sigma^2}{n_{\text{per}}} + \frac{\sigma^2}{n_{\text{per}}}} = \sigma\sqrt{\frac{2}{n_{\text{per}}}}$.

Under $H_0: E_X = 0$, the two-sided rejection threshold lies at $|\hat{E}_X| > z_{1 - \alpha/2}\,\sigma\sqrt{2/n_{\text{per}}}$. Under $H_1: E_X = +\delta$, requiring upper-tail detection probability $P\!\left(\hat{E}_X > z_{1 - \alpha/2}\,\sigma_{\hat{E}}\right) = 1 - \beta$ sets:

$$\frac{z_{1 - \alpha/2}\,\sigma_{\hat{E}} - \delta}{\sigma_{\hat{E}}} = -z_{1 - \beta} \implies \delta = \left(z_{1 - \alpha/2} + z_{1 - \beta}\right)\sigma\sqrt{\frac{2}{n_{\text{per}}}}.$$

Squaring and solving for the required runs per factor level $n_{\text{per}}$ gives the canonical **two-sample sample-size formula**:

$$n_{\text{per}} = \frac{2\left(z_{1 - \alpha/2} + z_{1 - \beta}\right)^2 \sigma^2}{\delta^2}, \qquad N_{\text{total}} = 2\,n_{\text{per}} = \frac{4\left(z_{1 - \alpha/2} + z_{1 - \beta}\right)^2 \sigma^2}{\delta^2},$$

so a $2^k$ factorial requires $n = \lceil N_{\text{total}} / 2^k \rceil$ full replicates (replacing $z$ with Student-$t$ quantiles iteratively when $\nu_{PE}$ is small). Now compare against OFAT for $k$ factors: holding a baseline cell and perturbing each factor separately with $n_{\text{ofat}}$ runs per arm requires $(k + 1) n_{\text{ofat}}$ runs to get variance $2\sigma^2 / n_{\text{ofat}}$, whereas an orthogonal $2^k$ design of equal total budget $N$ gives $\text{Var}(\hat{E}) = 4\sigma^2 / N$—achieving the same main-effect variance with roughly $(k+1)/2$ fewer runs while simultaneously measuring all interactions!

### 4.3 Center-Point Curvature and Randomized Complete Block (RCBD) Variance Reduction

Under the true quadratic surface $E[y(\mathbf{x})] = \beta_0 + \sum \beta_i x_i + \sum_{i<j}\beta_{ij} x_i x_j + \sum \beta_{ii} x_i^2$, every corner has $x_i^2 = 1$ while the center has $x_i = 0$. Averaging across all corners cancels odd terms by balance, giving $E[\bar{y}_F] = \beta_0 + \sum_{i=1}^{k}\beta_{ii}$ and $E[\bar{y}_C] = \beta_0$. Therefore $\bar{y}_F - \bar{y}_C$ is an unbiased estimator of the trace of curvature $\sum_{i=1}^{k}\beta_{ii}$ with variance $\sigma^2\left(\frac{1}{n_F} + \frac{1}{n_C}\right) = \sigma^2\frac{n_F + n_C}{n_F n_C}$, immediately yielding $SS_{\text{curv}} = \frac{n_F n_C}{n_F + n_C}(\bar{y}_F - \bar{y}_C)^2$.

When experimental replicates must span multiple nuisance batches (raw-material lots, shifts, or test days $b = 1, \dots, n$), assigning one complete randomized $2^k$ replicate per batch forms a **Randomized Complete Block Design (RCBD)**:

$$y_{ub} = \mu + \tau_u + B_b + \varepsilon_{ub}, \qquad SS_{\text{total}} = SS_{\text{treat}} + SS_{\text{block}} + SS_{E,\text{RCBD}}.$$

Because $SS_{\text{block}}$ is orthogonal to every factorial contrast, removing nuisance batch variance shrinks residual error from $SS_{E,\text{CRD}} = SS_{\text{block}} + SS_{E,\text{RCBD}}$ to $SS_{E,\text{RCBD}}$ at the cost of only $n - 1$ error degrees of freedom. Whenever $MS_{\text{block}} > MS_{E,\text{RCBD}}$, blocking strictly shrinks $\hat{\sigma}_E^2$, increases every treatment $F$-ratio, and reduces the sample size $N_{\text{total}}$ needed for $80\%$ power by the relative-efficiency factor $RE \approx \frac{(n-1)MS_{\text{block}} + n(2^k - 1)MS_{E,\text{RCBD}}}{(n\,2^k - 1)MS_{E,\text{RCBD}}}$.

## 5. Quantitative Scaling and Regime Comparison

| Experimental Design ($k$ factors) | Total Runs $N$ | $\text{Var}(\hat{E}_i)$ | Detects 2FI Interactions? | Tests Quadratic Curvature? | Pure-Error $\nu_{PE}$ |
| --- | --- | --- | --- | --- | --- |
| OFAT ($n_0$ runs per point) | $(k + 1) n_0$ | $2\sigma^2 / n_0$ | **No** (blind to $AB$) | Only along single axes | $(k + 1)(n_0 - 1)$ |
| Unreplicated $2^k$ ($n = 1$) | $2^k$ | $4\sigma^2 / 2^k$ | Yes (all orders) | **No** ($x_i^2 = 1$) | $0$ (needs half-normal plot / pooling) |
| Unreplicated $2^k$ + $n_C$ center pts | $2^k + n_C$ | $4\sigma^2 / 2^k$ | Yes (orthogonal to center) | **Yes** ($\sum \beta_{ii}$, $1$ df) | $n_C - 1$ (independent of corners) |
| Replicated $2^k$ (CRD, $n \ge 2$) | $n\,2^k$ | $4\sigma^2 / (n\,2^k)$ | Yes | No (unless center pts added) | $2^k(n - 1)$ |
| Blocked Replicated $2^k$ (RCBD) | $n\,2^k$ ($n$ blocks) | $4\sigma_{\text{RCBD}}^2 / (n\,2^k)$ | Yes (orthogonal to blocks) | Optional center pts per block | $(2^k - 1)(n - 1)$ (lower $\sigma_{\text{RCBD}}^2$) |

## 6. Worked Example: Synthetic $2^2$ Adhesive Peel-Force Factorial with Center Points

Suppose an unreplicated $2^2$ factorial ($n_F = 4$ corner runs: $(-1,-1)=18.0\text{ N}$, $(+1,-1)=28.0\text{ N}$, $(-1,+1)=22.0\text{ N}$, $(+1,+1)=36.0\text{ N}$) is augmented with $n_C = 3$ center points $(29.0, 30.0, 28.0\text{ N})$:

1. **Factorial contrasts, effects, slopes, and sums of squares:**
   - $C_A = -18.0 + 28.0 - 22.0 + 36.0 = +24.0\text{ N} \implies \hat{E}_A = 24.0 / 2 = +12.0\text{ N}$, $\hat{\beta}_A = +6.00\text{ N}$, $SS_A = 24.0^2 / 4 = 144.0\text{ N}^2$.
   - $C_B = -18.0 - 28.0 + 22.0 + 36.0 = +12.0\text{ N} \implies \hat{E}_B = +6.0\text{ N}$, $\hat{\beta}_B = +3.00\text{ N}$, $SS_B = 12.0^2 / 4 = 36.0\text{ N}^2$.
   - $C_{AB} = +18.0 - 28.0 - 22.0 + 36.0 = +4.0\text{ N} \implies \hat{E}_{AB} = +2.0\text{ N}$, $\hat{\beta}_{AB} = +1.00\text{ N}$, $SS_{AB} = 4.0^2 / 4 = 4.0\text{ N}^2$.
2. **Curvature & pure error check:** Corner mean $\bar{y}_F = 104.0 / 4 = 26.0\text{ N}$, center mean $\bar{y}_C = 87.0 / 3 = 29.0\text{ N}$. Thus:
   $$SS_{\text{curv}} = \frac{4 \times 3 \times (26.0 - 29.0)^2}{4 + 3} = \frac{108}{7} = 15.429\text{ N}^2,$$
   while center pure error is $SS_{PE} = (29-29)^2 + (30-29)^2 + (28-29)^2 = 2.0\text{ N}^2$, yielding $MS_{PE} = 2.0 / 2 = 1.0\text{ N}^2$ ($\nu_{PE} = 2$) and $F_{\text{curv}} = 15.429 / 1.0 = 15.429$ (signaling strong downward-concave curvature $\beta_{11} + \beta_{22} \approx -3.0\text{ N}$, recommending axial star points for a Module 9 CCD).
3. **Power check:** If a follow-up screening needs $80\%$ power ($z_{0.80} = 0.84$) at $\alpha = 0.05$ ($z_{0.975} = 1.96$) to detect $\delta = 2.0\text{ N}$ against $\sigma = 1.0\text{ N}$, the two-sample formula gives $n_{\text{per}} = 2(2.80)^2(1.0^2)/(2.0^2) = 3.92 \implies 4$ runs per level ($N = 8$, i.e., $n = 2$ complete $2^2$ replicates).

## 7. Model Breakdown and Experimental Confounders

1. **Pseudoreplication (Sub-Sampling vs. True Replicates):** Taking three repeated caliper readings on a single cured bond specimen estimates gage repeatability $\sigma_{\text{repeat}}^2$, *not* process/setup variation $\sigma^2$. Feeding sub-readings into ANOVA artificially inflates $\nu_{PE}$, shrinks $MS_{PE}$, and generates false-positive $F$-tests.
2. **Unrandomized Run Order (Time-Drift Confounding):** Running all $-1$ temperature levels in the morning and all $+1$ levels in the afternoon confounds ambient drift or warm-up completely with the temperature main effect.
3. **Split-Plot Hard-to-Change Factors:** When a furnace temperature cannot be reset every run, grouping runs under a fixed furnace setting creates a **split-plot** design with two distinct error strata (larger whole-plot error for temperature, smaller sub-plot error for easy-to-change dwell time); analyzing it as an ordinary CRD misstates the $F$-test for the hard-to-change factor.
4. **Saddle Cancellation in Center-Point Curvature:** Because $SS_{\text{curv}}$ tests only the *sum* $\sum_{i=1}^{k} \beta_{ii}$, a symmetric saddle with $\beta_{11} = +4.0$ and $\beta_{22} = -4.0$ has $\beta_{11} + \beta_{22} = 0$, producing $\bar{y}_F \approx \bar{y}_C$ despite strong quadratic curvature along individual axes.

## 8. Assumptions and Scope Boundaries

Factorial ANOVA relies on randomized independent experimental units, homoscedastic normal residuals, and genuine physical replicates rather than technical sub-samples. Unreplicated $2^k$ designs without center points cannot separate sparse interaction effects from pure error without effect-sparsity half-normal probability plots. All examples here are synthetic benchtop engineering tests and exclude clinical trial randomization, PE design certification, or regulatory qualification claims.
