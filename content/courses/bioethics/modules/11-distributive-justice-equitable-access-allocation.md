# Distributive Justice, Scarce Resource Allocation, and Equitable Access Models

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no commercial pricing policy, reimbursement legal claims, hospital triage mandates, or clinical dosing rules.

## 1. Competing Principles of Distributive Justice in Research and Access

The Belmont principle of **Justice** asks who bears research risks and who can plausibly benefit from resulting scientific knowledge. Three classical analytical frameworks yield sharply different allocation priorities under scarcity:

1. **Utilitarian / Aggregate Welfare Maximization:** Allocates scarce resources to maximize total expected health-adjusted outcomes (e.g., abstract DALYs averted or QALYs gained in synthetic modeling), treating one unit of gain identically regardless of who receives it.
2. **Rawlsian Maximin / Prioritarianism:** Evaluates allocations by how well they raise the **worst-off** subgroup (maximin) or applies strictly concave weights that give higher marginal ethical value to gains among disadvantaged or under-represented groups.
3. **Representational / Epistemic Equity:** Recognizes that genomic reference panels and polygenic risk models trained predominantly on one ancestry group lose predictive accuracy in under-sampled populations, creating downstream scientific disparities even before any clinical deployment occurs.

## 2. First-Principles Formal Derivation: Atkinson Social Welfare Limits, Prioritarian Weights, and Efficiency Frontiers

### 2.1 Isoelastic Social Welfare, Atkinson Limits ($\eta \to 0, 1, \infty$), and Marginal Equity Weights

To formalize the continuous spectrum between pure utilitarianism and Rawlsian maximin, define an **isoelastic (constant relative inequality aversion) social welfare function** across $K$ population subgroups with demographic shares $w_i > 0$ ($\sum_{i=1}^K w_i = 1$) and positive subgroup expected utilities $u_i > 0$:

$$W_\eta(\mathbf{u}) = \sum_{i=1}^{K} w_i\,\frac{u_i^{1-\eta}}{1 - \eta} \qquad (\eta \ge 0,\; \eta \neq 1).$$

**Atkinson's Equally Distributed Equivalent ($U_{\text{EDE}}$)** is the uniform utility level that, if granted identically to every subgroup, achieves the exact same social welfare as the unequal distribution $\mathbf{u}$:

$$\frac{\left[U_{\text{EDE}}(\eta)\right]^{1-\eta}}{1 - \eta} = \sum_{i=1}^{K} w_i\,\frac{u_i^{1-\eta}}{1 - \eta} \quad \Longrightarrow \quad U_{\text{EDE}}(\eta) = \left(\sum_{i=1}^{K} w_i\,u_i^{1-\eta}\right)^{\frac{1}{1-\eta}}.$$

Three limiting regimes anchor the entire distributive-justice spectrum mathematically:

1. **Utilitarian limit ($\eta = 0$):** Substituting $\eta = 0$ directly recovers the arithmetic mean $\bar{U} = \sum_{i=1}^K w_i\,u_i$, completely blind to dispersion.
2. **Nash / geometric welfare limit ($\eta \to 1$):** Taking logarithms gives $\ln U_{\text{EDE}}(\eta) = \frac{\ln\!\left(\sum_{i=1}^K w_i\,u_i^{1-\eta}\right)}{1 - \eta}$, which approaches $0 / 0$ as $\eta \to 1$. Differentiating numerator and denominator with respect to $\eta$ (L'Hôpital's rule) yields:
   $$\lim_{\eta \to 1} \ln U_{\text{EDE}}(\eta) = \lim_{\eta \to 1} \frac{-\sum_{i=1}^K w_i\,u_i^{1-\eta}\ln u_i}{-\sum_{i=1}^K w_i\,u_i^{1-\eta}} = \sum_{i=1}^{K} w_i\ln u_i \quad \Longrightarrow \quad U_{\text{EDE}}(1) = \prod_{i=1}^{K} u_i^{w_i}.$$
   For two equal-weight groups ($w_1 = w_2 = 0.50$), $U_{\text{EDE}}(1) = \sqrt{u_1\,u_2}$ (geometric mean), whereas $\eta = 2$ gives the **harmonic mean**:
   $$U_{\text{EDE}}(2) = \left(\frac{1}{2 u_1} + \frac{1}{2 u_2}\right)^{-1} = \frac{2\,u_1\,u_2}{u_1 + u_2}.$$
3. **Rawlsian maximin limit ($\eta \to \infty$):** Factoring out $u_{\min} = \min_i u_i$ from the sum gives:
   $$U_{\text{EDE}}(\eta) = u_{\min}\left(\sum_{i=1}^{K} w_i\left(\frac{u_{\min}}{u_i}\right)^{\eta - 1}\right)^{-\frac{1}{\eta - 1}}.$$
   Every term with $u_i > u_{\min}$ vanishes exponentially as $\eta \to \infty$, while $w_{\min}^{-1/(\eta - 1)} \to 1$, proving $\lim_{\eta \to \infty} U_{\text{EDE}}(\eta) = \min_i u_i$!

Atkinson's **inequality index** $A(\eta) = 1 - U_{\text{EDE}}(\eta) / \bar{U} \in [0, 1)$ measures the fraction of aggregate utility effectively lost to inequality. Differentiating $W_\eta(\mathbf{u})$ with respect to $u_i$ gives the **prioritarian marginal equity weight** ratio between two equal-share subgroups ($w_1 = w_2$):

$$\frac{\partial W_\eta / \partial u_2}{\partial W_\eta / \partial u_1} = \left(\frac{u_1}{u_2}\right)^{\eta}.$$

This clean power law interprets $\eta$ normatively: if advantaged subgroup 1 currently enjoys twice the baseline utility of disadvantaged subgroup 2 ($u_1 / u_2 = 2$), choosing $\eta = 1$ values a marginal unit of gain for subgroup 2 at $2\times$ that of subgroup 1, while choosing $\eta = 2$ values it at $2^2 = 4\times$.

For pairwise dispersion across $n$ equal-weight groups or individuals with outcomes $x_1, \dots, x_n$, the **Gini coefficient** provides a complementary rank-based measure:

$$G = \frac{\sum_{i=1}^{n}\sum_{j=1}^{n} |x_i - x_j|}{2\,n^2\,\bar{x}}.$$

For $n = 2$ equal-size groups ($x_1 = u_1, x_2 = u_2$, $\bar{x} = (u_1 + u_2)/2$), there are two non-zero pairwise differences ($|u_1 - u_2|$ and $|u_2 - u_1|$), simplifying cleanly to $G = \frac{|u_1 - u_2|}{2\,(u_1 + u_2)} \in [0, 0.50]$.

### 2.2 Cost-Effectiveness Pareto Frontiers (ICER) and Polygenic Portability Diversity Gain

In abstract research-infrastructure planning (strictly separated from commercial drug pricing or insurance reimbursement), comparing competing funding portfolios with normalized resource cost $C_k$ and aggregate synthetic effectiveness $E_k$ (such as abstract averted disease-burden units) uses the **Incremental Cost-Effectiveness Ratio (ICER)** along the **Pareto efficiency frontier**:

$$\text{ICER}_{B, A} = \frac{C_B - C_A}{E_B - E_A} \qquad (E_B > E_A).$$

Two pruning rules identify dominated allocations:
- **Strict dominance:** Portfolio $D$ is eliminated if another option achieves $E \ge E_D$ at lower cost $C \le C_D$ (with at least one strict inequality).
- **Extended dominance:** Portfolio $M$ is eliminated if a convex combination of lower-cost $A$ and higher-effectiveness $B$ achieves greater effectiveness at the same cost, equivalently whenever $\text{ICER}_{M, A} > \text{ICER}_{B, M}$.

Because standard ICER treats all effectiveness units identically ($\eta = 0$), **equity-weighted allocation** replaces raw $\Delta E$ with Atkinson-weighted effectiveness $\Delta E_{\text{eq}} = \sum_i w_i (u_{\text{ref}} / u_i)^\eta \Delta u_i$, shifting optimal research budgets toward underserved populations.

Separately, **polygenic score portability** under genetic divergence $F_{\text{ST}}$ or normalized genetic distance $d_g$ models variance-explained decay relative to the training reference cohort ($R^2_0$) as:

$$R^2(d_g) = R^2_0\,e^{-k_p\,d_g}.$$

Across a two-ancestry research population with reference share $w_1$ and underrepresented share $w_2 = 1 - w_1$ at genetic distance $d_g$, population-weighted average predictive accuracy is $\bar{R}^2 = R_0^2\left(w_1 + w_2\,e^{-k_p d_g}\right)$, while the Atkinson harmonic equity index ($w_1 = w_2 = 0.50$) is $R^2_{\text{EDE}}(2) = R_0^2\,\frac{2\,e^{-k_p d_g}}{1 + e^{-k_p d_g}}$—proving quantitatively that expanding ancestry diversity in genomic biobanks boosts both epistemic generalizability and distributive justice simultaneously!

## 3. Quantitative Scaling and Regime Comparison

The table evaluates two equal-mean allocations—concentrated $Z = [0.96, 0.36]$ versus balanced $Y = [0.72, 0.60]$ (both $\bar{U} = 0.660$, $w_1 = w_2 = 0.50$, Gini $G(Z) = 0.227$ vs. $G(Y) = 0.045$)—across five inequality-aversion regimes:

| Normative Regime ($\eta$) | $U_{\text{EDE}}(Z)$ for $[0.96, 0.36]$ | Inequality Loss $A(\eta)$ for $Z$ | $U_{\text{EDE}}(Y)$ for $[0.72, 0.60]$ | Marginal Weight $(u_1/u_2)^\eta$ at $2:1$ Gap | Governance Allocation Preference |
| --- | ---: | ---: | ---: | ---: | --- |
| Pure utilitarian ($\eta = 0$) | $0.6600$ | $0.00\%$ | $0.6600$ | $1.00\times$ | Indifferent between $Z$ and $Y$ |
| Moderate prioritarian ($\eta = 0.5$) | $0.6239$ | $5.46\%$ | $0.6586$ | $1.41\times$ | Mild preference for balanced $Y$ |
| Nash geometric ($\eta = 1$) | $0.5879$ | $10.93\%$ | $0.6573$ | $2.00\times$ | Clear preference for $Y$ ($+0.069$ EDE) |
| Harmonic prioritarian ($\eta = 2$) | $0.5236$ | $20.66\%$ | $0.6545$ | $4.00\times$ | Strong penalty on concentrated $Z$ |
| Rawlsian maximin ($\eta \to \infty$) | $0.3600$ | $45.45\%$ | $0.6000$ | $\to \infty$ | Evaluates strictly by $\min_i u_i$ ($0.60$ vs. $0.36$) |

Sweeping $\eta$ from $0$ to $\infty$ shows monotonically widening separation between $Y$ and $Z$, breaking pure utilitarian indifference cleanly without sacrificing mean welfare.

## 4. Worked Example: Utilitarian vs. Atkinson Equity and Polygenic Portability

Suppose a synthetic genomics consortium compares research-infrastructure allocations across two equal-size populations ($w_1 = w_2 = 0.50$):

- **Allocation $X$ (concentrated):** $u_1 = 0.90$, $u_2 = 0.30$.
- **Allocation $Y$ (balanced):** $u_1 = 0.72$, $u_2 = 0.60$.
- **Allocation $Z$ (equal-mean concentrated):** $u_1 = 0.96$, $u_2 = 0.36$.

1. **Utilitarian mean ($\eta = 0$):**
   $$\bar{U}(X) = \frac{0.90 + 0.30}{2} = 0.600, \qquad \bar{U}(Y) = \frac{0.72 + 0.60}{2} = 0.660, \qquad \bar{U}(Z) = \frac{0.96 + 0.36}{2} = 0.660.$$
   A pure utilitarian cannot distinguish $Z$ from $Y$.
2. **Atkinson EDE ($\eta = 2$, harmonic mean) and Gini comparing $Z$ vs. $Y$:**
   $$U_{\text{EDE}}(Z) = \frac{2(0.96)(0.36)}{0.96 + 0.36} = \frac{0.6912}{1.32} = 0.52364,$$
   $$U_{\text{EDE}}(Y) = \frac{2(0.72)(0.60)}{0.72 + 0.60} = \frac{0.8640}{1.32} = 0.65455.$$
   Using exact fractions, $Z$ loses $A(2) = 1 - 0.52364 / 0.660 = 20.66\%$ of aggregate welfare to inequality whereas $Y$ loses only $1 - 0.65455 / 0.660 = 0.83\%$. Pairwise Gini coefficients confirm the contrast: $G(Z) = \frac{0.96 - 0.36}{2(1.32)} = 0.2273$ versus $G(Y) = \frac{0.72 - 0.60}{2(1.32)} = 0.0455$ ($5\times$ less unequal).
3. **Polygenic portability check:** If $R^2_0 = 0.160$ and decay constant $k_p = 2.50$ at genetic distance $d_g = 0.30$, target-cohort variance explained drops to $R^2 = 0.160\,e^{-0.75} = 0.07558$ ($52.8\%$ loss), lowering two-group harmonic $R^2_{\text{EDE}}(2)$ to $\frac{2(0.160)(0.07558)}{0.160 + 0.07558} = 0.1027$ ($35.8\%$ below reference accuracy).

## 5. Model Breakdown and Governance Confounders

Scalar equity indices and exponential portability models face five important conceptual and empirical confounders:

- **Interpersonal utility comparability:** Computing $U_{\text{EDE}}(\eta)$ assumes subgroup utilities $u_i > 0$ sit on a common ratio scale with a shared zero point; arbitrary affine shifts ($u_i \mapsto u_i + c$) preserve utilitarian rankings yet alter Atkinson inequality indices $A(\eta)$ and Gini coefficients.
- **Normative selection of $\eta$:** Inequality aversion $\eta$ cannot be measured from biological assays alone; it encodes a value judgment requiring transparent deliberative stakeholder justification and sensitivity sweeps across $\eta \in \{0, 1, 2\}$.
- **Within-group heterogeneity and subgroup boundary ambiguity:** Aggregating diverse individuals into coarse bins $(u_1, u_2)$ conceals substantial inequality inside each subgroup and risks reifying fluid genetic-ancestry continuums into rigid categorical labels.
- **Genetic-environment confounding in portability decay:** Exponential $R^2(d_g) = R_0^2 e^{-k_p d_g}$ compresses allele-frequency divergence, linkage-disequilibrium differences, and non-genetic environmental/socioeconomic differences into one parameter $k_p$, even though social determinants often drive transferability gaps independently of $F_{\text{ST}}$.
- **Benefit-sharing vs. extractive recruitment:** Recruiting underrepresented populations into genomic biobanks solely to boost model portability without reciprocal community governance, data stewardship, or equitable downstream access violates Belmont Justice rather than fulfilling it.

## 6. Scope Boundaries

All utilities, Atkinson indices, Gini coefficients, abstract ICER frontiers, and polygenic portability decays above are synthetic educational illustrations. Healthcare pricing, pharmaceutical commercialization, insurance reimbursement policy, intellectual-property licensing, and clinical triage allocation mandates are strictly excluded from this course.
