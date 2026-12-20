# Self-Renewal vs. Differentiation: Markov Branching Processes and Critical Thresholds

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Three Division Modes as a Discrete-Time Markov Branching Process

Every stem-cell division balances pool maintenance against differentiated export. In the **Galton–Watson branching framework**, each dividing stem cell independently executes one of three channels:

1. **Symmetric self-renewal ($S \to S + S$)** with probability $p$ ($\Delta N_S = +1$).
2. **Asymmetric division ($S \to S + D$)** with probability $r$ ($\Delta N_S = 0$).
3. **Symmetric differentiation ($S \to D + D$)** with probability $q$ ($\Delta N_S = -1$).

Probability conservation enforces $p + r + q = 1$. The **probability generating function (PGF)** for stem-daughter count $Z_1 \in \{0, 1, 2\}$ is $G(s) = \mathbb{E}[s^{Z_1}] = q + r s + p s^2$. Differentiating at $s = 1$ yields mean stem offspring $\mu$ and single-division variance $\sigma^2$:

$$\mu = G'(1) = r + 2p = 1 + (p - q), \qquad \sigma^2 = G''(1) + \mu - \mu^2 = p + q - (p - q)^2.$$

Only the net margin $p - q$ controls expected trajectory $\mathbb{E}[N_n] = N_0 \mu^n = N_0(1 + p - q)^n$. Crucially, **strictly asymmetric division ($r = 1, p = q = 0$)** maintains $\mu = 1$ deterministically ($\sigma^2 = 0$), whereas **balanced stochastic homeostasis ($p = q > 0$)** preserves $\mu = 1$ on average while injecting variance $\sigma^2 = 2p > 0$ that drives stochastic extinction and neutral drift.

## 2. First-Principles Derivation: PGF Recursion, Continuous-Time Extinction, and Critical Variance Scaling

### 2.1 Multi-Generation PGF Recursion and Variance Scaling

Let $N_n$ be stem-cell count at generation $n$ ($N_0 = 1$) with PGF $G_n(s) = \mathbb{E}[s^{N_n}]$. Independent division in generation $n-1$ yields functional composition $G_n(s) = \mathbb{E}[(G(s))^{N_{n-1}}] = G_{n-1}(G(s)) = G(G_{n-1}(s))$. Differentiating twice at $s = 1$ (where $G_k(1)=1$, $G_k'(1)=\mu^k$) gives $G_n''(1) = G''(1)\mu^{2n-2} + \mu G_{n-1}''(1)$. Converting to variance via $\operatorname{Var}(N_n) = G_n''(1) + \mu^n - \mu^{2n}$ produces $\operatorname{Var}(N_n) = \mu\operatorname{Var}(N_{n-1}) + \sigma^2 \mu^{2n-2}$, which sums for $N_0$ independent founders to:

$$\operatorname{Var}(N_n) = \begin{cases} N_0\,\sigma^2\,\mu^{n-1}\,\dfrac{\mu^n - 1}{\mu - 1}, & \mu \ne 1, \\[10pt] N_0\,\sigma^2\,n = 2 N_0 p n, & \mu = 1\ (p = q). \end{cases}$$

At criticality ($p = q$), the mean stays fixed at $N_0$ while variance grows linearly ($\propto 2 p n$): $p$ acts as a clone-size diffusion constant, whereas raising asymmetric fraction $r = 1 - 2p$ reduces variance linearly without shifting $\mu$.

### 2.2 Continuous-Time Markov Branching ODE and Exact Finite-Time Extinction

For asynchronous Poisson divisions at rate $\lambda$ ($\text{d}^{-1}$), let $F(s, t) = \mathbb{E}[s^{S(t)} \mid S(0) = 1]$ ($F(s, 0) = s$). Over $[0, dt]$, the founder either waits (probability $1 - \lambda dt$) or divides into $0$, $1$, or $2$ independent stem copies (PGFs $1, F, F^2$):

$$F(s, t + dt) = (1 - \lambda dt)\,F + \lambda dt\left(q + r F + p F^2\right).$$

Taking $dt \to 0$ and substituting $r = 1 - p - q$ yields the **backward Kolmogorov Riccati ODE**:

$$\frac{\partial F}{\partial t} = \lambda\left[p F^2 - (p + q)F + q\right] = \lambda (F - 1)(p F - q).$$

Evaluating at $s = 0$ gives finite-time extinction probability $P_{\text{ext}}(t) = F(0, t)$ from $F(0, 0) = 0$:

1. **Non-critical regime ($p \ne q$):** Separating variables by partial fractions gives $\frac{1}{p-q}\left(\frac{p}{pF - q} - \frac{1}{F - 1}\right)dF = \lambda\,dt$, integrating to $\ln\!\left(\frac{q - p F}{q(1 - F)}\right) = \lambda(p - q)t$ and exact finite-time extinction:
   $$P_{\text{ext}}(t) = \frac{q\left[e^{\lambda(p - q)t} - 1\right]}{p\,e^{\lambda(p - q)t} - q}.$$
   As $t \to \infty$, supercritical clones ($p > q$, $e^{\lambda(p-q)t} \to \infty$) converge to $q/p < 1$, whereas subcritical clones ($p < q$, $e^{\lambda(p-q)t} \to 0$) converge to $1$, proving $\pi_{\text{ext}} = \min(1, q/p)$ and multi-founder $\pi_{\text{ext}}(N_0) = [\min(1, q/p)]^{N_0}$. Asymmetric fraction $r$ cancels out of $q/p$ entirely!

2. **Homeostatic critical regime ($p = q > 0$):** Integrating $\frac{dF}{dt} = \lambda p (F - 1)^2$ yields exact algebraic survival decay:
   $$P_{\text{ext}}(t) = \frac{\lambda p t}{1 + \lambda p t}, \qquad P_{\text{surv}}(t) = \frac{1}{1 + \lambda p t}, \qquad \mathbb{E}[S(t) \mid S(t) > 0] = \frac{1}{P_{\text{surv}}(t)} = 1 + \lambda p t,$$
   with continuous-time variance $\operatorname{Var}(S(t)) = 2 \lambda p t$.

## 3. Continuous-Time Growth Rate and Progenitor Export Flux

At asynchronous division rate $\lambda$, expected stem count obeys $\frac{dS}{dt} = \lambda(p - q)S$, giving $S(t) = S_0 e^{\lambda(p - q)t}$. Since asymmetric divisions export $1$ differentiated daughter and symmetric differentiation exports $2$, substituting $r = 1 - p - q$ yields the **differentiated output flux per stem cell**:

$$J_D = \lambda(r + 2q) = \lambda(1 - p + q) = \lambda(2 - \mu),$$

which equals $\lambda$ at homeostasis ($p = q$, $\mu = 1$).

## 4. Quantitative Scaling & Regime Comparison Table

| Branching Regime | Margin $p - q$ | Mean $\mu$ | Single-Div Variance $\sigma^2$ | Asymptotic $\pi_{\text{ext}}$ ($N_0=1$) | Survival $P_{\text{surv}}(t)$ Scaling | Variance $\operatorname{Var}(S(t))$ Scaling | Export Ratio $J_D/\lambda$ |
| --- | :---: | :---: | :---: | :---: | --- | --- | :---: |
| Subcritical depletion | $< 0$ | $< 1$ | $p + q - (p - q)^2$ | $1$ (certain) | Exponential decay $\propto e^{-\lambda(q-p)t}$ | Peaks then decays to $0$ | $> 1$ |
| Strictly asymmetric critical ($r=1$) | $0$ | $1$ | $0$ | $0$ (no loss) | Constant $1$ (deterministic) | Constant $0$ | $1$ |
| Balanced stochastic critical ($p=q>0$) | $0$ | $1$ | $2p$ | $1$ (certain) | Algebraic decay $(1 + \lambda p t)^{-1}$ | Linear growth $2\lambda p t$ | $1$ |
| Weakly supercritical, high $r$ | $> 0$ (small) | $1 + \epsilon$ | Small ($\approx 2q + \epsilon$) | $q/p < 1$ | Approaches $1 - q/p$ slowly | Exponential $\propto e^{2\lambda(p-q)t}$ | $1 - \epsilon$ |
| Rapidly expanding ($p \gg q$, low $r$) | $\gg 0$ | $\to 2$ | Small as $p \to 1$ | $q/p \ll 1$ | Approaches $1 - q/p$ rapidly | Exponential $\propto e^{2\lambda(p-q)t}$ | $\to 0$ |

## 5. Worked Example: Supercritical vs. Critical Stochastic Clones

Consider synthetic supercritical stem-cell clone `SynthBranch-2A` with division probabilities $p = 0.36$, $r = 0.40$, $q = 0.24$, and asynchronous division rate $\lambda = 0.50\text{ d}^{-1}$:

1. **Probability conservation, mean, and variance:** $p + r + q = 0.36 + 0.40 + 0.24 = 1.00$. Mean stem-cell offspring per division is $\mu = 1 + (0.36 - 0.24) = 1.12$, and single-division variance is $\sigma^2 = 0.36 + 0.24 - (0.12)^2 = 0.5856$.
2. **Asymptotic and finite-time extinction probability:** From one founder cell, $\pi_{\text{ext}} = q / p = 0.24 / 0.36 = 0.6667$ (so $33.33\%$ of single-cell clones establish long-term expansion despite $\mu > 1$). Starting from $N_0 = 3$ independent founders lowers asymptotic extinction risk to $(2/3)^3 = 8/27 = 0.2963$. At finite time $t = 20.0\text{ d}$, $\lambda(p - q)t = 0.50(0.12)(20.0) = 1.20$ and $e^{1.20} = 3.3201$, giving:
   $$P_{\text{ext}}(20.0) = \frac{0.24(3.3201 - 1)}{0.36(3.3201) - 0.24} = \frac{0.5568}{0.9552} = 0.5829 < 0.6667.$$
3. **Continuous-time growth and export flux:** Expected pool expansion rate is $\lambda(p - q) = 0.060\text{ d}^{-1}$ (doubling time $\ln(2)/0.060 = 11.55\text{ d}$), while differentiated export flux per stem cell is $J_D = 0.50(1 - 0.36 + 0.24) = 0.440\text{ d}^{-1}$.

Contrast this with homeostatic clone `SynthBranch-2B` ($p = 0.25, r = 0.50, q = 0.25$, $\lambda = 0.50\text{ d}^{-1}$): $\mu = 1.00$, $\sigma^2 = 0.50$, and $\pi_{\text{ext}} = 1.00$. By $t = 20.0\text{ d}$, $\lambda p t = 2.50$, so only $P_{\text{surv}}(20.0) = 1 / 3.50 = 0.2857$ ($28.6\%$) of clones survive, while surviving clones average $1 + 2.50 = 3.50$ stem cells.

## 6. Model Breakdown & Experimental Confounders

1. **Niche carrying-capacity feedback:** Galton–Watson branching assumes independent cells with fixed $(p, r, q)$; in real adult tissues, niche crowding couples $p(S)$ and $q(S)$ negatively to total stem-cell density $S$, stabilizing total pool size via neutral replacement drift (Module 8) rather than unbounded exponential growth or collapse.
2. **Non-Markovian cell-cycle waiting times:** Exponential inter-division times underestimate early survival synchronization; true eukaryotic cell cycles follow multi-stage Erlang/Gamma dwell times that reshape transient $P_{\text{ext}}(t)$ without altering the generation-indexed ratio $q/p$.
3. **Clone merging in dense lineage tracing:** High labeling induction density causes adjacent labeled clones to coalesce visually, falsely inflating apparent surviving clone sizes and biasing estimates of $p$ upward.
4. **Reversible plasticity and dedifferentiation ($D \to S$):** Treating committed daughters $D$ as permanently absorbing neglects injury-induced progenitor reversion back into the stem pool, which rescues lineages that a pure branching model predicts must extinguish.
5. **Non-clinical and non-operational boundary:** All branching rates, probabilities, and trajectories are synthetic mathematical models; this reading provides no laboratory culture protocol, cell-expansion procedure, or clinical cell-therapy guidance.
