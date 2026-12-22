# Numerical integration and differential models

Numerical integration estimates an accumulated quantity from a rate or density, while an ordinary differential equation (ODE) describes how a state changes over time. Both replace a continuous model with finite calculations, so the step size $h$ and numerical method affect the result. A plausible or visually smooth output still needs checks against known values, limiting cases and model assumptions.

## Integrating sampled rates

For sampled values of a smooth rate function $f(t)$ on $[a,b]$ partitioned into $N$ equal panels of width $h = (b-a)/N$ at nodes $t_k = a + kh$, the composite trapezoidal rule joins neighboring samples with straight segments and sums their areas:

$$
T_N(f) = \frac{h}{2}\left[f(t_0) + 2\sum_{k=1}^{N-1} f(t_k) + f(t_N)\right], \qquad I(f) - T_N(f) = -\frac{b-a}{12}\,h^2 f''(\xi),
$$

for some $\xi \in (a,b)$ whenever $f \in C^2([a,b])$. Simpson's rule fits quadratic pieces across paired intervals (requiring even $N$) and achieves fourth-order accuracy on smooth curves:

$$
S_N(f) = \frac{h}{3}\left[f(t_0) + 4\sum_{\substack{k=1\\k\text{ odd}}}^{N-1} f(t_k) + 2\sum_{\substack{k=2\\k\text{ even}}}^{N-2} f(t_k) + f(t_N)\right], \qquad I(f) - S_N(f) = -\frac{b-a}{180}\,h^4 f^{(4)}(\eta),
$$

for some $\eta \in (a,b)$ whenever $f \in C^4([a,b])$. Neither method repairs sparse, noisy or biased measurements; refinement estimates numerical sensitivity only when the underlying data and model justify it.

For $f(t)=t^2$ on $[0,2]$, the one-panel trapezoid rule gives $T_1 = 2(0+4)/2=4$. Simpson's rule using $t=0,1,2$ ($h=1$) gives

$$
S_2 = \frac{2}{6}\,\bigl[f(0)+4f(1)+f(2)\bigr] = \frac{1}{3}\,(0 + 4 + 4) = \frac{8}{3}.
$$

The exact integral is $\int_0^2 t^2\,dt = \left[\frac{t^3}{3}\right]_0^2 = \frac{8}{3}$, because $f^{(4)}(t) \equiv 0$ so Simpson's rule integrates any polynomial of degree at most $3$ with zero truncation error. The difference $T_1 - I = 4 - \frac{8}{3} = \frac{4}{3}$ matches the one-panel trapezoid error formula $+\frac{(2-0)^3}{12}\,f''(\xi) = \frac{8}{12}(2) = \frac{4}{3}$ and makes the coarse trapezoid error visible. For a general function, compare refinements or a suitable error estimate and retain units: integrating a rate in $\text{mg/min}$ over minutes produces $\text{mg}$.

## Forward Euler for a changing state

For the initial-value problem $y'=g(t,y)$ with initial value $y(t_0)=y_0$, expanding $y(t_n+h)$ in a Taylor series gives $y(t_n+h) = y(t_n) + h\,y'(t_n) + \frac{h^2}{2}\,y''(\xi_n)$. Dropping the $O(h^2)$ remainder defines forward Euler:

$$
y_{n+1}=y_n+h\,g(t_n,y_n),
$$

where $h$ is the time step. This is a first-order approximation: each slope is sampled at the beginning of an interval, introducing local truncation error $O(h^2)$ per step and global error $O(h)$ across $N = T/h$ steps. Reducing $h$ often reduces discretization error for a smooth, well-posed problem, but also requires more steps and does not remove measurement noise or model error.

For the linear test equation $y'=-\lambda y$ with $\lambda>0$, the exact solution is $y(t)=y_0 e^{-\lambda t}$. Euler instead multiplies the state at each step by the stability (amplification) factor $R(-\lambda h) = 1-\lambda h$:

$$
y_n = (1 - \lambda h)^n y_0, \qquad |1 - \lambda h| < 1 \iff 0<\lambda h<2.
$$

More generally, for a complex eigenvalue $\mu \in \mathbb{C}$ in $y' = \mu y$, forward Euler is absolutely stable inside the unit disk $|1 + h\mu| \le 1$ centered at $-1$ in the complex $z = h\mu$ plane. Along the negative real axis ($\mu = -\lambda < 0$), $|1 - \lambda h| < 1$ requires $0<\lambda h<2$ for the discrete solution to decay without growing. If $1 < \lambda h < 2$, the factor $1-\lambda h$ is negative, so the numerical values alternate in sign even while their magnitude shrinks; positivity requires the stricter condition $0 < \lambda h \le 1$.

For $\lambda=4$ and $h=0.6$, the multiplier is $1-4(0.6)=-1.4$. Starting at $y_0=1$ gives $y_1=-1.4$ and $y_2=(-1.4)^2=1.96$: the computed magnitude grows although the true decay $e^{-4t}$ is positive and decreases. This is a numerical instability, not evidence that the modeled process physically reverses. At $h=0.4$, the multiplier is $1-4(0.4)=-0.6$ and the discrete magnitude shrinks ($|y_n| = 0.6^n \to 0$), though it alternates in sign. The stability condition depends on the model's time scale $\tau = 1/\lambda$; a step that works for a slow mode can fail for a faster one.

## Check the calculation and the model separately

Compare a solution at successively smaller steps, check units and initial conditions, and use an analytic solution or conservation relation when available. Solver tolerances control numerical work inside an algorithm; they do not certify that the equations describe the process or that observations are accurate. Stiff systems may require an appropriate implicit solver — such as backward Euler, whose amplification factor satisfies

$$
y_{n+1} = y_n - \lambda h\,y_{n+1} \implies y_{n+1} = \frac{1}{1 + \lambda h}\,y_n, \qquad \left|\frac{1}{1 + \lambda h}\right| < 1 \quad \forall\,\lambda h > 0,
$$

avoiding arbitrarily tiny explicit steps. The examples here are constructed, and later lessons develop quadrature error and stability checks in more depth.
