# SDOF Undamped and Viscously Damped Free Mechanical Vibrations

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Equation of Motion, Natural Frequency, and Static Deflection

A single-degree-of-freedom (SDOF) mechanical oscillator models an effective mass $m$ (or pivot inertia $I_O$) coupled to a linear elastic restoring element ($k$ or torsional $k_\theta$) and a linear viscous dashpot ($c$ or $c_\theta$). Measuring displacement $x$ from the **static equilibrium position** cancels constant gravity $mg$ against static spring preload $k\delta_{\text{st}}$, yielding the homogeneous linear second-order ODE:

$$m\ddot{x} + c\dot{x} + k x = 0 \iff \ddot{x} + 2\zeta\omega_n\dot{x} + \omega_n^2 x = 0.$$

Here the **undamped circular natural frequency** $\omega_n$ and cyclic frequency $f_n$ are:

$$\omega_n = \sqrt{\frac{k}{m}} = \sqrt{\frac{g}{\delta_{\text{st}}}} \quad [\text{rad/s}], \qquad f_n = \frac{\omega_n}{2\pi} \quad [\text{Hz}], \qquad T_n = \frac{2\pi}{\omega_n} \quad [\text{s}],$$

and for a torsional system $\omega_n = \sqrt{k_\theta / I_O}$. The dimensionless **damping ratio** $\zeta$ compares actual damping $c$ against critical damping $c_c = 2\sqrt{m k} = 2 m \omega_n$:

$$\zeta = \frac{c}{c_c} = \frac{c}{2\sqrt{m k}}.$$

## 2. Underdamped, Critically Damped, and Overdamped Regimes

Substituting $x(t) = e^{s t}$ gives characteristic roots $s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$, partitioning free response into three regimes:
- **Underdamped ($0 \le \zeta < 1$):** Complex conjugate roots produce decaying oscillation at the **damped natural frequency** $\omega_d = \omega_n\sqrt{1 - \zeta^2}$ (period $T_d = 2\pi/\omega_d > T_n$):
  $$x(t) = e^{-\zeta\omega_n t}\left[x_0\cos(\omega_d t) + \frac{\dot{x}_0 + \zeta\omega_n x_0}{\omega_d}\sin(\omega_d t)\right].$$
- **Critically damped ($\zeta = 1$):** Repeated roots $s = -\omega_n$ give $x(t) = (A + B t)e^{-\omega_n t}$, returning a displaced mass to equilibrium in the fastest non-oscillatory time without overshoot.
- **Overdamped ($\zeta > 1$):** Two distinct negative real roots produce slow exponential decay without oscillation.

## 3. Logarithmic Decrement for Experimental Damping Extraction

Because direct dashpot coefficients $c$ are rarely known directly, $\zeta$ is commonly inferred from consecutive positive free-decay peaks $x_0, x_1, \dots, x_n$ separated by $n$ damped periods $n T_d$. Defining the **logarithmic decrement** $\delta$:

$$\delta = \frac{1}{n}\ln\left(\frac{x_0}{x_n}\right) = \zeta\omega_n T_d = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}},$$

and inverting exactly for $\zeta$ yields:

$$\zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}.$$

For light damping ($\zeta \ll 1$), $\delta \approx 2\pi\zeta$ provides a rapid first estimate, though the exact square-root formula should be retained whenever $\zeta > 0.10$.

## 4. Worked Example: Free-Decay Damping Identification

Suppose an SDOF instrument table ($m = 6.00\text{ kg}$, $k = 2400\text{ N/m}$) undergoes a free-decay test whose initial peak is $x_0 = 16.0\text{ mm}$ and 5th-cycle peak is $x_5 = 2.00\text{ mm}$:
1. **Natural frequency:** $\omega_n = \sqrt{2400 / 6.00} = 20.00\text{ rad/s}$.
2. **Logarithmic decrement and damping ratio:**
   $$\delta = \frac{1}{5}\ln\left(\frac{16.0}{2.00}\right) = \frac{\ln 8}{5} = 0.41589, \qquad \zeta = \frac{0.41589}{\sqrt{4\pi^2 + 0.41589^2}} = 0.06605.$$
3. **Damped frequency and viscous coefficient:** $\omega_d = 20.00\sqrt{1 - 0.06605^2} = 19.956\text{ rad/s}$, and $c = 2\zeta\sqrt{mk} = 2(0.06605)(120.0) = 15.85\text{ N}\cdot\text{s/m}$.

## 5. Model Assumptions and Scope Boundaries

Linear SDOF models assume small deflections within the Hookean spring range, pure velocity-proportional viscous damping (neglecting dry Coulomb friction and hysteretic structural damping), and rigid foundation supports. Multi-DOF coupled modes are addressed in `signals-and-systems`.
