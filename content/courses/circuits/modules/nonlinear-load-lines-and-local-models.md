# Nonlinear load lines and local circuit models

A linear port can be replaced by a Thevenin source over its stated operating domain. A nonlinear device needs a different first step: solve its operating point, then derive a local model if the perturbation is small enough. This original reading adds an ideal exponential junction to the existing nodal/port and amplifier material. All values are invented teaching parameters, not a measured device, component recommendation or hardware procedure.

## Stipulate a constitutive law and a network

Choose the ideal exponential junction law with positive current flowing from a source $V_S$ through a series resistance $R$ into the positive diode terminal ($V_D$):

$$
\begin{aligned}
I(V_D) &= I_S\left(\exp\!\left(\frac{V_D}{V_T}\right) - 1\right), \\
V_S &= V_D + R I \qquad (\text{series load line}),
\end{aligned}
$$

where $I_S > 0$ and $V_T > 0$ are stipulated positive model coefficients; this exercise does not infer their values from a real temperature or physical junction. Eliminating $I$ combines the device law and load line into a single scalar residual equation for the nonlinear operating point:

$$
F(V_D) = V_D + R I_S\left(\exp\!\left(\frac{V_D}{V_T}\right) - 1\right) - V_S = 0.
$$

For any positive source $V_S > 0$, evaluating the endpoints and derivative proves existence and uniqueness of a single root on the open interval $(0, V_S)$:

$$
\begin{aligned}
F(0) &= -V_S < 0, \qquad F(V_S) = R I_S\left(\exp\!\left(\frac{V_S}{V_T}\right) - 1\right) > 0, \\
F'(V_D) &= 1 + \frac{R I_S}{V_T}\exp\!\left(\frac{V_D}{V_T}\right) > 1 > 0 \quad \forall\,V_D \in \mathbb{R}.
\end{aligned}
$$

Because $F$ is strictly increasing and changes sign across $(0, V_S)$, a bracketed solver (such as bisection) preserves this admissible interval. Newton's iteration $V_D^{(k+1)} = V_D^{(k)} - F(V_D^{(k)})/F'(V_D^{(k)})$ converges rapidly once nearby, but a small update step or an optimizer success flag never substitutes for checking the original voltage and device residuals directly.

A piecewise constant-drop approximation is a different constitutive model, not the same equation with fewer displayed digits. Its usefulness depends on the intended accuracy and operating range. The stipulated exponential model also omits reverse breakdown, junction capacitance, self-heating and other real effects. An algebraic solution outside a model's intended range is not validation of those omissions.

## Worked forward point

Use $V_S = 2\,\mathrm{V}$, $R = 1000\,\Omega$, $I_S = 10^{-12}\,\mathrm{A}$ and $V_T = 0.025\,\mathrm{V}$. Solving $F(V_D) = 0$ numerically and verifying the KVL and exponential residuals independently gives

$$
\begin{aligned}
V_D &\approx 0.52775142\,\mathrm{V}, \qquad I = I_S\left(\exp\!\left(\frac{V_D}{V_T}\right) - 1\right) \approx 1.47224858\,\mathrm{mA}, \\
V_D + R I &\approx 0.52775142\,\mathrm{V} + (1000\,\Omega)(1.47224858 \times 10^{-3}\,\mathrm{A}) = 2.00000000\,\mathrm{V} = V_S.
\end{aligned}
$$

Always verify the exponential device current independently rather than obtaining both currents by the same load-line subtraction.

The static DC chord ratio $R_{\mathrm{DC}} = V_D/I$ is completely different from the local incremental (dynamic) resistance $r_d$, which is the reciprocal slope of $I(V_D)$ at the bias point:

$$
\begin{aligned}
R_{\mathrm{DC}} &= \frac{V_D}{I} \approx \frac{0.52775142\,\mathrm{V}}{1.47224858\,\mathrm{mA}} \approx 358\,\Omega, \\
r_d &= \left(\frac{dI}{dV_D}\right)^{-1} = \left(\frac{I_S}{V_T}\exp\!\left(\frac{V_D}{V_T}\right)\right)^{-1} = \frac{V_T}{I + I_S} \approx \frac{0.025\,\mathrm{V}}{1.47224858\,\mathrm{mA}} \approx 16.9808\,\Omega.
\end{aligned}
$$

These two quantities answer different questions: $R_{\mathrm{DC}} \approx 358\,\Omega$ is a ratio of finite bias values, whereas $r_d \approx 16.9808\,\Omega$ relates small increments $(\Delta V_D, \Delta I)$ near that bias point. A nonlinear device cannot generally be replaced by one bias-independent resistor across every signal or source level.

## Derive a source-to-device sensitivity

Differentiate both the load line and the exponential device law at the operating point: $dV_S = dV_D + R\,dI$ and $dV_D = r_d\,dI$. Eliminating $dI$ (and then $dV_D$) produces the incremental voltage-divider transfer and transconductance:

$$
\begin{aligned}
dV_S &= dV_D + R\,\frac{dV_D}{r_d} = \left(1 + \frac{R}{r_d}\right) dV_D, \\
\frac{dV_D}{dV_S} &= \frac{r_d}{R + r_d}, \qquad \frac{dI}{dV_S} = \frac{1}{R + r_d}.
\end{aligned}
$$

The series resistance $R$ participates directly in the incremental transfer; $r_d$ alone is not the complete circuit. This local result assumes the same constitutive law and topology without an added dynamic state. Junction capacitance would require a frequency-dependent small-signal impedance model with additional assumptions.

For a finite mathematical source perturbation $\Delta V_S$, Taylor's theorem predicts

$$
\Delta V_D = \frac{r_d}{R + r_d}\,\Delta V_S + \mathcal{O}\!\bigl((\Delta V_S)^2\bigr),
$$

so comparing the linear prediction against a re-solved nonlinear point reveals curvature: halving $\Delta V_S$ reduces the absolute linearization error by roughly a factor of four. Record the sign, absolute linearization error and error scaling under halving. Do not infer a universal allowable signal amplitude from one successful perturbation; model curvature and intended tolerance determine the valid neighborhood.

## Distinct rehearsal and power ledger

Choose a separate rehearsal operating point by prescribing bias current $I = 2\,\mathrm{mA}$ with $R = 500\,\Omega$, $I_S = 10^{-12}\,\mathrm{A}$ and $V_T = 0.025\,\mathrm{V}$. Inverting the exponential law analytically gives the diode voltage, required source voltage, exact incremental resistance (retaining $I + I_S$), and incremental transfer:

$$
\begin{aligned}
V_D &= V_T \ln\!\left(1 + \frac{I}{I_S}\right) = 0.025\ln(1 + 2 \times 10^9)\,\mathrm{V} \approx 0.53541032\,\mathrm{V}, \\
V_S &= V_D + R I \approx 0.53541032\,\mathrm{V} + (500\,\Omega)(0.002\,\mathrm{A}) \approx 1.53541032\,\mathrm{V}, \\
r_d &= \frac{V_T}{I + I_S} \approx 12.5\,\Omega, \qquad
\frac{dV_D}{dV_S} = \frac{r_d}{R + r_d} \approx \frac{12.5}{512.5} \approx 0.02439024.
\end{aligned}
$$

These constructed values define a distinct mathematical point, not another measurement of the worked device. Keep unrounded values for subsequent checks. Multiplying the load-line equation $V_S = V_D + R I$ by $I$ closes the DC power ledger across the diode, resistor and source:

$$
\begin{aligned}
P_D &= V_D I \approx (0.53541032\,\mathrm{V})(2\,\mathrm{mA}) \approx 1.07082065\,\mathrm{mW}, \\
P_R &= R I^2 = (500\,\Omega)(2\,\mathrm{mA})^2 = 2\,\mathrm{mW}, \\
P_S &= V_S I = V_D I + R I^2 \approx 3.07082065\,\mathrm{mW}.
\end{aligned}
$$

The identity $V_S I = V_D I + R I^2$ follows from the original voltage equation alone and is therefore an independent ledger from the device's exponential residual: a wrong device law can still close a network power sum at a chosen $(V_D, I)$ pair. Preserve both checks and the constitutive assumptions.

## Limits and connection to a circuits course

A local small-signal model does not provide a global Thevenin equivalent of the nonlinear junction. Reverse current in the stipulated law tends toward a small constant ($-I_S$) rather than describing real avalanche or Zener breakdown, and no dynamic transient is included. Keep voltage/current references and the valid neighborhood visible in any report.

[MIT OCW 6.002 Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) places nonlinear resistors and small-signal analysis in lectures 6–7 before analog amplifiers. It is a link-only scope comparator. All explanations and cases here are original and AI-assisted; no source circuit drawing, problem or measured data is imported. Device physics, broad semiconductor behavior, actual specifications and qualified review remain outside this selected model. The course stays partial and unreviewed.
