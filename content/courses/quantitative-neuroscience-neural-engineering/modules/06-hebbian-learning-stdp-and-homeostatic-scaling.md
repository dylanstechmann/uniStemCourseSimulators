# Hebbian Learning, Spike-Timing-Dependent Plasticity (STDP) & Homeostatic Scaling

## Learning aims

Synaptic weights are not static wiring resistors: neural circuits sculpt receptive fields, store associative memories, and adapt to changing sensory statistics by modifying synaptic efficacies across timescales spanning seconds to days. In 1949, Donald Hebb postulated that persistent causal co-activation of a presynaptic neuron and its postsynaptic target strengthens their connecting synapse. Yet the moment one translates Hebb's verbal postulate into an unconstrained differential equation ($\dot{w} = \eta x y$), a fatal dynamical instability emerges: positive feedback drives every active weight either to infinity or to zero! Real cortical networks therefore pair correlation-sensitive **Hebbian and spike-timing-dependent plasticity (STDP)** with explicit stabilizing mechanisms—**Oja weight normalization**, **Bienenstock–Cooper–Munro (BCM) sliding thresholds**, asymmetric **LTD-biased STDP windows**, and slow **multiplicative homeostatic synaptic scaling**.

This module constructs the mathematical machinery of activity-dependent synaptic plasticity: pairwise exponential **STDP kernels** for causal pre-before-post long-term potentiation (LTP, $\Delta t > 0$) versus acausal post-before-pre long-term depression (LTD, $\Delta t < 0$), net uncorrelated Poisson drift integrals ($I_{\mathrm{STDP}} = A_+ \tau_+ - A_- \tau_-$), **Oja's normalized Hebbian rule** and its extraction of the principal covariance eigenvector with exact weight norm $\|\mathbf{w}\| = 1/\sqrt{\alpha}$, the **BCM metaplasticity rule** with sliding threshold $\theta_M = \langle y^2 \rangle / y_0$, and **multiplicative homeostatic scaling** that restores target firing rates while preserving relative learned synaptic weight ratios.

Every STDP amplitude, plasticity time constant, and synaptic-scaling benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, making zero clinical neurorehabilitation, neuromodulation, or psychiatric-therapy claims.

## Why naive Hebbian correlation explodes—and how stability is restored

Consider a linear firing-rate neuron $y = \mathbf{w}^\top \mathbf{x}$ driven by zero-mean stationary input vectors $\mathbf{x}$ with symmetric positive-semidefinite covariance matrix $\mathbf{C} = \langle \mathbf{x}\mathbf{x}^\top \rangle$. Under basic correlation-based Hebbian plasticity:

$$
\tau_w \frac{d\mathbf{w}}{dt} = \langle y\,\mathbf{x} \rangle = \langle \mathbf{x}\mathbf{x}^\top \rangle \mathbf{w} = \mathbf{C}\mathbf{w}.
$$

Expanding $\mathbf{w}(t)$ in the orthonormal eigenvectors $\{\mathbf{u}_k\}$ of $\mathbf{C}$ (with nonnegative eigenvalues $\lambda_1 \ge \lambda_2 \ge \dots \ge 0$) yields exact exponential growth along every eigenmode:

$$
\mathbf{w}(t) = \sum_k c_k\,\exp\!\left(\frac{\lambda_k t}{\tau_w}\right)\mathbf{u}_k.
$$

Although the weight vector aligns progressively with the **principal component** $\mathbf{u}_1$ (maximizing output variance $\langle y^2 \rangle$), its norm $\|\mathbf{w}(t)\| \sim e^{\lambda_1 t / \tau_w} \to \infty$ diverges without bound! Left unchecked, unconstrained Hebbian positive feedback would saturate every synapse at its biological ceiling, erasing input selectivity and triggering runaway epileptic synchrony. Computational neuroscience resolves this runaway instability through four complementary mathematical rules.

## Derivation: STDP kernels, Oja normalization, BCM sliding threshold & multiplicative scaling

### 1. Pairwise asymmetric Spike-Timing-Dependent Plasticity (STDP)

At many excitatory cortical and hippocampal synapses, weight updates depend sharply on millisecond-scale spike timing $\Delta t = t_{\mathrm{post}} - t_{\mathrm{pre}}$—biophysically mediated by postsynaptic NMDA $\mathrm{Ca}^{2+}$ influx (large brief spike during causal pre-before-post pairing driving CaMKII phosphorylation/LTP, versus modest prolonged tail during post-before-pre pairing driving calcineurin/LTD):

$$
\Delta w(\Delta t) = \begin{cases}
+A_+ \exp(-\Delta t / \tau_+), & \Delta t > 0 \quad (\text{pre before post: LTP}), \\
-A_- \exp(+\Delta t / \tau_-), & \Delta t < 0 \quad (\text{post before pre: LTD}).
\end{cases}
$$

What happens when a synapse receives uncorrelated stationary Poisson presynaptic and postsynaptic spike trains at rates $r_{\mathrm{pre}}$ and $r_{\mathrm{post}}$? All time lags $\Delta t \in (-\infty, +\infty)$ occur with uniform joint density $r_{\mathrm{pre}} r_{\mathrm{post}}$, so the expected rate of synaptic drift integrates directly over the kernel area:

$$
\left\langle \frac{dw}{dt} \right\rangle_{\mathrm{uncorr}} = r_{\mathrm{pre}}\,r_{\mathrm{post}} \int_{-\infty}^{\infty} \Delta w(\Delta t)\,d(\Delta t) = r_{\mathrm{pre}}\,r_{\mathrm{post}}\bigl(A_+ \tau_+ - A_- \tau_-\bigr).
$$

Define the **net STDP window integral** $I_{\mathrm{STDP}} = A_+ \tau_+ - A_- \tau_-$. When the LTD integral slightly outweighs the LTP integral ($A_- \tau_- > A_+ \tau_+$, so $I_{\mathrm{STDP}} < 0$), uncorrelated noise spikes automatically depress weak or uninformative synapses while strongly correlated causal inputs overcome the negative drift to survive—creating natural synaptic competition without external supervision!

### 2. Oja's normalized Hebbian learning rule

Expanding simple multiplicative weight-vector renormalization $\|\mathbf{w}(t + \Delta t)\| = 1$ to first order in learning rate $\eta$ yields **Oja's local learning rule** (requiring only local pre-activity $x_j$, post-activity $y$, and synapse weight $w_j$):

$$
\tau_w \frac{d\mathbf{w}}{dt} = y\,\mathbf{x} - \alpha\,y^2\,\mathbf{w}, \qquad \alpha > 0.
$$

Take the dot product of both sides with $\mathbf{w}$ and recognize that $\frac{1}{2}\frac{d}{dt}\|\mathbf{w}\|^2 = \mathbf{w}^\top \dot{\mathbf{w}}$ while $\mathbf{w}^\top \mathbf{x} = y$:

$$
\frac{\tau_w}{2}\frac{d\|\mathbf{w}\|^2}{dt} = y^2\bigl(1 - \alpha\,\|\mathbf{w}\|^2\bigr).
$$

Whenever postsynaptic activity is nonzero ($y^2 > 0$), $\|\mathbf{w}\|^2$ relaxes globally and monotonically to the exact stable equilibrium norm:

$$
\|\mathbf{w}\|_{\mathrm{eq}}^2 = \frac{1}{\alpha} \implies \|\mathbf{w}\|_{\mathrm{eq}} = \frac{1}{\sqrt{\alpha}},
$$

while simultaneously aligning $\mathbf{w}$ strictly with the principal eigenvector $\mathbf{u}_1$ of input covariance $\mathbf{C}$!

### 3. Bienenstock–Cooper–Munro (BCM) metaplasticity rule

An alternative stabilization strategy keeps synaptic weights bounded by letting the boundary between LTD and LTP—the **modification threshold** $\theta_M$—slide superlinearly as a function of recent time-averaged postsynaptic activity:

$$
\frac{dw_j}{dt} = \eta\,x_j\,y\,(y - \theta_M), \qquad \theta_M = \frac{\langle y^2 \rangle}{y_0},
$$

where $y_0$ is the neuron's target firing rate. When postsynaptic rate $y$ sits below $\theta_M$, active inputs undergo LTD ($dw_j/dt < 0$); when $y > \theta_M$, they undergo LTP. Crucially, if sustained strong stimulation drives $\langle y^2 \rangle$ above $y_0^2$, then $\theta_M$ rises **quadratically** faster than $\langle y \rangle$, shrinking the LTP zone and pulling firing rate cleanly back toward $y_0$!

### 4. Multiplicative homeostatic synaptic scaling

Over hours to days (slowly enough not to erase rapid Hebbian memory encoding), neurons monitor cytosolic $\mathrm{Ca}^{2+}$ as a proxy for average firing rate and adjust all excitatory synaptic AMPA receptor densities globally by one **common multiplicative scalar** $s > 0$:

$$
w_j^{\mathrm{new}} = s\,w_j^{\mathrm{old}}, \qquad \frac{w_i^{\mathrm{new}}}{w_j^{\mathrm{new}}} = \frac{s\,w_i^{\mathrm{old}}}{s\,w_j^{\mathrm{old}}} = \frac{w_i^{\mathrm{old}}}{w_j^{\mathrm{old}}}.
$$

By contrast, an **additive** homeostatic shift ($w_j + \Delta$) would distort ratios between weak and strong synapses (flattening relative memory contrast during upscaling or driving weak synapses to zero during downscaling). Multiplicative scaling restores firing-rate homeostasis while leaving relative synaptic contrast invariant!

## Fully worked example

Evaluate five synthetic synaptic-plasticity benchmarks:

1. **Pairwise STDP LTP weight change ($A_+ = 1.20\%$, $\tau_+ = 20.0\ \mathrm{ms}$) at $\Delta t = +10.0\ \mathrm{ms}$ vs. $+30.0\ \mathrm{ms}$:**
   At $\Delta t = +10.0\ \mathrm{ms}$:
   $$
   \Delta w_+(10.0\ \mathrm{ms}) = (1.20\%)\exp\!\left(-\frac{10.0}{20.0}\right) = (1.20\%)(0.60653) = 0.7278\%.
   $$
   Widening lag to $\Delta t = +30.0\ \mathrm{ms}$ reduces potentiation exponentially to:
   $$
   \Delta w_+(30.0\ \mathrm{ms}) = (1.20\%)\exp(-1.50) = (1.20\%)(0.22313) = 0.2678\%.
   $$

2. **Net STDP uncorrelated drift integral ($A_+ = 0.0100$, $\tau_+ = 20.0\ \mathrm{ms}$; $A_- = 0.0120$, $\tau_- = 25.0\ \mathrm{ms}$):**
   $$
   I_{\mathrm{STDP}} = A_+ \tau_+ - A_- \tau_- = (0.0100)(20.0) - (0.0120)(25.0) = 0.200 - 0.300 = -0.1000\ \mathrm{ms}.
   $$
   Because $I_{\mathrm{STDP}} < 0$, uncorrelated background spikes induce gentle net depression that prevents runaway weight saturation!

3. **Oja steady-state Euclidean weight norm ($\alpha = 0.250$):**
   $$
   \|\mathbf{w}\|_{\mathrm{eq}} = \frac{1}{\sqrt{0.250}} = 2.000.
   $$

4. **BCM sliding modification threshold ($y_0 = 10.0\ \mathrm{Hz}$, elevated recent mean-squared rate $\langle y^2 \rangle = 225.0\ \mathrm{Hz}^2$):**
   $$
   \theta_M = \frac{225.0\ \mathrm{Hz}^2}{10.0\ \mathrm{Hz}} = 22.50\ \mathrm{Hz},
   $$
   raising the LTP crossover well above the neuron's $15\ \mathrm{Hz}$ RMS rate so net synaptic efficacy down-regulates safely!

5. **Multiplicative homeostatic scaling audit:**
   Three synapses $(w_1, w_2, w_3) = (0.40, 0.80, 1.20)$ (ratios $1 : 2 : 3$) undergo $s = 1.60$ multiplicative upscaling after chronic sensory deprivation, mapping to $(0.64, 1.28, 1.92)$—the strongest weight becomes $1.920$ while relative contrast remains strictly $0.64 : 1.28 : 1.92 = 1 : 2 : 3$!

## Regimes and model breakdown

Four physiological regimes extend simple pairwise STDP and rate-based plasticity rules:

- **Triplet and frequency-dependent STDP:** Pairwise exponential STDP fails to capture high-frequency burst pairing: at $40\text{–}50\ \mathrm{Hz}$, even post-before-pre pairings produce net LTP because overlapping calcium transients accumulate nonlinearly—captured by triplet-STDP or calcium-based plasticity rules.
- **Neuromodulatory three-factor eligibility traces:** Reward-driven cortical and striatal learning rarely alters synapses purely from local pre/post spikes; instead, STDP sets a decaying biochemical **eligibility trace** (lasting seconds) that converts into lasting weight change only when gated by a third neuromodulatory factor (such as dopamine, acetylcholine, or norepinephrine).
- **Additive vs. multiplicative STDP weight dependence:** Purely additive STDP drives synaptic weights into a bimodal distribution piled up against hard bounds $0$ and $w_{\max}$, whereas weight-dependent multiplicative depression ($A_-(w) \propto w$) produces realistic unimodal log-normal cortical weight distributions!
- **Timescale collision in homeostatic scaling:** If homeostatic scaling runs too fast (comparable to STDP induction), it fights and erases newly encoded correlations; stable biological learning requires a clean separation of timescales ($\tau_{\mathrm{homeo}} \gg \tau_{\mathrm{STDP}}$).

All STDP windows, Oja/BCM parameters, and homeostatic benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurology or medical-device claims.
