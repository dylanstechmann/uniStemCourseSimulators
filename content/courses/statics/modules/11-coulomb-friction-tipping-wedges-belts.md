# Coulomb Dry Friction, Tipping vs. Slipping, Self-Locking Wedges, and Capstan Belt Friction

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Dry Amontons-Coulomb Friction Inequality

Between dry, unlubricated contacting solid surfaces, tangential static friction force $F$ opposes impending relative sliding up to a maximum capacity proportional to the normal contact force $N$ and independent of apparent contact area (Amontons' laws):

$$|F| \le F_{\max} = \mu_s N, \qquad \phi_s = \arctan\mu_s,$$

where $\mu_s$ is the dimensionless **coefficient of static friction** and $\phi_s$ is the **static friction angle** defining the half-angle of the friction cone around the surface normal. A cardinal rule in engineering statics is **never** to set $F = \mu_s N$ automatically: whenever a body rests in equilibrium strictly below impending slip, $F$ is an independent unknown solved from equilibrium and subsequently verified against $|F| \le \mu_s N$. Only at **impending motion** does $|F|$ saturate at $\mu_s N$. Once sliding begins, kinetic friction opposes the relative velocity vector with magnitude $F_k = \mu_k N$, typically with $\mu_k < \mu_s$.

## 2. Competing Failure Modes and Capstan Belts

Dry friction interacts nonlinearly with rigid-body geometry across three classical statics applications:
- **Slipping vs. tipping of rigid blocks:** Horizontal loads applied at height $h$ above a flat base can initiate sliding ($F = \mu_s N$) or overturning about the leading toe ($N$ concentrated at edge $x_N = b/2$). Whichever load threshold is smaller governs initial motion.
- **Wedges and power screws:** Inclined mechanical advantage coupled with Coulomb friction amplifies lifting forces while enabling **self-locking** when friction prevents backward motion upon load release.
- **Flat belts and capstan drums:** Wrapping a flexible belt around a stationary drum multiplies slack-side tension $T_1$ exponentially into tight-side tension $T_2 = T_1 e^{\mu_s \beta}$ independently of drum radius.

## 3. First-Principles Derivation: Slip-vs-Tip Inequality, Self-Locking Screws & Wedges, and the Euler-Eytelwein Equation

### 3.1 Exact Slip-vs-Tip Competition Inequality

Consider a uniform rectangular block of weight $W$, full base width $b$ (half-width $a = b/2$), resting on a horizontal floor with static friction coefficient $\mu_s$, pushed horizontally rightward by force $P$ at elevation $h$ above the floor. Represent the distributed floor contact pressure by its net upward normal resultant $N$ located at horizontal eccentricity $x_N \in [0, a]$ ahead of the centerline, plus leftward friction force $F$. Planar equilibrium gives:

$$\sum F_y = N - W = 0 \implies N = W, \qquad \sum F_x = P - F = 0 \implies F = P,$$
$$\sum M_{\text{center-base}} = W(0) + N x_N - P h = 0 \implies x_N = \frac{P h}{W}.$$

Equilibrium without motion requires **both** physical contact inequalities simultaneously:
1. **No-slip bound:** $F \le \mu_s N \iff P \le P_{\text{slip}} = \mu_s W$.
2. **No-tip bound (normal resultant remains inside base):** $x_N \le a = b/2 \iff P \le P_{\text{tip}} = \frac{W a}{h} = \frac{W b}{2h}$.

Comparing $P_{\text{slip}}$ against $P_{\text{tip}}$ produces the dimensionless **slip-vs-tip competition inequality**:

$$\frac{P_{\text{tip}}}{P_{\text{slip}}} = \frac{a}{\mu_s h} = \frac{b}{2\mu_s h} \implies \begin{cases} \dfrac{h}{a} < \dfrac{1}{\mu_s} \ \left(\text{i.e. } \dfrac{h}{b} < \dfrac{1}{2\mu_s}\right) & \text{slipping governs first}, \\[8pt] \dfrac{h}{a} > \dfrac{1}{\mu_s} \ \left(\text{i.e. } \dfrac{h}{b} > \dfrac{1}{2\mu_s}\right) & \text{tipping governs first}. \end{cases}$$

When tipping governs, $P = P_{\text{tip}} < P_{\text{slip}}$, so the toe friction force equals $F = P_{\text{tip}} < \mu_s W$—strictly non-impending slip!

### 3.2 Self-Locking Power Screws and Wedges: Angle Limits and Efficiency Ceiling

First consider a **square-threaded power screw** of mean thread radius $r_m$ and lead $L$ per revolution lifting axial load $W$. Unwrapping one full thread turn produces an inclined plane of slope angle (lead angle) $\lambda = \arctan\!\left(\frac{L}{2\pi r_m}\right)$, pushed horizontally by equivalent circumferential force $Q = M / r_m$ with dry thread friction angle $\phi_s = \arctan\mu_s$. Combine normal $N$ and impending friction $F = \mu_s N$ into resultant contact vector $\mathbf{R}$ tilted by $\phi_s$ from the incline normal (opposing motion):
- **Impending upward lifting ($\mathbf{R}$ tilted at $\lambda + \phi_s$ from vertical):** Balancing $R\cos(\lambda + \phi_s) = W$ and $R\sin(\lambda + \phi_s) = Q_{\text{raise}}$ yields
  $$Q_{\text{raise}} = W\tan(\lambda + \phi_s) \implies M_{\text{raise}} = W r_m \tan(\lambda + \phi_s).$$
- **Impending downward lowering ($\mathbf{R}$ tilted at $\phi_s - \lambda$ to oppose downward slip):**
  $$M_{\text{lower}} = W r_m \tan(\phi_s - \lambda).$$

Thus a positive unwinding torque ($M_{\text{lower}} \ge 0$) is required to lower the load—meaning the screw **self-locks** against back-driving under load $W$—if and only if

$$\lambda \le \phi_s = \arctan\mu_s.$$

Compute the mechanical lifting efficiency $\eta = M_{\text{ideal}}(\phi_s=0) / M_{\text{raise}} = \frac{\tan\lambda}{\tan(\lambda + \phi_s)}$. At the exact self-locking boundary $\lambda = \phi_s$, using $\tan(2\phi_s) = \frac{2\tan\phi_s}{1 - \tan^2\phi_s}$ proves the classical **sub-50% self-locking efficiency theorem**:

$$\eta\big|_{\lambda = \phi_s} = \frac{\tan\phi_s}{\tan(2\phi_s)} = \frac{1 - \mu_s^2}{2} < 0.500 \quad (\text{for any } \mu_s > 0).$$

Now extend to a **two-interface massless wedge** of apex angle $\theta$ lifting weight $W$ against a smooth vertical guide wall, with static friction $\mu_s = \tan\phi_s$ on *both* upper and lower wedge faces. On the upper block (vertical balance against inclined resultant $R_1$ at angle $\theta + \phi_s$ from vertical), $R_1\cos(\theta + \phi_s) = W$, so horizontal thrust on the wedge is $R_1\sin(\theta + \phi_s) = W\tan(\theta + \phi_s)$. On the horizontal bottom floor, vertical balance gives $N_2 = W$ and impending friction $F_2 = \mu_s W$. Summing horizontal forces on the wedge gives

$$P_{\text{drive}} = W\left[\tan(\theta + \phi_s) + \mu_s\right], \qquad P_{\text{retract}} = W\left[\tan(\phi_s - \theta) + \mu_s\right].$$

Writing $\mu_s = \tan\phi_s$, retraction requires positive pull $P_{\text{retract}} \ge 0 \iff \tan(\phi_s - \theta) + \tan\phi_s \ge 0 \iff \phi_s - \theta \ge -\phi_s$, proving the double-interface wedge **self-locking criterion** $\theta \le 2\phi_s$ (reducing to $\theta \le \phi_s$ if the floor interface is frictionless on rollers).

### 3.3 Differential Derivation of the Euler-Eytelwein Capstan Belt Equation

Consider a flexible, inextensible flat belt wrapped around a fixed stationary cylinder of radius $R$ over total contact angle $\beta$ (in **radians**), at impending slip toward tight side $T_2 > T_1$. Isolate an infinitesimal belt element subtending angle $d\theta$ with end tensions $T$ and $T + dT$, radial normal reaction $dN$, and impending friction $dF = \mu_s\,dN$ opposing slip toward $T_2$:
1. **Radial equilibrium ($\sum F_n = 0$):**
   $$dN - T\sin\!\left(\frac{d\theta}{2}\right) - (T + dT)\sin\!\left(\frac{d\theta}{2}\right) = 0.$$
   Using $\sin(d\theta/2) = \frac{d\theta}{2} + O(d\theta^3)$ and dropping second-order $dT\,d\theta$ yields $dN = T\,d\theta$.
2. **Tangential equilibrium ($\sum F_t = 0$):**
   $$(T + dT)\cos\!\left(\frac{d\theta}{2}\right) - T\cos\!\left(\frac{d\theta}{2}\right) - dF = 0.$$
   Using $\cos(d\theta/2) = 1 - O(d\theta^2)$ yields $dT = dF = \mu_s\,dN = \mu_s T\,d\theta$.
3. **Separation of variables and integration across $[0, \beta]$:**
   $$\int_{T_1}^{T_2} \frac{dT}{T} = \int_0^{\beta} \mu_s\,d\theta \implies \ln\!\left(\frac{T_2}{T_1}\right) = \mu_s \beta \implies \frac{T_2}{T_1} = e^{\mu_s \beta}.$$

Remarkably, drum radius $R$ cancels completely from both radial and tangential balances: a small bollard and a giant capstan with identical $\mu_s$ and wrap angle $\beta$ yield identical holding ratio $e^{\mu_s\beta}$! For a **V-belt** seated in a sheave groove of included angle $2\gamma$, the two inclined sidewalls amplify normal force by $1/\sin\gamma$, replacing $\mu_s$ with $\mu_{\text{eff}} = \mu_s / \sin\gamma$ in the exponent.

## 4. Quantitative Scaling and Regime Comparison

| Friction Subsystem & Parameter Regime | Governing Formula | $\mu_s = 0.20$ | $\mu_s = 0.30$ | $\mu_s = 0.40$ | Sensitivity / Regime Note |
| --- | --- | ---: | ---: | ---: | --- |
| Slip-tip critical aspect ratio $(h/a)_{\text{crit}}$ | $1 / \mu_s$ | $5.00$ | $3.33$ | $2.50$ | Higher $\mu_s$ lowers tipping aspect ratio |
| Single-face screw/wedge lock angle $\phi_s$ | $\arctan\mu_s$ | $11.31^\circ$ | $16.70^\circ$ | $21.80^\circ$ | Max efficiency at lock $< 50\%$ |
| Double-face wedge lock angle $2\phi_s$ | $2\arctan\mu_s$ | $22.62^\circ$ | $33.40^\circ$ | $43.60^\circ$ | Self-locks when $\theta \le 2\phi_s$ |
| Capstan $0.5$ turn ($\beta = \pi$) | $T_2 / T_1 = e^{\mu_s \pi}$ | $1.874$ | $2.566$ | $3.514$ | Moderate tension amplification |
| Capstan $1.5$ turns ($\beta = 3\pi$) | $T_2 / T_1 = e^{3\mu_s \pi}$ | $6.586$ | $16.90$ | $43.38$ | Strong exponential sensitivity to $\mu_s$ |
| Capstan $3.0$ turns ($\beta = 6\pi$) | $T_2 / T_1 = e^{6\mu_s \pi}$ | $43.38$ | $285.7$ | $1882$ | A $25\%$ drop in $\mu_s$ slashes holding load by $>75\%$ |

## 5. Worked Example: Competing Slip-Tip Block and Capstan Drum

Consider a uniform $400\text{ N}$ block (base width $b = 0.60\text{ m}$, half-width $a = 0.30\text{ m}$, $\mu_s = 0.40$) pushed horizontally at height $h = 0.90\text{ m}$:

1. **Dimensionless regime check:** $h/a = 0.90 / 0.30 = 3.00 > 1/\mu_s = 2.50$, immediately forecasting tipping first.
2. **Threshold verification:** $P_{\text{slip}} = 0.40(400) = 160.0\text{ N}$ vs. $P_{\text{tip}} = 400(0.30 / 0.90) = 133.3\text{ N}$. Since $133.3\text{ N} < 160.0\text{ N}$, tipping governs with non-impending toe friction $F = 133.3\text{ N} < 160.0\text{ N}$.
3. **Capstan wrap:** A flat rope wrapping $\beta = \pi\text{ rad}$ ($180^\circ$) around a stationary bollard with $\mu_s = 0.30$ and slack tension $T_1 = 100\text{ N}$ sustains tight-side tension $T_2 = 100\,e^{0.30 \pi} = 256.6\text{ N}$ at impending slip. Adding one full extra turn ($\beta = 3\pi$) multiplies holding capacity to $100\,e^{0.90\pi} = 1690\text{ N}$.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Exponential contamination sensitivity in capstans:** Moisture, oil mist, or polished glazing that cuts $\mu_s$ from $0.40$ to $0.25$ on a 2-turn wrap ($\beta = 4\pi$) reduces $e^{\mu_s\beta}$ from $152.4$ to $23.1$—an $85\%$ collapse in holding capacity!
- **Stick-slip Stribeck vibration:** Because $\mu_k < \mu_s$, elastic compliance in cables or screw columns stores strain energy before breakaway and releases it suddenly upon slip, triggering chatter or sudden load drop even near theoretical self-locking angles.
- **High-speed centrifugal belt lift-off:** In moving belt drives at speed $v$ with mass per length $\rho_L$, radial inertia reduces net drum normal force to $dN = (T - \rho_L v^2)\,d\theta$, modifying the capstan law to $(T_2 - T_c)/(T_1 - T_c) = e^{\mu_s\beta}$ with $T_c = \rho_L v^2$.
- **Toe crushing and finite edge rounding:** Tipping assumes a knife-sharp rigid toe at $x_N = a$; yielding or chamfered block edges shift the actual pivot inward and reduce $P_{\text{tip}}$.

### 6.2 Scope Boundaries

All friction bounds, wedge/screw locking calculations, and capstan belt tensions above are synthetic rigid-body educational models. Brake thermal fade, lubricated hydrodynamic tribology, hoist safety factors, and PE certification lie outside this formative statics course.
