# Concept Generation, Pugh Controlled Convergence, Weighted Decision Matrices, and Pareto Trade-Offs

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Pugh Controlled Convergence and Datum Sensitivity

Early-stage concept selection avoids premature design fixation by comparing multiple candidate architectures against a shared baseline called a **datum**. In Stuart Pugh's controlled convergence matrix, each criterion $j \in \{1, \dots, n\}$ is evaluated relative to the datum using strictly ordinal signs: better ($+$ or $+1$), equivalent ($S$ or $0$), or worse ($-$ or $-1$). Summing counts yields $\sum (+)$, $\sum (-)$, $\sum (S)$, and an unweighted net score:

$$N_k = \sum (+)_k - \sum (-)_k.$$

Crucially, Pugh matrices are iterative synthesis tools rather than final scalar optimizations. If concept $B$ beats the datum overall ($N_B > 0$) yet scores poorly ($-$) on thermal stability, the designer inspects whether stabilizing features from the datum or another concept can be hybridized into $B$ to eliminate the weakness without losing its strengths. Repeating the matrix after re-anchoring the datum to the strongest surviving concept tests whether rankings persist or collapse under baseline changes.

## 2. Weighted Decision Matrices, Normalization, and Rank Reversal

When quantitative performance predictions $x_{kj}$ (mass, stiffness, power draw, settling time) become available from first-principles models or bench tests, a weighted decision matrix maps heterogeneous physical units onto a common dimensionless utility scale $s_{kj} \in [0, 1]$ via linear normalization. For a "larger-is-better" metric ($\uparrow$) and a "smaller-is-better" metric ($\downarrow$) evaluated over bounds $[x_{\min,j}, x_{\max,j}]$:

$$s_{kj}^{\uparrow} = \frac{x_{kj} - x_{\min,j}}{x_{\max,j} - x_{\min,j}}, \qquad s_{kj}^{\downarrow} = \frac{x_{\max,j} - x_{kj}}{x_{\max,j} - x_{\min,j}}, \qquad U_k = \sum_{j=1}^{n} w_j\,s_{kj},$$

where normalized criterion weights satisfy $w_j \ge 0$ and $\sum_{j=1}^{n} w_j = 1$. Because local pool min–max scaling ties $x_{\min,j}$ and $x_{\max,j}$ to the current candidate set, adding or deleting a poor, irrelevant alternative can rescale denominators unevenly across criteria and induce artificial **rank reversal**. Anchoring normalization to fixed physical bounds (hard threshold $x_{\text{thresh},j}$ versus aspirational target $x_{\text{target},j}$) eliminates pool-dependent rank reversal across design iterations.

## 3. Pareto Dominance and Weight-Sensitivity Margins

Multi-objective engineering problems rarely possess a single utopia design optimizing every criterion simultaneously. Candidate $A$ **strictly Pareto-dominates** candidate $B$ ($A \succ B$) if $s_{Aj} \ge s_{Bj}$ for every criterion $j$ and $s_{Aj} > s_{Bj}$ for at least one criterion. The **Pareto frontier** (non-dominated set) comprises all feasible concepts for which improving any single objective necessarily degrades at least one other objective.

Checking sensitivity to subjective weights quantifies how robust a winning rank is. Between top-ranked candidate $A$ and runner-up $B$ with utility margin $\Delta U = U_A - U_B > 0$, transferring weight $\delta w$ from criterion $p$ (where $A$ leads by $\Delta s_p = s_{Ap} - s_{Bp} > 0$) to criterion $q$ (where $B$ leads by $\Delta s_q = s_{Bq} - s_{Aq} > 0$) overturns the winner once:

$$\delta w > \frac{U_A - U_B}{\Delta s_p + \Delta s_q}.$$

If the critical shift $\delta w^*$ is small (for example, $< 0.03$), the ranking is fragile and demands sharper engineering modeling or testing rather than subjective weight tuning.

## 4. First-Principles Derivation: Rank Reversal, Simplex Sensitivity, and Non-Convex Frontiers

### 4.1 Exact Algebra of Local Min–Max Rank Reversal

Consider two non-dominated candidates $A$ and $B$ compared on two larger-is-better criteria with weights $w_1 + w_2 = 1$, where $x_{A1} > x_{B1}$ and $x_{B2} > x_{A2}$. Under local min–max normalization over pool $\{A, B\}$ alone, span widths are $D_1 = x_{A1} - x_{B1}$ and $D_2 = x_{B2} - x_{A2}$, giving $s_A = (1, 0)$ and $s_B = (0, 1)$, so:

$$U_A - U_B = w_1 - w_2.$$

Now insert a strictly dominated third concept $C$ with $x_{C1} < x_{B1}$ and $x_{C2} = x_{A2}$. Criterion 2 bounds are unchanged ($D_2' = D_2$), but criterion 1 expands to $D_1' = x_{A1} - x_{C1} > D_1$. While $s_{A1}' = 1$ stays fixed, candidate $B$'s normalized score on criterion 1 jumps from $0$ to $s_{B1}' = (x_{B1} - x_{C1}) / D_1' > 0$. Consequently, the normalized gap on criterion 1 compresses by the factor $\gamma_1 = D_1 / D_1' < 1$:

$$s_{A1}' - s_{B1}' = \frac{x_{A1} - x_{B1}}{x_{A1} - x_{C1}} = \gamma_1 < 1 \implies U_A' - U_B' = w_1\,\gamma_1 - w_2.$$

Whenever $w_1 > w_2$ (so $A$ initially wins), adding the dominated decoy $C$ flips the winner to $B$ as soon as $\gamma_1 < w_2 / w_1$, i.e., whenever:

$$x_{C1} < x_{A1} - \frac{w_1}{w_2}(x_{A1} - x_{B1}).$$

For example, with $w_1 = 0.55$, $w_2 = 0.45$, $A = (90, 50)$, and $B = (70, 90)$, initially $U_A = 0.550 > U_B = 0.450$. Adding dominated $C = (30, 50)$ compresses $\gamma_1 = 20/60 = 1/3 < 0.45/0.55 = 0.818$: $U_A'$ remains $0.550$, whereas $U_B'$ jumps to $0.55(2/3) + 0.45(1) = 0.8167$, reversing the ranking purely from an irrelevant alternative! By contrast, under fixed physical anchor bounds $[x_{\text{thresh},j}, x_{\text{target},j}]$, every $s_{kj}$ depends solely on candidate $k$ and the immutable specification limits, mathematically enforcing the **Independence of Irrelevant Alternatives (IIA)** axiom.

### 4.2 Pairwise and Minimum-Norm Weight Perturbation on the Simplex

Let $\mathbf{d} = \mathbf{s}_A - \mathbf{s}_B \in \mathbb{R}^n$ be the score-difference vector so that $\Delta U = \mathbf{w}^T \mathbf{d} > 0$. Any valid weight perturbation $\Delta\mathbf{w}$ preserving normalization $\sum_j (w_j + \Delta w_j) = 1$ must satisfy the simplex tangent constraint $\mathbf{1}^T \Delta\mathbf{w} = 0$.

1. **Two-criterion transfer ($p \to q$):** Setting $\Delta w_p = -\delta w$, $\Delta w_q = +\delta w$, and all other $\Delta w_j = 0$ satisfies $\mathbf{1}^T\Delta\mathbf{w} = 0$ identically and yields:
   $$\Delta U(\delta w) = \Delta U + \Delta\mathbf{w}^T \mathbf{d} = \Delta U - \delta w\,(d_p - d_q) = \Delta U - \delta w\,(\Delta s_p + \Delta s_q).$$
   Setting $\Delta U(\delta w^*) = 0$ gives the exact pairwise crossover $\delta w^* = \Delta U / (\Delta s_p + \Delta s_q)$, which is feasible provided $\delta w^* \le w_p$ (weights remain nonnegative).
2. **Minimum Euclidean simplex perturbation:** To find the smallest simultaneous perturbation $\|\Delta\mathbf{w}\|_2$ across *all* $n$ weights that reverses rank ($\mathbf{d}^T \Delta\mathbf{w} = -\Delta U$ subject to $\mathbf{1}^T \Delta\mathbf{w} = 0$), project $\mathbf{d}$ onto the zero-sum subspace by subtracting its mean $\bar{d} = \frac{1}{n}\sum_{j=1}^{n} d_j$, defining $\tilde{\mathbf{d}} = \mathbf{d} - \bar{d}\mathbf{1}$. By the Cauchy–Schwarz inequality:
   $$|\mathbf{d}^T\Delta\mathbf{w}| = |\tilde{\mathbf{d}}^T\Delta\mathbf{w}| \le \|\tilde{\mathbf{d}}\|_2\,\|\Delta\mathbf{w}\|_2 \implies \|\Delta\mathbf{w}\|_{\min} = \frac{\Delta U}{\|\tilde{\mathbf{d}}\|_2}, \qquad \Delta\mathbf{w}^* = -\frac{\Delta U}{\|\tilde{\mathbf{d}}\|_2^2}\,\tilde{\mathbf{d}}.$$
   This closed-form margin immediately tells a review team whether rank stability survives realistic uncertainty in stakeholder weights (for instance, $\pm 0.05$ per criterion).

### 4.3 Supporting Hyperplanes and Non-Convex Pareto Frontiers

Maximizing linear weighted utility $U(\mathbf{s}) = \mathbf{w}^T\mathbf{s}$ over a feasible set $\mathcal{S}$ geometrically pushes a hyperplane with normal $\mathbf{w} > \mathbf{0}$ outward until it last touches $\mathcal{S}$. By the **Supporting Hyperplane Theorem**, every maximizer of $\mathbf{w}^T\mathbf{s}$ with strictly positive weights is guaranteed to be Pareto-optimal—*however, the converse fails when the Pareto frontier is non-convex!*

Suppose three non-dominated concepts have normalized score pairs $P_1 = (1.0, 0.0)$, $P_2 = (0.4, 0.4)$, and $P_3 = (0.0, 1.0)$. Clearly $P_2$ is strictly non-dominated (neither $P_1$ nor $P_3$ beats it on both criteria). Yet for *any* positive weight vector $(w_1, 1 - w_1)$:

$$U(P_2) = 0.4\,w_1 + 0.4(1 - w_1) = 0.40 < \max(w_1,\, 1 - w_1) = \max\big(U(P_1),\, U(P_3)\big),$$

because $\max(w_1, 1 - w_1) \ge 0.50$ everywhere on $[0, 1]$! Thus no choice of linear weights can ever select the balanced compromise $P_2$ because it sits inside the convex hull of $\{P_1, P_3\}$. To expose non-convex Pareto compromises, engineers use either the **$\varepsilon$-constraint method** (maximize $s_1$ subject to hard threshold $s_2 \ge \varepsilon$) or **weighted Chebyshev scalarization**:

$$\min_{k} \max_{j=1,\dots,n} w_j\,(s_j^* - s_{kj}),$$

where $s_j^* = 1$ is the utopia anchor; Chebyshev contours are right-angled boxes that penetrate non-convex indentations cleanly.

## 5. Quantitative Scaling and Regime Comparison

| Selection Method | Input Scale Required | Immune to Rank Reversal (IIA)? | Captures Non-Convex Pareto Points? | Allows High Score to Offset Failure? | Primary Design Phase |
| --- | --- | --- | --- | --- | --- |
| Pugh Controlled Convergence | Ordinal ($+, S, -$) vs. datum | No (datum-dependent; requires rotation) | N/A (screening/hybridization) | Partially if net count hides critical $-$ | Early concept ideation & hybridization |
| Local Min–Max Weighted Matrix | Cardinal metrics | **No** (decoy shifts $x_{\min}, x_{\max}$) | No (convex hull only) | Yes (fully compensatory additive sum) | Discouraged without fixed anchors |
| Fixed-Anchor Weighted Utility | Cardinal + physical bounds | **Yes** (bounds fixed externally) | No (convex hull only) | Yes (unless preceded by hard gates) | Subsystem trade studies |
| Weighted Chebyshev Scalarization | Cardinal + utopia anchor $s^*$ | **Yes** (with fixed utopia bounds) | **Yes** (reaches indented fronts) | Limited (minimizes worst weighted gap) | Balanced multi-objective trade-offs |
| Hard-Gate Filter + Pareto Front | Cardinal + pass/fail bounds | **Yes** | **Yes** (retains full non-dominated set) | **No** (infeasible concepts rejected first) | Preliminary design review (PDR) |

## 6. Worked Example: Synthetic Decision Matrix and Weight-Sensitivity Threshold

Suppose two fictional actuator linkages $C_1$ and $C_2$ are evaluated on stiffness ($w_1 = 0.60$, larger is better) and mass ($w_2 = 0.40$, smaller is better) against fixed physical anchor limits: stiffness $[100, 300]\text{ N/mm}$ and mass $[1.0, 5.0]\text{ kg}$. Candidate $C_1$ achieves $(260\text{ N/mm}, 2.6\text{ kg})$ and $C_2$ achieves $(200\text{ N/mm}, 1.8\text{ kg})$:

1. **Normalized scores:**
   - For $C_1$: $s_{11} = (260 - 100)/200 = 0.800$ and $s_{12} = (5.0 - 2.6)/4.0 = 0.600$.
   - For $C_2$: $s_{21} = (200 - 100)/200 = 0.500$ and $s_{22} = (5.0 - 1.8)/4.0 = 0.800$.
   - Neither dominates: $C_1$ leads in stiffness ($\Delta s_1 = +0.300$) while $C_2$ leads in mass ($\Delta s_2 = +0.200$), so both lie on the Pareto frontier.
2. **Weighted utilities:** $U_1 = 0.60(0.800) + 0.40(0.600) = 0.720$, whereas $U_2 = 0.60(0.500) + 0.40(0.800) = 0.620$, giving margin $\Delta U = 0.100$.
3. **Rank-reversal weight shift:** Moving $\delta w$ from stiffness to mass flips the winner when:
   $$\delta w > \frac{0.720 - 0.620}{0.300 + 0.200} = \frac{0.100}{0.500} = 0.200.$$
   Thus $w_2$ would need to rise above $0.60$ (and $w_1$ drop below $0.40$) to overturn $C_1$. Checking the minimum Euclidean simplex shift with $\mathbf{d} = (+0.300, -0.200)^T$, $\bar{d} = +0.050$, and $\tilde{\mathbf{d}} = (+0.250, -0.250)^T$ yields $\|\Delta\mathbf{w}\|_{\min} = 0.100 / \sqrt{0.25^2 + 0.25^2} = 0.2828$ (corresponding exactly to $\Delta w = (-0.200, +0.200)$ in 2D).

## 7. Model Breakdown and Experimental Confounders

1. **Compensatory Masking of Hard Limits:** Because an additive utility sum allows an exceptional score on cost or mass to offset a failing structural deflection or thermal margin, non-negotiable physical limits must always be enforced as binary pass/fail screening gates *before* weighted scoring.
2. **Correlated / Double-Counted Criteria:** Including both "structural mass" and "shipping weight" as separate criteria silently double-weights mass and violates the mutual preferential independence assumption of linear additive utility.
3. **Datum Anchoring Bias in Pugh Matrices:** Choosing an unusually weak datum inflates $+$ counts across every concept and masks relative weaknesses among top contenders; conversely, an overly familiar legacy datum can bias teams toward $S$ ratings. Always rotate the datum to the top candidate for a second convergence pass.
4. **Point-Estimate Fragility Under Prediction Uncertainty:** Early CAD or hand-calculation metrics carry substantial estimation uncertainty ($\pm 10\%\text{–}30\%$). Ranking two candidates separated by $\Delta U = 0.02$ when underlying stiffness estimates carry $\pm 15\%$ uncertainty confuses model noise with architectural superiority—propagating metric uncertainties (Modules 4–5) into $U_k$ reveals whether candidate intervals overlap.

## 8. Assumptions and Scope Boundaries

Linear additive utility assumes mutual preferential independence across criteria, fixed physical normalization anchors, and prior binary screening of all hard constraints. Weighted decision matrices support early engineering architecture comparison only and do not substitute for structural safety qualification, PE certification, clinical risk–benefit evaluation, FDA/EMA regulatory decisions, or commercial pricing models.
