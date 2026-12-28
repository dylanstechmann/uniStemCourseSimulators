# Passive Cable Theory, Length Constant $\lambda$, Time Constant $\tau_m$ & Dendritic Attenuation

## Learning aims

Neurons are rarely compact isopotential spheres: cortical pyramidal cells, Purkinje neurons, and spinal motoneurons extend intricate dendritic arbors hundreds to thousands of micrometers long alongside meter-scale axons. Whenever an excitatory synapse injects current into a distal apical dendrite, that current faces a continuous spatial competition at every micrometer of membrane: it can either flow axially down the conductive cytoplasm toward the soma (resisted by cytoplasmic axial resistivity $R_i$) or leak radially back out across the plasma membrane (governed by specific membrane resistance $R_m$ and capacitance $C_m$). Passive cable theory—originally formulated by Lord Kelvin for transatlantic telegraph lines and adapted to dendrites by Hodgkin, Rushton, and Wilfrid Rall—quantifies this exact spatiotemporal voltage spread through a single linear parabolic partial differential equation.

This module derives the one-dimensional passive cable equation from axial and radial current conservation, extracts the fundamental **membrane time constant** $\tau_m = R_m C_m$ and **electrotonic length constant** $\lambda = \sqrt{a R_m / (2 R_i)}$, solves steady-state exponential attenuation along infinite cables, computes semi-infinite dendritic input resistance $R_\infty$, applies **Rall's $3/2$-power branching law** ($d_0^{3/2} = d_1^{3/2} + d_2^{3/2}$) to collapse symmetric branched trees into an equivalent cylinder, and analyzes frequency-dependent AC electrotonic low-pass filtering that makes rapid postsynaptic potentials attenuate far more steeply than steady DC shifts.

Every dendritic radius, resistivity, and cable calibration in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, conveying zero clinical neurophysiology, diagnostic EMG/nerve-conduction, or implantable medical-device specifications.

## Physical geometry of a cylindrical neurite

Model an unbranched uniform cylindrical dendrite or axon of radius $a$ (diameter $d = 2a$) surrounded by an effectively isopotential, low-resistance extracellular bath ($\phi_{\mathrm{out}} \approx 0$). Define $V(x, t) = V_m(x, t) - V_{\mathrm{rest}}$ as the transmembrane voltage deflection relative to resting potential at axial coordinate $x$ and time $t$. Three microscopic material properties determine every macroscopic per-unit-length cable parameter:

- **Axial resistance per unit length ($r_a$, in $\Omega/\mathrm{m}$):** Cytoplasmic bulk resistivity $R_i$ (typically $0.7\text{–}2.0\ \Omega\cdot\mathrm{m}$, or $70\text{–}200\ \Omega\cdot\mathrm{cm}$) divided by cross-sectional area $\pi a^2$:
  $$
  r_a = \frac{R_i}{\pi a^2}.
  $$
- **Membrane resistance times unit length ($r_m$, in $\Omega\cdot\mathrm{m}$):** Specific membrane resistance $R_m$ (typically $1.0\text{–}4.0\ \Omega\cdot\mathrm{m}^2$, or $10{,}000\text{–}40{,}000\ \Omega\cdot\mathrm{cm}^2$) divided by cylindrical circumference $2\pi a$:
  $$
  r_m = \frac{R_m}{2\pi a}.
  $$
- **Membrane capacitance per unit length ($c_m$, in $\mathrm{C/(V\cdot m)} = \mathrm{F/m}$):** Specific membrane capacitance $C_m \approx 0.010\ \mathrm{C/(V\cdot m^2)}$ multiplied by circumference $2\pi a$:
  $$
  c_m = 2\pi a\,C_m.
  $$

Notice immediately how radius $a$ enters $r_a$ quadratically ($a^{-2}$) while entering $r_m$ only linearly ($a^{-1}$): doubling neurite radius cuts axial resistance fourfold while halving radial membrane resistance, giving thick dendrites and giant axons a pronounced advantage in long-range passive signal propagation!

## Derivation: passive cable PDE, $\lambda$, $\tau_m$, input resistance & Rall's $3/2$ law

### 1. Conservation of current along a differential cable segment

By Ohm's law, axial intracellular current $I_a(x, t)$ flowing in the $+x$ direction equals:

$$
I_a(x, t) = -\frac{1}{r_a}\frac{\partial V}{\partial x}.
$$

Any spatial decrease in axial current across an infinitesimal length $\Delta x$ must exit radially across the membrane as capacitive displacement current plus Ohmic leak current (minus any external injected current per unit length $i_{\mathrm{ext}}$):

$$
-\frac{\partial I_a}{\partial x} = c_m \frac{\partial V}{\partial t} + \frac{V}{r_m} - i_{\mathrm{ext}}(x, t).
$$

Substituting $I_a$ and multiplying through by $r_m$ yields the canonical **one-dimensional passive cable equation**:

$$
\tau_m \frac{\partial V}{\partial t} = \lambda^2 \frac{\partial^2 V}{\partial x^2} - V + r_m i_{\mathrm{ext}}(x, t),
$$

where the two intrinsic physical scales emerge naturally from the coefficients:

$$
\tau_m = r_m c_m = R_m C_m, \qquad \lambda = \sqrt{\frac{r_m}{r_a}} = \sqrt{\frac{a\,R_m}{2\,R_i}}.
$$

Observe two striking geometric facts! First, the **membrane time constant** $\tau_m = R_m C_m$ is completely **independent of neurite radius $a$**: circumference $2\pi a$ cancels identically between $r_m$ and $c_m$! Second, the **electrotonic length constant** $\lambda \propto \sqrt{a}$ grows strictly as the square root of fiber radius: quadrupling dendrite diameter doubles $\lambda$!

### 2. Steady-state attenuation and semi-infinite input resistance

For a steady DC current $I_0$ injected at $x = 0$ into a semi-infinite passive cable ($x \ge 0$, $\partial V/\partial t = 0$, $V(\infty) = 0$), the ODE $\lambda^2 V'' - V = 0$ integrates directly to pure exponential decay:

$$
V(x) = V_0 \exp\!\left(-\frac{x}{\lambda}\right) = V_0 \exp(-L),
$$

where $L = x / \lambda$ is the dimensionless **electrotonic distance**. At $x = \lambda$ ($L = 1$), steady voltage falls to $e^{-1} \approx 36.79\%$ of $V_0$; over each half-decay distance $x_{1/2} = \lambda \ln 2 \approx 0.6931\,\lambda$, steady voltage drops by exactly $50\%$.

Applying the axial boundary condition $I_0 = I_a(0^+) = -(1/r_a) V'(0^+) = V_0 / (r_a \lambda)$ yields the **semi-infinite cable input resistance** $R_\infty = V_0 / I_0$:

$$
R_\infty = r_a \lambda = \sqrt{r_m r_a} = \sqrt{\frac{R_m R_i}{2\pi^2 a^3}} \propto a^{-3/2}.
$$

(If current is injected at the center of an infinite cable extending symmetrically in both $+x$ and $-x$ directions, two semi-infinite cables sit in parallel, halving the local input resistance to $R_\infty / 2$.)

### 3. Rall's $3/2$-power branching law and boundary conditions

Because input conductance of a semi-infinite branch scales as $G_\infty = 1 / R_\infty \propto a^{3/2} \propto d^{3/2}$, impedance matching at a dendritic bifurcation where parent diameter $d_0$ splits into daughter branches $d_1, d_2$ (sharing uniform $R_m, R_i$ and equal electrotonic termination length) requires matching parent input conductance to the sum of parallel daughter conductances:

$$
d_0^{3/2} = d_1^{3/2} + d_2^{3/2}.
$$

When Rall's $3/2$ rule holds, zero electrical reflection occurs at the branch point and the entire multi-branched dendritic tree collapses mathematically into a single unbranched **equivalent cylinder**! For finite-length dendrites terminating at electrotonic length $L$, a **sealed-end boundary** ($I_a(L) = 0$, $\partial V/\partial x = 0$, realistic for intact closed dendritic tips) reflects axial current back inward, elevating tip voltage and increasing input resistance ($R_{\mathrm{in}} = R_\infty \coth L > R_\infty$), whereas an unphysical **killed-end (clamped) boundary** ($V(L) = 0$) shunts current to zero and drops $R_{\mathrm{in}} = R_\infty \tanh L < R_\infty$.

### 4. AC frequency-dependent electrotonic attenuation

For a sinusoidal synaptic input oscillating at angular frequency $\omega = 2\pi f$, capacitive current adds parallel admittance $j\omega C_m$, replacing $R_m$ with complex membrane impedance $Z_m(\omega) = R_m / (1 + j\omega\tau_m)$. The effective real spatial decay constant shrinks monotonically with frequency:

$$
\lambda(\omega) = \lambda_{\mathrm{DC}} \sqrt{\frac{2}{1 + \sqrt{1 + (\omega\tau_m)^2}}}.
$$

When $\omega \tau_m \gg 1$, $\lambda(\omega) \approx \lambda_{\mathrm{DC}} \sqrt{2 / (\omega\tau_m)} \propto \omega^{-1/2}$: rapid brief EPSPs and fast action-potential back-propagation lose high-frequency components preferentially along distal dendrites, turning passive dendritic branches into spatially varying **low-pass filters** that broaden and delay synaptic waveforms arriving at the soma!

## Fully worked example

Evaluate five synthetic passive cable benchmarks using clean SI values ($R_i = 1.00\ \Omega\cdot\mathrm{m}$, $C_m = 0.0100\ \mathrm{C/(V\cdot m^2)}$):

1. **Electrotonic length constant $\lambda$ ($R_m = 2.00\ \Omega\cdot\mathrm{m}^2$, $a = 2.00\ \mu\mathrm{m}$ vs. $a = 0.500\ \mu\mathrm{m}$):**
   For $a = 2.00 \times 10^{-6}\ \mathrm{m}$:
   $$
   \lambda = \sqrt{\frac{(2.00 \times 10^{-6}\ \mathrm{m})(2.00\ \Omega\cdot\mathrm{m}^2)}{2(1.00\ \Omega\cdot\mathrm{m})}} = \sqrt{2.00 \times 10^{-6}\ \mathrm{m}^2} = 1.4142 \times 10^{-3}\ \mathrm{m} = 1414.2\ \mu\mathrm{m}.
   $$
   Quartering radius to $a = 0.500\ \mu\mathrm{m}$ halves $\lambda$ cleanly to $707.11\ \mu\mathrm{m}$!

2. **Membrane time constant $\tau_m$ ($R_m = 2.50\ \Omega\cdot\mathrm{m}^2$, $C_m = 0.0100\ \mathrm{C/(V\cdot m^2)}$):**
   $$
   \tau_m = (2.50\ \Omega\cdot\mathrm{m}^2)(0.0100\ \mathrm{C/(V\cdot m^2)}) = 0.0250\ \mathrm{s} = 25.00\ \mathrm{ms}.
   $$

3. **Steady-state exponential dendritic attenuation ($V_0 = 20.0\ \mathrm{mV}$, $\lambda = 500.0\ \mu\mathrm{m}$, $x = 350.0\ \mu\mathrm{m}$):**
   Electrotonic distance is $L = 350.0 / 500.0 = 0.700$, giving:
   $$
   V(350\ \mu\mathrm{m}) = (20.0\ \mathrm{mV})\exp(-0.700) = (20.0)(0.496585) = 9.932\ \mathrm{mV}.
   $$
   (For a steeper calibration cable with half-decay distance $x_{1/2} = 300.0\ \mu\mathrm{m}$, $\lambda = 300/\ln 2 = 432.8\ \mu\mathrm{m}$, a $24.0\ \mathrm{mV}$ somatic source decays through exact halvings: $24.0\ \mathrm{mV}$ at $x = 0$, $12.0\ \mathrm{mV}$ at $300\ \mu\mathrm{m}$, and $6.00\ \mathrm{mV}$ at $600\ \mu\mathrm{m}$!)

4. **Rall's $3/2$-power symmetric branching match ($d_1 = d_2 = 1.50\ \mu\mathrm{m}$):**
   $$
   d_0 = \left(d_1^{3/2} + d_2^{3/2}\right)^{2/3} = 2^{2/3}\,d_1 = (1.58740)(1.50\ \mu\mathrm{m}) = 2.381\ \mu\mathrm{m}.
   $$

5. **Semi-infinite cable input resistance ($a = 1.00\ \mu\mathrm{m}$, $R_m = 2.00\ \Omega\cdot\mathrm{m}^2$, $R_i = 1.00\ \Omega\cdot\mathrm{m}$):**
   $$
   R_\infty = \sqrt{\frac{(2.00)(1.00)}{2\pi^2 (1.00 \times 10^{-6})^3}} = \frac{1.00 \times 10^{9}}{\pi}\ \Omega = 3.1831 \times 10^8\ \Omega = 318.31\ \mathrm{mV/nA} \quad (318.31\ \mathrm{M\Omega}).
   $$

## Regimes and model breakdown

Purely linear passive cable theory predicts steady attenuation accurately only when membrane conductances stay voltage-independent and synaptic inputs stay small. Four prominent physiological mechanisms break passive cable predictions:

- **Active dendritic voltage-gated conductances:** Real cortical and hippocampal dendrites express voltage-gated $\mathrm{Na}^+$, $\mathrm{Ca}^{2+}$, NMDA, and hyperpolarization-activated $I_h$ channels that generate regenerative local dendritic spikes—causing distal voltage to exceed passive $\exp(-x/\lambda)$ forecasts dramatically (the exact breakdown quarantined in row `C6` of our Module 13 virtual lab!).
- **High-conductance synaptic shunting background:** During wakeful cortical network activity, thousands of simultaneously open excitatory and inhibitory synapses drop effective $R_m$ severalfold, shrinking both $\tau_m$ and $\lambda$ dynamically relative to quiescent slice conditions.
- **Dendritic spine-neck compartmentalization:** High axial resistance across slender spine necks ($d \approx 0.1\ \mu\mathrm{m}$) electrically isolates spine-head depolarization from the parent dendritic shaft while preserving local $\mathrm{Ca}^{2+}$ signaling for synapse-specific plasticity.
- **Non-uniform diameter tapering and asymmetric electrotonic terminations:** When daughter branches violate Rall's $3/2$ law or terminate at unequal electrotonic distances, multi-compartmental numerical cable solvers replace closed-form equivalent cylinders.

All neurite geometries, resistivities, and cable benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurophysiology or diagnostic device claims.
