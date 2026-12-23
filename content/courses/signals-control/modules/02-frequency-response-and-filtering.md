# Frequency response and filtering

## Learning objectives

1. Calculate the magnitude and phase response of a first-order low-pass system at a stated sinusoidal frequency, including its cutoff frequency.
2. Explain why filtering must precede sampling when a signal contains frequencies above the Nyquist limit, and calculate a simple alias.

## Ask how the model responds at one frequency

An input signal can contain slow trends, periodic components and faster fluctuations at the same time. A stable linear time-invariant (LTI) system treats a sinusoid especially simply because complex exponentials $e^{j\omega t}$ are eigenfunctions of convolution. Driving a causal BIBO-stable LTI system with $u(t) = A\cos(\omega t) = \Re\{A\,e^{j\omega t}\}$ (angular frequency $\omega = 2\pi f$ in $\mathrm{rad/s}$) produces, after any transient decays, a steady-state sinusoid at the exact same frequency whose amplitude and phase are governed by $G(j\omega)$:

$$
\begin{aligned}
y_{\mathrm{ss}}(t) &= \int_0^{\infty} h(\tau)\,A\cos\bigl(\omega(t - \tau)\bigr)\,d\tau = \Re\!\left\{A\,e^{j\omega t} \int_0^{\infty} h(\tau)\,e^{-j\omega\tau}\,d\tau\right\} \\
&= \Re\!\left\{A\,G(j\omega)\,e^{j\omega t}\right\} = A\,|G(j\omega)|\,\cos\!\bigl(\omega t + \angle G(j\omega)\bigr),
\end{aligned}
$$

where the **frequency response** $G(j\omega)$ is the transfer function evaluated along the imaginary axis $s = j\omega$.

The magnitude $|G(j\omega)|$ is the output-to-input amplitude ratio for the sinusoid, and the argument or phase $\angle G(j\omega)$ is the output phase relative to the input. If $|G(j\omega)| = 0.5$, a $2$-unit sinusoidal amplitude becomes $1$ unit at steady state. A negative phase means the output lags the input under the usual sinusoidal convention. The [MIT OpenCourseWare frequency-response lecture](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-9-frequency-response/) develops this representation. Frequency response is a steady-state description: an abrupt start or a changing signal can also produce transients that are not summarized by one amplitude ratio at one frequency.

The qualification “stable LTI” matters. A nonlinear clipper can create new harmonics instead of merely scaling and shifting one sinusoid. A time-varying process may respond differently at different times. An unstable model may not settle to a bounded sinusoidal steady state. For a real measurement, the transfer function should represent the system between the chosen input and output points, including every component inside that boundary.

## Work through a first-order low-pass filter

For a unity-gain first-order low-pass system with time constant $\tau > 0$, setting $s = j\omega$ and rationalizing the complex denominator isolates its real part, imaginary part, magnitude, and phase:

$$
\begin{aligned}
G(s) &= \frac{1}{\tau s + 1}, \\
G(j\omega) &= \frac{1}{1 + j\omega\tau} = \frac{1 - j\omega\tau}{1 + (\omega\tau)^2}, \\
|G(j\omega)| &= \frac{1}{\sqrt{1 + (\omega\tau)^2}}, \qquad \angle G(j\omega) = -\arctan(\omega\tau).
\end{aligned}
$$

Both magnitude and phase depend only on the dimensionless product $\omega\tau$ (since $[\omega] = \mathrm{rad/s}$ and $[\tau] = \mathrm{s}$). In the low- and high-frequency asymptotic limits:

$$
\begin{aligned}
\omega\tau \ll 1: &\quad |G(j\omega)| \approx 1, \qquad \angle G(j\omega) \approx -\omega\tau \to 0^\circ, \\
\omega\tau \gg 1: &\quad |G(j\omega)| \approx \frac{1}{\omega\tau}, \qquad \angle G(j\omega) \to -90^\circ.
\end{aligned}
$$

Thus slow signals pass almost unchanged, whereas fast variations are attenuated inversely with frequency and lagged toward $-90^\circ$.

The conventional **cutoff frequency** of this first-order low-pass occurs where $\omega_c\tau = 1$, giving $\omega_c = 1/\tau$ in $\mathrm{rad/s}$ or $f_c = 1/(2\pi\tau)$ in $\mathrm{Hz}$. Substituting $\omega_c\tau = 1$ yields the half-power ($-3\,\mathrm{dB}$) point:

$$
\begin{aligned}
\omega_c &= \frac{1}{\tau}, \qquad f_c = \frac{\omega_c}{2\pi} = \frac{1}{2\pi\tau}, \\
|G(j\omega_c)| &= \frac{1}{\sqrt{1 + 1^2}} = \frac{1}{\sqrt{2}} \approx 0.707, \qquad \angle G(j\omega_c) = -\arctan(1) = -45^\circ, \\
20\log_{10}|G(j\omega_c)| &= 20\log_{10}\!\left(\frac{1}{\sqrt{2}}\right) = -10\log_{10}(2) \approx -3.01\,\mathrm{dB}.
\end{aligned}
$$

“Cutoff” here names a standard point for this first-order response; other filter families and applications can define their useful passband using a different criterion.

Evaluating $f_c$ and the one-decade-above-cutoff response for concrete time constants verifies the inverse relationship between $\tau$ and bandwidth:

$$
\begin{aligned}
\tau = 0.05\,\mathrm{s} &\implies f_c = \frac{1}{2\pi \times 0.05\,\mathrm{s}} \approx 3.18\,\mathrm{Hz}, \\
\tau = 0.10\,\mathrm{s} &\implies f_c = \frac{1}{2\pi \times 0.10\,\mathrm{s}} \approx 1.59\,\mathrm{Hz}, \\
\omega\tau = 10 &\implies |G(j10/\tau)| = \frac{1}{\sqrt{1 + 10^2}} = \frac{1}{\sqrt{101}} \approx 0.0995, \qquad \angle G(j10/\tau) = -\arctan(10) \approx -84.3^\circ.
\end{aligned}
$$

Doubling the time constant halves the cutoff frequency, so the slower filter begins attenuating earlier. This inverse relation is easy to reverse accidentally: a larger time constant never produces a higher cutoff. The preserved week-4 practice item asks for the $\tau = 0.05\,\mathrm{s}$ calculation, whose keyed value is $3.18\,\mathrm{Hz}$. At one decade above cutoff ($\omega\tau = 10$), the output amplitude drops to roughly one tenth of the input amplitude and the phase lag is nearly $-84.3^\circ$. These are calculations for the ideal first-order model, not measured performance values for a particular sensor.

## Gain and phase describe different costs

Filtering changes more than amplitude. A low-pass filter can reduce a fast disturbance, but its phase lag $\angle G(j\omega) = -\arctan(\omega\tau)$ shifts a sinusoidal feature in time by the **phase delay**

$$
\Delta t_{\mathrm{phase}}(\omega) = -\frac{\angle G(j\omega)}{\omega} = \frac{\arctan(\omega\tau)}{\omega}, \qquad \lim_{\omega \to 0} \Delta t_{\mathrm{phase}}(\omega) = \tau.
$$

In an isolated measurement, this lag delays when a waveform peak appears. Inside a feedback loop, that same phase shift reduces stability margin near the frequency where loop gain is near unity. The later Bode-plot and feedback-case lessons calculate those loop effects; this reading uses the filter's single-system response and does not specify any controller tuning.

The filter time constant should therefore be related to the frequencies that matter to the measurement. A physiological trend may occupy a low-frequency band while electrical interference lies higher, but no universal cutoff follows from those labels alone. A useful design statement names the passband to retain, the unwanted band to attenuate, the acceptable amplitude error and phase delay, and the system boundary being measured. Instrument noise, sensor dynamics and downstream feedback can all change the decision.

## Sampling creates aliases

A digital sampler records values at discrete instants $t_k = kT_s$ ($k \in \mathbb{Z}$) separated by the **sampling period** $T_s$, with **sampling frequency** $f_s = 1/T_s$. Because $2\pi n k$ is an integer multiple of $2\pi$ for every integer $n$ and sample index $k$, two continuous sinusoids differing by an integer multiple of $f_s$ (or symmetric across a multiple of $f_s$) produce the exact same sample sequence:

$$
\begin{aligned}
x[k] &= \cos(2\pi f k T_s) = \cos\!\left(2\pi\,\frac{f}{f_s}\,k\right) = \cos\!\left(2\pi\,\frac{f - n f_s}{f_s}\,k\right) = \cos\!\left(2\pi\,\frac{|f - n f_s|}{f_s}\,k\right), \\
f_N &= \frac{f_s}{2}, \qquad f_{\mathrm{alias}} = \min_{n \in \mathbb{Z}} |f - n f_s| \in \left[0,\,\frac{f_s}{2}\right].
\end{aligned}
$$

Any sinusoid above the **Nyquist frequency** $f_N = f_s/2$ folds into $[0, f_s/2]$. That ambiguity is **aliasing**: once samples have been recorded, the data alone generally cannot tell which compatible continuous frequency was present.

For the preserved example, a $120\,\mathrm{Hz}$ interference tone is sampled at $f_s = 200\,\mathrm{Hz}$ ($T_s = 0.005\,\mathrm{s}$), so the Nyquist frequency is $f_N = 100\,\mathrm{Hz}$. Taking $n = 1$ folds the tone directly into the baseband:

$$
\begin{aligned}
f_N &= \frac{200\,\mathrm{Hz}}{2} = 100\,\mathrm{Hz} < 120\,\mathrm{Hz}, \\
f_{\mathrm{alias}} &= |120\,\mathrm{Hz} - 200\,\mathrm{Hz}| = 80\,\mathrm{Hz}, \\
\cos\!\left(2\pi\cdot\frac{120}{200}\,k\right) &= \cos\!\left(2\pi k - 2\pi\cdot\frac{80}{200}\,k\right) = \cos\!\left(2\pi\cdot\frac{80}{200}\,k\right) \qquad \forall\, k \in \mathbb{Z}.
\end{aligned}
$$

The sampled record therefore contains a component at $80\,\mathrm{Hz}$, which is sample-for-sample indistinguishable from a genuine $80\,\mathrm{Hz}$ input under this sampling setup. The preserved alias question's answer is $80\,\mathrm{Hz}$.

An **anti-alias filter** must act on the analog signal before the sampler. A digital filter applied after conversion can attenuate the recorded $80\,\mathrm{Hz}$ component, but it cannot determine whether that component came from a genuine $80\,\mathrm{Hz}$ signal or an aliased $120\,\mathrm{Hz}$ signal. The [MIT OpenCourseWare sampling lecture](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-21-sampling/) discusses sampling and anti-alias filtering. Ideal bandlimited signals can be reconstructed when the sampling conditions are met; practical measurements need margin for finite filter roll-off, noise and frequency content beyond the nominal band edge.

The Nyquist condition is not a recommendation to set the sample rate at exactly twice the highest expected component and assume the hardware is safe. A real anti-alias filter needs a transition band between frequencies to retain and frequencies to suppress, and components above Nyquist must be attenuated before sampling to an acceptable level. The required suppression depends on signal amplitudes, measurement error and the later analysis. This lesson explains the mechanism and the preserved arithmetic; it does not prescribe acquisition settings for a real instrument.

## Connect the model to a measured signal

Frequency-response calculations assume a model, while recorded data include sensor noise, offsets, quantization and finite duration. An observed spectral component may be a true process oscillation, a sensor artifact, a sampled alias or a combination. The transfer function, sampling rate and pre-sampling filter all influence what remains distinguishable. A model that attenuates frequencies can clarify a signal, but lost information cannot be recreated just by smoothing the sampled record.

For a first-order low-pass, verify $\tau$ is in seconds before using $f_c = 1/(2\pi\tau)$, report frequency in hertz, and check that increasing $\tau$ lowers $f_c$. For aliasing, compare the tone with $f_s/2$, state that the filter must precede sampling, and compute the folded frequency in $[0, f_s/2]$. These checks preserve the distinction between a continuous-time response model and a discrete measurement. Later units examine Bode plots, detailed sampling rules, implementation phase costs and the consequences of adding a sensor filter inside a loop.
