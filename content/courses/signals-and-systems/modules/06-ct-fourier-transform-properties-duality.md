# Continuous-Time Fourier Transform (CTFT): Properties, Duality, and Energy Spectral Density

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF or hardware-certification claims.

## 1. Analysis and Synthesis Integrals for Aperiodic Signals

Extending Fourier decomposition from periodic to aperiodic signals produces the continuous-time Fourier transform (CTFT) pair over continuous angular frequency $\omega \in \mathbb{R}$:

$$X(j\omega) = \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt, \qquad x(t) = \frac{1}{2\pi} \int_{-\infty}^{\infty} X(j\omega)\,e^{j\omega t}\,d\omega.$$

Every signal in $L^1(\mathbb{R})$ has a bounded, uniformly continuous spectrum $X(j\omega)$ vanishing as $|\omega| \to \infty$. Finite-energy $L^2(\mathbb{R})$ signals (such as $\frac{\sin(W t)}{\pi t}$) admit CTFTs via the $L^2$ Plancherel limit, while tempered distributions extend the transform to steps, impulses, and eternal sinusoids:

$$\mathcal{F}\{\delta(t - t_0)\} = e^{-j\omega t_0}, \qquad \mathcal{F}\{\cos(\omega_0 t)\} = \pi\left[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)\right].$$

## 2. Operational Properties and Energy Spectral Density

The CTFT converts calculus and convolution into frequency-domain algebra:
- **Time Shifting & Modulation:** $x(t - t_0) \leftrightarrow e^{-j\omega t_0} X(j\omega)$, and $e^{j\omega_0 t} x(t) \leftrightarrow X(j(\omega - \omega_0))$. Multiplying by $\cos(\omega_0 t)$ splits the spectrum into $\frac{1}{2}[X(j(\omega - \omega_0)) + X(j(\omega + \omega_0))]$.
- **Time Scaling:** $x(a t) \leftrightarrow \frac{1}{|a|} X\!\left(j\frac{\omega}{a}\right)$, exhibiting inverse time–bandwidth reciprocity.
- **Differentiation & Convolution:** $dx/dt \leftrightarrow j\omega X(j\omega)$, $(x * h)(t) \leftrightarrow X(j\omega) H(j\omega)$, and $x(t) y(t) \leftrightarrow \frac{1}{2\pi}(X * Y)(j\omega)$.
- **Energy Spectral Density (ESD):** Integrating $S_{xx}(\omega) = |X(j\omega)|^2$ over $[-\omega_B, \omega_B]/(2\pi)$ gives the exact signal energy residing inside bandwidth $|\omega| \le \omega_B$.

## 3. First-Principles Derivation

### A. Limiting Transition from CTFS to CTFT ($T_0 \to \infty$)

Let $x(t)$ be an aperiodic signal supported on $[-T_1, T_1]$ (or decaying rapidly as $|t| \to \infty$). Construct its $T_0$-periodic replication $\tilde{x}_{T_0}(t) = \sum_{m=-\infty}^{\infty} x(t - m T_0)$ for $T_0 > 2 T_1$, so that $\tilde{x}_{T_0}(t) = x(t)$ on $[-T_0/2, T_0/2]$. Its CTFS coefficients with $\omega_0 = 2\pi / T_0$ are:

$$a_k = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(t)\,e^{-j k\omega_0 t}\,dt = \frac{1}{T_0}\,X(j k\omega_0), \qquad \text{where } X(j\omega) \triangleq \int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt.$$

Notice that the scaled envelope $T_0 a_k = X(j k\omega_0)$ is **independent of $T_0$** and is sampled at harmonic spacing $\Delta\omega = \omega_0 = 2\pi / T_0$. Substituting $a_k = \frac{\Delta\omega}{2\pi} X(j k\omega_0)$ into the CTFS synthesis sum produces a Riemann sum over $\omega$:

$$\tilde{x}_{T_0}(t) = \sum_{k=-\infty}^{\infty} \frac{1}{2\pi}\,X(j k\omega_0)\,e^{j k\omega_0 t}\,\Delta\omega.$$

As $T_0 \to \infty$, $\tilde{x}_{T_0}(t) \to x(t)$ for every fixed $t$, $\Delta\omega \to d\omega$, and $k\omega_0 \to \omega$, converting the discrete sum directly into the CTFT synthesis integral:

$$x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(j\omega)\,e^{j\omega t}\,d\omega.$$

### B. Duality, Time–Frequency Scaling, Modulation, and Convolution Proofs

1. **Duality ($X(j t) \leftrightarrow 2\pi x(-\omega)$) and Generalized Transforms:** Start from $x(u) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(j\nu)\,e^{j\nu u}\,d\nu$. Multiply by $2\pi$, negate $u \mapsto -\omega$, and relabel the dummy variable $\nu \mapsto t$:
   $$2\pi x(-\omega) = \int_{-\infty}^{\infty} X(j t)\,e^{-j\omega t}\,dt = \mathcal{F}\{X(j t)\}(j\omega).$$
   Applying duality to $\delta(t) \leftrightarrow 1$ immediately proves the constant-signal generalized transform $\mathcal{F}\{1\} = 2\pi\delta(\omega)$, which in turn combines with modulation to yield $\mathcal{F}\{e^{j\omega_0 t}\} = 2\pi\delta(\omega - \omega_0)$ and $\mathcal{F}\{\cos(\omega_0 t)\} = \pi[\delta(\omega - \omega_0) + \delta(\omega + \omega_0)]$. Likewise, $\mathrm{rect}(t/T) \leftrightarrow T\,\mathrm{sinc}(\omega T/(2\pi))$ dualizes to $\frac{\sin(W t)}{\pi t} \leftrightarrow \mathrm{rect}(\omega/(2W))$, and $e^{-a|t|} \leftrightarrow \frac{2a}{a^2 + \omega^2}$ dualizes to $\frac{1}{a^2 + t^2} \leftrightarrow \frac{\pi}{a} e^{-a|\omega|}$.
2. **Time–Frequency Scaling:** Substitute $u = a t$ ($dt = du / |a|$ after accounting for limit reversal when $a < 0$):
   $$\mathcal{F}\{x(a t)\} = \int_{-\infty}^{\infty} x(a t)\,e^{-j\omega t}\,dt = \frac{1}{|a|}\int_{-\infty}^{\infty} x(u)\,e^{-j(\omega/a) u}\,du = \frac{1}{|a|}\,X\!\left(j\frac{\omega}{a}\right).$$
3. **Convolution Theorem:** For $x, h \in L^1(\mathbb{R})$, apply Fubini's theorem with $u = t - \tau$:
   $$\mathcal{F}\{x * h\} = \int_{-\infty}^{\infty} x(\tau)\,e^{-j\omega\tau}\left\{\int_{-\infty}^{\infty} h(t - \tau)\,e^{-j\omega(t - \tau)}\,dt\right\} d\tau = X(j\omega)\,H(j\omega).$$
   By duality, time-domain multiplication $x(t) y(t)$ maps to $\frac{1}{2\pi}(X * Y)(j\omega)$; setting $y(t) = e^{j\omega_0 t}$ ($Y(j\omega) = 2\pi\delta(\omega - \omega_0)$) immediately proves modulation $\mathcal{F}\{x(t) e^{j\omega_0 t}\} = X(j(\omega - \omega_0))$.

### C. Plancherel–Parseval Identity and Gabor–Heisenberg Uncertainty Principle

For $x, y \in L^1(\mathbb{R}) \cap L^2(\mathbb{R})$, substituting $y^*(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} Y^*(j\omega)\,e^{-j\omega t}\,d\omega$ and exchanging integration order yields the **Plancherel identity**:

$$\int_{-\infty}^{\infty} x(t)\,y^*(t)\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} Y^*(j\omega)\left\{\int_{-\infty}^{\infty} x(t)\,e^{-j\omega t}\,dt\right\} d\omega = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(j\omega)\,Y^*(j\omega)\,d\omega.$$

Setting $y = x$ proves **Parseval's energy theorem**: $E_\infty = \int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |X(j\omega)|^2\,d\omega$.

Now prove the **Gabor–Heisenberg uncertainty bound** $\Delta t \cdot \Delta\omega \ge \frac{1}{2}$. For any nonzero differentiable $x \in L^2(\mathbb{R})$ centered at zero mean time and frequency (with $t\,|x(t)|^2 \to 0$ as $|t| \to \infty$), define root-mean-square duration $\Delta t$ and bandwidth $\Delta\omega$:

$$(\Delta t)^2 = \frac{1}{E}\int_{-\infty}^{\infty} t^2 |x(t)|^2\,dt, \qquad (\Delta\omega)^2 = \frac{1}{2\pi E}\int_{-\infty}^{\infty} \omega^2 |X(j\omega)|^2\,d\omega = \frac{1}{E}\int_{-\infty}^{\infty} |x'(t)|^2\,dt,$$

where the final equality applies Parseval to $x'(t) \leftrightarrow j\omega X(j\omega)$. Integrate $\int_{-\infty}^{\infty} t\,\frac{d}{dt}(|x(t)|^2)\,dt$ by parts:

$$-E = -\int_{-\infty}^{\infty} |x(t)|^2\,dt = \int_{-\infty}^{\infty} t\,\frac{d}{dt}\!\left(x(t) x^*(t)\right) dt = 2\,\mathrm{Re}\int_{-\infty}^{\infty} \left(t\,x(t)\right) \left(x'(t)\right)^* dt.$$

Taking magnitudes and applying the Cauchy–Schwarz inequality $|\langle f, g \rangle| \le \|f\|\,\|g\|$ to $f(t) = t x(t)$ and $g(t) = x'(t)$ gives:

$$\frac{E}{2} = \left|\mathrm{Re}\langle t x, x' \rangle\right| \le \|t x\|_{L^2}\,\|x'\|_{L^2} = \left(\sqrt{E}\,\Delta t\right)\left(\sqrt{E}\,\Delta\omega\right) \implies \Delta t \cdot \Delta\omega \ge \frac{1}{2}.$$

Cauchy–Schwarz attains equality if and only if $x'(t) = -2\alpha\,t\,x(t)$ for real $\alpha > 0$, whose unique solution is the **Gaussian pulse** $x(t) = A e^{-\alpha t^2}$. Direct integration yields $\Delta t = \frac{1}{2\sqrt{\alpha}}$, $X(j\omega) = A\sqrt{\frac{\pi}{\alpha}}\,e^{-\omega^2/(4\alpha)}$, and $\Delta\omega = \sqrt{\alpha}$, achieving $\Delta t \cdot \Delta\omega = \frac{1}{2}$ identically. By contrast, a continuous two-sided exponential $x(t) = e^{-a|t|}$ ($a > 0$) has energy $E = 1/a$, second time moment $\int_{-\infty}^{\infty} t^2 e^{-2a|t|}\,dt = \frac{1}{2a^3}$ ($\Delta t = \frac{1}{\sqrt{2}\,a}$), and derivative energy $\int_{-\infty}^{\infty} |x'(t)|^2\,dt = a^2 E$ ($\Delta\omega = a$), yielding $\Delta t \cdot \Delta\omega = \frac{1}{\sqrt{2}} \approx 0.7071 > \frac{1}{2}$. Any jump discontinuity (such as a rectangular pulse or causal exponential) sends $\int |x'(t)|^2\,dt \to \infty$ so $\Delta\omega = \infty$, confirming why sharp edges force slow $O(\omega^{-1})$ spectral tails and why no nonzero signal can be simultaneously strictly time-limited and strictly bandlimited.

## 4. Quantitative Scaling & Regime Comparison

| Pulse Shape $x(t)$ | Spectrum $X(j\omega)$ | RMS Product $\Delta t \cdot \Delta\omega$ | Spectral Tail Decay ($|\omega| \to \infty$) |
| --- | --- | --- | --- |
| Gaussian $e^{-\alpha t^2}$ ($\alpha > 0$) | $\sqrt{\pi/\alpha}\,e^{-\omega^2/(4\alpha)}$ | $0.500$ (exact Gabor minimum) | Super-exponential $e^{-\omega^2/(4\alpha)}$ |
| Two-sided exponential $e^{-a|t|}$ | $\frac{2a}{a^2 + \omega^2}$ (Lorentzian) | $1/\sqrt{2} \approx 0.707$ | $O(\omega^{-2})$ ($-40\text{ dB/decade}$) |
| Causal exponential $e^{-a t} u(t)$ | $\frac{1}{a + j\omega}$ | $\infty$ ($\omega^2 |X|^2 \not\in L^1$) | $O(\omega^{-1})$ due to jump at $t = 0$ |
| Rectangular pulse $\mathrm{rect}(t/T)$ | $T\,\mathrm{sinc}(\omega T/(2\pi))$ | $\infty$ (discontinuous edges) | $O(\omega^{-1})$ ($-20\text{ dB/decade}$) |
| Ideal bandlimited $\frac{\sin(W t)}{\pi t}$ | $\mathrm{rect}(\omega/(2W))$ | $\infty$ (slow $t^{-1}$ time tail) | Identically $0$ for $|\omega| > W$ |

## 5. Worked Example: Sinc Energy, Exponential Bandwidth, and Gaussian RMS Width

1. **Bandlimited Sinc Energy:** Let $x(t) = 4 \frac{\sin(30\pi t)}{\pi t}$. By duality, $X(j\omega) = 4$ for $|\omega| < 30\pi$ and $0$ elsewhere, giving Parseval energy $E_\infty = \frac{1}{2\pi}\int_{-30\pi}^{30\pi} 16\,d\omega = 480.0$.
2. **Causal Exponential Bandwidth Fraction:** For $g(t) = 3 e^{-4 t} u(t)$, $G(j\omega) = \frac{3}{4 + j\omega}$ and $E_g = 9/8 = 1.125$. Inside $|\omega| \le 4\text{ rad/s}$,
   $$E_{|\omega| \le 4} = \frac{1}{2\pi}\int_{-4}^{4} \frac{9}{16 + \omega^2}\,d\omega = \frac{9}{2\pi}\cdot\frac{2}{4}\arctan(1) = \frac{9}{16} = 0.5625,$$
   placing exactly $50\%$ of signal energy below the $-3\text{ dB}$ corner $\omega_c = 4\text{ rad/s}$.
3. **Gaussian RMS Duration and Bandwidth:** Consider $p(t) = 3.0 e^{-12.5 t^2}$ ($\alpha = 12.5\text{ s}^{-2}$). From the uncertainty derivation, $\Delta t = \frac{1}{2\sqrt{12.5}} \approx 0.1414\text{ s}$ and $\Delta\omega = \sqrt{12.5} = \frac{5}{\sqrt{2}} \approx 3.5355\text{ rad/s}$, verifying $\Delta t \cdot \Delta\omega = 0.500$.

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Infinite-tail truncation violates strict bandlimiting:** Any finite-duration measurement window multiplies $x(t)$ by $\mathrm{rect}(t/T_{\text{obs}})$, convolving $X(j\omega)$ with a $\mathrm{sinc}$ kernel and spreading energy across all $\omega \in (-\infty, \infty)$ (time-limited signals are entire functions in $\omega$ and can never be strictly bandlimited).
2. **Carrier phase jitter and frequency drift in modulation:** Multiplying by a noisy local oscillator $\cos(\omega_0 t + \theta(t))$ convolves the desired sidebands with the oscillator's phase-noise skirt, elevating adjacent-channel interference beyond ideal Dirac delta predictions.
3. **Stochastic noise requires power spectral density:** Wide-sense stationary thermal noise has infinite energy ($x \notin L^2$) so its ordinary CTFT fails to converge; statistical estimation requires the Wiener–Khinchin transform of autocorrelation $R_{xx}(\tau)$.
4. **Non-causality of ideal rectangular spectra:** Realizing exact brick-wall $H(j\omega) = \mathrm{rect}(\omega/(2W))$ demands $h(t) = \frac{\sin(W t)}{\pi t}$ supported for $t < 0$, which violates physical causality and requires causal delay plus finite transition bandwidth.

All transforms and pulse budgets here are synthetic deterministic models and provide no FCC RF spectrum allocation, transceiver hardware qualification, or clinical imaging claims.
