# Sampling Theorem, Nyquist Rate, Aliasing, and Zero-Order-Hold Reconstruction

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF-licensing or medical-device claims.

## 1. Impulse-Train Sampling and Spectral Replication

Ideal uniform sampling at period $T_s$ (rate $f_s = 1/T_s$, angular rate $\omega_s = 2\pi f_s$) multiplies $x(t)$ by a Dirac comb $p(t) = \sum_{n=-\infty}^{\infty} \delta(t - n T_s)$. Because $P(j\omega) = \frac{2\pi}{T_s}\sum_{k=-\infty}^{\infty} \delta(\omega - k\omega_s)$, time multiplication produces shifted, scaled spectral replicas:

$$X_p(j\omega) = \frac{1}{T_s} \sum_{k=-\infty}^{\infty} X\!\left(j(\omega - k\omega_s)\right).$$

If $x(t)$ is strictly bandlimited such that $X(j\omega) = 0$ for $|\omega| > \omega_M$ (equivalently $|f| > f_{\max}$), adjacent spectral copies do not overlap provided $\omega_s > 2\omega_M$, or $f_s > 2 f_{\max}$. The **Nyquist rate** is $f_{\text{Nyquist}} = 2 f_{\max}$, and the **Nyquist frequency** (folding limit) for a fixed sampler is $f_s / 2$. Under strict oversampling ($f_s > 2 f_{\max}$), an ideal low-pass reconstruction filter of gain $T_s$ and cutoff $\omega_c \in (\omega_M, \omega_s - \omega_M)$ recovers $x(t)$ exactly via Whittaker–Shannon sinc interpolation:

$$x(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\text{sinc}\!\left(\frac{t - n T_s}{T_s}\right).$$

Note that if a pure tone sits right at $f_0 = f_s / 2$ (like $\sin(\pi f_s t)$), sampling at $t = n T_s$ produces identically zero samples ($\sin(\pi n) = 0$), demonstrating why strict inequality $f_s > 2 f_{\max}$ is required for sinusoidal line spectra.

## 2. Aliasing and Frequency Folding

When an unattenuated real sinusoid $\cos(2\pi f_0 t)$ exceeds the Nyquist limit $f_s/2$, its positive and negative spectral lines $\pm f_0$ fold by integer multiples of $f_s$ into the principal baseband $[0, f_s/2]$ at the unique apparent frequency:

$$f_{\text{alias}} = \left|f_0 - k f_s\right|, \qquad k = \text{round}\!\left(\frac{f_0}{f_s}\right) \in \mathbb{Z},$$

so that $0 \le f_{\text{alias}} \le f_s / 2$. Without an analog anti-aliasing filter prior to sampling, aliased energy becomes permanently indistinguishable from true baseband content at a single fixed sample rate $f_s$.

## 3. Practical Zero-Order-Hold (ZOH) Reconstruction

Digital-to-analog converters commonly hold each sample constant over $[n T_s, (n+1) T_s)$, corresponding to convolution of the impulse train with $h_{\text{ZOH}}(t) = u(t) - u(t - T_s)$. Taking the CTFT of $h_{\text{ZOH}}(t)$ yields:

$$H_{\text{ZOH}}(j 2\pi f) = T_s\,\text{sinc}(f T_s)\,e^{-j\pi f T_s}.$$

Normalized by DC gain $T_s$, the ZOH introduces two predictable non-idealities:
1. **Sinc aperture droop:** Magnitude attenuates by $|\text{sinc}(f / f_s)|$ inside the passband (dropping to $2/\pi \approx -3.92\text{ dB}$ at $f_s/2$) while leaving residual sidelobe images at $f_s \pm f_0$ that require a downstream analog smoothing filter.
2. **Half-sample group delay:** The linear phase term $-\pi f T_s = -\omega (T_s / 2)$ adds an exact constant delay of $T_s / 2$ seconds across all frequencies.

## 4. Worked Example: Modulated Bandwidth, Aliasing, and ZOH Droop

1. **Modulated Nyquist Rate:** Consider $x(t) = 2\,\text{sinc}(300 t)\cos(2\pi \cdot 900 t)$. The baseband $\text{sinc}(300 t)$ has rectangular spectrum on $[-150, 150]\text{ Hz}$ (since $\text{sinc}(2 B t)$ has cutoff $B = 150\text{ Hz}$); modulation shifts its edges to $900 \pm 150\text{ Hz}$, giving $f_{\max} = 1050\text{ Hz}$ and $f_{\text{Nyquist}} = 2100\text{ Hz}$.
2. **Alias Folding:** Sampling a $1900\text{ Hz}$ cosine at $f_s = 1200\text{ Hz}$ gives $k = \text{round}(1900/1200) = 2$, so $f_{\text{alias}} = |1900 - 2400| = 500\text{ Hz}$.
3. **ZOH Normalized Gain and Delay:** At $f_s = 2000\text{ Hz}$ ($T_s = 0.5\text{ ms}$) and $f = 500\text{ Hz} = f_s/4$, normalized gain is $\text{sinc}(0.25) = \frac{2\sqrt{2}}{\pi} \approx 0.9003$ and constant ZOH delay is $T_s/2 = 0.25\text{ ms}$.

## 5. Model Assumptions and Scope Boundaries

Ideal sampling assumes zero aperture jitter and uniform clock spacing; ADC amplitude quantization noise and analog anti-aliasing circuit component tolerances are excluded from this analytical model.
