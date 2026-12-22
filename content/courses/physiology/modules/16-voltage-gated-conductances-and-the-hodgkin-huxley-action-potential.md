# Voltage-gated conductances and the action potential: the Hodgkin–Huxley model

The excitable-cells lesson treated each conductance as fixed and noted that voltage- and time-dependent gates make conductances evolve during an action potential. This lesson makes that statement quantitative, following the model that [Hodgkin and Huxley (1952)](https://doi.org/10.1113/jphysiol.1952.sp004764) fitted to voltage-clamp recordings from the squid giant axon. It shows how a voltage clamp separates ionic currents, how gating variables represent sodium and potassium conductances, and how gate-speed separation produces the upstroke, repolarization, undershoot, threshold, and refractory period of a spike. All numbers use the classic squid-axon parameter set at $6.3\;{^\circ\mathrm{C}}$ shifted to a resting potential of $-65\;\mathrm{mV}$. Mammalian neurons and cardiac myocytes express different channel isoforms and parameter sets, so the dynamical mechanism transfers while the numerical constants do not.

The undergraduate [MIT OCW 6.021J Quantitative Physiology: Cells and Tissues (Fall 2004) calendar](https://ocw.mit.edu/courses/6-021j-quantitative-physiology-cells-and-tissues-fall-2004/pages/calendar/) gives the Hodgkin–Huxley model six lectures (20–25: space clamp, voltage clamp, current clamp, a modelling project, and threshold) and channel gating four more (32–35). This reading is a compact version placed with the local excitable-cells lesson. It uses 6.021J as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write the membrane equation for a uniformly polarized patch of membrane, and explain how a voltage clamp separates and measures the ionic currents.
2. Compute a gating variable's steady state and time constant from its opening and closing rates, its relaxation after a voltage step, and the resulting conductance and current.
3. Explain the upstroke, repolarization, undershoot, threshold and refractory period of an action potential from the different speeds of the m, h and n gates.

## The membrane equation

Consider a uniformly polarized (space-clamped) patch of membrane at transmembrane potential $V(t)$, as achieved by threading an axial wire along the squid giant axon. Charge conservation with outward-positive ionic current densities (in $\mu\mathrm{A/cm}^2$) gives the **Hodgkin–Huxley membrane equation**:

$$
\begin{aligned}
C_m\frac{dV}{dt} &= -\bigl(I_{\mathrm{Na}} + I_{\mathrm{K}} + I_L\bigr) + I_{\mathrm{stim}}, \\
I_{\mathrm{Na}} &= g_{\mathrm{Na}}(V - E_{\mathrm{Na}}), \qquad I_{\mathrm{K}} = g_{\mathrm{K}}(V - E_{\mathrm{K}}), \qquad I_L = g_L(V - E_L),
\end{aligned}
$$

with $C_m \approx 1\;\mu\mathrm{F/cm}^2$ and classic shifted reversal potentials $E_{\mathrm{Na}} = +50\;\mathrm{mV}$, $E_{\mathrm{K}} = -77\;\mathrm{mV}$, and $E_L = -54.4\;\mathrm{mV}$ (specifically $-54.387\;\mathrm{mV}$ for exact rest at $-65\;\mathrm{mV}$). Net inward ionic current ($I_{\mathrm{ion}} < 0$) depolarizes the membrane at a rate set by $C_m$; with $C_m = 1\;\mu\mathrm{F/cm}^2$, a net inward current of $100\;\mu\mathrm{A/cm}^2$ raises $V$ at $100\;\mathrm{mV/ms}$ because

$$
\frac{1\;\mu\mathrm{A/cm}^2}{1\;\mu\mathrm{F/cm}^2} = 1\;\frac{\mu\mathrm{A}}{\mu\mathrm{F}} = 1\;\mathrm{V/s} = 1\;\mathrm{mV/ms}.
$$

## The voltage clamp separates the currents

A voltage clamp uses negative feedback to hold membrane voltage at a command step $V_{\mathrm{cmd}}$. Once the brief capacitive transient settles, $dV/dt = 0$, so the feedback current injected by the clamp amplifier equals total ionic current directly:

$$
\frac{dV}{dt} = 0 \implies I_{\mathrm{clamp}}(t) = I_{\mathrm{Na}}(t) + I_{\mathrm{K}}(t) + I_L, \qquad g_i(t) = \frac{I_i(t)}{V_{\mathrm{cmd}} - E_i}.
$$

A depolarizing step from rest produces a fast early inward current followed by a slower sustained outward current. Hodgkin and Huxley separated the components by choline substitution for external $\mathrm{Na}^+$; later studies used pharmacological blockers (tetrodotoxin for $\mathrm{Na}^+$ channels, tetraethylammonium for $\mathrm{K}^+$ channels). Dividing each separated current by its driving force $(V_{\mathrm{cmd}} - E_i)$ yields the conductance trajectories: $g_{\mathrm{Na}}(t)$ activates within a fraction of a millisecond and then inactivates despite sustained depolarization, whereas $g_{\mathrm{K}}(t)$ activates sigmoidally after a delay and stays elevated.

## Gating variables

The model writes each voltage-dependent conductance as a maximal conductance times a product of dimensionless gating variables $n, m, h \in [0, 1]$:

$$
g_{\mathrm{K}} = \bar{g}_{\mathrm{K}}\,n^4, \qquad g_{\mathrm{Na}} = \bar{g}_{\mathrm{Na}}\,m^3 h,
$$

with maximal conductances $\bar{g}_{\mathrm{K}} = 36\;\mathrm{mS/cm}^2$, $\bar{g}_{\mathrm{Na}} = 120\;\mathrm{mS/cm}^2$, and constant leak conductance $g_L = 0.3\;\mathrm{mS/cm}^2$. Activation gates $n$ and $m$ increase with depolarization; the sodium inactivation gate $h$ decreases with depolarization. Each gate $x \in \{n, m, h\}$ obeys a first-order voltage-dependent relaxation ODE with opening rate $\alpha_x(V)$ and closing rate $\beta_x(V)$:

$$
\begin{aligned}
\frac{dx}{dt} &= \alpha_x(V)(1 - x) - \beta_x(V)\,x = \frac{x_\infty(V) - x}{\tau_x(V)}, \\
x_\infty(V) &= \frac{\alpha_x(V)}{\alpha_x(V) + \beta_x(V)}, \qquad \tau_x(V) = \frac{1}{\alpha_x(V) + \beta_x(V)}.
\end{aligned}
$$

During a voltage clamp at constant $V$, the exact closed-form relaxation from initial value $x_0$ is

$$
x(t) = x_\infty - (x_\infty - x_0)\,e^{-t/\tau_x}.
$$

At rest ($V = -65\;\mathrm{mV}$), the classic potassium rates give $\alpha_n = 0.0582\;\mathrm{ms}^{-1}$ and $\beta_n = 0.125\;\mathrm{ms}^{-1}$, yielding resting steady state and conductance:

$$
\begin{aligned}
n_\infty(-65\;\mathrm{mV}) &= \frac{0.0582}{0.0582 + 0.125} = 0.318, \qquad \tau_n(-65\;\mathrm{mV}) = \frac{1}{0.0582 + 0.125} = 5.46\;\mathrm{ms}, \\
g_{\mathrm{K}}(-65\;\mathrm{mV}) &= 36\,(0.318)^4 \approx 0.37\;\mathrm{mS/cm}^2.
\end{aligned}
$$

At a clamp potential of $V = 0\;\mathrm{mV}$, the three gating time constants separate sharply:

$$
\tau_m \approx 0.24\;\mathrm{ms} \;\ll\; \tau_h \approx 1.03\;\mathrm{ms} \;<\; \tau_n \approx 1.65\;\mathrm{ms}.
$$

Because $m$ moves four to seven times faster than $h$ and $n$, this timescale hierarchy governs every phase of the action potential.

The fourth power $n^4$ explains the nonlinear delay in potassium conductance rise. In the worked example below, $n$ increases from $0.318$ to $0.587$ within $1\;\mathrm{ms}$ of stepping to $0\;\mathrm{mV}$ (less than doubling), whereas $n^4$—and thus $g_{\mathrm{K}}$—rises roughly $11.6$-fold. Both $n(t)$ and $g_{\mathrm{K}}(t)$ stay continuous across the step, but their right-hand derivatives jump discontinuously when the voltage step changes $(\alpha_n, \beta_n)$:

$$
\left.\frac{dg_{\mathrm{K}}}{dt}\right|_{t=0^+} = 4\bar{g}_{\mathrm{K}}\,n_0^3\bigl[\alpha_{n,\mathrm{new}}(1 - n_0) - \beta_{n,\mathrm{new}}\,n_0\bigr] \approx 1.66155\;\mathrm{mS\cdot cm^{-2}\cdot ms^{-1}}.
$$

At $n_0 = 0.318$ with the worked-example rates at $0\;\mathrm{mV}$, this initial slope is about $1.66155\;\mathrm{mS/cm}^2$ per $\mathrm{ms}$, strictly nonzero. Zero initial slope would require either $n_0 = 0$ or a zero initial gate derivative $dn/dt|_{0^+} = 0$. Thus the fourth power generates a nonlinear upward-curving rise rather than a universal zero-slope start. The integer exponents $n^4$ and $m^3 h$ were chosen empirically to fit voltage-clamp delays; independent identical gates are a compact mathematical idealization of channel protein transitions.

## The action potential, step by step

1. **Upstroke.** A depolarizing stimulus elevates $V$. Because $\tau_m$ is shortest, $m$ rises within a fraction of a millisecond, boosting $g_{\mathrm{Na}} = \bar{g}_{\mathrm{Na}} m^3 h$. Inward $I_{\mathrm{Na}}$ drives further depolarization—a regenerative positive-feedback upstroke pushing $V$ toward $E_{\mathrm{Na}}$.
2. **Repolarization.** Over the next millisecond, $h$ falls (sodium inactivation) while $n$ rises (potassium activation). Outward $I_{\mathrm{K}}$ overtakes the declining inward $I_{\mathrm{Na}}$, pulling $V$ back down.
3. **Undershoot and recovery.** Because $n$ remains elevated and $h$ remains depressed after $V$ crosses rest, $V$ hyperpolarizes toward $E_{\mathrm{K}}$ before slowly relaxing back to $-65\;\mathrm{mV}$ as $n$ closes and $h$ recovers.

In the full classic model, a $1\;\mathrm{ms}$ pulse of $10\;\mu\mathrm{A/cm}^2$ evokes a spike that peaks near $+39\;\mathrm{mV}$ about $2.5\;\mathrm{ms}$ after pulse onset, remains above $0\;\mathrm{mV}$ for about $1.1\;\mathrm{ms}$, and undershoots to about $-76\;\mathrm{mV}$, close to $E_{\mathrm{K}}$. At the peak, $m \approx 0.90$, while $h$ has already fallen to about $0.33$ and $n$ has risen to about $0.51$.

## Threshold is a balance, not a fixed voltage

A spike initiates when depolarizing inward sodium current outruns outward potassium and leak currents ($|I_{\mathrm{Na}}| > I_{\mathrm{K}} + I_L$). Because this is a race between gates on different timescales, threshold depends on stimulus duration and rise rate. For rectangular pulses in the classic model, comparing threshold current and delivered charge density $Q_{\mathrm{th}} = I_{\mathrm{stim}}\Delta t$:

$$
\begin{aligned}
\Delta t = 1.0\;\mathrm{ms}:&\quad I_{\mathrm{th}} \approx 6.9\;\mu\mathrm{A/cm}^2 \implies Q_{\mathrm{th}} \approx 6.9\;\mathrm{nC/cm}^2, \\
\Delta t = 0.1\;\mathrm{ms}:&\quad I_{\mathrm{th}} \approx 65\;\mu\mathrm{A/cm}^2 \implies Q_{\mathrm{th}} \approx 6.5\;\mathrm{nC/cm}^2.
\end{aligned}
$$

The tenfold shorter pulse requires nearly tenfold higher current ($65$ vs. $6.9\;\mu\mathrm{A/cm}^2$) yet slightly less total charge ($6.5$ rather than $6.9\;\mathrm{nC/cm}^2$), because charging $C_m$ rapidly lets fast $m$-activation win before slower $h$-inactivation and $n$-activation catch up.

## Refractoriness

Immediately following a spike, low $h$ leaves few sodium channels available while elevated $n$ adds opposing outward potassium conductance. During the **absolute refractory period** no stimulus amplitude can fire a second spike; during the **relative refractory period** a stronger-than-baseline stimulus can trigger one. In the full model, a second $1\;\mathrm{ms}$ pulse of $10\;\mu\mathrm{A/cm}^2$ succeeds only about $15\;\mathrm{ms}$ after the first, whereas a fourfold stronger pulse ($40\;\mu\mathrm{A/cm}^2$) succeeds from about $9.5\;\mathrm{ms}$. Refractoriness bounds maximum firing rate and enforces unidirectional propagation along an axon.

## Common mistakes

- Treating threshold as a single fixed voltage rather than a kinetic balance that depends on depolarization rate.
- Omitting the exponents $n^4$ and $m^3$ when computing conductances from gating variables.
- Reading $\tau_x$ as total equilibration time rather than the $1 - e^{-1} \approx 63\%$ relaxation time.
- Attributing repolarization solely to sodium closing, when sodium inactivation ($h$) and potassium activation ($n$) act together.
- Reversing sign conventions and reading inward sodium current as positive under the outward-positive rule.
- Transplanting $6.3\;{^\circ\mathrm{C}}$ squid-axon parameter numbers directly onto mammalian neurons or cardiac cells.

## Worked example

**Problem.** Under a voltage clamp to $V = 0\;\mathrm{mV}$, the classic potassium rates are $\alpha_n = 0.552\;\mathrm{ms}^{-1}$ and $\beta_n = 0.0555\;\mathrm{ms}^{-1}$. Starting from resting $n_0 = 0.318$, compute $n_\infty$, $\tau_n$, and then $n$, $g_{\mathrm{K}}$, and $I_{\mathrm{K}}$ at $t = 1\;\mathrm{ms}$ after the step.

**Step 1–4: steady state, time constant, relaxation, conductance, and outward current.**

$$
\begin{aligned}
n_\infty &= \frac{0.552}{0.552 + 0.0555} = \mathbf{0.909}, \qquad \tau_n = \frac{1}{0.6075\;\mathrm{ms}^{-1}} = \mathbf{1.65\;\mathrm{ms}}, \\
n(1\;\mathrm{ms}) &= 0.909 - (0.909 - 0.318)\,e^{-1 / 1.65} = 0.909 - (0.591)(0.545) = \mathbf{0.587}, \\
g_{\mathrm{K}}(1\;\mathrm{ms}) &= (36\;\mathrm{mS/cm}^2)(0.587)^4 = (36)(0.1187) \approx \mathbf{4.27\;\mathrm{mS/cm}^2}, \\
I_{\mathrm{K}}(1\;\mathrm{ms}) &= g_{\mathrm{K}}(V - E_{\mathrm{K}}) = (4.27\;\mathrm{mS/cm}^2)\bigl(0 - (-77)\bigr)\;\mathrm{mV} \approx \mathbf{329\;\mu\mathrm{A/cm}^2}.
\end{aligned}
$$

Conductance rises to $4.27\;\mathrm{mS/cm}^2$—about $11.6$ times the resting $0.37\;\mathrm{mS/cm}^2$—driving an outward potassium current of $329\;\mu\mathrm{A/cm}^2$.

## Limits of this lesson

The model describes a uniformly polarized patch of squid axon at $6.3\;{^\circ\mathrm{C}}$ with deterministic, independent gates. Real membranes possess diverse channel populations, stochastic channel noise, temperature-dependent kinetics, and spatial morphology, and axonal propagation requires coupling these currents to the passive cable equation. The parameters are the classic set conventionally shifted to $-65\;\mathrm{mV}$ rest rather than measurements made for this course, and the empirical voltage dependence of $\alpha_x(V)$ and $\beta_x(V)$ is used without microscopic derivation. The quoted thresholds, spike shape, and refractory intervals are numerical outputs of the classic model under the specified pulses; they are not experimental human-tissue measurements, and nothing here describes stimulation of a person.
