# Serviceability, Time-Dependent Deflections, and Geotechnical Monitoring

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or field instrumentation calibration authority.

## 1. Branson Effective Moment of Inertia and Concrete Creep Deflections

Even when reinforced concrete beams satisfy ultimate flexural strength ($\phi M_n \ge M_u$), excessive service-load deflection can crack interior partitions or pond roof drainage. Before service moment $M_a$ reaches cracking moment $M_{cr} = f_r I_g / y_t$ ($f_r = 0.62\sqrt{f'_c}$ in $\text{MPa}$), gross uncracked stiffness $I_g$ governs deflection. Once $M_a > M_{cr}$, flexural cracks reduce member stiffness locally while tension stiffening in uncracked segments keeps average stiffness above the fully cracked moment of inertia $I_{cr}$. Branson's empirical transition weights $I_g$ and $I_{cr}$ by the cube of the cracking ratio:

$$I_e = \left(\frac{M_{cr}}{M_a}\right)^3 I_g + \left[1 - \left(\frac{M_{cr}}{M_a}\right)^3\right] I_{cr} \le I_g.$$

Under sustained gravity loads (dead load plus sustained live fraction), concrete creep and drying shrinkage gradually double or triple immediate elastic deflections. Compression reinforcement ratio $\rho' = A'_s / (b d)$ restrains shrinkage warping and creep curvature, reducing the long-term deflection multiplier $\lambda_\Delta$:

$$\lambda_\Delta = \frac{\xi}{1 + 50\rho'}, \qquad \Delta_{\text{tot}} = \Delta_{\text{sus}}\left(1 + \lambda_\Delta\right) + \Delta_{L,\text{trans}},$$

where $\xi = 2.0$ for durations of 5 years or more and transient short-duration live deflection $\Delta_{L,\text{trans}}$ receives no creep amplification.

## 2. Geotechnical Instrumentation: Settlement Curves, Piezometers, and Inclinometers

Field monitoring verifies whether real soil deformations track consolidation and earth-pressure assumptions:
- **Hyperbolic settlement projection:** Fitting field settlement $S(t) = S_0 + \frac{t}{a + b t}$ linearly via $t / (S(t) - S_0) = a + b t$ yields asymptotic ultimate consolidation settlement $S_\infty = S_0 + 1/b$ once primary consolidation exceeds roughly $50\%$.
- **Vibrating-wire piezometers:** Measured excess pore pressure $u_t$ relative to initial post-load peak $u_0$ tracks effective consolidation degree $U_z = 1 - u_t / u_0$. If surface settlement plates plateau while piezometers still show large residual $u_t$, primary consolidation remains incomplete.
- **Inclinometers:** Profiling lateral casing deflection requires socketing the toe into stable rock or non-moving strata so trapezoidal summation $\delta(z) = \sum L_i \sin\theta_i$ integrates from a true zero-displacement datum.

## 3. Worked Example: Branson Stiffness, Creep Deflection, and Monitoring

1. **Branson and creep:** A beam with $I_g = 4500 \times 10^6\text{ mm}^4$, $I_{cr} = 1800 \times 10^6\text{ mm}^4$, $M_{cr} = 65.0\text{ kN}\cdot\text{m}$, and $M_a = 110.0\text{ kN}\cdot\text{m}$ has $(65/110)^3 = 0.2063$, yielding $I_e = 2357.1 \times 10^6\text{ mm}^4$. With $\Delta_{\text{sus}} = 9.50\text{ mm}$, $\Delta_L = 3.50\text{ mm}$, $\xi = 2.00$, and $\rho' = 0.0080$, $\lambda_\Delta = 2.00/1.40 = 1.4286$ and $\Delta_{\text{tot}} = 9.50(2.4286) + 3.50 = 26.57\text{ mm}$.
2. **Monitoring:** A hyperbolic slope $b = 0.0320\text{ mm}^{-1}$ with $S_0 = 4.00\text{ mm}$ projects $S_\infty = 35.25\text{ mm}$; piezometer decay from $60.0$ to $21.0\text{ kPa}$ indicates $U_z = 65.0\%$; and four $1.50\text{ m}$ inclinometer intervals ($\sin\theta_i = [0.0012, 0.0028, 0.0036, 0.0024]$) sum to $15.00\text{ mm}$ head deflection.

## 4. Model Assumptions and Scope Boundaries

Branson's cubic interpolation applies to uniformly loaded or simply supported spans at moderate reinforcement ratios and omits shrinkage restraint cracking from stiff supports. Hyperbolic fitting fails if secondary compression or fluctuating groundwater alters boundary conditions. Field calibration and monitoring sign-off remain excluded.
