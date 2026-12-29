# Hodgkin–Huxley Voltage-Gated Conductances, Threshold & Refractory Dynamics

## Learning aims

Passive cable attenuation alone would extinguish any neural signal within a few millimeters—far too short to carry motor commands down a meter-long spinal axon or coordinate cortical hemispheres. Nervous systems defeat passive decay through **active excitability**: embedding voltage-gated ion channels whose conductance switches nonlinearly over sub-millisecond timescales in response to membrane depolarization, converting stored electrochemical ion gradients into self-regenerating, all-or-none **action potentials**. In 1952, Alan Hodgkin and Andrew Huxley used voltage-clamp recordings from the squid giant axon to construct the four-dimensional nonlinear dynamical system that remains the cornerstone of quantitative cellular neuroscience.

This module develops the Hodgkin–Huxley conductance-based formalism in quantitative detail: two-state Markov gating kinetics for sodium activation ($m$), sodium inactivation ($h$), and delayed-rectifier potassium activation ($n$), steady-state sigmoids $x_\infty(V)$ and voltage-dependent time constants $\tau_x(V)$, ionic current density and action-potential upstroke velocity $dV/dt = -I_{\mathrm{ion}}/C_m$, $Q_{10}$ temperature acceleration of channel gating rates, and the biophysical separation between the **absolute refractory period** (driven by sodium $h$-gate inactivation) and the **relative refractory period** (driven by slow residual $n^4$ potassium conductance and hyperpolarizing afterpotentials), including post-inhibitory **anode-break excitation**.

Every rate constant, conductance density, and numerical benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, conferring zero clinical electrophysiology, epilepsy/cardiac channelopathy, or medical-device claims.

## Mechanistic choreography of the action potential

An action potential emerges from a precise separation of timescales among three independent voltage-sensitive gating processes:

1. **Fast positive feedback ($m^3$, $\tau_m \sim 0.1\text{–}0.3\ \mathrm{ms}$):** When a depolarizing stimulus nudges $V_m$ past spike threshold (typically $-55$ to $-50\ \mathrm{mV}$), inward sodium current $\bar{g}_{Na} m^3 h (V - E_{Na})$ surpasses outward potassium plus leak currents. Net inward current depolarizes $V_m$ further, opening still more $m$ gates explosively and driving $V_m$ rapidly upward toward $E_{Na} \approx +50\ \mathrm{mV}$.
2. **Delayed negative feedback via sodium inactivation ($h$, $\tau_h \sim 1\text{–}3\ \mathrm{ms}$) and potassium activation ($n^4$, $\tau_n \sim 1\text{–}5\ \mathrm{ms}$):** At depolarized potentials near $+30\ \mathrm{mV}$, two slower restorative mechanisms engage: $h \to 0$ plugs open sodium channels from the intracellular side, halting inward $\mathrm{Na}^+$ drive, while $n \to 1$ opens delayed-rectifier $\mathrm{K}^+$ channels, unleashing powerful outward potassium current that repolarizes $V_m$ rapidly back down past $V_{\mathrm{rest}}$ toward $E_K \approx -90\ \mathrm{mV}$ (the hyperpolarizing afterpotential).
3. **Refractory recovery:** Immediately after repolarization, $h$ remains close to zero—no matter how large a second stimulus is applied, too few activatable sodium channels exist to regenerate a spike (**absolute refractory period**, setting a hard upper ceiling on firing rate and enforcing unidirectional axonal propagation!). Once $h$ recovers partially while $n^4$ remains elevated above its resting baseline, a stronger-than-normal stimulus can trigger a spike (**relative refractory period**).

## Derivation: Markov gating ODEs, conductances, upstroke dynamics & $Q_{10}$ scaling

### 1. First-order two-state gating kinetics

Model each independent molecular gating subunit $x \in \{m, h, n\}$ as switching stochastically between closed ($1 - x$) and open ($x$) conformations with voltage-dependent forward opening rate $\alpha_x(V)$ and reverse closing rate $\beta_x(V)$ (units $\mathrm{ms}^{-1}$):

$$
\frac{dx}{dt} = \alpha_x(V)(1 - x) - \beta_x(V)\,x = \frac{x_\infty(V) - x}{\tau_x(V)},
$$

where algebraic rearrangement defines the steady-state open probability $x_\infty(V)$ and exponential relaxation time constant $\tau_x(V)$:

$$
x_\infty(V) = \frac{\alpha_x(V)}{\alpha_x(V) + \beta_x(V)}, \qquad \tau_x(V) = \frac{1}{\alpha_x(V) + \beta_x(V)}.
$$

Under a rectangular voltage-clamp step from holding potential $V_0$ to command potential $V_c$, $\alpha_x(V_c)$ and $\beta_x(V_c)$ stay constant, yielding exact single-exponential relaxation $x(t) = x_\infty(V_c) + (x_0 - x_\infty(V_c))\exp(-t/\tau_x(V_c))$. Requiring three independent activation subunits and one inactivation gate for a sodium channel gives $g_{Na} = \bar{g}_{Na}\,m^3 h$, while four independent potassium subunits give $g_K = \bar{g}_K\,n^4$ (the fourth power explains the characteristic S-shaped sigmoidal delay at the onset of outward $\mathrm{K}^+$ current!).

### 2. Full four-variable Hodgkin–Huxley membrane equation

Summing capacitive displacement current with sodium, potassium, and passive Ohmic leak currents across unit membrane area gives:

$$
C_m \frac{dV}{dt} = I_{\mathrm{ext}} - \bar{g}_{Na}\,m^3 h\,(V - E_{Na}) - \bar{g}_K\,n^4\,(V - E_K) - g_L\,(V - E_L).
$$

Notice sign conventions carefully! By physiological convention, **inward positive-ion flux** (such as $\mathrm{Na}^+$ entering the cell when $V < E_{Na}$) is a **negative ionic current** ($I_{Na} < 0$), which produces a **positive voltage derivative** $dV/dt = -I_{\mathrm{ion}}/C_m > 0$ (depolarization!). Conversely, outward $\mathrm{K}^+$ flux ($V > E_K$) yields $I_K > 0$ and hyperpolarizing $dV/dt < 0$. With $C_m = 1.00\ \mu\mathrm{F/cm^2} = 1.00\ \mu\mathrm{A\cdot s/(V\cdot cm^2)}$ and $I_{\mathrm{ion}}$ in $\mu\mathrm{A/cm^2}$, the ratio $-I_{\mathrm{ion}}/C_m$ evaluates numerically in $\mathrm{V/s} \equiv \mathrm{mV/ms}$!

### 3. Temperature acceleration ($Q_{10}$) of channel gating

Because conformational transitions in channel proteins cross Eyring free-energy barriers, raising temperature from reference $T_0$ (Hodgkin and Huxley's classic $6.3^\circ\mathrm{C}$) to operating temperature $T$ multiplies all gating transition rates $\alpha_x, \beta_x$ by the temperature factor $\phi(T)$:

$$
\phi(T) = Q_{10}^{(T - T_0)/10}, \qquad \tau_x(V, T) = \frac{\tau_x(V, T_0)}{\phi(T)},
$$

where $Q_{10} \approx 3.0$ for typical voltage-gated channel kinetics! Notice an elegant consequence: because both $\alpha_x$ and $\beta_x$ multiply by the same $\phi(T)$, steady-state probabilities $x_\infty(V)$ stay nearly invariant while all time constants $\tau_x$ shrink by $\phi(T)$. Warming therefore sharpens action potentials dramatically—reducing the temporal overlap between inward $\mathrm{Na}^+$ and outward $\mathrm{K}^+$ currents and **cutting metabolic ATP cost per spike** severalfold! (Push temperature too high, however, and rapid $h$ inactivation overtakes $m$ activation, causing heat-induced conduction block!)

## Fully worked example

Evaluate five synthetic Hodgkin–Huxley quantitative benchmarks ($C_m = 1.00\ \mu\mathrm{F/cm^2}$, $\bar{g}_{Na} = 120.0\ \mathrm{mA/(V\cdot cm^2)}$):

1. **Steady-state sodium activation $m_\infty$ across two clamp steps:**
   At an intermediate depolarization step where $\alpha_m = 3.20\ \mathrm{ms}^{-1}$ and $\beta_m = 0.800\ \mathrm{ms}^{-1}$:
   $$
   m_\infty = 100\,\frac{3.20}{3.20 + 0.800} = 100\,\frac{3.20}{4.00} = 80.00\%.
   $$
   At a stronger depolarizing step where $\alpha_m = 5.70\ \mathrm{ms}^{-1}$ and $\beta_m = 0.300\ \mathrm{ms}^{-1}$:
   $$
   m_\infty = 100\,\frac{5.70}{5.70 + 0.300} = 100\,\frac{5.70}{6.00} = 95.00\%.
   $$

2. **Delayed-rectifier potassium gating time constant $\tau_n$ ($\alpha_n = 0.160\ \mathrm{ms}^{-1}$, $\beta_n = 0.090\ \mathrm{ms}^{-1}$):**
   $$
   \tau_n = \frac{1}{0.160 + 0.090} = \frac{1}{0.250\ \mathrm{ms}^{-1}} = 4.000\ \mathrm{ms}.
   $$

3. **Inward sodium current density magnitude $|I_{Na}|$ ($\bar{g}_{Na} = 120.0\ \mathrm{mA/(V\cdot cm^2)}$, $m = 0.800$, $h = 0.500$, $V = -20.0\ \mathrm{mV}$, $E_{Na} = +50.0\ \mathrm{mV}$):**
   First compute open-channel fraction $m^3 h = (0.800)^3(0.500) = (0.512)(0.500) = 0.256$, active conductance $g_{Na} = 120.0 \times 0.256 = 30.72\ \mathrm{mA/(V\cdot cm^2)}$, and driving force $|V - E_{Na}| = 70.0\ \mathrm{mV} = 0.0700\ \mathrm{V}$:
   $$
   |I_{Na}| = \left(30.72\ \frac{\mathrm{mA}}{\mathrm{V\cdot cm^2}}\right)(0.0700\ \mathrm{V}) = 2.1504\ \mathrm{mA/cm^2} = 2150.4\ \mu\mathrm{A/cm^2}.
   $$

4. **Action-potential upstroke rate $dV/dt$ ($I_{\mathrm{ion}} = -320.0\ \mu\mathrm{A/cm^2}$, $C_m = 1.00\ \mu\mathrm{F/cm^2}$):**
   $$
   \frac{dV}{dt} = -\frac{-320.0\ \mu\mathrm{A/cm^2}}{1.00\ \mu\mathrm{A\cdot s/(V\cdot cm^2)}} = 320.0\ \mathrm{V/s} = 320.0\ \mathrm{mV/ms}.
   $$

5. **$Q_{10}$ temperature speedup audit ($\Delta T = +10.0\ \mathrm{K}$ from $6.3^\circ\mathrm{C}$ to $16.3^\circ\mathrm{C}$, $Q_{10} = 3.00$, baseline $\tau_n = 4.50\ \mathrm{ms}$):**
   Since $\phi = 3.00^{10/10} = 3.00$, all rate constants triple and the potassium relaxation constant drops threefold:
   $$
   \tau_n(16.3^\circ\mathrm{C}) = \frac{4.50\ \mathrm{ms}}{3.00} = 1.500\ \mathrm{ms},
   $$
   shortening action-potential width and shrinking wasteful $\mathrm{Na}^+/\mathrm{K}^+$ current overlap!

## Regimes and model breakdown

While the four-variable squid-axon Hodgkin–Huxley model captures action-potential genesis brilliantly, mammalian central neurons exhibit richer biophysical regimes where the classic formulation must be extended:

- **Additional mammalian conductances:** Cortical, thalamic, and hippocampal neurons express low-threshold T-type $\mathrm{Ca}^{2+}$ channels (rebound bursting), slow A-type and M-type $\mathrm{K}^+$ currents (spike-frequency adaptation), and hyperpolarization-activated cyclic-nucleotide-gated $I_h$ currents (pacemaker sag) that transform firing patterns well beyond simple repetitive spiking.
- **Channel noise in fine unmyelinated axons:** Deterministic Hodgkin–Huxley ODEs assume thousands of channels per patch so stochastic fluctuations average out. In sub-micron axons ($d < 0.2\ \mu\mathrm{m}$), individual stochastic $\mathrm{Na}^+$ channel openings can trigger spontaneous ectopic spikes or jitter spike timing significantly—forcing discrete-state Markov Monte Carlo simulations.
- **No sharp fixed voltage threshold:** Contrary to simple integrate-and-fire cartoons, Hodgkin–Huxley threshold is a dynamic manifold in $(V, m, h, n)$ space: slow ramp currents allow $h$ to inactivate and $n$ to rise ahead of $V$, raising effective threshold (**accommodation**), whereas prolonged hyperpolarization removes resting $h$ inactivation and lowers $n$, enabling a rebound spike upon release (**anode-break excitation**)!
- **Metabolic ion-accumulation drift:** Standard Hodgkin–Huxley holds $E_{Na}$ and $E_K$ fixed; during sustained high-frequency bursts or impaired mitochondrial ATP delivery (Module 12), intracellular $\mathrm{Na}^+$ accumulation and extracellular $\mathrm{K}^+$ buildup shift reversal potentials and can induce depolarization block.

All kinetic rates, conductances, and benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical electrophysiology or medical-device claims.
