# Excitable Membrane Energetics & Stochastic Single-Channel Markov Gating

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Membrane RC Dynamics, Cable Length Scale, and Energetic Cost of Excitation

A lipid bilayer acts electrically as a thin dielectric capacitor ($C_m \approx 1.0\ \mu\text{F/cm}^2 = 0.010\text{ F/m}^2$) in parallel with ion-channel conductances ($g_m = 1/R_m$). For a uniform membrane patch, current balance gives first-order RC relaxation with time constant $\tau_m = R_m C_m$ independent of patch area $A$ (since $R_m \propto 1/A$ and $C_m \propto A$). Along a cylindrical neurite of radius $a$, intracellular axial resistivity $R_i$ competes with specific membrane resistance $R_m^{\text{spec}}$ ($\Omega\cdot\text{m}^2$) to set the passive cable **length constant**:

$$\lambda_m = \sqrt{\frac{a\, R_m^{\text{spec}}}{2 R_i}}.$$

How many ions actually cross the bilayer during an action potential swing of $\Delta V = 100\text{ mV}$? From $\Delta Q = C_m A \Delta V$:

$$\frac{\Delta N_{\text{ions}}}{A} = \frac{C_m \Delta V}{e} = \frac{(0.010\text{ F/m}^2)(0.10\text{ V})}{1.60218 \times 10^{-19}\text{ C}} \approx 6.24 \times 10^{15}\text{ ions/m}^2 = 6240\text{ ions/}\mu\text{m}^2.$$

In a $1.0\ \mu\text{m}$-radius axon (volume-to-area ratio $a/2 = 0.5\ \mu\text{m}$), $15\text{ mM}$ internal $\text{Na}^+$ represents $4.5 \times 10^6\text{ ions/}\mu\text{m}^2$ of surface area—so one action potential perturbs bulk concentration by less than $0.15\%$. However, thin unmyelinated fibers ($a \lesssim 0.1\ \mu\text{m}$) experience tenfold larger fractional shifts and heavier $\text{Na}^+/\text{K}^+$-ATPase recovery costs ($\frac{1}{3}$ ATP per $\text{Na}^+$ extruded).

## 2. First-Principles Derivation: Markov Master Equation, Binomial Variance & Hodgkin–Huxley Activation

### 2.1 Continuous-Time Markov Master Equation and Exponential Dwell-Time PDF
At the single-molecule level, an ion channel switches stochastically between closed ($C$) and open ($O$) states with memoryless voltage-dependent transition rates $k_o(V)$ and $k_c(V)$:

$$C \underset{k_c(V)}{\overset{k_o(V)}{\rightleftharpoons}} O.$$

Let $P_O(t)$ and $P_C(t) = 1 - P_O(t)$ denote the occupancy probabilities at fixed clamp voltage $V$. Probability conservation yields the two-state continuous-time **Markov master equation**:

$$\frac{dP_O}{dt} = k_o P_C - k_c P_O = k_o - (k_o + k_c) P_O.$$

Solving this linear first-order ODE from initial state $P_O(0)$ gives exponential macroscopic relaxation toward steady state:

$$P_O(t) = P_{O,\infty} + \left(P_O(0) - P_{O,\infty}\right) e^{-t / \tau_{\text{gate}}}, \qquad P_{O,\infty} = \frac{k_o}{k_o + k_c}, \qquad \tau_{\text{gate}} = \frac{1}{k_o + k_c}.$$

Now track a single channel that enters state $O$ at $t = 0$. Let $S_O(t)$ be the survival probability that it remains continuously open throughout $[0, t]$. Because Markov hazard rate $k_c$ is time-independent, survival over an additional interval $dt$ satisfies $S_O(t + dt) = S_O(t)(1 - k_c\,dt)$, yielding:

$$\frac{dS_O}{dt} = -k_c S_O \implies S_O(t) = e^{-k_c t}.$$

The probability density function (PDF) of open dwell times $p_O(t)$ is the negative derivative of survival ($p_O(t)\,dt = S_O(t) - S_O(t+dt)$), giving pure exponential distributions for both open and closed sojourns:

$$p_O(t) = -\frac{dS_O}{dt} = k_c e^{-k_c t}, \qquad \langle \tau_O \rangle = \int_0^\infty t\, k_c e^{-k_c t}\,dt = \frac{1}{k_c}, \qquad p_C(t) = k_o e^{-k_o t}, \qquad \langle \tau_C \rangle = \frac{1}{k_o}.$$

Crucially, mean open dwell time depends *solely* on closing rate $k_c$ (not $k_o$), and its standard deviation equals its mean ($\sigma_{\tau_O} = \langle \tau_O \rangle = 1/k_c$, coefficient of variation $\text{CV} = 1$). Observing a multi-exponential dwell histogram directly proves the existence of multiple kinetically distinct open or closed sub-states (e.g., $C_1 \rightleftharpoons C_2 \rightleftharpoons O$).

### 2.2 Ensemble Binomial Current Variance (Noise Parabola)
Consider a membrane patch housing $N$ identical, independent two-state channels, each passing unitary current $i$ when open ($n_k = 1$) and zero when closed ($n_k = 0$). Each Bernoulli indicator $n_k$ has mean $\langle n_k \rangle = P_o$ and variance $\text{Var}(n_k) = \langle n_k^2 \rangle - \langle n_k \rangle^2 = P_o - P_o^2 = P_o(1 - P_o)$. For total macroscopic current $I = i \sum_{k=1}^N n_k$, independence eliminates all cross-covariances ($\text{Cov}(n_j, n_k) = 0$ for $j \neq k$):

$$\langle I \rangle = N i P_o, \qquad \sigma_I^2 = i^2 \sum_{k=1}^N \text{Var}(n_k) = N i^2 P_o(1 - P_o) = i \langle I \rangle - \frac{\langle I \rangle^2}{N}.$$

Plotting variance $\sigma_I^2$ against mean current $\langle I \rangle$ across a depolarizing voltage sweep traces an inverted parabola: its initial slope at low $P_o$ equals unitary current $i$, its peak occurs at $P_o = 0.5$ with $\sigma_{I,\max}^2 = N i^2 / 4$, and its nonzero $x$-intercept equals maximal current $N i$—extracting microscopic $(i, N)$ from macroscopic noise.

### 2.3 Hodgkin–Huxley Voltage-Gated Activation Time Constant
In the Hodgkin–Huxley framework, voltage sensitivity arises from a gating charge $q_g$ moving across the membrane electric field through Eyring transition-state rates $\alpha_m(V) = \alpha_0 \exp\!\left(\frac{\delta q_g V}{k_B T}\right)$ and $\beta_m(V) = \beta_0 \exp\!\left(-\frac{(1-\delta) q_g V}{k_B T}\right)$ (asymmetry parameter $0 < \delta < 1$). Each independent activation subunit $m(t) \in [0, 1]$ obeys the exact two-state master equation:

$$\frac{dm}{dt} = \alpha_m(V)(1 - m) - \beta_m(V) m = \frac{m_\infty(V) - m}{\tau_m(V)}, \qquad m_\infty(V) = \frac{\alpha_m(V)}{\alpha_m(V) + \beta_m(V)}, \qquad \tau_m(V) = \frac{1}{\alpha_m(V) + \beta_m(V)}.$$

Because $\alpha_m(V)$ increases exponentially upon depolarization while $\beta_m(V)$ increases upon hyperpolarization, $\tau_m(V)$ is a **bell-shaped** function of voltage that reaches its *slowest* relaxation near the half-activation voltage $V_{1/2}$ (where $\alpha_m \approx \beta_m$) and accelerates at both strongly hyperpolarized and strongly depolarized voltages. When pore opening requires $r$ independent identical activation gates ($P_O = m^r$, as in $m^3 h$ for $\text{Na}^+$ or $n^4$ for $\text{K}^+$), activation displays a sigmoidal onset delay $(1 - e^{-t/\tau_m})^r$, whereas tail-current deactivation decays exponentially $r$ times faster ($\tau_{\text{deact}} = \tau_m / r$).

## 3. Quantitative Scaling & Regime Comparison

| Excitable / Stochastic Regime | Governing Metric | Analytical Relationship | Characteristic Biophysical Scale |
| --- | --- | --- | --- |
| Passive membrane RC patch | $\tau_m = R_m C_m$ | Area-independent exponential decay | $\tau_m \approx 5\text{–}30\text{ ms}$; $C_m \approx 1\ \mu\text{F/cm}^2$ |
| Passive neurite cable | $\lambda_m = \sqrt{a R_m^{\text{spec}} / (2 R_i)}$ | Scales as $\sqrt{a}$ (myelin boosts $R_m^{\text{spec}}$) | $\lambda_m \approx 0.2\text{–}2\text{ mm}$ |
| Single-state Markov dwell | $\text{CV}_\tau = \sigma_\tau / \langle \tau \rangle = 1$ | $p_O(t) = k_c e^{-k_c t}$, $\langle \tau_O \rangle = 1/k_c$ | $\sim 0.1\text{–}50\text{ ms}$ single-channel openings |
| Low-$P_o$ noise limit | $P_o \ll 1$ | Poisson limit: $\sigma_I^2 \approx i \langle I \rangle$ | Initial slope extracts unitary $i$ |
| Midpoint noise peak | $P_o = 0.5$ | Maximum variance $\sigma_{I,\max}^2 = N i^2 / 4$ | Curvature $-1/N$ identifies channel count $N$ |
| Voltage-gated HH subunit | $\tau_m(V) = (\alpha_m + \beta_m)^{-1}$ | Bell-shaped vs. $V$; peak near $V_{1/2}$ | $\tau_m \sim 0.1\text{–}1\text{ ms}$ ($\text{Na}^+$); $\tau_n \sim 1\text{–}10\text{ ms}$ ($\text{K}^+$) |

## 4. Worked Example: Synthetic Markov Channel Kinetics & Binomial Variance

Consider a synthetic voltage-gated channel `SynthChan-7` modeled as a two-state Markov pore at fixed depolarization $V_m = -20.0\text{ mV}$ with $\alpha_m = k_o = 120.0\text{ s}^{-1}$, $\beta_m = k_c = 80.0\text{ s}^{-1}$, unitary current $i = 1.50\text{ pA}$, and patch size $N = 200$ independent channels.

1. **Steady-state open probability and HH relaxation time:**
   $$P_O = \frac{120.0}{120.0 + 80.0} = 0.600, \qquad \tau_m = \frac{1}{120.0 + 80.0} = 5.00\text{ ms}.$$
2. **Single-channel mean dwell times:** $\langle \tau_O \rangle = 1/k_c = 12.50\text{ ms}$ and $\langle \tau_C \rangle = 1/k_o = 8.33\text{ ms}$ (notice $\tau_m < \min(\langle\tau_O\rangle, \langle\tau_C\rangle)$ always holds because $\tau_m^{-1} = \langle\tau_O\rangle^{-1} + \langle\tau_C\rangle^{-1}$).
3. **Ensemble mean and binomial variance:**
   $$\langle I \rangle = 200 \times 1.50 \times 0.600 = 180.0\text{ pA}, \qquad \sigma_I^2 = 200 (1.50)^2 (0.600)(0.400) = 108.0\text{ pA}^2 \implies \sigma_I = 10.39\text{ pA}.$$

## 5. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **Missed brief events and low-pass filtering bias:** Real patch-clamp amplifiers filter at cutoff $f_c$ (dead time $t_d \approx 0.18 / f_c$). Undetected sub-millisecond flickers merge adjacent openings, inflating apparent $\langle \tau_O \rangle$ and attenuating measured $\sigma_I^2$, which systematically underestimates unitary current $i$.
- **Multi-state gating, inactivation, and modal switching:** Channels with inactivation states, burst flickers, or slow phosphorylation shifts produce multi-exponential dwell PDFs and non-stationary variance excess above the single-conductance binomial parabola.
- **Channel cooperativity and subconductance levels:** Coupled gating across clustered channels ($\text{Cov}(n_j, n_k) > 0$) inflates apparent $i$, while partial subconductance states skew noise-parabola curvature.
- **Series resistance and space-clamp error:** In extended dendrites or large currents, voltage drop $I R_{\text{series}}$ causes voltage-clamp escape and distorts $\tau_m(V)$ kinetics.

All parameters are synthetic teaching numbers with no electrophysiological recording procedure or clinical interpretation.
