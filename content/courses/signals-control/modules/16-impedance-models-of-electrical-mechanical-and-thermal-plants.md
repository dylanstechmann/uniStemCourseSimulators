# From components to transfer functions: impedance models of electrical, mechanical and thermal plants

The earlier lessons began from a model that was simply given: a first-order lag for the incubator and the standard second-order form for a sensor that rings. This lesson derives such models from the physical components. Each element is described by its **impedance**, the ratio of an effort to a flow in the Laplace domain, and the elements combine by the same rules whether they are resistors and capacitors, springs and dampers, or chamber walls and air. The transfer function then follows by algebra, and the component values give the time constants, natural frequencies and damping ratios directly. All components and numbers are synthetic.

The [MIT OCW 2.004 Dynamics and Control II (Spring 2008) calendar](https://www.ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/calendar/) gives component modeling a long block, lectures 5–16, from the impedance of electrical components to mechanical, rotational and two-port systems, before it turns to system responses. This lesson gives a compact version of its electrical and translational-mechanical impedance lectures (5–7 and 9–10), adds thermal elements for the course's incubator, and sits beside the local second-order lesson so that the response measures are already available. It uses 2.004 as a scope comparator only and reproduces no MIT material. Circuit fundamentals themselves belong to the Circuits & Instrumentation course.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write the Laplace-domain impedances of resistors, capacitors and inductors and of dampers, springs and masses, and combine elements that share a flow or an effort.
2. Derive a transfer function by impedance division or a force balance, read its time constant, natural frequency and damping ratio from component values, and check it at $s = 0$, at large $s$ and by units.
3. Represent a thermal or mechanical plant by an electrical analog and explain why a passive thermal network cannot ring on its own.

## Impedance: effort over flow

In every lumped physical domain, the Laplace-domain **impedance** $Z(s)$ is the zero-initial-condition ratio of generalized effort to generalized flow.

For an **electrical element**, effort is voltage $V(s)$ and flow is current $I(s)$, giving the three passive element impedances:

$$
\begin{aligned}
\text{Resistor:} &\quad v = R i \implies Z_R(s) = \frac{V(s)}{I(s)} = \mathbf{R}, \\
\text{Capacitor:} &\quad i = C\,\frac{dv}{dt} \implies V(s) = \frac{I(s)}{sC} \implies Z_C(s) = \mathbf{\frac{1}{sC}}, \\
\text{Inductor:} &\quad v = L\,\frac{di}{dt} \implies V(s) = sL\,I(s) \implies Z_L(s) = \mathbf{sL}.
\end{aligned}
$$

Elements carrying the same current (in series) add their impedances ($Z_{\mathrm{ser}} = \sum Z_i$); elements sharing the same voltage (in parallel) add their admittances ($Z_{\mathrm{par}}^{-1} = \sum Z_i^{-1}$). The asymptotic limits provide instant physical checks: as $s \to 0$ (DC steady state), $Z_C \to \infty$ (open circuit) and $Z_L \to 0$ (short circuit); as $|s| \to \infty$, those roles reverse.

For **translational mechanics**, effort is force $F(s)$ and flow is velocity $V(s) = sX(s)$ (measured relative to inertial ground for a mass):

$$
\begin{aligned}
\text{Damper:} &\quad f = b v \implies Z_b(s) = \frac{F(s)}{V(s)} = \mathbf{b}, \\
\text{Spring:} &\quad f = k x,\; X(s) = \frac{V(s)}{s} \implies Z_k(s) = \mathbf{\frac{k}{s}}, \\
\text{Mass:} &\quad f = m\,\frac{dv}{dt} \implies Z_m(s) = \mathbf{ms}.
\end{aligned}
$$

Elements attached to the same moving node share its velocity $V(s)$, and the applied force balances the sum of their resisting forces, so their mechanical impedances add just like electrical elements in series. This defines the **force–voltage analogy**:

$$
F \leftrightarrow V, \qquad v \leftrightarrow I, \qquad b \leftrightarrow R, \qquad m \leftrightarrow L, \qquad \frac{1}{k} \leftrightarrow C \quad \left(C = \frac{1}{k}\right).
$$

Elements sharing a velocity correspond to series electrical elements sharing a current. The fluid-filled catheter of the second-order lesson is the hydraulic counterpart: fluid-column inertia plays the role of mass, tubing and diaphragm compliance play the spring, and viscous friction plays the damper.

For **lumped heat flow**, effort is temperature difference $\Delta T(s)$ (in $\mathrm{K}$) and flow is heat rate $Q(s)$ (in $\mathrm{W}$):

$$
\text{Thermal resistance: } q = \frac{\Delta T}{R_{\mathrm{th}}} \implies Z_{R,\mathrm{th}} = R_{\mathrm{th}}\;\left(\frac{\mathrm{K}}{\mathrm{W}}\right), \qquad
\text{Thermal capacitance: } q = C_{\mathrm{th}}\,\frac{dT}{dt} \implies Z_{C,\mathrm{th}} = \frac{1}{s C_{\mathrm{th}}}\;\left(C_{\mathrm{th}} \text{ in } \frac{\mathrm{J}}{\mathrm{K}}\right).
$$

There is no thermal counterpart to a mass or an inductor, because heat has no inertia.

## Transfer functions by impedance division

When the output is the effort across one element of a series chain, the transfer function equals that element's impedance divided by the total series impedance.

For an **RC low-pass filter** with output across the capacitor:

$$
\frac{V_{\mathrm{out}}(s)}{V_{\mathrm{in}}(s)} = \frac{Z_C(s)}{Z_R(s) + Z_C(s)} = \frac{\dfrac{1}{sC}}{R + \dfrac{1}{sC}} = \frac{1}{RCs + 1}, \qquad \tau = RC.
$$

With $R = 10\,\mathrm{k\Omega}$ and $C = 10\,\mu\mathrm{F}$, $\tau = (10 \times 10^3)(10 \times 10^{-6}) = 0.1\,\mathrm{s}$ and the corner frequency is $\omega_c = 1/\tau = 10\,\mathrm{rad/s}$, or $f_c = 1/(2\pi \times 0.1) = 1.59\,\mathrm{Hz}$. The limits agree: at $s = 0$ the gain is $1$ (open-circuit capacitor draws no current), and as $|s| \to \infty$ the gain decays toward $0$ (capacitor shorts the output).

For a **series RLC circuit** with output across the capacitor, impedance division and matching to the canonical second-order denominator give

$$
\begin{aligned}
\frac{V_{\mathrm{out}}(s)}{V_{\mathrm{in}}(s)} &= \frac{\dfrac{1}{sC}}{sL + R + \dfrac{1}{sC}} = \frac{1}{LC s^2 + RC s + 1} = \frac{\dfrac{1}{LC}}{s^2 + \dfrac{R}{L}s + \dfrac{1}{LC}}, \\
\omega_n &= \frac{1}{\sqrt{LC}}, \qquad \zeta = \frac{R}{2}\sqrt{\frac{C}{L}}.
\end{aligned}
$$

With $L = 10\,\mathrm{mH}$, $C = 1\,\mu\mathrm{F}$, and $R = 50\,\Omega$:

$$
\omega_n = \frac{1}{\sqrt{(10 \times 10^{-3})(1 \times 10^{-6})}} = 10{,}000\,\mathrm{rad/s}, \qquad \zeta = \frac{50}{2}\sqrt{\frac{1 \times 10^{-6}}{10 \times 10^{-3}}} = 0.25.
$$

For a **mass–spring–damper** driven by external force $F(s)$ with spring and damper tied to ground, all three elements share velocity $V(s) = sX(s)$, so $F(s) = (ms + b + k/s)V(s) = (ms^2 + bs + k)X(s)$:

$$
\begin{aligned}
\frac{X(s)}{F(s)} &= \frac{1}{ms^2 + bs + k} = \frac{1/k}{(m/k)s^2 + (b/k)s + 1}, \\
\omega_n &= \sqrt{\frac{k}{m}}, \qquad \zeta = \frac{b}{2\sqrt{km}}, \qquad \left.\frac{X}{F}\right|_{s=0} = \frac{1}{k}.
\end{aligned}
$$

With $m = 2\,\mathrm{kg}$, $k = 800\,\mathrm{N/m}$, and $b = 16\,\mathrm{N\cdot s/m}$, we obtain $\omega_n = \sqrt{800/2} = 20\,\mathrm{rad/s}$, $\zeta = 16/(2\sqrt{1600}) = 0.2$, and static deflection $1/800 = 0.00125\,\mathrm{m/N} = 1.25\,\mathrm{mm/N}$. Under the force–voltage analogy ($L = m$, $R = b$, $C = 1/k$), this matches the series RLC denominator identically, with capacitor voltage $V_C = \frac{1}{C}\int i\,dt$ playing the role of spring force $kx$.

## The incubator as a thermal RC circuit

Model a well-mixed chamber as a single thermal capacitance $C_{\mathrm{th}}$ heated by power $u(t)$ and losing heat to ambient temperature $T_{\mathrm{room}}$ through thermal resistance $R_{\mathrm{th}}$. Writing the energy balance in terms of the temperature rise $\Delta T = T - T_{\mathrm{room}}$ and taking the zero-state Laplace transform yields

$$
\begin{aligned}
C_{\mathrm{th}}\,\frac{d(\Delta T)}{dt} &= u - \frac{\Delta T}{R_{\mathrm{th}}} \implies \left(C_{\mathrm{th}} s + \frac{1}{R_{\mathrm{th}}}\right)\Delta T(s) = U(s), \\
\frac{\Delta T(s)}{U(s)} &= \frac{R_{\mathrm{th}}}{R_{\mathrm{th}} C_{\mathrm{th}} s + 1}, \qquad K = R_{\mathrm{th}}, \qquad \tau = R_{\mathrm{th}} C_{\mathrm{th}}.
\end{aligned}
$$

The DC gain is the thermal resistance $R_{\mathrm{th}}$ and the time constant is $R_{\mathrm{th}} C_{\mathrm{th}}$. Matching the incubator of the Laplace lesson ($K = 0.5\,^\circ\mathrm{C/W}$, $\tau = 10\,\mathrm{min} = 600\,\mathrm{s}$) identifies its lumped physical parameters:

$$
R_{\mathrm{th}} = 0.5\,\mathrm{K/W}, \qquad C_{\mathrm{th}} = \frac{\tau}{R_{\mathrm{th}}} = \frac{600\,\mathrm{s}}{0.5\,\mathrm{K/W}} = 1{,}200\,\mathrm{J/K}.
$$

The component model directly predicts design sensitivities: improving insulation increases $R_{\mathrm{th}}$ and therefore raises **both** DC gain $K$ and time constant $\tau$, whereas adding thermal mass increases $C_{\mathrm{th}}$ and raises **only** $\tau$.

Adding a heater block, chamber wall, or sensor introduces additional thermal capacitances connected by thermal resistances. In general, an $N$-node passive lumped thermal network obeys $\mathbf{C}_{\mathrm{th}}\dot{\mathbf{T}} = -\mathbf{G}_{\mathrm{th}}\mathbf{T} + \mathbf{u}$, where $\mathbf{C}_{\mathrm{th}} > 0$ is diagonal positive definite and $\mathbf{G}_{\mathrm{th}} > 0$ is symmetric positive definite (heat flows strictly from hot to cold, with grounded ambient loss). Similarity transformation by $\mathbf{C}_{\mathrm{th}}^{1/2}$ converts $-\mathbf{C}_{\mathrm{th}}^{-1}\mathbf{G}_{\mathrm{th}}$ into the real symmetric negative-definite matrix $-\mathbf{C}_{\mathrm{th}}^{-1/2}\mathbf{G}_{\mathrm{th}}\mathbf{C}_{\mathrm{th}}^{-1/2}$, whose eigenvalues are **strictly real and negative**. Consequently, a passive thermal network has no complex poles and cannot ring on its own—a step in heater power causes every node temperature to rise monotonically without overshoot. Any temperature overshoot observed in an incubator arises from closed-loop feedback, not from intrinsic oscillation of the passive plant.

## Checking a derived model

Four rapid sanity checks catch most modeling errors:

1. **Static limit ($s = 0$):** confirm that the transfer function reduces to the known steady behavior—$1/k$ for a spring, $1$ for an unloaded RC divider, or $R_{\mathrm{th}}$ for a thermal chamber.
2. **High-frequency limit ($|s| \to \infty$):** confirm that the leading denominator term belongs to the element dominating rapid motion, such as inertia in $X/F \approx 1/(ms^2)$.
3. **Dimensional homogeneity:** every summed term in a denominator must share identical units—for example $[ms^2] = \mathrm{kg\cdot s^{-2}} = \mathrm{N/m}$, $[bs] = (\mathrm{N\cdot s/m})\cdot\mathrm{s}^{-1} = \mathrm{N/m}$, and $[k] = \mathrm{N/m}$.
4. **System order:** the degree of the denominator ordinarily equals the number of independent energy-storage elements (capacitors, inductors, masses, springs, thermal capacitances).

## Common mistakes

- Writing a capacitor's impedance as $sC$ or a spring's as $ks$, instead of $1/(sC)$ and $k/s$.
- Mapping a spring to a capacitor with $C = k$ instead of $C = 1/k$ in the force–voltage analogy.
- Putting the total series impedance in the numerator of an impedance divider.
- Expecting a passive thermal model to overshoot after a heater step.
- Mixing metric prefixes and time units, such as $\mathrm{k\Omega}$ with $\mu\mathrm{F}$, or minutes with seconds.

## Worked example

**Problem.** A synthetic sensor mount is modeled as a mass on a spring with damping: $m = 0.5\,\mathrm{kg}$, $k = 50\,\mathrm{N/m}$ and $b = 3\,\mathrm{N\cdot s/m}$. Find $X(s)/F(s)$, the static deflection per newton, $\omega_n$, $\zeta$, the step overshoot and the electrical analog.

**Step 1: transfer function.**

$$
\frac{X(s)}{F(s)} = \frac{1}{0.5 s^2 + 3 s + 50}.
$$

**Step 2: static gain.** Evaluating at $s = 0$:

$$
\left.\frac{X}{F}\right|_{s=0} = \frac{1}{50\,\mathrm{N/m}} = 0.02\,\mathrm{m/N} = \mathbf{20\,\mathrm{mm/N}}.
$$

**Step 3: natural frequency and damping ratio.**

$$
\omega_n = \sqrt{\frac{k}{m}} = \sqrt{\frac{50}{0.5}} = \mathbf{10\,\mathrm{rad/s}}, \qquad \zeta = \frac{b}{2\sqrt{km}} = \frac{3}{2\sqrt{50 \times 0.5}} = \frac{3}{10} = \mathbf{0.3}.
$$

**Step 4: step overshoot.** Using the underdamped second-order formula from this week's companion lesson:

$$
M_p = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right) = \exp\!\left(-\frac{0.3\pi}{\sqrt{0.91}}\right) = \exp(-0.988) \approx \mathbf{37.2\%}.
$$

**Step 5: electrical analog.** Under the force–voltage analogy, the mount maps to a series RLC circuit with $L = 0.5\,\mathrm{H}$, $R = 3\,\Omega$, and $C = 1/k = 1/50 = 0.02\,\mathrm{F}$. Its characteristic denominator $LCs^2 + RCs + 1 = 0.01s^2 + 0.06s + 1$ is simply $(0.5s^2 + 3s + 50)/50$, so the circuit and mechanical mount share the exact same poles.

## Limits of this lesson

All components and numbers are synthetic. The models are ideal, linear and lumped, start at rest, and ignore friction nonlinearity, saturation, distributed effects such as waves and conduction delay, and the dependence of parameters on temperature. Rotational systems, gears and other two-port elements, motors, operational amplifiers and parameter estimation from data, all part of 2.004's modeling block, are not covered here; the virtual lab fits a first-order model from step data. Nothing here is a design, a component choice or a statement about any real device.
