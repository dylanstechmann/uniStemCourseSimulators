# First-Order RC and RL Transients: ZIR/ZSR Decomposition, Time Constants, and Step Switching

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. First-Order Linear ODE and the Thévenin Time Constant

Any linear lumped network containing arbitrary resistors, linear dependent sources, constant DC independent sources, and a single effective energy-storage element ($C$ or $L$, or a group collapsible to one $C_{\text{eq}}$ or $L_{\text{eq}}$) reduces at the storage-element port for $t \ge 0^+$ to its post-switching Thévenin equivalent $(V_{\text{th}}, R_{\text{th}})$. Applying KCL at a capacitor port or KVL around an inductor loop yields the canonical first-order constant-coefficient linear ODE for state variable $x(t) \in \{v_C(t), i_L(t)\}$:

$$\tau\,\frac{dx}{dt} + x(t) = x(\infty), \qquad \tau_{RC} = R_{\text{th}} C, \qquad \tau_{RL} = \frac{L}{R_{\text{th}}},$$

where $x(\infty)$ is the forced DC steady-state value approached as $t \to \infty$ (specifically $v_C(\infty) = V_{\text{th}}$ for an $RC$ port and $i_L(\infty) = V_{\text{th}} / R_{\text{th}} = I_N$ for an $RL$ port whenever $R_{\text{th}} > 0$). Imposing state continuity $x(0^+) = x(0^-)$ gives the universal first-order step trajectory for $t \ge 0$:

$$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right]e^{-t / \tau}.$$

After one time constant ($t = \tau$), the remaining transient error decays to $e^{-1} \approx 36.79\%$ of its initial offset; the $10\%\text{–}90\%$ rise time equals $t_r = \tau \ln 9 \approx 2.197\,\tau$; exact $1\%$ settling occurs at $t_{1\%} = \tau \ln 100 \approx 4.605\,\tau$; and at $t = 5\tau$ the trajectory sits within $e^{-5} \approx 0.674\%$ of steady state.

## 2. Zero-Input Response (ZIR), Zero-State Response (ZSR), and Sequential Switching

Rearranging the step trajectory splits any linear response uniquely into two physically independent components:
1. **Zero-Input Response (ZIR):** the natural decay driven purely by initial stored energy $x(0^+)$ with all external independent sources zeroed: $x_{\text{ZIR}}(t) = x(0^+)\,e^{-t/\tau}$.
2. **Zero-State Response (ZSR):** the forced buildup driven purely by external sources starting from zero initial energy ($x(0^-) = 0$): $x_{\text{ZSR}}(t) = x(\infty)\left(1 - e^{-t/\tau}\right)$.

When switches toggle sequentially—say at $t = 0$ and again at $t = t_1$ to generate a finite pulse—state continuity chains across every switching boundary: evaluate $x(t_1^-)$ using the first interval's $(\tau_1, x(\infty)_1)$, set $x(t_1^+) = x(t_1^-)$, and compute a *new* post-switch Thévenin pair $(V_{\text{th},2}, R_{\text{th},2})$ governing $\tau_2$ and $x(\infty)_2$ for $t \ge t_1$.

## 3. First-Principles Derivation: Integrating-Factor Solution, Thévenin Time-Constant Proof, and Step-Charging Energy Split

### 3.1 Thévenin Reduction to the First-Order Canonical ODE

Detach capacitor $C$ from an arbitrary linear resistive network (which may contain independent DC sources and linear dependent sources) across port terminals $(a, b)$. By the port-equivalence proof of Module 5, the network imposes the exact affine terminal law $v_{ab}(t) = V_{\text{th}} - R_{\text{th}}\,i_{ab}(t)$ for all $t \ge 0^+$, where $i_{ab}$ flows out of terminal $a$ into the $+$ terminal of $C$. Substituting the capacitor constitutive law $i_{ab}(t) = i_C(t) = C\,\frac{dv_C}{dt}$ and $v_{ab}(t) = v_C(t)$ directly gives:

$$v_C(t) = V_{\text{th}} - R_{\text{th}} C\,\frac{dv_C}{dt} \implies R_{\text{th}} C\,\frac{dv_C}{dt} + v_C(t) = V_{\text{th}}.$$

Dually, attaching inductor $L$ to a linear port represented by its Norton equivalent $i_{ab}(t) = I_N - v_{ab}(t)/R_{\text{th}}$ and substituting $v_{ab}(t) = L\,\frac{di_L}{dt}$ yields:

$$\frac{L}{R_{\text{th}}}\,\frac{di_L}{dt} + i_L(t) = I_N.$$

This proves rigorously why *only* the post-switching port Thévenin resistance $R_{\text{th}}$ (evaluated with independent sources killed and all dependent sources active!) determines $\tau_{RC} = R_{\text{th}} C$ or $\tau_{RL} = L / R_{\text{th}}$. Moreover, if active dependent-source feedback makes $R_{\text{th}} < 0$, then $\tau < 0$ and the natural mode $e^{-t/\tau} = e^{+t/|\tau|}$ grows exponentially without bound rather than settling to $x(\infty)$, exposing the exact active-stability boundary $R_{\text{th}} > 0$.

### 3.2 Exact Integrating-Factor Solution (Constant and Arbitrary Forcing)

Start from the first-order linear ODE driven by an arbitrary forcing function $u(t)$ (where $u(t) = x(\infty)$ for a constant DC step):

$$\frac{dx}{dt} + \frac{1}{\tau}\,x(t) = \frac{1}{\tau}\,u(t), \qquad t \ge 0^+.$$

Multiply every term by the strictly positive **integrating factor** $\mu(t) = e^{t / \tau}$, noting that $\frac{d}{dt}\left(e^{t/\tau} x(t)\right) = e^{t/\tau}\frac{dx}{dt} + \frac{1}{\tau} e^{t/\tau} x(t)$ by the product rule:

$$\frac{d}{dt}\left[e^{t/\tau}\,x(t)\right] = \frac{1}{\tau}\,e^{t/\tau}\,u(t).$$

Integrate both sides with respect to dummy variable $\xi$ from $0^+$ to $t$:

$$e^{t/\tau}\,x(t) - x(0^+) = \frac{1}{\tau}\int_{0^+}^{t} e^{\xi/\tau}\,u(\xi)\,d\xi.$$

Multiplying through by $e^{-t/\tau}$ yields the exact general solution for *any* piecewise-continuous input $u(t)$:

$$x(t) = \underbrace{x(0^+)\,e^{-t/\tau}}_{x_{\text{ZIR}}(t)} + \underbrace{\int_{0^+}^{t} \frac{1}{\tau}\,e^{-(t - \xi)/\tau}\,u(\xi)\,d\xi}_{x_{\text{ZSR}}(t)}.$$

Recognizing the **impulse response** $h(t) = \frac{1}{\tau} e^{-t/\tau} u_s(t)$, $x_{\text{ZSR}}(t) = (h * u)(t)$ is an exact causal convolution integral! Specializing to a constant step $u(\xi) \equiv x(\infty)$ evaluates the integral in closed form:

$$\frac{x(\infty)}{\tau}\int_{0}^{t} e^{-(t - \xi)/\tau}\,d\xi = x(\infty)\left[e^{-(t - \xi)/\tau}\right]_{\xi = 0}^{\xi = t} = x(\infty)\left(1 - e^{-t/\tau}\right).$$

Summing $x_{\text{ZIR}}(t) + x_{\text{ZSR}}(t)$ recovers the universal step response $x(t) = x(\infty) + [x(0^+) - x(\infty)]e^{-t/\tau}$ without assuming any trial guess! Notice that any non-state variable $y(t)$ (such as capacitor current $i_C(t)$ or resistor voltage $v_R(t)$) is a linear algebraic combination of $x(t)$ and the constant sources, so $y(t)$ obeys the *exact same* exponential form $y(t) = y(\infty) + [y(0^+) - y(\infty)]e^{-t/\tau}$—using its jumped post-switch value $y(0^+)$ rather than $y(0^-)$.

### 3.3 Exact Energy Split During First-Order Step Charging (and Adiabatic Limit)

Suppose a capacitor $C$ initially pre-charged to $v_C(0^-) = V_i$ is connected at $t = 0$ through a positive series resistance $R > 0$ to a constant voltage source $V_f$. From the step trajectory $v_C(t) = V_f + (V_i - V_f)e^{-t/\tau}$ with $\tau = R C$, the charging current is

$$i(t) = C\,\frac{dv_C}{dt} = \frac{V_f - V_i}{R}\,e^{-t/(RC)}.$$

Compute all three cumulative energy integrals from $t = 0$ to $\infty$:

1. **Total energy delivered by the DC source $V_f$:**
   $$W_s = \int_{0}^{\infty} V_f\,i(t)\,dt = \frac{V_f(V_f - V_i)}{R}\int_{0}^{\infty} e^{-t/(RC)}\,dt = \frac{V_f(V_f - V_i)}{R}\,(R C) = C\,V_f\,(V_f - V_i).$$
2. **Net electrostatic energy gained by the capacitor:**
   $$\Delta W_C = w_C(\infty) - w_C(0) = \frac{1}{2}\,C\left(V_f^2 - V_i^2\right) = \frac{1}{2}\,C\,(V_f - V_i)\,(V_f + V_i).$$
3. **Total Joule energy dissipated as heat inside $R$:**
   $$W_R = \int_{0}^{\infty} R\,i^2(t)\,dt = \frac{(V_f - V_i)^2}{R}\int_{0}^{\infty} e^{-2t/(RC)}\,dt = \frac{(V_f - V_i)^2}{R}\left(\frac{R C}{2}\right) = \frac{1}{2}\,C\,(V_f - V_i)^2.$$

Adding $\Delta W_C + W_R$ verifies exact conservation:

$$\Delta W_C + W_R = \frac{1}{2} C (V_f - V_i)\left[(V_f + V_i) + (V_f - V_i)\right] = C\,V_f\,(V_f - V_i) = W_s.$$

Dividing $\Delta W_C$ by $W_s$ yields the exact **step-charging energy efficiency** (strictly independent of $R > 0$!):

$$\eta_{\text{charge}} = \frac{\Delta W_C}{W_s} = \frac{\frac{1}{2} C (V_f^2 - V_i^2)}{C V_f (V_f - V_i)} = \frac{V_f + V_i}{2 V_f}.$$

When charging from rest ($V_i = 0$), $\eta_{\text{charge}} = \frac{1}{2} = 50.0\%$ universally—exactly half the source energy is stored in $C$ and half is lost as heat in $R$, regardless of whether $R = 1\ \Omega$ or $1\text{ M}\Omega$. However, raising $v_C$ in $N$ small equal increments $\Delta V = V_f / N$ reduces total dissipation across all $N$ steps to $N \cdot \frac{1}{2} C (V_f/N)^2 = \frac{1}{N}\left(\frac{1}{2} C V_f^2\right)$, pushing efficiency toward $100\%$ as $N \to \infty$ (the physical foundation of adiabatic / slow-ramp capacitive charging!).

## 4. Quantitative Scaling and Regime Comparison

| Time / Parameter Regime | Quantitative Criterion | Remaining Error Fraction $e^{-t/\tau}$ | Simplified Behavior | Practical Circuit Meaning |
| --- | --- | --- | --- | --- |
| Initial linear ramp | $t \ll \tau$ ($t \le 0.1\,\tau$) | $\ge 90.5\%$ | $x(t) \approx x(0^+) + \frac{x(\infty) - x(0^+)}{\tau}\,t$ | Initial tangent line hits $x(\infty)$ at $t = \tau$ |
| One time constant | $t = \tau$ | $e^{-1} = 36.79\%$ | $63.21\%$ of full transition completed | Standard bench marker for reading $\tau$ off scope |
| $10\%\text{–}90\%$ rise window | $t_r = \tau \ln 9 \approx 2.197\,\tau$ | $90\% \to 10\%$ | Bandwidth linkage $f_{3\text{dB}} \approx 0.35 / t_r$ | Standard digital edge-rate specification |
| $1\%$ precision settling | $t_{1\%} = \tau \ln 100 \approx 4.605\,\tau$ | $1.00\%$ | $99.00\%$ settled | DAC / sample-and-hold acquisition window |
| Engineering steady state | $t = 5\,\tau$ | $e^{-5} = 0.674\%$ | $99.33\%$ settled | Practical threshold for steady-state assumption |
| Active negative resistance | $R_{\text{th}} < 0 \implies \tau < 0$ | Diverges as $e^{+t/|\tau|}$ | Exponential runaway to supply rails | Unstable positive feedback; violates passive settling |

## 5. Worked Example: First-Order $RC$ Step, ZIR/ZSR Split, and Energy Audit

A synthetic resistive network connected to $C = 25.0\ \mu\text{F}$ has post-switching Thévenin parameters $V_{\text{th}} = 16.0\text{ V}$ and $R_{\text{th}} = 80.0\ \Omega$ for $t \ge 0$, while initial capacitor voltage is $v_C(0^-) = 4.00\text{ V}$.

1. **Time constant:** $\tau = R_{\text{th}} C = 80.0 \times 25.0 \times 10^{-6} = 2.00 \times 10^{-3}\text{ s} = 2.00\text{ ms}$.
2. **Total step response at $t = 2.00\text{ ms}$ ($t = \tau$):**
   $$v_C(t) = 16.0 + (4.00 - 16.0)\,e^{-t / (2.00\text{ ms})} \implies v_C(2.00\text{ ms}) = 16.0 - 12.0\,e^{-1} = 11.585\text{ V}.$$
3. **ZIR and ZSR decomposition at $t = 2.00\text{ ms}$:**
   $$v_{\text{ZIR}}(2.00\text{ ms}) = 4.00\,e^{-1} = 1.4715\text{ V}, \qquad v_{\text{ZSR}}(2.00\text{ ms}) = 16.0\left(1 - e^{-1}\right) = 10.1139\text{ V},$$
   whose sum $1.4715 + 10.1139 = 11.585\text{ V}$ matches identically.
4. **Exact $1\%$ settling time and charging energy split:**
   $$t_{1\%} = \tau \ln(100) = 2.00 \times 4.60517 = 9.210\text{ ms}.$$
   Across the complete transition from $V_i = 4.00\text{ V}$ to $V_f = 16.0\text{ V}$, $\Delta W_C = \frac{1}{2}(25.0 \times 10^{-6})(16.0^2 - 4.00^2) = 3.00\text{ mJ}$ and $W_R = \frac{1}{2}(25.0 \times 10^{-6})(16.0 - 4.00)^2 = 1.80\text{ mJ}$, so Thévenin-port charging efficiency is $\eta = 3.00 / (3.00 + 1.80) = 62.5\%$, confirming $(16.0 + 4.00) / (2 \times 16.0) = 0.625$.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Oscilloscope probe loading:** A standard $10\times$ bench probe presents $10\text{ M}\Omega \parallel 12\text{ pF}$ across the measured node. Measuring a $100\text{ k}\Omega$ / $50\text{ pF}$ node adds $+24\%$ parasitic capacitance, stretching the measured time constant directly from $5.0\ \mu\text{s}$ to $6.2\ \mu\text{s}$ unless active low-capacitance probing or buffered test points are used.
2. **Switch resistance and mechanical bounce:** Ideal switches transition cleanly in $0\text{ s}$ with $0\ \Omega$ on-resistance; mechanical switches bounce for $1\text{–}10\text{ ms}$ (creating repeated pulse resets), while MOSFET switches contribute finite $R_{\text{DS(on)}}$ that adds directly to $R_{\text{th}}$ and lengthens $\tau_{RC}$ (or shortens $\tau_{RL}$).
3. **Finite function-generator rise time:** A step source with finite $10\%\text{–}90\%$ rise time $t_{\text{src}}$ convolves with the circuit impulse response, inflating the observed rise time to $t_{r,\text{meas}} \approx \sqrt{t_{\text{src}}^2 + (2.197\,\tau)^2}$ and masking fast sub-microsecond time constants.
4. **Parasitic series inductance creating hidden second-order ringing:** When $\tau_{RC}$ shrinks below a microsecond on low-resistance paths, even $20\text{ nH}$ of breadboard/lead inductance converts a nominal first-order $RC$ branch into an underdamped second-order $RLC$ circuit with visible overshoot.

### 6.2 Scope Boundaries

First-order step solutions above assume instantaneous ideal switching, constant linear parameters, and strictly single-pole dynamics. General Laplace transform synthesis, digital signal integrity, switched-mode power supply design, UL/IEC surge ratings, and clinical timing hardware are explicitly excluded.
