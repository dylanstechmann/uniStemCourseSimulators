# Reduced Excitability (Morris–Lecar / FitzHugh–Nagumo), Bifurcations & Myelinated Saltatory Conduction

## Learning aims

Simulating a single four-dimensional Hodgkin–Huxley compartment provides deep biophysical fidelity, yet four coupled nonlinear ODEs obscure geometric intuition about how spikes emerge, bifurcate, and scale up across ten-thousand-neuron networks. Recognizing that sodium activation $m$ equilibrates roughly an order of magnitude faster than $(h, n)$—and that $h + n \approx \text{constant}$ along action-potential trajectories—FitzHugh, Nagumo, Rinzel, Morris, and Lecar collapsed cellular excitability into transparent **two-dimensional phase-plane systems** $(V, w)$ and one-dimensional **leaky integrate-and-fire (LIF)** reductions. Simultaneously, propagating spikes over macroscopic vertebrate distances demands pairing active channel regeneration with **myelinated saltatory conduction**, which transforms the geometric scaling law of conduction speed from $\sqrt{d}$ to linear $d$ while slashing axonal volume and metabolic energy cost!

This module connects nonlinear dynamical-systems theory to axonal biophysics: FitzHugh–Nagumo (FHN) and Morris–Lecar phase-plane nullclines and linearized Jacobian trace/determinant stability, the dynamical classification distinguishing **Class I excitability** (saddle-node on invariant circle, SNIC, supporting arbitrarily low firing rates) from **Class II excitability** (Andronov–Hopf bifurcation, jumping discontinuously to a nonzero minimum frequency), closed-form LIF $f\text{–}I$ firing-rate curves with absolute refractory saturation, unmyelinated $v \propto \sqrt{d}$ versus myelinated saltatory $v \propto d$ conduction velocity scaling, and **Rushton's optimal myelin $g$-ratio** ($g = d_{\mathrm{in}}/d_{\mathrm{out}} \approx 0.60$).

Every bifurcation parameter, firing-rate curve, and axonal conduction benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, making zero clinical neurology, demyelinating-disease diagnostics, or medical-device claims.

## Phase-plane geometry and Class I vs. Class II excitability

In a canonical two-variable reduced model such as **FitzHugh–Nagumo (FHN)**—with fast membrane voltage-like variable $v$ and slow potassium/inactivation recovery variable $w$:

$$
\frac{dv}{dt} = v - \frac{v^3}{3} - w + I, \qquad \frac{dw}{dt} = \varepsilon\,(v + a - b w), \qquad 0 < \varepsilon \ll 1,
$$

the $v$-nullcline ($w = v - v^3/3 + I$) forms an inverted-N cubic curve with left and right stable branches flanking an unstable middle branch, while the $w$-nullcline ($w = (v + a)/b$) forms a straight line. Their intersection $(v^*, w^*)$ defines the resting fixed point. Linearizing around $(v^*, w^*)$ gives the $2 \times 2$ **Jacobian matrix**:

$$
\mathbf{J}(v^*) = \begin{bmatrix} 1 - (v^*)^2 & -1 \\ \varepsilon & -\varepsilon b \end{bmatrix},
$$

whose trace and determinant govern local stability completely:

$$
\mathrm{tr}(\mathbf{J}) = 1 - (v^*)^2 - \varepsilon b, \qquad \det(\mathbf{J}) = \varepsilon\bigl[1 - b\bigl(1 - (v^*)^2\bigr)\bigr].
$$

As injected current $I$ lifts the cubic $v$-nullcline upward, $(v^*, w^*)$ slides rightward onto the middle branch where $1 - (v^*)^2 > 0$. As soon as $\mathrm{tr}(\mathbf{J})$ crosses from negative to positive while $\det(\mathbf{J}) > 0$, a pair of complex-conjugate eigenvalues crosses the imaginary axis—an **Andronov–Hopf bifurcation** that births periodic limit-cycle spiking! Because the eigenvalues carry a nonzero imaginary part $\pm i\sqrt{\det(\mathbf{J})}$ right at onset, the firing rate jumps abruptly from $0\ \mathrm{Hz}$ to a finite minimum frequency (**Hodgkin Class II excitability**, typical of fast-spiking interneurons and standard squid-axon Hodgkin–Huxley).

By contrast, in **Morris–Lecar** parameterizations where the curved recovery nullcline meets the lower knee of the $V$-nullcline tangentially, a stable node and an unstable saddle collide and annihilate on a closed homoclinic loop (**saddle-node on invariant circle, SNIC bifurcation**). Just above rheobase current $I_c$, trajectories crawl arbitrarily slowly through the narrow "ghost" bottleneck left by the vanished fixed point, generating firing rates scaling continuously from $0\ \mathrm{Hz}$ as $f \propto \sqrt{I - I_c}$ (**Hodgkin Class I excitability**, typical of cortical regular-spiking pyramidal neurons!).

## Derivation: LIF $f\text{–}I$ curve, cable velocity scaling & Rushton's $g$-ratio

### 1. Leaky Integrate-and-Fire (LIF) firing rate with refractory saturation

When subthreshold integration dominates and spike waveform details can be abstracted away, the passive membrane ODE $\tau_m dV/dt = -(V - V_{\mathrm{rest}}) + R_m I$ integrates from post-spike reset $V(0) = V_{\mathrm{reset}}$ to threshold $V(t_{\mathrm{th}}) = V_{\mathrm{th}}$ whenever steady asymptotic voltage $V_\infty = V_{\mathrm{rest}} + R_m I$ exceeds $V_{\mathrm{th}}$:

$$
V(t) = V_\infty - (V_\infty - V_{\mathrm{reset}})\exp\!\left(-\frac{t}{\tau_m}\right) \implies t_{\mathrm{th}} = \tau_m \ln\!\left(\frac{V_\infty - V_{\mathrm{reset}}}{V_\infty - V_{\mathrm{th}}}\right).
$$

When $V_{\mathrm{reset}} = V_{\mathrm{rest}}$, writing $\Delta V_{\mathrm{th}} = V_{\mathrm{th}} - V_{\mathrm{rest}}$ and adding absolute refractory period $t_{\mathrm{ref}}$ gives total interspike interval $T_{\mathrm{ISI}}$ and steady firing rate $f(I)$:

$$
T_{\mathrm{ISI}} = t_{\mathrm{ref}} + \tau_m \ln\!\left(\frac{R_m I}{R_m I - \Delta V_{\mathrm{th}}}\right), \qquad f(I) = \frac{1}{T_{\mathrm{ISI}}}.
$$

As $R_m I \to \Delta V_{\mathrm{th}}^+$, $f(I)$ rises continuously from $0\ \mathrm{Hz}$ (Class I behavior); as $I \to \infty$, $t_{\mathrm{th}} \to 0$ and firing rate saturates cleanly at $f_{\max} = 1 / t_{\mathrm{ref}}$!

### 2. Unmyelinated vs. myelinated saltatory conduction scaling

Coupling Hodgkin–Huxley active currents into the passive cable PDE gives the traveling-wave equation $\tau_m \partial_t V = \lambda^2 \partial_x^2 V - V_{\mathrm{active}}(V)$. Transforming into co-moving wave coordinate $\xi = x - v t$ shows that constant-shape propagation requires matching the dimensionless conduction speed parameter $v \tau_m / \lambda = \text{const}$. Because $\tau_m = R_m C_m$ is independent of diameter $d = 2a$ while $\lambda = \sqrt{d R_m / (4 R_i)} \propto \sqrt{d}$, **unmyelinated conduction velocity scales strictly as the square root of axon diameter**:

$$
v_{\mathrm{unmyel}} \propto \frac{\lambda}{\tau_m} \propto \sqrt{d}.
$$

Doubling speed in an unmyelinated squid axon requires quadrupling diameter—and increasing cross-sectional area (and metabolic volume!) **16-fold**! Vertebrates solved this catastrophic packing bottleneck through **myelination**: Schwann cells (PNS) and oligodendrocytes (CNS) wrap concentric lipid layers around millimeter-long internodes, raising effective internodal $R_m$ roughly $100\times$ and slashing effective $C_m$ roughly $50\times$, while clustering dense voltage-gated $\mathrm{Na}^+$ channels exclusively at micron-wide **Nodes of Ranvier**. Action potentials leap almost instantaneously down the low-capacitance internode from node to node (**saltatory conduction**).

For fixed outer fiber diameter $d_{\mathrm{out}}$, increasing inner axon diameter $d_{\mathrm{in}} = g\,d_{\mathrm{out}}$ lowers axial resistance $r_a \propto d_{\mathrm{in}}^{-2}$ yet thins the myelin sheath $h_{\mathrm{myelin}} = (d_{\mathrm{out}} - d_{\mathrm{in}})/2$, raising internodal capacitance $c_{\mathrm{myel}} \propto 1 / \ln(1/g)$! Minimizing internodal $r_a c_{\mathrm{myel}} \propto 1 / \bigl(g^2 \ln(1/g)\bigr)$ via $d/dg\,[g^2 \ln(1/g)] = 0$ yields **Rushton's classic optimal $g$-ratio**:

$$
2 g \ln\!\left(\frac{1}{g}\right) - g = 0 \implies g_{\mathrm{opt}} = e^{-1/2} \approx 0.6065 \quad (\approx 0.60\text{–}0.75\ \text{in vivo}).
$$

At constant $g$-ratio, internodal length $L_{\mathrm{int}}$ scales linearly with $d_{\mathrm{out}}$ while nodal regeneration delay $\Delta t_{\mathrm{node}}$ remains nearly constant—producing **linear velocity scaling** ($v_{\mathrm{myel}} = L_{\mathrm{int}} / \Delta t_{\mathrm{node}} \propto d_{\mathrm{out}}$), allowing a slim $10\ \mu\mathrm{m}$ myelinated fiber to outrun a $500\ \mu\mathrm{m}$ unmyelinated squid giant axon!

## Fully worked example

Evaluate five synthetic reduced-excitability and axonal-conduction benchmarks:

1. **LIF $f\text{–}I$ firing rate ($\tau_m = 20.0\ \mathrm{ms}$, $\Delta V_{\mathrm{th}} = 20.0\ \mathrm{mV}$, $t_{\mathrm{ref}} = 2.00\ \mathrm{ms}$) at $R_m I = 30.0\ \mathrm{mV}$ vs. $40.0\ \mathrm{mV}$:**
   At $R_m I = 30.0\ \mathrm{mV}$:
   $$
   T_{\mathrm{ISI}} = 2.00 + 20.0 \ln\!\left(\frac{30.0}{30.0 - 20.0}\right) = 2.00 + 20.0 \ln(3.00) = 2.00 + 21.972 = 23.972\ \mathrm{ms},
   $$
   $$
   f(30.0\ \mathrm{mV}) = \frac{1000\ \mathrm{ms/s}}{23.972\ \mathrm{ms}} = 41.72\ \mathrm{Hz}.
   $$
   Raising input drive to $R_m I = 40.0\ \mathrm{mV}$ cuts charging time to $20.0 \ln(2) = 13.863\ \mathrm{ms}$, giving $T_{\mathrm{ISI}} = 15.863\ \mathrm{ms}$ and $f = 63.04\ \mathrm{Hz}$.

2. **Unmyelinated $\sqrt{d}$ velocity scaling ($d_1 = 1.00\ \mu\mathrm{m}$ at $v_1 = 0.800\ \mathrm{m/s} \to d_2 = 16.0\ \mu\mathrm{m}$):**
   $$
   v_2 = v_1 \sqrt{\frac{d_2}{d_1}} = (0.800\ \mathrm{m/s})\sqrt{16.0} = 3.200\ \mathrm{m/s}.
   $$

3. **Myelinated saltatory macroscopic velocity ($L_{\mathrm{int}} = 1.20\ \mathrm{mm} = 1.20 \times 10^{-3}\ \mathrm{m}$, $\Delta t_{\mathrm{node}} = 0.0250\ \mathrm{ms} = 2.50 \times 10^{-5}\ \mathrm{s}$):**
   $$
   v_{\mathrm{myel}} = \frac{1.20 \times 10^{-3}\ \mathrm{m}}{2.50 \times 10^{-5}\ \mathrm{s}} = 48.00\ \mathrm{m/s}.
   $$

4. **Myelin sheath thickness at Rushton optimal $g$-ratio ($d_{\mathrm{out}} = 10.0\ \mu\mathrm{m}$, $g = 0.600$):**
   Inner axon diameter is $d_{\mathrm{in}} = (0.600)(10.0) = 6.00\ \mu\mathrm{m}$, so single-side sheath thickness equals:
   $$
   h_{\mathrm{myelin}} = \frac{d_{\mathrm{out}} - d_{\mathrm{in}}}{2} = \frac{10.0 - 6.00}{2} = 2.000\ \mu\mathrm{m}.
   $$

5. **FitzHugh–Nagumo Jacobian trace stability audit ($\varepsilon = 0.080$, $b = 0.800$, $v^* = -0.800$):**
   $$
   \mathrm{tr}(\mathbf{J}) = 1 - (-0.800)^2 - (0.080)(0.800) = 0.360 - 0.064 = +0.296 > 0,
   $$
   and $\det(\mathbf{J}) = 0.080[1 - 0.800(0.360)] = +0.05696 > 0$, confirming an unstable focus surrounded by periodic limit-cycle oscillations!

## Regimes and model breakdown

Reduced excitability and saltatory scaling laws simplify cleanly but break down under four key biological realities:

- **LIF omission of subthreshold resonance and adaptation:** Pure LIF neurons lack subthreshold membrane oscillations, spike-frequency adaptation, and bursting; capturing cortical spike timing accurately typically requires adding an adaptive recovery current (Adaptive Exponential IF or Izhikevich models).
- **Small-diameter myelination threshold ($d_{\mathrm{in}} < 0.2\text{–}0.4\ \mu\mathrm{m}$):** Below roughly $0.2\ \mu\mathrm{m}$ axon diameter, wrapping myelin cannot reduce capacitance enough to outweigh the geometric space penalty—explaining why cortical C-fibers and ultra-fine parallel fibers remain unmyelinated!
- **Paranodal demyelination & conduction block:** Loosening paranodal junctions exposes juxtaparanodal $\mathrm{K}^+$ channels and inflates internodal capacitance, dropping nodal safety factor below $1$ and halting saltatory propagation—a biophysically sharp failure mode studied strictly computationally here.
- **Volume-constrained brain optimization:** In dense CNS white matter where total bundle volume is constrained alongside speed, optimal $g$-ratios shift slightly higher ($g \approx 0.72\text{–}0.77$) than isolated peripheral-nerve Rushton $0.6065$.

All bifurcation, firing-rate, and myelination benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurology or medical-device claims.
