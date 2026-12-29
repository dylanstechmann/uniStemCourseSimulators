# Spike-Train Statistics, Poisson / Renewal Processes, Fano Factor & Information Rates

## Learning aims

Repeat the exact same sensory stimulus fifty times to an awake cortical neuron, and it will never emit the exact same sequence of millisecond spike timestamps twice. Neural spiking is inherently noisy—combining stochastic vesicle release (Module 5), thermal channel gating noise, and fluctuating recurrent network bombardment from thousands of cortical peers. Quantifying what portion of that spike variability represents irreducible random noise versus meaningful stimulus-driven signal requires **stochastic point-process statistics** and **Shannon information theory**.

This module builds the statistical toolkit for analyzing neural spike trains: homogeneous **Poisson point processes** and their exponential interspike-interval (ISI) statistics, **coefficient of variation** ($\mathrm{CV} = \sigma_{\mathrm{ISI}} / \mu_{\mathrm{ISI}}$) and **Fano factor** ($F = \mathrm{Var}(N) / \mathbb{E}[N]$), renewal-theory regularization by absolute **refractory dead time** $\tau_r$ and **Gamma renewal processes** (producing sub-Poisson regularity $F_\infty = \mathrm{CV}^2 < 1$), **doubly stochastic (Cox) rate-fluctuation overdispersion** ($F > 1$ via the law of total variance), and discrete **binary spike-train entropy rates** and **mutual information rates** $I(S; R) = H(R) - H(R \mid S)$ bounding how many bits per second a spike train can convey.

Every firing rate, renewal parameter, and entropy calculation in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, making zero clinical EEG/spike-monitoring, diagnostic neurology, or brain-computer-interface patient-care claims.

## Homogeneous Poisson baseline: memorylessness, CV = 1, and Fano = 1

The simplest mathematical null model of irregular cortical firing is the **homogeneous Poisson process** with constant instantaneous firing rate $r$ (in $\mathrm{Hz} = \mathrm{s}^{-1}$). In every infinitesimal bin $dt$, a spike occurs with probability $r\,dt$, completely **independent** of all preceding spikes (the memoryless property). Two exact distributions follow directly:

1. **Spike counts $N(T)$ over window duration $T$:** With mean count $\mu = r T$:
   $$
   P(N = k) = \frac{(r T)^k}{k!}\,e^{-r T}, \qquad \mathbb{E}[N] = r T, \qquad \mathrm{Var}(N) = r T.
   $$
   In particular, the probability of observing **zero spikes** in window $T$ is $P(N = 0) = e^{-r T}$, so the probability of observing **at least one spike** equals $P(N \ge 1) = 1 - e^{-r T}$.
2. **Interspike intervals (ISIs):** Waiting time $\tau$ until the next spike obeys the exponential density $p(\tau) = r e^{-r\tau}$ ($\tau \ge 0$), with mean $\mu_{\mathrm{ISI}} = 1/r$ and standard deviation $\sigma_{\mathrm{ISI}} = 1/r$.

Two dimensionless summary statistics benchmark real spike trains immediately against the Poisson baseline:

$$
\mathrm{CV} = \frac{\sigma_{\mathrm{ISI}}}{\mu_{\mathrm{ISI}}}, \qquad F = \frac{\mathrm{Var}(N(T))}{\mathbb{E}[N(T)]}.
$$

For an exact homogeneous Poisson train, **both $\mathrm{CV} = 1$ and $F = 1$** for every counting window $T$! Deviations below $1$ signify enhanced temporal regularity (**sub-Poisson** firing), whereas deviations above $1$ signify burstiness or slow trial-to-trial rate variability (**super-Poisson** overdispersion).

## Derivation: refractory renewal, doubly stochastic Fano factor & Shannon spike entropy

### 1. Absolute refractory period and Gamma renewal regularization

Real neurons cannot fire a second spike during their absolute refractory period $\tau_r$ (Module 3). Modeling each ISI as a fixed deterministic dead time $\tau_r$ plus an independent exponential random wait with free rate $\lambda$ (**refractory-modified Poisson renewal process**) shifts the mean ISI upward while leaving the standard deviation untouched:

$$
\mu_{\mathrm{ISI}} = \tau_r + \frac{1}{\lambda}, \qquad \sigma_{\mathrm{ISI}} = \frac{1}{\lambda} \implies \mathrm{CV} = \frac{1/\lambda}{\tau_r + 1/\lambda} = \frac{1}{1 + \lambda\tau_r} < 1.
$$

Similarly, if a neuron must integrate $k$ independent Poisson synaptic inputs to reach threshold, its ISI follows an **Erlang / Gamma renewal distribution** of shape order $k$ with exact $\mathrm{CV} = 1 / \sqrt{k} < 1$. A classic theorem of renewal theory proves that in the long-window limit ($T \gg \mu_{\mathrm{ISI}}$), the asymptotic count Fano factor of *any* stationary renewal process equals the exact square of its ISI coefficient of variation:

$$
F_\infty = \lim_{T \to \infty} \frac{\mathrm{Var}(N(T))}{\mathbb{E}[N(T)]} = \mathrm{CV}^2.
$$

Thus a $k = 4$ Gamma neuron achieves $\mathrm{CV} = 0.50$ and asymptotic Fano factor $F_\infty = 0.25$—fourfold tighter count precision than a Poisson spike train!

### 2. Doubly stochastic (Cox) trial-to-trial rate fluctuation overdispersion

In awake cortex, measured Fano factors frequently *exceed* $1.0$ ($F \approx 1.2\text{–}2.5$) despite refractory periods! Why? Because internal brain state (attention, arousal, slow oscillations) fluctuates from trial to trial, making the firing rate $R$ itself a random variable with mean $\mu_r$ and variance $\sigma_r^2$ across trials! Conditioned on a trial's rate $R$, counts are Poisson ($\mathbb{E}[N \mid R] = \mathrm{Var}(N \mid R) = R T$). Applying the **law of total variance** yields:

$$
\mathrm{Var}(N) = \mathbb{E}[\mathrm{Var}(N \mid R)] + \mathrm{Var}(\mathbb{E}[N \mid R]) = \mu_r T + T^2 \sigma_r^2,
$$

dividing by $\mathbb{E}[N] = \mu_r T$ gives the exact **doubly stochastic Fano factor**:

$$
F(T) = 1 + \frac{\sigma_r^2}{\mu_r}\,T.
$$

Notice a diagnostic signature! Unlike a stationary renewal process (whose $F(T)$ stays bounded below $1$), trial-to-trial rate variance drives $F(T)$ to **grow linearly with window duration $T$**—revealing hidden slow excitability fluctuations immediately!

### 3. Binary spike-train entropy rate and mutual information

Discretize time into narrow bins of width $\Delta t$ (typically $1\text{–}3\ \mathrm{ms}$, narrow enough that at most one spike fits per bin) so a neuron firing at rate $r$ emits a binary symbol $b \in \{0, 1\}$ with spike probability $p = r \Delta t \ll 1$. Treating bins as independent bounds the maximum possible **response entropy per bin** (in bits) via Shannon's binary entropy function:

$$
H_b(p) = -p \log_2 p - (1 - p)\log_2(1 - p), \qquad R_H = \frac{H_b(p)}{\Delta t}\ \left(\mathrm{bits/s}\right).
$$

Crucially, total response entropy $H(R)$ counts *all* spike-pattern diversity—including meaningless random noise! True **mutual information** $I(S; R)$ between stimulus ensemble $S$ and neural spike response $R$ subtracts the **conditional noise entropy** $H(R \mid S)$ measured across repeated presentations of identical stimuli:

$$
I(S; R) = H(R) - H(R \mid S).
$$

If a neuron fires purely randomly with zero stimulus dependence, $H(R \mid S) = H(R)$ and $I(S; R) = 0\ \mathrm{bits}$ despite having a large response entropy $H(R)$!

## Fully worked example

Evaluate five synthetic spike-train statistics and information-rate benchmarks:

1. **Poisson probability of at least one spike ($r = 25.0\ \mathrm{Hz}$) over $T = 0.0800\ \mathrm{s}$ vs. $T = 0.1200\ \mathrm{s}$:**
   At $T = 0.0800\ \mathrm{s}$, mean count $\mu = (25.0)(0.0800) = 2.00$, giving:
   $$
   P(N \ge 1) = 100\bigl(1 - e^{-2.00}\bigr) = 100(1 - 0.135335) = 86.47\%.
   $$
   Extending the window to $T = 0.1200\ \mathrm{s}$ ($\mu = 3.00$) raises detection probability to:
   $$
   P(N \ge 1) = 100\bigl(1 - e^{-3.00}\bigr) = 100(1 - 0.049787) = 95.02\%.
   $$

2. **Refractory-modified Poisson ISI coefficient of variation ($\tau_r = 4.00\ \mathrm{ms}$, free rate $\lambda = 62.5\ \mathrm{Hz}$):**
   Mean free wait is $1/\lambda = 16.00\ \mathrm{ms}$, total mean ISI is $\mu_{\mathrm{ISI}} = 4.00 + 16.00 = 20.00\ \mathrm{ms}$, and standard deviation is $\sigma_{\mathrm{ISI}} = 16.00\ \mathrm{ms}$:
   $$
   \mathrm{CV} = \frac{16.00\ \mathrm{ms}}{20.00\ \mathrm{ms}} = 0.8000.
   $$

3. **Gamma renewal asymptotic Fano factor ($k = 4$):**
   With $\mathrm{CV} = 1 / \sqrt{4} = 0.500$:
   $$
   F_\infty = \mathrm{CV}^2 = (0.500)^2 = 0.2500.
   $$

4. **Doubly stochastic (Cox) super-Poisson Fano factor ($T = 0.500\ \mathrm{s}$, $\mu_r = 20.0\ \mathrm{Hz}$, $\sigma_r = 6.00\ \mathrm{Hz}$):**
   Mean count $\mathbb{E}[N] = 10.0$, count variance $\mathrm{Var}(N) = 10.0 + (0.500)^2(6.00)^2 = 10.0 + 9.00 = 19.0$:
   $$
   F = \frac{19.0}{10.0} = 1.900.
   $$

5. **Binary spike-train entropy rate audit ($r = 25.0\ \mathrm{Hz}$, bin width $\Delta t = 2.00\ \mathrm{ms}$, $500\ \mathrm{bins/s}$):**
   Per-bin spike probability $p = (25.0)(0.00200) = 0.0500$, giving single-bin entropy:
   $$
   H_b(0.0500) = -(0.0500)\log_2(0.0500) - (0.9500)\log_2(0.9500) = 0.216096 + 0.070300 = 0.28640\ \mathrm{bits/bin},
   $$
   and upper-bound entropy rate $R_H = (0.28640)(500) = 143.20\ \mathrm{bits/s}$ ($\approx 5.73\ \mathrm{bits/spike}$).

## Regimes and model breakdown

Four statistical pitfalls routinely distort empirical spike-train analyses if left unchecked:

- **Non-stationary stimulus-evoked rates:** Computing naive $\mathrm{CV}$ across a rapidly varying peristimulus time histogram (PSTH) inflates $\mathrm{CV}$ artificially because slow rate modulation mixes short-ISI burst periods with long-ISI silent gaps; local metrics like $\mathrm{CV}_2$ or time-rescaling tests are needed for non-stationary firing.
- **Temporal spike correlations and refractory history:** Treating binary bins as strictly independent overestimates true entropy rate $R_H$ because refractory dead time forbids adjacent `11` patterns while bursting creates clustered runs—requiring multi-bin word-entropy estimators corrected for finite-sample sampling bias!
- **Limited-sample upward bias in mutual information:** Naive plug-in entropy estimators on finite trial counts systematically underestimate conditional entropy $H(R \mid S)$, creating illusory positive mutual information even for pure noise unless corrected with quadratic extrapolation or Panzeri–Treves bias subtraction.
- **Spike-sorting contamination (Modules 10 and 13):** Merging two independent neurons into one multi-unit cluster destroys the refractory dip at $\tau < 2\ \mathrm{ms}$ and artificially shifts $\mathrm{CV}$ and $F$ toward Poisson or super-Poisson values!

All spike-train statistics, renewal parameters, and entropy rates in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurology or brain-computer-interface claims.
