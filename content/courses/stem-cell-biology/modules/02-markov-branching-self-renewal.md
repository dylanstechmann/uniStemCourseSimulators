# Self-Renewal vs. Differentiation: Markov Branching Processes and Critical Thresholds

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Three Division Modes as a Discrete-Time Markov Branching Process

Every stem-cell division faces a fundamental stoichiometric choice between maintaining the stem-cell pool and exporting differentiated progeny. In the classic **Galton–Watson discrete-generation branching framework** (and its continuous-time Markov counterpart), each dividing stem cell independently executes one of three outcome channels at each generation:

1. **Symmetric self-renewal ($S \to S + S$)** with probability $p$: one stem cell yields two stem daughters (net stem-cell change $\Delta N_S = +1$).
2. **Asymmetric division ($S \to S + D$)** with probability $r$: one stem cell yields one stem daughter and one committed/differentiated daughter ($\Delta N_S = 0$).
3. **Symmetric differentiation or loss ($S \to D + D$)** with probability $q$: one stem cell yields two differentiated daughters (or exits the stem pool, $\Delta N_S = -1$).

Conservation of probability requires $p + r + q = 1$ with $p, r, q \ge 0$. From the perspective of stem-cell number alone, the **probability generating function (PGF)** for the number of stem daughters $Z_1 \in \{0, 1, 2\}$ produced by a single division is:

$$G(s) = \mathbb{E}[s^{Z_1}] = q + r s + p s^2.$$

Differentiating $G(s)$ at $s = 1$ gives the **mean stem-cell offspring per division**, $\mu$:

$$\mu = G'(1) = r + 2p = (1 - p - q) + 2p = 1 + (p - q).$$

And the single-division **variance** in stem-daughter count is:

$$\sigma^2 = G''(1) + G'(1) - [G'(1)]^2 = 2p + \mu - \mu^2 = p + q - (p - q)^2.$$

Notice two immediate structural insights. First, **only $p - q$ governs the expected population trajectory**: after $n$ synchronized generations starting from $N_0$ stem cells, the expected stem-cell count is $\mathbb{E}[N_n] = N_0 \mu^n = N_0 (1 + p - q)^n$. Second, **strictly asymmetric division ($r = 1, p = q = 0$) is a zero-variance deterministic maintainer** ($\mu = 1, \sigma^2 = 0$), whereas **balanced stochastic homeostasis ($p = q > 0$)** also yields $\mu = 1$ on average while injecting variance $\sigma^2 = 2p > 0$ that drives stochastic clonal extinction and neutral drift!

## 2. Critical Thresholds and Clonal Extinction Probability

A single stem cell founding an independent lineage has three distinct dynamical regimes determined by the sign of $\mu - 1 = p - q$:

- **Subcritical ($p < q$, so $\mu < 1$):** Expected stem-cell count decays exponentially as $\mu^n \to 0$, and ultimate extinction is certain ($P_{\text{ext}} = 1$).
- **Critical / Homeostatic ($p = q$, so $\mu = 1$):** Expected clone size stays constant at $1$, yet whenever $p = q > 0$ (i.e., $r < 1$), fluctuations ensure eventual extinction with probability $P_{\text{ext}} = 1$! Specifically, the survival probability to generation $n$ decays algebraically as $P_{\text{surv}}(n) \sim \frac{2}{\sigma^2 n} = \frac{1}{p n}$ for large $n$, while surviving clones expand to mean size $\sim p n$ so that $P_{\text{surv}}(n) \times \mathbb{E}[N_n \mid N_n > 0] = 1$.
- **Supercritical ($p > q$, so $\mu > 1$):** Even when the population grows exponentially on average, an individual clone starting from $N_0 = 1$ stem cell still faces nonzero extinction risk from early symmetric differentiation events.

By the fundamental theorem of branching processes, the ultimate **clonal extinction probability** $\pi_{\text{ext}}$ is the smallest nonnegative root of the fixed-point equation $\pi = G(\pi)$:

$$\pi = q + r\pi + p\pi^2 = q + (1 - p - q)\pi + p\pi^2 \implies p\pi^2 - (p + q)\pi + q = 0.$$

Factoring this quadratic cleanly gives:

$$(p\pi - q)(\pi - 1) = 0.$$

Thus, for any $p > 0$, the exact extinction probability from one founder stem cell is:

$$\pi_{\text{ext}} = \min\!\left(1, \frac{q}{p}\right).$$

If a clone begins with $N_0$ independent founder stem cells acting without resource coupling, all $N_0$ sub-lineages must go extinct independently, giving multi-founder extinction probability $\pi_{\text{ext}}(N_0) = [\min(1, q/p)]^{N_0}$. Notice that asymmetric division probability $r$ **cancels out of the ratio $q/p$**: raising $r$ slows down the physical clock (reducing variance $\sigma^2$ per division), but does not change the ultimate survival probability $\mathbb{P}(\text{survival}) = 1 - q/p$ when $p > q$!

## 3. Continuous-Time Growth Rate and Progenitor Export Flux

When division events occur asynchronously at total division rate $\lambda$ (divisions per stem cell per day), the expected stem-cell pool $S(t)$ satisfies the linear ODE:

$$\frac{dS}{dt} = \lambda (p - q) S(t), \qquad S(t) = S_0 e^{\lambda(p - q)t}.$$

Meanwhile, the rate at which differentiated cells $D$ are exported per stem cell is $\lambda (r + 2q)$ because asymmetric divisions export $1$ differentiated daughter and symmetric differentiation exports $2$ differentiated daughters. Substituting $r = 1 - p - q$ simplifies the **differentiated output flux per stem cell** to:

$$J_D = \lambda (1 - p + q) = \lambda (2 - \mu).$$

At tissue homeostasis ($p = q$, $\mu = 1$), every stem cell division exports on average $J_D / \lambda = 1$ differentiated cell while keeping $\mathbb{E}[S(t)]$ constant.

## 4. Worked Example: Comparing Asymmetric-Dominant vs. Balanced Stochastic Clones

Consider synthetic supercritical stem-cell clone `SynthBranch-2A` with division probabilities $p = 0.36$, $r = 0.40$, $q = 0.24$, and asynchronous division rate $\lambda = 0.50\text{ d}^{-1}$:

1. **Probability conservation and mean offspring:** $p + r + q = 0.36 + 0.40 + 0.24 = 1.00$. Mean stem-cell offspring per division is $\mu = 1 + (0.36 - 0.24) = 1.12$, and single-division variance is $\sigma^2 = 0.36 + 0.24 - (0.12)^2 = 0.5856$.
2. **Extinction probability:** From one founder cell, $\pi_{\text{ext}} = q / p = 0.24 / 0.36 = 0.6667$ (so $33.33\%$ of single-cell clones establish long-term expansion, even though $\mu > 1$). Starting from $N_0 = 3$ independent founders lowers extinction risk to $(2/3)^3 = 8/27 = 0.2963$.
3. **Continuous-time growth and export flux:** Expected pool expansion rate is $\lambda(p - q) = 0.50(0.12) = 0.060\text{ d}^{-1}$ (doubling time $\ln(2)/0.060 = 11.55\text{ d}$), while differentiated export flux per stem cell is $J_D = 0.50(1 - 0.36 + 0.24) = 0.440\text{ d}^{-1}$.

Contrast this with homeostatic clone `SynthBranch-2B` ($p = 0.25, r = 0.50, q = 0.25$): $\mu = 1.00$, $\sigma^2 = 0.50$, and $\pi_{\text{ext}} = 1.00$—any finite uncoupled clone eventually extinguishes despite zero net population decline on average.

## 5. Model Assumptions and Non-Operational Boundaries

The Galton–Watson branching model assumes independent, identically distributed division probabilities without spatial niche carrying capacity, density-dependent feedback ($p(S), q(S)$), or cell–cell competition. Real tissue niches impose carrying-capacity feedback that stabilizes total $S$ around a setpoint via neutral drift (explored in Module 8). All probabilities and rates here are synthetic mathematical abstractions; this lesson includes no laboratory culture instructions or clinical applications.
