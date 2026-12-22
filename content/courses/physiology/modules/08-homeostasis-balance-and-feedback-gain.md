# Homeostasis as balance: mass balance, energy balance and the gain of negative feedback

Physiology keeps variables such as blood volume, solute concentrations, and body temperature close to their usual values while eating, exercising, resting, and meeting disturbances. Two ideas explain most of how this works. First, every regulated quantity is the net result of inputs and outputs, so balance equations say what must change for the quantity to stay put. Second, regulation is feedback: a sensor detects an error and an effector reduces it, and how well that works can be summarized by a single number, the loop gain. This lesson develops both with synthetic values, covering steady states and time constants, heat balance, and the strength of correction.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the steady state, time constant and approach time of a well-mixed compartment from a mass balance.
2. Estimate heat production from oxygen uptake and the rate of temperature rise from an energy imbalance.
3. Calculate closed-loop deviation and loop gain, and distinguish a shifted set point from a failure of regulation.

## Mass balance and the time constant

For a solute $X$ in a well-mixed compartment of constant volume $V$ with constant production (or intake) rate $P$ and clearance $\mathrm{CL}$ (volume of fluid cleared per unit time), conservation of mass yields a first-order linear ODE:

$$
\begin{aligned}
V\frac{dC}{dt} &= P - \mathrm{CL}\cdot C \implies \frac{dC}{dt} + \frac{\mathrm{CL}}{V}C = \frac{P}{V}, \\
C_{\mathrm{ss}} &= \frac{P}{\mathrm{CL}}, \qquad \tau = \frac{V}{\mathrm{CL}}, \\
C(t) &= C_{\mathrm{ss}} + \bigl(C(0) - C_{\mathrm{ss}}\bigr)e^{-t/\tau}.
\end{aligned}
$$

Starting from $C(0) = 0$, the response is $C(t) = C_{\mathrm{ss}}\bigl(1 - e^{-t/\tau}\bigr)$. After one time constant $t = \tau$, the concentration has covered $1 - e^{-1} \approx 63\%$ of the step; covering $90\%$ requires solving $e^{-t_{90}/\tau} = 0.10$, which gives $t_{90} = \tau\ln 10 \approx 2.303\,\tau$.

**Synthetic baseline and halved-clearance comparison.** With $V = 14\;\mathrm{L}$, $\mathrm{CL} = 7\;\mathrm{L/h}$, and $P = 35\;\mathrm{mmol/h}$, and then halving clearance to $\mathrm{CL}' = 3.5\;\mathrm{L/h}$ at fixed $P$:

$$
\begin{aligned}
\text{Baseline }(\mathrm{CL} = 7\;\mathrm{L/h}):&\quad C_{\mathrm{ss}} = \frac{35}{7} = 5\;\mathrm{mmol/L}, \quad \tau = \frac{14}{7} = 2\;\mathrm{h}, \quad t_{90} = 2\ln 10 \approx 4.6\;\mathrm{h}, \\
\text{Halved clearance }(\mathrm{CL}' = 3.5\;\mathrm{L/h}):&\quad C_{\mathrm{ss}}' = \frac{35}{3.5} = 10\;\mathrm{mmol/L}, \quad \tau' = \frac{14}{3.5} = 4\;\mathrm{h}, \quad t_{90}' = 4\ln 10 \approx 9.2\;\mathrm{h}.
\end{aligned}
$$

Halving clearance simultaneously doubles the steady-state concentration and doubles the approach time constant, which is why a deficit in removal can take hours or days to reach its full steady state. The same bookkeeping applies to any compartment, from a hormone in plasma to sodium in body water.

## Energy balance and heat

The body is not a perfect engine: most of the chemical energy it converts becomes heat, and the remainder leaves as external mechanical work. Because oxidative metabolism couples oxygen uptake $\dot{V}_{\mathrm{O}_2}$ closely to energy release—about $e_{\mathrm{O}_2} \approx 20\;\mathrm{kJ}$ per liter of $\mathrm{O}_2$ (varying slightly with metabolic substrate)—metabolic power $M$ and thermal storage rate $S$ satisfy the first-law heat balance:

$$
\begin{aligned}
M &= e_{\mathrm{O}_2}\,\dot{V}_{\mathrm{O}_2}, \qquad S = M - W - H_{\mathrm{loss}}, \\
m c\,\frac{dT}{dt} &= S \implies \frac{dT}{dt} = \frac{M - W - H_{\mathrm{loss}}}{m c},
\end{aligned}
$$

where $W$ is external mechanical work rate, $H_{\mathrm{loss}}$ is heat dissipated to the environment, $m$ is body mass, and $c \approx 3.5\;\mathrm{kJ/(kg\cdot {^\circ C})}$ is the average specific heat of tissue. At rest with $\dot{V}_{\mathrm{O}_2} = 0.25\;\mathrm{L/min}$, metabolic power is $M = (0.25)(20) = 5.0\;\mathrm{kJ/min}$ ($\approx 7\;\mathrm{MJ/day}$).

**Synthetic exercise example.** A $m = 70\;\mathrm{kg}$ person raises $\dot{V}_{\mathrm{O}_2}$ to $1.5\;\mathrm{L/min}$, with $20\%$ converted to external work while $H_{\mathrm{loss}}$ briefly remains at its resting $5\;\mathrm{kJ/min}$:

$$
\begin{aligned}
M &= (1.5\;\mathrm{L/min})(20\;\mathrm{kJ/L}) = 30\;\mathrm{kJ/min}, \qquad W = 0.20\,M = 6\;\mathrm{kJ/min}, \\
S &= 30 - 6 - 5 = 19\;\mathrm{kJ/min}, \\
\frac{dT}{dt} &= \frac{19\;\mathrm{kJ/min}}{(70\;\mathrm{kg})(3.5\;\mathrm{kJ\cdot kg^{-1}\cdot {^\circ C}^{-1}})} \approx 0.078\;{^\circ\mathrm{C/min}} \approx 4.7\;{^\circ\mathrm{C/h}}.
\end{aligned}
$$

Nothing prevents that rapid temperature climb except thermoregulatory effectors—cutaneous vasodilation and sweating—raising $H_{\mathrm{loss}}$ within minutes. Small persistent imbalances compound quickly, so regulated systems require effectors whose dynamic range greatly exceeds typical disturbances.

## Negative feedback and loop gain

A proportional feedback controller senses the remaining error $e$ between a variable and its set point and applies an opposing correction $-G e$, where $G \ge 0$ is the dimensionless **open-loop gain**. If an unopposed disturbance shifts the variable by open-loop deviation $d$, closed-loop balance solves $e = d - G e$:

$$
\begin{aligned}
e &= d - G e \implies e = \frac{d}{1 + G}, \\
G &= \frac{d}{e} - 1 = \frac{\text{open-loop deviation}}{\text{closed-loop deviation}} - 1, \qquad \text{fraction removed} = 1 - \frac{e}{d} = \frac{G}{1 + G}.
\end{aligned}
$$

With $d = 10$ units and $G = 4$, the closed-loop error is $e = 10/(1 + 4) = 2$ units: the controller removes $G/(1+G) = 80\%$ of the disturbance, yet a nonzero **steady-state error** persists because a proportional controller needs error to drive correction. Conversely, if a disturbance shifts the variable $d = 12$ units with the feedback pathway blocked and $e = 3$ units with it intact, the measured loop gain is $G = 12/3 - 1 = 3$.

Some physiological controls behave like **integral** controllers, whose effector output accumulates error over time:

$$
u_I(t) = K_I \int_0^t e(s)\,ds \implies \text{steady state } \frac{du_I}{dt} = 0 \iff e_{\mathrm{ss}} = 0.
$$

Long-term renal control of body sodium and fluid volume is often modeled with an integral-like pressure–natriuresis component: excretion adjusts until intake and output match again, allowing long-run steady error to approach zero even though fast proportional reflexes leave residual error in the short run.

## A shifted set point is not a failure

In a fever, core temperature rises and is then defended at the higher value. The feedback loop is working with a changed set point: while the body sits below the new set point, it shivers and constricts skin vessels, and when the set point drops back it sweats. In heat stroke, by contrast, effectors are overwhelmed and temperature climbs past any defended set point. A regulated variable at an unusual value can reflect either a shifted target or an overwhelmed loop, and the pattern of effector activity distinguishes the two.

## Delays and oscillation

Real feedback loops include finite delays $\tau_d$ for sensing, signal transmission, and effector action. High gain paired with long delay overshoots and can oscillate (for example, in periodic breathing), because phase lag turns negative feedback into positive feedback at the oscillation frequency. Higher gain tightens steady regulation only up to the stability boundary set by loop delay.

## Common mistakes

- Reading a normal concentration $C_{\mathrm{ss}} = P/\mathrm{CL}$ as normal production and clearance, when a scaled pair $(P, \mathrm{CL})$ yields the same ratio.
- Forgetting that lowering clearance both raises $C_{\mathrm{ss}}$ and lengthens the approach time constant $\tau = V/\mathrm{CL}$.
- Using resting oxygen uptake for heat production during exercise, or forgetting that external work $W$ leaves the body as mechanical work rather than heat.
- Treating proportional feedback as eliminating a disturbance completely, when it leaves residual error $e = d/(1 + G)$.
- Calling a fever a failure of regulation, when the loop actively defends a raised set point.
- Assuming higher gain is always better, when delays can drive high-gain loops into oscillation.

## Worked example

**Problem.** A synthetic hormone occupies $V = 10\;\mathrm{L}$ with clearance $\mathrm{CL} = 5\;\mathrm{L/h}$ and production $P = 20\;\mathrm{mmol/h}$. A metabolic change halves production to $P' = 10\;\mathrm{mmol/h}$. Find the new steady concentration and the time to complete $90\%$ of the transition.

**Step 1–3: steady states, unchanged time constant, and diagnostic contrast.**

$$
\begin{aligned}
C_{\mathrm{ss},1} &= \frac{20}{5} = 4.0\;\mathrm{mmol/L}, \qquad C_{\mathrm{ss},2} = \frac{10}{5} = 2.0\;\mathrm{mmol/L}, \\
\tau &= \frac{V}{\mathrm{CL}} = \frac{10\;\mathrm{L}}{5\;\mathrm{L/h}} = 2.0\;\mathrm{h}, \qquad t_{90} = \tau\ln 10 = (2.0)(2.303) = 4.6\;\mathrm{h}.
\end{aligned}
$$

Because $\mathrm{CL}$ did not change, $\tau$ remains $2.0\;\mathrm{h}$, and concentration drops by $90\%$ of the $2.0\;\mathrm{mmol/L}$ step in $4.6\;\mathrm{h}$. By contrast, halving clearance instead of production changes $C_{\mathrm{ss}}$ by a factor of two (upward rather than downward) *and* doubles $\tau$ to $4.0\;\mathrm{h}$ ($t_{90} = 9.2\;\mathrm{h}$), so the transient speed distinguishes clearance shifts from production shifts.

## Limits of this lesson

All values are synthetic and round. One well-mixed compartment, a constant energy equivalent of oxygen, and a linear proportional controller are simplifications: real solutes distribute across multiple compartments, heat is not uniformly stored, and physiological controllers combine proportional, integral, and anticipatory actions. The lesson explains how to reason about regulation and gives no medical advice.
