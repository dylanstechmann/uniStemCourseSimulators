# Neural Population Dynamics, Wilson–Cowan E/I Balance, Oscillations & Attractor Networks

## Learning aims

Individual cortical neurons never compute in isolation: each pyramidal cell receives roughly $5{,}000\text{–}10{,}000$ recurrent excitatory and inhibitory synapses from neighboring populations, generating emergent macroscopic behaviors—tightly balanced asynchronous irregular activity, fast $30\text{–}80\ \mathrm{Hz}$ pyramidal–interneuron gamma (PING) rhythms, paradoxical responses in **inhibition-stabilized networks (ISNs)**, and persistent working-memory **attractor states**—that cannot be deduced from single-compartment Hodgkin–Huxley equations alone. Coarse-graining thousands of spiking cells into coupled population firing-rate equations yields the celebrated **Wilson–Cowan** mean-field framework, bridging cellular biophysics to network computation.

This module develops the quantitative mathematics of recurrent neural populations: coupled excitatory ($E$) and inhibitory ($I$) mean-field dynamics, steady-state E/I divisive feedback gain, $2 \times 2$ linearized Jacobian stability and Hopf oscillation frequency ($f_\gamma = \omega / (2\pi)$), the counterintuitive **paradoxical ISN response** (where exciting inhibitory interneurons causes their steady-state firing rate to *decrease* whenever recurrent excitation is strong, $w_{EE} > 1$!), and discrete **Hopfield associative-memory attractor networks** with Lyapunov energy descent and Hebbian storage capacity $P_{\max} \approx 0.138 N$.

Every connectivity weight, population time constant, and oscillation benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, making zero clinical epilepsy, seizure-prediction, psychiatric-circuit, or neuromodulation claims.

## Mean-field Wilson–Cowan E/I dynamics and balanced cortical states

Partition a local cortical microcircuit into an excitatory pyramidal population firing at mean rate $E(t)$ (with synaptic/membrane time constant $\tau_E$) and an inhibitory GABAergic interneuron population firing at mean rate $I(t)$ (time constant $\tau_I$). With synaptic coupling strengths $w_{EE}$ ($E \to E$ recurrent self-excitation), $w_{EI}$ ($I \to E$ feedback inhibition), $w_{IE}$ ($E \to I$ excitatory recruitment of interneurons), $w_{II}$ ($I \to I$ mutual inhibition), and external drives $h_E, h_I$, the nonlinear Wilson–Cowan equations read:

$$
\tau_E \frac{dE}{dt} = -E + \Phi_E\!\left(w_{EE} E - w_{EI} I + h_E\right), \qquad \tau_I \frac{dI}{dt} = -I + \Phi_I\!\left(w_{IE} E - w_{II} I + h_I\right),
$$

where $\Phi_E, \Phi_I$ are monotone threshold-linear or sigmoidal firing-rate transfer functions. Operating in the active supra-threshold linear regime ($\Phi(u) = u$ for $u > 0$) exposes the exact algebraic architecture of cortical E/I feedback!

## Derivation: steady-state gain, paradoxical ISN shift, PING gamma & Hopfield capacity

### 1. Linearized steady-state E/I balance and paradoxical ISN response

Setting $dE/dt = dI/dt = 0$ in the active linear regime yields a $2 \times 2$ linear algebraic system for $(E^*, I^*)$:

$$
(1 - w_{EE})\,E^* + w_{EI}\,I^* = h_E, \qquad -w_{IE}\,E^* + (1 + w_{II})\,I^* = h_I.
$$

Define the feedback determinant $\Delta_{\mathrm{EI}} = (1 - w_{EE})(1 + w_{II}) + w_{EI} w_{IE}$. Dynamic stability requires $\Delta_{\mathrm{EI}} > 0$ (strong enough negative E–I feedback loop $w_{EI} w_{IE}$ to overcome any unstable recurrent self-excitation $w_{EE} > 1$). Inverting the $2 \times 2$ matrix immediately gives the exact steady-state responses:

$$
E^* = \frac{(1 + w_{II})\,h_E - w_{EI}\,h_I}{\Delta_{\mathrm{EI}}}, \qquad I^* = \frac{w_{IE}\,h_E + (1 - w_{EE})\,h_I}{\Delta_{\mathrm{EI}}}.
$$

Now inspect two remarkable special cases!
- **Case A (Pure excitatory drive $h_I = 0$, $w_{II} = 0$):** Steady excitatory rate follows exact divisive feedback gain:
  $$
  E^* = \frac{h_E}{1 - w_{EE} + w_{EI} w_{IE}}.
  $$
  Notice how increasing recurrent self-excitation $w_{EE}$ amplifies gain, while strengthening inhibitory feedback $w_{EI} w_{IE}$ stabilizes and compresses gain!
- **Case B (Paradoxical Inhibition-Stabilized Network, ISN, $w_{EE} > 1$):** Suppose the excitatory subnetwork is so strongly recurrent ($w_{EE} > 1$) that it would explode exponentially if inhibition were frozen—it remains stable *only* because fast feedback inhibition keeps $\Delta_{\mathrm{EI}} > 0$. Now apply an extra tonic depolarizing current $\Delta h_I > 0$ directly onto the inhibitory interneurons! Look at the exact sensitivity $\partial I^* / \partial h_I$:
  $$
  \Delta I^* = \frac{1 - w_{EE}}{\Delta_{\mathrm{EI}}}\,\Delta h_I < 0 \qquad \text{whenever } w_{EE} > 1!
  $$
  Exciting the inhibitory neurons makes them fire **less** at the new steady state! Physically, the extra inhibitory drive first suppresses $E^*$; because $w_{EE} > 1$, the loss of recurrent $E \to E$ amplification drops $E^*$ so steeply that total $E \to I$ excitatory input onto interneurons falls by *more* than $\Delta h_I$, pulling $I^*$ strictly downward! That paradoxical response is the gold-standard experimental signature proving mammalian visual and somatosensory cortex operate in the ISN regime.

### 2. Jacobian eigenvalues, stability boundary & PING gamma oscillation frequency

The linearized Jacobian of the coupled $(E, I)$ ODE system equals:

$$
\mathbf{J} = \begin{bmatrix} \dfrac{w_{EE} - 1}{\tau_E} & -\dfrac{w_{EI}}{\tau_E} \\[8pt] \dfrac{w_{IE}}{\tau_I} & -\dfrac{1 + w_{II}}{\tau_I} \end{bmatrix},
$$

with trace and determinant:

$$
\mathrm{tr}(\mathbf{J}) = \frac{w_{EE} - 1}{\tau_E} - \frac{1 + w_{II}}{\tau_I}, \qquad \det(\mathbf{J}) = \frac{(1 - w_{EE})(1 + w_{II}) + w_{EI} w_{IE}}{\tau_E \tau_I}.
$$

Local stability requires $\mathrm{tr}(\mathbf{J}) < 0$ AND $\det(\mathbf{J}) > 0$. For equal time constants ($\tau_E = \tau_I = \tau$), stability sets the strict Hopf self-excitation ceiling $w_{EE} < 2 + w_{II}$. Right at the **Andronov–Hopf boundary** ($\mathrm{tr}(\mathbf{J}) = 0$, $\det(\mathbf{J}) > 0$), eigenvalues become purely imaginary $\lambda = \pm i\omega$, launching sustained E–I oscillations (the mean-field **PING gamma rhythm**) at angular frequency $\omega = \sqrt{\det(\mathbf{J})}$ and ordinary frequency:

$$
f_\gamma = \frac{\omega}{2\pi} = \frac{\sqrt{\det(\mathbf{J})}}{2\pi}.
$$

Notice also the vital role of inhibitory speed $\tau_I$: if inhibition lags too slowly ($\tau_I$ increases relative to $\tau_E$), $(1 + w_{II})/\tau_I$ shrinks, pushing $\mathrm{tr}(\mathbf{J})$ positive and destabilizing a steady balanced network into large-amplitude synchronous oscillations!

### 3. Hopfield associative-memory attractor networks

Symmetric recurrent excitatory networks ($\mathbf{W} = \mathbf{W}^\top$, zero self-coupling) with binary states $s_i \in \{-1, +1\}$ store $P$ uncorrelated random patterns $\{\boldsymbol{\xi}^\mu\}_{\mu=1}^P$ via outer-product Hebbian weights $W_{ij} = \frac{1}{N}\sum_{\mu=1}^P \xi_i^\mu \xi_j^\mu$ ($i \neq j$). Asynchronous updates $s_i \leftarrow \mathrm{sgn}\bigl(\sum_j W_{ij} s_j\bigr)$ monotonically decrease the **Lyapunov energy function** $H(\mathbf{s}) = -\frac{1}{2}\sum_{i \neq j} W_{ij} s_i s_j$, pulling corrupted cues cleanly into the nearest stored memory basin! Signal-to-crosstalk analysis (Amit, Gutfreund, and Sompolinsky's replica solution) establishes the sharp retrieval **phase transition capacity**:

$$
P_{\max} = \alpha_c\,N \approx 0.138\,N,
$$

above which pattern-overlap crosstalk overwhelms every memory basin in a catastrophic blackout!

## Fully worked example

Evaluate five synthetic neural-population and attractor benchmarks:

1. **Wilson–Cowan steady-state E/I gain ($w_{EI} = 1.200$, $w_{IE} = 1.000$, $w_{II} = 0$, $h_E = 16.0\ \mathrm{Hz}$, $h_I = 0$) at $w_{EE} = 0.600$ vs. $w_{EE} = 1.200$:**
   At $w_{EE} = 0.600$:
   $$
   E^* = \frac{16.0}{1 - 0.600 + (1.200)(1.000)} = \frac{16.0}{1.600} = 10.00\ \mathrm{Hz}.
   $$
   Strengthening self-excitation into the ISN regime ($w_{EE} = 1.200$) boosts gain to $E^* = 16.0 / (1 - 1.200 + 1.200) = 16.00\ \mathrm{Hz}$.

2. **Hopf-onset E/I gamma oscillation frequency ($\tau_E = \tau_I = 0.0100\ \mathrm{s}$, $w_{EE} = 2.00$, $w_{II} = 0.00$, $w_{EI} w_{IE} = 7.25$):**
   Trace equals $(1.00 - 1.00)/0.0100 = 0$, and determinant equals:
   $$
   \det(\mathbf{J}) = \frac{(-1.00)(1.00) + 7.25}{(0.0100)^2} = \frac{6.25}{1.00 \times 10^{-4}} = 62{,}500\ \mathrm{s}^{-2},
   $$
   giving $\omega = \sqrt{62{,}500} = 250.0\ \mathrm{rad/s}$ and gamma frequency:
   $$
   f_\gamma = \frac{250.0}{2\pi} = 39.79\ \mathrm{Hz}.
   $$

3. **Paradoxical ISN inhibitory shift ($w_{EE} = 1.50$, $w_{EI} = 1.00$, $w_{IE} = 1.00$, $w_{II} = 0.00$, $\Delta h_I = +5.0\ \mathrm{Hz}$):**
   Determinant $\Delta_{\mathrm{EI}} = (1 - 1.50)(1) + 1.00 = +0.500 > 0$, yielding:
   $$
   \Delta I^* = \frac{(1 - 1.50)(+5.0\ \mathrm{Hz})}{0.500} = \frac{-2.50}{0.500} = -5.00\ \mathrm{Hz}!
   $$

4. **Hopfield associative-memory storage capacity ($N = 1000$ binary neurons):**
   $$
   P_{\max} = (0.138)(1000) = 138.0\ \text{patterns}.
   $$

5. **Hopf self-excitation stability ceiling audit ($\tau_E = \tau_I = 10.0\ \mathrm{ms}$, $w_{II} = 0.500$):**
   Setting $\mathrm{tr}(\mathbf{J}) = (w_{EE} - 1 - 1 - 0.500)/\tau = 0$ fixes the critical instability threshold at $w_{EE,\mathrm{crit}} = 2.500$.

## Regimes and model breakdown

Mean-field rate models and symmetric Hopfield attractors idealize four biological features:

- **Asynchronous irregular spiking fluctuations:** Wilson–Cowan rate equations average out spike-timing correlations and refractory dynamics; capturing high-CV asynchronous balanced states requires spiking E/I networks with large $1/\sqrt{K}$ synaptic scaling (van Vreeswijk–Sompolinsky balance) or Fokker–Planck population density solvers.
- **Synaptic conduction delays:** Explicit axonal and GABAergic rise delays ($d \sim 1\text{–}4\ \mathrm{ms}$) introduce infinite-dimensional delay-differential instabilities that generate beta/gamma rhythms even when the zero-delay Jacobian stays strictly stable.
- **Dale's Law & asymmetric cortical wiring:** Standard Hopfield weights allow any neuron to be simultaneously excitatory onto one target and inhibitory onto another ($W_{ij} = W_{ji}$), violating Dale's Law; realistic cortical attractors split excitatory and inhibitory pools with asymmetric connectivity that supports non-normal transient amplification and sequential trajectories rather than static point attractors alone.
- **Continuous bump attractors & drift:** Head-direction and spatial working-memory ring attractors store continuous angles on a neutral manifold—making them exquisitely sensitive to tiny weight heterogeneities or synaptic noise that cause stored memories to diffuse over seconds!

All population weights, oscillation frequencies, and attractor capacities in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurology or medical-device claims.
