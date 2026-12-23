# Fourier representations and energy ledgers

A sinusoidal frequency response describes one input component. A Fourier representation combines components across all frequencies to describe a complete signal and makes convolution, filtering and energy comparable in two domains. This original foundation uses explicit continuous and discrete conventions; their frequency variables and normalization factors differ. All signals are mathematical constructions, not measured instrument recordings.

## Fix the continuous convention

For an integrable, square-integrable continuous-time signal $x(t)$, fix the angular-frequency ($\omega$, in radians per unit time) Fourier transform pair and the **Plancherel / Parseval energy identity**:

$$
\begin{aligned}
X(\omega) &= \int_{-\infty}^{\infty} x(t)\,e^{-i\omega t}\,dt, \qquad x(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty} X(\omega)\,e^{i\omega t}\,d\omega, \\
E_x &= \int_{-\infty}^{\infty} |x(t)|^2\,dt = \frac{1}{2\pi}\int_{-\infty}^{\infty} |X(\omega)|^2\,d\omega.
\end{aligned}
$$

Changing the frequency variable from angular frequency $\omega$ to cyclic frequency $f = \omega/(2\pi)$ shifts the $1/(2\pi)$ normalization factors; always state the convention before computing integrals.

**Worked pulse:** Take a unit-width rectangular pulse $x_0(t) = 1$ on $|t| \le \frac{1}{2}$ and $0$ elsewhere. Direct integration yields

$$
\begin{aligned}
X_0(\omega) &= \int_{-1/2}^{1/2} e^{-i\omega t}\,dt = \left[\frac{e^{-i\omega t}}{-i\omega}\right]_{-1/2}^{1/2} = \frac{2\sin(\omega/2)}{\omega}, \qquad X_0(0) = \lim_{\omega \to 0} X_0(\omega) = 1, \\
E_{x_0} &= \int_{-1/2}^{1/2} 1^2\,dt = 1.
\end{aligned}
$$

Its self-convolution $(x_0 * x_0)(t) = 1 - |t|$ is a unit-height triangle supported on $[-1, 1]$ with energy $2\int_0^1 (1 - t)^2\,dt = \frac{2}{3}$. By the convolution theorem, the Fourier transform of $(x_0 * x_0)(t)$ is $X_0(\omega)^2$—never the transform of the pointwise square $x_0(t)^2$.

## A distinct rectangle and its convolution

For the rehearsal, take the wider rectangular pulse $x(t) = 1$ on $|t| \le 1$ and $0$ elsewhere. Direct integration gives

$$
\begin{aligned}
X(\omega) &= \int_{-1}^{1} e^{-i\omega t}\,dt = \frac{e^{i\omega} - e^{-i\omega}}{i\omega} = \frac{2\sin\omega}{\omega}, \qquad X(0) = \int_{-1}^{1} 1\,dt = 2, \\
X\!\left(\frac{\pi}{2}\right) &= \frac{2\sin(\pi/2)}{\pi/2} = \frac{4}{\pi}, \qquad X(\pi) = 0 \quad (\text{first positive zero at } \omega = \pi).
\end{aligned}
$$

The zero-frequency value $X(0) = 2$ equals the pulse area. The apparent $0/0$ at $\omega = 0$ is a removable limit, not a missing spectral component, and individual point values at the discontinuity endpoints $t = \pm 1$ do not alter any integral.

Convolving $x$ with itself measures the overlap length of $[-1, 1]$ and $[t - 1, t + 1]$, producing a triangular pulse $y(t) = (x * x)(t)$ supported on $|t| \le 2$:

$$
\begin{aligned}
y(t) &= \int_{-\infty}^{\infty} x(\tau)\,x(t - \tau)\,d\tau = \begin{cases} 2 - |t|, & |t| \le 2, \\ 0, & |t| > 2, \end{cases} \\
y(0) &= 2, \qquad Y(0) = \int_{-2}^{2} (2 - |t|)\,dt = 4 = X(0)^2, \\
E_y &= \int_{-2}^{2} (2 - |t|)^2\,dt = 2\int_{0}^{2} (2 - t)^2\,dt = 2\left[\frac{(2 - t)^3}{-3}\right]_{0}^{2} = \frac{16}{3}.
\end{aligned}
$$

Integrating the squared triangle directly checks the energy ledger independently of any Fourier table.

In this transform convention, LTI filtering multiplies spectra ($Y(\omega) = H(\omega)X(\omega)$), so output energy is a frequency-weighted integral over the occupied spectrum:

$$
E_y = \frac{1}{2\pi}\int_{-\infty}^{\infty} |H(\omega)|^2\,|X(\omega)|^2\,d\omega.
$$

Multiplying input energy by $|H(0)|^2$ (DC gain squared) is generally wrong whenever $H(\omega)$ varies across the frequencies carried by $X(\omega)$. A static scalar gain and a frequency-dependent system are distinct objects.

## Discrete frequency is periodic

For an absolutely summable discrete sequence $x[n]$, define the **discrete-time Fourier transform (DTFT)** in normalized angular frequency $\Omega$ (radians per sample), together with its inverse and Parseval identity over one $2\pi$ period:

$$
\begin{aligned}
X_d(\Omega) &= \sum_{n=-\infty}^{\infty} x[n]\,e^{-i\Omega n}, \qquad X_d(\Omega + 2\pi) = X_d(\Omega), \\
x[n] &= \frac{1}{2\pi}\int_{-\pi}^{\pi} X_d(\Omega)\,e^{i\Omega n}\,d\Omega, \qquad \sum_{n=-\infty}^{\infty} |x[n]|^2 = \frac{1}{2\pi}\int_{-\pi}^{\pi} |X_d(\Omega)|^2\,d\Omega.
\end{aligned}
$$

Replacing $\Omega$ by $\Omega + 2\pi$ leaves $e^{-i(\Omega + 2\pi)n} = e^{-i\Omega n}$ unchanged for every integer $n$. Physical angular frequency $\omega$ and sample frequency $\Omega$ relate by $\Omega = \omega T$, which is the periodicity underlying aliasing; that relation does not make continuous and discrete transforms interchangeable without explicit sampling and reconstruction assumptions.

Consider the causal geometric impulse response $h[n] = \left(\frac{1}{2}\right)^n$ for $n \ge 0$ ($0$ for $n < 0$). Because $\sum_{n=0}^{\infty} 2^{-n} = 2 < \infty$, the convolution operator is BIBO-stable and its DTFT sums in closed form:

$$
\begin{aligned}
H(\Omega) &= \sum_{n=0}^{\infty} \left(\frac{1}{2}\,e^{-i\Omega}\right)^n = \frac{1}{1 - \frac{1}{2}\,e^{-i\Omega}}, \\
H(0) &= \frac{1}{1 - \frac{1}{2}} = 2, \qquad H(\pi) = \frac{1}{1 + \frac{1}{2}} = \frac{2}{3}, \\
\left|H\!\left(\frac{\pi}{2}\right)\right| &= \left|\frac{1}{1 - \frac{1}{2}(-i)}\right| = \frac{1}{\sqrt{1^2 + (1/2)^2}} = \frac{2}{\sqrt{5}}.
\end{aligned}
$$

Notice that $\bigl|H(\pi/2)\bigr| = 2/\sqrt{5}$ comes directly from the complex denominator $1 + i/2$, not by plugging into an analog first-order corner formula.

## Verify a finite input and infinite output tail

Drive $h[n] = (1/2)^n$ ($n \ge 0$) with the three-sample input $x[n] = 1$ at $n = 0, 1, 2$ and $0$ elsewhere (input energy $E_x = 1^2 + 1^2 + 1^2 = 3$). Evaluating the causal convolution $y[n] = \sum_{m=0}^{2} h[n - m]$ gives

$$
\begin{aligned}
y[0] &= 1, \qquad y[1] = 1 + \frac{1}{2} = \frac{3}{2}, \qquad y[2] = 1 + \frac{1}{2} + \frac{1}{4} = \frac{7}{4}, \\
y[n] &= \frac{7}{4}\left(\frac{1}{2}\right)^{n - 2} \quad (n \ge 2) \implies y[3] = \frac{7}{8},\; y[4] = \frac{7}{16},\; \dots
\end{aligned}
$$

Although the input has finite support, the recursive impulse response produces an **infinite geometric output tail**. A complete energy ledger must sum both the transient prefix and the exact geometric-square tail:

$$
\begin{aligned}
\sum_{n=0}^{2} y[n]^2 &= 1^2 + \left(\frac{3}{2}\right)^2 + \left(\frac{7}{4}\right)^2 = 1 + \frac{9}{4} + \frac{49}{16} = \frac{101}{16}, \\
\sum_{n=3}^{\infty} y[n]^2 &= \sum_{m=0}^{\infty} \left(\frac{7}{8}\right)^2 \left(\frac{1}{4}\right)^m = \frac{49/64}{1 - 1/4} = \frac{49}{48}, \\
E_y &= \frac{101}{16} + \frac{49}{48} = \frac{303 + 49}{48} = \frac{352}{48} = \frac{22}{3}.
\end{aligned}
$$

Truncating the sequence before the tail is summed undercounts energy even when a plot looks settled. Notice also that $E_y = \frac{22}{3} \approx 7.333$ equals neither $|H(0)|^2 E_x = 4 \times 3 = 12$ nor any single-frequency magnitude times $E_x$.

An independent check evaluates $\frac{1}{2\pi}\int_{-\pi}^{\pi} |H(\Omega)\,X_d(\Omega)|^2\,d\Omega$ by refining periodic quadrature over $[-\pi, \pi]$. Keep frequency-grid discretization error separate from time-domain tail truncation: a finite $N$-point DFT enforces its own periodic extension and sample length and is not automatically identical to the infinite-sequence DTFT.

## Interpretation and scope

Always track signal support, amplitude, transform normalization, phase, convolution bounds and the energy denominator. Signed signals can have zero area ($X(0) = 0$) yet nonzero energy; a magnitude spectrum $|X(\omega)|$ discards phase and does not uniquely recover the time-domain waveform. Modulation, general Fourier-series convergence and broad filter synthesis remain outside these selected examples.

[MIT OCW 6.003 Fall 2011 calendar](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/calendar/) lectures 14–20 provide link-only Fourier/continuous/discrete scope. All examples, integrals and tasks are original with substantial AI assistance; no source exercise, figure, code or data is imported. Numerical agreement checks the supplied signal models, not real acquisition performance or measured workload. The package remains partial and unreviewed.
