# Serviceability, Time-Dependent Deflections, and Geotechnical Monitoring

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or field instrumentation calibration authority.

## 1. Branson Effective Moment of Inertia and Concrete Creep Deflections

Even when reinforced concrete beams satisfy ultimate flexural strength ($\phi M_n \ge M_u$), excessive service-load deflection can crack interior partitions, jam operable doors, or pond roof rainwater. Before applied service moment $M_a$ reaches cracking moment $M_{cr} = f_r I_g / y_t$ ($f_r = 0.62\sqrt{f'_c}$ in $\text{MPa}$ for normal-weight concrete), gross uncracked stiffness $I_g$ governs deflection. Once $M_a > M_{cr}$, flexural cracks reduce section stiffness locally while tension stiffening in uncracked concrete segments between cracks keeps span-averaged stiffness above the fully cracked moment of inertia $I_{cr}$. Branson's empirical transition weights $I_g$ and $I_{cr}$ by the cube of the cracking ratio:

$$I_e = \left(\frac{M_{cr}}{M_a}\right)^3 I_g + \left[1 - \left(\frac{M_{cr}}{M_a}\right)^3\right] I_{cr} \le I_g.$$

Under sustained gravity loads (dead load plus sustained live fraction), concrete viscoelastic creep and drying shrinkage gradually double or triple immediate elastic deflections. Compression reinforcement ratio $\rho' = A'_s / (b d)$ restrains shrinkage warping and carries creep-transferred compression, lowering the long-term deflection multiplier $\lambda_\Delta$:

$$\lambda_\Delta = \frac{\xi}{1 + 50\rho'}, \qquad \Delta_{\text{tot}} = \Delta_{\text{sus}}\left(1 + \lambda_\Delta\right) + \Delta_{L,\text{trans}},$$

where time-dependent factor $\xi = 2.0$ for sustained durations of $5$ years or longer ($1.0$ at $3$ months, $1.2$ at $6$ months, $1.4$ at $12$ months) and transient short-duration live deflection $\Delta_{L,\text{trans}}$ receives no creep amplification.

## 2. Geotechnical Instrumentation: Settlement Curves, Piezometers, and Inclinometers

Field monitoring verifies whether actual soil deformations track consolidation and earth-pressure assumptions:
- **Hyperbolic settlement projection:** Fitting field settlement $S(t) = S_0 + \frac{t}{a + b t}$ linearly via $t / (S(t) - S_0) = a + b t$ yields asymptotic ultimate consolidation settlement $S_\infty = S_0 + 1/b$ once primary consolidation exceeds roughly $50\%$.
- **Vibrating-wire piezometers:** Measured excess pore pressure $u_t$ relative to initial post-load peak $u_0$ tracks effective consolidation degree $U_z = 1 - u_t / u_0$. If surface settlement plates temporarily plateau while piezometers still show high residual $u_t$, primary consolidation remains incomplete and surcharge removal is premature.
- **Inclinometers:** Profiling lateral casing deflection requires socketing the casing toe into stable bedrock or non-moving strata so trapezoidal summation $\delta(z) = \sum L_i \sin\theta_i$ integrates from a verified zero-displacement datum.

## 3. First-Principles Derivation: Cracked Transformed Inertia $I_{cr}$ & Branson Stiffness, Creep Mechanics, and Floor Natural Frequency

### 3.1 Transformed Cracked Section $I_{cr}$ and Branson Curvature Averaging

At a cracked reinforced concrete cross section (rectangular width $b$, effective depth $d$, tension steel $A_s$, modular ratio $n_e = E_s / E_c$) under linear-elastic service stresses, concrete below neutral-axis depth $x_{cr} = k_d d$ carries zero tension and tension steel transforms into equivalent concrete area $n_e A_s$. Setting the first moment of transformed area about the neutral axis to zero solves $k_d$:

$$\frac{1}{2} b \left(k_d d\right)^2 - n_e A_s \left(d - k_d d\right) = 0 \implies k_d^2 + 2\rho n_e k_d - 2\rho n_e = 0,$$

where $\rho = A_s / (b d)$. Taking the positive quadratic root yields the exact elastic cracked neutral-axis ratio and cracked moment of inertia:

$$k_d = \sqrt{\left(\rho n_e\right)^2 + 2\rho n_e} - \rho n_e, \qquad I_{cr} = \frac{1}{3} b \left(k_d d\right)^3 + n_e A_s \left(d - k_d d\right)^2.$$

Between discrete flexural cracks, bond shear transfers tension back into intact concrete prisms, reducing average curvature $\bar{\kappa}$ below the naked cracked value $M_a / (E_c I_{cr})$. Branson modeled effective span-averaged flexural rigidity $E_c I_e$ by interpolating with the power law $(M_{cr}/M_a)^m$, finding $m = 3$ fits simply supported midspan deflections across typical reinforcement ratios while guaranteeing the physical bounds $I_e \to I_g$ as $M_a \to M_{cr}^+$ and $I_e \to I_{cr}$ as $M_a / M_{cr} \gg 1$. Integrating curvature $\kappa(x) = M(x)/(E_c I_e)$ twice along a simply supported span $L$ under uniform service load $w$ proves immediate elastic midspan deflection:

$$\Delta_i = \frac{5 w L^4}{384 E_c I_e}.$$

### 3.2 Viscoelastic Creep Curvature and Compression-Steel Restraint ($\lambda_\Delta$)

Under sustained compressive stress $\sigma_c$, total concrete strain grows over time via creep coefficient $\varphi(t, t_0) = \varepsilon_{\text{cr}}(t)/\varepsilon_{\text{el}}$ (typically $1.5$–$3.0$ at $5$ years) plus free drying shrinkage $\varepsilon_{\text{sh}}(t)$. Using Trost–Bazant's **age-adjusted effective modulus** $E_{c,\text{eff}} = \frac{E_c}{1 + \chi\varphi(t, t_0)}$ (aging coefficient $\chi \approx 0.8$), the transformed modular ratio grows to $n_{e,\text{eff}} = n_e(1 + \chi\varphi)$. Because compression concrete softens while tension steel retains elastic modulus $E_s$, the neutral axis shifts downward, increasing extreme compression-fiber strain far more than tension-steel strain and amplifying flexural curvature $\kappa(t) = \frac{\varepsilon_c(t) + \varepsilon_s(t)}{d}$.

Simultaneously, unrestrained drying shrinkage contracts the unreinforced compression zone while tension steel restrains bottom-fiber shortening, generating an additive downward warping curvature $\kappa_{\text{sh}} \propto \varepsilon_{\text{sh}}/d$. Placing compression reinforcement $A'_s$ near the top fiber resists both compressive creep redistribution (gradually shedding concrete stress into $A'_s$) and top-fiber drying shrinkage, compressing the combined time-dependent multiplier $\Delta_{\text{lt}} / \Delta_{\text{sus}}$ into the empirical hyperbolic restraint law $\lambda_\Delta = \xi / (1 + 50\rho')$.

### 3.3 Floor Vibration Fundamental Natural Frequency from Euler–Bernoulli Beam PDE

Human walking footfalls excite rhythmic harmonic forcing around $1.6$–$2.2\text{ Hz}$ (plus second and third harmonics up to $\sim 6$–$8\text{ Hz}$). Lightweight long-span floor systems that pass static deflection checks can still suffer resonant perceptible vibration if their fundamental frequency $f_n$ drops too close to walking harmonics. Modeling a composite floor girder of span $L$, dynamic flexural rigidity $EI$, and uniform linear mass density $m$ (in $\text{kg/m}$, including tributary slab and sustained live mass) with Euler–Bernoulli transverse equation of motion:

$$EI\,\frac{\partial^4 w}{\partial x^4} + m\,\frac{\partial^2 w}{\partial t^2} = 0.$$

Separating space and time via harmonic trial mode $w(x, t) = W(x)\cos(\omega t)$ reduces the PDE to the spatial eigenvalue equation $W''''(x) - \beta_n^4 W(x) = 0$ with $\beta_n^4 = m\omega_n^2 / (EI)$. Enforcing simply supported boundary conditions $W(0) = W''(0) = W(L) = W''(L) = 0$ selects sinusoidal eigenmodes $W_n(x) = A_n \sin(n\pi x/L)$ with $\beta_n = n\pi / L$. For the fundamental mode ($n = 1$), solving for angular frequency $\omega_1$ and cyclic natural frequency $f_n = \omega_1 / (2\pi)$ proves:

$$\omega_1 = \left(\frac{\pi}{L}\right)^2\sqrt{\frac{EI}{m}} \implies f_n = \frac{\pi}{2 L^2}\sqrt{\frac{EI}{m}}.$$

Comparing $f_n$ against the uniform-load static midspan deflection $\Delta_s = \frac{5 m g L^4}{384 EI}$ eliminates $EI/(m L^4) = \frac{5 g}{384 \Delta_s}$ identically, establishing the classic floor-vibration screening identity:

$$f_n = \frac{\pi}{2}\sqrt{\frac{5 g}{384\,\Delta_s}} \approx \frac{0.178}{\sqrt{\Delta_s}}\quad (\Delta_s\text{ in m}) \approx \frac{18}{\sqrt{\Delta_{s,\text{mm}}}}.$$

Thus doubling floor span $L$ at constant stiffness cuts natural frequency by $4\times$ ($f_n \propto L^{-2}$), and maintaining $f_n \ge 5\text{ Hz}$ on an open office floor demands total dynamic midspan deflection $\Delta_s \lesssim 13\text{ mm}$ under participating mass.

## 4. Worked Example: Branson Stiffness, Creep Deflection, Floor Frequency, and Monitoring

1. **Branson and creep:** A beam with $I_g = 4500 \times 10^6\text{ mm}^4$, $I_{cr} = 1800 \times 10^6\text{ mm}^4$, $M_{cr} = 65.0\text{ kN}\cdot\text{m}$, and $M_a = 110.0\text{ kN}\cdot\text{m}$ has $(65/110)^3 = 0.2063$, yielding $I_e = 2357.1 \times 10^6\text{ mm}^4$. With $\Delta_{\text{sus}} = 9.50\text{ mm}$, $\Delta_L = 3.50\text{ mm}$, $\xi = 2.00$, and $\rho' = 0.0080$, $\lambda_\Delta = 2.00/1.40 = 1.4286$ and $\Delta_{\text{tot}} = 9.50(2.4286) + 3.50 = 26.57\text{ mm}$.
2. **Floor vibration natural frequency:** A simply supported composite floor girder spanning $L = 9.00\text{ m}$ with transformed dynamic rigidity $EI = 72{,}000\text{ kN}\cdot\text{m}^2 = 7.20 \times 10^7\text{ N}\cdot\text{m}^2$ and uniform mass $m = 1200\text{ kg/m}$ vibrates at $f_n = \frac{\pi}{2(9.00)^2}\sqrt{\frac{7.20 \times 10^7}{1200}} = 0.019393 \times 244.95 = 4.75\text{ Hz}$ (borderline for quiet office occupancies and sensitive to rhythmic walking harmonics).
3. **Geotechnical monitoring:** A hyperbolic slope $b = 0.0320\text{ mm}^{-1}$ with $S_0 = 4.00\text{ mm}$ projects $S_\infty = 35.25\text{ mm}$; piezometer decay from $60.0$ to $21.0\text{ kPa}$ indicates $U_z = 65.0\%$; and four $1.50\text{ m}$ inclinometer intervals ($\sin\theta_i = [0.0012, 0.0028, 0.0036, 0.0024]$) sum to $15.00\text{ mm}$ head deflection.

## 5. Quantitative Scaling & Regime Comparison Table

| Serviceability / Monitoring Regime | Controlling Parameter | Governing Scaling Law | Structural / Field Behavior |
| --- | --- | --- | --- |
| Uncracked vs. cracked RC stiffness | Cracking ratio $M_a / M_{cr}$ | $I_e = (M_{cr}/M_a)^3 I_g + [1 - (M_{cr}/M_a)^3] I_{cr}$ | Stiffness drops steeply between $M_a = M_{cr}$ and $2 M_{cr}$ |
| Sustained concrete creep & shrinkage | Duration $\xi$, compression ratio $\rho'$ | $\lambda_\Delta = \xi / (1 + 50\rho')$ | Adding $\rho' = 0.01$ cuts 5-year creep multiplier from $2.0$ to $1.33$ |
| Floor vibration serviceability | Span $L$, stiffness-to-mass $EI/m$ | $f_n = \frac{\pi}{2L^2}\sqrt{EI/m} \approx 18/\sqrt{\Delta_{s,\text{mm}}}$ | Long spans ($L^{-2}$) often govern by vibration rather than strength |
| Hyperbolic settlement forecast | Linear slope $b$ in $t/(S - S_0)$ | $S_\infty = S_0 + 1/b$ | Reliable only once field consolidation passes $U \ge 50\%$ |
| Piezometer vs. settlement plate | Pore pressure ratio $u_t / u_0$ | $U_z = 1 - u_t/u_0$ | High residual $u_t$ exposes stalled consolidation or perched recharge |
| Inclinometer lateral profile | Toe anchorage datum, interval $L_i$ | $\delta(z) = \sum L_i \sin\theta_i$ | Unanchored moving toe biases every upper casing reading systematically |

## 6. Model Breakdown & Field Confounders

Branson stiffness, scalar creep multipliers, single-beam $f_n$, and field monitoring formulas break down under four field confounders:
1. **Early-age shrinkage restraint cracking and lightly reinforced slabs:** Stiff shear walls or columns restrain slab drying shrinkage, triggering cracking well below nominal $f_r = 0.62\sqrt{f'_c}$; for lightly reinforced slabs ($\rho < 0.005$), Branson's cubic formula overestimates $I_e$ compared to Bischoff's curvature-weighted $(M_{cr}/M_a)^2$ compliance formulation.
2. **Construction shoring overload history:** Removing shores early exposes young low-modulus concrete to full self-weight plus upper-floor shoring loads, permanently cracking slabs and elevating lifetime creep deflection beyond mature-age $28$-day predictions.
3. **Two-way slab modes, partition damping, and piezometer filter lag:** Real floor bays vibrate as coupled girder–joist–slab plates ($1/f_{\text{sys}}^2 \approx 1/f_{\text{joist}}^2 + 1/f_{\text{girder}}^2$) damped by drywall partitions, while smeared low-permeability clay around piezometer tips or fluctuating groundwater tables corrupts apparent $U_z$ and hyperbolic $S_\infty$ fits.
4. **Non-operational scope boundaries:** All concrete beams, floor frequencies, and field instrumentation readings above are synthetic instructional models; PE structural stamping, municipal building permits, field sensor calibration, and operational alarm thresholds are strictly excluded.
