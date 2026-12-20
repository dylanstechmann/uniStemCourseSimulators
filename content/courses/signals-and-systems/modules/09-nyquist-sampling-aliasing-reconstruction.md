# Sampling Theorem, Nyquist Rate, Aliasing, and Zero-Order-Hold Reconstruction

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF-licensing or medical-device claims.

## 1. Impulse-Train Sampling, Nyquist Criterion, and Aliasing

Ideal uniform sampling at period $T_s$ (rate $f_s = 1/T_s$, angular rate $\omega_s = 2\pi f_s$) multiplies $x(t)$ by a Dirac comb $p(t) = \sum_{n=-\infty}^{\infty} \delta(t - n T_s)$, producing spectral replicas spaced by $\omega_s$:

$$X_s(j\omega) = \frac{1}{T_s} \sum_{k=-\infty}^{\infty} X\!\left(j(\omega - k\omega_s)\right).$$

If $x(t)$ is strictly bandlimited such that $X(j\omega) = 0$ for $|\omega| > \omega_M$ (equivalently $|f| > f_{\max}$), adjacent spectral copies stay disjoint whenever $\omega_s > 2\omega_M$ ($f_s > 2 f_{\max}$). The **Nyquist rate** is $f_{\text{Nyquist}} = 2 f_{\max}$ and the **Nyquist frequency** (folding boundary) is $f_s / 2$. Note that sampling a pure sine $\sin(\pi f_s t)$ right at $f_0 = f_s / 2$ yields identically zero samples $\sin(\pi n) = 0$, proving why strict inequality $f_s > 2 f_{\max}$ is essential for line spectra.

When an unattenuated real sinusoid $\cos(2\pi f_0 t)$ exceeds $f_s / 2$, its spectral lines $\pm f_0$ fold into the principal baseband $[0, f_s / 2]$ at the apparent aliased frequency:

$$f_{\text{alias}} = \left|f_0 - k f_s\right|, \qquad k = \mathrm{round}\!\left(\frac{f_0}{f_s}\right) \in \mathbb{Z}.$$

Without an analog anti-aliasing filter prior to sampling, aliased energy becomes permanently indistinguishable from genuine baseband tones at a single fixed sample rate $f_s$.

## 2. First-Principles Derivation

### A. Impulse-Train Sampling via Poisson Summation Proof

Because the Dirac comb $p(t) = \sum_{n=-\infty}^{\infty} \delta(t - n T_s)$ is strictly periodic with period $T_s$ ($\omega_s = 2\pi / T_s$), expand $p(t)$ in its Continuous-Time Fourier Series over $(-T_s/2, T_s/2)$ where only the single impulse $\delta(t)$ lies inside the interval:

$$a_k = \frac{1}{T_s}\int_{-T_s/2}^{T_s/2} \delta(t)\,e^{-j k\omega_s t}\,dt = \frac{1}{T_s} \qquad \forall\, k \in \mathbb{Z}.$$

Hence $p(t) = \frac{1}{T_s}\sum_{k=-\infty}^{\infty} e^{j k\omega_s t}$. Transforming term-by-term with $\mathcal{F}\{e^{j k\omega_s t}\} = 2\pi\delta(\omega - k\omega_s)$ produces the dual frequency-domain comb:

$$P(j\omega) = \frac{2\pi}{T_s}\sum_{k=-\infty}^{\infty} \delta(\omega - k\omega_s).$$

Multiplying $x_s(t) = x(t)\,p(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\delta(t - n T_s)$ corresponds in frequency to $\frac{1}{2\pi}(X * P)(j\omega)$:

$$X_s(j\omega) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(j\theta)\,\frac{2\pi}{T_s}\sum_{k=-\infty}^{\infty} \delta(\omega - \theta - k\omega_s)\,d\theta = \frac{1}{T_s}\sum_{k=-\infty}^{\infty} X\!\left(j(\omega - k\omega_s)\right).$$

Equating this directly to the CTFT of $x_s(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\delta(t - n T_s)$ yields the **Poisson summation identity** linking the discrete-time DTFT $X_d(e^{j\Omega})$ (at normalized digital frequency $\Omega = \omega T_s$) to continuous spectra:

$$X_d(e^{j\omega T_s}) = \sum_{n=-\infty}^{\infty} x(n T_s)\,e^{-j\omega n T_s} = \frac{1}{T_s}\sum_{k=-\infty}^{\infty} X\!\left(j(\omega - k\omega_s)\right).$$

### B. Nyquist–Shannon Whittaker Sinc Interpolation Reconstruction Proof

Assume $X(j\omega) = 0$ for $|\omega| > \omega_M$ and choose sampling rate $\omega_s > 2\omega_M$. Because the nearest shifted replicas ($k = \pm 1$) occupy $[\omega_s - \omega_M, \omega_s + \omega_M]$ and $[-\omega_s - \omega_M, -\omega_s + \omega_M]$, the guard band $(\omega_M, \omega_s - \omega_M)$ is empty. Pass $x_s(t)$ through an ideal reconstruction low-pass filter of gain $T_s$ and cutoff $\omega_c = \omega_s / 2 = \pi / T_s$:

$$H_r(j\omega) = \begin{cases} T_s, & |\omega| \le \pi / T_s, \\ 0, & |\omega| > \pi / T_s. \end{cases}$$

In the frequency domain, $H_r(j\omega)$ isolates the $k = 0$ replica and cancels the $1/T_s$ scaling:

$$X_r(j\omega) = H_r(j\omega)\,X_s(j\omega) = T_s \cdot \frac{1}{T_s} X(j\omega) = X(j\omega).$$

Inverting $H_r(j\omega)$ yields the sinc interpolation kernel:

$$h_r(t) = \frac{1}{2\pi}\int_{-\pi/T_s}^{\pi/T_s} T_s\,e^{j\omega t}\,d\omega = \frac{T_s}{\pi t}\sin\!\left(\frac{\pi t}{T_s}\right) = \mathrm{sinc}\!\left(\frac{t}{T_s}\right).$$

Convolving $x_s(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\delta(t - n T_s)$ with $h_r(t)$ proves exact **Whittaker–Shannon interpolation**:

$$x(t) = (x_s * h_r)(t) = \sum_{n=-\infty}^{\infty} x(n T_s)\,\mathrm{sinc}\!\left(\frac{t - n T_s}{T_s}\right).$$

Notice the cardinal interpolation property: $\mathrm{sinc}((m T_s - n T_s)/T_s) = \delta[m - n]$, so each basis pulse passes through $1$ at its own sample instant and $0$ at every other sample instant.

### C. Aliasing Fold-Back Frequency Mapping and Phase-Inversion Proof

Sample a real cosine $x(t) = \cos(2\pi f_0 t + \phi)$ at $t = n T_s = n / f_s$. Choose the unique integer $k = \mathrm{round}(f_0 / f_s)$ such that the signed residual $\Delta f = f_0 - k f_s$ lies inside $[-f_s/2, f_s/2]$. Then:

$$x[n] = \cos\!\left(2\pi (k f_s + \Delta f)\frac{n}{f_s} + \phi\right) = \cos\!\left(2\pi k n + 2\pi \Delta f\,n T_s + \phi\right) = \cos\!\left(2\pi \Delta f\,n T_s + \phi\right).$$

Using cosine evenness $\cos(-\theta) = \cos(\theta)$:
- If $\Delta f \ge 0$ (odd Nyquist zone, $f_0 \in [m f_s, (m + \frac{1}{2})f_s]$), $x[n] = \cos(2\pi |\Delta f| n T_s + \phi)$ preserves phase sign.
- If $\Delta f < 0$ (even Nyquist zone, $f_0 \in ((m - \frac{1}{2})f_s, m f_s)$), $x[n] = \cos(2\pi |\Delta f| n T_s - \phi)$ **inverts phase and flips spectral orientation**!

In both cases the apparent baseband frequency is $f_{\text{alias}} = |\Delta f| = |f_0 - k f_s| \in [0, f_s/2]$, which follows a periodic triangle-wave sawtooth folding map against $f_0 / f_s$.

### D. Zero-Order-Hold (ZOH) Aperture Droop and Half-Sample Delay Proof

Practical DACs hold each sample value $x(n T_s)$ constant across $[n T_s, (n+1)T_s)$, equivalent to convolving the impulse train $x_s(t)$ with the causal rectangular aperture $h_{\text{ZOH}}(t) = u(t) - u(t - T_s)$. Evaluating its CTFT directly gives:

$$H_{\text{ZOH}}(j\omega) = \int_0^{T_s} e^{-j\omega t}\,dt = \frac{1 - e^{-j\omega T_s}}{j\omega} = e^{-j\omega T_s / 2}\,\frac{e^{j\omega T_s/2} - e^{-j\omega T_s/2}}{j\omega} = T_s\,\frac{\sin(\omega T_s / 2)}{\omega T_s / 2}\,e^{-j\omega T_s / 2}.$$

Substituting $\omega = 2\pi f$ yields the exact ZOH frequency response:

$$H_{\text{ZOH}}(j 2\pi f) = T_s\,\mathrm{sinc}(f T_s)\,e^{-j\pi f T_s}.$$

Normalizing by DC gain $T_s$ isolates two deterministic distortions:
1. **Sinc aperture droop:** Gain rolls off as $|\mathrm{sinc}(f / f_s)|$, reaching $2/\pi \approx 0.6366$ ($-3.922\text{ dB}$) at $f = f_s / 2$ while placing nulls only at integer multiples $f = m f_s$ ($m \ge 1$)—leaving strong imaging sidelobes at $f_s \pm f_0$ that require an analog post-reconstruction filter. Restoring flat passband gain at frequency $f_0$ requires digital inverse-sinc pre-equalization boost $G_{\text{eq,dB}}(f_0) = -20\log_{10}|\mathrm{sinc}(f_0 / f_s)|$.
2. **Exact half-sample group delay:** The linear phase $\phi_{\text{ZOH}}(\omega) = -\omega T_s / 2$ yields constant delay $\tau_{\text{ZOH}} = -d\phi_{\text{ZOH}}/d\omega = T_s / 2$ seconds across all passband frequencies.

## 3. Quantitative Scaling & Regime Comparison

| Sampling / Reconstruction Regime | Frequency Ratio $f / f_s$ | Spectral / Amplitude Behavior | Design & Error Implication |
| --- | --- | --- | --- |
| Heavy oversampling ($f_s \ge 10 f_{\max}$) | $f / f_s \le 0.10$ | ZOH droop $\le 0.14\text{ dB}$; wide guard band | Low-order analog anti-aliasing filter suffices |
| Moderate oversampling ($f_s \approx 2.5\text{–}4 f_{\max}$) | $f / f_s \in [0.25, 0.40]$ | ZOH droop $0.91\text{–}2.42\text{ dB}$; steeper transition | Needs higher-order AA filter + inverse-sinc EQ |
| Critical Nyquist limit ($f_0 = f_s / 2$) | $f / f_s = 0.50$ | ZOH droop $3.92\text{ dB}$; $\sin(\pi f_s t)$ vanishes | Zero guard band; physically unrealizable brick-wall filter |
| Even-zone aliasing ($f_s/2 < f_0 < f_s$) | $f_0 / f_s \in (0.5, 1.0)$ | Folds to $f_s - f_0$ with phase inversion | Spectrum mirrors; irreversible at single fixed $f_s$ |
| Ideal sinc vs. ZOH reconstruction | All passband $f < f_s/2$ | Sinc: $0\text{ dB}$ flat, non-causal; ZOH: causal, $T_s/2$ delay | Practical DACs cascade ZOH + analog smoothing filter |

## 4. Worked Example: Modulated Nyquist Rate, Alias Folding, and ZOH Pre-Equalization

1. **Modulated Nyquist Rate:** For $x(t) = 2\,\mathrm{sinc}(300 t)\cos(2\pi \cdot 900 t)$, baseband $\mathrm{sinc}(300 t)$ spans $[-150, 150]\text{ Hz}$; modulation shifts edges to $900 \pm 150\text{ Hz}$, yielding $f_{\max} = 1050\text{ Hz}$ and $f_{\text{Nyquist}} = 2100\text{ Hz}$.
2. **Alias Folding:** Sampling a $1900\text{ Hz}$ tone at $f_s = 1200\text{ Hz}$ gives $k = \mathrm{round}(1900/1200) = 2$, so $f_{\text{alias}} = |1900 - 2400| = 500\text{ Hz}$ (even Nyquist zone, inverted phase).
3. **ZOH Gain, Delay, and Pre-Equalization Boost:**
   - At $f_s = 2000\text{ Hz}$ ($T_s = 0.5\text{ ms}$) and $f = 500\text{ Hz}$ ($f/f_s = 0.25$), normalized gain is $\mathrm{sinc}(0.25) = \frac{2\sqrt{2}}{\pi} \approx 0.9003$ and constant ZOH delay is $T_s / 2 = 0.25\text{ ms}$.
   - At $f_s = 1500\text{ Hz}$ and passband edge $f_0 = 600\text{ Hz}$ ($f_0 / f_s = 0.40$), $|\mathrm{sinc}(0.40)| = \frac{\sin(0.4\pi)}{0.4\pi} \approx 0.7568$, requiring an inverse-sinc digital pre-equalization boost of $G_{\text{eq,dB}} = -20\log_{10}(0.7568) \approx 2.420\text{ dB}$.

## 5. Model Breakdown & Practical Signal-Chain Confounders

1. **Finite-order anti-aliasing transition bands:** Because no real signal is strictly bandlimited and physical analog filters roll off gradually, out-of-band energy near $f_s - f_{\text{pb}}$ leaks into the passband unless oversampling margin $f_s > 2 f_{\text{pb}}$ provides an explicit guard band.
2. **Aperture jitter and clock phase noise:** Random timing jitter $\sigma_t$ on sampling instants induces amplitude error proportional to slope $2\pi f_0 A \sigma_t$, capping achievable SNR at $\mathrm{SNR}_{\text{jitter}} = -20\log_{10}(2\pi f_0 \sigma_t)$ regardless of ADC bit depth.
3. **Sample-and-hold finite acquisition aperture:** Real track-and-hold switches integrate over nonzero aperture time $\tau_a$ rather than ideal $\delta(t - n T_s)$, introducing an extra $\mathrm{sinc}(f \tau_a)$ roll-off at high input frequencies.
4. **ADC quantization noise folding:** Broadband quantization noise and front-end thermal noise above $f_s/2$ fold cumulatively into $[0, f_s/2]$ if the analog noise bandwidth exceeds the Nyquist frequency.

All sampling models and numerical values here are original synthetic teaching examples with no FCC RF licensing, hardware ADC qualification, or clinical monitoring claims.
