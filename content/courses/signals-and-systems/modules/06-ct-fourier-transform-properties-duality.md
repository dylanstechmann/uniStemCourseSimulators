# Continuous-Time Fourier Transform (CTFT): Properties, Duality, and Energy Spectral Density

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF or hardware-certification claims.

## 1. Analysis and Synthesis Integrals for Aperiodic Signals

Allowing the fundamental period $T_0 \to \infty$ transforms discrete harmonic lines $k\omega_0$ into a continuous frequency variable $\omega$ (rad/s), producing the continuous-time Fourier transform pair:

$$X(j\omega) = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt, \qquad x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(j\omega)\,e^{j\omega t}\,d\omega.$$

Any signal satisfying $x \in L_1(\mathbb{R})$ has a bounded, uniformly continuous spectrum $X(j\omega)$. Finite-energy $L_2(\mathbb{R})$ signals (such as $\text{sinc}(W t / \pi)$) also admit well-defined CTFTs in the $L_2$ limit, and generalized transforms extend the framework to steps, impulses, and eternal sinusoids using Dirac deltas in frequency:

$$\mathcal{F}\{\cos(\omega_0 t)\} = \pi\left[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\right].$$

## 2. Operational Properties and Time–Frequency Duality

The CTFT turns differential and convolutional operations into algebra:
- **Time Shifting & Modulation:** $\mathcal{F}\{x(t - t_0)\} = e^{-j\omega t_0} X(j\omega)$, and symmetrically $\mathcal{F}\{e^{j\omega_0 t} x(t)\} = X(j(\omega - \omega_0))$. Multiplying by $\cos(\omega_0 t)$ splits the spectrum into $\frac{1}{2}[X(j(\omega - \omega_0)) + X(j(\omega + \omega_0))]$.
- **Time Scaling:** $\mathcal{F}\{x(a t)\} = \frac{1}{|a|} X\!\left(j\frac{\omega}{a}\right)$, demonstrating inverse time–bandwidth reciprocity: compressing a pulse in time broadens its frequency support by $|a|$.
- **Differentiation & Convolution:** $\mathcal{F}\{dx/dt\} = j\omega X(j\omega)$, and $(x * h)(t) \leftrightarrow X(j\omega) H(j\omega)$, while time-domain multiplication maps to frequency convolution $\frac{1}{2\pi}(X * Y)(j\omega)$.
- **Duality:** Because the analysis and synthesis kernels differ only by the sign of $j$ and factor $2\pi$, if $x(t) \leftrightarrow X(j\omega)$, then replacing $\omega$ by $t$ yields $X(j t) \leftrightarrow 2\pi x(-\omega)$. Thus, rectangular time pulses map to $\text{sinc}$ spectra, while ideal bandlimited $\text{sinc}$ pulses map to rectangular spectra; similarly, bilateral exponentials $e^{-a|t|}$ ($a > 0$) pair with Lorentzian spectra $\frac{2a}{a^2 + \omega^2}$.

## 3. Parseval's Theorem and Energy Spectral Density

For finite-energy signals, Parseval's identity connects total time energy to the integral of **Energy Spectral Density (ESD)** $S_{xx}(\omega) = |X(j\omega)|^2$:

$$E_\infty = \int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi} \int_{-\infty}^{\infty} |X(j\omega)|^2\,d\omega = \int_{-\infty}^{\infty} |X(j 2\pi f)|^2\,df.$$

Integrating $|X(j\omega)|^2 / (2\pi)$ over $[-\omega_B, \omega_B]$ quantifies the exact fraction of signal energy contained within bandwidth $\omega_B$.

## 4. Worked Example: Sinc Energy and Lorentzian Band-Limited Energy Fraction

Consider two canonical CTFT pairs:

1. **Bandlimited Sinc Energy:** Let $x(t) = 4 \frac{\sin(30\pi t)}{\pi t}$. Using $\frac{\sin(W t)}{\pi t} \leftrightarrow \text{rect}(\omega / (2W))$ (unit height on $[-W, W]$), here $X(j\omega) = 4$ for $|\omega| < 30\pi$ and $0$ otherwise. By Parseval's theorem,
   $$E_\infty = \frac{1}{2\pi} \int_{-30\pi}^{30\pi} 4^2\,d\omega = \frac{16 \cdot 60\pi}{2\pi} = 480.0.$$
2. **Causal Exponential Bandwidth Fraction:** Let $g(t) = 3 e^{-4 t} u(t)$, giving $G(j\omega) = \frac{3}{4 + j\omega}$ and total energy $E_g = 9 / 8 = 1.125$. The energy inside $|\omega| \le 4\text{ rad/s}$ is
   $$E_{|\omega| \le 4} = \frac{1}{2\pi} \int_{-4}^{4} \frac{9}{16 + \omega^2}\,d\omega = \frac{9}{2\pi} \cdot \frac{2}{4}\arctan(1) = \frac{9}{16} = 0.5625,$$
   so exactly $50\%$ of the exponential's energy resides below its $-3\text{ dB}$ corner frequency $\omega_c = 4\text{ rad/s}$.

## 5. Model Assumptions and Scope Boundaries

All transforms assume deterministic signals with zero stochastic phase noise; power signals require generalized impulse spectra or autocorrelation-based power spectral density (Wiener–Khinchin). Realizing exact brick-wall low-pass spectra in physical hardware violates causality.
