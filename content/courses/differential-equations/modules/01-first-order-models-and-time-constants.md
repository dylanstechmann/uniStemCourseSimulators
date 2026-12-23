# First-order models and time constants

A first-order model describes how one state changes from its current value. In the common linear relaxation model,

$$
\frac{dx}{dt} = -k\,(x - x^*),
$$

where $x^*$ is an equilibrium and $k$ is a rate constant. The instantaneous rate is proportional to the distance from equilibrium: a larger gap produces a larger initial rate of change. When $k > 0$, the state approaches the equilibrium monotonically without crossing it in this ideal continuous model.

## Solve by shifting to the equilibrium

Define the deviation $y(t) = x(t) - x^*$. When both $x^*$ and $k$ are constant, $\frac{dy}{dt} = \frac{dx}{dt} = -ky$. Separating variables where $y \neq 0$ and integrating from $t = 0$ (with $y(0) = x_0 - x^*$) yields

$$
\begin{aligned}
\frac{dy}{y} &= -k\,dt, \\
\int_{y(0)}^{y(t)} \frac{du}{u} &= -\int_0^t k\,ds \implies \ln\left|\frac{y(t)}{y(0)}\right| = -kt, \\
y(t) &= y(0)\,e^{-kt} \implies x(t) = x^* + (x_0 - x^*)\,e^{-kt}.
\end{aligned}
$$

The initial condition $x(0) = x_0$ selects one unique trajectory from the one-parameter family of solutions. Without it, the differential equation specifies a slope field but not a unique prediction. If the initial state equals the equilibrium ($x_0 = x^*$), the deviation vanishes identically and the constant solution $x(t) \equiv x^*$ holds for all $t$; checking constant solutions separately matters because dividing by $y$ excludes $y = 0$. For $k > 0$, deviations above and below equilibrium both shrink exponentially toward zero; $k = 0$ gives no relaxation ($x(t) = x_0$); and $k < 0$ makes small deviations grow rather than decay, rendering $x^*$ unstable.

## Linear integrating factors and separable structure

The same constant-equilibrium equation can be written in standard first-order linear form, $x' + k x = k x^*$. More generally, for any variable-coefficient first-order linear ODE

$$
\frac{dx}{dt} + p(t)\,x = q(t),
$$

introducing the integrating factor $\mu(t) = \exp\!\left(\int p(t)\,dt\right)$ satisfies $\mu'(t) = p(t)\,\mu(t)$, turning the left-hand side into an exact product derivative:

$$
\begin{aligned}
\frac{d}{dt}\bigl[\mu(t)\,x(t)\bigr] &= \mu(t)\,x'(t) + \mu'(t)\,x(t) = \mu(t)\,q(t), \\
x(t) &= \frac{1}{\mu(t)}\left[\mu(t_0)\,x(t_0) + \int_{t_0}^{t} \mu(s)\,q(s)\,ds\right].
\end{aligned}
$$

For constant coefficients $p(t) = k$ and $q(t) = u$, the integrating factor is $\mu(t) = e^{kt}$ and the integral reproduces the relaxation formula around the equilibrium $x^* = u/k$:

$$
\begin{aligned}
\frac{d}{dt}\bigl(e^{kt} x\bigr) &= u\,e^{kt} \implies e^{kt}x(t) - x_0 = \frac{u}{k}\bigl(e^{kt} - 1\bigr), \\
x(t) &= \frac{u}{k} + \left(x_0 - \frac{u}{k}\right)e^{-kt}, \qquad x^* = \frac{u}{k} \quad (k > 0).
\end{aligned}
$$

For a general separable equation $\frac{dx}{dt} = f(x)\,g(t)$, separate state and time terms as $\frac{dx}{f(x)} = g(t)\,dt$ wherever $f(x) \neq 0$, integrate both sides, and test every root of $f(x) = 0$ separately so constant equilibrium solutions are not lost. Certain nonlinear equations also reduce directly to the linear integrating-factor form: for example, a Bernoulli equation $x' + p(t)\,x = q(t)\,x^n$ ($n \neq 0, 1$) transforms via $w = x^{1-n}$ into the linear equation

$$
\frac{dw}{dt} + (1 - n)\,p(t)\,w = (1 - n)\,q(t),
$$

which then solves by the same integrating-factor machinery.

## Interpret the time constant

Writing the exponential factor as $e^{-t/\tau}$ defines the characteristic time, or **time constant**,

$$
\tau = \frac{1}{k}, \qquad x(t) = x^* + (x_0 - x^*)\,e^{-t/\tau}.
$$

Because the exponent $kt = t/\tau$ must be dimensionless, $k$ carries units of inverse time (such as $\mathrm{s}^{-1}$ or $\mathrm{min}^{-1}$) and $\tau$ carries units of time. Evaluating the fractional completion of a step change, $1 - e^{-t/\tau}$, at integer multiples of $\tau$ gives the standard relaxation milestones:

$$
\begin{aligned}
t = \tau:\quad & e^{-1} \approx 0.3679 \text{ remaining } \quad (63.2\% \text{ complete}), \\
t = 2\tau:\quad & e^{-2} \approx 0.1353 \text{ remaining } \quad (86.5\% \text{ complete}), \\
t = 3\tau:\quad & e^{-3} \approx 0.0498 \text{ remaining } \quad (95.0\% \text{ complete}), \\
t = 5\tau:\quad & e^{-5} \approx 0.0067 \text{ remaining } \quad (99.3\% \text{ complete}).
\end{aligned}
$$

The state approaches equilibrium only asymptotically in the continuous model, so one time constant $\tau$ is not “the time to equilibrium.”

**Worked example.** Consider two synthetic first-order relaxation processes:

1. For $\dot{x} = -0.25x$ with $x(0) = 8$, the equilibrium is $x^* = 0$ and $k = 0.25\text{ time-unit}^{-1}$, hence $\tau = \frac{1}{0.25} = 4\text{ time units}$. At $t = 4$,

$$
x(4) = 8\,e^{-0.25 \times 4} = 8\,e^{-1} \approx 2.943 \approx 2.94,
$$

leaving $36.8\%$ of its initial distance to equilibrium.

2. If instead $\dot{x} = -0.5(x - 4)$ with time in seconds and $x(0) = 10$, the equilibrium is $x^* = 4$ and $\tau = \frac{1}{0.5} = 2\,\mathrm{s}$. At $t = 2\,\mathrm{s}$ (one time constant),

$$
x(2) = 4 + (10 - 4)\,e^{-0.5 \times 2} = 4 + 6\,e^{-1} \approx 6.207 \approx 6.21.
$$

The second state has completed about $63.2\%$ of its change from $10$ toward $4$.

For a constant external input, $\dot{x} = -kx + u$ has equilibrium $x^* = u/k$ when $k > 0$; shifting by that equilibrium gives the same exponential approach. This pattern appears in idealized sensor response, charging, washout, relaxation, and some population models. In each case, the state, equilibrium, and rate constant must be defined for the process being modeled.

## Check the model before interpreting its fit

The single time constant assumes a constant rate coefficient and a fixed equilibrium. It predicts a monotone exponential approach with no delay or overshoot. If the data show multiple phases, adaptation, changing input, or a non-exponential tail, one first-order model may be too simple. A fitted $k$ summarizes the chosen interval and conditions; it is not automatically a permanent property of the sensor, cell, or system.

Keep time units consistent: if $k$ is in $\mathrm{s}^{-1}$, substitute time in seconds. A negative sign in the model makes deviations decay when $k > 0$; changing it to a positive sign reverses the stability. When estimating parameters from measurements, report the equilibrium, initial condition, time unit, fitted interval, and uncertainty so a reader can see what the rate describes.

## Common mistakes

- Treating $1/k$ as a time to reach exact equilibrium rather than a characteristic time.
- Forgetting that the initial condition selects the particular solution.
- Omitting the equilibrium offset and applying $x = x_0 e^{-kt}$ to a nonzero-equilibrium process.
- Mixing hours and seconds in $kt$, or giving $k$ units of time instead of inverse time.
- Assuming a single exponential remains valid when the equilibrium or rate changes during the observation.
