# Phase portraits of linear systems: eigenvalues, eigenvectors and the shape of the flow

Two coupled state variables (two compartments, two cell types, a concentration and its rate of change) are described by $\mathbf{x}' = A\mathbf{x}$ with a constant $2 \times 2$ matrix $A$. Plotting $y$ against $x$ for many initial conditions produces the **phase portrait**, which reveals the geometry of all trajectories: straight toward the equilibrium, spiraling around it, departing from it, or curving past it. The qualitative type is determined by two matrix invariants of $A$—its trace $T$ and determinant $D$—while exact trajectories follow from its eigenvalues and eigenvectors. This lesson reads those invariants, classifies the equilibrium, and constructs exact solutions from given initial data. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Classify the equilibrium of $\mathbf{x}' = A\mathbf{x}$ from the trace and determinant of $A$.
2. Compute eigenvalues, eigenvectors and the constants of the solution for a given initial condition.
3. Interpret the behavior of a node, a spiral and a saddle, including the period and decay of a spiral.

## Eigenvalues, eigenvectors and the solution

If $A\mathbf{v} = \lambda\mathbf{v}$ with $\mathbf{v} \neq \mathbf{0}$, then $\mathbf{x}(t) = \mathbf{v}e^{\lambda t}$ satisfies $\mathbf{x}' = \lambda\mathbf{v}e^{\lambda t} = A\mathbf{x}$: the trajectory remains along the straight line spanned by $\mathbf{v}$ and scales exponentially in time. For two linearly independent eigenvectors $\mathbf{v}_1, \mathbf{v}_2$ with distinct real eigenvalues $\lambda_1, \lambda_2$, the general solution is

$$
\mathbf{x}(t) = c_1 \mathbf{v}_1 e^{\lambda_1 t} + c_2 \mathbf{v}_2 e^{\lambda_2 t},
\qquad
\mathbf{x}(0) = c_1 \mathbf{v}_1 + c_2 \mathbf{v}_2.
$$

For a $2 \times 2$ matrix $A = \begin{bmatrix}a & b \\ c & d\end{bmatrix}$, expanding $\det(A - \lambda I) = 0$ yields the characteristic equation in terms of the trace $T = a + d = \lambda_1 + \lambda_2$ and determinant $D = ad - bc = \lambda_1\lambda_2$:

$$
\lambda^2 - T\lambda + D = 0
\implies
\lambda_{1,2} = \frac{T \pm \sqrt{T^2 - 4D}}{2}.
$$

When $T^2 - 4D < 0$, the eigenvalues form a complex conjugate pair $\lambda = \alpha \pm j\beta$ (with $j = \sqrt{-1}$, $\alpha = T/2$, and $\beta = \frac{1}{2}\sqrt{4D - T^2} > 0$), giving real oscillatory solutions of angular frequency $\beta$ modulated by the exponential envelope $e^{\alpha t}$:

$$
\mathbf{x}(t) = e^{\alpha t}\bigl(\mathbf{p}\cos(\beta t) + \mathbf{q}\sin(\beta t)\bigr).
$$

## Classification by trace and determinant

The discriminant $\Delta = T^2 - 4D$ and the signs of $T$ and $D$ partition the $(T, D)$-plane into distinct portrait classes:

$$
\begin{cases}
D < 0 & \implies \lambda_1 > 0 > \lambda_2 \quad (\text{saddle, always unstable}), \\
D > 0,\ T^2 - 4D > 0 & \implies \text{distinct real eigenvalues of same sign } (\text{node: stable if } T < 0,\ \text{unstable if } T > 0), \\
D > 0,\ T^2 - 4D < 0 & \implies \text{complex eigenvalues } (\text{spiral if } T \neq 0,\ \text{center if } T = 0), \\
D = 0 & \implies \text{at least one zero eigenvalue (degenerate line or plane of equilibria)}.
\end{cases}
$$

- **$D < 0$:** real eigenvalues of opposite sign produce a **saddle**, which is always unstable.
- **$D > 0$ and $T^2 - 4D > 0$:** distinct real eigenvalues of the same sign produce a **node**—stable if $T < 0$ and unstable if $T > 0$. Equality ($T^2 = 4D$) yields a repeated eigenvalue requiring a separate check of eigenvector multiplicity.
- **$D > 0$ and $T^2 - 4D < 0$:** complex eigenvalues produce a **spiral**—stable if $T < 0$, unstable if $T > 0$, and closed elliptical orbits (a **center**) if $T = 0$.
- **$D = 0$:** at least one eigenvalue is zero; the equilibria form the null space of $A$ (a line when $\operatorname{rank}(A) = 1$, or the entire plane when $A = 0$), outside the distinct-eigenvalue classification above.

## A stable node

**Synthetic example:** Consider

$$
A = \begin{bmatrix}-2 & 1 \\ 1 & -2\end{bmatrix},
\qquad
T = -4,
\qquad
D = (-2)(-2) - (1)(1) = 3,
\qquad
T^2 - 4D = 16 - 12 = 4 > 0.
$$

The characteristic polynomial is $\lambda^2 + 4\lambda + 3 = (\lambda + 1)(\lambda + 3) = 0$, giving distinct negative eigenvalues $\lambda_1 = -1$ and $\lambda_2 = -3$. Solving $(A - \lambda I)\mathbf{v} = \mathbf{0}$ gives eigenvectors $\mathbf{v}_1 = \begin{bmatrix}1 \\ 1\end{bmatrix}$ and $\mathbf{v}_2 = \begin{bmatrix}1 \\ -1\end{bmatrix}$. Imposing the initial condition $\mathbf{x}(0) = \begin{bmatrix}3 \\ 1\end{bmatrix} = c_1\begin{bmatrix}1 \\ 1\end{bmatrix} + c_2\begin{bmatrix}1 \\ -1\end{bmatrix}$ yields $c_1 + c_2 = 3$ and $c_1 - c_2 = 1$, so $c_1 = 2$ and $c_2 = 1$:

$$
\begin{aligned}
\mathbf{x}(t) &= 2\begin{bmatrix}1 \\ 1\end{bmatrix}e^{-t} + 1\begin{bmatrix}1 \\ -1\end{bmatrix}e^{-3t}, \\
\mathbf{x}(1) &= \begin{bmatrix}2e^{-1} + e^{-3} \\ 2e^{-1} - e^{-3}\end{bmatrix} \approx \begin{bmatrix}0.7855 \\ 0.6860\end{bmatrix}.
\end{aligned}
$$

Because the fast component $e^{-3t}$ decays much more rapidly than $e^{-t}$, trajectories bend onto the slow eigendirection $(1, 1)$ and approach the origin tangent to it.

## A stable spiral

**Synthetic example:** Consider

$$
A = \begin{bmatrix}-0.5 & 2 \\ -2 & -0.5\end{bmatrix},
\qquad
T = -1,
\qquad
D = 0.25 + 4 = 4.25,
\qquad
T^2 - 4D = -16 < 0.
$$

The eigenvalues are $\lambda = -0.5 \pm 2j$, describing oscillation at angular frequency $\beta = 2\,\mathrm{rad}$ per unit time inside the decaying envelope $e^{-0.5t}$. The rotation period and amplitude shrink factor per full turn are

$$
T_{\mathrm{rot}} = \frac{2\pi}{\beta} = \frac{2\pi}{2} = \pi \approx 3.1416,
\qquad
\frac{r(t + T_{\mathrm{rot}})}{r(t)} = e^{-0.5 \times 3.1416} = e^{-\pi/2} \approx 0.2079.
$$

Each complete revolution shrinks the distance from the origin to $20.79\%$ of its prior value, so trajectories spiral tightly inward and sit close to the origin after two or three turns.

## A saddle

**Synthetic example:** Consider

$$
A = \begin{bmatrix}1 & 2 \\ 2 & 1\end{bmatrix},
\qquad
T = 2,
\qquad
D = 1 - 4 = -3 < 0.
$$

Solving $\lambda^2 - 2\lambda - 3 = (\lambda - 3)(\lambda + 1) = 0$ gives eigenvalues $\lambda_1 = 3$ and $\lambda_2 = -1$, with eigenvectors $\mathbf{v}_1 = \begin{bmatrix}1 \\ 1\end{bmatrix}$ (unstable) and $\mathbf{v}_2 = \begin{bmatrix}1 \\ -1\end{bmatrix}$ (stable). Starting strictly on the line spanned by $(1, -1)$ gives $\mathbf{x}(t) = (1, -1)^T e^{-t}$, which decays to the origin along this **stable direction**. Any initial state with even a tiny component along $(1, 1)$ eventually diverges along the unstable direction. For $\mathbf{x}(0) = \begin{bmatrix}1.1 \\ -1\end{bmatrix} = 0.05\begin{bmatrix}1 \\ 1\end{bmatrix} + 1.05\begin{bmatrix}1 \\ -1\end{bmatrix}$,

$$
\begin{aligned}
\mathbf{x}(t) &= 0.05\begin{bmatrix}1 \\ 1\end{bmatrix}e^{3t} + 1.05\begin{bmatrix}1 \\ -1\end{bmatrix}e^{-t}, \\
\mathbf{x}(2) &= \begin{bmatrix}0.05 e^6 + 1.05 e^{-2} \\ 0.05 e^6 - 1.05 e^{-2}\end{bmatrix} \approx \begin{bmatrix}20.3 \\ 20.0\end{bmatrix}.
\end{aligned}
$$

Although the unstable component begins at only $0.05$, by $t = 2$ the state has been thrown far from the origin to $(20.3, 20.0)$. Saddles are therefore acutely sensitive: a tiny error in initial conditions or parameters determines which side of the stable manifold a trajectory follows.

## Common mistakes

- Judging stability from the trace alone; the determinant must also be positive in two dimensions.
- Normalizing eigenvectors differently in the vector and in the constants, so that $c_1$ and $c_2$ no longer match.
- Using the eigenvalues of $A$ for a system written as $\mathbf{x}' = A\mathbf{x} + \mathbf{b}$ without first shifting to the equilibrium.
- Reading the period of a spiral from the real part of the eigenvalue instead of the imaginary part.
- Treating the shape of the portrait as unchanged when the units of one variable are rescaled; the straight-line directions change although the eigenvalues do not.
- Expecting a trajectory to approach the origin along the fast direction; it approaches along the slow one.

## Worked example

**Problem.** Let $A = \begin{bmatrix}-3 & 2 \\ 1 & -2\end{bmatrix}$ and $\mathbf{x}(0) = \begin{bmatrix}1 \\ 2\end{bmatrix}$. Classify the equilibrium and find $\mathbf{x}(0.5)$.

**Step 1: trace and determinant.**

$$
T = -3 + (-2) = -5,
\qquad
D = (-3)(-2) - (2)(1) = 4,
\qquad
\lambda^2 + 5\lambda + 4 = (\lambda + 1)(\lambda + 4) = 0,
$$

so $\lambda_1 = -1$ and $\lambda_2 = -4$: a stable node ($D > 0$, $T < 0$, $T^2 - 4D = 9 > 0$).

**Step 2: eigenvectors.** Solving $(A - \lambda I)\mathbf{v} = \mathbf{0}$ for each eigenvalue:

$$
\begin{aligned}
\lambda_1 = -1:\quad (A + I)\mathbf{v}_1 &= \begin{bmatrix}-2 & 2 \\ 1 & -1\end{bmatrix}\mathbf{v}_1 = \mathbf{0} \implies \mathbf{v}_1 = \begin{bmatrix}1 \\ 1\end{bmatrix}, \\
\lambda_2 = -4:\quad (A + 4I)\mathbf{v}_2 &= \begin{bmatrix}1 & 2 \\ 1 & 2\end{bmatrix}\mathbf{v}_2 = \mathbf{0} \implies \mathbf{v}_2 = \begin{bmatrix}2 \\ -1\end{bmatrix}.
\end{aligned}
$$

**Step 3: constants.** Matching $\mathbf{x}(0) = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$ gives $c_1 + 2c_2 = 1$ and $c_1 - c_2 = 2$, so $c_1 = \frac{5}{3}$ and $c_2 = -\frac{1}{3}$.

**Step 4: the state.**

$$
\begin{aligned}
\mathbf{x}(t) &= \frac{5}{3}\begin{bmatrix}1 \\ 1\end{bmatrix}e^{-t} - \frac{1}{3}\begin{bmatrix}2 \\ -1\end{bmatrix}e^{-4t}, \\
\mathbf{x}(0.5) &= \begin{bmatrix}\frac{5}{3}e^{-0.5} - \frac{2}{3}e^{-2} \\[4pt] \frac{5}{3}e^{-0.5} + \frac{1}{3}e^{-2}\end{bmatrix} \approx \begin{bmatrix}0.9207 \\ 1.0560\end{bmatrix}.
\end{aligned}
$$

## Limits of this lesson

All numbers are synthetic. The lesson treats two-variable linear systems with constant coefficients and distinct eigenvalues; repeated eigenvalues, three or more variables and nonlinear terms need further tools, and a linear portrait describes a nonlinear system only near an equilibrium.
