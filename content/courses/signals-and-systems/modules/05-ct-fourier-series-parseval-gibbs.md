# Continuous-Time Fourier Series (CTFS): Harmonics, Dirichlet Conditions, Parseval, and Gibbs Phenomenon

**Course:** Signals and Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF or hardware-certification claims.

## 1. Complex Exponential Fourier Series and Harmonic Orthogonality

Any periodic continuous-time signal $x(t) = x(t + T_0)$ with fundamental period $T_0 > 0$ and fundamental angular frequency $\omega_0 = 2\pi / T_0$ can be expanded in harmonically related complex exponentials $e^{j k \omega_0 t}$ ($k \in \mathbb{Z}$). Because $\frac{1}{T_0}\int_{T_0} e^{j(m-k)\omega_0 t}\,dt = \delta_{mk}$, the synthesis and analysis equations form an exact orthogonal pair:

$$x(t) = \sum_{k=-\infty}^{\infty} a_k\,e^{j k \omega_0 t}, \qquad a_k = \frac{1}{T_0} \int_{T_0} x(t)\,e^{-j k \omega_0 t}\,dt.$$

For real-valued $x(t)$, conjugate symmetry holds ($a_{-k} = a_k^*$), so $a_0$ is the real DC average and pairs $(a_k e^{j k\omega_0 t} + a_{-k} e^{-j k\omega_0 t}) = 2|a_k|\cos(k\omega_0 t + \angle a_k)$ combine into real cosine harmonics. If $x(t)$ is also even ($x(-t) = x(t)$), every $a_k$ is purely real; if $x(t)$ is odd ($x(-t) = -x(t)$), $a_0 = 0$ and every $a_k$ is purely imaginary.

For a symmetric rectangular pulse train of amplitude $V_0$, pulse width $\tau$, and period $T_0$, centered at $t = 0$:

$$a_0 = \frac{V_0 \tau}{T_0}, \qquad a_k = \frac{V_0}{\pi k}\sin\!\left(\frac{\pi k \tau}{T_0}\right) = \frac{V_0 \tau}{T_0}\,\text{sinc}\!\left(\frac{k \tau}{T_0}\right) \quad (k \neq 0),$$

where $\text{sinc}(u) = \sin(\pi u)/(\pi u)$. For a zero-mean odd square wave ($\pm A$ on alternating half-periods), $a_k = \frac{2A}{j\pi k}$ for odd $k$ and $0$ for even $k$.

## 2. Convergence, Dirichlet Conditions, and the Gibbs Phenomenon

Mean-square ($L_2$) convergence holds whenever $x(t)$ is square-integrable over one period ($\int_{T_0}|x(t)|^2\,dt < \infty$). Pointwise convergence is guaranteed by the **Dirichlet conditions**: over one period, $x(t)$ is absolutely integrable, has finitely many extrema, and has finitely many finite jump discontinuities. At any jump discontinuity $t_d$, the infinite series converges to the midpoint $\frac{1}{2}[x(t_d^-) + x(t_d^+)]$.

However, partial sums $x_N(t) = \sum_{k=-N}^{N} a_k e^{j k \omega_0 t}$ do **not** converge uniformly near jump discontinuities. As $N$ grows, the ringing ripples compress horizontally toward $t_d$ while their peak overshoot remains fixed at approximately $8.95\%$ of the total jump height $\Delta x$ (the **Gibbs phenomenon**). Increasing $N$ shrinks the $L_2$ energy of the error to zero without eliminating the $\approx 9\%$ peak overshoot.

## 3. Parseval's Relation and LTI Steady-State Filtering

Parseval's theorem equates time-domain average power per period to the sum of squared spectral magnitudes:

$$P_{\text{avg}} = \frac{1}{T_0} \int_{T_0} |x(t)|^2\,dt = \sum_{k=-\infty}^{\infty} |a_k|^2.$$

When $x(t)$ passes through a BIBO-stable LTI system with frequency response $H(j\omega)$, each harmonic eigenfunction scales independently:

$$y(t) = \sum_{k=-\infty}^{\infty} b_k\,e^{j k \omega_0 t}, \qquad b_k = H(j k \omega_0)\,a_k.$$

## 4. Worked Example: Square-Wave Harmonics and Parseval Power

Consider an odd periodic square wave of period $T_0 = 2.0\text{ ms}$ ($\omega_0 = 1000\pi\text{ rad/s}$) taking values $+6.0\text{ V}$ on $(0, 1.0\text{ ms})$ and $-6.0\text{ V}$ on $(1.0\text{ ms}, 2.0\text{ ms})$:

1. **Fourier Coefficients:** Since $x(t)$ is odd with half-wave symmetry ($x(t - T_0/2) = -x(t)$), all even harmonics vanish and for odd $k$:
   $$a_k = \frac{2(6.0)}{j\pi k} = \frac{12.0}{j\pi k}, \qquad |a_1| = \frac{12.0}{\pi} \approx 3.8197\text{ V}, \qquad |a_3| = \frac{4.0}{\pi} \approx 1.2732\text{ V}.$$
2. **Parseval Check:** Total average power in the time domain is $P_{\text{avg}} = 6.0^2 = 36.0\text{ V}^2$. The first three odd harmonic pairs ($k = \pm 1, \pm 3, \pm 5$) capture
   $$P_{\le 5} = 2\left(\frac{144}{\pi^2} + \frac{144}{9\pi^2} + \frac{144}{25\pi^2}\right) = \frac{288}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25}\right) \approx 33.59\text{ V}^2 \; (93.3\%).$$

## 5. Model Assumptions and Scope Boundaries

Strict periodicity for all $t \in (-\infty, \infty)$ is idealized; finite-duration truncated pulses require the continuous-time Fourier transform (CTFT) or windowed DFT rather than discrete line spectra. Ideal brick-wall low-pass filtering of CTFS harmonics is non-causal and serves only as a frequency-domain benchmark.
