# First-order frequency response: an RC low-pass filter for a biological signal

Biological signals are measured alongside noise: electrical interference, thermal noise in amplifiers, and fast fluctuations unrelated to the biology. The simplest defense is a resistor and capacitor arranged as a low-pass filter. Its behavior is fully described by one number, the time constant, which sets a cutoff frequency, and by a frequency response that tells how much each frequency is passed and delayed. This lesson computes those quantities for a synthetic recording front end and shows why a single RC stage is often not enough to prevent aliasing.

## Learning objectives

By the end of this lesson, you should be able to:

1. Derive the transfer function of an RC low-pass filter and compute its time constant and cutoff frequency.
2. Calculate the gain (as a ratio and in decibels) and the phase shift at a given frequency.
3. Evaluate whether a first-order filter adequately suppresses noise and aliasing for a chosen sampling rate.

## The circuit and its transfer function

A resistor $R$ in series with the signal and a capacitor $C$ from the output to ground form a voltage divider whose lower element has complex impedance $Z_C(j\omega) = 1/(j\omega C)$. With no load drawing current from the output node, the ratio of output to input phasor voltage is

$$
H(j\omega) = \frac{V_{\mathrm{out}}(j\omega)}{V_{\mathrm{in}}(j\omega)} = \frac{1/(j\omega C)}{R + 1/(j\omega C)} = \frac{1}{1 + j\omega R C}.
$$

The **time constant** $\tau = R C$ governs the zero-initial-state step response, while the **cutoff frequency** $f_c = 1/(2\pi R C)$ is the frequency where the output power falls to half ($|H(f_c)|^2 = 1/2$, amplitude $1/\sqrt{2}$):

$$
\begin{aligned}
\tau &= R C, \qquad V_{\mathrm{out}}(t) = V_{\mathrm{in}}\left(1 - e^{-t/\tau}\right) \quad (t \ge 0), \\
\omega_c &= \frac{1}{\tau} = \frac{1}{R C}, \qquad f_c = \frac{\omega_c}{2\pi} = \frac{1}{2\pi R C}.
\end{aligned}
$$

**Synthetic front end:** With $R = 10\,\mathrm{k\Omega} = 10^4\,\Omega$ and $C = 10\,\mathrm{nF} = 10 \times 10^{-9}\,\mathrm{F}$,

$$
\begin{aligned}
\tau &= R C = (10^4\,\Omega)(10 \times 10^{-9}\,\mathrm{F}) = 1.0 \times 10^{-4}\,\mathrm{s} = 0.10\,\mathrm{ms}, \\
f_c &= \frac{1}{2\pi (1.0 \times 10^{-4}\,\mathrm{s})} \approx 1591.5\,\mathrm{Hz}.
\end{aligned}
$$

## Gain and phase

Substituting $\omega R C = f/f_c$ into $H(j\omega) = 1/(1 + j f/f_c)$ gives the magnitude, decibel gain, and phase shift:

$$
\begin{aligned}
|H(f)| &= \frac{1}{\sqrt{1 + (f/f_c)^2}}, \qquad \varphi(f) = -\arctan\!\left(\frac{f}{f_c}\right), \\
|H(f)|_{\mathrm{dB}} &= 20\log_{10}|H(f)| = -10\log_{10}\!\left(1 + \left(\frac{f}{f_c}\right)^2\right).
\end{aligned}
$$

Evaluating these formulas for the synthetic front end ($f_c = 1591.5\,\mathrm{Hz}$) across three frequencies yields:

$$
\begin{aligned}
f = 100\,\mathrm{Hz}: &\qquad |H| = \frac{1}{\sqrt{1 + (100/1591.5)^2}} \approx 0.9980, \qquad \varphi = -\arctan\!\left(\frac{100}{1591.5}\right) \approx -3.60^\circ, \\
f = f_c = 1591.5\,\mathrm{Hz}: &\qquad |H| = \frac{1}{\sqrt{2}} \approx 0.707 \;\;(-3.0\,\mathrm{dB}), \qquad \varphi = -\arctan(1) = -45^\circ, \\
f = 10\,\mathrm{kHz}: &\qquad |H| = \frac{1}{\sqrt{1 + (10000/1591.5)^2}} \approx 0.1572, \qquad |H|_{\mathrm{dB}} = 20\log_{10}(0.1572) \approx -16.1\,\mathrm{dB}.
\end{aligned}
$$

- At the signal frequency $100\,\mathrm{Hz}$: $|H| = 0.9980$ (essentially unchanged), $\varphi = -3.60^\circ$.
- At $f_c$: $|H| = 0.707$ ($-3\,\mathrm{dB}$) and $\varphi = -45^\circ$.
- At $10\,\mathrm{kHz}$ interference: $|H| = 0.1572$, which is $-16.1\,\mathrm{dB}$.

Well above $f_c$ ($f \gg f_c$), the gain approaches $|H(f)| \approx f_c/f$, falling by a factor of $10$ per decade of frequency, or $-20\,\mathrm{dB}$ per decade. Decibels for amplitude ratios use $20\log_{10}|H|$ (because power scales as $|H|^2$ and $10\log_{10}|H|^2 = 20\log_{10}|H|$).

Phase matters when timing matters. Because the phase delay $\tau_p(f) = -\varphi(f)/(2\pi f)$ varies with frequency across a nonlinear phase curve, a filter delays different frequencies by different amounts, which distorts the shape of signals with sharp features. Comparing the time of a peak before and after filtering, or between channels filtered differently, can mislead.

## Sampling and aliasing

A digitizer sampling at $f_s$ can represent frequencies unambiguously only up to $f_s/2$ (the Nyquist frequency). Anything above $f_s/2$ folds back and appears as a false lower frequency, indistinguishable from real signal once sampled. An analog filter before the converter must therefore reduce content above $f_s/2$ to below the converter's resolution.

With $f_s = 2000\,\mathrm{Hz}$, the Nyquist frequency is $f_N = f_s/2 = 1000\,\mathrm{Hz}$, where this first-order filter still passes most of the amplitude:

$$
\begin{aligned}
|H(1000\,\mathrm{Hz})| &= \frac{1}{\sqrt{1 + (1000/1591.5)^2}} \approx 0.847 \quad (-1.44\,\mathrm{dB}), \\
|H(10\,\mathrm{kHz})| &\approx 0.1572 \approx 16\%.
\end{aligned}
$$

Passing $0.847$ of the amplitude at the Nyquist frequency offers almost no anti-aliasing protection. Even at $10\,\mathrm{kHz}$ it passes $16\%$ of the interference, which would alias to a false low-frequency component. A first-order filter rolls off too gently for this job. Options are a higher-order filter (each additional pole adds $-20\,\mathrm{dB}$ per decade, giving $-20n\,\mathrm{dB/decade}$ for order $n$), a lower cutoff (at the cost of distorting the signal), or sampling faster and filtering digitally.

## Designing the cutoff

Choosing $f_c$ is a compromise between three things: keeping the signal band (here up to a few hundred hertz) nearly flat in gain and phase, attenuating noise and anything above the Nyquist frequency, and keeping component values practical. A common starting point is to set $f_c$ a few times above the highest frequency of interest, then check gain and phase at that frequency. If that leaves too much at the Nyquist frequency, a single RC stage cannot meet both goals, and the remedy is more filter order or a higher sampling rate, not a different single $R$ or $C$.

Real components have tolerances. Differentiating $\ln f_c = -\ln(2\pi) - \ln R - \ln C$ gives the first-order relative shift:

$$
\left|\frac{\Delta f_c}{f_c}\right| \lesssim \left|\frac{\Delta R}{R}\right| + \left|\frac{\Delta C}{C}\right|.
$$

A $5\%$ resistor and a $10\%$ capacitor give a cutoff that can be off by roughly $15\%$, so the design should not depend on $f_c$ being exact.

## Common mistakes

- Using $\omega$ ($\mathrm{rad/s}$) and $f$ ($\mathrm{Hz}$) interchangeably; $f_c = 1/(2\pi R C)$, whereas $\omega_c = 1/(R C)$.
- Computing decibels as $10\log_{10}$ for an amplitude ratio (that formula is for power).
- Assuming a filter removes everything above its cutoff; at the cutoff it passes $70.7\%$.
- Forgetting that aliasing cannot be undone after sampling.

## Worked example

**Problem.** You need the $10\,\mathrm{kHz}$ interference reduced to $1\%$ of its amplitude ($|H(10\,\mathrm{kHz})| = 0.01$) with a single RC stage. What cutoff $f_c$ is required, and what happens to the $100\,\mathrm{Hz}$ signal?

**Step 1.** For $f \gg f_c$, use the high-frequency asymptote $|H(f)| \approx f_c/f$:

$$
\frac{f_c}{10000\,\mathrm{Hz}} \approx 0.01 \implies f_c \approx 0.01 \times 10000\,\mathrm{Hz} = 100\,\mathrm{Hz}.
$$

**Step 2.** Evaluate magnitude and phase at the $100\,\mathrm{Hz}$ signal frequency with $f_c = 100\,\mathrm{Hz}$:

$$
|H(100\,\mathrm{Hz})| = \frac{1}{\sqrt{1 + (100/100)^2}} = \frac{1}{\sqrt{2}} \approx 0.707, \qquad \varphi(100\,\mathrm{Hz}) = -\arctan(1) = -45^\circ.
$$

**Step 3.** The interference requirement costs $1 - 0.707 \approx 29\%$ of the signal amplitude and a large $-45^\circ$ phase shift. The first-order filter cannot separate signals only two decades apart without harming the signal, which is why recording systems use sharper filters.

## Limits of this lesson

Component values are synthetic. The analysis assumes ideal components, a source with negligible resistance and a load with very high impedance; otherwise source and load resistances shift the cutoff (see the sensor-loading lesson).
