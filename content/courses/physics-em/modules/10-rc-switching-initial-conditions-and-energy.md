# RC switching, initial conditions and energy

## Learning objectives

1. Solve a first-order RC transition with a specified initial capacitor voltage.
2. Balance source work, capacitor energy and resistor dissipation.
3. Distinguish circuit time constants from biological or observation-model parameters.

## The state before the event matters

An ideal capacitor stores charge $Q = C V_C$ and electrostatic energy $U_C = \frac{1}{2}C V_C^2$. Under the passive sign convention, its terminal current is $i(t) = C\,dV_C/dt$. With finite current through a finite resistance, capacitor voltage cannot jump instantaneously ($V_C(0^+) = V_C(0^-)$); a step jump would require an impulsive current outside that finite-current assumption. A switch can change the governing differential equation at $t = 0$, while the pre-switching stored voltage remains part of the solution.

Consider a synthetic series network with ideal source $V_s = 3.0\,\mathrm{V}$, resistance $R = 200\,\mathrm{k}\Omega$, capacitance $C = 0.50\,\mu\mathrm{F}$, and initial state $V_C(0) = V_0 = 1.0\,\mathrm{V}$. Writing KVL and integrating the separable first-order ODE from $(0, V_0)$ to $(t, V_C(t))$ yields

$$
\begin{aligned}
C\,\frac{dV_C}{dt} &= \frac{V_s - V_C}{R}, \qquad \tau = R C = \left(2.0 \times 10^5\,\Omega\right)\left(0.50 \times 10^{-6}\,\mathrm{F}\right) = 0.10\,\mathrm{s}, \\
\int_{V_0}^{V_C(t)} \frac{dV'}{V_s - V'} &= \int_0^t \frac{dt'}{\tau} \implies V_C(t) = V_s + (V_0 - V_s)\,e^{-t/\tau}, \\
i(t) &= C\,\frac{dV_C}{dt} = \frac{V_s - V_0}{R}\,e^{-t/\tau} \qquad (t \ge 0).
\end{aligned}
$$

Substituting the synthetic values gives the explicit voltage trajectory, initial current, and one-time-constant voltage:

$$
\begin{aligned}
V_C(t) &= 3.0 - 2.0\,e^{-t / 0.10\,\mathrm{s}}\,\mathrm{V}, \\
i(0^+) &= \frac{3.0\,\mathrm{V} - 1.0\,\mathrm{V}}{200\,\mathrm{k}\Omega} = 10\,\mu\mathrm{A}, \\
V_C(0.10\,\mathrm{s}) &= 3.0 - \frac{2.0}{e} \approx 2.264241\,\mathrm{V}.
\end{aligned}
$$

The factor $1 - e^{-1} \approx 0.632$ describes the completed fraction of the *transition* from $V_0 = 1.0\,\mathrm{V}$ to $V_s = 3.0\,\mathrm{V}$, not automatically $63\%$ of $V_s$. Because $V_0 > 0$, calling $V_C(\tau)$ "$63\%$ of final" ($0.632 \times 3.0 = 1.90\,\mathrm{V}$) would be wrong.

## A transition can go downward

If $V_0 > V_s$, the exact same formula $V_C(t) = V_s + (V_0 - V_s)e^{-t/\tau}$ predicts a downward transition with negative current $i(t) = \frac{V_s - V_0}{R}e^{-t/\tau} < 0$ opposite the reference charging direction. A negative current is fully compatible with the passive sign convention; the ideal source model absorbs returned energy when $V_s i < 0$, whereas a real power supply may not sink reverse current.

For a separate passive discharge through $R$ with the source replaced by a $0\,\mathrm{V}$ short, $V_C(t) = V_0 e^{-t/(RC)}$. The resistor's power $p_R(t) = i(t)^2 R$ remains nonnegative regardless of current sign, and integrating $p_R(t)$ over $[0, \infty)$ equals the full initial stored energy $\frac{1}{2}CV_0^2$ when no other storage or transfer path exists.

Changing $R$ alters the transition speed without changing the steady voltage in an unloaded series RC branch. Adding a parallel load resistance $R_{\mathrm{in}}$ across the capacitor changes *both* the steady voltage and the time constant, because the capacitor now sees the Thevenin equivalent resistance of the suppressed-source network:

$$
V_{\infty} = V_s\,\frac{R_{\mathrm{in}}}{R + R_{\mathrm{in}}},
\qquad
\tau_{\mathrm{eff}} = (R \parallel R_{\mathrm{in}})\,C = \frac{R R_{\mathrm{in}}}{R + R_{\mathrm{in}}}\,C.
$$

## Source work is not just stored energy

For the constructed upward transition from $V_0 = 1.0\,\mathrm{V}$ to $V_s = 3.0\,\mathrm{V}$, compute the initial energy, final energy, transferred charge, source work, and integrated Joule heat independently:

$$
\begin{aligned}
U_0 &= \frac{1}{2}C V_0^2 = \frac{1}{2}(0.50\,\mu\mathrm{F})(1.0\,\mathrm{V})^2 = 0.25\,\mu\mathrm{J}, \\
U_f &= \frac{1}{2}C V_s^2 = \frac{1}{2}(0.50\,\mu\mathrm{F})(3.0\,\mathrm{V})^2 = 2.25\,\mu\mathrm{J}, \\
\Delta U_C &= U_f - U_0 = 2.00\,\mu\mathrm{J}, \\
\Delta Q &= C(V_s - V_0) = (0.50\,\mu\mathrm{F})(2.0\,\mathrm{V}) = 1.00\,\mu\mathrm{C}, \\
W_{\mathrm{source}} &= V_s\,\Delta Q = (3.0\,\mathrm{V})(1.00\,\mu\mathrm{C}) = 3.00\,\mu\mathrm{J}.
\end{aligned}
$$

Evaluating the total resistor dissipation by direct time integration of $i(t)^2 R$ shows explicitly why $R$ cancels from the complete-transition heat:

$$
\begin{aligned}
E_R &= \int_0^{\infty} i(t)^2 R\,dt
= \int_0^{\infty} \frac{(V_s - V_0)^2}{R}\,e^{-2t/(RC)}\,dt \\
&= \frac{(V_s - V_0)^2}{R}\left(\frac{R C}{2}\right)
= \frac{1}{2}C(V_s - V_0)^2 = \frac{1}{2}(0.50\,\mu\mathrm{F})(2.0\,\mathrm{V})^2 = 1.00\,\mu\mathrm{J}.
\end{aligned}
$$

Thus $W_{\mathrm{source}} = 3.00\,\mu\mathrm{J}$ splits exactly into $\Delta U_C = 2.00\,\mu\mathrm{J}$ stored plus $E_R = 1.00\,\mu\mathrm{J}$ dissipated. Notice that $\Delta U_C$ and $E_R$ are NOT equal whenever $V_0 \ne 0$: here $2.00\,\mu\mathrm{J}$ is stored while $1.00\,\mu\mathrm{J}$ becomes heat. Resistance sets *how fast* heat is released, not its complete-transition total in this ideal single-step loop; that cancellation does not extend automatically to finite-time windows, multi-step drives, or inductive recovery circuits.

Multiplying the loop equation $V_s = V_C + i R$ by $i(t) = C\,dV_C/dt$ yields the instantaneous power identity:

$$
V_s\,i(t) = V_C(t)\,i(t) + i(t)^2 R = \frac{d}{dt}\!\left(\frac{1}{2}C V_C^2\right) + i(t)^2 R.
$$

Integrating all three terms numerically over any finite window $[0, T]$ provides an independent check on both the analytic trajectory and every sign convention.

## Time constant extraction

When the initial value $V_0$ and final value $V_f$ are independently known, normalizing the remaining distance to equilibrium isolates the single exponential decay:

$$
\frac{V_f - V_C(t)}{V_f - V_0} = e^{-t/\tau}
\implies
\ln\!\left(\frac{V_f - V_C(t)}{V_f - V_0}\right) = -\frac{t}{\tau}.
$$

An additive reporting offset $b$ must be removed consistently; confusing raw uncalibrated readings with physical voltages biases a fitted $\tau$. A shared constant multiplicative gain $g$ cancels in the normalized ratio only when $b$ has already been accounted for.

A single fitted time constant $\tau$ constrains only an effective product of resistance and capacitance, never $R$ and $C$ separately. Independent resistance information or a controlled load perturbation is needed to disentangle them. Likewise, observing a slower trace does not automatically prove a slower biological process when source and instrument impedances remain uncharacterized.

The preserved membrane lesson introduces an effective capacitance/resistance model, but these circuit examples do not identify a real membrane's conductances or validate their constancy. Real membranes exhibit nonlinear, voltage-dependent, and multi-exponential dynamics; a clean single exponential is compatible with a restricted model without ruling out richer mechanisms.

## Worked example

Begin with $V_0 = 1.0\,\mathrm{V}$ rather than a default zero state. Use $\tau = R C = 0.10\,\mathrm{s}$ and step amplitude $V_s - V_0 = 2.0\,\mathrm{V}$ to compute $V_C(0.10\,\mathrm{s}) = 3 - 2/e \approx 2.264241\,\mathrm{V}$ and $i(0^+) = 10\,\mu\mathrm{A}$. Independently calculate $U_0 = 0.25\,\mu\mathrm{J}$, $U_f = 2.25\,\mu\mathrm{J}$, $\Delta Q = 1.00\,\mu\mathrm{C}$, $W_{\mathrm{source}} = 3.00\,\mu\mathrm{J}$, and $E_R = 1.00\,\mu\mathrm{J}$, verifying $3.00\,\mu\mathrm{J} = 2.00\,\mu\mathrm{J} + 1.00\,\mu\mathrm{J}$ and cross-checking against a numerical ODE integral.

## Common mistakes

Do not reset capacitor voltage to zero merely because a switch moves. Do not apply a $63\%$ slogan blindly to a nonzero initial state, identify $\tau$ as capacitance alone, or equate source work $W_{\mathrm{source}}$ with stored-energy change $\Delta U_C$. The resistance seen by a capacitor depends on all connected branches and source conditions.

## Limits of this lesson

All voltages, component values, and switching events are synthetic mathematical conditions. The model supplies no apparatus operation, patient connection, or biological recommendation. Ideal switching, constant components, and one exponential do not validate a real sensor or membrane. Original instruction has substantial AI assistance. Workload, accessibility, and subject-matter review remain absent; the course stays partial, unreviewed and formative-only.
