# Continuous-Time Fourier Series (CTFS): Harmonics, Dirichlet Conditions, Parseval, and Gibbs Phenomenon

**Course:** Signals and Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational RF or hardware-certification claims.

## 1. Complex Exponential Fourier Series and Harmonic Orthogonality

Any periodic continuous-time signal $x(t) = x(t + T_0)$ with fundamental period $T_0 > 0$ and angular frequency $\omega_0 = 2\pi / T_0$ expands in harmonically related complex exponentials $e^{j k \omega_0 t}$ ($k \in \mathbb{Z}$):

$$x(t) = \sum_{k=-\infty}^{\infty} a_k\,e^{j k \omega_0 t}, \qquad a_k = \frac{1}{T_0} \int_{T_0} x(t)\,e^{-j k \omega_0 t}\,dt.$$

For real $x(t)$, conjugate symmetry $a_{-k} = a_k^*$ pairs terms into real cosines $2|a_k|\cos(k\omega_0 t + \angle a_k)$ around real DC mean $a_0$. Real even signals have purely real $a_k$; real odd signals have $a_0 = 0$ and purely imaginary $a_k$; half-wave symmetric signals ($x(t - T_0/2) = -x(t)$) have $a_k = 0$ for all even $k$.

For a symmetric rectangular pulse train of amplitude $V_0$, width $\tau$, and period $T_0$ centered at $t = 0$:

$$a_0 = \frac{V_0 \tau}{T_0}, \qquad a_k = \frac{V_0}{\pi k}\sin\!\left(\frac{\pi k \tau}{T_0}\right) = \frac{V_0 \tau}{T_0}\,\mathrm{sinc}\!\left(\frac{k \tau}{T_0}\right) \quad (k \neq 0),$$

where $\mathrm{sinc}(u) = \sin(\pi u)/(\pi u)$. For a zero-mean odd square wave ($\pm A$ on alternating half-periods), $a_k = \frac{2A}{j\pi k}$ for odd $k$ and $0$ for even $k$.

## 2. Convergence, Dirichlet Conditions, and LTI Filtering

Mean-square ($L^2$) convergence holds whenever $\int_{T_0} |x(t)|^2\,dt < \infty$. Pointwise convergence is guaranteed by the **Dirichlet conditions**: over one period, $x(t)$ is absolutely integrable with finitely many extrema and finitely many finite jump discontinuities; at any jump $t_d$, the series converges to $\frac{1}{2}[x(t_d^-) + x(t_d^+)]$. Passing $x(t)$ through a BIBO-stable LTI system with frequency response $H(j\omega)$ scales each harmonic eigenfunction independently:

$$y(t) = \sum_{k=-\infty}^{\infty} b_k\,e^{j k \omega_0 t}, \qquad b_k = H(j k \omega_0)\,a_k.$$

## 3. First-Principles Derivation

### A. Orthogonal Projection on $[0, T_0]$ and Parseval's Energy Theorem

Equip $L^2([0, T_0])$ with the normalized inner product $\langle f, g \rangle = \frac{1}{T_0}\int_0^{T_0} f(t)\,g^*(t)\,dt$. Evaluating the basis inner product for $\phi_k(t) = e^{j k \omega_0 t}$ gives:

$$\langle \phi_m, \phi_k \rangle = \frac{1}{T_0}\int_0^{T_0} e^{j(m-k)\omega_0 t}\,dt = \begin{cases} 1, & m = k, \\ \dfrac{e^{j 2\pi(m-k)} - 1}{j 2\pi(m-k)} = 0, & m \neq k. \end{cases}$$

Thus $\{\phi_k\}_{k\in\mathbb{Z}}$ is orthonormal. To minimize the mean-square approximation error $E_N = \left\|x - \sum_{k=-N}^{N} c_k \phi_k\right\|^2$ over arbitrary coefficients $\{c_k\}$, expand the norm and complete the square:

$$E_N = \|x\|^2 - \sum_{k=-N}^{N} \left(c_k \langle \phi_k, x \rangle + c_k^* \langle x, \phi_k \rangle - |c_k|^2\right) = \|x\|^2 - \sum_{k=-N}^{N} |\langle x, \phi_k \rangle|^2 + \sum_{k=-N}^{N} |c_k - \langle x, \phi_k \rangle|^2.$$

The last sum is nonnegative and vanishes uniquely when $c_k = \langle x, \phi_k \rangle = a_k$, proving that the Fourier coefficients are the unique $L^2$-optimal orthogonal projections. Setting $c_k = a_k$ immediately yields **Bessel's inequality**:

$$E_N = \frac{1}{T_0}\int_0^{T_0} |x(t)|^2\,dt - \sum_{k=-N}^{N} |a_k|^2 \ge 0 \implies \sum_{k=-N}^{N} |a_k|^2 \le \frac{1}{T_0}\int_0^{T_0} |x(t)|^2\,dt.$$

By completeness of $\{\phi_k\}$ in $L^2([0, T_0])$, $E_N \to 0$ as $N \to \infty$, establishing **Parseval's theorem**:

$$P_{\text{avg}} = \frac{1}{T_0}\int_0^{T_0} |x(t)|^2\,dt = \sum_{k=-\infty}^{\infty} |a_k|^2.$$

### B. Riemann–Lebesgue Decay Rates vs. Waveform Smoothness

For any $x \in L^1([0, T_0])$, substituting $t = \tau + \frac{\pi}{k\omega_0}$ flips the sign of $e^{-j k\omega_0 t}$, yielding $2 a_k = \frac{1}{T_0}\int_0^{T_0} \left\{x(t) - x\!\left(t - \frac{\pi}{k\omega_0}\right)\right\} e^{-j k\omega_0 t}\,dt \to 0$ as $|k| \to \infty$ (the **Riemann–Lebesgue lemma**).

To derive exact asymptotic decay rates from smoothness, suppose $x(t)$ is periodic and $C^{p-1}$ everywhere while its $p$-th derivative $x^{(p)}(t)$ is piecewise smooth with finite jump discontinuities $\Delta_i$ at locations $t_i \in [0, T_0)$. Integrating $a_k$ by parts $p$ times removes boundary terms by periodicity and continuity of $x, x', \dots, x^{(p-1)}$:

$$a_k = \frac{1}{(j k\omega_0)^p}\,\frac{1}{T_0}\int_0^{T_0} x^{(p)}(t)\,e^{-j k\omega_0 t}\,dt.$$

One final integration by parts across the jumps of $x^{(p)}$ yields boundary jump impulses plus an $o(1)$ Riemann–Lebesgue remainder:

$$a_k = \frac{1}{(j k\omega_0)^{p+1}}\,\frac{1}{T_0}\left(\sum_i \Delta_i\,e^{-j k\omega_0 t_i} + \int_0^{T_0} x^{(p+1)}(t)\,e^{-j k\omega_0 t}\,dt\right) \implies |a_k| = O\!\left(|k|^{-(p+1)}\right).$$

- **Jump-discontinuous signals ($p = 0$, e.g., square wave):** $|a_k| = O(|k|^{-1})$ (power rolls off as $|k|^{-2}$, i.e., $-20\text{ dB/decade}$ in amplitude).
- **Continuous, piecewise-linear signals ($p = 1$, e.g., triangular wave):** $x'(t)$ has jumps, so $|a_k| = O(|k|^{-2})$ ($-40\text{ dB/decade}$ in amplitude); for an even $\pm A$ triangular wave, $a_k = \frac{4A}{\pi^2 k^2}$ for odd $k$, capturing $96/\pi^4 \approx 98.55\%$ of total power in $|k| = 1$ alone.
- **Smooth $C^1$ waveforms ($p = 2$, e.g., parabolic wave):** $|a_k| = O(|k|^{-3})$ ($-60\text{ dB/decade}$).

### C. Dirichlet-Kernel Derivation of the $\approx 8.95\%$ Gibbs Overshoot

Substitute $a_k = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau)\,e^{-j k\omega_0 \tau}\,d\tau$ into the symmetric partial sum $x_N(t) = \sum_{k=-N}^{N} a_k e^{j k\omega_0 t}$ and swap sum and integral:

$$x_N(t) = \frac{1}{T_0}\int_{-T_0/2}^{T_0/2} x(\tau)\,D_N\!\left(\omega_0(t - \tau)\right) d\tau, \qquad D_N(\theta) \triangleq \sum_{k=-N}^{N} e^{j k\theta}.$$

Evaluate the geometric progression $D_N(\theta)$ directly (for $\theta \not\equiv 0 \bmod 2\pi$):

$$D_N(\theta) = e^{-j N\theta}\,\frac{1 - e^{j(2N+1)\theta}}{1 - e^{j\theta}} = \frac{e^{j(N + 1/2)\theta} - e^{-j(N + 1/2)\theta}}{e^{j\theta/2} - e^{-j\theta/2}} = \frac{\sin\!\left((N + \tfrac{1}{2})\theta\right)}{\sin(\theta/2)}.$$

Notice that $D_N(\theta)$ has unit normalized area $\frac{1}{2\pi}\int_{-\pi}^{\pi} D_N(\theta)\,d\theta = 1$, but oscillates into negative sidelobes. Consider an odd square wave of unit jump height $\Delta x = 2$ ($x(t) = +1$ on $(0, T_0/2)$, $-1$ on $(-T_0/2, 0)$). Near $t = 0^+$, the partial sum simplifies via odd symmetry to:

$$x_N(t) = \frac{1}{\pi}\int_0^{\omega_0 t} D_N(\theta)\,d\theta \qquad \text{(up to } O(1/N)\text{ boundary corrections)}.$$

Differentiating with respect to $t$ locates the first overshoot maximum where $D_N(\omega_0 t) = 0$: $(N + \frac{1}{2})\omega_0 t_1 = \pi \implies \omega_0 t_1 = \frac{\pi}{N + 1/2}$. Substituting $u = (N + \frac{1}{2})\theta$ and taking $N \to \infty$ (where $(N + \frac{1}{2})\sin\!\left(\frac{u}{2N+1}\right) \to \frac{u}{2}$):

$$\lim_{N \to \infty} x_N(t_1) = \frac{2}{\pi}\int_0^{\pi} \frac{\sin u}{u}\,du = \frac{2}{\pi}\,\mathrm{Si}(\pi) \approx \frac{2}{\pi}(1.851937) \approx 1.17898.$$

Relative to the total jump height $\Delta x = 2$ (from $-1$ to $+1$), the persistent peak overshoot above $+1$ is:

$$\frac{\lim_{N\to\infty} x_N(t_1) - 1}{\Delta x} = \frac{1.17898 - 1}{2} = \frac{\mathrm{Si}(\pi)}{\pi} - \frac{1}{2} \approx 0.08949 \approx 8.95\%.$$

Thus $L^2$ error $E_N \to 0$ because the overshoot lobe narrows as $t_1 \propto 1/N$, yet $L^\infty$ peak error never decays below $8.95\%$ of any jump discontinuity.

## 4. Quantitative Scaling & Regime Comparison

| Waveform Smoothness Class | Regularity $p$ | Harmonic Decay $|a_k|$ | Truncation MSE $E_N$ | Gibbs Overshoot |
| --- | --- | --- | --- | --- |
| Square / pulse train (jumps) | $p = 0$ | $O(|k|^{-1})$ | $O(N^{-1})$ | Persistent $\approx 8.95\%$ of jump $\Delta x$ |
| Triangular / sawtooth ramp-free | $p = 1$ ($C^0$) | $O(|k|^{-2})$ | $O(N^{-3})$ | Absent (uniform convergence) |
| Continuous-slope spline | $p = 2$ ($C^1$) | $O(|k|^{-3})$ | $O(N^{-5})$ | Absent; rapid spectral roll-off |
| Infinitely smooth ($C^\infty$ periodic) | $p = \infty$ | Faster than any $|k|^{-m}$ | Super-algebraic / exponential | Absent |
| Fejér / Lanczos $\sigma$-weighted sum | Tapering window | Smooths kernel $D_N \ge 0$ | Slightly slower $L^2$ convergence | Eliminates overshoot ($0\%$ for Fejér) |

## 5. Worked Example: Square-Wave Harmonics and Triangular-Wave Parseval Residual

1. **Odd Square Wave ($\pm 6.0\text{ V}$, $T_0 = 2.0\text{ ms}$):** Half-wave odd symmetry yields $a_k = \frac{12.0}{j\pi k}$ for odd $k$ and $0$ for even $k$, so $|a_1| = \frac{12.0}{\pi} \approx 3.8197\text{ V}$ and $|a_3| = \frac{4.0}{\pi} \approx 1.2732\text{ V}$. Total power is $P_{\text{avg}} = 36.0\text{ V}^2$; harmonics $|k| \le 5$ capture $P_{\le 5} = \frac{288}{\pi^2}\left(1 + \frac{1}{9} + \frac{1}{25}\right) \approx 33.59\text{ V}^2$ ($93.3\%$).
2. **Triangular Wave Fundamental Truncation MSE ($\pm 12.0\text{ V}$):** For an even symmetric $\pm 12.0\text{ V}$ triangular wave, $P_{\text{avg}} = A^2/3 = 48.0\text{ V}^2$ and odd harmonics are $a_k = \frac{4A}{\pi^2 k^2} = \frac{48.0}{\pi^2 k^2}$. Retaining only the fundamental pair ($k = \pm 1$) captures $2|a_1|^2 = \frac{4608}{\pi^4} \approx 47.3056\text{ V}^2$ ($98.55\%$), leaving exact Parseval truncation MSE $P_{\text{err}} = 48.0 - \frac{4608}{\pi^4} \approx 0.6944\text{ V}^2$—over tenfold smaller fractionally than a square wave ($18.94\%$ residual at $N = 1$).

## 6. Model Breakdown & Practical Signal-Chain Confounders

1. **Finite rise time blurs the $O(k^{-1})$ to $O(k^{-2})$ corner:** Real digital clock edges have finite rise time $t_r > 0$, making the physical waveform trapezoidal ($p = 1$); harmonics decay as $O(k^{-1})$ only up to $f_{\text{knee}} \approx 1/(\pi t_r)$ and transition to $O(k^{-2})$ above $f_{\text{knee}}$.
2. **Duty-cycle skew re-introduces even harmonics:** A tiny timing asymmetry $\delta \tau$ off exact $50\%$ duty cycle breaks half-wave symmetry, injecting nonzero even harmonics proportional to $\sin(\pi k \delta\tau / T_0)$.
3. **Harmonic phase distortion in nonlinear loads:** Parseval's power ledger depends only on $|a_k|^2$, hiding waveform peak-factor inflation caused by phase-dispersive channels that can trip downstream ADC clipping despite identical RMS power.
4. **Non-causal brick-wall truncation:** Abruptly cutting harmonics at $|k| = N$ corresponds to an ideal non-causal sinc filter with infinite pre-ringing; practical harmonic rejection uses smooth causal analog/digital filters.

All periodic waveforms and harmonic budgets here are original synthetic teaching models and make no FCC RF emissions, EMC compliance, or hardware-certification claims.
