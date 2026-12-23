# Filter loading, baseline and recovery

## Learning objectives

1. Calculate selected low-pass and high-pass responses with explicit frequency conventions.
2. Compare buffered transfer multiplication with an unbuffered passive ladder.
3. Distinguish baseline filtering, state recovery and information already lost to clipping.

## A transfer depends on the connections

The preserved first-order lesson describes an RC low-pass. Extend that idea by stating which node is observed and what load it drives. A transfer calculated for an unloaded capacitor node can change when the next stage draws current. Multiplying isolated block responses is valid only when their port assumptions remain compatible, such as an explicitly ideal buffer between them.

Under the $e^{j\omega t}$ phasor convention with angular frequency $\omega = 2\pi f$, the synthetic ideal first-order low-pass ($H_L$) and high-pass ($H_H$) transfer functions and their time constants are

$$
\begin{aligned}
H_L(j2\pi f) &= \frac{1}{1 + j\,(f/f_L)}, \qquad \tau_L = \frac{1}{2\pi f_L}, \\
H_H(j2\pi f) &= \frac{j\,(f/f_H)}{1 + j\,(f/f_H)}, \qquad \tau_H = \frac{1}{2\pi f_H}.
\end{aligned}
$$

For the low-pass cutoff $f_L = 10\,\mathrm{Hz}$ and the separate high-pass cutoff $f_H = 0.10\,\mathrm{Hz}$, evaluating both stages at $f = 1\,\mathrm{Hz}$ gives

$$
\begin{aligned}
\tau_L &= \frac{1}{2\pi(10\,\mathrm{Hz})} \approx 0.0159155\,\mathrm{s}, &
|H_L(j2\pi \cdot 1)| &= \frac{1}{\sqrt{1 + (0.1)^2}} = \frac{1}{\sqrt{1.01}} \approx 0.995037, &
\varphi_L &= -\arctan(0.1) \approx -5.710593^\circ, \\
\tau_H &= \frac{1}{2\pi(0.10\,\mathrm{Hz})} \approx 1.591549\,\mathrm{s}, &
|H_H(j2\pi \cdot 1)| &= \frac{10}{\sqrt{1 + 10^2}} = \frac{1}{\sqrt{1.01}} \approx 0.995037, &
\varphi_H &= +\arctan(0.1) \approx +5.710593^\circ.
\end{aligned}
$$

Angular frequency $\omega$ ($\mathrm{rad/s}$) and cyclic frequency $f$ ($\mathrm{Hz}$) must not be interchanged without the factor $2\pi$. Notice that $H_L$ and $H_H$ describe different observed nodes and opposite low-frequency limits ($H_L(0) = 1$, $H_H(0) = 0$) despite sharing the phrase first order.

## An ideal buffered band

If an ideal isolating buffer (infinite input impedance, zero output impedance) separates these two blocks, the cascade transfer is the algebraic product of the standalone responses:

$$
\begin{aligned}
H_{\mathrm{buf}}(j2\pi f) &= H_L(j2\pi f)\,H_H(j2\pi f) = \frac{j\,(f/f_H)}{\bigl(1 + j\,(f/f_L)\bigr)\bigl(1 + j\,(f/f_H)\bigr)}, \\
H_{\mathrm{buf}}(j2\pi \cdot 1\,\mathrm{Hz}) &= \frac{1}{1 + 0.1j}\cdot\frac{10j}{1 + 10j} = \frac{10j}{1 + 10.1j - 1} = \frac{10j}{10.1j} = \frac{100}{101} \approx 0.990099, \qquad \varphi_{\mathrm{net}} = 0^\circ.
\end{aligned}
$$

At $f = \sqrt{f_L f_H} = 1\,\mathrm{Hz}$, the magnitudes multiply to $100/101 \approx 0.990099$ and the phases add to zero for this constructed pair. Zero net phase at one frequency does not imply unit amplitude or a zero-delay waveform at every frequency. A broadband signal must be interpreted through the full frequency-dependent response.

At zero frequency ($f = 0$) the high-pass removes a constant component in the steady limit ($H_H(0) = 0$). At very high frequency ($f \gg f_L$) the low-pass attenuates rapidly varying components. The resulting selected band can be useful for a stated signal model, but neither cutoff establishes which components are biologically meaningful. An undesired baseline and a desired slow signal can occupy overlapping frequencies.

## A passive ladder gives a counterexample

Now construct two identical passive RC sections in cascade **without** an isolating buffer. Each section has series resistance $R = 1\,\mathrm{k\Omega}$, and each observed node ($V_1$ and $V_2$) has capacitance $C = 10\,\mu\mathrm{F}$ to return. The first section's output node $V_1$ drives the second resistor and capacitor directly. Setting $s = j\omega$, write KCL at node 2 and node 1:

$$
\begin{aligned}
\text{Node 2:} &\qquad \frac{V_1 - V_2}{R} = s C V_2 \implies V_1 = (1 + s R C)\,V_2, \\
\text{Node 1:} &\qquad \frac{V_s - V_1}{R} = s C V_1 + \frac{V_1 - V_2}{R} \implies V_s = (2 + s R C)\,V_1 - V_2.
\end{aligned}
$$

Substituting $V_1 = (1 + s R C)\,V_2$ into node 1 exposes the loading term explicitly and contrasts it with two ideally buffered sections:

$$
\begin{aligned}
V_s &= \bigl[(2 + s R C)(1 + s R C) - 1\bigr]\,V_2 = \bigl[1 + 3 s R C + (s R C)^2\bigr]\,V_2, \\
H_{\mathrm{ladder}}(s) &= \frac{V_2(s)}{V_s(s)} = \frac{1}{1 + 3 s R C + (s R C)^2}, \qquad
H_{\mathrm{buffered}}(s) = \frac{1}{(1 + s R C)^2} = \frac{1}{1 + 2 s R C + (s R C)^2}.
\end{aligned}
$$

The coefficient $3$ (rather than $2$) comes from inter-stage loading: current drawn by the second section loads the first capacitor node. Evaluating both models at the normalized frequency $\omega R C = 1$ (so $s R C = j$ and $(s R C)^2 = -1$) produces a sharp counterexample:

$$
\begin{aligned}
\left|H_{\mathrm{ladder}}(j)\right| &= \left|\frac{1}{1 + 3j - 1}\right| = \left|\frac{1}{3j}\right| = \frac{1}{3} \approx 0.333333, \\
\left|H_{\mathrm{buffered}}(j)\right| &= \left|\frac{1}{(1 + j)^2}\right| = \left|\frac{1}{2j}\right| = \frac{1}{2} = 0.500000.
\end{aligned}
$$

The discrepancy between $1/3$ and $1/2$ refutes blindly multiplying standalone transfer functions without checking port isolation. Real buffers also have finite bandwidth, noise and output limits, so declaring a buffer ideal is itself an assumption needing review.

## Baseline steps and state recovery

For an ideal first-order RC high-pass filter with time constant $\tau = R C$, KCL gives the differential equation $\tau\,\frac{dv_{\mathrm{out}}}{dt} + v_{\mathrm{out}} = \tau\,\frac{dv_{\mathrm{in}}}{dt}$. Driven by a unit voltage step $v_{\mathrm{in}}(t) = u(t)\,\mathrm{V}$ from an initially settled state ($v_C(0^-) = 0$, so $v_C(0^+) = 0$ and $v_{\mathrm{out}}(0^+) = 1\,\mathrm{V}$), the transient decay is

$$
\begin{aligned}
v_{\mathrm{out}}(t) &= e^{-t/\tau}\,\mathrm{V} \qquad (t > 0), \\
v_{\mathrm{out}}(\tau) &= e^{-1}\,\mathrm{V} \approx 0.367879\,\mathrm{V}, \qquad
v_{\mathrm{out}}(4\tau) = e^{-4}\,\mathrm{V} \approx 0.018316\,\mathrm{V}.
\end{aligned}
$$

The final limit $\lim_{t \to \infty} v_{\mathrm{out}}(t) = 0$ does not mean the step was never present. The circuit stores an initial-condition change across the capacitor and then relaxes toward a new steady state.

The step's initial response ($v_{\mathrm{out}}(0^+) = 1\,\mathrm{V}$) also differs sharply from steady DC gain ($H_H(0) = 0$). Substituting zero frequency into a steady transfer and predicting zero voltage at every instant after a step ignores the initial transient. A first-order model can check recovery time under stated state and linearity conditions, while saturation can create an entirely different recovery history.

## Filtering cannot undo earlier clipping

Suppose an upstream amplifier has already limited a signal to a rail via a hard clamp $y(t) = \mathrm{clip}\bigl(x(t),\,V_{\min},\,V_{\max}\bigr)$. Because this mapping is many-to-one on the saturated interval,

$$
x_1(t) \ne x_2(t) \;\text{ with }\; x_1(t),\,x_2(t) \ge V_{\max} \implies y_1(t) = y_2(t) = V_{\max},
$$

no downstream linear operator $H_{\mathrm{post}}$ (analog or digital) can invert the clip. A later linear filter can smooth the plateau or change its apparent duration, but the original unclipped amplitude is no longer uniquely represented in the recorded signal. A digital high-pass cannot recover that lost information merely by making the baseline look flatter.

The preserved channel case combines clipping during movement and drifting at rest. These observations can require distinct explanations. Gain or common-mode range may cause one, while interface polarization, bias return or filter state may contribute to another. A staged synthetic control should vary one informative input or model condition at a time rather than declare every slow trace a biological change.

The new lab uses a separately stipulated exponential offset with time constant $\tau_{\mathrm{lab}} = 0.50\,\mathrm{s}$. That is an observation-model construction, not the same as this high-pass cutoff's $\tau_H \approx 1.591549\,\mathrm{s}$. Similar-looking exponentials can arise from different models. Their fitted time constants need an independently justified circuit or interface interpretation before assigning a cause.

## Worked example

Calculate both isolated first-order responses at $1\,\mathrm{Hz}$ ($|H_L| = |H_H| \approx 0.995037$, $\varphi = \mp 5.710593^\circ$) and multiply ($100/101 \approx 0.990099$, zero net phase) only under the declared ideal-buffer condition. Derive the passive ladder $H_{\mathrm{ladder}}(s) = 1/[1 + 3sRC + (sRC)^2]$ from its two node equations and compare $1/3$ with $1/2$ at $\omega R C = 1$. For the independent high-pass step, retain the initial transient $e^{-t/\tau}$ and evaluate its remaining fraction ($0.367879$ at $1\tau$, $0.018316$ at $4\tau$). Keep these linear calculations separate from a saturated upstream stage.

## Common mistakes

Do not confuse frequency $f$ with angular frequency $\omega$, multiply loaded blocks as though isolated or use steady DC gain as an initial-step prediction. Do not treat a flatter trace as recovered clipped information, or identify a fitted exponential with a unique biological or circuit process.

## Limits of this lesson

All networks, cutoff values and steps are synthetic. Ideal buffers and linear RC models do not validate a real recording filter or recovery specification. No hardware or subject procedure is given. Original instruction has substantial AI assistance. Accessibility, qualified review and measured workload remain absent; the package stays partial, unreviewed and formative-only.
