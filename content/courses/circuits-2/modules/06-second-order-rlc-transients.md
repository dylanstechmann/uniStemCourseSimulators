# Second-Order RLC Transients: Natural, Step, and Complete Time-Domain Response

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. Characteristic Equation, Neper Frequency $\alpha$, and Damping Ratio $\zeta$

Circuits containing two independent energy-storage elements (typically one inductor $L$ and one capacitor $C$) evolve according to a linear second-order constant-coefficient ordinary differential equation of canonical form:

$$\frac{d^2 x}{dt^2} + 2\alpha \frac{dx}{dt} + \omega_0^2 x = \frac{d^2 x}{dt^2} + 2\zeta\omega_0 \frac{dx}{dt} + \omega_0^2 x = f(t), \qquad \zeta \triangleq \frac{\alpha}{\omega_0},$$

where $\omega_0 = 1/\sqrt{LC}$ is the **undamped natural frequency** ($\text{rad/s}$), $\alpha$ is the **Neper frequency** or exponential attenuation rate ($\text{s}^{-1}$), and $\zeta$ is the dimensionless **damping ratio**. For canonical single-loop and single-node prototypes:

- **Series $RLC$:** $\alpha_{\mathrm{series}} = \frac{R}{2L}$, $\zeta_{\mathrm{series}} = \frac{R}{2}\sqrt{\frac{C}{L}}$, critical resistance $R_{\mathrm{crit,s}} = 2\sqrt{L/C}$.
- **Parallel $RLC$:** $\alpha_{\mathrm{parallel}} = \frac{1}{2RC}$, $\zeta_{\mathrm{parallel}} = \frac{1}{2R}\sqrt{\frac{L}{C}}$, critical resistance $R_{\mathrm{crit,p}} = \frac{1}{2}\sqrt{L/C}$.

Observe the exact **series–parallel duality**: increasing $R$ *increases* damping in a series loop (higher resistance impedes circulating current), whereas increasing $R$ *decreases* damping in a parallel tank (higher shunt resistance bleeds less dissipative current from the $LC$ exchange, approaching lossless oscillation as $R \to \infty$).

For any finite switching event at $t = 0$ free of capacitor-voltage loops or inductor-current cutsets (no impulsive Dirac spikes), the physical energy-state variables **inductor current $i_L$ and capacitor voltage $v_C$ remain strictly continuous across $t = 0$**:

$$i_L(0^+) = i_L(0^-), \qquad v_C(0^+) = v_C(0^-).$$

All post-switching branch variables and first derivatives—specifically $dv_C(0^+)/dt = i_C(0^+)/C$ and $di_L(0^+)/dt = v_L(0^+)/L$—must be computed strictly from the **$t = 0^+$ circuit topology** by replacing $L$ with a current source $i_L(0^+)$ and $C$ with a voltage source $v_C(0^+)$.

## 2. First-Principles Derivation: Complete Second-Order Solution, Logarithmic Decrement, and Energy-Envelope Decay

### 2.1 Generalized Second-Order $RLC$ Differential Equation and Three Root Regimes

Apply KVL around a series $RLC$ loop driven by a step source $v_s(t) = V_s\,u(t)$:

$$R\,i(t) + L\frac{di}{dt} + v_C(t) = V_s, \qquad i(t) = C\frac{dv_C}{dt}.$$

Substituting $i = C\,\dot{v}_C$ eliminates current and produces the forced second-order ODE directly in capacitor voltage $v_C(t)$ (dually, writing KCL on a parallel $RLC$ circuit driven by step current $I_s\,u(t)$ with $v = L\,\dot{i}_L$ gives the identical form in $i_L(t)$):

$$\frac{d^2 v_C}{dt^2} + \frac{R}{L}\frac{dv_C}{dt} + \frac{1}{LC}v_C = \frac{V_s}{LC} \implies \ddot{x} + 2\zeta\omega_0\dot{x} + \omega_0^2 x = \omega_0^2 x_\infty,$$

where $x_\infty = V_s$ is the DC steady-state particular solution ($t \to \infty$). Writing the complete response as $x(t) = x_\infty + x_n(t)$ leaves the homogeneous ODE $\ddot{x}_n + 2\alpha\dot{x}_n + \omega_0^2 x_n = 0$. Substituting the exponential ansatz $x_n(t) = A e^{st}$ yields the characteristic polynomial $s^2 + 2\alpha s + \omega_0^2 = 0$, with exact roots

$$s_{1,2} = -\alpha \pm \sqrt{\alpha^2 - \omega_0^2} = -\zeta\omega_0 \pm \omega_0\sqrt{\zeta^2 - 1}.$$

Three qualitatively distinct transient regimes arise according to the sign of $\zeta - 1$:
1. **Overdamped ($\zeta > 1$, $\alpha > \omega_0$):** Two distinct real negative roots $s_1, s_2 < 0$, yielding $x(t) = x_\infty + A_1 e^{s_1 t} + A_2 e^{s_2 t}$. The slower pole $s_1 = -\omega_0(\zeta - \sqrt{\zeta^2 - 1})$ dominates late-time settling; as $\zeta \gg 1$, $s_1 \approx -\omega_0/(2\zeta)$ becomes arbitrarily sluggish.
2. **Critically Damped ($\zeta = 1$, $\alpha = \omega_0$):** Repeated root $s_{1,2} = -\alpha$. Reduction of order introduces the secular factor $t e^{-\alpha t}$, yielding $x(t) = x_\infty + (A_1 + A_2 t)e^{-\alpha t}$—the unique fastest non-oscillatory return to steady state for fixed $\omega_0$.
3. **Underdamped ($0 < \zeta < 1$, $\alpha < \omega_0$):** Complex conjugate roots $s_{1,2} = -\alpha \pm j\omega_d$ with **damped oscillation frequency** $\omega_d \triangleq \sqrt{\omega_0^2 - \alpha^2} = \omega_0\sqrt{1 - \zeta^2}$, giving
   $$x(t) = x_\infty + e^{-\alpha t}\bigl(B_1 \cos\omega_d t + B_2 \sin\omega_d t\bigr).$$
   For a zero-initial-energy step response ($x(0^+) = 0$, $\dot{x}(0^+) = 0$), matching boundary conditions yields $B_1 = -x_\infty$ and $B_2 = -(\alpha/\omega_d)x_\infty$. Setting $\dot{x}(t) = \frac{\omega_0^2}{\omega_d}x_\infty e^{-\alpha t}\sin(\omega_d t) = 0$ locates the first peak at $t_p = \pi / \omega_d$, proving the exact fractional **step overshoot**:
   $$M_p = \frac{x(t_p) - x_\infty}{x_\infty} = \exp\!\left(-\frac{\pi\alpha}{\omega_d}\right) = \exp\!\left(-\frac{\pi\zeta}{\sqrt{1 - \zeta^2}}\right).$$

Crucially, the two integration constants $(A_1, A_2)$ or $(B_1, B_2)$ are always fixed by matching the **complete** response $x(0^+) = x_\infty + x_n(0^+)$ and $\dot{x}(0^+) = \dot{x}_n(0^+)$, never by matching $x_n(0^+)$ alone!

### 2.2 Logarithmic Decrement $\delta$ and Exact Damping Extraction

In bench diagnostics of an underdamped ringdown $x_n(t) = C_0 e^{-\alpha t}\cos(\omega_d t + \phi)$, local positive peaks occur periodically every damped cycle $T_d = 2\pi / \omega_d$ (specifically where $\dot{x}_n(t) = 0 \implies \tan(\omega_d t + \phi) = -\alpha/\omega_d$, so $\cos(\omega_d t + \phi)$ takes the *identical* value at every peak $t_0, t_0 + T_d, \dots, t_0 + m T_d$!). Taking the ratio of the initial peak to the peak $m$ full cycles later cancels both $C_0$ and $\cos(\omega_d t + \phi)$ identically:

$$\frac{x_n(t_0)}{x_n(t_0 + m T_d)} = \frac{C_0 e^{-\alpha t_0}}{C_0 e^{-\alpha(t_0 + m T_d)}} = e^{m \alpha T_d}.$$

Defining the **logarithmic decrement** $\delta$ as the natural logarithm of the single-cycle peak ratio gives

$$\delta \triangleq \frac{1}{m}\ln\!\left(\frac{x_n(t_0)}{x_n(t_0 + m T_d)}\right) = \alpha T_d = \frac{2\pi\alpha}{\omega_d} = \frac{2\pi\zeta}{\sqrt{1 - \zeta^2}}.$$

Squaring both sides, $\delta^2(1 - \zeta^2) = 4\pi^2\zeta^2 \implies \zeta^2(4\pi^2 + \delta^2) = \delta^2$, yields the exact closed-form inversion for damping ratio $\zeta$ directly from measured oscilloscope ringdown peaks:

$$\zeta = \frac{\delta}{\sqrt{4\pi^2 + \delta^2}}, \qquad \omega_0 = \frac{2\pi}{T_d\sqrt{1 - \zeta^2}}.$$

Measuring across $m = 3\text{–}10$ cycles averages out single-peak cursor jitter and isolates $\zeta$ and $\omega_0$ cleanly even without knowing $R, L,$ or $C$ beforehand. Notice also that for light damping ($\zeta \ll 1$), $\delta \approx 2\pi\zeta = \pi / Q$, so the number of cycles to decay to $1/e$ of initial amplitude is $N_{1/e} = 1/\delta \approx Q / \pi$.

### 2.3 Stored-Energy Envelope Decay and Lyapunov Stability Balance

Consider a source-free series or parallel $RLC$ circuit with $R, L, C > 0$. The total instantaneous stored electromagnetic energy is

$$W(t) = W_L(t) + W_C(t) = \frac{1}{2}L\,i_L^2(t) + \frac{1}{2}C\,v_C^2(t) \ge 0.$$

Differentiating $W(t)$ with respect to time and applying KVL (series: $v_L + v_C = -R i_L$, $i_C = i_L$) or KCL (parallel: $i_L + i_C = -v_C/R$, $v_L = v_C$) yields an exact instantaneous power balance:

$$\frac{dW}{dt} = L i_L \frac{di_L}{dt} + C v_C \frac{dv_C}{dt} = i_L v_L + v_C i_C = -P_R(t) = \begin{cases} -R\,i_L^2(t) \le 0 & (\text{series}), \\ -v_C^2(t)/R \le 0 & (\text{parallel}). \end{cases}$$

Because $W(t)$ is strictly positive definite and $dW/dt \le 0$ (vanishing only at momentary zero-crossings where energy has temporarily rotated into the lossless element, never identically except at the origin), $W(t)$ serves as an exact **Lyapunov function** proving asymptotic stability of every passive positive-$RLC$ circuit. Furthermore, because both $i_L(t)$ and $v_C(t)$ decay with envelope $e^{-\alpha t}$, their squares—and thus the cycle-averaged stored energy $\overline{W}(t)$—decay at **twice the Neper rate**:

$$\overline{W}(t) = W_0\,e^{-2\alpha t} = W_0\,e^{-2\zeta\omega_0 t} = W_0\,e^{-\omega_0 t / Q}, \qquad \tau_E = \frac{1}{2\alpha} = \frac{Q}{\omega_0}.$$

At low damping ($\zeta \ll 1$), fractional energy lost per oscillation cycle is $\Delta W / W \approx 2\alpha T_d \approx 4\pi\zeta = 2\pi / Q$, bridging time-domain transient decay directly to frequency-domain resonance quality factor $Q = 1/(2\zeta)$!

## 3. Quantitative Scaling & Regime Comparison Table

| Damping Regime | Damping Ratio $\zeta$ | Pole Locations $s_{1,2}$ | Step Overshoot $M_p$ | Log Decrement $\delta$ | Transient Energy Envelope & Settling |
| --- | --- | --- | --- | --- | --- |
| Lossless $LC$ tank | $\zeta = 0$ | $\pm j\omega_0$ (imaginary axis) | $100\%$ (sustained) | $0$ | $W(t) = W_0$ constant; never settles |
| Lightly underdamped | $\zeta = 0.100$ | $-\omega_0(0.100 \pm j0.995)$ | $72.9\%$ | $0.6315$ | Slow decay ($\tau_E = 5/\omega_0$); strong ringing |
| Moderately underdamped | $\zeta = 0.200$ | $-\omega_0(0.200 \pm j0.980)$ | $52.7\%$ | $1.2825$ | $\omega_d = 0.980\,\omega_0$; energy halves in $0.276\,T_d$ |
| Butterworth-damped | $\zeta = 0.7071$ | $-\omega_0(0.707 \pm j0.707)$ | $4.32\%$ | $6.283$ ($2\pi$) | Minimal overshoot with fast rise time |
| Critically damped | $\zeta = 1.000$ | $-\omega_0, -\omega_0$ (repeated) | $0\%$ | $\infty$ | Fastest monotonic settling ($2\%$ in $5.83/\omega_0$) |
| Heavily overdamped | $\zeta = 2.000$ | $-0.268\,\omega_0,\ -3.732\,\omega_0$ | $0\%$ | N/A | Dominated by slow tail $e^{-0.268\omega_0 t}$ |

## 4. Worked Example: Underdamped Parallel $RLC$ Natural Parameters and Waveform

Consider a synthetic parallel $RLC$ circuit with $R = 250\ \Omega$, $L = 10.0\text{ mH}$, and $C = 1.00\ \mu\text{F}$, initialized with $v_C(0^-) = 12.0\text{ V}$, $i_L(0^-) = 0\text{ A}$, and zero external source for $t \ge 0$.

1. **Natural frequency, damping, and regime:**
   $$\omega_0 = \frac{1}{\sqrt{0.010 \times 1.00 \times 10^{-6}}} = 10{,}000\text{ rad/s}, \qquad \alpha = \frac{1}{2 \times 250 \times 1.00 \times 10^{-6}} = 2000\text{ s}^{-1}.$$
   The damping ratio is $\zeta = \alpha / \omega_0 = 2000 / 10{,}000 = 0.200 < 1$ (underdamped), with damped frequency
   $$\omega_d = \omega_0\sqrt{1 - \zeta^2} = 10{,}000\sqrt{1 - 0.04} = 9798.0\text{ rad/s}.$$
2. **Initial conditions and complete waveform:** At $t = 0^+$, $v(0^+) = 12.0\text{ V}$, $i_L(0^+) = 0$, and KCL gives $i_C(0^+) = -v(0^+)/R = -12.0/250 = -0.0480\text{ A}$, so $\frac{dv(0^+)}{dt} = \frac{-0.0480}{1.00 \times 10^{-6}} = -48{,}000\text{ V/s}$. Writing $v(t) = e^{-2000 t}(B_1 \cos 9798 t + B_2 \sin 9798 t)$ yields $B_1 = 12.0\text{ V}$ and $-\alpha B_1 + \omega_d B_2 = -48{,}000 \implies B_2 = \frac{-48{,}000 + 24{,}000}{9798.0} = -2.449\text{ V}$.
3. **Logarithmic decrement and energy time constant check:** Each full damped period $T_d = 2\pi / 9798 = 0.6413\text{ ms}$ decays the amplitude by $\delta = 2000 \times 0.6413 \times 10^{-3} = 1.2825$ (factor $e^{-1.2825} = 0.2773$ per cycle), while initial stored energy $W_0 = \frac{1}{2}(1.00 \times 10^{-6})(12.0)^2 = 72.0\ \mu\text{J}$ decays with energy time constant $\tau_E = 1/(2\alpha) = 0.250\text{ ms}$.

## 5. Model Breakdown & Bench Confounders

1. **Switch Bounce and Finite Rise Time:** Mechanical switches bounce over $1\text{–}10\text{ ms}$ and signal-generator steps have finite slew rates; fast $RLC$ tanks with $T_d < 100\ \mu\text{s}$ ring repeatedly on every bounce, corrupting $t = 0^+$ derivative matching unless driven by a clean solid-state step generator.
2. **Parasitic Winding ESR and Function-Generator Output Impedance ($50\ \Omega$):** A standard $50\ \Omega$ signal generator sits directly in series with a series $RLC$ test loop, adding $50\ \Omega$ to $R$ and often pushing a nominally underdamped circuit into the overdamped regime; similarly, inductor ESR ($R_s$) transforms a nominal parallel $RLC$ into a third-order/modified-damping network.
3. **Degenerate Impulsive Topologies ($C$-Loops and $L$-Cutsets):** Closing a switch directly between two capacitors at unequal initial voltages violates $v_C(0^+) = v_C(0^-)$ and mathematically generates a Dirac current impulse $\delta(t)$ that dissipates half the differential energy across parasitic trace resistance regardless of how small $R$ becomes!
4. **Inductor Core Saturation During Initial Surge:** Peak current during an underdamped step transient can reach nearly $2\times$ steady-state or $V_s\sqrt{C/L}$; if that peak saturates a ferrite core, $L$ drops mid-cycle and distorts the oscillation period $T_d$ non-uniformly across successive peaks.

All second-order transient circuits and parameters in this module are original synthetic teaching models carrying no power-electronic snubber qualification, utility switching, or clinical safety claims.
