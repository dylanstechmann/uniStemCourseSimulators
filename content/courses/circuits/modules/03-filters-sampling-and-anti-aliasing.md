# Filters, sampling, and anti-aliasing

An analog filter changes signal amplitude and phase as a function of frequency. Sampling then records values at discrete times. These steps solve different problems: a filter limits unwanted analog content before conversion, while a sampling rate determines which frequencies can be represented without overlap under ideal assumptions.

## First-order RC low-pass response

For a resistor $R$ in series with the input followed by a capacitor $C$ (complex impedance $Z_C = 1/(j\omega C)$) to the return node, with the output taken across the capacitor under no load, phasor voltage division gives the frequency response and cutoff frequency:

$$
\begin{aligned}
H(j\omega) &= \frac{V_{\mathrm{out}}(j\omega)}{V_{\mathrm{in}}(j\omega)} = \frac{1/(j\omega C)}{R + 1/(j\omega C)} = \frac{1}{1 + j\omega R C} = \frac{1}{1 + j\,(f/f_c)}, \\
\tau &= R C, \qquad \omega_c = \frac{1}{R C}, \qquad f_c = \frac{\omega_c}{2\pi} = \frac{1}{2\pi R C}.
\end{aligned}
$$

Taking the modulus and argument of $H(j\omega)$ yields the transfer magnitude, decibel gain, and phase shift at frequency $f$:

$$
\begin{aligned}
|H(f)| &= \frac{1}{\sqrt{1 + (f/f_c)^2}}, \qquad \varphi(f) = \angle H(j2\pi f) = -\arctan\!\left(\frac{f}{f_c}\right), \\
|H(f)|_{\mathrm{dB}} &= 20\log_{10}|H(f)| = -10\log_{10}\!\left(1 + \left(\frac{f}{f_c}\right)^2\right).
\end{aligned}
$$

At cutoff ($f = f_c$), the amplitude is $|H(f_c)| = 1/\sqrt{2} \approx 0.707$ of its low-frequency value, corresponding to $20\log_{10}(1/\sqrt{2}) \approx -3.01\,\mathrm{dB}$ (about $-3\,\mathrm{dB}$), and the phase is $\varphi(f_c) = -45^\circ$. Far above cutoff ($f \gg f_c$), $|H(f)| \approx f_c/f$, so $|H(f)|_{\mathrm{dB}} \approx -20\log_{10}(f/f_c)$: a single pole attenuates by about $20\,\mathrm{dB}$ per frequency decade. The cutoff is not a brick wall: components above it remain, and the phase also changes.

With $R = 1\,\mathrm{k\Omega} = 1000\,\Omega$ and $C = 10\,\mu\mathrm{F} = 10 \times 10^{-6}\,\mathrm{F}$, the time constant, cutoff frequency, and gain at $f = 20\,\mathrm{Hz}$ are

$$
\begin{aligned}
\tau &= R C = (1000\,\Omega)(10 \times 10^{-6}\,\mathrm{F}) = 0.01\,\mathrm{s}, \\
f_c &= \frac{1}{2\pi (0.01\,\mathrm{s})} \approx 15.9155\,\mathrm{Hz} \approx 15.9\,\mathrm{Hz}, \\
|H(20\,\mathrm{Hz})| &= \frac{1}{\sqrt{1 + (20/15.9155)^2}} \approx 0.622.
\end{aligned}
$$

A requirement to preserve a signal band and suppress interference therefore needs both an allowed in-band change and a specified out-of-band attenuation; selecting a cutoff alone does not answer either question.

## Sampling and frequency folding

Sampling a continuous-time signal $x(t)$ uniformly at rate $f_s = 1/T_s$ produces the discrete sequence $x[n] = x(n T_s)$ for integer $n$. For an ideally band-limited signal whose highest frequency is $f_{\max}$, uniform sampling requires the strict inequality

$$
f_s > 2 f_{\max} \qquad \Longleftrightarrow \qquad f_{\max} < f_N = \frac{f_s}{2}
$$

to reconstruct arbitrary phases without spectral overlap. The value $2 f_{\max}$ is a nominal Nyquist boundary, not a practical design target for a real signal and filter. At exactly the boundary ($f = f_s/2$), phase can be ambiguous: a $150\,\mathrm{Hz}$ sine sampled at $f_s = 300\,\mathrm{Hz}$ produces completely different sequences depending on its initial phase $\phi$:

$$
\begin{aligned}
\phi = 0: &\qquad x_1[n] = \sin\!\left(2\pi\,\frac{150}{300}\,n\right) = \sin(\pi n) = 0 \quad \forall\,n \in \mathbb{Z}, \\
\phi = \frac{\pi}{2}: &\qquad x_2[n] = \sin\!\left(\pi n + \frac{\pi}{2}\right) = \cos(\pi n) = (-1)^n.
\end{aligned}
$$

The zero-phase sine produces only zero-valued samples, while the quadrature phase produces a nonzero alternating sequence.

Frequencies separated by integer multiples of $f_s$ (or folded symmetrically around multiples of $f_s$) can produce the exact same sample sequence. For example, a $250\,\mathrm{Hz}$ cosine sampled at $f_s = 300\,\mathrm{samples/s}$ satisfies

$$
\begin{aligned}
\cos\!\left(2\pi\,\frac{250}{300}\,n\right) &= \cos\!\left(2\pi\,\frac{300 - 50}{300}\,n\right) \\
&= \cos\!\left(2\pi n - 2\pi\,\frac{50}{300}\,n\right) = \cos\!\left(2\pi\,\frac{50}{300}\,n\right)
\end{aligned}
$$

for every integer $n$, so it has the identical sample values as a $50\,\mathrm{Hz}$ cosine. Once high-frequency content has folded into the sampled band, a later digital filter cannot distinguish it from a genuine in-band signal.

## Filter before conversion

An anti-alias filter acts in the analog path before the ADC. Any out-of-band component at $f \ge f_s - f_{\mathrm{pass}}$ can fold into the retained signal band $[0, f_{\mathrm{pass}}]$, so the analog filter must satisfy a stop-band attenuation target before sampling:

$$
f_s > f_{\mathrm{pass}} + f_{\mathrm{stop}}, \qquad |H(f)|\,A_{\mathrm{int}}(f) \le \varepsilon_{\mathrm{alias}} \quad \text{for } f \ge f_{\mathrm{stop}}.
$$

Its stop-band attenuation should reduce out-of-band components enough that their aliased contribution is acceptable relative to the signal and converter range. Because practical filters have a finite transition band ($f_{\mathrm{stop}} > f_{\mathrm{pass}}$), the sampling rate usually sits well above twice the retained signal bandwidth, leaving room for the analog roll-off. A single RC pole may be insufficient when strong interference lies near the passband.

Sampling rate, analog bandwidth, ADC resolution, acquisition settling and clock timing must be considered together. More samples per second do not automatically improve analog bandwidth or remove noise. A sample-and-hold circuit may also need time to settle after a channel change. The preserved numeric item asks for the nominal $2 f_{\max}$ threshold; its key is unchanged, and it should not be read as a sufficient real acquisition specification.

The equations use idealized linear components and uniform timing. Component tolerance, loading, source impedance and converter behavior alter a real response. The examples specify no hardware or clinical measurement procedure.
