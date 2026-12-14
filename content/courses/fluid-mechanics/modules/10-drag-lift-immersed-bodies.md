# Flow Around Immersed Bodies: Pressure/Friction Drag, Terminal Velocity, and Lift Circulation

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no aerospace airworthiness, particulate-filtration compliance, or clinical aerosol claims.

## 1. Friction Drag, Pressure Drag, and the Drag Crisis

Any body moving through a fluid experiences a net fluid force resolved parallel to the oncoming freestream $U_\infty$ as **drag** $D$ and perpendicular to $U_\infty$ as **lift** $L$:
$$D = \frac{1}{2}\rho U_\infty^2 A\, C_D, \qquad L = \frac{1}{2}\rho U_\infty^2 A\, C_L,$$
where $A$ is either frontal projected area (bluff bodies) or planform area $S = b c$ (wings and hydrofoils). Total drag sums **skin-friction drag** (integrated wall shear $\tau_w$) and **pressure (form) drag** (integrated fore-to-aft normal pressure asymmetry). On streamlined airfoils at low angles of attack, friction drag dominates; on bluff bodies (spheres, cylinders, flat plates normal to flow), early boundary-layer separation creates a wide low-pressure wake so pressure drag dominates ($>90\%$ of $D$).

For smooth spheres and circular cylinders, $C_D$ remains nearly flat ($\sim 0.45$ for spheres, $\sim 1.1\text{–}1.2$ for cylinders) across $10^3 < Re_D < 2 \times 10^5$, then drops abruptly by a factor of $3\text{–}5$ near $Re_D \approx 3 \times 10^5$—the **drag crisis**. Triggering laminar-to-turbulent transition ahead of separation (or adding surface roughness/dimples) energizes the near-wall boundary layer, delaying separation further aft, shrinking the wake, and sharply cutting pressure drag despite slightly higher skin friction.

## 2. Creeping Flow and Terminal Settling Velocity

At very small Reynolds numbers ($Re_D = \rho_f V D / \mu \ll 1$), convective inertia vanishes compared with viscous diffusion (Stokes creeping flow). Solving the linear Stokes equations around a rigid sphere of diameter $D$ yields $F_D = 3\pi \mu D V$, or $C_D = 24 / Re_D$ (two-thirds friction drag, one-third pressure drag). Equating submerged weight $(\rho_p - \rho_f)g (\pi D^3 / 6)$ to Stokes drag yields the **Stokes terminal settling speed**:
$$V_t = \frac{(\rho_p - \rho_f) g D^2}{18 \mu}.$$
At high $Re_D$ where $C_D$ is nearly constant, balancing submerged weight against quadratic drag $\frac{1}{2}\rho_f V_t^2 (\pi D^2/4) C_D$ gives $V_t = \sqrt{\frac{4 (\rho_p - \rho_f) g D}{3 \rho_f C_D}}$. Always check $Re_D$ post-calculation to confirm which regime holds.

## 3. Circulation Lift and Finite-Wing Induced Drag

By the **Kutta–Joukowski theorem**, any 2D lifting body carrying bound circulation $\Gamma$ in an inviscid uniform stream generates lift per unit span:
$$L' = \rho U_\infty \Gamma, \qquad C_L = \frac{L'}{\frac{1}{2}\rho U_\infty^2 c} = \frac{2\Gamma}{U_\infty c}.$$
For a thin 2D symmetric airfoil at small angle of attack $\alpha$ (radians) below stall, thin-airfoil theory predicts $C_L \approx 2\pi \alpha$.

On a finite 3D wing of span $b$, planform area $S$, and aspect ratio $AR = b^2 / S$, high pressure beneath the wing leaks around the wingtips into the low-pressure upper surface, shedding trailing tip vortices. The resulting downward induced velocity (**downwash**) tilts the local lift vector backward, creating **induced drag** even in inviscid flow:
$$C_D = C_{D,0} + C_{D,i} = C_{D,0} + \frac{C_L^2}{\pi e\, AR},$$
where $C_{D,0}$ is profile parasitic drag and $e \in (0.7, 1.0]$ is the Oswald span efficiency factor ($e = 1$ for an ideal elliptic lift distribution). High-aspect-ratio glider wings minimize $C_{D,i}$ for a given $C_L$.

## 4. Worked Example: Stokes Settling and Finite-Wing Drag

Consider a $D = 60.0\text{ }\mu\text{m}$ quartz sphere ($\rho_p = 2650\text{ kg/m}^3$) settling in water ($\rho_f = 998\text{ kg/m}^3$, $\mu = 1.00 \times 10^{-3}\text{ Pa}\cdot\text{s}$):
1. **Terminal velocity:**
   $$V_t = \frac{(2650 - 998) \times 9.81 \times (60.0 \times 10^{-6})^2}{18 \times 1.00 \times 10^{-3}} = 3.241 \times 10^{-3}\text{ m/s}.$$
2. **Stokes validity check:** $Re_D = \frac{998 \times 3.241 \times 10^{-3} \times 60.0 \times 10^{-6}}{1.00 \times 10^{-3}} = 0.194 < 1$, confirming creeping flow.

Separately, a finite wing ($b = 10.0\text{ m}$, $S = 16.0\text{ m}^2$, $AR = 6.25$, $e = 0.85$, $C_{D,0} = 0.016$, $C_L = 0.80$) flying at $U_\infty = 50.0\text{ m/s}$ in air ($\rho = 1.225\text{ kg/m}^3$) has $C_{D,i} = 0.80^2 / (\pi \times 0.85 \times 6.25) = 0.03835$, $C_D = 0.05435$, and drag $D = 0.5(1.225)(50)^2(16)(0.05435) = 1331.6\text{ N}$.

## 5. Model Assumptions and Scope Boundaries

Stokes drag holds strictly for rigid, isolated spheres at $Re_D \ll 1$ free of wall confinement or Brownian diffusion. Finite-wing induced-drag formulas assume incompressible subsonic attached flow below stall. All examples are synthetic pedagogical calculations.
