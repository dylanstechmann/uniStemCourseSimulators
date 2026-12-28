# Stochastic Synaptic Release, Quantal Vesicle Kinetics & Short-Term Plasticity

## Learning aims

Action potentials propagate down axons with near-deterministic fidelity, yet chemical communication across synaptic clefts is fundamentally **probabilistic and history-dependent**. When an axonal spike invades a presynaptic bouton and opens voltage-gated $\mathrm{Ca}^{2+}$ channels, calcium nanodomains bind synaptotagmin to trigger fusion of discrete neurotransmitter-filled vesicles (**quanta**). At mammalian central synapses possessing only a handful of active release sites ($N \approx 1\text{–}15$), a single incoming spike frequently produces zero release (**synaptic failure**), while rapid spike trains either deplete readily releasable vesicles (**short-term depression**) or build residual presynaptic calcium (**short-term facilitation**), turning every synapse into a dynamic temporal filter!

This module develops the quantitative biophysics of chemical synaptic transmission: del Castillo and Katz's **binomial quantal release model** ($N$ sites, release probability $p$, quantal size $q$), failure probability $(1 - p)^N$, mean response $\mu = N p q$, variance-mean parabolic quantal analysis ($\sigma^2 = q\mu - \mu^2 / N$), kinetic **alpha-function** postsynaptic conductance waveforms, the circuit biophysics of **shunting inhibition** ($E_{\mathrm{inh}} \approx V_{\mathrm{rest}}$), and the **Tsodyks–Markram** phenomenological model of short-term synaptic depression and steady-state effective release $P_{\mathrm{eff}}(f) = U / (1 + U f \tau_D)$.

Every quantal parameter, synaptic conductance, and recovery time constant in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, making zero clinical neuropharmacology, clinical synaptic-disorder, or medical-device claims.

## Binomial quantal hypothesis and postsynaptic conductance dynamics

Under the classical quantal hypothesis established at the neuromuscular junction and extended to central cortical synapses, a presynaptic terminal houses $N$ independent active release sites, each containing a docked vesicle that fuses independently with probability $p \in [0, 1]$ upon spike arrival. Each fused vesicle releases a fixed packet of neurotransmitter that evokes an elementary postsynaptic response of amplitude $q$ (**quantal size**, in $\mathrm{mV}$ or $\mathrm{pA}$). The total number of fused vesicles $K \sim \mathrm{Binomial}(N, p)$ follows:

$$
P(K = k) = \binom{N}{k} p^k (1 - p)^{N - k}, \qquad k = 0, 1, \dots, N.
$$

Two directly observable consequences immediately constrain synaptic physiology:
- **Probability of complete synaptic failure** ($K = 0$): $P_{\mathrm{fail}} = (1 - p)^N$, so the probability of observing **at least one** released vesicle is $P(K \ge 1) = 1 - (1 - p)^N$.
- **Mean and variance of evoked postsynaptic amplitude** ($Y = q K$):
  $$
  \mu = \mathbb{E}[Y] = N p q, \qquad \sigma^2 = \mathrm{Var}(Y) = N p (1 - p)\,q^2, \qquad \sigma = q\sqrt{N p (1 - p)}.
  $$

Eliminating the experimentally variable release probability $p = \mu / (N q)$ between $\mu$ and $\sigma^2$ yields the celebrated **variance-mean parabola** used across experimental neuroscience:

$$
\sigma^2(\mu) = q\,\mu - \frac{\mu^2}{N}.
$$

Sweeping extracellular $[\mathrm{Ca}^{2+}]/[\mathrm{Mg}^{2+}]$ to vary $p$ traces an inverted parabola whose **initial slope at low $p$ equals quantal size $q$** and whose **downward curvature $-1/N$ reveals the number of functional release sites $N$**—without ever having to resolve individual miniature EPSPs cleanly!

Postsynaptically, neurotransmitter binding opens ligand-gated ionotropic channels (AMPA, NMDA, $\mathrm{GABA}_A$) producing a transient conductance $g_{\mathrm{syn}}(t)$ and synaptic current $I_{\mathrm{syn}}(t) = g_{\mathrm{syn}}(t)\bigl(V_m(t) - E_{\mathrm{syn}}\bigr)$. A widely used analytical model capturing both finite rise and exponential decay is the **alpha function** peaking at $t = \tau_s$ with amplitude $g_{\max}$:

$$
g_{\mathrm{syn}}(t) = g_{\max}\,\frac{t}{\tau_s}\,\exp\!\left(1 - \frac{t}{\tau_s}\right), \qquad t \ge 0.
$$

When an inhibitory $\mathrm{GABA}_A$ synapse has reversal potential $E_{\mathrm{Cl}} \approx V_{\mathrm{rest}}$ (for example, $-70\ \mathrm{mV}$), opening $g_{\mathrm{inh}}$ produces almost zero resting voltage deflection on its own—yet because it adds parallel conductance $g_{\mathrm{inh}}$ across the membrane, it **divisively cuts local input resistance** $R_{\mathrm{eff}} = 1 / (g_L + g_{\mathrm{inh}})$ and **shunts excitatory currents** straight to ground before they can depolarize the soma! That nonlinear conductance-division effect is **shunting inhibition**.

## Derivation: Tsodyks–Markram short-term synaptic depression

During a sustained train of presynaptic spikes at firing rate $f$, high-release-probability synapses ($U \approx 0.4\text{–}0.6$) rapidly exhaust their readily releasable vesicle pool faster than endocytosis and docking can replenish it. Denote by $x(t) \in [0, 1]$ the fraction of synaptic resources currently available for release, recovering exponentially toward $1$ with time constant $\tau_D$ between spikes and dropping instantaneously by fraction $U\,x(t^-)$ upon every spike arriving at time $t_k$:

$$
\frac{dx}{dt} = \frac{1 - x}{\tau_D} - U\,x\,\sum_k \delta(t - t_k).
$$

Take the mean-field time average over a regular or Poisson presynaptic spike train of steady firing rate $f$ (so average spike arrival density equals $f$ and mean-field $dx/dt = 0$):

$$
0 = \frac{1 - x_\infty}{\tau_D} - U\,f\,x_\infty \implies 1 - x_\infty = U\,f\,\tau_D\,x_\infty \implies x_\infty(f) = \frac{1}{1 + U\,f\,\tau_D}.
$$

Each arriving spike therefore releases an **effective steady-state resource fraction** $P_{\mathrm{eff}}(f) = U\,x_\infty(f)$:

$$
P_{\mathrm{eff}}(f) = \frac{U}{1 + U\,f\,\tau_D}.
$$

Pause to marvel at the computational consequence! Multiplying per-spike release $P_{\mathrm{eff}}(f)$ by spike arrival rate $f$ gives the **steady-state mean synaptic current rate** $R_{\mathrm{syn}}(f) = f\,P_{\mathrm{eff}}(f) = U f / (1 + U f \tau_D)$. At low firing rates ($f \ll 1/(U\tau_D)$), $R_{\mathrm{syn}}(f) \approx U f$ transmits rate linearly; at high rates ($f \gg 1/(U\tau_D)$), resource depletion cancels the $f$ factor identically so $R_{\mathrm{syn}}(f) \to 1 / \tau_D$ saturates flat! That means a depressing synapse computes **relative fractional rate changes** ($\Delta f / f$ — Weber–Fechner adaptive gain control!), responding vigorously to sudden stimulus transients while ignoring steady DC background firing!

By contrast, low-initial-probability synapses ($U_0 \approx 0.05\text{–}0.15$) exhibit **short-term facilitation**, where residual presynaptic $\mathrm{Ca}^{2+}$ increments dynamic release probability $u(t)$ toward $1$ with decay constant $\tau_F$, turning facilitating synapses into **high-pass burst detectors** that stay silent on isolated single spikes yet fire strongly on high-frequency bursts!

## Fully worked example

Evaluate five quantitative synaptic biophysics benchmarks:

1. **Binomial mean evoked EPSP ($\mu = N p q$) for $N = 8$, $q = 0.400\ \mathrm{mV}$ at $p = 0.350$ vs. $p = 0.550$:**
   At $p = 0.350$:
   $$
   \mu = (8)(0.350)(0.400\ \mathrm{mV}) = 1.120\ \mathrm{mV}.
   $$
   Raising release probability to $p = 0.550$ elevates mean EPSP linearly to $\mu = (8)(0.550)(0.400) = 1.760\ \mathrm{mV}$.

2. **Probability of at least one fused vesicle ($N = 6$, $p = 0.400$):**
   Complete-failure probability is $(1 - 0.400)^6 = 0.600^6 = 0.046656$ ($4.666\%$), yielding success probability:
   $$
   P(K \ge 1) = 100\bigl(1 - 0.600^6\bigr) = 100(0.953344) = 95.33\%.
   $$

3. **Alpha-function synaptic conductance at $t = 4.00\ \mathrm{ms}$ ($g_{\max} = 4.00\ \mathrm{pA/mV} = 4.00\ \mathrm{nS}$, $\tau_s = 2.00\ \mathrm{ms}$):**
   Since $t / \tau_s = 2.00$:
   $$
   g_{\mathrm{syn}}(4.00\ \mathrm{ms}) = (4.00\ \mathrm{pA/mV})(2.00)\exp(1 - 2.00) = 8.00\,e^{-1} = 2.943\ \mathrm{pA/mV}.
   $$

4. **Tsodyks–Markram steady-state available vesicle resource fraction ($U = 0.500$, $\tau_D = 0.400\ \mathrm{s}$, $f = 20.0\ \mathrm{Hz}$):**
   The dimensionless depletion product equals $U f \tau_D = (0.500)(20.0)(0.400) = 4.00$, leaving:
   $$
   x_\infty = \frac{100}{1 + 4.00} = 20.00\%, \qquad P_{\mathrm{eff}} = (0.500)(0.200) = 0.100 \quad (5\times\ \text{depression!}).
   $$

5. **Binomial quantal amplitude standard deviation audit ($N = 10$, $p = 0.300$, $q = 0.500\ \mathrm{mV}$):**
   $$
   \sigma = (0.500\ \mathrm{mV})\sqrt{(10)(0.300)(0.700)} = (0.500)\sqrt{2.100} = (0.500)(1.44914) = 0.7246\ \mathrm{mV},
   $$
   compared with mean $\mu = 1.500\ \mathrm{mV}$ ($\mathrm{CV} = 0.483$).

## Regimes and model breakdown

Four prominent biological nuances extend the simple uniform-binomial and single-pool Tsodyks–Markram models:

- **Non-uniform release probabilities and multivesicular release:** Real active zones display heterogeneous $p_i$ across release sites and can fuse multiple vesicles at a single postsynaptic density, flattening variance-mean curvature and introducing postsynaptic AMPA receptor saturation (sublinear summation when glutamate saturates receptors).
- **Postsynaptic desensitization:** At high firing rates, AMPA receptors enter long-lived desensitized states independently of presynaptic vesicle depletion, mimicking presynaptic depression unless separated with pharmacological blockers (such as cyclothiazide) or variance-mean analysis.
- **NMDA voltage-dependent $\mathrm{Mg}^{2+}$ block:** Unlike fast linear AMPA conductances, NMDA channels remain blocked by extracellular $\mathrm{Mg}^{2+}$ near rest and unblock only during strong postsynaptic depolarization—forming the molecular coincidence detector that bridges Module 5 into Module 6 STDP!
- **Multi-pool vesicle recovery:** Sustained bursts deplete both the readily releasable pool ($\tau_D \sim 0.3\text{–}1\ \mathrm{s}$) and deeper recycling pools ($\tau_{\mathrm{slow}} \sim 10\text{–}60\ \mathrm{s}$), yielding bi-exponential recovery dynamics.

All synaptic release parameters, conductances, and short-term plasticity curves in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neuropharmacology or medical-device claims.
