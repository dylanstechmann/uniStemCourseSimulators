# PI control, tuning and integrator windup: removing steady-state error without losing the margin

Proportional control of the incubator left a steady-state error, because a heater that is to deliver power must be commanded by an error. Adding an integral term removes it: the controller keeps adding to the heater power as long as any error remains, so the loop can settle only at the setpoint. The price is another lag in the loop, which costs phase margin, and a new hazard when the heater saturates. This lesson writes the PI controller, tunes it from the plant model, compares that tuning with the classic Ziegler–Nichols rules, adds a note on derivative action and shows how integrator windup arises and is prevented. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write a PI controller and compute its tuning for a lag-plus-delay plant by cancelling the plant lag.
2. Compute the crossover frequency and phase margin of the tuned loop, and the Ziegler–Nichols PI settings from the ultimate gain and period.
3. Explain integrator windup and the role of the derivative term, and choose where each is needed.

## Integral action

A proportional–integral (PI) controller combines proportional gain $K_p$ with integral time $T_i$ (or integral gain $K_i = K_p/T_i$):

$$
\begin{aligned}
u(t) &= K_p\,e(t) + K_i \int_0^t e(\tau')\,d\tau', \qquad K_i = \frac{K_p}{T_i}, \\
C(s) &= \frac{U(s)}{E(s)} = K_p\!\left(1 + \frac{1}{T_i s}\right) = K_p\,\frac{T_i s + 1}{T_i s}.
\end{aligned}
$$

In steady state, the integral state must be constant ($\dot{u}_I = K_i e = 0$), which forces $e_{\mathrm{ss}} = 0$ whenever $K_i \ne 0$ and the closed loop is stable and unsaturated. Equivalently, the pole at $s = 0$ in $C(s)$ makes the open-loop DC gain infinite, so the sensitivity at DC satisfies $S(0) = \lim_{s \to 0} \frac{1}{1 + C(s)G(s)} = 0$. After a step change in setpoint or a constant load disturbance (such as a room-temperature shift), the controller moves heater power to the new equilibrium value and drives steady-state error to zero.

## Tuning by cancelling the lag

For a first-order-plus-delay plant $G(s) = \frac{K e^{-\theta s}}{\tau s + 1}$, setting the controller's integral time equal to the plant time constant ($T_i = \tau$) places the controller zero at $s = -1/\tau$ to cancel the plant pole, reducing the open loop to a pure integrator with delay:

$$
\begin{aligned}
L(s) &= C(s)\,G(s) = K_p\,\frac{\tau s + 1}{\tau s}\cdot\frac{K e^{-\theta s}}{\tau s + 1} = \frac{K_p K}{\tau}\,\frac{e^{-\theta s}}{s}, \\
|L(j\omega)| &= \frac{K_p K}{\tau\omega} = 1 \implies \omega_{\mathrm{gc}} = \frac{K_p K}{\tau}, \\
\angle L(j\omega) &= -90^\circ - \frac{180^\circ}{\pi}\,\omega\theta \implies \mathrm{PM} = 90^\circ - \frac{180^\circ}{\pi}\,\omega_{\mathrm{gc}}\theta.
\end{aligned}
$$

**Lambda (internal-model) tuning** introduces a single speed parameter $\lambda > 0$ (target closed-loop time constant) by setting

$$
K_p = \frac{\tau}{K(\lambda + \theta)}, \qquad T_i = \tau, \qquad K_i = \frac{K_p}{T_i} = \frac{1}{K(\lambda + \theta)}, \qquad \omega_{\mathrm{gc}} = \frac{1}{\lambda + \theta}.
$$

A larger $\lambda$ gives a lower gain, a slower loop, and a wider phase margin.

**Synthetic incubator (time in minutes):** $K = 0.5\,^\circ\mathrm{C/W}$, $\tau = 10\,\mathrm{min}$, and $\theta = 1\,\mathrm{min}$. Choosing $\lambda = 2\,\mathrm{min}$ gives

$$
\begin{aligned}
K_p &= \frac{10}{0.5 \times (2 + 1)} = \mathbf{6.667\,\mathrm{W}/^\circ\mathrm{C}}, \qquad T_i = 10\,\mathrm{min}, \qquad K_i = \frac{6.667}{10} = \mathbf{0.667\,\mathrm{W}/(^\circ\mathrm{C}\cdot\mathrm{min})}, \\
\omega_{\mathrm{gc}} &= \frac{6.667 \times 0.5}{10} = \mathbf{0.3333\,\mathrm{rad/min}}, \\
\mathrm{PM} &= 90^\circ - \frac{180^\circ}{\pi}(0.3333 \times 1) = 90^\circ - 19.10^\circ = \mathbf{70.9^\circ}.
\end{aligned}
$$

A direct numerical check on the full uncancelled loop $C(j\omega)G(j\omega)$ reproduces the exact same $70.9^\circ$ margin. Varying $\lambda$ traces the speed-versus-margin trade-off:

| $\lambda$ ($\mathrm{min}$) | $K_p$ ($\mathrm{W}/^\circ\mathrm{C}$) | $\omega_{\mathrm{gc}}$ ($\mathrm{rad/min}$) | Phase margin |
|---|---|---|---|
| 4 | 4.000 | 0.2000 | 78.5° |
| 2 | 6.667 | 0.3333 | 70.9° |
| 1 | 10.000 | 0.5000 | 61.4° |
| 0.5 | 13.333 | 0.6667 | 51.8° |

Smaller $\lambda$ yields a faster loop with less margin. Pole–zero cancellation also carries a structural cost for load disturbances $D(s)$ entering at the plant input:

$$
\frac{Y(s)}{D(s)} = \frac{G(s)}{1 + C(s)G(s)} = \frac{K e^{-\theta s}}{(\tau s + 1)\bigl(1 + L(s)\bigr)}.
$$

Because $\tau s + 1$ remains in the denominator of $Y(s)/D(s)$, a plant-input disturbance still excites the slow open-loop plant pole $s = -1/\tau$. For a lag-dominant plant ($\tau \gg \theta$), disturbance recovery can be sluggish, so practitioners often select a shorter $T_i$ than $\tau$ while re-checking phase margin.

## Ziegler–Nichols closed-loop rules

An empirical tuning rule needs no parametric plant model. Under proportional-only control, increase $K_p$ until the loop sustains steady oscillations; record this **ultimate gain** $K_u$ and **ultimate period** $P_u$. For the synthetic incubator, the previous lesson found $K_u = 32.7\,\mathrm{W}/^\circ\mathrm{C}$ and $P_u = 2\pi/1.632 = 3.85\,\mathrm{min}$. The classic Ziegler–Nichols formulas then prescribe

$$
\begin{aligned}
\text{PI:} &\quad K_p = 0.45\,K_u = \mathbf{14.72\,\mathrm{W}/^\circ\mathrm{C}}, \qquad T_i = \frac{P_u}{1.2} = \mathbf{3.21\,\mathrm{min}}, \\
\text{PID:} &\quad K_p = 0.6\,K_u = 19.6\,\mathrm{W}/^\circ\mathrm{C}, \qquad T_i = \frac{P_u}{2} = 1.93\,\mathrm{min}, \qquad T_d = \frac{P_u}{8} = 0.48\,\mathrm{min}.
\end{aligned}
$$

These rules are famously aggressive: for this plant, the Ziegler–Nichols PI loop crosses unity gain at $\omega_{\mathrm{gc}} = 0.785\,\mathrm{rad/min}$ with a phase margin of only $30.6^\circ$, well below the $45^\circ$ target, producing pronounced ringing.

## Derivative action

A derivative term $u_D(t) = K_p T_d\,\frac{de}{dt}$ anticipates error trends and adds phase lead near crossover, but its frequency gain $|K_p T_d j\omega| = K_p T_d \omega$ amplifies high-frequency sensor noise proportionally with frequency. It therefore requires low-pass filtering, and on a slow thermal plant with a noisy probe it is commonly omitted. PI control suffices for most incubator and bioreactor temperature loops; derivative action is reserved for systems with fast, lightly damped dynamics that need extra phase lead.

## Integrator windup

While the heater is pinned at its saturation limit, the error does not shrink as the linear controller assumes, yet an unclamped integrator keeps integrating that error over the entire saturation interval $[t_1, t_2]$:

$$
\Delta u_I = K_i \int_{t_1}^{t_2} e(\tau')\,d\tau'.
$$

When the temperature finally reaches the setpoint, this excess stored integral continues driving full or elevated heater power, causing a large overshoot.

**Synthetic case:** With $K_i = 0.667\,\mathrm{W}/(^\circ\mathrm{C}\cdot\mathrm{min})$, a sustained error of $1.8\,^\circ\mathrm{C}$ over $7\,\mathrm{min}$ of saturation accumulates

$$
\Delta u_I = 0.667\,\frac{\mathrm{W}}{^\circ\mathrm{C}\cdot\mathrm{min}} \times 1.8\,^\circ\mathrm{C} \times 7\,\mathrm{min} = \mathbf{8.4\,\mathrm{W}}
$$

of unused integral command. Anti-windup schemes prevent this buildup by clamping the integral whenever the actuator saturates or by feeding back the saturation deficit $u_{\mathrm{applied}} - u_{\mathrm{cmd}}$ (**back-calculation**) so the integral state tracks the achievable output.

## Common mistakes

- Choosing $T_i$ much shorter than the plant lag without re-checking the phase margin.
- Using the phase margin of the proportional-only loop for a PI loop.
- Applying Ziegler–Nichols settings without verifying the resulting stability margins.
- Adding derivative action to a noisy measurement without a derivative filter.
- Allowing the integral state to accumulate while the actuator is saturated.
- Expecting integral action to rescue a loop that is already near instability.

## Worked example

**Problem.** A synthetic plant has $K = 1.2$, $\tau = 5\,\mathrm{min}$ and $\theta = 2\,\mathrm{min}$. Tune a PI controller by lag cancellation with $\lambda = 3\,\mathrm{min}$, find the crossover frequency and phase margin, and compute the integral stored during $5\,\mathrm{min}$ of saturation with an error of $2\,^\circ\mathrm{C}$.

**Step 1: lag-cancellation PI tuning.**

$$
K_p = \frac{\tau}{K(\lambda + \theta)} = \frac{5}{1.2 \times (3 + 2)} = \mathbf{0.833}, \qquad T_i = \tau = 5\,\mathrm{min}, \qquad K_i = \frac{K_p}{T_i} = \frac{0.833}{5} = 0.1667.
$$

**Step 2: crossover frequency and phase margin.**

$$
\begin{aligned}
\omega_{\mathrm{gc}} &= \frac{K_p K}{\tau} = \frac{0.833 \times 1.2}{5} = 0.200\,\mathrm{rad/min}, \\
\mathrm{PM} &= 90^\circ - \frac{180^\circ}{\pi}(0.200 \times 2) = 90^\circ - 22.92^\circ = \mathbf{67.1^\circ}.
\end{aligned}
$$

**Step 3: stored windup integral.**

$$
\Delta u_I = K_i\,e\,\Delta t = 0.1667 \times 2 \times 5 = \mathbf{1.67}
$$

(in the units of the controller output) of stored integral action.

## Limits of this lesson

All numbers are synthetic. The tuning rules assume a stable lag-plus-delay plant and a linear actuator; real loops need a measured model, a check of the margins and a test of the saturation behavior, and the Ziegler–Nichols rules are rules of thumb that are known to leave a lightly damped loop.
