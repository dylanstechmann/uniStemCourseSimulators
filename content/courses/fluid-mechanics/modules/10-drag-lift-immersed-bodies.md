# Flow Around Immersed Bodies: Pressure/Friction Drag, Terminal Velocity, and Lift Circulation

**Course:** Fluid Mechanics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerospace airworthiness, particulate-filtration compliance, or clinical aerosol claims.

## 1. Friction Drag, Pressure Drag, and the Drag Crisis

Any body moving through a fluid experiences a net fluid force resolved parallel to the oncoming freestream $U_\infty$ as **drag** $D$ and perpendicular to $U_\infty$ as **lift** $L$:
$$D = \frac{1}{2}\rho U_\infty^2 A\, C_D, \qquad L = \frac{1}{2}\rho U_\infty^2 A\, C_L,$$
where $A$ is frontal projected area (bluff bodies) or planform area $S = b c$ (wings and hydrofoils). Total drag sums **skin-friction drag** (integrated wall shear $\tau_w$) and **pressure (form) drag** (integrated fore-to-aft normal pressure asymmetry). On streamlined airfoils at low angles of attack, friction drag dominates; on bluff bodies (spheres, cylinders, flat plates normal to flow), early boundary-layer separation creates a wide low-pressure wake so pressure drag dominates ($> 90\%$ of $D$).

For smooth spheres and circular cylinders, $C_D$ remains nearly flat ($\sim 0.45$ for spheres, $\sim 1.1\text{–}1.2$ for cylinders) across $10^3 < \mathrm{Re}_D < 2 \times 10^5$, then drops abruptly by a factor of $3\text{–}5$ near $\mathrm{Re}_D \approx 3 \times 10^5$—the **drag crisis**. Triggering laminar-to-turbulent transition ahead of separation (or adding dimples/roughness) energizes the near-wall layer, delaying separation aft, shrinking the wake, and sharply reducing form drag despite slightly higher skin friction.

## 2. Creeping Flow, Settling, and Finite-Wing Aerodynamics

At very small Reynolds numbers ($\mathrm{Re}_D = \rho_f V D / \mu \ll 1$), Stokes creeping flow yields $F_D = 6\pi\mu R V = 3\pi\mu D V$ ($C_D = 24/\mathrm{Re}_D$). Equating submerged sphere weight $(\rho_p - \rho_f)g(\pi D^3/6)$ to drag gives the **Stokes terminal settling speed** versus the high-$\mathrm{Re}$ Newton quadratic speed:
$$V_{t,\text{Stokes}} = \frac{(\rho_p - \rho_f) g D^2}{18\mu}, \qquad V_{t,\text{Newton}} = \sqrt{\frac{4(\rho_p - \rho_f)g D}{3\rho_f C_D}}.$$
For 2D lifting bodies carrying bound circulation $\Gamma$, the **Kutta–Joukowski theorem** yields $L' = \rho U_\infty \Gamma$ ($C_L = 2\Gamma / (U_\infty c) \approx 2\pi\alpha$ for thin symmetric airfoils). On finite 3D wings of span $b$, planform area $S$, aspect ratio $AR = b^2/S$, and Oswald efficiency $e \in (0.7, 1.0]$, trailing tip vortices add **induced drag**:
$$C_D = C_{D,0} + C_{D,i} = C_{D,0} + \frac{C_L^2}{\pi e\,AR}.$$

## 3. First-Principles Derivation

### A. Stokes Creeping-Flow Drag vs. High-$\mathrm{Re}$ Newton Form Drag

At $\mathrm{Re}_D \ll 1$, scaling pressure by $\mu U / R$ drops convective inertia from steady Navier–Stokes, leaving the linear **Stokes equations** $\nabla p = \mu\nabla^2\mathbf{u}$ and $\nabla\cdot\mathbf{u} = 0$. Taking the curl eliminates pressure ($\nabla^2\boldsymbol{\omega} = \mathbf{0}$). Introducing the axisymmetric Stokes stream function $\psi(r,\theta)$ around a sphere of radius $R$ moving at $U$ yields the fourth-order biharmonic equation $E^4\psi = 0$. Enforcing no-slip ($u_r = u_\theta = 0$ at $r = R$) and uniform outer flow ($\psi \to \frac{1}{2}U r^2\sin^2\theta$ as $r \to \infty$) yields Stokes' exact solution:
$$\psi(r, \theta) = \frac{1}{2}U r^2\sin^2\theta\left(1 - \frac{3R}{2r} + \frac{R^3}{2r^3}\right), \qquad p(r, \theta) = p_\infty - \frac{3\mu U R}{2 r^2}\cos\theta.$$
Evaluating the wall stresses at $r = R$ gives normal pressure perturbation $\Delta p(R, \theta) = -\frac{3\mu U}{2R}\cos\theta$ and tangential shear $\tau_{r\theta}(R, \theta) = \frac{3\mu U}{2R}\sin\theta$. Integrating their streamwise components over the sphere surface ($dA = 2\pi R^2\sin\theta\,d\theta$):
$$F_{\text{pressure}} = \int_0^\pi (-\Delta p)\cos\theta\,(2\pi R^2\sin\theta)\,d\theta = 3\pi\mu R U \int_0^\pi \cos^2\theta\sin\theta\,d\theta = 2\pi\mu R U,$$
$$F_{\text{friction}} = \int_0^\pi \tau_{r\theta}\sin\theta\,(2\pi R^2\sin\theta)\,d\theta = 3\pi\mu R U \int_0^\pi \sin^3\theta\,d\theta = 4\pi\mu R U.$$
Summing both proves **Stokes' law** $F_D = 6\pi\mu R U = 3\pi\mu D U$ (exact $2/3$ friction, $1/3$ pressure) and $C_D = \frac{F_D}{\frac{1}{2}\rho U^2 (\pi R^2)} = \frac{24}{\mathrm{Re}_D}$. By contrast, at $\mathrm{Re}_D > 10^3$, flow separation fixes the rear wake pressure near $p_{\text{wake}} \approx p_\infty - c_b(\frac{1}{2}\rho U^2)$, so Newton form drag scales quadratically ($F_D \propto \rho U^2 D^2$, $C_D \approx \text{const}$).

### B. d'Alembert's Paradox and Kutta–Joukowski Circulation Lift Proof

Superpose a uniform stream $U_\infty$ and a 2D doublet of strength $U_\infty R^2$ plus a clockwise bound vortex of circulation $\Gamma$ around a circular cylinder of radius $R$. The harmonic velocity potential is:
$$\phi(r, \theta) = U_\infty\left(r + \frac{R^2}{r}\right)\cos\theta - \frac{\Gamma}{2\pi}\theta.$$
On the cylinder surface $r = R$, $u_r = \partial\phi/\partial r = 0$ (impermeability) and the tangential speed is:
$$u_\theta(R, \theta) = \frac{1}{R}\left.\frac{\partial\phi}{\partial\theta}\right|_{r=R} = -2 U_\infty\sin\theta - \frac{\Gamma}{2\pi R}.$$
Applying steady irrotational Bernoulli $p(\theta) = p_\infty + \frac{1}{2}\rho(U_\infty^2 - u_\theta^2)$ yields the surface pressure:
$$p(\theta) = p_\infty + \frac{1}{2}\rho U_\infty^2\left(1 - 4\sin^2\theta\right) - \frac{\rho U_\infty \Gamma}{\pi R}\sin\theta - \frac{\rho\Gamma^2}{8\pi^2 R^2}.$$
Integrating horizontal drag per unit span $D' = \int_0^{2\pi} (-p\cos\theta)\,R\,d\theta$: every term in $p(\theta)$ is symmetric in $\cos\theta$ ($\int_0^{2\pi}\cos\theta\,d\theta = \int_0^{2\pi}\sin^2\theta\cos\theta\,d\theta = \int_0^{2\pi}\sin\theta\cos\theta\,d\theta = 0$), proving **d'Alembert's paradox**:
$$D' = 0 \quad \text{in steady inviscid potential flow.}$$
Integrating vertical lift per unit span $L' = \int_0^{2\pi} (-p\sin\theta)\,R\,d\theta$: all constant, $\sin^2\theta$, and $\Gamma^2$ terms integrate to zero, leaving only the cross term $\sin^2\theta$ with $\int_0^{2\pi}\sin^2\theta\,d\theta = \pi$:
$$L' = \int_0^{2\pi} \left(\frac{\rho U_\infty \Gamma}{\pi R}\sin^2\theta\right) R\,d\theta = \rho U_\infty \Gamma.$$
This proves the **Kutta–Joukowski theorem**; conformal mapping (Blasius's contour theorem) extends $L' = \rho U_\infty \Gamma$ to *any* 2D airfoil cross section. In real viscous airfoils, viscosity resolves d'Alembert's paradox via wake drag and enforces the **Kutta condition** (smooth flow leaving a sharp trailing edge), uniquely selecting $\Gamma$.

### C. Prandtl Lifting-Line Proof of Finite-Wing Induced Drag

By Helmholtz's vortex theorems, bound circulation $\Gamma(y)$ cannot terminate at wingtips $y = \pm b/2$; it sheds a trailing vortex sheet of local strength $\gamma(y) = -d\Gamma/dy$. By the Biot–Savart law, this trailing sheet induces a downward velocity (**downwash**) $w_i(y_0)$ at every spanwise station $y_0$:
$$w_i(y_0) = \frac{1}{4\pi}\int_{-b/2}^{b/2} \frac{(-d\Gamma/dy)\,dy}{y_0 - y}.$$
For an ideal **elliptic circulation distribution** $\Gamma(y) = \Gamma_0\sqrt{1 - (2y/b)^2}$, Glauert's trigonometric substitution $y = -\frac{b}{2}\cos\vartheta$ evaluates the Cauchy principal-value integral exactly to a *spanwise-uniform* downwash:
$$w_i = \frac{\Gamma_0}{2b}.$$
Total lift integrates to $L = \rho U_\infty \int_{-b/2}^{b/2} \Gamma(y)\,dy = \rho U_\infty \Gamma_0 \frac{\pi b}{4}$, solving for $\Gamma_0 = \frac{2 U_\infty S C_L}{\pi b}$. Substituting $\Gamma_0$ into $w_i$ gives the induced downwash velocity and small induced angle of attack $\alpha_i \approx w_i / U_\infty$:
$$w_i = \frac{U_\infty S C_L}{\pi b^2} = \frac{U_\infty C_L}{\pi AR}, \qquad \alpha_i = \frac{w_i}{U_\infty} = \frac{C_L}{\pi AR}.$$
Because the local relative flow is tilted downward by $\alpha_i$, the local inviscid Kutta–Joukowski force (perpendicular to the *local* relative stream) tilts backward by $\alpha_i$, projecting a streamwise **induced drag** $D_i = L\sin\alpha_i \approx L\alpha_i$, proving $C_{D,i} = C_L \alpha_i = \frac{C_L^2}{\pi AR}$ (with $e < 1$ penalizing non-elliptic lift distributions via higher Fourier modes).

## 4. Quantitative Scaling & Regime Comparison

| Immersed-Body Regime | Reynolds / Aspect Criterion | Drag / Lift Scaling Law | Dominant Force Mechanism |
| --- | --- | --- | --- |
| Stokes creeping flow (sphere) | $\mathrm{Re}_D < 0.5$ | $F_D = 6\pi\mu R U$; $C_D = 24/\mathrm{Re}_D$ | $2/3$ viscous shear, $1/3$ fore–aft pressure |
| Intermediate Schiller–Naumann | $1 < \mathrm{Re}_D < 10^3$ | $C_D \approx \frac{24}{\mathrm{Re}_D}(1 + 0.15\,\mathrm{Re}_D^{0.687})$ | Attached wake eddy grows with $\mathrm{Re}_D$ |
| Subcritical bluff body (sphere) | $10^3 < \mathrm{Re}_D < 2 \times 10^5$ | $C_D \approx 0.45\text{–}0.50$; $F_D \propto \rho U^2 D^2$ | Laminar separation near $\theta \approx 82^\circ$ |
| Supercritical post-crisis sphere | $\mathrm{Re}_D > 3.5 \times 10^5$ | $C_D$ drops to $\approx 0.10\text{–}0.20$ | Turbulent layer delays separation to $\sim 120^\circ$ |
| Finite 3D subsonic wing | High $\mathrm{Re}_c$, $\alpha < \alpha_{\text{stall}}$ | $C_D = C_{D,0} + \frac{C_L^2}{\pi e\,AR}$ | Profile drag + vortex-sheet downwash tilt |

## 5. Worked Example: Stokes Settling and Finite-Wing Drag

Consider a $D = 60.0\text{ }\mu\text{m}$ quartz sphere ($\rho_p = 2650\text{ kg/m}^3$) settling in water ($\rho_f = 998\text{ kg/m}^3$, $\mu = 1.00 \times 10^{-3}\text{ Pa}\cdot\text{s}$):
1. **Terminal velocity:**
   $$V_t = \frac{(2650 - 998) \times 9.81 \times (60.0 \times 10^{-6})^2}{18 \times 1.00 \times 10^{-3}} = 3.241 \times 10^{-3}\text{ m/s}.$$
2. **Stokes validity check:** $\mathrm{Re}_D = \frac{998 \times 3.241 \times 10^{-3} \times 60.0 \times 10^{-6}}{1.00 \times 10^{-3}} = 0.194 < 1$, confirming creeping flow.

Separately, a finite wing ($b = 10.0\text{ m}$, $S = 16.0\text{ m}^2$, $AR = 6.25$, $e = 0.85$, $C_{D,0} = 0.016$, $C_L = 0.80$) flying at $U_\infty = 50.0\text{ m/s}$ in air ($\rho = 1.225\text{ kg/m}^3$) has $C_{D,i} = 0.80^2 / (\pi \times 0.85 \times 6.25) = 0.03835$, $C_D = 0.05435$, and drag $D = 0.5(1.225)(50)^2(16)(0.05435) = 1331.6\text{ N}$.

## 6. Model Breakdown & Experimental Confounders

1. **Oseen inertial correction and wall hindrance:** Even at $\mathrm{Re}_D = 1$, Stokes flow underpredicts sphere drag by $\sim 14\%$ (Oseen's $C_D = \frac{24}{\mathrm{Re}_D}(1 + \frac{3}{16}\mathrm{Re}_D)$), while nearby container walls or neighboring particles (hindered settling at volume fraction $\phi > 0.02$) sharply reduce settling speed.
2. **Airfoil stall and trailing-edge separation:** Once angle of attack exceeds $\alpha_{\text{stall}} \approx 12^\circ\text{–}16^\circ$, adverse upper-surface pressure gradients trigger massive separation, collapsing $C_L$ and breaking the linear $2\pi\alpha$ and parabolic drag polar.
3. **Vortex-induced vibration (VIV):** Periodic von Karman vortex shedding ($\mathrm{St} \approx 0.20$ for circular cylinders) exerts oscillating lift forces that lock onto structural natural frequencies, amplifying mean drag well above static rigid-cylinder values.
4. **Compressibility wave drag and non-spherical shape:** Above $\mathrm{Ma} \approx 0.7$, local supersonic pockets add shock wave drag absent from incompressible polars, while non-spherical particles tumble and orient broadside at moderate $\mathrm{Re}_D$.

All drag and lift models here are synthetic instructional calculations and provide no aircraft airworthiness approval, particulate-filtration compliance, or clinical aerosol guidance.
