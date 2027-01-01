# Stochastic Extinction and Establishment in Early Infection: Branching Processes and the Extinction Fixed Point

**Course:** Immunology (partial version 0.4.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Why Early Infection Is a Branching Process

Deterministic target-cell ODEs describe average pathogen load when infected-cell numbers are large, but a new infection begins with a small integer number of founder particles and infected cells. Each infected cell produces a random number $K$ of productively infected descendants before it dies or is cleared. When target cells are still abundant and immune effectors have not yet expanded, lineages act approximately independently, so the early infected population is a discrete-time or continuous-time **branching process**. The mean number of offspring per infected cell is the within-host reproduction number $R_0 = \mathbb{E}[K]$. A value $R_0 > 1$ guarantees deterministic exponential expansion of the expectation, yet a single founding lineage can still die out by chance during the first few generations. The probability that the entire lineage disappears is the **extinction probability** $q$, and the complementary quantity $1-q$ is the **establishment probability** for one founder.

## 2. Offspring Distribution, Probability Generating Function, and the Extinction Fixed Point

Let $p_k = \Pr(K = k)$ be the offspring distribution, with $k = 0,1,2,\dots$, mean $R_0 = \sum_k k p_k$, and finite variance $\sigma^2 = \operatorname{Var}(K)$. Define the probability generating function (PGF):

$$G(s) = \mathbb{E}\!\left[s^K\right] = \sum_{k=0}^{\infty} p_k s^k, \qquad 0 \le s \le 1.$$

After one generation, the probability that a lineage founded by one cell is extinct is $G(q)$, because each of its $K$ offspring lineages independently goes extinct with probability $q$. Self-consistency therefore requires the **extinction fixed point equation**

$$q = G(q).$$

The value $s = 1$ is always a fixed point of any PGF. For $R_0 > 1$ there is a unique smaller fixed point $q \in [0,1)$, and the biologically relevant extinction probability is this **smallest** fixed point. It can be computed by fixed-point iteration $q_{n+1} = G(q_n)$ starting from $q_0 = 0$; the sequence increases monotonically to $q$. For $R_0 \le 1$, the smallest fixed point collapses to $q = 1$, so establishment is impossible on average (barring an explicit immigration or reservoir source).

The shape of $G$ near $s = 1$ links the fixed point to the offspring mean and variance. Differentiating twice gives $G'(1) = R_0$ and $G''(1) = \mathbb{E}[K(K-1)] = \sigma^2 + R_0^2 - R_0$. Setting $q = 1 - \varepsilon$ and expanding around $s = 1$,

$$G(1-\varepsilon) = 1 - R_0 \varepsilon + \frac{G''(1)}{2}\varepsilon^2 + O(\varepsilon^3).$$

Substituting into $q = G(q)$ and cancelling $1-\varepsilon$ gives, for $R_0 = 1 + s$ with $s > 0$ small, the near-critical establishment approximation

$$1 - q \approx \frac{2s}{\sigma^2}.$$

Thus for equal mean near $R_0 = 1$, greater offspring variance raises the extinction probability and lowers establishment. This is the first concrete reason stochastic and deterministic thresholds diverge.

## 3. Worked Poisson and Geometric Offspring Examples

### 3.1 Poisson offspring distribution

For $K \sim \operatorname{Poisson}(R_0)$, $p_k = e^{-R_0} R_0^k / k!$, and the PGF is

$$G(s) = \exp\!\left[R_0(s-1)\right], \qquad \sigma^2 = R_0.$$

The extinction fixed point solves $q = \exp[R_0(q-1)]$, equivalently $q = \exp[-R_0(1-q)]$. There is no elementary closed form, but fixed-point iteration converges rapidly. For synthetic mean $R_0 = 2.000$, the sequence starts at $q_0 = 0$, gives $q_1 = e^{-2} = 0.1353$, $q_2 = \exp[2(0.1353-1)] = 0.1774$, and converges to $q = 0.2032$. The single-founder establishment probability is therefore $1 - q = 0.7968$, while $20.32\%$ of founding lineages fade out despite $R_0 = 2.000$. For $R_0 = 1.800$ the fixed point is $q = 0.2676$ and establishment is $0.7324$.

### 3.2 Geometric offspring distribution

For a geometric distribution on $\{0,1,2,\dots\}$ with mean $R_0$, $p_k = (1+R_0)^{-1}[R_0/(1+R_0)]^k$, the PGF is

$$G(s) = \frac{1}{1 + R_0(1-s)}, \qquad \sigma^2 = R_0(1+R_0).$$

Solving $q = 1/[1 + R_0(1-q)]$ gives $R_0 q^2 - (1+R_0)q + 1 = 0$, whose roots are $q = 1$ and $q = 1/R_0$. For $R_0 > 1$ the smallest root is exactly

$$q = \frac{1}{R_0}, \qquad P_{\text{est}} = 1 - q = 1 - \frac{1}{R_0}.$$

At synthetic $R_0 = 2.000$, geometric offspring give $q = 0.5000$ and establishment $0.5000$—twice the extinction probability of Poisson offspring with the same mean because $\sigma^2 = 6.000$ versus $\sigma^2 = 2.000$. For $R_0 = 2.400$, $q = 0.4167$ and establishment is $0.5833$; for $R_0 = 3.000$, $q = 0.3333$ and establishment is $0.6667$.

## 4. Establishment Probability, Early Fade-Out, and Deterministic Thresholds

The deterministic criterion $R_0 > 1$ only fixes the sign of the expected net growth rate $\lambda \approx \delta_{\text{eff}}(R_0 - 1)$ in a large well-mixed population. It does not imply that every inoculation succeeds. If a transmission event or lesion seeds a single infected cell with $R_0 = 2.000$, a deterministic ODE predicts monotone growth from $t = 0$, whereas the branching calculation predicts that roughly $20.32\%$ (Poisson) to $50.00\%$ (geometric) of such seeds go extinct before any macroscopic peak appears. This **early fade-out** is demographic stochasticity: integer extinction at low copy number is an absorbing boundary that deterministic mean-field ODEs omit.

Three consequences follow for interpreting early infection. First, the **probability of establishment** from $n_0$ independent founders is $1 - q^{n_0}$, so increasing the inoculum size lowers fade-out risk nonlinearly even when $R_0$ is unchanged. Second, the **time to extinction** conditioning on fade-out is typically short, concentrated in the first few generations, while surviving lineages escape to deterministic growth once copy number is large. Third, any intervention that reduces $R_0$ toward unity (for example, reducing infectivity or adding early effector killing in synthetic models) makes $q$ approach $1$ continuously for Poisson and geometric offspring alike; near $R_0 = 1$, establishment scales linearly with $R_0 - 1$ divided by offspring variance. Consequently, two interventions with identical deterministic $R_0 = 1.500$ can produce different establishment probabilities if they alter offspring variance—for instance, burst-size heterogeneity versus infected-cell lifespan heterogeneity.

## 5. Worked Example: Synthetic Early-Infection Branching System `SynthBranch-16`

Consider a strictly synthetic early-infection branching model `SynthBranch-16` with Poisson offspring mean $R_0 = 2.000$ for a single founder infected cell.

1. **Poisson extinction fixed point:** iterate $q_{n+1} = \exp[2.000(q_n - 1)]$ from $q_0 = 0$. The first iterate is $q_1 = 0.1353$; iteration converges to $q = 0.2032$, so single-founder establishment is $1 - q = 0.7968$ ($79.68\%$).
2. **Geometric comparison:** for a geometric offspring distribution with the same mean $R_0 = 2.000$, $q = 1/R_0 = 0.5000$ and establishment is $0.5000$. The extinction gap is $0.5000 - 0.2032 = 0.2968$, driven by variance $\sigma^2 = 6.000$ versus $2.000$.
3. **Multiple founders:** with $n_0 = 3$ independent founders and Poisson $q = 0.2032$, the probability of at least one established lineage is $1 - (0.2032)^3 = 0.9916$.
4. **Deterministic contrast:** at $R_0 = 2.000$ a deterministic ODE predicts growth rate $\lambda_{\text{QSS}} = \delta_{\text{eff}}(R_0 - 1) > 0$ with no fade-out probability, while the branching model retains a $20.32\%$ Poisson extinction probability and $50.00\%$ geometric extinction probability. All parameters are synthetic teaching values with no patient, diagnostic, treatment, or vaccine-dosing interpretation.

## 6. Quantitative Regime Table

| Early-infection regime | Branching criterion | Extinction probability $q$ | Establishment probability $1-q$ | Interpretation |
| --- | --- | --- | --- | --- |
| Subcritical | $R_0 \le 1$ | $1$ | $0$ | Every lineage goes extinct almost surely |
| Poisson near critical | $R_0 = 1 + s$, small $s$ | $\approx 1 - 2s$ | $\approx 2s$ | Linear rise of establishment with $R_0 - 1$ |
| Poisson | any $R_0 > 1$ | smallest root of $q=e^{R_0(q-1)}$ | $1-q$ | No closed form; iterate or solve numerically |
| Geometric | any $R_0 > 1$ | $1/R_0$ | $1 - 1/R_0$ | Higher variance than Poisson at equal mean |
| High-variance offspring | fixed $R_0 > 1$, larger $\sigma^2$ | larger $q$ | smaller $1-q$ | Variance, not only mean, controls fade-out |
| Multiple founders | $n_0$ independent seeds | $q^{n_0}$ joint | $1 - q^{n_0}$ | Dose-like founder number reduces stochastic extinction |

## 7. Model Breakdown, Experimental Confounders, and Scope Boundaries

Branching models carry explicit idealizations that must not be overread:

1. **Target-cell depletion and immune expansion:** independent lineages assumed in the PGF break down when target cells become limiting or early effectors expand, which couples lineages and drives $R_{\text{eff}}(t)$ downward; deterministic ODEs and branching processes then apply in different phases rather than as a single model.
2. **Time-varying environment and recall:** offspring distributions are not stationary across innate interferon, antibody, or memory responses; an average $R_0$ can mask early high-transmission windows and later suppression.
3. **Offspring distribution misspecification:** assuming Poisson offspring when burst sizes are overdispersed underestimates extinction; geometric or negative-binomial models are more conservative but require empirical variance estimates that synthetic teaching exercises do not supply.
4. **Founder state and spatial structure:** a founder may be a free virion, an infected cell, or a cluster in a tissue niche; well-mixed PGFs ignore local target availability and anatomical compartmentalization.
5. **Non-operational boundaries:** all parameters (`SynthBranch-16`) are synthetic teaching values. This reading provides no patient diagnosis, treatment decisions, vaccine-dosing schedule, clinical trial design, or epidemiological forecast, and it does not claim that any real infection has the numerical parameters used here.
