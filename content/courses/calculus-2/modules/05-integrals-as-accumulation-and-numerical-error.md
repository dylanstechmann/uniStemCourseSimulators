# Integrals as accumulation: total consumption from rate data, numerical rules with error bounds and improper integrals

Experiments often measure rates: how fast cells consume glucose, how fast a gel releases a protein, how fast oxygen is taken up. The total over a period is the integral of the rate. This lesson computes totals both exactly, when a model is available, and numerically from sampled data, quantifies the numerical error, and uses an improper integral to find the total ever released by a decaying source.

## Learning objectives

By the end of this lesson, you should be able to:

1. Set up and evaluate the definite integral of a rate model to obtain a total accumulated amount.
2. Apply the trapezoidal and Simpson's rules to sampled rate data and bound the trapezoidal error using the second derivative.
3. Evaluate an improper integral of a decaying rate, test its convergence and interpret the finite total.

## Accumulation is an integral

If $q(t)$ is an integrable rate (amount per unit time), the total amount accumulated between $t = a$ and $t = b$ is the definite integral

$$
Q = \int_a^b q(t)\,dt,
\qquad
\text{units}(Q) = \left(\frac{\text{amount}}{\text{time}}\right) \times \text{time} = \text{amount}.
$$

Suppose a growing culture consumes glucose at a synthetic rate $q(t) = 0.5\,e^{0.03t}\,\mathrm{mmol/h}$, rising exponentially as the cells multiply. Over the $48\,\mathrm{h}$ interval $[0, 48]$, applying the Fundamental Theorem of Calculus yields the exact total:

$$
\begin{aligned}
Q &= \int_0^{48} 0.5\,e^{0.03t}\,dt \\
&= \left[\frac{0.5}{0.03}\,e^{0.03t}\right]_0^{48}
= \frac{0.5}{0.03}\bigl(e^{1.44} - 1\bigr) \approx 53.68\,\mathrm{mmol}.
\end{aligned}
$$

## When only samples exist

In an experiment you might not have a closed-form rate formula; instead you measure $q(t_k)$ at evenly spaced intervals $h = \frac{b-a}{n}$, here every $h = 12\,\mathrm{h}$ ($n = 4$ subintervals):

| $t$ ($\mathrm{h}$) | $q(t)$ ($\mathrm{mmol/h}$) |
|---|---|
| 0 | 0.5 |
| 12 | 0.7167 |
| 24 | 1.0272 |
| 36 | 1.4723 |
| 48 | 2.1103 |

The **composite trapezoidal rule** joins adjacent samples by straight chords and sums the resulting $n$ trapezoid areas:

$$
\begin{aligned}
T_n &= h\left(\frac{q_0}{2} + \sum_{k=1}^{n-1} q_k + \frac{q_n}{2}\right), \\
T_4 &= 12\left(\frac{0.5}{2} + 0.7167 + 1.0272 + 1.4723 + \frac{2.1103}{2}\right) \\
&= 12 \times 4.52135 \approx 54.26\,\mathrm{mmol}.
\end{aligned}
$$

**Composite Simpson's rule** fits quadratic parabolas through consecutive pairs of subintervals (requiring an even number of subintervals $n$):

$$
\begin{aligned}
S_n &= \frac{h}{3}\left(q_0 + 4\sum_{\substack{k=1 \\ k\text{ odd}}}^{n-1} q_k + 2\sum_{\substack{k=2 \\ k\text{ even}}}^{n-2} q_k + q_n\right), \\
S_4 &= \frac{12}{3}\Bigl(0.5 + 4(0.7167) + 2(1.0272) + 4(1.4723) + 2.1103\Bigr) \\
&= 4 \times 13.4207 \approx 53.68\,\mathrm{mmol}.
\end{aligned}
$$

Compared with the exact total $Q \approx 53.68\,\mathrm{mmol}$, the trapezoidal estimate is high by $0.58\,\mathrm{mmol}$, whereas Simpson's estimate is within $0.005\,\mathrm{mmol}$.

## Bounding the error

For a twice-continuously-differentiable rate $q$ on $[a, b]$ sampled with uniform step $h = \frac{b-a}{n}$, the composite trapezoidal error satisfies $E_T = Q - T_n = -\frac{(b-a)h^2}{12}\,q''(\xi)$ for some $\xi \in (a, b)$, yielding the rigorous upper bound

$$
|E_T| \le \frac{(b - a)\,h^2}{12}\,\max_{t \in [a, b]} \bigl|q''(t)\bigr|.
$$

For our synthetic rate, differentiating twice gives $q''(t) = 0.5\,(0.03)^2 e^{0.03t} = 4.5 \times 10^{-4}\,e^{0.03t}$, which is strictly increasing on $[0, 48]$ and attains its maximum at the right endpoint $t = 48\,\mathrm{h}$:

$$
\begin{aligned}
\max_{t \in [0, 48]} \bigl|q''(t)\bigr| &= q''(48) = 0.5 \times 0.03^2\,e^{1.44} \approx 0.00190\,\mathrm{mmol/h^3}, \\
|E_T| &\le \frac{48 \times 12^2}{12} \times 0.00190 = 576 \times 0.00190 \approx 1.09\,\mathrm{mmol}.
\end{aligned}
$$

The actual error ($0.58\,\mathrm{mmol}$) sits comfortably inside the $1.09\,\mathrm{mmol}$ certificate. Because $q$ is strictly convex ($q''(t) > 0$), every secant chord lies above the curve, so $E_T < 0$ and the trapezoidal rule systematically overestimates. Since the bound scales as $h^2$, halving the step $h$ cuts the guaranteed bound by a factor of $4$. By contrast, Simpson's error scales as $|E_S| \le \frac{(b-a)h^4}{180}\max_{[a,b]}|q^{(4)}(t)|$, explaining why four panels already achieve three-digit accuracy on a smooth exponential. With real experimental data, the true $q''$ is unknown, yet this error structure still indicates how curvature determines the sign of bias, how strongly sampling spacing matters, and when measurement noise in $q$ will dominate over quadrature truncation as $h$ shrinks.

## Improper integrals: the total from a source that never quite stops

A gel releases a factor at a synthetic rate that decays exponentially as the supply depletes: $r(t) = 2.0\,e^{-0.1t}\,\mu\mathrm{g/h}$ for $t \ge 0$. The total amount ever released is a Type I improper integral defined by taking the finite horizon $T \to \infty$:

$$
\begin{aligned}
\int_0^\infty 2.0\,e^{-0.1t}\,dt
&= \lim_{T \to \infty} \int_0^T 2.0\,e^{-0.1t}\,dt \\
&= \lim_{T \to \infty} \left[-\frac{2.0}{0.1}\,e^{-0.1t}\right]_0^T
= \lim_{T \to \infty} 20\bigl(1 - e^{-0.1T}\bigr) = 20\,\mu\mathrm{g}.
\end{aligned}
$$

The integral converges because the exponential tail decays rapidly enough for $e^{-0.1T} \to 0$. Solving $20(1 - e^{-0.1t_{1/2}}) = 10$ gives the half-release time

$$
e^{-0.1t_{1/2}} = \frac{1}{2}
\implies t_{1/2} = \frac{\ln 2}{0.1} \approx 6.9\,\mathrm{h}.
$$

Not every decaying rate produces a finite total. Compare the harmonic and inverse-square benchmark tails on $[1, \infty)$:

$$
\int_1^\infty \frac{dt}{t} = \lim_{T \to \infty} \ln T = +\infty \quad (\text{diverges}),
\qquad
\int_1^\infty \frac{dt}{t^2} = \lim_{T \to \infty} \left(1 - \frac{1}{T}\right) = 1 \quad (\text{converges}).
$$

Comparing an unknown decaying rate against these reference $p$-integrals is how convergence is established rigorously.

## Common mistakes

- Mixing units: integrating a rate in $\mathrm{mmol/h}$ over a time axis recorded in minutes gives an answer $60$ times too small.
- Using Simpson's rule with an odd number of subintervals $n$, which violates the paired-parabola construction.
- Assuming a numerical answer is accurate merely because many decimal digits are printed; the quadrature error bound and measurement noise set the useful precision.
- Concluding that an improper integral converges solely because $\lim_{t \to \infty} r(t) = 0$.
- Forgetting that the sign of the trapezoidal error depends on curvature: it overestimates convex rates ($q'' > 0$) and underestimates concave rates ($q'' < 0$).

## Worked example

**Problem.** If the culture's rate data were sampled every $24\,\mathrm{h}$ instead of $12\,\mathrm{h}$ (using only the three points at $t = 0, 24, 48\,\mathrm{h}$ with $h = 24\,\mathrm{h}$ and $n = 2$), what would the trapezoidal estimate and its error bound be?

**Step 1: estimate.** Applying the composite trapezoidal rule with $h = 24\,\mathrm{h}$ gives

$$
T_2 = 24\left(\frac{0.5}{2} + 1.0272 + \frac{2.1103}{2}\right) = 24 \times 2.33235 \approx 55.98\,\mathrm{mmol}.
$$

**Step 2: error.** Comparing with $Q \approx 53.68\,\mathrm{mmol}$ gives an actual error of $55.98 - 53.68 = 2.30\,\mathrm{mmol}$. Doubling $h$ from $12\,\mathrm{h}$ to $24\,\mathrm{h}$ quadruples $h^2$ in the Lagrange–Peano trapezoidal bound:

$$
|E_T| \le \frac{48 \times 24^2}{12} \times 0.00190 = 2304 \times 0.00190 \approx 4.38\,\mathrm{mmol},
$$

which is exactly four times the $12\,\mathrm{h}$ bound ($1.09\,\mathrm{mmol}$), while the actual error also grows by almost fourfold (from $0.58$ to $2.30\,\mathrm{mmol}$).

**Step 3: decision.** Sampling interval choice is part of experimental design: if the total consumption must be certified to within $1\,\mathrm{mmol}$, sampling every $24\,\mathrm{h}$ is not enough for a rate that grows this fast, and even $h = 12\,\mathrm{h}$ needs either a higher-order rule or finer spacing to bring the worst-case trapezoidal certificate below $1\,\mathrm{mmol}$.

## Limits of this lesson

Rates are synthetic and noise-free. Real rate measurements carry random noise, instrument drift and calibration bias that numerical integration does not remove. All bounds rely on smoothness assumptions about the underlying rate function over the entire sampling interval.
