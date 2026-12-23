# A well-mixed perfused chamber: first-order linear ODEs, steady state, time constants and a numerical check

Perfusion bioreactors, organ-on-chip devices and even the blood in an organ can be idealized as a well-mixed volume with flow in and out and a reaction inside. The resulting differential equation is first-order and linear, and it is one of the most useful in engineering biology. This lesson solves it, extracts the steady state and the time constant, and then solves it numerically with Euler's method to show how a step size can produce nonsense and how to check for it.

## Learning objectives

By the end of this lesson, you should be able to:

1. Derive a first-order linear ODE for a well-mixed chamber from a mass balance and classify it.
2. Compute the steady state, the time constant and the time to reach 90% of steady state.
3. Apply Euler's method, compare a step with the exact solution, and use the stability limit to check a numerical result against physical constraints.

## The mass balance

A chamber of constant volume $V$ is perfused at volumetric flow rate $Q$ with medium at constant inlet concentration $C_{\mathrm{in}}$. Because the chamber is well mixed, the outlet concentration equals the chamber concentration $C(t)$. Cells inside consume the solute at a first-order rate proportional to $C$, with rate constant $k$. Conservation of solute amount $V C(t)$ gives

$$
\begin{aligned}
V\frac{dC}{dt} &= Q C_{\mathrm{in}} - Q C - k V C, \\
\frac{dC}{dt} &= D\,(C_{\mathrm{in}} - C) - k C, \qquad D = \frac{Q}{V},
\end{aligned}
$$

where $D = Q/V$ is the dilution rate (units of inverse time). Rearranging into standard first-order linear form yields

$$
\frac{dC}{dt} + (D + k)\,C = D C_{\mathrm{in}},
$$

a first-order, linear, constant-coefficient ODE that can be solved either by separation of variables or by an integrating factor.

**Synthetic parameters:** $V = 10\,\mathrm{mL}$, $Q = 0.5\,\mathrm{mL/min}$ (so $D = 0.05\,\mathrm{min}^{-1}$), $C_{\mathrm{in}} = 10\,\mathrm{mM}$, $k = 0.02\,\mathrm{min}^{-1}$, and initial condition $C(0) = 0$.

## Solution, steady state and time constant

Set the combined clearance rate constant $\lambda = D + k = 0.05 + 0.02 = 0.07\,\mathrm{min}^{-1}$. Multiplying $\frac{dC}{dt} + \lambda C = D C_{\mathrm{in}}$ by the integrating factor $\mu(t) = e^{\lambda t}$ and integrating from $0$ to $t$ with $C(0) = 0$ yields

$$
\begin{aligned}
\frac{d}{dt}\!\left(e^{\lambda t} C(t)\right) &= D C_{\mathrm{in}}\,e^{\lambda t}, \\
e^{\lambda t} C(t) - C(0) &= \frac{D C_{\mathrm{in}}}{\lambda}\bigl(e^{\lambda t} - 1\bigr), \\
C(t) &= C_{\mathrm{ss}}\bigl(1 - e^{-\lambda t}\bigr), \qquad C_{\mathrm{ss}} = \frac{D C_{\mathrm{in}}}{D + k}.
\end{aligned}
$$

Evaluating the steady-state concentration, the **time constant** $\tau$, and the time $t_{90}$ to reach $90\%$ of steady state (where $1 - e^{-\lambda t_{90}} = 0.9 \implies e^{-\lambda t_{90}} = 0.1$) gives

$$
\begin{aligned}
C_{\mathrm{ss}} &= \frac{0.05 \times 10}{0.07} \approx 7.14\,\mathrm{mM}, \\
\tau &= \frac{1}{\lambda} = \frac{1}{0.07} \approx 14.3\,\mathrm{min}, \\
t_{90} &= \tau\ln 10 = \frac{\ln 10}{0.07} \approx 32.9\,\mathrm{min}.
\end{aligned}
$$

Here $C_{\mathrm{ss}} = 7.14\,\mathrm{mM}$ is strictly below the inlet concentration $10\,\mathrm{mM}$ because cellular consumption removes part of the supply. After one time constant $\tau = 14.3\,\mathrm{min}$, the chamber has covered $1 - e^{-1} \approx 63\%$ of the way to steady state, and after $t_{90} = 32.9\,\mathrm{min}$ it reaches $90\%$. Notice that the time constant depends on both dilution and consumption ($\lambda = D + k$), not on flow alone.

The steady state $C_{\mathrm{ss}}$ is asymptotically stable: writing the deviation $e(t) = C(t) - C_{\mathrm{ss}}$ gives $\frac{de}{dt} = -\lambda e$, so $\frac{dC}{dt} < 0$ whenever $C > C_{\mathrm{ss}}$ and $\frac{dC}{dt} > 0$ whenever $C < C_{\mathrm{ss}}$. Any disturbance decays exponentially with the same time constant $\tau = 1/\lambda$.

## Euler's method and its failure

Forward Euler advances the chamber concentration using the slope at the start of each step:

$$
C_{n+1} = C_n + h\,f(C_n), \qquad f(C) = D C_{\mathrm{in}} - \lambda C.
$$

Starting from $C_0 = 0$ with a step size of $h = 10\,\mathrm{min}$, the first Euler step overshoots the exact concentration because it projects the initial (steepest) slope across the full ten-minute window:

$$
\begin{aligned}
C_1 &= 0 + 10 \times (0.05 \times 10 - 0.07 \times 0) = 5.00\,\mathrm{mM}, \\
C_{\mathrm{exact}}(10) &= 7.1429\,\bigl(1 - e^{-0.07 \times 10}\bigr) \approx 3.60\,\mathrm{mM}.
\end{aligned}
$$

Subtracting the steady-state identity $C_{\mathrm{ss}} = C_{\mathrm{ss}} + h(D C_{\mathrm{in}} - \lambda C_{\mathrm{ss}})$ from the Euler update reveals how the deviation $e_n = C_n - C_{\mathrm{ss}}$ evolves at every step:

$$
e_{n+1} = (1 - \lambda h)\,e_n \implies e_n = (1 - \lambda h)^n\,e_0.
$$

If $|1 - \lambda h| > 1$, deviations grow without bound and the numerical solution oscillates with increasing amplitude even though the true trajectory is smooth and monotone. The stability limit is therefore

$$
|1 - \lambda h| < 1 \iff h < \frac{2}{\lambda} = \frac{2}{0.07} \approx 28.6\,\mathrm{min},
$$

while monotone nonoscillatory convergence requires $1 - \lambda h \ge 0$, or $h \le \frac{1}{\lambda} \approx 14.3\,\mathrm{min}$. Between $1/\lambda$ and $2/\lambda$, the numerical solution oscillates around $C_{\mathrm{ss}}$ while still converging. A numerical result that oscillates, drops below zero, or exceeds the inlet concentration $C_{\mathrm{in}}$ violates physical bounds of this system—a clear signal to distrust the step size before blaming the model.

## Checks to make on any numerical solution

- **Bounds:** concentrations remain between $0$ and the largest source concentration $C_{\mathrm{in}}$ when there is no internal production.
- **Steady state:** the long-time numerical solution settles at the analytically computed $C_{\mathrm{ss}}$.
- **Convergence:** halving $h$ changes the discretization error by a predictable factor (roughly one-half for first-order Euler).
- **Conservation:** integrated inflow minus outflow minus cellular consumption over any interval $[0, T]$ equals the change in solute amount $V\bigl(C(T) - C(0)\bigr)$ inside the chamber.

## Common mistakes

- Taking the time constant from the flow alone, when $\tau = 1/(D + k)$ includes consumption.
- Reporting the inlet concentration as the steady state and ignoring consumption.
- Using an Euler step larger than $2/\lambda$ and trusting results that oscillate or go negative.
- Reading stable as accurate: a step inside the stability limit can still overshoot badly.
- Skipping the checks on bounds, steady state, convergence and conservation because the output looks smooth.

## Worked example

**Problem.** The team doubles the flow to $Q = 1.0\,\mathrm{mL/min}$ with everything else unchanged. What are the new steady state and time to $90\%$?

**Step 1.** Recompute the dilution rate and combined rate constant:

$$
D = \frac{Q}{V} = \frac{1.0}{10} = 0.1\,\mathrm{min}^{-1},
\qquad
\lambda = D + k = 0.1 + 0.02 = 0.12\,\mathrm{min}^{-1}.
$$

**Step 2.** Compute the new steady state:

$$
C_{\mathrm{ss}} = \frac{D C_{\mathrm{in}}}{\lambda} = \frac{0.1 \times 10}{0.12} \approx 8.33\,\mathrm{mM},
$$

closer to the inlet concentration $10\,\mathrm{mM}$ because consumption removes a smaller share of a faster supply.

**Step 3.** Compute the new time to $90\%$ and updated Euler stability limit:

$$
t_{90} = \frac{\ln 10}{0.12} \approx 19.2\,\mathrm{min},
\qquad
h_{\mathrm{stab}} = \frac{2}{\lambda} = \frac{2}{0.12} \approx 16.7\,\mathrm{min}.
$$

Response is faster, and because the stability limit drops from $28.6\,\mathrm{min}$ to $16.7\,\mathrm{min}$, a step size that was stable at the lower flow rate may become unstable after doubling $Q$.

## Limits of this lesson

Parameters are synthetic. Real chambers are not perfectly mixed, consumption often saturates (Michaelis–Menten rather than first order) and cells grow, which makes $k$ change with time.
