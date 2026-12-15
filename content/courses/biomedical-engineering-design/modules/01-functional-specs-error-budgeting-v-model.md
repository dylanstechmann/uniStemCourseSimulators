# Quantitative Functional Specifications, Error Budgeting, and V-Model Traceability

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Translating Functional Requirements into Sensitivity Jacobians

Rigorous biomedical instrument design begins by expressing measurable system outputs $\mathbf{y} = (y_1, \dots, y_m)^T$ as explicit mathematical functions of physical design parameters $\mathbf{x} = (x_1, \dots, x_n)^T$. Near a nominal operating point $\mathbf{x}_0$, first-order Taylor expansion defines the design sensitivity matrix (Jacobian) $\mathbf{J}$ with entries $J_{ij} = \partial y_i / \partial x_j$:

$$\Delta y_i \approx \sum_{j=1}^n J_{ij}\,\Delta x_j = \sum_{j=1}^n S_{ij}\,\Delta x_j.$$

In Suh's Axiomatic Design framework, the structure of $\mathbf{J}$ governs controllability and verification effort:
- **Uncoupled design:** $\mathbf{J}$ is diagonal ($J_{ij} = 0$ for $i \neq j$), so each design parameter tunes exactly one functional requirement independently.
- **Decoupled design:** $\mathbf{J}$ is lower triangular (after suitable row/column ordering), permitting sequential adjustment without iterating backward.
- **Coupled design:** $\mathbf{J}$ contains non-removable off-diagonal cycles, forcing simultaneous multi-parameter optimization.

## 2. Worst-Case vs. Statistical Root-Sum-Square (RSS) Error Budgets

Suppose parameter $x_j$ varies within symmetric bilateral tolerance $\pm \delta x_j$. Two standard error-budget aggregations bound total functional variation $\Delta y_i$:

1. **Worst-case (arithmetic) bound:** Assumes all deviations align simultaneously at their extremes:
   $$\Delta y_{i,\text{WC}} = \sum_{j=1}^n |S_{ij}|\,\delta x_j.$$
2. **Root-sum-square (RSS) statistical bound:** Assumes independent, zero-mean random parameter variations sharing a common confidence multiple (e.g., $\delta x_j = 3\sigma_j$):
   $$\Delta y_{i,\text{RSS}} = \sqrt{\sum_{j=1}^n (S_{ij}\,\delta x_j)^2}.$$

Clearly $\Delta y_{i,\text{RSS}} \le \Delta y_{i,\text{WC}}$, with equality only when a single term dominates. Worst-case budgeting guarantees zero geometric interference or hard-limit excursion if independence fails, whereas RSS budgeting prevents severe over-tolerancing in multi-component assemblies.

## 3. Design Margin Index and V-Model Traceability

When verifying a specification limit $\text{USL}$ against a nominal response $\mu_y$ subject to both manufacturing variation $\sigma_{\text{proc}}$ and measurement-system noise $\sigma_{\text{meas}}$, total observed variance adds in quadrature:

$$\sigma_{\text{eff}} = \sqrt{\sigma_{\text{proc}}^2 + \sigma_{\text{meas}}^2}, \qquad Z_{\text{margin}} = \frac{\text{USL} - \mu_y}{\sigma_{\text{eff}}}.$$

In V-model engineering development, every decomposed requirement on the left leg (system requirements $\to$ subsystem budgets $\to$ component specifications) pairs bijectively with a quantitative verification test on the right leg (unit bench verification $\to$ subsystem integration $\to$ system validation against synthetic user needs). Missing or many-to-none links break traceability and obscure whether observed test deviations arise from component drift or test-fixture uncertainty.

## 4. Worked Example: Microfluidic Flow Error Budget and Margin

Consider a linearized synthetic flow-control requirement $y = 2.00\,x_1 + 1.50\,x_2$ with tolerances $\delta x_1 = 0.040$ and $\delta x_2 = 0.030$:

1. **Sensitivity contributions:** $|S_1|\delta x_1 = 2.00 \times 0.040 = 0.080$, and $|S_2|\delta x_2 = 1.50 \times 0.030 = 0.045$.
2. **Worst-case vs. RSS error:**
   $$\Delta y_{\text{WC}} = 0.080 + 0.045 = 0.125, \qquad \Delta y_{\text{RSS}} = \sqrt{0.080^2 + 0.045^2} = \sqrt{0.008425} = 0.09179.$$
3. **Design margin index:** Suppose nominal $\mu_y = 10.00$ against $\text{USL} = 10.50$, with process standard deviation $\sigma_{\text{proc}} = 0.12$ and measurement repeatability $\sigma_{\text{meas}} = 0.05$:
   $$\sigma_{\text{eff}} = \sqrt{0.12^2 + 0.05^2} = 0.130, \qquad Z_{\text{margin}} = \frac{10.50 - 10.00}{0.130} = 3.846.$$

## 5. Model Assumptions and Scope Boundaries

Linear sensitivity matrices assume small perturbations $\delta x_j$ around smooth operating points and neglect second-order curvature. RSS addition strictly requires uncorrelated errors; shared thermal drift or common calibration bias must be added linearly before squaring independent terms. All specifications and V-model mappings in this module represent pre-clinical engineering verification methods rather than regulatory design-history-file submissions or clinical qualification claims.
