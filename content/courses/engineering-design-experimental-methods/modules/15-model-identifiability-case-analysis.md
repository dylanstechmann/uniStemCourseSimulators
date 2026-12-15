# Case Analysis: Experimental Confounding, Aliasing, and Variance-Component Identifiability

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. When Experimental Observations Fail to Identify Physical Parameters

A well-fitting empirical regression or scalar pass metric does not prove that individual physical parameters are uniquely identifiable. Across engineering experiments, four recurring non-identifiability traps arise when experimental geometry lacks orthogonal excitation:
1. **Fractional factorial aliasing ($2^{k-p}$):** In a Resolution IV design with $I = ABCD$, observing a strong contrast $C_{AB} = +16.0$ constrains only the sum $\beta_{AB} + \beta_{CD} = +2.00$, leaving infinitely many $(\beta_{AB}, \beta_{CD})$ pairs indistinguishable.
2. **One-level / single-operator metrology:** Measuring parts repeatedly with a single operator yields $\sigma_{\text{repeat}}^2$ only; between-operator reproducibility $\sigma_{\text{reprod}}^2$ is strictly unidentifiable without crossed multi-operator trials. Similarly, testing parts from a single lot cannot separate lot-to-lot drift from machine drift.
3. **Unreplicated $2^k$ without center points:** A model fitting all $2^k$ parameters has zero residual degrees of freedom—$R^2 = 1.000$ identically regardless of noise! Without center points or external replicates, pure error $\sigma^2$ and quadratic curvature $\sum \beta_{ii}$ remain unidentifiable.
4. **Censored or single-stress Weibull fits:** Testing at one accelerated temperature $T_{\text{test}}$ identifies life at $T_{\text{test}}$ but leaves activation energy $E_a$ completely unidentifiable, making extrapolation to $T_{\text{use}}$ mathematically arbitrary.

## 2. Orthogonal Experimental Perturbations that Break Degeneracy

Every structural degeneracy requires a targeted experimental perturbation orthogonal to the confounded subspace:
- **Partial or full foldover:** Reversing selected columns (e.g., $A \to -A$ or $D \to -D$ in $I = ABCD$) changes the defining sign to $I = -ABCD$, turning $AB + CD$ and $AB - CD$ into an invertible $2 \times 2$ linear system: $\hat{\beta}_{AB} = \frac{1}{2}([AB]_+ + [AB]_-)$ and $\hat{\beta}_{CD} = \frac{1}{2}([AB]_+ - [AB]_-)$.
- **Crossed operator $\times$ part randomization:** Assigning multiple operators to measure the same parts in blind random order separates $\sigma_{\text{part}}^2$, $\sigma_{\text{repeat}}^2$, and $\sigma_{\text{reprod}}^2$.
- **Multi-temperature Arrhenius allocation:** Running at least three elevated temperature tiers breaks $(E_a, \eta_0)$ collinearity and tests Arrhenius linearity.

## 3. Worked Example: Breaking $AB + CD$ Aliasing via Selective Foldover

Suppose a Resolution IV $2^{4-1}$ experiment ($I = +ABCD$, $8$ runs) yields combined contrast estimate $[AB]_1 = \hat{E}_{AB} + \hat{E}_{CD} = +10.0\text{ units}$. A single foldover block reversing factor $D$ ($I = -ABCD$, $8$ additional runs) yields $[AB]_2 = \hat{E}_{AB} - \hat{E}_{CD} = +2.0\text{ units}$:

1. **Exact de-aliasing:** Adding and subtracting the two block estimates separates both two-factor interactions cleanly:
   $$\hat{E}_{AB} = \frac{+10.0 + 2.0}{2} = +6.0\text{ units}, \qquad \hat{E}_{CD} = \frac{+10.0 - 2.0}{2} = +4.0\text{ units}.$$
2. **Contrast sensitivity:** Had the foldover reversed *all* four factors ($A, B, C, D \to -A, -B, -C, -D$), the even-length word $+ABCD$ would keep the exact same sign $(-1)^4 = +1$ and **fail** to separate $AB$ from $CD$! Only reversing an *odd* number of letters in $ABCD$ (such as $D$ alone) flips the defining sign of a length-4 word.

## 4. Assumptions and Scope Boundaries

De-aliasing via foldover assumes block-to-block shift enters orthogonally (which is absorbed into the defining contrast block effect without biasing de-aliased 2FIs). Identifiability diagnostics here apply strictly to synthetic engineering experimentation and exclude clinical trial protocol adjudication, FDA/EMA regulatory approval, human dosing, or commercial claims.
