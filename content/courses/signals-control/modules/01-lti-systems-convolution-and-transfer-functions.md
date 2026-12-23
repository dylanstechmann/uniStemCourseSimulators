# LTI systems, convolution, and transfer functions

## Learning objectives

1. Interpret the pole and impulse-response description of a simple linear time-invariant system.
2. Derive a first-order zero-state transfer function from a differential equation and calculate its DC gain.

## A model maps an input to an output

A system model is a rule—written formally as an operator $\mathcal{T}$—that maps a specified input signal $u(t)$ to a specified output $y(t) = \mathcal{T}\{u(t)\}$. For example, input $u(t)$ might be a voltage command and output $y(t)$ a measured sensor voltage. The symbols are labels, not a guarantee that the physical process is linear or that the sensor is instantaneous. Before using a model, say what is treated as the input, what is observed as the output, and what operating range the model is meant to describe.

A system is **linear** when it obeys superposition (both homogeneity and additivity): scaling an input scales the output by the same factor, and adding inputs adds their corresponding outputs. If input $u_1(t)$ produces $y_1(t)$ and input $u_2(t)$ produces $y_2(t)$, then for any scalar constants $a$ and $b$,

$$
\begin{aligned}
\mathcal{T}\bigl\{a\,u_1(t) + b\,u_2(t)\bigr\} &= a\,\mathcal{T}\{u_1(t)\} + b\,\mathcal{T}\{u_2(t)\} \\
&= a\,y_1(t) + b\,y_2(t).
\end{aligned}
$$

This statement assumes the same model and compatible (zero-state) initial conditions. Saturation, dead zones, thresholding, and many real sensor limits violate this rule outside a restricted operating range.

A system is **time-invariant** when shifting the input in time by any offset $t_0$ shifts the output by the same amount without otherwise changing its shape:

$$
y(t) = \mathcal{T}\{u(t)\} \implies \mathcal{T}\{u(t - t_0)\} = y(t - t_0) \qquad \forall\, t_0 \in \mathbb{R}.
$$

A sensor whose response has the same lag today and tomorrow may be approximated as time-invariant; a process whose parameters change as a component heats up may not be. Linearity and time invariance are separate properties. Calling a model **LTI** asserts both, within a declared range and time interval.

## Impulse response summarizes an LTI model

The **impulse response** $h(t) = \mathcal{T}\{\delta(t)\}$ is the output produced by an ideal unit impulse $\delta(t)$ under the model's zero-state condition. An impulse is a mathematical distribution concentrated at $t = 0$ with unit area ($\int_{-\infty}^{\infty} \delta(t)\,dt = 1$); it is not a finite pulse with an arbitrary peak. Because any well-behaved continuous input can be written via the sifting property as a weighted superposition of shifted impulses, applying linearity and time invariance yields the **convolution integral**:

$$
\begin{aligned}
u(t) &= \int_{-\infty}^{\infty} u(\tau)\,\delta(t - \tau)\,d\tau, \\
y(t) &= \mathcal{T}\{u(t)\} = \int_{-\infty}^{\infty} u(\tau)\,\mathcal{T}\{\delta(t - \tau)\}\,d\tau = \int_{-\infty}^{\infty} h(t - \tau)\,u(\tau)\,d\tau = (h * u)(t).
\end{aligned}
$$

The convolution integral is developed computationally in the next lesson; here the essential point is that $h(t)$ is a complete description of the zero-state input–output behavior of an LTI system.

The [MIT OpenCourseWare lecture on convolution](https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/resources/lecture-8-convolution/) develops this impulse-response connection. For a **causal** continuous-time system, the response cannot begin before an input is applied, so $h(t) = 0$ for $t < 0$. If a causal system has an absolutely integrable impulse response, it is **bounded-input/bounded-output (BIBO) stable**—every bounded input ($|u(t)| \le M_u < \infty$) produces a bounded output:

$$
h(t) = 0 \quad (t < 0), \qquad \int_{0}^{\infty} |h(\tau)|\,d\tau < \infty \implies |y(t)| \le M_u \int_{0}^{\infty} |h(\tau)|\,d\tau < \infty.
$$

A nondecaying impulse response can signal that this condition fails, while detailed stability criteria belong to later lessons.

An impulse response and a transfer function describe related aspects of the same zero-state model. The **transfer function** $G(s)$ is the unilateral Laplace transform of $h(t)$ within its region of convergence (ROC), turning time-domain convolution into frequency-domain multiplication:

$$
G(s) = \mathcal{L}\{h(t)\} = \int_{0^-}^{\infty} h(t)\,e^{-st}\,dt, \qquad Y(s) = G(s)\,U(s) \quad (\text{zero initial state}).
$$

The transform converts a linear constant-coefficient differential equation into algebra, making it direct to identify natural modes and steady-state gain. It does not erase the assumptions: if initial stored energy is nonzero, that additional zero-input natural response must be added separately.

## Derive the transfer function from a first-order equation

Consider a first-order LTI model with input $u(t)$ and output $y(t)$:

$$
\frac{dy(t)}{dt} + 2\,y(t) = 6\,u(t).
$$

Assume the coefficients stay fixed, the model is linear, and the initial output is zero ($y(0^-) = 0$) for the zero-state transfer-function calculation. Applying the Laplace derivative identity $\mathcal{L}\{dy/dt\} = sY(s) - y(0^-)$ with $y(0^-) = 0$ and solving algebraically gives

$$
\begin{aligned}
s\,Y(s) + 2\,Y(s) &= 6\,U(s), \\
(s + 2)\,Y(s) &= 6\,U(s), \\
G(s) &= \frac{Y(s)}{U(s)} = \frac{6}{s + 2}.
\end{aligned}
$$

The factor of $6$ is part of the input–output gain; dropping it would change the system being modeled.

The **pole** is the value of $s$ that makes the denominator zero. Setting $s + 2 = 0$ places the pole at $s = -2$. With time measured in seconds, its units are $\mathrm{s}^{-1}$ and its natural zero-input mode is proportional to $e^{-2t}$, matching the impulse response $h(t) = 6e^{-2t}$ for $t \ge 0$. That mode decays for positive time, consistent with a stable first-order response. Applying the same denominator check to $G(s) = \frac{1}{s + 4}$ places the pole at $s = -4$, which is the preserved pole-location question in this week's practice.

More generally, for a stable first-order model $\tau\,\frac{dy}{dt} + y = K\,u$ with time constant $\tau > 0$ and static gain $K$, transforming from rest gives the standard time-constant and pole forms:

$$
\begin{aligned}
(\tau s + 1)\,Y(s) &= K\,U(s), \\
G(s) &= \frac{K}{\tau s + 1} = \frac{K/\tau}{s + 1/\tau}, \\
s_{\mathrm{pole}} &= -\frac{1}{\tau}, \qquad G(0) = K, \qquad h(t) = \frac{K}{\tau}\,e^{-t/\tau} \quad (t \ge 0).
\end{aligned}
$$

The time constant $\tau$ has units of time and $s$ has units of inverse time, so the product $\tau s$ is dimensionless ($[\tau s] = \mathrm{s}\cdot\mathrm{s}^{-1} = 1$). A pole with a larger negative magnitude $|{-1/\tau}|$ corresponds to a faster exponential mode when the same time units and first-order model apply. Do not compare pole numbers expressed under different time-unit conventions without converting them.

## DC gain is a steady-state ratio

The **DC gain** is the transfer function evaluated at $s = 0$, when a finite steady state exists under a constant input and the system is stable. Setting the derivative to zero ($\frac{dy}{dt} = 0$) in $\frac{dy}{dt} + 2y = 6u$ yields the static balance directly, agreeing with $G(0)$:

$$
\begin{aligned}
0 + 2\,y_{\mathrm{ss}} &= 6\,u_{\mathrm{ss}} \implies \frac{y_{\mathrm{ss}}}{u_{\mathrm{ss}}} = \frac{6}{2} = 3, \\
G(0) &= \left.\frac{6}{s + 2}\right|_{s=0} = \frac{6}{0 + 2} = 3.
\end{aligned}
$$

This is the preserved DC-gain practice calculation. If the input and output use different physical units, the gain carries output-units per input-unit ($[G(0)] = [y]/[u]$); a numerical value of $3$ does not by itself mean a unitless gain.

This check is useful because it catches a common coefficient error. Writing $G(s) = \frac{6}{s + 2}$ and evaluating at $s = 0$ gives $3$; writing $\frac{1}{s + 2}$ would give $0.5$ and would not reproduce the original equation's steady-state balance. It also separates a pole question from a gain question: the denominator roots identify natural modes, while numerator and denominator together determine the zero-frequency input–output ratio.

## Read the model within its limits

The transfer function $G(s) = Y(s)/U(s)$ is a zero-state input–output description, not the full state of every physical system. When $y(0^-) \ne 0$, transforming $\frac{dy}{dt} + 2y = 6u$ keeps the initial-condition term explicitly, splitting the total output into a **zero-input response** and a **zero-state response**:

$$
\begin{aligned}
\bigl(s\,Y(s) - y(0^-)\bigr) + 2\,Y(s) &= 6\,U(s), \\
Y(s) &= \underbrace{\frac{y(0^-)}{s + 2}}_{Y_{\mathrm{zi}}(s)} + \underbrace{\frac{6}{s + 2}\,U(s)}_{Y_{\mathrm{zs}}(s)}, \\
y(t) &= y(0^-)\,e^{-2t} + \int_0^t 6\,e^{-2(t - \tau)}\,u(\tau)\,d\tau \qquad (t \ge 0).
\end{aligned}
$$

Thus a nonzero initial value contributes a zero-input response governed by the same pole $s = -2$ but not captured by $G(s)U(s)$ alone. A nonlinear sensor or a process whose parameters change with time may not have one fixed transfer function over the conditions of interest. The system boundary matters too: a transfer function for a sensor alone is not automatically the transfer function from the biological quantity of interest to a recorded voltage if the electrode, amplifier, and filter are omitted.

Pole locations help describe natural modes in a rational model, but a pole calculation is not a complete proof that a real apparatus is safe, correctly identified, or robust to delay and parameter variation. Numerator zeros can shape the response as well, and internal state behavior can require more information than an input–output ratio. Later units introduce final-value reasoning, frequency response, feedback stability, margins, sampling and controller implementation. Week 1 establishes the LTI and transfer-function language those analyses use; it does not tune a real controller or specify a sensor configuration.

When checking a calculation, start from the stated differential equation, keep its coefficients, state the zero-initial-condition assumption, and verify the DC result against the constant-input balance. Identify a pole by setting the denominator to zero, then interpret the sign only in the context of the continuous-time model and its time units. These steps connect the symbols to the model without mistaking a useful mathematical representation for a complete description of a changing physical process.
