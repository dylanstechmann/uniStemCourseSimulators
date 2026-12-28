# Rolling-Element Bearings and Hydrodynamic Journal Bearings

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no ISO 281 manufacturer catalog certification or lubrication-system sign-off.

## 1. Rolling-Element Bearing Fatigue Life ($L_{10}$) and Equivalent Load

Unlike shafts or fasteners governed by bulk tensile fracture, properly lubricated rolling-element bearings fail predominantly by **subsurface Hertzian contact fatigue (spalling)** caused by alternating orthogonal shear stress beneath the rolling raceway track. Bearing catalogs define the **basic dynamic load rating** $C_{10}$ as the constant stationary radial load under which $90\%$ of an identical batch survives $L_{10} = 10^6$ inner-ring revolutions (a $10\%$ failure quantile). Across load sweeps, bearing life scales inversely with load raised to exponent $a$ ($a = 3$ for elliptical point-contact ball bearings; $a = 10/3$ for line-contact cylindrical or tapered roller bearings):

$$L_{10,\text{rev}} = 10^6\left(\frac{C_{10}}{P}\right)^a, \qquad L_{10,\text{hr}} = \frac{10^6}{60\,n}\left(\frac{C_{10}}{P}\right)^a, \qquad C_{10,\text{req}} = P\left(\frac{60\,n\,L_D}{10^6}\right)^{1/a},$$

where $n$ is speed in rpm, $L_D$ is target life in hours, and $P$ is equivalent radial load combining radial force $F_r$, axial thrust $F_a$, rotation factor $V$ ($1.0$ inner ring rotating, $1.2$ outer ring rotating), and catalog factors $(X, Y)$ via $P = X\,V\,F_r + Y\,F_a$. For survival reliability $R > 0.90$, a Weibull reliability factor $a_1$ scales rated life to $L_{na} = a_1\,L_{10}$.

## 2. Hydrodynamic Journal Bearings: Petroff Torque and Sommerfeld Number

A hydrodynamic journal (sleeve) bearing separates a rotating shaft of radius $r$ and speed $N$ ($\text{rev/s}$) from a stationary housing bore of radial clearance $c = R_b - r$ and axial length $l$ using a self-pressurized converging oil wedge of dynamic viscosity $\mu$ ($\text{Pa}\cdot\text{s}$). At very light radial load $W \to 0$ (concentric limit $\epsilon = e/c \to 0$), **Petroff's equation** estimates viscous friction torque and heat loss:

$$T_f = \frac{2\pi^2\,\mu\,N\,r^3\,l}{c}, \qquad H_{\text{loss}} = 2\pi\,N\,T_f \quad [\text{W}].$$

Under finite radial load $W$, nominal projected pressure is $P_{\text{proj}} = \frac{W}{2 r l}$, and minimum oil-film thickness $h_0 = c(1 - \epsilon)$ is governed by the dimensionless **Sommerfeld number**:

$$S = \left(\frac{r}{c}\right)^2\frac{\mu\,N}{P_{\text{proj}}}.$$

## 3. First-Principles Derivation

### A. Weibull Rolling-Element Reliability Scaling and Load-Life Exponent $a$

Rolling-contact spalling exhibits wide statistical scatter even within identical steel heats because subsurface inclusions vary in depth and size around the raceway perimeter. Lundberg and Palmgren modeled survival probability $R$ of a stressed subsurface volume $V_s$ after $L$ load cycles via a **three-parameter Weibull distribution**:

$$R(L) = \exp\!\left[-\left(\frac{x - x_0}{\theta - x_0}\right)^b\right], \qquad x \equiv \frac{L}{L_{10}},$$

where $x_0 = 0.02$ is the guaranteed minimum threshold life ratio, $\theta = 4.459$ is the characteristic life ratio, and $b = 1.483$ is the Weibull shape slope calibrated to rolling-bearing endurance populations (with $R(x = 1) = \exp[-((1 - 0.02)/4.439)^{1.483}] = \exp[-0.1064] = 0.899 \approx 0.90$). Inverting $R(x)$ algebraically for the dimensionless life-adjustment factor $a_1(R) = x = L_R / L_{10}$ gives:

$$\ln\!\left(\frac{1}{R}\right) = \left(\frac{a_1 - x_0}{\theta - x_0}\right)^b \implies a_1(R) = x_0 + (\theta - x_0)\left[\ln\!\left(\frac{1}{R}\right)\right]^{1/b}.$$

Evaluating this closed-form Weibull law yields $a_1(0.95) = 0.02 + 4.439[\ln(1/0.95)]^{1/1.483} = 0.619 \approx 0.62$ and $a_1(0.99) = 0.220$ (tabulated conservatively as $0.21$ in ISO 281). Crucially, for a multi-bearing shaft carrying $M$ independent bearings with individual survival probabilities $R_k$, system reliability multiplies ($R_{\text{sys}} = \prod_{k=1}^M R_k$), forcing each individual bearing to be sized at higher reliability $R_k = R_{\text{sys}}^{1/M}$!

Why does load exponent $a$ equal $3$ for ball bearings versus $10/3$ for roller bearings? In Lundberg–Palmgren theory, survival satisfies $\ln(1/R) \propto \tau_0^c\,z_0^{-h}\,V_s\,L^e$, where $\tau_0 \propto p_{\max}$ is subsurface orthogonal shear, $z_0$ is its depth, and $V_s$ is stressed raceway volume. Because 3D elliptical **point contact** (ball) obeys Hertzian scaling $p_{\max} \propto P^{1/3}$ whereas 2D cylindrical **line contact** (roller) obeys $p_{\max} \propto P^{1/2}$ with slower stressed-volume growth, solving for $L \propto P^{-a}$ produces $a = 3.0$ for ball bearings and $a = 10/3 \approx 3.33$ for roller bearings—meaning halving radial load increases ball-bearing life $8\times$ and roller-bearing life $10.1\times$.

### B. Petroff Concentric Shear Torque and Friction Coefficient

Consider a concentric shaft of radius $r$ spinning at $N$ revolutions per second (surface speed $U = 2\pi r N$) inside a full $360^\circ$ lubricant annulus of uniform radial gap $c \ll r$ and axial length $l$. Neglecting circumferential pressure gradients in the unloaded concentric limit, the thin oil film undergoes pure planar Couette shear at uniform shear rate $\dot{\gamma} = U / c = 2\pi r N / c$. By Newton's law of viscosity, wall shear stress on the journal is:

$$\tau = \mu\,\frac{2\pi\,r\,N}{c}.$$

Integrating $\tau$ over the full $360^\circ$ wetted surface area $A_w = 2\pi r l$ yields total tangential viscous drag $F_{f,360^\circ} = \tau A_w = \frac{4\pi^2\,\mu\,N\,r^2\,l}{c}$ and full-film torque $T_{f,360^\circ} = F_{f,360^\circ}\,r = \frac{4\pi^2\,\mu\,N\,r^3\,l}{c}$. Expressing torque in terms of an equivalent bearing friction coefficient $f$ acting on radial load $W = 2\,r\,l\,P_{\text{proj}}$ ($T_{f,360^\circ} = f\,W\,r$) proves **Petroff's dimensionless friction law**:

$$f = \frac{4\pi^2\,\mu\,N\,r^3\,l}{c\,(2\,r\,l\,P_{\text{proj}})\,r} = 2\pi^2\,\frac{\mu\,N}{P_{\text{proj}}}\,\frac{r}{c}.$$

When the diverging half of the clearance cavitates to oil vapor pressure under moderate eccentricity (the **$180^\circ$ half-Sommerfeld active-film** convention), viscous shear acts predominantly across the converging half-circumference ($\pi r l$), giving the half-film torque benchmark used in this course's synthetic checks:

$$T_f = \frac{2\pi^2\,\mu\,N\,r^3\,l}{c}, \qquad H_{\text{loss}} = 2\pi\,N\,T_f.$$

Always verify whether a bearing model specifies the full-$360^\circ$ Petroff torque ($4\pi^2$ coefficient, matching $f = 2\pi^2\frac{\mu N}{P_{\text{proj}}}\frac{r}{c}$) or the cavitated $180^\circ$ active-arc torque ($2\pi^2$ coefficient).

### C. Reynolds Lubrication Equation and Emergence of the Sommerfeld Number $S$

Under finite radial load $W$, the shaft shifts eccentrically by $e = \epsilon c$ so film thickness varies circumferentially as $h(\theta) = c(1 + \epsilon\cos\theta)$. Balancing viscous Poiseuille and Couette mass fluxes inside the thin converging gap ($h \ll r$, negligible fluid inertia) yields the steady incompressible **Reynolds lubrication equation**:

$$\frac{\partial}{\partial x}\!\left(\frac{h^3}{\mu}\frac{\partial p}{\partial x}\right) + \frac{\partial}{\partial z}\!\left(\frac{h^3}{\mu}\frac{\partial p}{\partial z}\right) = 6\,U\,\frac{dh}{dx},$$

where $x = r\theta$ and $U = 2\pi r N$. Introducing dimensionless coordinates $\theta = x/r$, $\bar{z} = z/l$, film thickness $\bar{h} = h/c = 1 + \epsilon\cos\theta$, and normalizing pressure by projected load $\bar{p} = p / P_{\text{proj}}$:

$$\frac{\partial}{\partial\theta}\!\left(\bar{h}^3\frac{\partial \bar{p}}{\partial\theta}\right) + \left(\frac{r}{l}\right)^2\frac{\partial}{\partial\bar{z}}\!\left(\bar{h}^3\frac{\partial\bar{p}}{\partial\bar{z}}\right) = 12\pi\left[\left(\frac{r}{c}\right)^2\frac{\mu\,N}{P_{\text{proj}}}\right]\frac{d\bar{h}}{d\theta} = 12\pi\,S\,\frac{d\bar{h}}{d\theta}.$$

The bracketed dimensionless group emerges automatically as the **Sommerfeld number** $S = \left(\frac{r}{c}\right)^2\frac{\mu N}{P_{\text{proj}}}$. Thus for any fixed aspect ratio $l / d$, the entire dimensionless pressure distribution $\bar{p}(\theta, \bar{z})$, eccentricity $\epsilon$, minimum film ratio $h_0 / c = 1 - \epsilon$, and friction variable $(r/c)f$ are unique functions of $S$ alone (charted by Raimondi and Boyd). As $S$ falls (low speed, hot thin oil, or heavy load), $h_0$ shrinks until film-thickness ratio $\Lambda = h_0 / \sqrt{R_{q1}^2 + R_{q2}^2}$ drops below $3$, pushing the bearing down the **Stribeck curve** from full hydrodynamic lubrication into mixed rubbing and boundary wear.

## 4. Quantitative Scaling & Regime Comparison

| Bearing Type / Lubrication Regime | Dimensionless / Load Criterion | Governing Scaling Law | Dominant Failure Mechanism |
| --- | --- | --- | --- |
| Ball bearing (point contact) | $a = 3$, clean EHL film ($\Lambda > 3$) | $L_{10} = 10^6(C_{10}/P)^3$, $L_R = a_1 L_{10}$ | Subsurface Hertzian contact spalling |
| Roller bearing (line contact) | $a = 10/3$, low angular misalignment | $L_{10} = 10^6(C_{10}/P)^{10/3}$ | Edge-loaded spalling if slope $> 0.0005\text{ rad}$ |
| Hydrodynamic full-film journal | $\Lambda = h_0 / \sigma_{\text{rms}} > 3$, high $S$ | $S = (r/c)^2\frac{\mu N}{P_{\text{proj}}}$; Petroff $f = 2\pi^2\frac{\mu N}{P_{\text{proj}}}\frac{r}{c}$ | Viscous heating; oil whirl at light load ($\epsilon < 0.2$) |
| Mixed / boundary lubrication | $\Lambda < 3$, low $S$ (startup/stop) | Asperity load sharing; high $f \approx 0.05\text{–}0.15$ | Adhesive wear, scuffing, Babbitt wiping |

## 5. Worked Example: Bearing $L_{10}$ Sizing, Petroff Torque, and Sommerfeld Number

Consider a ball bearing ($a = 3$, $C_{10} = 35.0\text{ kN}$) carrying equivalent radial load $P = 4.00\text{ kN}$ at $n = 1500\text{ rpm}$:

1. **Basic $L_{10}$ and Weibull $95\%$ ($L_5$) life:**
   $$L_{10,\text{hr}} = \frac{10^6}{60 \times 1500}\left(\frac{35.0}{4.00}\right)^3 = 11.111 \times 669.92 = 7444\text{ h}, \qquad L_5 = 0.62 \times 7444 = 4615\text{ h}.$$
2. **Half-film Petroff torque and Sommerfeld number:** For a $40\text{ mm}$ journal bearing ($r = 0.020\text{ m}, l = 0.040\text{ m}, c = 3.0 \times 10^{-5}\text{ m}, \mu = 0.020\text{ Pa}\cdot\text{s}, N = 25\text{ rps}$) supporting radial load $W = 2400\text{ N}$ ($P_{\text{proj}} = \frac{2400}{2(0.020)(0.040)} = 1.50\text{ MPa}$):
   $$T_f = \frac{2\pi^2(0.020)(25)(0.020)^3(0.040)}{3.0 \times 10^{-5}} = 0.1053\text{ N}\cdot\text{m}, \qquad H_{\text{loss}} = 2\pi(25)(0.1053) = 16.54\text{ W},$$
   $$S = \left(\frac{0.020}{3.0 \times 10^{-5}}\right)^2\frac{(0.020)(25)}{1.50 \times 10^6} = 0.1481,$$
   confirming robust full-film hydrodynamic operation well clear of boundary contact.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Lubricant contamination and starvation ($\Lambda < 1$):** Hard abrasive particles larger than the micrometer-scale elastohydrodynamic (EHL) film dent bearing raceways, creating local stress risers that slash real rolling-bearing life by $5\text{–}10\times$ below clean catalog $L_{10}$.
2. **Thermal oil-viscosity collapse:** Because mineral oil viscosity falls exponentially with temperature, viscous dissipation $H_{\text{loss}}$ warms the film, lowering $\mu$, reducing $S$, thinning $h_0$, and risking thermal runaway unless oil-flow heat balance is verified iteratively.
3. **Shaft misalignment and housing distortion:** Angular shaft slopes above $0.0005\text{ rad}$ in cylindrical roller bearings or out-of-round clamped bores concentrate contact pressure on roller edges, invalidating uniform-load catalog ratings.
4. **Electrical fluting and half-speed oil whirl:** Variable-frequency-drive stray shaft currents pit rolling races via electrical discharge machining (EDM fluting), while lightly loaded high-speed journal bearings ($\epsilon < 0.2$) can self-excite unstable half-frequency oil whirl at $\approx 0.45\text{–}0.50\,N$.

All bearing ratings, clearance ratios, and oil viscosities are synthetic instructional models and provide no ISO 281 catalog certification or lubrication-system sign-off.
