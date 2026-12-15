# Second-Order RLC Natural and Step Transients: Overdamped, Critically Damped, and Underdamped Regimes

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Characteristic Equation, Neper Frequency, and Damping Ratio

Circuits with two independent energy-storage elements ($L$ and $C$) satisfy a linear second-order ODE. For a **series $RLC$** loop (with $x = i_L$ or $v_C$) and a **parallel $RLC$** node (with $x = v_C$ or $i_L$), the homogeneous characteristic equation is

$$s^2 + 2\alpha s + \omega_0^2 = 0, \qquad \omega_0 = \frac{1}{\sqrt{LC}},$$

where $\omega_0$ is the undamped natural frequency, $\alpha$ is the Neper attenuation rate, and $\zeta = \alpha / \omega_0$ is the dimensionless **damping ratio**:
- **Series $RLC$:** $\alpha_{\text{ser}} = \frac{R}{2L}$, $\quad \zeta_{\text{ser}} = \frac{R}{2}\sqrt{\frac{C}{L}}$.
- **Parallel $RLC$:** $\alpha_{\text{par}} = \frac{1}{2RC}$, $\quad \zeta_{\text{par}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$.

Notice the exact topological duality: increasing $R$ *increases* damping in a series $RLC$ loop but *decreases* damping in a parallel $RLC$ network.

## 2. Three Damping Regimes

The roots $s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2}$ classify transient dynamics into three canonical regimes around the forced steady-state value $x(\infty)$:
1. **Overdamped ($\alpha > \omega_0$, $\zeta > 1$):** Two distinct real negative roots $s_1, s_2$. The transient decays monotonically or with at most one extremum:
   $$x(t) = x(\infty) + A_1 e^{s_1 t} + A_2 e^{s_2 t}.$$
2. **Critically Damped ($\alpha = \omega_0$, $\zeta = 1$):** Repeated root $s_1 = s_2 = -\alpha$, giving the fastest decay without oscillation:
   $$x(t) = x(\infty) + (B_1 + B_2 t)e^{-\alpha t}.$$
3. **Underdamped ($\alpha < \omega_0$, $0 < \zeta < 1$):** Complex conjugate roots $-\alpha \pm j\omega_d$, where the damped oscillation frequency is $\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}$:
   $$x(t) = x(\infty) + e^{-\alpha t}\left[D_1 \cos(\omega_d t) + D_2 \sin(\omega_d t)\right].$$

In all three regimes, the two integration constants are determined uniquely from $x(0^+)$ (state continuity) and $\frac{dx}{dt}(0^+)$ via $i_C(0^+) = C\,\frac{dv_C}{dt}(0^+)$ or $v_L(0^+) = L\,\frac{di_L}{dt}(0^+)$.

## 3. Worked Example: Underdamped Series RLC Step Response

A series $RLC$ circuit with $R = 12.0\ \Omega$, $L = 10.0\text{ mH}$, and $C = 100\ \\mu\text{F}$ starts from zero energy ($v_C(0^-) = 0$, $i_L(0^-) = 0$) and is driven at $t = 0$ by a $V_s = 20.0\text{ V}$ step.

1. **Natural and Neper frequencies:**
   $$\omega_0 = \frac{1}{\sqrt{0.0100 \times 100\times 10^{-6}}} = 1000\text{ rad/s}, \qquad \alpha = \frac{12.0}{2(0.0100)} = 600\text{ s}^{-1}.$$
   Since $\zeta = 600 / 1000 = 0.600 < 1$, the loop is **underdamped** with damped frequency $\omega_d = \sqrt{1000^2 - 600^2} = 800\text{ rad/s}$.
2. **Initial conditions for $v_C(t)$:** $v_C(0^+) = 0\text{ V}$, and $i_L(0^+) = 0\text{ A} \implies \frac{dv_C}{dt}(0^+) = \frac{i_L(0^+)}{C} = 0\text{ V/s}$. With $v_C(\infty) = 20.0\text{ V}$:
   $$D_1 = v_C(0^+) - 20.0 = -20.0\text{ V}, \qquad -\alpha D_1 + \omega_d D_2 = 0 \implies D_2 = \frac{600(-20.0)}{800} = -15.0\text{ V}.$$
3. **Evaluate $v_C(t)$ at peak time $t_p = \pi / \omega_d = \pi / 800 = 3.927\text{ ms}$:**
   $$v_C(t_p) = 20.0 + e^{-600(\pi/800)}(+20.0) = 20.0\left(1 + e^{-0.75\pi}\right) = 21.90\text{ V} \quad (9.48\%\text{ overshoot}).$$

## 4. Model Assumptions and Scope Boundaries

Second-order lumped equations neglect distributed winding capacitance, core eddy-current losses, and nonlinear inductor saturation at high surge currents.
