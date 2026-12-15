# Harmonically Forced SDOF Vibrations, Resonance Magnification, Transmissibility, and Coupled Trade-Offs

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Steady-State Harmonic Response and Magnification Factor

When an SDOF spring–mass–damper is driven by harmonic force $F_0\sin(\omega t)$, the governing ODE is $m\ddot{x} + c\dot{x} + k x = F_0\sin(\omega t)$. After transient free decay dies out, the steady-state particular solution oscillates at the **driving frequency** $\omega$ with amplitude $X$ and lagging phase angle $\phi$:

$$x_{\text{ss}}(t) = X\sin(\omega t - \phi), \qquad X = \frac{F_0 / k}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}, \qquad \phi = \operatorname{atan2}\left(2\zeta r,\,1 - r^2\right),$$

where $r = \omega / \omega_n$ is the dimensionless frequency ratio. The dimensionless **magnification factor** $M(r, \zeta) = X / (F_0/k)$ peaks near $r = 1$ (specifically at $r_{\text{peak}} = \sqrt{1 - 2\zeta^2}$ for $\zeta < 1/\sqrt{2}$); at exact undamped resonance $r = 1$, $M(1, \zeta) = 1 / (2\zeta)$ and phase lag passes exactly through $\phi = 90^\circ$ regardless of $\zeta > 0$.

For **rotating unbalance** ($m_e e$ at angular speed $\omega$ on total machine mass $M_{\text{tot}}$), centrifugal excitation grows quadratically as $F_0 = m_e e\,\omega^2$, yielding:

$$X = \frac{(m_e e / M_{\text{tot}})\,r^2}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}.$$

Notice that as $r \to \infty$, unbalance amplitude approaches the finite ceiling $X \to m_e e / M_{\text{tot}}$ rather than zero!

## 2. Force and Base Transmissibility and the $r > \sqrt{2}$ Crossover

The amplitude $F_T$ of total force transmitted through spring and parallel dashpot to the foundation—equivalently, the steady displacement transmissibility $Y_{\text{out}}/Y_{\text{base}}$ under harmonic base motion—is governed by the **transmissibility ratio** $T_R$:

$$T_R = \frac{F_T}{F_0} = \frac{\sqrt{1 + (2\zeta r)^2}}{\sqrt{(1 - r^2)^2 + (2\zeta r)^2}}.$$

Evaluating $T_R = 1$ reveals a universal crossover at $r = \sqrt{2} \approx 1.414$:
- **Amplification zone ($0 < r < \sqrt{2}$):** $T_R > 1$ for all $\zeta > 0$; adding damping reduces the resonance peak sharply.
- **Isolation zone ($r > \sqrt{2}$):** $T_R < 1$ for all $\zeta > 0$, yet **increasing $\zeta$ increases $T_R$** because the dashpot creates a stiff high-frequency bypass ($c\omega$) around the spring! At large $r \gg 1$ with nonzero $\zeta > 0$, $T_R \sim 2\zeta / r$ rather than $1/r^2$.

## 3. Coupled Multi-Constraint Isolation Trade-Offs

Designing a mechanical mount involves competing physical constraints:
1. Lowering spring stiffness $k$ lowers $\omega_n = \sqrt{k/m}$, pushes $r = \omega/\omega_n$ deeper into $r > \sqrt{2}$, and lowers $T_R$, **but** simultaneously increases static sag $\delta_{\text{st}} = mg/k$ and lowers buckling/sway stability.
2. Raising damping $\zeta$ protects the system when ramping up through resonance ($r = 1$), **but** degrades steady-state isolation $T_R$ at operating speeds $r > \sqrt{2}$.

## 4. Worked Example: Rotating Unbalance and Force Transmissibility

A synthetic compressor ($M_{\text{tot}} = 50.0\text{ kg}$, unbalance $m_e e = 0.0200\text{ kg}\cdot\text{m}$) rests on an isolator ($k = 18{,}000\text{ N/m}$, $\zeta = 0.12$) operating at $\omega = 45.0\text{ rad/s}$:
1. **Frequency ratio:** $\omega_n = \sqrt{18{,}000 / 50.0} = 18.974\text{ rad/s}$, so $r = 45.0 / 18.974 = 2.3717 > \sqrt{2}$.
2. **Denominator:** $\sqrt{(1 - 2.3717^2)^2 + (2 \times 0.12 \times 2.3717)^2} = \sqrt{(-4.6250)^2 + 0.5692^2} = 4.6599$.
3. **Amplitude and transmissibility:**
   $$X = \frac{(0.0200 / 50.0)(2.3717)^2}{4.6599} = 4.828 \times 10^{-4}\text{ m} = 0.4828\text{ mm}, \qquad T_R = \frac{\sqrt{1 + 0.5692^2}}{4.6599} = 0.2470.$$
   Transmitted force is $F_T = (0.0200 \times 45.0^2)(0.2470) = 40.50 \times 0.2470 = 10.00\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Steady-state frequency formulas ignore initial startup transients through $r = 1$, nonlinear elastomeric stiffness hardening, and multi-axis rocking coupling. Closed-loop active isolation and vibration qualification standards are deferred to `feedback-control`.
