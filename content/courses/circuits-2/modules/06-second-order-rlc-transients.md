# Second-Order RLC Transients: Natural, Step, and Complete Time-Domain Response

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Characteristic Equation, Neper Frequency $\alpha$, and Damping Ratio $\zeta$

Circuits containing two independent energy-storage elements (typically one inductor $L$ and one capacitor $C$) are governed by a linear second-order constant-coefficient ODE of canonical form:

$$\frac{d^2 x}{dt^2} + 2\alpha \frac{dx}{dt} + \omega_0^2 x = f(t), \qquad \zeta = \frac{\alpha}{\omega_0},$$

where $\omega_0 = 1/\sqrt{LC}$ is the **undamped natural frequency** ($\text{rad/s}$), $\alpha$ is the **Neper frequency** or exponential attenuation constant ($\text{s}^{-1}$), and $\zeta$ is the dimensionless **damping ratio**. For canonical single-loop and single-node prototypes:

- **Series RLC:** $\alpha_{\text{series}} = \frac{R}{2L}$, $\zeta_{\text{series}} = \frac{R}{2}\sqrt{\frac{C}{L}}$.
- **Parallel RLC:** $\alpha_{\text{parallel}} = \frac{1}{2RC}$, $\zeta_{\text{parallel}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$.

Notice the exact duality: increasing $R$ *increases* damping in a series loop (more resistance impedes loop current), whereas increasing $R$ *decreases* damping in a parallel tank (higher shunt resistance draws less dissipative current from the $LC$ exchange). Solving the characteristic quadratic $s^2 + 2\alpha s + \omega_0^2 = 0$ gives natural frequencies $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$ and three distinct natural response regimes for $t \ge 0$:

1. **Overdamped ($\alpha > \omega_0$, $\zeta > 1$):** Two distinct real negative roots $s_1, s_2 < 0$; $x_n(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}$.
2. **Critically Damped ($\alpha = \omega_0$, $\zeta = 1$):** Repeated real root $s_{1,2} = -\alpha$; $x_n(t) = (A_1 + A_2 t)e^{-\alpha t}$ (fastest non-oscillatory decay to steady state).
3. **Underdamped ($\alpha < \omega_0$, $\zeta < 1$):** Complex conjugate roots $s_{1,2} = -\alpha \pm j\omega_d$ with **damped oscillation frequency** $\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}$; $x_n(t) = e^{-\alpha t}\left(B_1 \cos\omega_d t + B_2 \sin\omega_d t\right)$.

## 2. State Continuity and Complete Forced/Natural Response

For any finite switching transient at $t = 0$ without impulsive voltages across capacitors or impulsive currents through inductors, the physical state variables **inductor current $i_L$ and capacitor voltage $v_C$ are continuous across $t=0$**:

$$i_L(0^+) = i_L(0^-), \qquad v_C(0^+) = v_C(0^-).$$

All remaining post-switching variables and derivatives—such as $dv_C(0^+)/dt = i_C(0^+)/C$ and $di_L(0^+)/dt = v_L(0^+)/L$—must be evaluated strictly from the **$t = 0^+$ circuit topology** using $i_L(0^+)$ as a current source and $v_C(0^+)$ as a voltage source. For a constant step excitation, the complete response is $x(t) = x_{\text{forced}}(\infty) + x_n(t)$, where the two constants $(A_1, A_2)$ or $(B_1, B_2)$ are uniquely fixed by matching $x(0^+)$ and $dx(0^+)/dt$—never by matching $x_n(0^+)$ before adding the forced steady-state value $x(\infty)$!

## 3. Worked Example: Underdamped Parallel RLC Natural Parameters

Consider a synthetic parallel RLC circuit with $R = 250\ \Omega$, $L = 10.0\text{ mH}$, and $C = 1.00\ \mu\text{F}$, initialized with $v_C(0^-) = 12.0\text{ V}$, $i_L(0^-) = 0\text{ A}$, and zero external source for $t \ge 0$.

1. **Natural frequency, damping, and regime:**
   $$\omega_0 = \frac{1}{\sqrt{0.010 \times 1.00 \times 10^{-6}}} = 10{,}000\text{ rad/s}, \qquad \alpha = \frac{1}{2 \times 250 \times 1.00 \times 10^{-6}} = 2000\text{ s}^{-1}.$$
   The damping ratio is $\zeta = \alpha / \omega_0 = 2000 / 10{,}000 = 0.200 < 1$ (underdamped), with damped frequency
   $$\omega_d = \omega_0\sqrt{1 - \zeta^2} = 10{,}000\sqrt{1 - 0.04} = 9798.0\text{ rad/s}.$$
2. **Initial conditions and complete waveform:** At $t = 0^+$, $v(0^+) = 12.0\text{ V}$, $i_L(0^+) = 0$, and KCL gives $i_C(0^+) = -v(0^+)/R = -12.0/250 = -0.0480\text{ A}$, so $\frac{dv(0^+)}{dt} = \frac{-0.0480}{10^{-6}} = -48{,}000\text{ V/s}$. Writing $v(t) = e^{-2000 t}(B_1 \cos 9798 t + B_2 \sin 9798 t)$ yields $B_1 = 12.0\text{ V}$ and $-\alpha B_1 + \omega_d B_2 = -48{,}000 \implies B_2 = \frac{-48{,}000 + 24{,}000}{9798.0} = -2.449\text{ V}$.

## 4. Model Assumptions and Scope Boundaries

Time-domain ODE solutions assume ideal linear $R, L, C$ parameters, instantaneous ideal switching, and zero capacitive/inductive impulses ($C$–$V$-source loops or $L$–$I$-source cutsets excluded). Nonlinear switching transients and power-electronic snubber hardware qualification remain out of scope.
