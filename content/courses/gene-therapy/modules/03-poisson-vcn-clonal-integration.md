# Poisson Vector Copy Number (VCN) Statistics, Clonal Integration, and Copy-Number Dispersion

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Poisson Integration Tail Bounds and Target-Window Trade-Offs

For integrating vectors such as lentiviral or transposon platforms, bulk population vector copy number (VCN) equals the unconditional mean $\lambda = \mathbb{E}[K]$ across all cells (transduced and untransduced combined). While higher $\lambda$ raises the transduced fraction $F_{\text{trans}} = 1 - e^{-\lambda}$, it simultaneously inflates the upper tail of cells carrying multiple integrations ($k \ge 2$ or $k > k_{\max}$). Under pure Poisson integration:

$$P(K \ge 2) = 1 - e^{-\lambda}(1 + \lambda), \qquad P(K = 1) = \lambda e^{-\lambda}.$$

Notice that the single-copy fraction $P(K = 1)$ reaches a strict mathematical maximum of $e^{-1} \approx 0.3679$ ($36.79\%$) at $\lambda = 1.0$. Pushing $\lambda$ beyond $1.0$ monotonically decreases the single-copy fraction while increasing multi-copy cells. If an analytical design criterion requires both $F_{\text{trans}} \ge F_{\min}$ and conditional mean copy number $\text{VCN}_{\text{pos}} = \lambda/(1 - e^{-\lambda}) \le C_{\max}$, then $\lambda$ is trapped inside a bounded feasibility interval $[\lambda_{\min}, \lambda_{\max}]$ where $\lambda_{\min} = -\ln(1 - F_{\min})$ and $\lambda_{\max}$ solves $\lambda_{\max}/(1 - e^{-\lambda_{\max}}) = C_{\max}$.

## 2. Overdispersed Copy-Number Distributions: Negative Binomial Model

Real cell populations frequently exhibit heterogeneous receptor density, cell-cycle status, or vector aggregation, violating the Poisson equality $\text{Var}(K) = \mathbb{E}[K] = \lambda$. When individual cell susceptibility follows a Gamma distribution with shape parameter $r > 0$ (dispersion $\phi = 1/r$), the marginal copy-number count $K$ follows a Negative Binomial distribution with mean $\lambda$ and inflated variance:

$$\text{Var}(K) = \lambda + \frac{\lambda^2}{r}, \qquad P_{\text{NB}}(K = 0) = \left(1 + \frac{\lambda}{r}\right)^{-r}.$$

Because $(1 + \lambda/r)^{-r} > e^{-\lambda}$ for all finite $r > 0$ and $\lambda > 0$, overdispersion produces **two simultaneous penalties** at the same bulk VCN $\lambda$:
1. A larger fraction of cells remains untransduced ($P_{\text{NB}}(0) > e^{-\lambda}$), lowering $F_{\text{trans}}$.
2. A heavier upper tail concentrates high copy numbers into a subset of hyper-susceptible cells, raising $\text{VCN}_{\text{pos}} = \lambda / (1 - P_{\text{NB}}(0))$.

In the limit $r \to \infty$, $(1 + \lambda/r)^{-r} \to e^{-\lambda}$ and the Negative Binomial collapses back to the Poisson distribution.

## 3. Clonal Integration Diversity and Shannon Entropy

Suppose each integrating vector carries a unique random barcode so clonal tracking measures $M$ distinct integration clones with relative abundance fractions $p_i = n_i / N_{\text{tot}}$ ($\sum_{i=1}^M p_i = 1$). Clonal evenness is quantified by Shannon entropy $H$ and effective clone count (Hill number of order 1) $D_1$:

$$H = -\sum_{i=1}^{M} p_i \ln(p_i), \qquad D_1 = e^{H}.$$

Uniform clonal representation ($p_i = 1/M$) achieves the upper bound $H_{\max} = \ln(M)$ and $D_1 = M$. Clonal dominance—where a single clone expands to $p_1 \gg 1/M$—collapses $D_1 \ll M$ even when $M$ remains non-zero.

## 4. Worked Example: Poisson vs. Overdispersed Integration at Bulk VCN = 1.20

Compare a homogeneous Poisson population and an overdispersed Negative Binomial population ($r = 2.0$), both having bulk mean $\lambda = 1.20$ copies/cell:

1. **Poisson model ($r \to \infty$):**
   - Untransduced fraction: $P(0) = e^{-1.20} = 0.30119$, so $F_{\text{trans}} = 69.88\%$.
   - Single-copy fraction: $P(1) = 1.20\,e^{-1.20} = 0.36143$ ($36.14\%$).
   - Conditional VCN among transduced cells: $\text{VCN}_{\text{pos}} = 1.20 / 0.69881 = 1.7172$.
   - Variance: $\text{Var}(K) = 1.20$.
2. **Negative Binomial model ($r = 2.0$):**
   - Untransduced fraction: $P_{\text{NB}}(0) = (1 + 1.20/2.0)^{-2} = 1.60^{-2} = 0.39063$, so $F_{\text{trans}}$ drops to $60.94\%$.
   - Conditional VCN among transduced cells rises to $\text{VCN}_{\text{pos}} = 1.20 / 0.60937 = 1.9692$.
   - Variance: $\text{Var}(K) = 1.20 + 1.44/2.0 = 1.92$.

Although both populations measure identical bulk VCN ($\lambda = 1.20$ by ddPCR), the overdispersed population has nearly $9$ percentage points fewer transduced cells and substantially higher copy loading per transduced cell.

## 5. Model Assumptions and Scope Boundaries

Both Poisson and Negative Binomial models treat vector integrations as neutral count events without modeling locus-specific insertion bias, chromatin accessibility, or proliferation selection over time. Shannon diversity assumes equal barcode capture efficiency without PCR amplification bias. All models are purely analytical teaching exercises; clinical insertional-mutagenesis evaluation, patient vector-shedding tracking, and clinical dosing decisions are strictly excluded.
