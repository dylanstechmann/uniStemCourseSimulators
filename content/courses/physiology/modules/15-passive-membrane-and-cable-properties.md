# Passive membrane and cable properties: time constant, length constant and conduction

The membrane-potential lesson derived steady voltages from ion concentrations and conductances. Real electrical signals evolve in time and spread across space along cylindrical axons and dendrites. Two passive electrical parameters govern how rapidly a membrane responds to injected current and how far a voltage change reaches before attenuating: the **membrane time constant** $\tau_m$ and the **space (length) constant** $\lambda$. Together they explain why thicker fibers and myelinated fibers conduct faster. This lesson builds both from membrane resistance, membrane capacitance, and cytoplasmic resistivity using synthetic teaching models.

The undergraduate [MIT OCW 6.021J Quantitative Physiology: Cells and Tissues (Fall 2004) calendar](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/calendar/) gives the core-conductor and cable models four lectures (18, 19, 26, and 27) and myelinated fibers and saltatory conduction two more (29 and 30). This lesson selects the passive foundation of that sequence. It uses 6.021J as a scope comparator only and reproduces no MIT material. The [companion channel-kinetics reading](16-voltage-gated-conductances-and-the-hodgkin-huxley-action-potential.md) develops a separate Hodgkin–Huxley model.

## Learning objectives

By the end of this lesson, you should be able to:

1. Treat a patch of membrane as a resistor and capacitor in parallel, calculate its time constant and a small cell's input resistance, and predict the voltage response to a current step.
2. Calculate the length constant of a cylindrical process from membrane and axial resistances and predict steady-state electrotonic decay with distance.
3. Explain how fiber radius and myelination change the length constant and conduction velocity, and distinguish passive spread from a regenerated action potential.

## The membrane as a resistor and capacitor

Open ion channels allow passive current leakage across the membrane, giving a resistive path, while the thin lipid bilayer separates charge like a parallel-plate capacitor. Both properties scale with total membrane surface area $A$, so they are reported per unit area: **specific membrane resistance** $R_m$ ($\Omega\cdot\mathrm{cm}^2$) and **specific membrane capacitance** $C_m \approx 1\;\mu\mathrm{F/cm}^2$ (a standard textbook value used here). For a compact (isopotential) cell of area $A$, total input resistance is $R_{\mathrm{in}} = R_m / A$ and total capacitance is $C_{\mathrm{tot}} = C_m A$. Because $R_{\mathrm{in}}$ and $C_{\mathrm{tot}}$ sit in parallel, area cancels in their product, defining the intrinsic **membrane time constant** $\tau_m$:

$$
\begin{aligned}
C_{\mathrm{tot}}\frac{d(\Delta V)}{dt} + \frac{\Delta V}{R_{\mathrm{in}}} &= I_{\mathrm{step}} \implies \tau_m\frac{d(\Delta V)}{dt} + \Delta V = I_{\mathrm{step}} R_{\mathrm{in}}, \\
\tau_m &= R_{\mathrm{in}} C_{\mathrm{tot}} = \left(\frac{R_m}{A}\right)(C_m A) = R_m C_m.
\end{aligned}
$$

A small cell and a large cell made of identical membrane share the same $\tau_m$. Integrating from $\Delta V(0) = 0$ for a constant step current $I$ yields exponential charging:

$$
\Delta V(t) = \Delta V_\infty\!\left(1 - e^{-t/\tau_m}\right), \qquad \Delta V_\infty = I R_{\mathrm{in}}.
$$

After $t = \tau_m$, $1 - e^{-1} \approx 63\%$ of $\Delta V_\infty$ is reached; after $t = 2\tau_m$, $1 - e^{-2} \approx 86\%$.

**Synthetic compact spherical cell.** With $R_m = 20\;\mathrm{k\Omega\cdot cm}^2$, $C_m = 1\;\mu\mathrm{F/cm}^2$, diameter $d = 20\;\mu\mathrm{m}$ ($r = 10\;\mu\mathrm{m} = 1.0 \times 10^{-3}\;\mathrm{cm}$), and current step $I = 10\;\mathrm{pA}$:

$$
\begin{aligned}
\tau_m &= \left(20 \times 10^3\;\Omega\cdot\mathrm{cm}^2\right)\!\left(1 \times 10^{-6}\;\mathrm{F/cm}^2\right) = 20 \times 10^{-3}\;\mathrm{s} = 20\;\mathrm{ms}, \\
A &= 4\pi r^2 = 4\pi\!\left(1.0 \times 10^{-3}\;\mathrm{cm}\right)^2 = 1.26 \times 10^{-5}\;\mathrm{cm}^2, \\
R_{\mathrm{in}} &= \frac{R_m}{A} = \frac{20 \times 10^3\;\Omega\cdot\mathrm{cm}^2}{1.26 \times 10^{-5}\;\mathrm{cm}^2} = 1.59 \times 10^9\;\Omega = 1.59\;\mathrm{G\Omega}, \\
\Delta V_\infty &= (10\;\mathrm{pA})(1.59\;\mathrm{G\Omega}) = 15.9\;\mathrm{mV}, \qquad \Delta V(20\;\mathrm{ms}) \approx 0.632(15.9) \approx 10\;\mathrm{mV}.
\end{aligned}
$$

Smaller cells have larger input resistance $R_{\mathrm{in}} \propto 1/A$ and depolarize more for a given injected current, yet their time constant $\tau_m$ is unchanged.

## The core-conductor model and the length constant

Along a long cylindrical axon or dendrite of radius $a$ and cytoplasmic resistivity $R_i$ ($\Omega\cdot\mathrm{cm}$), injected current divides between axial flow along the core and outward leak through the membrane. Defining resistance and capacitance per unit length:

$$
r_m = \frac{R_m}{2\pi a}\;\;(\Omega\cdot\mathrm{cm}), \qquad r_i = \frac{R_i}{\pi a^2}\;\;(\Omega/\mathrm{cm}), \qquad c_m = 2\pi a\,C_m\;\;(\mathrm{F/cm}).
$$

Applying Kirchhoff's current law to an infinitesimal cylinder $dx$ gives the one-dimensional **passive cable equation**:

$$
\tau_m\frac{\partial V}{\partial t} = \lambda^2\frac{\partial^2 V}{\partial x^2} - V, \qquad \tau_m = r_m c_m = R_m C_m, \qquad \lambda = \sqrt{\frac{r_m}{r_i}} = \sqrt{\frac{R_m a}{2 R_i}},
$$

where $V(x, t)$ denotes deviation from resting potential. At steady state ($\partial V/\partial t = 0$) on a semi-infinite uniform cable held at $V(0) = V_0$, the bounded solution decays exponentially with distance:

$$
\lambda^2\frac{d^2 V}{dx^2} - V = 0 \implies V(x) = V_0\,e^{-x/\lambda}.
$$

The **length constant** $\lambda$ is the distance over which steady electrotonic voltage decays to $e^{-1} \approx 37\%$ of $V_0$.

**Synthetic axon.** Taking $R_m = 20\;\mathrm{k\Omega\cdot cm}^2$, $R_i = 100\;\Omega\cdot\mathrm{cm}$, and $a = 1\;\mu\mathrm{m} = 10^{-4}\;\mathrm{cm}$:

$$
\begin{aligned}
\lambda &= \sqrt{\frac{\left(20 \times 10^3\;\Omega\cdot\mathrm{cm}^2\right)\!\left(10^{-4}\;\mathrm{cm}\right)}{2(100\;\Omega\cdot\mathrm{cm})}} = \sqrt{0.01\;\mathrm{cm}^2} = 0.10\;\mathrm{cm} = 1.0\;\mathrm{mm}, \\
\frac{V(2\;\mathrm{mm})}{V_0} &= e^{-2/1.0} = e^{-2} \approx 0.135 \quad (13.5\%).
\end{aligned}
$$

Because $\lambda \propto \sqrt{a}$, quadrupling radius only doubles $\lambda$. Increasing $R_m$ (closing leak channels) lengthens $\lambda$, whereas increasing axial resistivity $R_i$ shortens $\lambda$.

## From spread to speed

An action potential propagates because local depolarization drives axial current ahead of the active zone to charge downstream membrane capacitance to threshold. Longer $\lambda$ projects axial current farther forward, and lower $c_m$ reduces the charge needed per unit length:

$$
\begin{aligned}
\text{Unmyelinated axon:}&\quad v \propto \frac{\lambda}{\tau_m} = \frac{1}{C_m}\sqrt{\frac{a}{2 R_m R_i}} \propto \sqrt{a}, \\
\text{Myelinated axon:}&\quad R_m' = 100\,R_m \implies \lambda' = \sqrt{100}\,\lambda = 10\,\lambda, \qquad v \propto d \;\; (\text{saltatory conduction}).
\end{aligned}
$$

- **Unmyelinated fibers.** Scaling velocity as $v \propto \sqrt{a}$ means that if a synthetic fiber conducts at $1.0\;\mathrm{m/s}$, a fiber with $4\times$ the radius conducts at about $2.0\;\mathrm{m/s}$. Achieving high speed through caliber alone is geometrically expensive.
- **Myelinated fibers.** Concentric myelin wraps raise effective internodal $R_m$ dramatically and reduce effective $C_m$ across the internode. Multiplying $R_m$ by $100$ increases $\lambda$ tenfold, allowing current to jump rapidly across insulated internodes with active regeneration restricted to nodes of Ranvier (**saltatory conduction**). Under constant optimal axon-to-fiber diameter ratio ($g$-ratio), conduction speed scales roughly linearly with fiber diameter $d$, so doubling diameter roughly doubles speed.

## Passive spread is not an action potential

Passive electrotonic potentials decay with distance and time, vary continuously in amplitude (graded), and sum linearly. An action potential is actively regenerated by voltage-gated channels wherever threshold is crossed, maintaining constant amplitude along the axon. Passive cable properties determine whether a dendritic synaptic potential still matters at the soma and how swiftly an action potential charges the next axonal segment; they do not by themselves generate spikes.

## Common mistakes

- Expecting a larger cell to have a longer $\tau_m$, forgetting that area cancels in $\tau_m = R_m C_m$.
- Confusing specific membrane resistance $R_m$ ($\Omega\cdot\mathrm{cm}^2$) with input resistance $R_{\mathrm{in}}$ ($\Omega$) or resistance-times-length $r_m$ ($\Omega\cdot\mathrm{cm}$).
- Writing $\lambda \propto a$ instead of $\lambda \propto \sqrt{a}$ for a uniform passive cylinder.
- Treating $\lambda$ as the distance where a signal reaches zero rather than where it falls to $37\%$ ($e^{-1}$).
- Assuming myelin makes channel kinetics faster rather than insulating the internode to speed passive current spread.
- Applying passive exponential decay to a regenerated action potential.

## Worked example

**Problem.** A synthetic dendrite has radius $a = 0.5\;\mu\mathrm{m} = 0.5 \times 10^{-4}\;\mathrm{cm}$, $R_m = 40\;\mathrm{k\Omega\cdot cm}^2$, $C_m = 1\;\mu\mathrm{F/cm}^2$, and $R_i = 200\;\Omega\cdot\mathrm{cm}$. A steady $V_0 = 10\;\mathrm{mV}$ depolarization is held at a synapse located $x = 0.5\;\mathrm{mm}$ from the soma. Find $\lambda$, the steady depolarization reaching the soma, and $\tau_m$.

**Step 1–3: length constant, steady attenuation, and membrane time constant.**

$$
\begin{aligned}
\lambda &= \sqrt{\frac{\left(40 \times 10^3\;\Omega\cdot\mathrm{cm}^2\right)\!\left(0.5 \times 10^{-4}\;\mathrm{cm}\right)}{2(200\;\Omega\cdot\mathrm{cm})}} = \sqrt{0.005\;\mathrm{cm}^2} = 0.0707\;\mathrm{cm} = 0.707\;\mathrm{mm}, \\
V(0.5\;\mathrm{mm}) &= (10\;\mathrm{mV})\,e^{-0.5 / 0.707} = (10\;\mathrm{mV})(0.493) = 4.93\;\mathrm{mV}, \\
\tau_m &= R_m C_m = \left(40 \times 10^3\;\Omega\cdot\mathrm{cm}^2\right)\!\left(1 \times 10^{-6}\;\mathrm{F/cm}^2\right) = 40\;\mathrm{ms}.
\end{aligned}
$$

Under the infinite-cylinder steady model, $4.93\;\mathrm{mV}$ reaches the soma. A brief transient synaptic current will attenuate even more strongly than this steady estimate predicts because the $40\;\mathrm{ms}$ time constant filters rapid fluctuations before the membrane can charge fully.

## Limits of this lesson

All values are synthetic, and $C_m \approx 1\;\mu\mathrm{F/cm}^2$ is an approximate textbook-level value. The cable results assume a uniform, infinitely long, passive linear cylinder at steady state. Real axons and dendrites taper, branch, terminate at sealed or leaky ends, and express voltage-gated channels, and time-varying signals attenuate faster than the DC length constant predicts. Conduction-velocity scalings are proportionalities rather than predictions for a specific fiber. Hodgkin–Huxley kinetics, threshold, and refractoriness are developed separately. Nothing here describes any person, diagnosis, or treatment.
