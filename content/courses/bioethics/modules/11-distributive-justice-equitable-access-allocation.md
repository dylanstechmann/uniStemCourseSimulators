# Distributive Justice, Scarce Resource Allocation, and Equitable Access Models

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no commercial pricing policy, reimbursement legal claims, hospital triage mandates, or clinical dosing rules.

## 1. Competing Principles of Distributive Justice in Research and Access

The Belmont principle of **Justice** asks who bears research risks and who can plausibly benefit from resulting scientific knowledge. Three classical analytical frameworks yield sharply different allocation priorities under scarcity:

1. **Utilitarian / Aggregate Welfare Maximization:** Allocates scarce resources to maximize total expected health-adjusted outcomes (e.g., total QALYs or DALYs averted), treating one unit of gain identically regardless of who receives it.
2. **Rawlsian Maximin / Prioritarianism:** Evaluates allocations by how well they raise the **worst-off** subgroup (maximin) or applies strictly concave weights that give higher marginal ethical value to gains among disadvantaged or under-represented groups.
3. **Representational / Epistemic Equity:** Recognizes that genomic reference panels and polygenic risk models trained predominantly on one ancestry group lose predictive accuracy in under-sampled populations, creating downstream scientific disparities even before any clinical deployment occurs.

## 2. Atkinson Equity Index, Gini Coefficient, and Polygenic Portability Decay

To compare aggregate efficiency against inequality formally, **Atkinson's Equally Distributed Equivalent ($U_{\text{EDE}}$)** assigns inequality-aversion parameter $\eta \ge 0$ across $K$ population subgroups with shares $w_i$ ($\sum w_i = 1$) and subgroup expected utilities $u_i > 0$:

$$U_{\text{EDE}}(\eta) = \begin{cases}
\displaystyle \sum_{i=1}^{K} w_i\,u_i, & \eta = 0 \text{ (pure utilitarian)}, \\[6pt]
\displaystyle \prod_{i=1}^{K} u_i^{w_i}, & \eta = 1 \text{ (Nash / geometric social welfare)}, \\[6pt]
\displaystyle \left(\sum_{i=1}^{K} w_i\,u_i^{1-\eta}\right)^{1/(1-\eta)}, & \eta \neq 1.
\end{cases}$$

When $\eta = 2$ and two subgroups share equal weight $w_1 = w_2 = 0.50$, $U_{\text{EDE}}(2)$ simplifies to the **harmonic mean**:

$$U_{\text{EDE}}(2) = \frac{2\,u_1\,u_2}{u_1 + u_2}.$$

As $\eta \to \infty$, $U_{\text{EDE}}(\eta) \to \min_i u_i$ (Rawlsian maximin). Atkinson's inequality index $A(\eta) = 1 - U_{\text{EDE}}(\eta) / \bar{U}$ measures the fraction of aggregate utility sacrificed to inequality.

For pairwise inequality across $n$ groups or individuals with non-negative outcomes $x_1, \dots, x_n$, the **Gini coefficient** is:

$$G = \frac{\sum_{i=1}^{n}\sum_{j=1}^{n} |x_i - x_j|}{2\,n^2\,\bar{x}}.$$

Separately, **polygenic score portability** under genetic divergence $F_{\text{ST}}$ or normalized genetic distance $d_g$ models variance-explained decay relative to the training reference cohort ($R^2_0$) as:

$$R^2(d_g) = R^2_0\,e^{-k_p\,d_g},$$

quantifying why expanding biobank diversity directly increases scientific generalizability rather than serving merely as a symbolic gesture.

## 3. Worked Example: Utilitarian vs. Atkinson Equity Allocation

Suppose a synthetic genomics consortium compares two research-infrastructure allocations across two equal-size populations ($w_1 = w_2 = 0.50$):

- **Allocation $X$ (concentrated):** $u_1 = 0.90$, $u_2 = 0.30$.
- **Allocation $Y$ (balanced):** $u_1 = 0.72$, $u_2 = 0.60$.

1. **Utilitarian mean ($\eta = 0$):**
   $$\bar{U}(X) = \frac{0.90 + 0.30}{2} = 0.600, \qquad \bar{U}(Y) = \frac{0.72 + 0.60}{2} = 0.660.$$
   Consider a third candidate Allocation $Z$ with $u_1 = 0.96, u_2 = 0.36$, which shares the exact same utilitarian mean $\bar{U}(Z) = 0.660$ as $Y$.
2. **Atkinson EDE ($\eta = 2$, harmonic mean) comparing $Z$ vs. $Y$:**
   $$U_{\text{EDE}}(Z) = \frac{2(0.96)(0.36)}{0.96 + 0.36} = \frac{0.6912}{1.32} = 0.5236,$$
   $$U_{\text{EDE}}(Y) = \frac{2(0.72)(0.60)}{0.72 + 0.60} = \frac{0.8640}{1.32} = 0.6545.$$
   Although $Z$ and $Y$ share identical utilitarian mean $0.660$, $Z$ loses $A(2) = 1 - 0.5236 / 0.660 = 20.66\%$ of welfare to inequality whereas $Y$ loses only $0.83\%$.
3. **Polygenic portability check:** If $R^2_0 = 0.160$ and decay constant $k_p = 2.50$ at genetic distance $d_g = 0.30$, target-cohort variance explained drops to $R^2 = 0.160\,e^{-0.75} = 0.07558$ ($52.8\%$ loss).

## 4. Model Assumptions and Scope Boundaries

Atkinson welfare assumes interpersonally comparable positive cardinal utility scales $u_i > 0$ and selects $\eta$ normatively rather than empirically. Exponential $R^2$ decay approximates empirical linkage-disequilibrium and allele-frequency divergence trends without modeling trait-specific causal architecture. All values are synthetic educational illustrations; healthcare pricing, insurance reimbursement, commercialization, and clinical triage allocation rules are excluded from this course.
