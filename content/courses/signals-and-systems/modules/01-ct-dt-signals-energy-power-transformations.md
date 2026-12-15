# Continuous- and Discrete-Time Signals: Symmetry, Energy/Power, and Transformations

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF-licensing, diagnostic medical-device, or hardware-certification claims.

## 1. Signal Domains, Energy, and Average Power

A continuous-time (CT) signal $x(t)$ maps real time $t \in \mathbb{R}$ to real or complex amplitudes, whereas a discrete-time (DT) signal $x[n]$ is indexed strictly over integers $n \in \mathbb{Z}$. Separating signals by finite total energy versus finite non-zero average power determines which transform representations converge without generalized functions.

In normalized amplitude units, total CT signal energy $E_\infty$ and time-averaged power $P_\infty$ are defined by:

$$E_\infty = \int_{-\infty}^{\infty} |x(t)|^2\,dt, \qquad P_\infty = \lim_{T \to \infty} \frac{1}{2T} \int_{-T}^{T} |x(t)|^2\,dt.$$

In discrete time, integrals become sums over integer indices:

$$E_\infty = \sum_{n=-\infty}^{\infty} |x[n]|^2, \qquad P_\infty = \lim_{N \to \infty} \frac{1}{2N+1} \sum_{n=-N}^{N} |x[n]|^2.$$

An **energy signal** satisfies $0 < E_\infty < \infty$ and therefore $P_\infty = 0$ (for example, $x(t) = A e^{-\alpha t} u(t)$ with $\alpha > 0$, which integrates to $E_\infty = A^2/(2\alpha)$). A **power signal** satisfies $0 < P_\infty < \infty$ and $E_\infty = \infty$; any periodic waveform with finite power per period falls into this class. If $x(t)$ is periodic with fundamental period $T_0$, its average power simplifies to one period integral $\frac{1}{T_0}\int_0^{T_0} |x(t)|^2\,dt$, and for a sum of orthogonal complex exponentials or non-degenerate sinusoids at distinct harmonic frequencies, cross terms vanish so total average power equals the sum of individual modal powers $\sum_k |A_k|^2/2$ for real cosines/sines.

## 2. Independent-Variable Transformations and DT Periodicity

Affine transformations of the independent variable $y(t) = x(a t - b)$ combine time shifting, scaling, and reversal ($a < 0$). Evaluating $y(t)$ safely avoids order-of-operations mistakes by factoring out the scaling coefficient $a$:

$$y(t) = x\left(a\left(t - \frac{b}{a}\right)\right).$$

Equivalently, any boundary or feature occurring at $t_0$ in $x(t)$ moves to $t = (t_0 + b)/a$ in $y(t)$. When $a > 1$, the waveform compresses horizontally by factor $a$; when $0 < a < 1$, it stretches; when $a < 0$, it reflects across $t = 0$. In discrete time, scaling $x[k n]$ by integer $k > 1$ decimates samples (discarding indices not divisible by $k$), whereas $x[n/k]$ requires inserting zeros for non-integer ratios.

Discrete-time sinusoids $x[n] = \cos(\Omega_0 n + \phi)$ exhibit a major structural difference from continuous-time sinusoids. Because $n$ takes integer values only, $x[n + N] = x[n]$ holds for a positive integer $N$ if and only if $\Omega_0 N = 2\pi m$ for some integer $m$, i.e., $\Omega_0 / (2\pi) = m/N \in \mathbb{Q}$ is rational. Furthermore, $\Omega_0$ and $\Omega_0 + 2\pi k$ produce identical discrete sample sequences, so the highest distinct oscillation rate for a real DT sinusoid occurs at $\Omega_0 = \pi$ radians per sample (alternating sign $(-1)^n$).

## 3. Even–Odd Symmetry and Orthogonal Energy Decomposition

Any signal defined on symmetric support decomposes uniquely into an even component $x_e$ and an odd component $x_o$:

$$x_e(t) = \frac{x(t) + x(-t)}{2}, \qquad x_o(t) = \frac{x(t) - x(-t)}{2}, \qquad x(t) = x_e(t) + x_o(t).$$

Because $x_e(t) x_o^*(t)$ is an odd function integrated over symmetric limits $(-\infty, \infty)$, the cross-energy integral vanishes identically:

$$E_x = \int_{-\infty}^{\infty} |x_e(t) + x_o(t)|^2\,dt = \int_{-\infty}^{\infty} |x_e(t)|^2\,dt + \int_{-\infty}^{\infty} |x_o(t)|^2\,dt = E_e + E_o.$$

In the special case of a purely causal signal ($x(t) = 0$ for $t < 0$), $x(t)$ and $x(-t)$ have disjoint support except at $t = 0$, guaranteeing $E_e = E_o = \frac{1}{2}E_x$.

## 4. Worked Example: Energy, Shift-Scale Mapping, and DT Periodicity

Consider a causal CT signal $x(t) = 4.0 e^{-2.0 t} u(t)$ and a DT multi-tone $z[n] = 6\cos\left(\frac{\pi}{4}n\right) + 2\sin\left(\frac{\pi}{2}n\right)$:

1. **CT Energy and Even-Part Split:**
   $$E_\infty = \int_0^\infty 16.0 e^{-4.0 t}\,dt = \frac{16.0}{4.0} = 4.0.$$
   Because $x(t)$ vanishes for $t < 0$, its even component $x_e(t) = 2.0 e^{-2.0|t|}$ carries exact energy $E_e = 0.5 \times 4.0 = 2.0$.
2. **Shift-Scale Support Mapping:** For $y(t) = x(4.0 t - 8.0)$, the step argument $4.0 t - 8.0 \ge 0$ places the onset at $t = 2.0\text{ s}$, and the decay constant speeds up by $4\times$ to $\alpha_{\text{new}} = 8.0\text{ s}^{-1}$, reducing energy to $E_y = E_x / 4.0 = 1.0$.
3. **DT Period and Average Power:** The term $\cos(\pi n / 4)$ has fundamental period $N_1 = 8$ ($m=1$), while $\sin(\pi n / 2)$ has $N_2 = 4$ ($m=1$). Their common period is $\text{lcm}(8, 4) = 8$. Because the two harmonic frequencies $\pi/4$ and $\pi/2$ are distinct inside $(0, \pi)$, cross terms sum to zero over $8$ samples, giving $P_\infty = \frac{6^2}{2} + \frac{2^2}{2} = 18 + 2 = 20.0$.

## 5. Model Assumptions and Scope Boundaries

Normalized energy and power integrals omit physical load resistance ($1\text{ }\Omega$ convention); converting to joules or watts requires dividing voltage squared by explicit load impedance. All waveforms are deterministic synthetic models; stochastic noise power spectral densities, hardware ADC quantization, and FCC spectral compliance testing remain outside this course.
