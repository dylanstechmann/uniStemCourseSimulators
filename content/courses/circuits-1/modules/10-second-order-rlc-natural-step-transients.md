# Second-Order RLC Natural and Step Transients: Overdamped, Critically Damped, and Underdamped Regimes

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Characteristic Equation, Neper Frequency, and Damping Ratio

Networks containing two independent energy-storage elements (one effective inductor $L$ and one effective capacitor $C$, or two non-collapsible elements of the same type) obey a linear second-order ODE because energy can exchange back and forth between electric and magnetic fields while resistor $R$ dissipates energy. For both the **series $RLC$** loop and its planar dual the **parallel $RLC$** node, the normalized homogeneous characteristic polynomial takes the universal canonical form:

$$s^2 + 2\alpha s + \omega_0^2 = 0 \qquad \Longleftrightarrow \qquad s^2 + 2\zeta\omega_0 s + \omega_0^2 = 0,$$

where $\omega_0 = \frac{1}{\sqrt{LC}}$ is the **undamped natural angular frequency** (in $\text{rad/s}$), $\alpha$ is the **Neper attenuation rate** (in $\text{s}^{-1}$ or $\text{Np/s}$), and $\zeta \equiv \alpha / \omega_0$ is the dimensionless **damping ratio**:

- **Series $RLC$:** $\alpha_{\text{ser}} = \frac{R}{2L}$, $\quad \zeta_{\text{ser}} = \frac{R}{2}\sqrt{\frac{C}{L}}$, $\quad R_{\text{crit,ser}} = 2\sqrt{\frac{L}{C}}$.
- **Parallel $RLC$:** $\alpha_{\text{par}} = \frac{1}{2RC}$, $\quad \zeta_{\text{par}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$, $\quad R_{\text{crit,par}} = \frac{1}{2}\sqrt{\frac{L}{C}}$.

Notice the exact planar duality from Module 4: replacing $R \leftrightarrow G = 1/R$ and $L \leftrightarrow C$ converts $\alpha_{\text{ser}} = R/(2L)$ directly into $\alpha_{\text{par}} = G/(2C) = 1/(2RC)$. Increasing $R$ *increases* damping in a series $RLC$ loop (more voltage drop opposes current flow) but *decreases* damping in a parallel $RLC$ network (less shunt conductance drains capacitor charge).

## 2. Three Canonical Damping Regimes

Solving the characteristic quadratic yields two natural frequencies (poles):

$$s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2} = \omega_0\left(-\zeta \pm \sqrt{\zeta^2 - 1}\right).$$

The sign of the discriminant $\Delta = \alpha^2 - \omega_0^2 = \omega_0^2(\zeta^2 - 1)$ partitions passive $RLC$ dynamics into three qualitatively distinct regimes around the forced DC steady state $x(\infty)$:
1. **Overdamped ($\alpha > \omega_0$, $\zeta > 1$):** Two distinct real negative roots $s_1, s_2 < 0$, producing a sum of two decaying exponentials with no oscillatory ringing.
2. **Critically damped ($\alpha = \omega_0$, $\zeta = 1$):** One repeated real negative root $s_1 = s_2 = -\alpha = -\omega_0$, sitting precisely on the boundary between monotonic decay and oscillation.
3. **Underdamped ($\alpha < \omega_0$, $0 < \zeta < 1$):** Complex conjugate roots $s_{1,2} = -\alpha \pm j\omega_d$, where the **damped oscillation frequency** is $\omega_d = \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}$, producing exponentially damped sinusoids.

In every regime, the two integration constants are fixed uniquely by state continuity ($v_C(0^+) = v_C(0^-)$ and $i_L(0^+) = i_L(0^-)$) paired with the initial derivative from the element constitutive laws: $\frac{dv_C}{dt}(0^+) = \frac{i_C(0^+)}{C}$ and $\frac{di_L}{dt}(0^+) = \frac{v_L(0^+)}{L}$.

## 3. First-Principles Derivation: Second-Order ODEs, Closed-Form Step Responses, and Proof of Critical-Damping Settling Optimality

### 3.1 Derivation of Series and Parallel $RLC$ Governing ODEs

For a **series $RLC$** loop driven by DC step $V_s$ for $t \ge 0$, every element carries identical current $i(t) = i_L(t) = C\,\frac{dv_C}{dt}$. Substituting $v_R = R i = R C \frac{dv_C}{dt}$ and $v_L = L \frac{di}{dt} = L C \frac{d^2 v_C}{dt^2}$ into KVL ($v_L + v_R + v_C = V_s$) gives:

$$L C\,\frac{d^2 v_C}{dt^2} + R C\,\frac{dv_C}{dt} + v_C(t) = V_s \implies \frac{d^2 v_C}{dt^2} + \frac{R}{L}\,\frac{dv_C}{dt} + \frac{1}{LC}\,v_C(t) = \frac{V_s}{LC}.$$

Matching coefficients to $x'' + 2\alpha x' + \omega_0^2 x = \omega_0^2 x(\infty)$ immediately identifies $2\alpha_{\text{ser}} = R / L \implies \alpha_{\text{ser}} = R / (2L)$, $\omega_0^2 = 1/(LC)$, and $v_C(\infty) = V_s$. Dually, writing KCL at the upper node of a **parallel $RLC$** circuit driven by DC current step $I_s$ (with $v(t) = L\,\frac{di_L}{dt}$) yields $C\,\frac{dv}{dt} + \frac{v}{R} + i_L = I_s$, or

$$L C\,\frac{d^2 i_L}{dt^2} + \frac{L}{R}\,\frac{di_L}{dt} + i_L(t) = I_s \implies \frac{d^2 i_L}{dt^2} + \frac{1}{RC}\,\frac{di_L}{dt} + \frac{1}{LC}\,i_L(t) = \frac{I_s}{LC},$$

identifying $\alpha_{\text{par}} = 1 / (2RC)$, $\omega_0 = 1/\sqrt{LC}$, and $i_L(\infty) = I_s$.

### 3.2 Exact Closed-Form Zero-State Step Responses Across All Three Regimes

Define the transient deviation $y(t) \equiv x(t) - x(\infty)$, satisfying the homogeneous equation $y'' + 2\alpha y' + \omega_0^2 y = 0$. For a zero-state step response starting from rest ($v_C(0^+) = 0$ and $i_L(0^+) = 0 \implies v_C'(0^+) = 0$), the initial deviation conditions are $y(0^+) = -V_s$ and $y'(0^+) = 0$:

1. **Overdamped ($\alpha > \omega_0$, $\zeta > 1$):** Substituting $y(t) = A_1 e^{s_1 t} + A_2 e^{s_2 t}$ (with $0 > s_1 > s_2$ where $s_1 = -\alpha + \sqrt{\alpha^2 - \omega_0^2}$ is the **slower** pole and $s_2 = -\alpha - \sqrt{\alpha^2 - \omega_0^2}$ is the **faster** pole) into $A_1 + A_2 = -V_s$ and $s_1 A_1 + s_2 A_2 = 0$ solves uniquely to $A_1 = -\frac{s_2}{s_2 - s_1} V_s$ and $A_2 = +\frac{s_1}{s_2 - s_1} V_s$, yielding:
   $$v_C(t) = V_s\left(1 - \frac{s_2\,e^{s_1 t} - s_1\,e^{s_2 t}}{s_2 - s_1}\right), \qquad i_L(t) = C\,\frac{dv_C}{dt} = \frac{V_s}{L(s_1 - s_2)}\left(e^{s_1 t} - e^{s_2 t}\right).$$
   Since $s_1 > s_2$, $e^{s_1 t} > e^{s_2 t}$ for all $t > 0$, proving $i_L(t) > 0$ strictly for all $t > 0$—meaning $v_C(t)$ rises monotonically without ever overshooting $V_s$!
2. **Critically damped ($\alpha = \omega_0$, $\zeta = 1$):** Letting $s_2 = s_1 - \epsilon$ and taking $\epsilon \to 0^+$ via L'Hôpital's rule (or verifying directly with variation of parameters $y(t) = (B_1 + B_2 t)e^{-\omega_0 t}$) maps $\frac{(s_1 - \epsilon)e^{s_1 t} - s_1 e^{(s_1 - \epsilon)t}}{-\epsilon} \to (1 - s_1 t)e^{s_1 t} = (1 + \omega_0 t)e^{-\omega_0 t}$, yielding:
   $$v_C(t) = V_s\left[1 - (1 + \omega_0 t)\,e^{-\omega_0 t}\right], \qquad i_L(t) = \frac{V_s}{L}\,t\,e^{-\omega_0 t}.$$
   Again $i_L(t) > 0$ for all $t > 0$ (peaking at $t = 1/\omega_0$), confirming strictly zero overshoot.
3. **Underdamped ($\alpha < \omega_0$, $0 < \zeta < 1$):** Applying Euler's formula $e^{(-\alpha \pm j\omega_d)t} = e^{-\alpha t}[\cos(\omega_d t) \pm j\sin(\omega_d t)]$ writes the real general solution as $y(t) = e^{-\alpha t}[D_1\cos(\omega_d t) + D_2\sin(\omega_d t)]$. Enforcing $y(0^+) = D_1 = -V_s$ and $y'(0^+) = -\alpha D_1 + \omega_d D_2 = 0 \implies D_2 = -\frac{\alpha}{\omega_d} V_s$ proves:
   $$v_C(t) = V_s\left[1 - e^{-\alpha t}\left(\cos(\omega_d t) + \frac{\alpha}{\omega_d}\sin(\omega_d t)\right)\right].$$
   Differentiating to find extrema and using $\alpha^2 + \omega_d^2 = \omega_0^2$ simplifies dramatically:
   $$\frac{dv_C}{dt} = V_s\,e^{-\alpha t}\left[\left(\alpha - \alpha\right)\cos(\omega_d t) + \left(\omega_d + \frac{\alpha^2}{\omega_d}\right)\sin(\omega_d t)\right] = \frac{\omega_0^2}{\omega_d}\,V_s\,e^{-\alpha t}\sin(\omega_d t).$$
   Thus the first derivative vanishes strictly at $\omega_d t_k = k\pi$ ($k = 1, 2, \dots$), placing the global peak at **peak time** $t_p = \pi / \omega_d$, where $\cos\pi = -1$ and $\sin\pi = 0$ yield the exact **fractional peak overshoot** $M_p$:
   $$v_C(t_p) = V_s\left(1 + e^{-\alpha \pi / \omega_d}\right) \implies M_p \equiv \frac{v_C(t_p) - V_s}{V_s} = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right).$$

### 3.3 Proof That Critical Damping Achieves the Fastest Non-Oscillatory Settling

Why is $\zeta = 1$ strictly faster than every overdamped design ($\zeta > 1$) at fixed natural frequency $\omega_0 = 1/\sqrt{LC}$? Examine the magnitude of the slower (dominant) real pole $s_1 = -\omega_0(\zeta - \sqrt{\zeta^2 - 1})$ in the overdamped region $\zeta \ge 1$. Rationalizing the numerator by multiplying top and bottom by $(\zeta + \sqrt{\zeta^2 - 1})$ yields the exact identity:

$$|s_1(\zeta)| = \omega_0\left(\zeta - \sqrt{\zeta^2 - 1}\right) = \frac{\omega_0}{\zeta + \sqrt{\zeta^2 - 1}}, \qquad \tau_{\text{slow}}(\zeta) \equiv \frac{1}{|s_1(\zeta)|} = \frac{\zeta + \sqrt{\zeta^2 - 1}}{\omega_0}.$$

Because $f(\zeta) = \zeta + \sqrt{\zeta^2 - 1}$ is strictly increasing for all $\zeta \ge 1$ (with $f(1) = 1$), $|s_1(\zeta)|$ attains its strict global maximum $|s_1| = \omega_0$ uniquely at $\zeta = 1$! Meanwhile, note the exact pole-product conservation $|s_1|\cdot|s_2| = \omega_0^2$: pushing $\zeta > 1$ drives the fast pole $|s_2|$ outward while dragging the dominant slow pole $|s_1|$ inexorably toward the origin ($\tau_{\text{slow}} \approx 2\zeta / \omega_0$ for $\zeta \gg 1$). For example, at $\zeta = 2.50$, $\tau_{\text{slow}} = (2.50 + \sqrt{5.25})/\omega_0 = 4.791 / \omega_0$, nearly $5\times$ slower than critical damping! Conversely, any $\zeta < 1$ satisfies $M_p = \exp(-\pi\zeta/\sqrt{1-\zeta^2}) > 0$ and strictly overshoots $V_s$. Therefore, $\zeta = 1$ uniquely maximizes non-oscillatory decay rate.

## 4. Quantitative Scaling and Regime Comparison

| Damping Regime | Damping Ratio $\zeta$ | Pole Locations $s_{1,2} / \omega_0$ | Fractional Overshoot $M_p$ | Slow Time Constant or Settling Behavior |
| --- | --- | --- | --- | --- |
| Lossless oscillator | $\zeta = 0$ | $\pm j$ (pure imaginary) | $100\%$ (sustained sinusoid) | Never settles ($\alpha = 0$) |
| Lightly underdamped | $\zeta = 0.20$ | $-0.20 \pm j\,0.980$ | $52.7\%$ | Severe ringing; $t_{2\%} \approx 4/\alpha = 20/\omega_0$ |
| Moderate underdamped | $\zeta = 0.60$ | $-0.60 \pm j\,0.800$ | $9.48\%$ | Fast rise with modest overshoot; $t_p = 3.93 / \omega_0$ |
| Butterworth optimal | $\zeta = 1/\sqrt{2} \approx 0.707$ | $-0.707 \pm j\,0.707$ | $4.32\%$ | Fastest $2\%$ settling band ($t_{2\%} \approx 4.2/\omega_0$) |
| Critically damped | $\zeta = 1.00$ | $-1, -1$ (repeated real) | $0.00\%$ | Fastest strictly non-oscillatory decay ($t_{1\%} = 6.64/\omega_0$) |
| Overdamped | $\zeta = 2.50$ | $-0.209, -4.791$ | $0.00\%$ | Sluggish tail: $\tau_{\text{slow}} = 4.79 / \omega_0$ |

## 5. Worked Example: Underdamped Series $RLC$ Step Response

A synthetic series $RLC$ circuit with $R = 12.0\ \Omega$, $L = 10.0\text{ mH}$, and $C = 100\ \mu\text{F}$ starts from zero stored energy ($v_C(0^-) = 0$, $i_L(0^-) = 0$) and is driven at $t = 0$ by a DC step $V_s = 20.0\text{ V}$.

1. **Natural frequency, Neper rate, and regime classification:**
   $$\omega_0 = \frac{1}{\sqrt{0.0100 \times 100 \times 10^{-6}}} = 1000\text{ rad/s}, \qquad \alpha = \frac{R}{2L} = \frac{12.0}{2(0.0100)} = 600\text{ s}^{-1}.$$
   Since $\zeta = \alpha / \omega_0 = 600 / 1000 = 0.600 < 1$ (equivalently $R = 12.0\ \Omega < R_{\text{crit,ser}} = 2\sqrt{L/C} = 20.0\ \Omega$), the circuit is **underdamped** with damped frequency $\omega_d = \sqrt{1000^2 - 600^2} = 800\text{ rad/s}$.
2. **Initial conditions and integration constants for $v_C(t)$:**
   State continuity fixes $v_C(0^+) = 0\text{ V}$ and $i_L(0^+) = 0\text{ A} \implies \frac{dv_C}{dt}(0^+) = i_L(0^+)/C = 0\text{ V/s}$. With $v_C(\infty) = 20.0\text{ V}$:
   $$D_1 = v_C(0^+) - 20.0 = -20.0\text{ V}, \qquad -\alpha D_1 + \omega_d D_2 = 0 \implies D_2 = \frac{600(-20.0)}{800} = -15.0\text{ V}.$$
   Hence $v_C(t) = 20.0 - e^{-600 t}[20.0\cos(800 t) + 15.0\sin(800 t)]\text{ V}$.
3. **Peak time and overshoot verification:**
   $$t_p = \frac{\pi}{\omega_d} = \frac{\pi}{800} = 3.927\text{ ms}, \qquad v_C(t_p) = 20.0\left(1 + e^{-600\pi / 800}\right) = 20.0\left(1 + e^{-0.75\pi}\right) = 21.90\text{ V},$$
   confirming $M_p = e^{-0.75\pi} = 9.48\%$ overshoot.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Parasitic winding DCR and capacitor ESR inflating $\zeta$:** A physical $10\text{ mH}$ inductor often carries $R_{\text{DCR}} = 1\text{–}5\ \Omega$ of copper resistance, and a function generator adds $50\ \Omega$ output impedance! Omitting source and component resistance makes a nominally underdamped $12\ \Omega$ circuit appear heavily overdamped on an oscilloscope.
2. **Nonlinear magnetic core saturation during peak current:** Under lightly damped step excitation, surge current peaks near $V_s / \sqrt{L/C}$; if this surge drives a ferrite core into saturation, incremental $L(i)$ plunges mid-transient, accelerating the ringing frequency asymmetrically on high-current half-cycles.
3. **Stray winding capacitance (third-order parasitics):** Inter-turn capacitance $C_w$ across a physical coil introduces a high-frequency self-resonance that superposes megahertz ringing onto the idealized second-order waveform right at $t = 0^+$.
4. **Capacitor dielectric loss and skin-effect resistance:** At high resonant frequencies $\omega_0$, copper skin effect raises effective series $R(\omega)$ above DC resistance, damping oscillations faster than the DC-resistance prediction.

### 6.2 Scope Boundaries

All second-order lumped equations above assume linear, constant, uncoupled $R, L, C$ elements. General Laplace $s$-plane pole-zero filter synthesis, state-space MIMO control, power-converter snubber rating, and UL/IEC transient surge testing are excluded.
