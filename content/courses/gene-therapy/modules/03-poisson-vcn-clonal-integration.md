# Poisson Vector Copy Number (VCN) Statistics, Clonal Integration, and Copy-Number Dispersion

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Poisson Integration Tail Bounds and Target-Window Trade-Offs

For integrating gene-delivery vectors such as lentiviral or transposon platforms, bulk population vector copy number ($\text{VCN}$) equals the unconditional mean copy number $\lambda = \mathbb{E}[K]$ averaged across all cells (both transduced and untransduced). Raising $\lambda$ increases the transduced fraction $F_{\text{trans}} = 1 - e^{-\lambda}$, but simultaneously inflates the upper tail of cells carrying multiple genomic integrations ($k \ge 2$ or $k \ge k_{\max}$). Under homogeneous Poisson integration:

$$P(K = k) = \frac{e^{-\lambda}\,\lambda^k}{k!}, \qquad P(K = 1) = \lambda\,e^{-\lambda}, \qquad P(K \ge 2) = 1 - e^{-\lambda}(1 + \lambda).$$

Crucially, the single-copy fraction $P(K = 1)$ attains a strict mathematical ceiling of $e^{-1} \approx 0.3679$ ($36.79\%$) at $\lambda = 1.0$. Pushing $\lambda$ past unity decreases the single-copy class monotonically while rapidly transferring cells into high-copy multi-integration classes. If a quantitative vector-design specification simultaneously requires coverage $F_{\text{trans}} \ge F_{\min}$ and conditional copy-number control $\text{VCN}_{\text{pos}} = \lambda/(1 - e^{-\lambda}) \le C_{\max}$, then admissible $\lambda$ is confined inside a two-sided feasibility window $[\lambda_{\min}, \lambda_{\max}]$, where $\lambda_{\min} = -\ln(1 - F_{\min})$ and $\lambda_{\max}$ solves $\lambda_{\max}/(1 - e^{-\lambda_{\max}}) = C_{\max}$.

## 2. Overdispersed Copy-Number Distributions: Negative Binomial Model

Real cell populations exhibit heterogeneous receptor density, cell-cycle state, and vector clustering, violating $\text{Var}(K) = \mathbb{E}[K] = \lambda$. Mixing Poisson uptake over Gamma-distributed single-cell susceptibility (mean $\lambda$, shape $r > 0$, dispersion $\phi = 1/r$) yields a Negative Binomial copy count with inflated variance and elevated zero class:

$$\text{Var}(K) = \lambda + \frac{\lambda^2}{r}, \qquad P_{\text{NB}}(K = 0) = \left(1 + \frac{\lambda}{r}\right)^{-r}.$$

Because $(1 + \lambda/r)^{-r} > e^{-\lambda}$ for all finite $r > 0$, overdispersion simultaneously lowers transduced coverage $F_{\text{trans}} = 1 - P_{\text{NB}}(0)$ and inflates conditional copy load $\text{VCN}_{\text{pos}} = \lambda / (1 - P_{\text{NB}}(0))$ at fixed bulk VCN $\lambda$, collapsing back to Poisson only as $r \to \infty$.

## 3. Clonal Integration Diversity and Shannon Entropy

When each integrating vector genome incorporates at a distinct genomic locus or carries a unique sequence barcode, clonal tracking enumerates $M$ distinct clones with relative abundance fractions $p_i = n_i / N_{\text{tot}}$ ($\sum_{i=1}^M p_i = 1$). Clonal evenness is summarized by Shannon entropy $H$ and effective clone number (Hill number of order $1$) $D_1$:

$$H = -\sum_{i=1}^{M} p_i \ln(p_i), \qquad D_1 = e^H.$$

Uniform clonal representation ($p_i = 1/M$) achieves the upper bound $H_{\max} = \ln(M)$ and $D_1 = M$. Clonal dominance—where one or a few integration clones expand disproportionately ($p_1 \gg 1/M$)—collapses $D_1 \ll M$ even though total detected clone richness $M$ remains unchanged.

## 4. First-Principles Derivation: Poisson Limit, High-Copy Pareto Trade-Off, and Gamma–Poisson Overdispersion

### 4.1 Binomial-to-Poisson Limit and Generating-Function Moments

Model a target cell exposed to $N$ independent input vector particles, each carrying tiny probability $p = \lambda / N$ of completing productive integration. The exact count of integrated copies $K$ follows $\text{Binomial}(N, \lambda/N)$:

$$P(K = k) = \frac{N!}{k!(N - k)!}\left(\frac{\lambda}{N}\right)^k \left(1 - \frac{\lambda}{N}\right)^{N-k} = \frac{\lambda^k}{k!}\left[\prod_{j=0}^{k-1}\left(1 - \frac{j}{N}\right)\right]\left(1 - \frac{\lambda}{N}\right)^{-k}\left(1 - \frac{\lambda}{N}\right)^N.$$

Taking the large-MOI, low-efficiency limit $N \to \infty$ with $N p = \lambda$ held fixed, the finite bracketed product and $(1 - \lambda/N)^{-k}$ each converge to $1$, while $(1 - \lambda/N)^N \to e^{-\lambda}$, proving $P(K = k) = e^{-\lambda}\lambda^k / k!$.

Its probability generating function (PGF) sums in closed form:

$$G_K(s) = \mathbb{E}[s^K] = \sum_{k=0}^\infty e^{-\lambda}\frac{(\lambda s)^k}{k!} = \exp\!\left[\lambda(s - 1)\right].$$

Differentiating at $s = 1$ proves the exact mean and variance:

$$\mathbb{E}[K] = G_K'(1) = \lambda, \qquad \mathbb{E}[K(K - 1)] = G_K''(1) = \lambda^2 \implies \text{Var}(K) = \lambda^2 + \lambda - \lambda^2 = \lambda.$$

Differentiating the single-copy fraction $P(K = 1) = \lambda e^{-\lambda}$ yields $\frac{dP(1)}{d\lambda} = (1 - \lambda)e^{-\lambda} = 0 \implies \lambda^* = 1$ with second derivative $-e^{-1} < 0$, confirming the global single-copy maximum $P(1)_{\max} = e^{-1} \approx 36.79\%$.

### 4.2 High-Copy Tail $P(K \ge k_{\max})$ and Safety-vs.-Efficacy Pareto Slope

In integrating-vector risk modeling, cells harboring $k \ge k_{\max}$ copies represent the high-copy tail where excessive insertional load or overexpression toxicity concentrates. Under Poisson statistics, the exact tail probability is the complementary cumulative sum:

$$P(K \ge k_{\max}) = 1 - e^{-\lambda}\sum_{j=0}^{k_{\max}-1}\frac{\lambda^j}{j!}.$$

Differentiating $P(K \ge k_{\max})$ with respect to $\lambda$ produces a telescoping sum in which all intermediate terms cancel cleanly:

$$\frac{d P(K \ge k_{\max})}{d\lambda} = e^{-\lambda}\sum_{j=0}^{k_{\max}-1}\frac{\lambda^j}{j!} - e^{-\lambda}\sum_{j=1}^{k_{\max}-1}\frac{\lambda^{j-1}}{(j-1)!} = e^{-\lambda}\,\frac{\lambda^{k_{\max}-1}}{(k_{\max} - 1)!}.$$

Meanwhile, transduced coverage evolves as $\frac{d F_{\text{trans}}}{d\lambda} = e^{-\lambda}$. Taking the ratio yields the exact **Pareto frontier trade-off slope** linking incremental high-copy tail risk to incremental transduced coverage:

$$\frac{d P(K \ge k_{\max})}{d F_{\text{trans}}} = \frac{d P(K \ge k_{\max})/d\lambda}{d F_{\text{trans}}/d\lambda} = \frac{\lambda^{k_{\max} - 1}}{(k_{\max} - 1)!}.$$

Notice the striking implication: the $e^{-\lambda}$ factors cancel identically, leaving a $(k_{\max}-1)$-power law! For $k_{\max} = 4$, moving from $\lambda = 0.5$ to $\lambda = 2.0$ worsens the tail-to-coverage slope $64$-fold ($0.021$ to $1.33$). For large $k_{\max} > \lambda$, optimizing the Markov/Chernoff bound on $M_K(t) = \exp[\lambda(e^t - 1)]$ at $e^t = k_{\max}/\lambda$ gives:

$$P(K \ge k_{\max}) \le e^{-\lambda}\left(\frac{e\,\lambda}{k_{\max}}\right)^{k_{\max}}.$$

### 4.3 Gamma–Poisson Mixture Derivation of Negative Binomial Overdispersion

Let cell-to-cell effective susceptibility $\Lambda$ follow a Gamma density with mean $\lambda$ and shape $r > 0$ (rate $\beta = r/\lambda$):

$$f(\Lambda) = \frac{(r/\lambda)^r}{\Gamma(r)}\,\Lambda^{r-1}\exp\!\left(-\frac{r}{\lambda}\Lambda\right), \qquad \Lambda > 0.$$

Marginalizing the conditional Poisson distribution $P(K = k \mid \Lambda) = e^{-\Lambda}\Lambda^k / k!$ over $f(\Lambda)$ gives the exact Negative Binomial probability mass function:

$$P_{\text{NB}}(K = k) = \int_0^\infty \frac{e^{-\Lambda}\Lambda^k}{k!}\,\frac{(r/\lambda)^r}{\Gamma(r)}\,\Lambda^{r-1} e^{-(r/\lambda)\Lambda}\,d\Lambda = \frac{(r/\lambda)^r}{k!\,\Gamma(r)}\int_0^\infty \Lambda^{k+r-1} e^{-(1 + r/\lambda)\Lambda}\,d\Lambda.$$

Evaluating the Gamma integral $\int_0^\infty \Lambda^{k+r-1} e^{-\alpha\Lambda}\,d\Lambda = \Gamma(k + r)\,\alpha^{-(k+r)}$ with $\alpha = (r + \lambda)/\lambda$ produces:

$$P_{\text{NB}}(K = k) = \frac{\Gamma(k + r)}{k!\,\Gamma(r)}\left(\frac{r}{r + \lambda}\right)^r\left(\frac{\lambda}{r + \lambda}\right)^k.$$

Setting $k = 0$ directly proves $P_{\text{NB}}(0) = \left(1 + \frac{\lambda}{r}\right)^{-r}$. Applying the law of total variance confirms the exact overdispersed variance:

$$\text{Var}(K) = \mathbb{E}[\text{Var}(K \mid \Lambda)] + \text{Var}(\mathbb{E}[K \mid \Lambda]) = \mathbb{E}[\Lambda] + \text{Var}(\Lambda) = \lambda + \frac{\lambda^2}{r},$$

with Fano factor $\text{Var}(K)/\mathbb{E}[K] = 1 + \lambda/r > 1$. Moreover, because $g(\Lambda) = e^{-\Lambda}$ is strictly convex ($g''(\Lambda) = e^{-\Lambda} > 0$), **Jensen's inequality** proves without even assuming a Gamma prior that *any* non-degenerate cell-to-cell susceptibility distribution with mean $\lambda$ strictly inflates the untransduced fraction:

$$P_{\text{het}}(K = 0) = \mathbb{E}\!\left[e^{-\Lambda}\right] > e^{-\mathbb{E}[\Lambda]} = e^{-\lambda}.$$

Consequently, heterogeneity always lowers $F_{\text{trans}}$ and increases $\text{VCN}_{\text{pos}}$ at fixed bulk VCN $\lambda$.

## 5. Worked Example: Poisson vs. Overdispersed Integration and High-Copy Tail Analysis

Compare a homogeneous Poisson population and an overdispersed Negative Binomial population ($r = 2.0$), both having identical bulk mean $\lambda = 1.20$ copies/cell, and evaluate the high-copy tail at $\lambda = 1.80$:

1. **Poisson model at $\lambda = 1.20$ ($r \to \infty$):**
   - Untransduced fraction: $P(0) = e^{-1.20} = 0.30119$, giving $F_{\text{trans}} = 69.88\%$.
   - Single-copy fraction: $P(1) = 1.20\,e^{-1.20} = 0.36143$ ($36.14\%$).
   - Conditional VCN: $\text{VCN}_{\text{pos}} = 1.20 / 0.69881 = 1.7172$, variance $\text{Var}(K) = 1.20$.
2. **Negative Binomial model at $\lambda = 1.20$, $r = 2.0$:**
   - Untransduced fraction: $P_{\text{NB}}(0) = (1 + 1.20/2.0)^{-2} = 1.60^{-2} = 0.39063$, dropping $F_{\text{trans}}$ to $60.94\%$ (a $-8.94$ percentage-point coverage loss).
   - Conditional VCN rises to $\text{VCN}_{\text{pos}} = 1.20 / 0.60937 = 1.9692$, and variance jumps $60\%$ to $\text{Var}(K) = 1.20 + 1.44/2.0 = 1.92$.
3. **High-copy tail and Pareto slope at $\lambda = 1.80$ ($k_{\max} = 4$):**
   - Exact $P(K \ge 4) = 1 - e^{-1.80}\left(1 + 1.80 + \frac{1.80^2}{2} + \frac{1.80^3}{6}\right) = 1 - 0.16530 \times 5.392 = 0.10871$ ($10.87\%$).
   - Local Pareto trade-off slope: $dP(K \ge 4)/dF_{\text{trans}} = 1.80^3 / 6 = 0.972$—meaning near $\lambda = 1.80$, capturing one extra percentage point of transduced cells shifts nearly a full percentage point of the population into the $K \ge 4$ tail.

## 6. Quantitative Scaling & Regime Comparison Table

| Copy-Number Regime | Controlling Parameter | Governing Relation | Population Distribution Consequence |
| --- | --- | --- | --- |
| Dilute single-copy limit | $\lambda \ll 1$, Poisson | $F_{\text{trans}} \approx \lambda$, $\text{VCN}_{\text{pos}} \approx 1 + \lambda/2$ | Minimal multi-copy tail ($P(K \ge 2) \approx \lambda^2/2$), but low transduced coverage |
| Peak single-copy point | $\lambda = 1.0$, Poisson | $P(K = 1) = e^{-1} = 36.79\%$ | Maximum achievable single-copy fraction; $F_{\text{trans}} = 63.21\%$, $P(K \ge 2) = 26.42\%$ |
| Bounded Poisson window | $F_{\text{trans}} \ge 0.60$, $\text{VCN}_{\text{pos}} \le 2.00$ | $\lambda \in [0.9163,\,1.5936]$ | Narrow operating corridor balancing efficacy coverage against multi-copy load |
| High-MOI saturation | $\lambda \ge 2.0$, Poisson | $dP(K \ge k_{\max})/dF_{\text{trans}} = \lambda^{k_{\max}-1}/(k_{\max}-1)!$ | Steeply rising high-copy tail per unit coverage gained |
| Overdispersed culture | Finite $r > 0$ ($\phi = 1/r$) | $P_{\text{NB}}(0) = (1+\lambda/r)^{-r} > e^{-\lambda}$ | Simultaneous coverage loss and $\text{VCN}_{\text{pos}}$ inflation at fixed bulk VCN |
| Clonal dominance | $p_1 \gg 1/M$ | $D_1 = \exp(-\sum p_i \ln p_i) \ll M$ | Effective clonal diversity collapses even when nominal richness $M$ looks high |

## 7. Model Breakdown & Experimental Confounders

Poisson and Gamma–Poisson integration statistics break down under four experimental confounders:

1. **Non-random chromatin integration bias:** Lentiviral integrase complexes tether preferentially to active transcription units (LEDGF/p75) whereas gamma-retroviruses favor active promoters and enhancers; while copy *counts* per cell may still resemble Negative Binomial distributions, per-locus genomic risk is strongly non-uniform across chromosomes.
2. **Post-transduction proliferation and selection:** Differential growth rates or copy-number-dependent cytotoxicity reshape clonal fractions $p_i(t)$ and bulk VCN over culture passages, coupling copy number to survival and driving $D_1$ down over time.
3. **PCR amplification bias in barcode/integration sequencing:** Unequal amplicon capture or uncollapsed PCR duplicates distort measured $p_i$, artificially inflating dominant clones and depressing empirical Shannon entropy $H$ unless UMI collapsing or sonic-shear fragment lengths are used.
4. **Strict non-operational scope boundaries:** All copy-number tails, feasibility windows, and clonal entropy metrics are synthetic mathematical teaching exercises; clinical insertional-mutagenesis evaluation, patient clonality surveillance, vector-shedding tracking, and human dosing guidelines are strictly excluded.
