# Holding a culture at 37 °C: first-order plants, proportional control, steady-state error and saturation

Incubators, perfusion heaters, and bioreactor pH and oxygen loops all hold a variable near a setpoint by feedback. The simplest version, a heater driven in proportion to the temperature error, already shows the central trade-offs of control: higher gain means faster response and smaller steady-state error, until the actuator saturates or noise is amplified. This lesson models an incubator as a first-order system, closes a proportional loop around it, computes its steady-state error and speed, and shows why integral action and limits matter.

## Learning objectives

By the end of this lesson, you should be able to:

1. Model a heated chamber as a first-order system with a gain and a time constant, and write its transfer function.
2. Compute the closed-loop steady-state error and time constant under proportional control for a given gain.
3. Evaluate the effects of actuator saturation and integral action, and choose a gain with attention to noise and limits.

## The plant

Let $y(t)$ be the chamber temperature rise above ambient (in $^\circ\mathrm{C}$) and $u(t)$ be the heater power (in $\mathrm{W}$). A lumped heat balance with heat loss proportional to $y$ gives the first-order ordinary differential equation and its zero-state Laplace transfer function:

$$
\begin{aligned}
\tau\,\frac{dy(t)}{dt} &= -y(t) + K\,u(t), \\
(\tau s + 1)\,Y(s) &= K\,U(s) \implies G(s) = \frac{Y(s)}{U(s)} = \frac{K}{\tau s + 1}.
\end{aligned}
$$

Here $K$ is the steady-state plant gain (in $^\circ\mathrm{C/W}$) and $\tau$ is the open-loop time constant (in $\mathrm{s}$).

**Synthetic incubator:** $K = 0.5\,^\circ\mathrm{C/W}$ and $\tau = 600\,\mathrm{s}$. Holding $37\,^\circ\mathrm{C}$ in a $22\,^\circ\mathrm{C}$ room requires a temperature rise of $y_{\mathrm{ss}} = 37 - 22 = 15\,^\circ\mathrm{C}$. Setting $\frac{dy}{dt} = 0$ gives the steady heater power:

$$
u_{\mathrm{ss}} = \frac{y_{\mathrm{ss}}}{K} = \frac{15\,^\circ\mathrm{C}}{0.5\,^\circ\mathrm{C/W}} = 30\,\mathrm{W}.
$$

## Proportional control

A proportional controller commands heater power in proportion to the temperature error $e(t) = r - y(t)$, where $r$ is the setpoint rise above ambient: $u(t) = K_p\bigl(r - y(t)\bigr)$. Substituting this control law into the plant equation yields the closed-loop ODE and transfer function:

$$
\begin{aligned}
\tau\,\frac{dy}{dt} &= -y + K K_p\,(r - y) = -(1 + K K_p)\,y + K K_p\,r, \\
\tau_{\mathrm{cl}}\,\frac{dy}{dt} + y &= \frac{L}{1 + L}\,r, \qquad L = K K_p, \qquad \tau_{\mathrm{cl}} = \frac{\tau}{1 + L}, \\
T(s) &= \frac{Y(s)}{R(s)} = \frac{K K_p}{\tau s + 1 + K K_p} = \frac{L}{1 + L}\cdot\frac{1}{\tau_{\mathrm{cl}} s + 1}.
\end{aligned}
$$

The dimensionless **loop gain** $L = K K_p$ governs both accuracy and speed for a step setpoint $r$:

$$
\begin{aligned}
y_{\mathrm{ss}} &= \frac{L}{1 + L}\,r, \qquad e_{\mathrm{ss}} = r - y_{\mathrm{ss}} = \frac{r}{1 + L}, \\
y(t) &= y_{\mathrm{ss}}\!\left(1 - e^{-t/\tau_{\mathrm{cl}}}\right), \qquad \tau_{\mathrm{cl}} = \frac{\tau}{1 + L}.
\end{aligned}
$$

Evaluating two proportional gains for the synthetic incubator ($K = 0.5\,^\circ\mathrm{C/W}$, $\tau = 600\,\mathrm{s}$, $r = 15\,^\circ\mathrm{C}$):

$$
\begin{aligned}
K_p = 20\,\mathrm{W}/^\circ\mathrm{C}: &\quad L = 0.5 \times 20 = 10, \quad y_{\mathrm{ss}} = \frac{10}{11}\times 15 = 13.64\,^\circ\mathrm{C}, \quad e_{\mathrm{ss}} = \frac{15}{11} = 1.36\,^\circ\mathrm{C}, \quad \tau_{\mathrm{cl}} = \frac{600}{11} = 54.5\,\mathrm{s}, \\
K_p = 100\,\mathrm{W}/^\circ\mathrm{C}: &\quad L = 0.5 \times 100 = 50, \quad y_{\mathrm{ss}} = \frac{50}{51}\times 15 = 14.71\,^\circ\mathrm{C}, \quad e_{\mathrm{ss}} = \frac{15}{51} = 0.294\,^\circ\mathrm{C}, \quad \tau_{\mathrm{cl}} = \frac{600}{51} = 11.8\,\mathrm{s}.
\end{aligned}
$$

Why does a steady-state error remain? Because at equilibrium the heater must deliver $u_{\mathrm{ss}} = y_{\mathrm{ss}}/K$, and a proportional controller produces heater power only by multiplying a nonzero error:

$$
u_{\mathrm{ss}} = K_p\,e_{\mathrm{ss}} = \frac{y_{\mathrm{ss}}}{K} \implies e_{\mathrm{ss}} = \frac{y_{\mathrm{ss}}}{K K_p} = \frac{y_{\mathrm{ss}}}{L} > 0.
$$

Holding the chamber warm requires nearly $30\,\mathrm{W}$, so a persistent offset must remain to command it.

## Saturation

Real heaters have a maximum power $u_{\max}$. Suppose the heater is limited to $u_{\max} = 50\,\mathrm{W}$. Starting from ambient ($y(0) = 0$, $e(0) = 15\,^\circ\mathrm{C}$), a gain of $K_p = 20\,\mathrm{W}/^\circ\mathrm{C}$ demands $u_{\mathrm{cmd}}(0) = 20 \times 15 = 300\,\mathrm{W}$, far beyond the limit. While $K_p(r - y) > u_{\max}$, the loop is effectively open and the chamber warms at the open-loop time constant $\tau = 600\,\mathrm{s}$ rather than $\tau_{\mathrm{cl}} = 54.5\,\mathrm{s}$:

$$
u(t) = \min\!\bigl(u_{\max},\,\max(0,\,K_p(r - y))\bigr) \implies \tau\,\frac{dy}{dt} = -y + K u_{\max} \quad \text{while } r - y > \frac{u_{\max}}{K_p} = 2.5\,^\circ\mathrm{C}.
$$

Only once $y(t)$ climbs past $15 - 2.5 = 12.5\,^\circ\mathrm{C}$ does demand drop below $50\,\mathrm{W}$ and linear closed-loop speed resume. Linear predictions of speed hold only within the actuator's unsaturated range. A gain chosen from the linear formula alone may simply mean “always saturated” during large changes.

## Integral action and windup

Adding a term proportional to the time integral of the error forms a **PI controller**:

$$
u(t) = K_p\,e(t) + K_i \int_0^t e(\tau')\,d\tau', \qquad \dot{u}_I(t) = K_i\,e(t).
$$

This removes the steady-state error: as long as $e(t) \ne 0$, the integral term keeps changing until $e_{\mathrm{ss}} = 0$, at which point $u_I(\infty) = 30\,\mathrm{W}$ holds the required steady heater power with zero offset. The cost is a new hazard. During saturation, the integral keeps accumulating error that the heater cannot act on (**integrator windup**), and when the temperature finally reaches the setpoint the excess stored integral drives an overshoot. Practical controllers clamp or stop the integral while the actuator is saturated.

## Noise and gain

Sensor noise $n(t)$ enters the feedback path as $e(t) = r - \bigl(y(t) + n(t)\bigr)$ and is multiplied directly by $K_p$ before reaching the heater:

$$
u_{\mathrm{noise}}(t) = -K_p\,n(t) \implies \Delta u = \pm K_p\,\Delta n.
$$

At $K_p = 100\,\mathrm{W}/^\circ\mathrm{C}$, sensor noise of $\Delta n = \pm 0.05\,^\circ\mathrm{C}$ becomes $\Delta u = \pm 100 \times 0.05 = \pm 5\,\mathrm{W}$ of heater chatter. Higher gain trades a smaller steady-state error for more actuator activity, and in systems with delays (a thick chamber wall, a slow sensor) high gain can produce oscillation. The first-order model has no delay and so cannot show that instability; adding a delay is the next step in a control course.

## Common mistakes

- Expecting proportional control alone to reach the setpoint exactly.
- Predicting response time from the linear closed-loop formula while the actuator is saturated.
- Forgetting that loop gain $L = K K_p$ is the product of controller and plant gains, with units that must cancel.
- Raising gain without considering sensor noise and delay.

## Worked example

**Problem.** What proportional gain keeps the steady-state error below $0.2\,^\circ\mathrm{C}$ for the $15\,^\circ\mathrm{C}$ rise, and what heater demand does it make at start-up?

**Step 1: required loop gain.** Imposing $e_{\mathrm{ss}} < 0.2\,^\circ\mathrm{C}$ gives

$$
\frac{r}{1 + L} < 0.2\,^\circ\mathrm{C} \implies 1 + L > \frac{15}{0.2} = 75 \implies L > 74.
$$

**Step 2: proportional gain.** Dividing by $K = 0.5\,^\circ\mathrm{C/W}$ yields

$$
K_p = \frac{L}{K} > \frac{74}{0.5\,^\circ\mathrm{C/W}} = 148\,\mathrm{W}/^\circ\mathrm{C}.
$$

**Step 3: start-up demand.** Starting from ambient ($e(0) = 15\,^\circ\mathrm{C}$), the linear controller requests

$$
u_{\mathrm{cmd}}(0^+) = K_p\,r = 148\,\frac{\mathrm{W}}{^\circ\mathrm{C}} \times 15\,^\circ\mathrm{C} = 2220\,\mathrm{W},
$$

against a $50\,\mathrm{W}$ heater: deeply saturated. Integral action would meet the accuracy requirement with a much lower $K_p$, provided windup is handled.

## Limits of this lesson

Parameters are synthetic. The model treats the chamber as one well-mixed thermal mass without delay; real incubators have walls, door openings and humidity effects, and their controllers are tuned and tested by the manufacturer.
