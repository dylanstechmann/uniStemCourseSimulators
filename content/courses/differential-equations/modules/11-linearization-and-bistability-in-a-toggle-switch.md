# Nonlinear systems and linearization: a two-gene toggle switch and bistability

Most of the systems this course models are nonlinear, and the linear tools of the previous lessons still apply to them in one crucial way: near a steady state, small disturbances obey a linear ODE whose eigenvalues govern local growth or decay. This lesson applies local linearization to a classic model of a binary cell-fate decision—two mutually repressing genes. Under weak repression, the circuit admits only one balanced steady state. Under strong repression, that balanced state turns into an unstable saddle and two new stable asymmetric states emerge, one with gene $X$ high and $Y$ low and the other the reverse. Once tipped into either state, the switch holds it as a cellular memory. All values are dimensionless and synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Find the steady states of a two-variable nonlinear system, including the symmetric one, and write the Jacobian there.
2. Compute the eigenvalues of the Jacobian and interpret a positive one as an instability and a negative one as a relaxation rate.
3. Explain bistability, and how a parameter crossing a threshold creates two stable states.

## The model

Let $x(t)$ and $y(t)$ denote the dimensionless concentrations of two proteins, each degraded at unit rate and each synthesized at a rate repressed cooperatively (Hill exponent $2$) by the other:

$$
\frac{dx}{dt} = \frac{a}{1 + y^2} - x,
\qquad
\frac{dy}{dt} = \frac{a}{1 + x^2} - y.
$$

Here $a > 0$ is the maximal synthesis rate in units of the repression threshold, and time is measured in units of the protein lifetime.

## Steady states

At any equilibrium $(x^*, y^*)$, both rates vanish simultaneously:

$$
x = \frac{a}{1 + y^2}, \qquad y = \frac{a}{1 + x^2}.
$$

One branch is always symmetric ($x = y = s$), satisfying the monotone cubic equation $s(1 + s^2) = a$, or $s^3 + s - a = 0$. To locate asymmetric equilibria ($x \neq y$), subtract the two equilibrium relations $x + xy^2 = a$ and $y + x^2 y = a$:

$$
(x - y) - xy(x - y) = (x - y)(1 - xy) = 0.
$$

Whenever $x \neq y$, we must have $xy = 1$; substituting $y = 1/x$ into $x(1 + y^2) = a$ yields $x + \frac{1}{x} = a$, or the quadratic $x^2 - ax + 1 = 0$, which admits positive real roots if and only if $a > 2$:

$$
x_{\pm} = \frac{a \pm \sqrt{a^2 - 4}}{2}, \qquad y_{\pm} = \frac{1}{x_{\pm}} = \frac{a \mp \sqrt{a^2 - 4}}{2} \qquad (a > 2).
$$

For $a = 3$:

- The symmetric steady state solves $s^3 + s - 3 = 0$, giving $s \approx 1.2134$.
- The two asymmetric steady states are

$$
x = \frac{3 + \sqrt{5}}{2} \approx 2.6180, \qquad y = \frac{3 - \sqrt{5}}{2} \approx 0.3820,
$$

and its mirror image $(0.3820, 2.6180)$, directly verified by $\frac{3}{1 + 2.6180^2} \approx 0.3820$.

## Linearization

Near any steady state $(x^*, y^*)$, write $x = x^* + u$ and $y = y^* + v$ with $u, v$ small. To first order, $\begin{bmatrix}\dot{u} \\ \dot{v}\end{bmatrix} = J(x^*, y^*)\begin{bmatrix}u \\ v\end{bmatrix}$, where the **Jacobian** matrix of partial derivatives is

$$
J(x^*, y^*) = \begin{bmatrix}
\dfrac{\partial f_1}{\partial x} & \dfrac{\partial f_1}{\partial y} \\[8pt]
\dfrac{\partial f_2}{\partial x} & \dfrac{\partial f_2}{\partial y}
\end{bmatrix}_{(x^*, y^*)}
= \begin{bmatrix}-1 & -c_y \\ -c_x & -1\end{bmatrix},
\qquad
c_y = \frac{2a y^*}{(1 + (y^*)^2)^2},
\qquad
c_x = \frac{2a x^*}{(1 + (x^*)^2)^2}.
$$

The negative off-diagonal entries reflect mutual repression. Solving $\det(J - \lambda I) = (-1 - \lambda)^2 - c_x c_y = 0$ yields the closed-form eigenvalues

$$
\lambda_{1,2} = -1 \pm \sqrt{c_x c_y}, \qquad \det(J) = 1 - c_x c_y.
$$

**Symmetric steady state ($a = 3$, $s \approx 1.2134$).** Here $c_x = c_y = m$, where

$$
m = \frac{2as}{(1 + s^2)^2} = \frac{2 \times 3 \times 1.2134}{(1 + 1.4724)^2} \approx 1.1911.
$$

The Jacobian $\begin{bmatrix}-1 & -m \\ -m & -1\end{bmatrix}$ has eigenvalues $-1 \pm m$:

$$
\begin{aligned}
\mathbf{v}_{\mathrm{sym}} = \begin{bmatrix}1 \\ 1\end{bmatrix}:\quad & \lambda_2 = -1 - m \approx -2.1911 < 0 \quad (\text{decaying symmetric mode}), \\
\mathbf{v}_{\mathrm{anti}} = \begin{bmatrix}1 \\ -1\end{bmatrix}:\quad & \lambda_1 = -1 + m \approx 0.1911 > 0 \quad (\text{growing antisymmetric mode}), \\
\det(J) &= 1 - m^2 \approx -0.419 < 0.
\end{aligned}
$$

By the trace–determinant classification, the symmetric steady state is an unstable **saddle**: equal perturbations to both proteins decay rapidly, whereas any slight imbalance between $x$ and $y$ grows exponentially at initial rate $0.1911$ (about $0.191$).

**Asymmetric steady state ($a = 3$, $(x^*, y^*) \approx (2.6180, 0.3820)$).** Computing the off-diagonal sensitivities gives

$$
\begin{aligned}
c_y &= \frac{2(3)(0.3820)}{(1 + 0.3820^2)^2} \approx 1.7454, \qquad c_x = \frac{2(3)(2.6180)}{(1 + 2.6180^2)^2} \approx 0.2546, \\
\lambda_{1,2} &= -1 \pm \sqrt{c_x c_y} = -1 \pm 0.6667 \implies \lambda_1 \approx -0.3333,\quad \lambda_2 \approx -1.6667.
\end{aligned}
$$

Both eigenvalues are strictly negative, so each asymmetric state is locally asymptotically stable; a small disturbance relaxes along the slow eigendirection with time constant

$$
\tau_{\mathrm{slow}} = \frac{1}{|\lambda_1|} = \frac{1}{0.3333} = 3.0\text{ protein lifetimes}.
$$

## Bistability and memory

The symmetric state transitions from a stable node to a saddle precisely when $m = 1$. Since $s(1 + s^2) = a$, substituting $1 + s^2 = a/s$ gives $m = \frac{2 s^3}{a} = \frac{2 s^2}{1 + s^2}$, which crosses $1$ at $s = 1$ and critical synthesis threshold $a_c = 1(1 + 1^2) = 2$ (a supercritical pitchfork bifurcation):

$$
\begin{cases}
0 < a < 2: & m < 1,\ \text{unique stable symmetric equilibrium (monostable)}, \\
a = 2: & s = 1,\ m = \dfrac{2 \times 2 \times 1}{(1 + 1)^2} = 1 \quad (\text{bifurcation threshold}), \\
a > 2: & m > 1,\ \text{saddle at } (s, s) \text{ plus two stable asymmetric states (bistable)}.
\end{cases}
$$

Below threshold—for instance at $a = 1.5$—we obtain $m \approx 0.8517 < 1$, so the symmetric state is stable and unique and the circuit has no memory. Above threshold ($a = 3$), three steady states coexist and the system is **bistable**. Integrating from $(1.3, 1.1)$ (with $x$ slightly above $y$) settles at $(2.618, 0.382)$, whereas starting from $(1.1, 1.3)$ settles at the mirror state $(0.382, 2.618)$. The diagonal $x = y$ forms the separatrix (stable manifold of the saddle): a tiny transient signal pushing the state across that boundary flips the switch, and the system remembers the choice after the signal vanishes.

## Common mistakes

- Stopping at the symmetric steady state because it is the easiest to find.
- Linearizing and then using the linear solution far from the steady state.
- Forgetting the sign of the off-diagonal terms: repression gives negative entries in the Jacobian.
- Calling any system with a positive eigenvalue "unstable" without noting that nearby stable states may still hold.
- Using the eigenvalue of the symmetric combination ($-1 - m$) to judge stability when the antisymmetric one is positive.
- Treating the threshold $a = 2$ as universal; it depends on the Hill exponent and the functional form of the repression.

## Worked example

**Problem.** Take $a = 4$ in the same toggle-switch model. Find the symmetric steady state, the coupling $m$ there, the unstable eigenvalue, and the stable asymmetric states.

**Step 1: symmetric state.** Solving $s^3 + s - 4 = 0$ yields $s \approx 1.3788$.

**Step 2: coupling and saddle instability.**

$$
m = \frac{2 \times 4 \times 1.3788}{(1 + 1.3788^2)^2} = \frac{2 \times 4 \times 1.3788}{(1 + 1.9011)^2} \approx 1.3106 > 1,
\qquad
\lambda_1 = -1 + m \approx 0.3106 > 0,
$$

confirming that $(s, s)$ is a saddle.

**Step 3: asymmetric states.** Solving $x^2 - 4x + 1 = 0$ (equivalently $x = \frac{4}{1 + y^2}$ and $y = \frac{4}{1 + x^2}$) gives

$$
\begin{aligned}
x &= 2 + \sqrt{3} \approx 3.7321, \qquad y = 2 - \sqrt{3} \approx 0.2679, \\
\lambda_{1,2} &= -1 \pm \sqrt{c_x c_y} = -1 \pm 0.5000 \implies \lambda_1 = -0.5000,\quad \lambda_2 = -1.5000,
\end{aligned}
$$

both strictly negative, confirming two locally asymptotically stable asymmetric states.

## Limits of this lesson

All values are dimensionless and synthetic. The model is a textbook caricature: real cell-fate circuits have more genes, delays, noise and signaling inputs, and a stable state of a deterministic model is not a prediction about any real cell. The lesson treats only steady states and their local stability.
