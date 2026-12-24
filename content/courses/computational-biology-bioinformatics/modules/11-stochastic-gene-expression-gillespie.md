# Stochastic Gene Expression & Gillespie SSA Concepts

## Learning aims

Inside a single living cell, a gene typically exists in only one or two DNA copies and many regulatory mRNAs exist at fewer than ten molecules per cell. At these low copy numbers, deterministic continuous ODEs fail to capture intrinsic molecular fluctuations: genetically identical cells in an identical environment exhibit large cell-to-cell variability ("gene expression noise") that can drive bet-hedging, cell-fate bifurcation, and bursty transcription. In this module we formulate the Chemical Master Equation (CME), derive steady-state Poisson and transcriptional-bursting Fano factors, separate intrinsic from extrinsic noise via dual-reporter decomposition, and derive the exact Gillespie Stochastic Simulation Algorithm (SSA).

## Chemical Master Equation and Poisson birth-death statistics

Consider a single species $X$ with discrete integer copy number $n \in \{0, 1, 2, \dots\}$ undergoing constitutive production (zeroth-order birth rate $k$) and first-order degradation (death rate $\gamma$ per molecule):

$$\varnothing \xrightarrow{\;k\;} X, \qquad X \xrightarrow{\;\gamma\;} \varnothing.$$

Let $P(n, t)$ denote the probability of observing exactly $n$ molecules at time $t$. Balancing probability flux into and out of state $n$ yields the **Chemical Master Equation (CME)**:

$$\frac{d P(n, t)}{dt} = k P(n - 1, t) + \gamma (n + 1) P(n + 1, t) - (k + \gamma n) P(n, t),$$

with $P(-1, t) \equiv 0$. At steady state ($\frac{d P}{dt} = 0$), detailed balance equates the forward transition $n - 1 \to n$ with the reverse transition $n \to n - 1$:

$$\begin{aligned}
k P_{\mathrm{ss}}(n - 1) &= \gamma n P_{\mathrm{ss}}(n) \implies P_{\mathrm{ss}}(n) = \frac{(k / \gamma)^n}{n!} P_{\mathrm{ss}}(0).
\end{aligned}$$

Normalizing $\sum_{n=0}^{\infty} P_{\mathrm{ss}}(n) = 1$ gives $P_{\mathrm{ss}}(0) = \exp(-\mu)$ with mean copy number $\mu = k / \gamma$, proving that simple constitutive birth-death produces an exact **Poisson steady state**:

$$\begin{aligned}
\mu &= \mathbb{E}[n] = \frac{k}{\gamma}, & \sigma^2 &= \mathrm{Var}(n) = \frac{k}{\gamma} = \mu, \\
\text{Fano factor:}\quad F &= \frac{\sigma^2}{\mu} = 1, & \mathrm{CV}^2 &= \frac{\sigma^2}{\mu^2} = \frac{1}{\mu}.
\end{aligned}$$

Notice that Poisson noise sets the baseline **Fano factor $F = 1$** and scales relative noise as $\mathrm{CV} = 1 / \sqrt{\mu}$: a protein at $\mu = 100$ molecules has $10\%$ relative Poisson noise, whereas an mRNA at $\mu = 4$ molecules has $50\%$ relative noise.

## Derivation: Translational bursting, Fano inflation, and Gillespie SSA

### 1. Two-stage transcription-translation bursting

Most proteins are translated in bursts from short-lived mRNA transcripts. Let mRNA $M$ be transcribed at rate $k_m$ and degraded at rate $\gamma_m$, while each mRNA translates protein $P$ at rate $k_p$ and protein degrades at rate $\gamma_p$. Define the **mean translational burst size** $b = k_p / \gamma_m$ (average protein molecules produced per mRNA lifetime). When mRNA turns over much faster than protein ($\gamma_m \gg \gamma_p$), each mRNA emits a geometrically distributed burst of protein molecules with mean $b$ and second moment $\mathbb{E}[B^2] = 2 b^2 + b$. Computing the stationary mean and variance of the compound birth-death process yields:

$$\begin{aligned}
\mathbb{E}[P] &= \frac{k_m}{\gamma_p}\, b = \frac{k_m k_p}{\gamma_m \gamma_p}, \\
\mathrm{Var}(P) &= \mathbb{E}[P] \left(1 + \frac{b}{1 + \gamma_p / \gamma_m}\right) \xrightarrow{\;\gamma_m \gg \gamma_p\;} \mathbb{E}[P]\,(1 + b), \\
F_P &= \frac{\mathrm{Var}(P)}{\mathbb{E}[P]} = 1 + \frac{b}{1 + \gamma_p / \gamma_m} \approx 1 + b > 1.
\end{aligned}$$

This result explains a fundamental systems-biology principle: two genes can have the *exact same* mean protein abundance $\mathbb{E}[P] = 400$ molecules, yet a gene with rare transcription and large burst size ($b = 20$) exhibits $F_P \approx 21$ (super-Poissonian variance $21$-fold above Poisson!), whereas a gene with frequent transcription and tiny burst size ($b = 1$) exhibits $F_P \approx 2$.

### 2. Intrinsic vs. extrinsic noise (Elowitz dual-reporter law)

When two identical reporter genes (e.g., CFP $X_1$ and YFP $X_2$) share the same cellular environment $E$ (ribosome count, cell volume, global polymerase activity) within every cell, the Law of Total Variance decomposes normalized total variance $\mathrm{CV}_{\mathrm{tot}}^2$ cleanly into orthogonal **intrinsic** and **extrinsic** components:

$$\begin{aligned}
\mathrm{CV}_{\mathrm{ext}}^2 &= \frac{\mathrm{Cov}(X_1, X_2)}{\mathbb{E}[X_1]\mathbb{E}[X_2]}, \\
\mathrm{CV}_{\mathrm{int}}^2 &= \frac{\mathbb{E}\big[(X_1 - X_2)^2\big]}{2\,\mathbb{E}[X_1]\mathbb{E}[X_2]}, \\
\mathrm{CV}_{\mathrm{tot}}^2 &= \mathrm{CV}_{\mathrm{int}}^2 + \mathrm{CV}_{\mathrm{ext}}^2.
\end{aligned}$$

Fluctuations shared by both reporters within a cell generate positive covariance ($\mathrm{CV}_{\mathrm{ext}}^2$), whereas independent stochastic firing at each promoter creates differences $X_1 - X_2$ within the same cell ($\mathrm{CV}_{\mathrm{int}}^2$).

### 3. Exact Gillespie Stochastic Simulation Algorithm (Direct Method)

Analytical solutions of the CME rarely exist for nonlinear networks (such as a stochastic toggle switch). Gillespie's Direct Method generates *statistically exact* sample trajectories of the CME across $M$ reaction channels with state-dependent propensities $a_1(n), \dots, a_M(n)$ (where $a_j(n)\,dt$ is the probability that reaction $j$ fires in $[t, t + dt)$).

Let total propensity be $a_0(n) = \sum_{j=1}^{M} a_j(n)$. Because independent competing exponential clocks have a minimum waiting time $\tau$ distributed exponentially with rate $a_0$, and the winning channel index $J$ is independent of $\tau$ with probability $a_j / a_0$, each exact Gillespie step draws two independent uniform random numbers $r_1, r_2 \sim \mathrm{Uniform}(0, 1)$:

$$\begin{aligned}
\tau &= \frac{1}{a_0(n)} \ln\!\left(\frac{1}{r_1}\right), \qquad \mathbb{E}[\tau \mid n] = \frac{1}{a_0(n)}, \\
J &= \min\left\{ j \in \{1, \dots, M\} \;:\; \sum_{i=1}^{j} a_i(n) \ge r_2 \, a_0(n) \right\}.
\end{aligned}$$

Advance clock $t \leftarrow t + \tau$, update molecule counts $n \leftarrow n + \nu_J$ using stoichiometric column $\nu_J$, and repeat. Unlike fixed-step Euler ODE integration, Gillespie SSA introduces **zero time-discretization error**!

## Fully worked example

Consider a synthetic gene with mRNA transcription rate $k_m = 0.50\ \mathrm{min}^{-1}$, mRNA degradation rate $\gamma_m = 0.25\ \mathrm{min}^{-1}$, protein translation rate $k_p = 3.0\ \mathrm{min}^{-1}$ per mRNA, and protein degradation rate $\gamma_p = 0.05\ \mathrm{min}^{-1}$.

1. **Steady-state mRNA mean and burst size $b$:**

$$\begin{aligned}
\mathbb{E}[M] &= \frac{k_m}{\gamma_m} = \frac{0.50}{0.25} = 2.0\ \text{molecules}, \\
b &= \frac{k_p}{\gamma_m} = \frac{3.0}{0.25} = 12.0\ \text{proteins per mRNA}.
\end{aligned}$$

2. **Steady-state protein mean, exact two-stage Fano factor, and CV:**

$$\begin{aligned}
\mathbb{E}[P] &= \frac{k_m k_p}{\gamma_m \gamma_p} = \frac{0.50 \times 3.0}{0.25 \times 0.05} = 120.0\ \text{molecules}, \\
F_P &= 1 + \frac{b}{1 + \gamma_p / \gamma_m} = 1 + \frac{12.0}{1 + 0.05 / 0.25} = 1 + \frac{12.0}{1.20} = 11.0, \\
\mathrm{Var}(P) &= 120.0 \times 11.0 = 1{,}320.0 \implies \mathrm{SD}(P) = 36.33,\quad \mathrm{CV}(P) = \frac{36.33}{120.0} = 0.3028\ (30.3\%).
\end{aligned}$$

Notice how accounting for the finite ratio $\gamma_p / \gamma_m = 0.20$ lowers $F_P$ slightly from the burst-limit $1 + 12 = 13$ to the exact value $11.0$ (because protein time-averages slightly over mRNA fluctuations).

3. **One exact Gillespie SSA step:**
   Suppose at time $t$, the state is $(M = 2, P = 100)$. The four reaction propensities are:
   - $a_1$ (mRNA birth): $k_m = 0.50\ \mathrm{min}^{-1}$
   - $a_2$ (mRNA decay): $\gamma_m M = 0.25 \times 2 = 0.50\ \mathrm{min}^{-1}$
   - $a_3$ (protein synthesis): $k_p M = 3.0 \times 2 = 6.00\ \mathrm{min}^{-1}$
   - $a_4$ (protein decay): $\gamma_p P = 0.05 \times 100 = 5.00\ \mathrm{min}^{-1}$

   Total propensity is $a_0 = 0.50 + 0.50 + 6.00 + 5.00 = 12.00\ \mathrm{min}^{-1}$, giving mean waiting time to the next molecular event $\mathbb{E}[\tau] = 1 / 12.00 = 0.08333\ \mathrm{min}$ ($5.0\ \mathrm{s}$). The probability that the next reaction is protein synthesis ($a_3$) is $6.00 / 12.00 = 0.500$ ($50\%$). If random draw $r_1 = \exp(-1) \approx 0.3679$, then $\tau = \ln(1/r_1)/12.0 = 1/12.0 = 0.08333\ \mathrm{min}$.

## Regimes, model breakdown and non-clinical scope

Gillespie SSA is exact for well-mixed dilute chemical reaction systems where elementary reaction rates obey mass-action propensities. It becomes computationally expensive when $a_0$ is very large (millions of fast binding/unbinding reactions per second), motivating approximate **tau-leaping** (firing Poisson-distributed batches of reactions over step $\Delta t$ when propensities change little) or the **Chemical Langevin Equation** (continuous stochastic differential equation valid at intermediate copy numbers). Furthermore, the well-mixed CME neglects intracellular spatial gradients, nuclear-cytoplasmic transport compartments, and transcriptional elongation delays, which require spatial reaction-diffusion master equations (RDME) or delay-SSA extensions.

All reaction rates, copy numbers, and noise decompositions in this module are synthetic-original teaching constructs. They are strictly formative and non-clinical and do not model clinical pharmacokinetics, drug-resistance patient outcomes, or therapeutic cellular noise interventions.
