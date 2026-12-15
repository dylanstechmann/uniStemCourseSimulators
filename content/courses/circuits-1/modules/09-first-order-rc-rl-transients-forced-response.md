# First-Order RC and RL Transients: ZIR/ZSR Decomposition, Time Constants, and Step Switching

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. First-Order Linear ODE and the Thevenin Time Constant

Any linear network containing resistors, dependent sources, independent DC sources, and a single effective energy-storage element ($C$ or $L$) reduces at the storage-element port to its Thévenin equivalent $(V_{\text{th}}, R_{\text{th}})$ for $t \ge 0^+$. Applying KCL at a capacitor port or KVL around an inductor loop produces the canonical first-order ODE for state variable $x(t) \in \{v_C(t), i_L(t)\}$:

$$\tau \frac{dx}{dt} + x(t) = x(\infty), \qquad \tau_{RC} = R_{\text{th}} C, \qquad \tau_{RL} = \frac{L}{R_{\text{th}}}.$$

Solving with initial state $x(0^+)$ imposed by continuity gives the universal step response for $t \ge 0$:

$$x(t) = x(\infty) + \left[x(0^+) - x(\infty)\right] e^{-t / \tau}.$$

After one time constant ($t = \tau$), the transient error decays to $e^{-1} \approx 36.79\%$ of its initial offset; after $t = 5\tau$, it is within $e^{-5} \approx 0.67\%$ of steady state, and exact $1\%$ settling occurs at $t_{1\%} = \tau\,\ln(100) \approx 4.605\,\tau$.

## 2. Zero-Input Response (ZIR) and Zero-State Response (ZSR)

By linearity of the differential operator, any response $x(t)$ decomposes uniquely into two independent physical contributions:
1. **Zero-Input Response (ZIR):** response due solely to initial stored energy $x(0^+)$ with all independent excitations set to zero: $x_{\text{ZIR}}(t) = x(0^+) e^{-t/\tau}$.
2. **Zero-State Response (ZSR):** response due solely to external sources starting from rest ($x(0^-) = 0$): $x_{\text{ZSR}}(t) = x(\infty)\left(1 - e^{-t/\tau}\right)$.

Notice that $x(t) = x_{\text{ZIR}}(t) + x_{\text{ZSR}}(t)$ holds for step, pulse, and arbitrary time-varying inputs $u(t)$ via convolution with the impulse response $h(t) = \frac{1}{\tau}e^{-t/\tau}u_s(t)$.

## 3. Sequential Pulse Switching

When a switch toggles at $t = 0$ and again at $t = t_1$, the state at $t_1^+$ is inherited continuously from $x(t_1^-)$ evaluated under the first circuit topology, and a *new* Thévenin pair $(V_{\text{th},2}, R_{\text{th},2})$ governs $\tau_2$ and $x(\infty)_2$ for $t \ge t_1$.

## 4. Worked Example: First-Order RC Step and ZIR/ZSR Split

A synthetic resistive network connected to $C = 25.0\ \\mu\text{F}$ has Thévenin parameters $V_{\text{th}} = 16.0\text{ V}$ and $R_{\text{th}} = 80.0\ \Omega$ for $t \ge 0$, while initial capacitor voltage is $v_C(0^-) = 4.00\text{ V}$.

1. **Time constant:** $\tau = R_{\text{th}} C = 80.0 \times 25.0 \times 10^{-6} = 2.00 \times 10^{-3}\text{ s} = 2.00\text{ ms}$.
2. **Total response at $t = 2.00\text{ ms}$ ($t = \tau$):**
   $$v_C(t) = 16.0 + (4.00 - 16.0)e^{-t/2.00\text{ ms}} = 16.0 - 12.0\,e^{-1} = 11.585\text{ V}.$$
3. **ZIR and ZSR decomposition at $t = 2.00\text{ ms}$:**
   $$v_{\text{ZIR}}(2.00\text{ ms}) = 4.00\,e^{-1} = 1.4715\text{ V}, \qquad v_{\text{ZSR}}(2.00\text{ ms}) = 16.0(1 - e^{-1}) = 10.1139\text{ V},$$
   whose sum $1.4715 + 10.1139 = 11.585\text{ V}$ matches identically.
4. **Time to $1\%$ settling:** $t_{1\%} = 2.00\ln(100) = 9.210\text{ ms}$.

## 5. Model Assumptions and Scope Boundaries

First-order step solutions assume instantaneous ideal switching with zero switch bounce, fixed Thévenin resistance across the switching window, and strictly single-pole storage (no parasitic series inductance).
