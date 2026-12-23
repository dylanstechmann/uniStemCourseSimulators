# From a transfer function to a time response: Laplace transforms, poles, zeros and the final value

A heated chamber, a sensor and a perfusion line are each described by a differential equation, and the question that a control engineer asks of the equation is rarely the exact solution. It is how fast the output moves, where it ends up, whether it overshoots and whether anything can make it grow without bound. The Laplace transform turns a linear differential equation into algebra, and the result, the transfer function, answers those questions from the location of a few numbers called poles and zeros. This lesson defines the transfer function, reads the time constants and the DC gain from it, builds a step response by partial fractions, uses the final value theorem and shows what a zero in the wrong half of the plane does. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Find the poles, the DC gain and the dominant time constant of a transfer function.
2. Use partial fractions to write and evaluate the step response of a stable system with real poles.
3. Apply the final value theorem and interpret zeros and poles in the right half-plane.

## Transforms and transfer functions

The unilateral **Laplace transform** of a causal signal $f(t)$ and the three core identities needed for this lesson are

$$
\begin{aligned}
F(s) &= \mathcal{L}\{f(t)\} = \int_{0^-}^{\infty} f(t)\,e^{-st}\,dt, \\
\mathcal{L}\{u_s(t)\} &= \frac{1}{s}, \qquad \mathcal{L}\!\left\{e^{-at}\,u_s(t)\right\} = \frac{1}{s + a}, \qquad \mathcal{L}\!\left\{\frac{dy}{dt}\right\} = s\,Y(s) - y(0^-).
\end{aligned}
$$

For a system starting at rest ($y(0^-) = 0$), differentiation in time becomes multiplication by $s$, turning a linear constant-coefficient differential equation into a ratio of polynomials. The **transfer function** is $G(s) = Y(s)/U(s)$, the ratio of output transform to input transform under zero initial conditions.

For the incubator of the earlier lesson, $\tau\frac{dy}{dt} = -y + K u$ with $K = 0.5\,^\circ\mathrm{C/W}$ and $\tau = 10\,\mathrm{min}$ transforms into $(\tau s + 1)Y(s) = K U(s)$. Applying a constant step of $u_0$ watts ($U(s) = u_0/s$) and splitting by partial fractions yields

$$
\begin{aligned}
G(s) &= \frac{K}{\tau s + 1}, \qquad Y(s) = G(s)\,\frac{u_0}{s} = \frac{K u_0}{s(\tau s + 1)} = K u_0\!\left(\frac{1}{s} - \frac{\tau}{\tau s + 1}\right), \\
y(t) &= K u_0\!\left(1 - e^{-t/\tau}\right), \qquad s_{\mathrm{pole}} = -\frac{1}{\tau} = -0.1\,\mathrm{min}^{-1}.
\end{aligned}
$$

Time in this example is measured in minutes, so the single pole lies at $s = -0.1\,\mathrm{min}^{-1}$.

## Poles, zeros and the DC gain

Writing a rational transfer function in factored numerator/denominator form,

$$
G(s) = \frac{N(s)}{D(s)} = K_0\,\frac{\prod_{i=1}^{m}(s - z_i)}{\prod_{k=1}^{n}(s - p_k)},
$$

the **poles** $p_k$ are the roots of the denominator $D(s) = 0$ and the **zeros** $z_i$ are the roots of the numerator $N(s) = 0$. Each distinct real pole at $s = -p$ ($p > 0$) contributes a decaying mode $e^{-pt}$ with time constant $\tau = 1/p$, so poles farther left in the open left half-plane ($\Re(s) < 0$) decay faster. The pole closest to the imaginary axis is the slowest (**dominant**) pole and governs the long-time tail once faster modes have vanished. Any pole with positive real part ($\Re(p_k) > 0$, in the right half-plane) produces a growing exponential, making the system unstable. The **DC gain** is $G(0)$, the steady-state ratio of output to a constant input when the system is stable.

**Synthetic example (time in seconds):** Consider

$$
G(s) = \frac{20}{(s + 2)(s + 10)}, \qquad p_1 = -2\,\mathrm{s}^{-1}, \quad p_2 = -10\,\mathrm{s}^{-1}, \qquad G(0) = \frac{20}{2 \times 10} = \mathbf{1}.
$$

The slowest pole is $s = -2\,\mathrm{s}^{-1}$, giving a dominant time constant of $\tau_{\mathrm{dom}} = 1/2 = 0.5\,\mathrm{s}$ (compared with $1/10 = 0.1\,\mathrm{s}$ for the faster pole).

## Step response by partial fractions

For a unit step input ($U(s) = 1/s$), the output transform is $Y(s) = G(s)/s = \frac{20}{s(s + 2)(s + 10)}$. Expanding in partial fractions and evaluating each residue by the Heaviside cover-up rule gives

$$
\begin{aligned}
Y(s) &= \frac{20}{s(s + 2)(s + 10)} = \frac{A}{s} + \frac{B}{s + 2} + \frac{C}{s + 10}, \\
A &= \left.\frac{20}{(s + 2)(s + 10)}\right|_{s=0} = \frac{20}{2 \times 10} = 1, \\
B &= \left.\frac{20}{s(s + 10)}\right|_{s=-2} = \frac{20}{(-2)(-2 + 10)} = \mathbf{-1.25}, \\
C &= \left.\frac{20}{s(s + 2)}\right|_{s=-10} = \frac{20}{(-10)(-10 + 2)} = \mathbf{0.25}.
\end{aligned}
$$

Inverting term by term yields the exact unit step response and its value at $t = 0.5\,\mathrm{s}$:

$$
\begin{aligned}
y(t) &= 1 - 1.25\,e^{-2t} + 0.25\,e^{-10t} \qquad (t \ge 0), \\
y(0.5) &= 1 - 1.25\,e^{-1} + 0.25\,e^{-5} = \mathbf{0.5418}.
\end{aligned}
$$

By $t = 0.4\,\mathrm{s}$ the fast term $0.25\,e^{-10t}$ has shrunk below $0.005$, so thereafter the response is governed by the slow mode $1 - 1.25\,e^{-2t}$. The four-time-constant estimate for the $2\%$ settling time is $4 \times 0.5 = 2\,\mathrm{s}$ (the exact value for this response is $2.07\,\mathrm{s}$, slightly longer because the slow residue magnitude $1.25$ exceeds $1$).

## The final value theorem

If every pole of $sY(s)$ lies strictly in the open left half-plane ($\Re(s) < 0$), then the **final value theorem (FVT)** gives the steady-state limit directly from the Laplace domain:

$$
y(\infty) = \lim_{t \to \infty} y(t) = \lim_{s \to 0} s\,Y(s) \qquad \bigl(\text{all poles of } sY(s) \text{ satisfy } \Re(s) < 0\bigr).
$$

For a step of size $u_0$ ($U(s) = u_0/s$) applied to a stable plant, this reduces to $y(\infty) = \lim_{s \to 0} G(s)\,u_0 = G(0)\,u_0$.

**Synthetic example:** For $Y(s) = \frac{5(s + 4)}{s(s^2 + 6s + 10)}$, first check the poles of $sY(s) = \frac{5(s + 4)}{s^2 + 6s + 10}$:

$$
\begin{aligned}
s^2 + 6s + 10 &= (s + 3)^2 + 1 = 0 \implies s = -3 \pm j \quad (\Re(s) = -3 < 0), \\
y(\infty) &= \lim_{s \to 0} \frac{5(s + 4)}{s^2 + 6s + 10} = \frac{5 \times 4}{10} = \mathbf{2.0}.
\end{aligned}
$$

The stability check is mandatory: if $G(s)$ has an unstable pole at $s = +1$, the algebraic limit $\lim_{s \to 0} sY(s)$ still evaluates to a finite number even though $y(t)$ diverges exponentially, yielding a confident wrong answer.

## Zeros and the wrong-way start

A zero shapes the weights (residues) of the modes and therefore how the output starts. A left-half-plane zero adds derivative-like kick and speeds up the initial rise, whereas a **right-half-plane (RHP) zero** causes the step response to start in the opposite direction (**inverse response**) before turning around.

**Synthetic example:** Consider $G(s) = \frac{1 - 0.5s}{(s + 1)^2}$, which has a stable double pole at $s = -1$, DC gain $G(0) = +1$, and a right-half-plane zero at $s = +2$. Expanding $Y(s) = G(s)/s$ in partial fractions gives

$$
\begin{aligned}
Y(s) &= \frac{1 - 0.5s}{s(s + 1)^2} = \frac{1}{s} - \frac{1}{s + 1} - \frac{1.5}{(s + 1)^2}, \\
y(t) &= 1 - e^{-t} - 1.5\,t\,e^{-t} \qquad (t \ge 0), \\
y(0.5) &= 1 - e^{-0.5} - 1.5(0.5)\,e^{-0.5} = \mathbf{-0.0614}.
\end{aligned}
$$

Even though the final value is $+1$, the output dips negative to $-0.0614$ at $t = 0.5$ (note $\dot{y}(0^+) = -0.5 < 0$). Plants with RHP zeros (such as boiler-drum water level swelling momentarily when steam demand rises, or a chemical reactor whose outlet briefly moves the wrong way) impose a fundamental bandwidth limit: a fast controller reacting aggressively to the initial dip pushes in the wrong direction.

## Common mistakes

- Reading the pole value $p$ as the time constant instead of its reciprocal $1/p$.
- Applying the final value theorem when a pole of $sY(s)$ lies in the right half-plane or on the imaginary axis.
- Assuming the fastest pole dominates; the slowest stable pole controls the long-time behavior.
- Forgetting that a transfer function describes a system at rest, with zero initial conditions.
- Taking the DC gain $G(0)$ as the final value for an input that is not a constant.
- Mixing units: poles in $\mathrm{s}^{-1}$ and time in minutes.

## Worked example

**Problem.** For $G(s) = \frac{12}{(s + 1)(s + 4)}$, find the poles, the DC gain, the unit step response, its value at $t = 2\,\mathrm{s}$ and the $2\%$ settling time.

**Step 1: poles and DC gain.** Setting the denominator to zero gives poles at $s = -1\,\mathrm{s}^{-1}$ and $s = -4\,\mathrm{s}^{-1}$, with DC gain

$$
G(0) = \frac{12}{(0 + 1)(0 + 4)} = \frac{12}{1 \times 4} = \mathbf{3}.
$$

**Step 2: partial fractions.** For a unit step, $Y(s) = \frac{12}{s(s + 1)(s + 4)} = \frac{A}{s} + \frac{B}{s + 1} + \frac{C}{s + 4}$:

$$
\begin{aligned}
A &= \frac{12}{1 \times 4} = 3, \qquad B = \frac{12}{(-1)(-1 + 4)} = \frac{12}{(-1)(3)} = -4, \qquad C = \frac{12}{(-4)(-4 + 1)} = \frac{12}{(-4)(-3)} = 1, \\
y(t) &= 3 - 4\,e^{-t} + e^{-4t} \qquad (t \ge 0).
\end{aligned}
$$

**Step 3: value at $t = 2\,\mathrm{s}$.** Substituting $t = 2\,\mathrm{s}$ gives

$$
y(2) = 3 - 4\,e^{-2} + e^{-8} = 3 - 4 \times 0.1353 + 0.0003 = \mathbf{2.459}.
$$

**Step 4: settling time.** The slow pole is $s = -1\,\mathrm{s}^{-1}$, with dominant time constant $\tau = 1\,\mathrm{s}$, so four time constants gives $4\tau = 4\,\mathrm{s}$; the exact $2\%$ settling time (where $|y(t) - 3| = 0.06$) is $4.20\,\mathrm{s}$.

## Limits of this lesson

All numbers are synthetic. The lesson covers linear systems with rational transfer functions, starting at rest, and real poles or the simplest complex pair; it does not cover repeated poles in general, time delays, nonlinearity or saturation, and the settling-time rule of four time constants is an approximation for systems with one dominant pole.
