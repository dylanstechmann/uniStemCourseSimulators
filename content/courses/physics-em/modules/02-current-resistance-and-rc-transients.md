# Current, resistance, and RC transients

## Learning objectives

By the end of this reading, you should be able to:

1. Calculate the time constant of a series resistor-capacitor circuit from $R$ and $C$, using consistent units.
2. Predict ideal capacitor charging and discharging voltages from an initial value and the circuit time constant.

## Current and resistance

Electric current measures how quickly charge crosses a chosen surface. For a steady current $I = \Delta Q/\Delta t$, and more generally as an instantaneous rate of charge transfer:

$$
I = \frac{dQ}{dt}, \qquad 1\,\mathrm{A} = 1\,\frac{\mathrm{C}}{\mathrm{s}}.
$$

By convention, current points in the direction positive charge would move. In a metal wire, electrons drift in the opposite direction, even though circuit diagrams continue to use conventional current.

A potential difference across a conducting component can drive charge flow. Resistance summarizes how much voltage is needed to sustain a given current through that component. For an ohmic resistor in its stated operating regime,

$$
V = I R, \qquad 1\,\Omega = 1\,\frac{\mathrm{V}}{\mathrm{A}},
$$

where $V$ is the voltage drop across the element, $I$ is the current through it, and $R$ is measured in ohms. Ohm's relation is a useful model for linear resistors, not a universal equation for every device: a diode, for example, does not generally have a constant resistance across its operating range.

In a series branch there is one path, so the same current passes through each element. The resistor and capacitor can have different voltage drops that change over time. Kirchhoff's current and voltage rules express charge conservation at a junction and energy conservation around a loop; week 6 develops those network balances and source-loading analysis in more detail.

## What the time constant measures

An ideal capacitor stores charge and energy in its electric field via $Q = C V_C$, so its current under the passive sign convention is $i(t) = dQ/dt = C\,dV_C/dt$. Because finite current through a finite resistance keeps $dV_C/dt$ finite, capacitor voltage cannot jump instantaneously. When a resistor $R$ and capacitor $C$ are connected in series, the resistor limits the rate at which charge can move, and their product defines the circuit time constant:

$$
\tau = R C, \qquad [\tau] = \Omega \cdot \mathrm{F} = \left(\frac{\mathrm{V}}{\mathrm{A}}\right)\left(\frac{\mathrm{C}}{\mathrm{V}}\right) = \frac{\mathrm{C}}{\mathrm{A}} = \mathrm{s}.
$$

Convert SI prefixes before multiplying. For a synthetic pair $R = 2\,\mathrm{k}\Omega = 2000\,\Omega$ and $C = 5\,\mu\mathrm{F} = 5 \times 10^{-6}\,\mathrm{F}$,

$$
\tau = R C = (2000\,\Omega)\left(5 \times 10^{-6}\,\mathrm{F}\right) = 0.010\,\mathrm{s} = 10\,\mathrm{ms}.
$$

If $R$ is doubled while $C$ stays fixed, the ideal time constant doubles; if $C$ is halved, $\tau$ is halved.

The time constant describes the speed of a response in a particular circuit model, not the final voltage. In a simple unloaded series RC circuit, changing $R$ changes how fast the capacitor approaches the same source voltage. Adding a parallel load may change both the time constant and final value because the effective network seen by the capacitor has changed.

## Charging after a voltage step

Consider an ideal source that steps from $0$ to a constant $V_s$ at $t = 0$, connected in series with a resistor $R$ and an initially uncharged capacitor ($V_C(0) = 0$). Applying Kirchhoff's loop rule $V_s = i R + V_C$ together with $i = C\,dV_C/dt$ yields a separable first-order differential equation:

$$
\begin{aligned}
R C\,\frac{dV_C}{dt} + V_C &= V_s \\
\frac{dV_C}{V_s - V_C} &= \frac{dt}{R C} \\
\int_0^{V_C(t)} \frac{dV'}{V_s - V'} &= \int_0^t \frac{dt'}{\tau} \implies -\ln\!\left(\frac{V_s - V_C(t)}{V_s}\right) = \frac{t}{\tau}.
\end{aligned}
$$

Exponentiating and solving for $V_C(t)$, then differentiating to obtain the charging current $i(t) = C\,dV_C/dt$, gives the step response:

$$
\begin{aligned}
V_C(t) &= V_s\left(1 - e^{-t/\tau}\right), \qquad \tau = R C, \\
i(t) &= C\,\frac{dV_C}{dt} = \frac{V_s}{R}\,e^{-t/\tau}.
\end{aligned}
$$

The voltage starts at $V_C(0) = 0$ and approaches $V_s$ as $t \to \infty$. Evaluating the completed fraction $1 - e^{-t/\tau}$ at standard multiples of $\tau$:

$$
\begin{aligned}
t = \tau &: \quad 1 - e^{-1} \approx 0.632 \quad (\text{about } 63\% \text{ of the step}), \\
t = 2\tau &: \quad 1 - e^{-2} \approx 0.865, \\
t = 5\tau &: \quad 1 - e^{-5} \approx 0.9933 \quad (\text{remaining fraction } e^{-5} \approx 0.0067 < 1\%).
\end{aligned}
$$

For a $V_s = 5.0\,\mathrm{V}$ step with $R = 1.0\,\mathrm{k}\Omega$ and $C = 1.0\,\mu\mathrm{F}$, we have $\tau = (1.0 \times 10^3\,\Omega)(1.0 \times 10^{-6}\,\mathrm{F}) = 1.0\,\mathrm{ms}$. At $t = 2.0\,\mathrm{ms}$, the dimensionless ratio is $t/\tau = 2$, giving

$$
V_C(2.0\,\mathrm{ms}) = (5.0\,\mathrm{V})\left(1 - e^{-2.0\,\mathrm{ms}/1.0\,\mathrm{ms}}\right) = (5.0\,\mathrm{V})\left(1 - e^{-2}\right) \approx 4.323\,\mathrm{V}.
$$

The exponent $t/\tau$ must be dimensionless: divide elapsed time by $\tau$ in the same time units. Notice also what the 63% statement means: after one time constant, the capacitor has completed about 63% of the change from its initial voltage toward its final voltage. If the capacitor starts at a nonzero value, its voltage is not necessarily 63% of the final voltage.

Initially ($t = 0^+$), the uncharged capacitor drops zero volts, so the entire source voltage appears across the resistor and $i(0^+) = V_s/R$. As the capacitor charges, $V_C(t)$ rises while the resistor drop $i(t)R = V_s e^{-t/\tau}$ and current $i(t)$ decay exponentially toward zero. These endpoints provide rapid checks on both the equation and a sketch.

## Discharging from an initial voltage

If a capacitor begins at $V_C(0) = V_0$ and discharges through a resistor $R$ with no source in the loop ($V_s = 0$), the loop equation becomes $R C\,dV_C/dt + V_C = 0$. Separating variables and integrating from $V_0$ to $V_C(t)$ yields

$$
\begin{aligned}
\frac{dV_C}{V_C} &= -\frac{dt}{\tau} \implies V_C(t) = V_0\,e^{-t/\tau}, \\
i_{\text{dis}}(t) &= -C\,\frac{dV_C}{dt} = \frac{V_0}{R}\,e^{-t/\tau}.
\end{aligned}
$$

The voltage starts at $V_0$ and decays monotonically toward zero. After one time constant ($t = \tau$), it retains $e^{-1} \approx 0.368$ of its starting voltage; equivalently, it has completed $1 - e^{-1} \approx 63\%$ of the transition from $V_0$ to $0$. The resistor converts the initial stored electrostatic energy $\frac{1}{2}CV_0^2$ into thermal energy during the ideal discharge. A detailed balance of source work, stored energy, and resistor loss appears in a later switching lesson.

For charging or discharging from an arbitrary initial voltage $V_0$ toward a constant final value $V_f$, solving $R C\,dV_C/dt + V_C = V_f$ gives the unified one-mode response:

$$
V_C(t) = V_f + (V_0 - V_f)\,e^{-t/\tau}, \qquad \frac{V_f - V_C(t)}{V_f - V_0} = e^{-t/\tau}.
$$

The exponential governs the remaining fraction of the transition from initial to final state. Checking endpoints confirms $V_C(0) = V_0$ and $\lim_{t \to \infty} V_C(t) = V_f$: $\tau$ characterizes the transition speed, while initial and final conditions set its amplitude and offset.

## Scope and measurement limits

These formulas assume a single ideal resistor, a single ideal capacitor, a step-like source, and fixed component values. Real capacitors leak, resistors vary with temperature, sources have internal resistance, and instruments have finite input impedance. A voltmeter connected across a high-impedance circuit can create an additional load; the resistance relevant to $\tau$ is then the effective Thevenin resistance seen by the capacitor under the circuit's source conditions. The week-6 lesson and week-14 lab study such loading explicitly.

RC models are also used as simplified descriptions of membrane charging. A fitted exponential time constant constrains a circuit-level combination of resistance and capacitance, but an observed biological trace does not by itself identify a unique biological mechanism. Real membranes can have multiple conductances and nonideal dynamics. The ideal response is a useful baseline, not a complete physiological model.

## Common checks

- Convert $\mathrm{k}\Omega$, $\mathrm{M}\Omega$, $\mu\mathrm{F}$, and $\mathrm{ms}$ consistently before evaluating $\tau = RC$.
- Keep current, charge, voltage, resistance, and time constant in their own units: $\mathrm{A}$, $\mathrm{C}$, $\mathrm{V}$, $\Omega$, and $\mathrm{s}$.
- Use the exponential's dimensionless ratio $t/\tau$, not $t$ or $\tau$ alone.
- For charging from rest, check $V_C(0) = 0$ and $V_C(\infty) = V_s$; for discharging, check $V_C(0) = V_0$ and $V_C(\infty) = 0$.
- Apply the 63% rule to the fraction of the total voltage change completed after one $\tau$, not automatically to the absolute voltage.
- Treat $V = IR$ as an operating-regime model for an ohmic resistor, not a universal component law.

## Further study

These link-only OpenStax University Physics Volume 2 sections provide additional background: [9.3 Resistivity and Resistance](https://openstax.org/books/university-physics-volume-2/pages/9-3-resistivity-and-resistance), [9.4 Ohm's Law](https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law), and [10.5 RC Circuits](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits). This lesson uses original wording and calculations; no source prose, figures, examples, problem wording, or datasets are reproduced.
