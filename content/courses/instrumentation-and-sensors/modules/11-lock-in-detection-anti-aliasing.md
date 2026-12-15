# Synchronous Lock-In Detection, Anti-Aliasing Filters, and Nyquist Margins

**Course:** Instrumentation and Sensors (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Synchronous Lock-In Modulation and Phase-Sensitive Detection

When a weak sensor signal varies slowly inside the $1/f$ flicker or $60\text{ Hz}$ interference band, modulating the physical excitation (chopped optical beam or AC bridge drive) at carrier frequency $f_0 \gg f_{\text{corner}}$ translates the measurand envelope $A_{\text{sig}}$ into a clean white-noise spectral window. A phase-sensitive **lock-in detector** multiplies the amplified signal $A_{\text{sig}}\cos(2\pi f_0 t + \Delta\phi)$ by a synchronized reference $\cos(2\pi f_0 t)$:

$$A_{\text{sig}}\cos(2\pi f_0 t + \Delta\phi)\cos(2\pi f_0 t) = \frac{1}{2}A_{\text{sig}}\cos(\Delta\phi) + \frac{1}{2}A_{\text{sig}}\cos(4\pi f_0 t + \Delta\phi).$$

Passing this product through a narrow low-pass filter of time constant $\tau_{\text{LPF}}$ removes the $2f_0$ sum term and leaves only $V_{\text{dc}} = \frac{1}{2} A_{\text{sig}}\cos(\Delta\phi)$ (note: multiplying by a unit-amplitude square wave yields $\frac{2}{\pi} A_{\text{sig}}\cos(\Delta\phi)$). A dual-phase lock-in measures both in-phase $X = \frac{1}{2} A_{\text{sig}}\cos(\Delta\phi)$ and quadrature $Y = \frac{1}{2} A_{\text{sig}}\sin(\Delta\phi)$ channels, recovering phase-independent magnitude $R = \sqrt{X^2 + Y^2} = \frac{1}{2} A_{\text{sig}}$. The single-pole output filter narrows effective noise bandwidth to $\Delta f_{\text{ENBW}} = \frac{\pi}{2}\left(\frac{1}{2\pi\tau_{\text{LPF}}}\right) = \frac{1}{4\tau_{\text{LPF}}}$, suppressing asynchronous noise by orders of magnitude.

## 2. Sampling, Aliasing Fold-Back, and Anti-Aliasing Filter Order

Before an analog signal enters an ADC sampling at rate $f_s$, any spectral component above the Nyquist limit $f_s / 2$ folds back into the baseband $[0, f_s/2]$ at an apparent alias frequency:

$$f_{\text{alias}} = \min_k |f_{\text{in}} - k\,f_s|, \qquad k \in \mathbb{Z}.$$

Once an out-of-band tone aliases inside the signal passband $[0, f_{\text{pass}}]$, it is mathematically indistinguishable from true baseband content and **cannot** be removed by any digital post-filter. Analog anti-aliasing filtering must therefore precede sampling. For an $N$-th order Butterworth low-pass filter with $-3\text{ dB}$ corner $f_c$:

$$|H(f)| = \frac{1}{\sqrt{1 + (f / f_c)^{2N}}}.$$

To guarantee that any interferer above $f_{\text{stop}} = f_s - f_{\text{pass}}$ is attenuated by at least $A_{\text{dB}}$ (so it cannot fold back into $[0, f_{\text{pass}}]$ above the noise floor), the minimum sampling rate must satisfy $f_s \ge f_{\text{pass}} + f_c\,(10^{A_{\text{dB}}/10} - 1)^{1/(2N)}$. Oversampling ($f_s \gg 2 f_{\text{pass}}$) widens the transition band $[f_c, f_s - f_{\text{pass}}]$, permitting simpler, lower-order analog filters with minimal passband phase distortion.

## 3. Worked Example: Synthetic Lock-In Output and Butterworth Sampling Margin

Consider a cosine-referenced lock-in detector receiving $A_{\text{sig}} = 8.00\text{ mV}$ at $f_0 = 4.00\text{ kHz}$ with phase offset $\Delta\phi = 30^\circ$ and a 1-pole output filter $\tau_{\text{LPF}} = 0.250\text{ s}$. Its DC output is $V_{\text{dc}} = \frac{1}{2}(8.00)\cos(30^\circ) = 3.464\text{ mV}$, while its output noise bandwidth shrinks to $\Delta f_{\text{ENBW}} = \frac{1}{4(0.250)} = 1.00\text{ Hz}$.

Separately, suppose a sensor channel with signal band $0\text{–}100\text{ Hz}$ uses a 3rd-order ($N = 3$) Butterworth anti-aliasing filter at $f_c = 120\text{ Hz}$ and requires $A_{\text{dB}} = 60\text{ dB}$ attenuation at the lowest fold-back edge $f_{\text{stop}} = f_s - 100\text{ Hz}$. Solving $(f_{\text{stop}}/120)^6 = 10^6 - 1 \approx 10^6$ gives $f_{\text{stop}} = 120 \times 10 = 1200\text{ Hz}$, requiring $f_s \ge 100 + 1200 = 1300\text{ Hz}$ ($13\times$ the signal bandwidth, well above the naive $200\text{ Hz}$ Nyquist rate).

## 4. Model Assumptions and Scope Boundaries

Ideal lock-in demodulation assumes pure sinusoidal multiplication without harmonic cross-coupling (unlike square-wave switching at odd harmonics $3f_0, 5f_0$) and stationary carrier phase. All filter curves are idealized Butterworth approximations ignoring finite op-amp slew rate. Clinical telemetry receivers and regulatory RF compliance are excluded.
