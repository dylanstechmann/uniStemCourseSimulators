# Two-Level Full Factorial Designs (2^k): Yates Contrasts, Main Effects, Interactions, and ANOVA

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Why Factorial Designs Outperform One-Factor-at-a-Time (OFAT)

Traditional One-Factor-at-a-Time (OFAT) testing varies one input while holding others fixed, requiring separate runs per factor yet failing to detect **factor interactions**—cases where the effect of factor $A$ reverses or scales with the level of factor $B$. A two-level full factorial design ($2^k$) tests every corner of the $k$-dimensional coded hypercube $x_i \in \{-1, +1\}$ across $2^k$ treatment combinations, replicated $n$ times ($N = n\,2^k$ total runs).

Because every column of the $2^k$ design matrix—including interaction columns formed by element-wise multiplication ($x_{AB} = x_A x_B$)—is **balanced and mutually orthogonal** ($\sum_{u} x_{i,u} x_{j,u} = 0$ for $i \neq j$), every main effect and interaction estimate uses *all* $N$ observations simultaneously and has identical variance $\text{Var}(\hat{E}) = 4\sigma^2 / N$.

## 2. Coded Contrasts, Effects, Regression Coefficients, and Sums of Squares

For any effect $X$ (main or interaction) with coded sign column $c_{X,u} \in \{-1, +1\}$ and cell totals $T_u = \sum_{r=1}^{n} y_{u,r}$, the **contrast** is $C_X = \sum_{u=1}^{2^k} c_{X,u} T_u$. Dividing by half the total runs gives the **effect** (change in mean response from $-1$ to $+1$), half the effect gives the coded **regression coefficient** $\hat{\beta}_X$, and squaring gives the exact orthogonal **sum of squares** $SS_X$:

$$\hat{E}_X = \bar{y}_{X,+} - \bar{y}_{X,-} = \frac{C_X}{n\,2^{k-1}}, \qquad \hat{\beta}_X = \frac{\hat{E}_X}{2}, \qquad SS_X = \frac{C_X^2}{n\,2^k} = \frac{n\,2^k}{4}\,\hat{E}_X^2.$$

With $n \ge 2$ true replicates (independent experimental units randomized in run order, not repeated sub-readings on the same sample!), pure error sum of squares is $SS_{PE} = \sum_u \sum_r (y_{u,r} - \bar{y}_u)^2$ with $\nu_{PE} = 2^k(n - 1)$ degrees of freedom, yielding the exact $F$-ratio $F_X = MS_X / MS_{PE} = SS_X / (SS_{PE} / \nu_{PE})$.

## 3. Center Points and Quadratic Curvature Detection

A two-level $2^k$ design fits a multilinear model with interactions ($y = \beta_0 + \sum \beta_i x_i + \sum \beta_{ij} x_i x_j + \dots$) but cannot estimate pure quadratic terms $\beta_{ii} x_i^2$ because $x_i^2 = +1$ at every corner. Augmenting the design with $n_C$ replicated **center points** at $\mathbf{x} = \mathbf{0}$ accomplishes two things simultaneously without disturbing factorial orthogonality: (1) it supplies pure error $MS_{PE}$ with $n_C - 1$ degrees of freedom even when corners are unreplicated ($n=1$), and (2) the difference $\bar{y}_C - \bar{y}_F$ directly tests overall quadratic curvature $\sum_{i=1}^k \beta_{ii}$ via:

$$SS_{\text{curv}} = \frac{n_F\,n_C\,(\bar{y}_F - \bar{y}_C)^2}{n_F + n_C}, \qquad (1 \text{ degree of freedom}),$$

where $n_F = n\,2^k$ is the total count of corner runs. Large $SS_{\text{curv}} / MS_{PE}$ signals that linear modeling is inadequate and triggers a Response Surface Design.

## 4. Worked Example: Synthetic $2^2$ Adhesive Peel-Force Factorial with Center Points

Suppose an unreplicated $2^2$ factorial ($n_F = 4$ corner runs: $(-1,-1)=18.0\text{ N}$, $(+1,-1)=28.0\text{ N}$, $(-1,+1)=22.0\text{ N}$, $(+1,+1)=36.0\text{ N}$) is augmented with $n_C = 3$ center points $(29.0, 30.0, 28.0\text{ N})$:

1. **Factorial effects & interaction:**
   - $C_A = -18.0 + 28.0 - 22.0 + 36.0 = +24.0\text{ N} \implies \hat{E}_A = 24.0 / 2 = +12.0\text{ N}$, $\hat{\beta}_A = +6.00\text{ N}$, $SS_A = 24.0^2 / 4 = 144.0\text{ N}^2$.
   - $C_B = -18.0 - 28.0 + 22.0 + 36.0 = +12.0\text{ N} \implies \hat{E}_B = +6.0\text{ N}$, $SS_B = 12.0^2 / 4 = 36.0\text{ N}^2$.
   - $C_{AB} = +18.0 - 28.0 - 22.0 + 36.0 = +4.0\text{ N} \implies \hat{E}_{AB} = +2.0\text{ N}$, $SS_{AB} = 4.0^2 / 4 = 4.0\text{ N}^2$.
2. **Curvature & pure error:** Corner mean $\bar{y}_F = 104.0 / 4 = 26.0\text{ N}$, center mean $\bar{y}_C = 87.0 / 3 = 29.0\text{ N}$. Thus $SS_{\text{curv}} = \frac{4 \times 3 \times (26.0 - 29.0)^2}{4 + 3} = \frac{108}{7} = 15.429\text{ N}^2$, while center pure error is $SS_{PE} = (0)^2 + (1)^2 + (-1)^2 = 2.0\text{ N}^2$ ($MS_{PE} = 1.0\text{ N}^2$, $\nu = 2$), giving $F_{\text{curv}} = 15.429$.

## 5. Assumptions and Scope Boundaries

Factorial ANOVA relies on independent run randomization, homoscedastic normal residuals, and genuine physical replicates rather than technical sub-samples. Unreplicated $2^k$ designs without center points cannot separate sparse interaction effects from noise without half-normal probability plots. All examples are synthetic benchtop engineering tests with no clinical trial or regulatory claims.
