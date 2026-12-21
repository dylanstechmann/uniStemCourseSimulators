# Engineering Needs Framing, Functional Decomposition, Axiomatic Independence, and QFD Weighting

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Translating Stakeholder Needs into Quantitative Engineering Requirements

Disciplined engineering design begins before selecting hardware by separating *needs* (what a system must accomplish in a bounded operating context) from *solutions* (specific physical embodiments). Functional decomposition partitions an overall system transformation into conserved flows of energy, material, and information/signal across black-box subfunctions. Each subfunction maps to measurable **Functional Requirements** ($FR_i$) bounded by explicit target tolerances rather than vague qualitative adjectives such as "rigid," "accurate," or "fast."

Two complementary quantitative tools structure this front-end translation: **Quality Function Deployment (QFD)** House of Quality matrices and **Nam Suh's Axiomatic Design** framework. In QFD, customer or stakeholder requirement weights $w_i > 0$ (normalized so $\sum_{i=1}^{m} w_i = 1$, or stated on a fixed positive rating scale) link to Engineering Characteristics ($EC_j$) through a relationship strength matrix $R_{ij} \in \{0, 1, 3, 9\}$ representing absent, weak, moderate, or strong coupling. The absolute technical importance $T_j$ and normalized importance share $\tilde{T}_j$ of characteristic $j$ are:

$$T_j = \sum_{i=1}^{m} w_i\,R_{ij}, \qquad \tilde{T}_j = \frac{T_j}{\sum_{k=1}^{n} T_k}.$$

Normalizing $T_j$ into $\tilde{T}_j$ prevents raw stakeholder-scale inflation from distorting engineering allocation budgets when comparing subsystems. Simultaneously, the QFD roof correlation matrix records physical trade-offs (for example, increasing wall stiffness versus minimizing structural mass) so conflicting technical specifications are surfaced before detailed CAD or prototype fabrication begins.

## 2. Axiomatic Design: Independence, Decoupling, and Information Content

In Suh's Axiomatic Design formulation, a design maps $m$ Functional Requirements $\mathbf{FR}$ in the functional domain to $n$ Design Parameters $\mathbf{DP}$ in the physical domain through a local linear sensitivity (Jacobian) matrix $[A]$:

$$\{\mathbf{FR}\} = [A]\{\mathbf{DP}\}, \qquad A_{ij} = \frac{\partial FR_i}{\partial DP_j}.$$

The **Independence Axiom** requires that functional requirements remain mutually independent when design parameters are tuned:

- **Uncoupled design ($[A]$ diagonal):** Each $FR_i$ depends solely on $DP_i$ ($A_{ij} = 0$ for $i \neq j$). Requirements can be tuned in any order without cross-talk.
- **Decoupled design ($[A]$ lower- or upper-triangular after row/column permutation):** Each $FR_i$ can be satisfied sequentially without disturbing previously satisfied requirements, provided parameters follow the triangularization sequence (for lower-triangular $[A]$, set $DP_1$ first to lock $FR_1$, then adjust $DP_2$ to satisfy $FR_2$, and so on).
- **Coupled design ($[A]$ full or non-triangularizable):** Every adjustment to a single $DP_j$ perturbs multiple $FR_i$ simultaneously, inducing iterative rework or oscillatory tuning failure.

Among designs satisfying the Independence Axiom, the **Information Axiom** selects the candidate with minimum total information content $I = \sum_i \log_2(1/p_i)$ [bits], where $p_i$ is the probability that system capability falls inside the specified design range (for a uniform capability distribution, the overlap ratio $\text{common range} / \text{system range}$).

## 3. First-Principles Derivation: QFD Invariance, Matrix Coupling Metrics, and Information Additivity

### 3.1 Scale Invariance and Weight Sensitivity of QFD Shares

Suppose stakeholder weights are rescaled uniformly by any positive constant $\alpha > 0$, so $w_i' = \alpha w_i$. Then $T_j' = \sum_i (\alpha w_i) R_{ij} = \alpha T_j$, and the factor $\alpha$ cancels identically in the normalized share:

$$\tilde{T}_j' = \frac{\alpha T_j}{\sum_{k=1}^{n} \alpha T_k} = \frac{T_j}{\sum_{k=1}^{n} T_k} = \tilde{T}_j.$$

To evaluate how sensitive an engineering priority $\tilde{T}_j$ is to an individual stakeholder weight $w_i$, differentiate $\tilde{T}_j = T_j / S_T$ (where $S_T = \sum_{k=1}^{n} T_k$ and $R_{i\bullet} = \sum_{k=1}^{n} R_{ik}$ is row sum $i$) using the quotient rule:

$$\frac{\partial \tilde{T}_j}{\partial w_i} = \frac{R_{ij}\,S_T - T_j\,R_{i\bullet}}{S_T^2} = \frac{R_{ij} - \tilde{T}_j\,R_{i\bullet}}{S_T}.$$

Notice the clear physical interpretation: increasing stakeholder weight $w_i$ raises the normalized share of characteristic $EC_j$ if and only if $R_{ij} / R_{i\bullet} > \tilde{T}_j$—that is, only when requirement $i$ loads more heavily onto $EC_j$ than the current portfolio average.

### 3.2 Perturbation Decoupling, Reangularity, and Semangularity

Consider small adjustments $\{\Delta \mathbf{DP}\}$ around a nominal operating point $\mathbf{DP}_0$: $\{\Delta \mathbf{FR}\} = [A]\{\Delta \mathbf{DP}\} + \mathcal{O}(\|\Delta \mathbf{DP}\|^2)$. For a $2 \times 2$ matrix with columns $\mathbf{a}_1 = (A_{11}, A_{21})^T$ and $\mathbf{a}_2 = (A_{12}, A_{22})^T$, a lower-triangular decoupled system ($A_{12} = 0$, $A_{11} A_{22} \neq 0$) hits targets $(\Delta FR_1, \Delta FR_2)$ in strictly two non-iterative steps:

$$\Delta DP_1 = \frac{\Delta FR_1}{A_{11}}, \qquad \Delta DP_2 = \frac{\Delta FR_2 - A_{21}\,\Delta DP_1}{A_{22}}.$$

By contrast, when both $A_{12}$ and $A_{21}$ are nonzero, coordinate-wise tuning contracts residual error per Gauss–Seidel cycle by $\rho_{\text{GS}} = \left|\frac{A_{12} A_{21}}{A_{11} A_{22}}\right|$, diverging outright whenever $\rho_{\text{GS}} \ge 1$.

Suh formalized column coupling via two dimensionless invariants—**Reangularity** $R$ (column orthogonality) and **Semangularity** $S$ (diagonal alignment):

$$R = \prod_{\substack{i=1,\dots,n-1 \\ j=i+1,\dots,n}} \sqrt{1 - \frac{(\mathbf{a}_i \cdot \mathbf{a}_j)^2}{\|\mathbf{a}_i\|_2^2\,\|\mathbf{a}_j\|_2^2}}, \qquad S = \prod_{j=1}^{n} \frac{|A_{jj}|}{\|\mathbf{a}_j\|_2}.$$

Both lie in $[0, 1]$ and are invariant to column rescaling (rows should be tolerance-normalized before comparing). For a $2 \times 2$ matrix with inter-column angle $\theta_{12}$, $R = |\sin \theta_{12}|$:

1. **Uncoupled diagonal ($A_{12} = A_{21} = 0$):** $\mathbf{a}_1 \perp \mathbf{a}_2$ gives $R = S = 1$.
2. **Decoupled triangular ($A_{12} = 0, A_{21} \neq 0$):** Since $\frac{|A_{22}|}{\|\mathbf{a}_2\|_2} = 1$ and $\frac{\mathbf{a}_1 \cdot \mathbf{a}_2}{\|\mathbf{a}_1\|_2 \|\mathbf{a}_2\|_2} = \frac{A_{21}}{\|\mathbf{a}_1\|_2}$, any triangular $2 \times 2$ design obeys:
   $$R = \sqrt{1 - \frac{A_{21}^2}{A_{11}^2 + A_{21}^2}} = \frac{|A_{11}|}{\sqrt{A_{11}^2 + A_{21}^2}} = S < 1.$$
3. **Coupled ($A_{12}, A_{21} \neq 0$):** Off-diagonal tilt lowers $S$ and drives $R \to 0$ as $\det[A] \to 0$.

### 3.3 Continuous Derivation of the Information Axiom

Suppose a realized manufacturing or control process produces actual functional performance $X_i$ following probability density function $p_{S,i}(x)$ (the **system range**), while the specification demands $X_i \in [FR_{i,\min}, FR_{i,\max}]$ (the **design range**). The probability of satisfying requirement $i$ is the integral over the **common range** (intersection of system support and design range):

$$p_i = \int_{FR_{i,\min}}^{FR_{i,\max}} p_{S,i}(x)\,dx.$$

Two canonical cases arise in early-stage design audits:

- **Uniform system capability** over $[a, b]$ with width $\Delta_{\text{sys}} = b - a$: the integral reduces to the geometric overlap fraction $p_i = \Delta_{\text{common}} / \Delta_{\text{sys}}$, where $\Delta_{\text{common}} = \max\!\left(0,\, \min(b, FR_{i,\max}) - \max(a, FR_{i,\min})\right)$.
- **Gaussian system capability** $X_i \sim \mathcal{N}(\mu_i, \sigma_i^2)$: the integral evaluates in terms of the standard normal CDF $\Phi$:
  $$p_i = \Phi\!\left(\frac{FR_{i,\max} - \mu_i}{\sigma_i}\right) - \Phi\!\left(\frac{FR_{i,\min} - \mu_i}{\sigma_i}\right).$$

Taking the base-2 Shannon self-information $I_i = -\log_2 p_i = \log_2(1/p_i)$ measures design complexity in bits: $p_i = 1$ yields $I_i = 0\text{ bits}$ (guaranteed compliance), $p_i = 0.50$ yields $I_i = 1.0\text{ bit}$, and $p_i \to 0$ drives $I_i \to \infty$ (infeasible design). When an uncoupled design achieves statistically independent functional outcomes, joint satisfaction probability factors as $P(\text{all } FR_i) = \prod_{i=1}^{m} p_i$, so total information is strictly additive:

$$I_{\text{total}} = -\log_2\!\left(\prod_{i=1}^{m} p_i\right) = \sum_{i=1}^{m} \log_2\!\left(\frac{1}{p_i}\right).$$

When functional requirements are coupled or share a common noise source, Bayes' chain rule replaces $p_i$ with conditional probabilities $p(FR_i \mid FR_1, \dots, FR_{i-1})$, demonstrating mathematically why the Independence Axiom must be satisfied *before* minimizing additive information content.

## 4. Quantitative Scaling and Regime Comparison

| Architecture Regime | Matrix Structure $[A]$ ($m \times n$) | Reangularity $R$ & Semangularity $S$ ($2\times 2$) | Tuning Complexity & Iteration | Tolerance / Information Risk |
| --- | --- | --- | --- | --- |
| Uncoupled (ideal) | Diagonal, $m = n$ | $R = 1,\; S = 1$ | Zero iteration; arbitrary tuning order ($O(n)$ steps) | Lowest; $I_{\text{total}} = \sum I_i$ additive |
| Decoupled (acceptable) | Triangular (permutable), $m = n$ | $R = S < 1$ (drops as $\|A_{21}/A_{11}\|$ grows) | Zero iteration *only* in triangular order; rework if reversed | Moderate; early $DP_1$ error propagates into $FR_2$ |
| Coupled (weakly) | Full, $\rho_{\text{GS}} = \left|\frac{A_{12}A_{21}}{A_{11}A_{22}}\right| < 1$ | $R < 1,\; S < 1$ (generally $R \neq S$) | Iterative damped convergence; error decays as $\rho_{\text{GS}}^k$ | Elevated; joint tolerance tightening needed |
| Coupled (strongly / singular) | Full, $\rho_{\text{GS}} \ge 1$ or $\det[A] \approx 0$ | $R \to 0,\; S \to 0$ | Divergent or oscillatory under sequential tuning | Severe; small $DP$ noise explodes $FR$ error |
| Redundant ($n > m$) | Wide rectangular | Not square; $n - m$ free DPs | Extra parameters allow fixing $n - m$ DPs to decouple | Manageable if extra DPs are frozen properly |
| Under-actuated ($n < m$) | Tall rectangular | Rank-deficient for $m$ FRs | Impossible to hit arbitrary $\mathbf{FR}$ independently | Infeasible ($I \to \infty$) unless FRs are merged |

## 5. Worked Example: Synthetic QFD Importance and Axiomatic Matrix Audit

Consider a fictional benchtop optical alignment fixture evaluated against three normalized stakeholder weights $w = (0.50, 0.30, 0.20)$ and two engineering characteristics ($EC_1$: kinematic stage stiffness, $EC_2$: thermal drift coefficient) with relationship columns $R_{\cdot 1} = (9, 3, 1)^T$ and $R_{\cdot 2} = (3, 9, 3)^T$:

1. **QFD Technical Importance & Sensitivity:**
   - $T_1 = 0.50(9) + 0.30(3) + 0.20(1) = 4.50 + 0.90 + 0.20 = 5.60$.
   - $T_2 = 0.50(3) + 0.30(9) + 0.20(3) = 1.50 + 2.70 + 0.60 = 4.80$.
   - Total importance $S_T = 10.40$, yielding normalized share $\tilde{T}_1 = 5.60 / 10.40 = 0.5385$ ($53.85\%$) and $\tilde{T}_2 = 0.4615$ ($46.15\%$).
   - Checking weight sensitivity to stakeholder need 1 ($R_{11} = 9, R_{1\bullet} = 12$): $\frac{\partial \tilde{T}_1}{\partial w_1} = \frac{9 - 0.5385(12)}{10.40} = +0.244$, confirming that raising need 1 further increases the priority share of kinematic stiffness.
2. **Axiomatic Information Content:** Suppose $FR_1$ has design range $[10.0, 12.0]\text{ N/mm}$ while a prototype exhibits uniform capability over $[10.5, 13.5]\text{ N/mm}$ (system width $\Delta_{\text{sys}} = 3.0\text{ N/mm}$). The common overlap is $[10.5, 12.0]$ (width $1.5\text{ N/mm}$), so $p_1 = 1.5 / 3.0 = 0.50$ and $I_1 = \log_2(1/0.50) = 1.000\text{ bit}$.
3. **Matrix Classification & Reangularity/Semangularity:** Suppose a normalized $2 \times 2$ decoupled candidate has lower-triangular matrix $[A] = \begin{pmatrix} 3.0 & 0 \\ 4.0 & 5.0 \end{pmatrix}$ ($A_{12} = 0$, $A_{21} \neq 0$). Adjusting $DP_1$ fixes $FR_1$ first, and adjusting $DP_2$ corrects $FR_2$ without perturbing $FR_1$. Its column norms are $\|\mathbf{a}_1\|_2 = \sqrt{3.0^2 + 4.0^2} = 5.0$ and $\|\mathbf{a}_2\|_2 = 5.0$, with inner product $\mathbf{a}_1 \cdot \mathbf{a}_2 = 20.0$:
   $$S = \frac{3.0}{5.0} \times \frac{5.0}{5.0} = 0.600, \qquad R = \sqrt{1 - \left(\frac{20.0}{5.0 \times 5.0}\right)^2} = \sqrt{1 - 0.64} = 0.600,$$
   confirming $R = S = 0.600 < 1$ for this decoupled triangular architecture.

## 6. Model Breakdown and Experimental Confounders

1. **Nonlinear Re-Coupling Outside Small Perturbations:** Local linearization $[A]$ holds only near the nominal operating point. Actuator saturation, mechanical backlash, thermal warping, or joint friction can introduce nonzero cross-derivatives $A_{12}(\mathbf{DP}) \neq 0$ at extreme loads, converting a nominally triangular decoupled fixture into a coupled system during physical verification.
2. **Ordinal Distortion in QFD $\{0, 1, 3, 9\}$ Scores:** The $0\text{–}1\text{–}3\text{–}9$ scale is a heuristic nonlinear weighting convention, not a calibrated physical interval scale. Replacing $\{0, 1, 3, 9\}$ with $\{0, 1, 2, 5\}$ can reorder closely spaced $EC_j$ ranks; engineers must verify ranking stability before freezing subsystem budgets.
3. **Correlated Stakeholder Needs (Double Counting):** Listing two highly overlapping customer statements (such as "low weight" and "easy single-hand portability") inflates the effective weight on mass unless correlated needs are orthogonalized during functional decomposition.
4. **Row-Scaling Distortion of $R$ and $S$:** Changing the physical units of $FR_1$ relative to $FR_2$ (for example, millimeters versus meters) rescales row 1 of $[A]$ and alters both $R$ and $S$ artificially. Always normalize each row of $[A]$ by its functional tolerance width $\Delta FR_i$ before computing coupling indices.
5. **Correlated Failure Probabilities in $I_{\text{total}}$:** Summing $\log_2(1/p_i)$ assumes independent margins; when a single thermal or machining drift shifts both $FR_1$ and $FR_2$ together, true joint failure probability differs from $1 - p_1 p_2$ and must be evaluated via joint Monte Carlo or conditional probability bounds.

## 7. Assumptions and Scope Boundaries

Linearized sensitivity $[A]$ applies strictly to smooth, differentiable perturbations around an operating point, and QFD weights reflect structured stakeholder prioritization conventions rather than fundamental physical laws. All examples here are original synthetic mechanical and instrumentation framing exercises and explicitly exclude clinical device trials, FDA/EMA regulatory clearance pathways, professional engineering (PE) licensure sign-off, and commercial market forecasts.
