# Fourier filtering, periodic solutions and truncation evidence

The existing forced-chamber reading uses a few harmonics of one periodic input. A harmonic approximation becomes far more informative when we state its exact coefficient conventions, distinguish the unique periodic steady-state response from an initial-value trajectory with transients, and prove an explicit bound on what harmonic truncation omits. This original mathematical example uses a unit square input in normalized time; it is not a sampled experimental signal. The derivation connects the existing first-order, Fourier and convolution readings without importing a university problem.

## Fix the input and coefficient convention

Let $u(t)$ be the $2\pi$-periodic odd square wave equal to $+1$ on $(0, \pi)$ and $-1$ on $(-\pi, 0)$ (values assigned at the jump points $t \in \pi\mathbb{Z}$ do not affect its Riemann integrals). Adopt the standard $2\pi$-periodic Fourier expansion

$$
u(t) \sim \frac{a_0}{2} + \sum_{n=1}^{\infty}\bigl(a_n\cos(nt) + b_n\sin(nt)\bigr),
$$

with Euler–Fourier coefficients normalized by $\frac{1}{\pi}$ over $[-\pi, \pi]$:

$$
a_n = \frac{1}{\pi}\int_{-\pi}^{\pi} u(t)\cos(nt)\,dt,
\qquad
b_n = \frac{1}{\pi}\int_{-\pi}^{\pi} u(t)\sin(nt)\,dt.
$$

Because $u(-t) = -u(t)$ is odd, its mean $a_0/2$ and every cosine coefficient $a_n$ vanish identically ($a_n = 0$ for all $n \ge 0$). Direct integration on $(0, \pi)$ gives the sine coefficients:

$$
b_n = \frac{2}{\pi}\int_0^\pi \sin(nt)\,dt = \frac{2}{\pi}\left[-\frac{\cos(nt)}{n}\right]_0^\pi
= \frac{2\bigl(1 - (-1)^n\bigr)}{\pi n}
= \begin{cases}
\dfrac{4}{\pi n}, & n \text{ odd}, \\[8pt]
0, & n \text{ even}.
\end{cases}
$$

Recording both the period normalization and the odd-harmonic parity matters: formulas copied from a different period convention ($T \neq 2\pi$) carry different frequencies $n\omega$ or prefactors.

At every continuity point $t \notin \pi\mathbb{Z}$, the Fourier series converges pointwise to $u(t)$. At every jump discontinuity $t = k\pi$, it converges to the midpoint of the two one-sided limits, $\frac{1}{2}\bigl(u(k\pi^-) + u(k\pi^+)\bigr) = 0$. Finite partial sums exhibit Gibbs overshoot near every jump and cannot converge uniformly to the discontinuous input $u(t)$: adding more harmonics narrows the transition zone without reducing the limiting relative overshoot. Crucially, these input-series properties do not automatically describe the smoother filtered output of a differential equation.

## Solve each harmonic, with its phase

Drive the first-order linear filter $y' + a y = u(t)$ with decay rate $a > 0$. For a single sinusoidal forcing mode $b_n\sin(nt)$, substitute the periodic trial $y_n(t) = A_n\sin(nt) + B_n\cos(nt)$ into $y_n' + a y_n = b_n\sin(nt)$ and equate $\sin(nt)$ and $\cos(nt)$ coefficients:

$$
\begin{bmatrix}a & -n \\ n & a\end{bmatrix}\begin{bmatrix}A_n \\ B_n\end{bmatrix}
= \begin{bmatrix}b_n \\ 0\end{bmatrix}
\implies
A_n = \frac{a b_n}{a^2 + n^2},
\qquad
B_n = -\frac{n b_n}{a^2 + n^2}.
$$

In amplitude–phase form, $y_n(t) = R_n\sin(nt - \phi_n)$ with response amplitude and phase lag

$$
R_n = \sqrt{A_n^2 + B_n^2} = \frac{|b_n|}{\sqrt{a^2 + n^2}},
\qquad
\phi_n = \arctan\!\left(\frac{n}{a}\right).
$$

Both components $A_n$ and $B_n$ are indispensable: keeping the amplitude $R_n$ with an incorrect phase shifts the waveform at every observation time. Summing over all odd $n$ builds the unique periodic solution $y_{\mathrm{per}}(t)$ (a nonzero mean input $\overline{u}$ would additionally contribute the constant offset $\overline{u}/a$).

**Worked case ($a = 2$).** For the fundamental ($n = 1$, $b_1 = 4/\pi$) and third harmonic ($n = 3$, $b_3 = 4/(3\pi)$):

$$
\begin{aligned}
n = 1:\quad & A_1 = \frac{8}{5\pi}, \qquad B_1 = -\frac{4}{5\pi}, \qquad R_1 = \frac{4}{\pi\sqrt{5}} \approx 0.569410, \qquad \phi_1 = \arctan\!\left(\frac{1}{2}\right) \approx 0.463648\,\mathrm{rad}, \\[4pt]
n = 3:\quad & R_3 = \frac{4}{3\pi\sqrt{4 + 9}} = \frac{4}{3\pi\sqrt{13}} \approx 0.117711.
\end{aligned}
$$

Comparing $R_3/R_1 = \frac{1}{3}\sqrt{\frac{5}{13}} \approx 0.2067$ with the raw input ratio $b_3/b_1 = \frac{1}{3} \approx 0.3333$ confirms that first-order filtering attenuates high harmonics more strongly than the input spectrum alone.

**Distinct rehearsal ($a = 1$).** Changing the decay constant to $a = 1$ gives

$$
\begin{aligned}
n = 1:\quad & A_1 = \frac{2}{\pi}, \qquad B_1 = -\frac{2}{\pi}, \qquad R_1 = \frac{4}{\pi\sqrt{2}}, \qquad \phi_1 = \arctan(1) = \frac{\pi}{4}, \\[4pt]
n = 3:\quad & R_3 = \frac{4}{3\pi\sqrt{1 + 9}} = \frac{4}{3\pi\sqrt{10}}.
\end{aligned}
$$

Always compute the filtered ratio $R_3/R_1$ from the two output amplitudes rather than reusing the raw input ratio $1/3$.

## A conservative uniform output-tail bound

Because $\sqrt{a^2 + n^2} \ge n$ for all $a > 0$, each omitted odd harmonic with index $n > N$ has maximum pointwise magnitude bounded by $R_n = \frac{4}{\pi n\sqrt{a^2 + n^2}} \le \frac{4}{\pi n^2}$. Applying the triangle inequality and comparing the tail sum against a decreasing integral yields a **uniform truncation certificate** for $y_N(t) = \sum_{\substack{1 \le n \le N \\ n\text{ odd}}} y_n(t)$:

$$
\begin{aligned}
\sup_{t \in \mathbb{R}} \bigl|y_{\mathrm{per}}(t) - y_N(t)\bigr|
&\le \sum_{\substack{n > N \\ n\text{ odd}}} \frac{4}{\pi n\sqrt{a^2 + n^2}}
\le \frac{4}{\pi}\sum_{n = N+1}^{\infty} \frac{1}{n^2} \\
&\le \frac{4}{\pi}\int_{N}^{\infty} \frac{dx}{x^2}
= \frac{4}{\pi N} \qquad (N \ge 1).
\end{aligned}
$$

Including even indices in the middle sum makes this bound deliberately conservative: it certifies a rigorous upper limit on the periodic output error for every integer $N \ge 1$, without claiming that the observed maximum error equals $\frac{4}{\pi N}$. Because $\sum R_n < \infty$, the Weierstrass $M$-test proves **uniform convergence** of the periodic output series—even though the discontinuous input series converges only pointwise and fails to converge uniformly. Evaluating the certificate gives:

$$
N = 20:\quad \frac{4}{20\pi} = \frac{1}{5\pi} \approx 0.0636620,
\qquad
\frac{4}{\pi N} < 0.02 \iff N > \frac{4}{0.02\pi} \approx 63.66 \implies N = 64 \text{ suffices}.
$$

Do not infer term-by-term differentiability of the series from uniform convergence of $y_N(t)$ alone. Because the forcing $u(t)$ jumps at every multiple of $\pi$, the periodic output $y_{\mathrm{per}}(t)$ is continuous everywhere but has discontinuous first derivatives (distinct left and right slopes) at every switch point. Away from the jumps, the differential equation can be verified by stronger local convergence arguments or by the independent piecewise exact solution below.

## Independent periodic reference from a half-cycle map

Set $E = e^{-a\pi} \in (0, 1)$ for $a > 0$. On the positive half cycle $0 \le t \le \pi$, where $u(t) = +1$, solving $y' + ay = 1$ exactly yields

$$
y(t) = \frac{1}{a} + \left(y(0) - \frac{1}{a}\right)e^{-at}, \qquad 0 \le t \le \pi.
$$

Half-cycle antisymmetry of the unique $2\pi$-periodic orbit requires $y_{\mathrm{per}}(\pi) = -y_{\mathrm{per}}(0)$. Solving $\frac{1}{a} + \left(y_{\mathrm{per}}(0) - \frac{1}{a}\right)E = -y_{\mathrm{per}}(0)$ gives the exact switching value:

$$
y_{\mathrm{per}}(0)\,(1 + E) = -\frac{1 - E}{a}
\implies
y_{\mathrm{per}}(0) = -\frac{1 - E}{a(1 + E)}.
$$

For $a = 1$, $E = e^{-\pi}$ gives $y_{\mathrm{per}}(0) = -\frac{1 - e^{-\pi}}{1 + e^{-\pi}} \approx -0.917152$. The negative half cycle $(\pi, 2\pi)$ follows immediately by antisymmetry, $y_{\mathrm{per}}(t + \pi) = -y_{\mathrm{per}}(t)$. Over a full $2\pi$ period, any two solutions contract according to $|y_1(2\pi) - y_2(2\pi)| = e^{-2a\pi}|y_1(0) - y_2(0)|$ with $e^{-2a\pi} < 1$, proving existence, uniqueness, and global attraction of $y_{\mathrm{per}}(t)$—completely independently of Fourier truncation.

For an initial-value problem starting from an arbitrary $y(0) = y_0$, linearity decomposes the exact trajectory into the periodic response plus a decaying homogeneous transient:

$$
y(t) = y_{\mathrm{per}}(t) + \bigl(y_0 - y_{\mathrm{per}}(0)\bigr)e^{-at}.
$$

Consequently, a periodic truncation bound $\frac{4}{\pi N}$ alone never bounds the error from ignoring the initial transient: starting from rest ($y_0 = 0$) leaves a transient $-y_{\mathrm{per}}(0)e^{-at}$ that can easily dominate the harmonic tail at early times. A valid total error budget must account separately for harmonic truncation, the omitted homogeneous transient, and any numerical or input-discretization error.

## Evidence and limits

Implement the truncated harmonic sum $y_N(t)$ and the exact piecewise half-cycle map independently. Sample densely around switching points, compare observed grid maxima against the conservative certificate $\frac{4}{\pi N}$, and verify why a finite sampling grid alone cannot prove a supremum bound. Check phase lag, exact $2\pi$-periodicity, and the size of the jump in one-sided derivatives at $t = 0$ and $t = \pi$. The [MIT OCW 18.03SC Fall 2011 Unit III](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iii-fourier-series-and-laplace-transform/) is a link-only scope comparator. The text, parameters and tasks are original and AI-assisted. General Fourier convergence theory, arbitrary signals and nonlinear harmonic balance remain deferred; the course is partial and unreviewed.
