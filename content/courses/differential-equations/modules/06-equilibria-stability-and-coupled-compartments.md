# Equilibria and stability: harvesting a logistic population and two coupled compartments

Many questions about living systems are questions about equilibria: will a population settle, at what level, and does it recover after a disturbance? A culture that is continuously harvested, a tissue whose cells are replaced, and a molecule exchanging between blood and tissue can all be analyzed by finding equilibria and linearizing around them. This lesson carries out that analysis for a harvested logistic population (one nonlinear state variable) and for two coupled compartments (a linear matrix system analyzed through its eigenvalues).

## Learning objectives

By the end of this lesson, you should be able to:

1. Find the equilibria of a one-variable nonlinear ODE and classify their stability from the sign of the derivative.
2. Interpret the linearized slope at a stable equilibrium as a recovery time constant and find the harvest rate that maximizes sustained yield.
3. Write two coupled compartments as a matrix system and use its eigenvalues to determine stability and the slow and fast time scales.

## A harvested population

A culture grows logistically with intrinsic growth rate $r$ and carrying capacity $K$, while a constant fraction $h$ of cells is removed per unit time by continuous withdrawal:

$$
\frac{dN}{dt} = f(N) = r N\left(1 - \frac{N}{K}\right) - h N = N\left[(r - h) - \frac{r}{K}N\right].
$$

**Equilibria** occur where $f(N) = 0$. Factoring the right-hand side yields the washout equilibrium $N = 0$ and the positive harvested equilibrium

$$
N^* = K\left(1 - \frac{h}{r}\right), \qquad \text{strictly positive iff } h < r.
$$

With synthetic values $r = 0.03\,\mathrm{h}^{-1}$, $K = 10^6\text{ cells}$, and $h = 0.01\,\mathrm{h}^{-1}$, the harvested equilibrium and steady harvest yield are

$$
\begin{aligned}
N^* &= 10^6\left(1 - \frac{0.01}{0.03}\right) = \frac{2}{3} \times 10^6 \approx 6.667 \times 10^5\text{ cells}, \\
Y &= h N^* = 0.01 \times 6.667 \times 10^5 \approx 6667\text{ cells/h}.
\end{aligned}
$$

## Stability by linearization

Near an equilibrium $N_e$ (where $f(N_e) = 0$), write $N(t) = N_e + x(t)$ with $|x|$ small. Expanding $f(N_e + x)$ to first order gives

$$
\frac{dx}{dt} = f(N_e + x) = f'(N_e)\,x + O(x^2) \implies x(t) \approx x(0)\,e^{f'(N_e)\,t}.
$$

Small deviations grow if $f'(N_e) > 0$ (unstable) and decay if $f'(N_e) < 0$ (locally asymptotically stable). Differentiating $f(N)$ gives $f'(N) = r - \frac{2rN}{K} - h$, so evaluating at the two equilibria yields

$$
\begin{aligned}
f'(0) &= r - h = 0.03 - 0.01 = 0.02\,\mathrm{h}^{-1} > 0 && (\text{unstable: small inocula grow}), \\
f'(N^*) &= r - 2r\left(1 - \frac{h}{r}\right) - h = -(r - h) = -0.02\,\mathrm{h}^{-1} < 0 && (\text{locally stable}).
\end{aligned}
$$

At the stable harvested equilibrium $N^*$, small disturbances relax exponentially with recovery time constant

$$
\tau_{\mathrm{rec}} = \frac{1}{|f'(N^*)|} = \frac{1}{r - h} = \frac{1}{0.02} = 50\,\mathrm{h}.
$$

If harvesting exceeds the intrinsic growth rate ($h > r$), the positive equilibrium $N^*$ leaves the nonnegative domain ($N^* < 0$) and the remaining equilibrium $N = 0$ flips to $f'(0) = r - h < 0$, becoming stable: the population washes out (a transcritical bifurcation at $h = r$). Notice also that as $h \to r^-$, $\tau_{\mathrm{rec}} = \frac{1}{r - h} \to \infty$—critical slowing down warns that the system is close to collapse.

**Maximum sustained yield.** At the positive equilibrium, the steady harvest rate as a function of $h$ is a concave parabola:

$$
\begin{aligned}
Y(h) &= h N^*(h) = h K\left(1 - \frac{h}{r}\right), \\
\frac{dY}{dh} &= K\left(1 - \frac{2h}{r}\right) = 0 \implies h_{\mathrm{MSY}} = \frac{r}{2} = 0.015\,\mathrm{h}^{-1}, \\
N^*(h_{\mathrm{MSY}}) &= \frac{K}{2}, \qquad Y_{\mathrm{MSY}} = \frac{r K}{4} = \frac{0.03 \times 10^6}{4} = 7500\text{ cells/h}.
\end{aligned}
$$

Because $\frac{d^2 Y}{dh^2} = -\frac{2K}{r} < 0$, this stationary point is a strict maximum, achieved by holding the culture at $K/2$—the point of steepest logistic growth.

## Two coupled compartments

A tracer exchanges reversibly between a blood compartment (amount $x$) and a tissue compartment (amount $y$) and is eliminated irreversibly from blood:

$$
\begin{aligned}
\frac{dx}{dt} &= -(k_{12} + k_{10})\,x + k_{21}\,y, \\
\frac{dy}{dt} &= k_{12}\,x - k_{21}\,y.
\end{aligned}
$$

In matrix form, writing the state vector $\mathbf{u} = \begin{bmatrix}x \\ y\end{bmatrix}$ gives $\frac{d\mathbf{u}}{dt} = A\mathbf{u}$ with

$$
\frac{d}{dt}\begin{bmatrix}x \\ y\end{bmatrix} = A\begin{bmatrix}x \\ y\end{bmatrix},
\qquad
A = \begin{bmatrix}-(k_{12} + k_{10}) & k_{21} \\ k_{12} & -k_{21}\end{bmatrix}.
$$

**Synthetic rate constants:** $k_{12} = 0.3\,\mathrm{h}^{-1}$, $k_{21} = 0.1\,\mathrm{h}^{-1}$, and $k_{10} = 0.2\,\mathrm{h}^{-1}$. Substituting into $A$ gives

$$
A = \begin{bmatrix}-0.5 & 0.1 \\ 0.3 & -0.1\end{bmatrix},
\qquad
\operatorname{tr}(A) = -0.5 + (-0.1) = -0.6\,\mathrm{h}^{-1},
\qquad
\det(A) = (-0.5)(-0.1) - (0.1)(0.3) = 0.02\,\mathrm{h}^{-2}.
$$

The eigenvalues solve the characteristic equation $\lambda^2 - \operatorname{tr}(A)\,\lambda + \det(A) = 0$:

$$
\begin{aligned}
\lambda^2 + 0.6\lambda + 0.02 &= 0, \\
\lambda_{1,2} &= \frac{-0.6 \pm \sqrt{0.36 - 0.08}}{2} = \frac{-0.6 \pm \sqrt{0.28}}{2}, \\
\lambda_1 &\approx -0.0354\,\mathrm{h}^{-1}, \qquad \lambda_2 \approx -0.5646\,\mathrm{h}^{-1}.
\end{aligned}
$$

Both eigenvalues are strictly negative, so the unique equilibrium $(0, 0)$ (zero tracer) is asymptotically stable. The general solution is a bi-exponential linear combination of the two modes:

$$
\begin{bmatrix}x(t) \\ y(t)\end{bmatrix} = c_1 \mathbf{v}_1 e^{\lambda_1 t} + c_2 \mathbf{v}_2 e^{\lambda_2 t},
\qquad
\tau_{\mathrm{fast}} = \frac{1}{|\lambda_2|} \approx 1.77\,\mathrm{h},
\qquad
\tau_{\mathrm{slow}} = \frac{1}{|\lambda_1|} \approx 28.2\,\mathrm{h}.
$$

The **fast** phase ($\tau_{\mathrm{fast}} = 1.77\,\mathrm{h}$) is dominated by rapid distribution from blood into tissue, while the **slow** phase ($\tau_{\mathrm{slow}} = 28.2\,\mathrm{h}$) is dominated by gradual return from tissue and terminal elimination. On a semi-log plot ($\ln x$ versus $t$), blood tracer exhibits two distinct linear regimes, and the terminal slope directly estimates the slow eigenvalue $\lambda_1$. For any $2 \times 2$ real matrix $A$, the conditions $\operatorname{tr}(A) < 0$ and $\det(A) > 0$ together are necessary and sufficient for both eigenvalues to have strictly negative real parts.

## Common mistakes

- Classifying an equilibrium as stable because the population is there now; stability is about whether small deviations shrink.
- Using a negative trace alone as proof of stability in two dimensions; the determinant must also be positive.
- Forgetting that linearization is local: a population far from $N^*$ can follow a different path.
- Reading the yield-maximizing harvest as the safest one; near $h = r$, recovery is slow and noise can push the population to washout.

## Worked example

**Problem.** In the harvested culture ($r = 0.03\,\mathrm{h}^{-1}$, $K = 10^6\text{ cells}$), the operator raises $h$ from $0.01$ to $0.025\,\mathrm{h}^{-1}$. What are the new equilibrium, yield and recovery time constant?

**Step 1.** Compute the new positive equilibrium:

$$
N^* = K\left(1 - \frac{h}{r}\right) = 10^6\left(1 - \frac{0.025}{0.03}\right) = \frac{1}{6} \times 10^6 \approx 1.667 \times 10^5\text{ cells}.
$$

**Step 2.** Compute the steady yield:

$$
Y = h N^* = 0.025 \times 1.667 \times 10^5 \approx 4167\text{ cells/h},
$$

which is lower than the $6667\text{ cells/h}$ yield at $h = 0.01\,\mathrm{h}^{-1}$ because $h = 0.025\,\mathrm{h}^{-1}$ overshoots the optimum $r/2 = 0.015\,\mathrm{h}^{-1}$.

**Step 3.** Compute the recovery time constant:

$$
\tau_{\mathrm{rec}} = \frac{1}{r - h} = \frac{1}{0.03 - 0.025} = 200\,\mathrm{h},
$$

four times slower than the $50\,\mathrm{h}$ recovery time at $h = 0.01\,\mathrm{h}^{-1}$. Harvesting harder past the optimum produces both a smaller yield and a much more fragile population.

## Limits of this lesson

Parameters are synthetic. Linearization describes behavior only near an equilibrium; large disturbances, delays and noise can produce behavior that it misses.
