# Adiabatic Invariants, Magnetic Mirrors, Loss Cone & Trapped-Particle Banana Orbits

## Learning aims

Guiding-center drifts explain how particles move across field lines, yet magnetic confinement also depends critically on how particles respond when magnetic field strength $B(s)$ strengthens along a field line—either deliberately at the two throats of a linear **magnetic mirror** or unavoidably on the high-field inboard side ($B \propto 1/R$) of every toroidal tokamak. When a Hamiltonian system undergoes periodic motion whose external parameters vary slowly compared to the oscillation period, the phase-space action integral $I = \oint p\,dq$ remains an **adiabatic invariant** conserved to exponentially high accuracy even while energy or momentum components redistribute. Applying Hamiltonian mechanics above `differential-equations` and `statistical-quantum-physics`, this module derives conservation of the **first adiabatic invariant** (magnetic moment $\mu = W_\perp / B$) and the axial **mirror force** $F_\parallel = -\mu\,\partial B/\partial s$, calculates magnetic reflection fields, **loss-cone pitch angles** ($\theta_c$), and isotropic trapped fractions across mirrors and tokamaks, introduces the second (longitudinal bounce $J$) and third (drift-shell flux $\Phi$) adiabatic invariants across their separated timescales, and derives the **tokamak trapped-particle banana orbit width** ($\Delta_b \approx q r_L / \sqrt{\epsilon}$) governing neoclassical radial transport.

## Hierarchy of the three adiabatic invariants

In a slowly varying, curved magnetic confinement geometry, a confined guiding center executes three nested periodic motions separated by orders of magnitude in frequency ($\omega_c \gg \omega_b \gg \omega_d$), each protecting its own adiabatic invariant whenever perturbations remain slower than that specific frequency:

1. **First invariant — Magnetic moment ($\mu$):** Associated with fast Larmor gyration at cyclotron frequency $\omega_c \sim 10^8$–$10^{11}\ \mathrm{rad/s}$:

$$
\mu = \frac{m\,v_\perp^2}{2\,B} = \frac{W_\perp}{B}.
$$

   Conserving $\mu$ ensures that as a particle enters stronger $B$, its perpendicular kinetic energy $W_\perp = \mu B$ grows proportionally, and the magnetic flux enclosed by one gyro-orbit $\Phi_L = \pi r_L^2 B = (2\pi m / q^2)\mu$ stays constant! High-frequency ICRH/ECRH radio waves at $\omega \approx n\omega_c$ deliberately break $\mu$ conservation to pump energy into $W_\perp$.
2. **Second invariant — Longitudinal bounce invariant ($J$):** Associated with back-and-forth parallel bouncing between two magnetic reflection points $s_1$ and $s_2$ at bounce frequency $\omega_b \sim v_\parallel / L_{\mathrm{mir}} \ll \omega_c$:

$$
J = \oint m\,v_\parallel\,ds = 2 \int_{s_1}^{s_2} \sqrt{2\,m\,[W - \mu B(s)]}\,ds.
$$

   If two magnetic mirrors move slowly closer together (shortening bounce distance $L_{\mathrm{mir}}$ at speed $\ll v_\parallel$), conserving $J \approx 2 m v_\parallel L_{\mathrm{mir}}$ accelerates $v_\parallel \propto L_{\mathrm{mir}}^{-1}$—the classic **Fermi acceleration** mechanism for cosmic rays and magnetic compression heating!
3. **Third invariant — Toroidal/drift-shell magnetic flux ($\Phi$):** Associated with slow azimuthal $\nabla B$/curvature precession around a closed drift surface at drift frequency $\omega_d \ll \omega_b$:

$$
\Phi = \iint_S \mathbf{B}\cdot d\mathbf{A}.
$$

   Because $\omega_d$ is slow, magnetic storms or MHD fluctuations break $\Phi$ easiest while leaving $\mu$ and $J$ intact.

## Derivation: mirror force, loss cone, isotropic trapped fraction, and tokamak banana width

### 1. Magnetic mirror force and invariance of $\mu$

Consider an axisymmetric magnetic field $B_z(z)$ increasing along the axis ($\partial B_z / \partial z > 0$). By Gauss's law for magnetism ($\nabla\cdot\mathbf{B} = 0$) in cylindrical coordinates $(r,\theta,z)$ near the axis, radially converging field lines must carry a small radial component $B_r$:

$$
\frac{1}{r}\frac{\partial}{\partial r}(r B_r) + \frac{\partial B_z}{\partial z} = 0 \quad \implies \quad B_r(r,z) \approx -\frac{r}{2}\,\frac{\partial B_z}{\partial z}.
$$

Evaluating the axial Lorentz force on a charge gyrating at radius $r = r_L$ with azimuthal speed $v_\theta = \mp v_\perp$ (always oriented diamagnetically so $q v_\theta = -|q| v_\perp$) produces an axial **mirror force** pointing strictly *away* from the stronger magnetic field regardless of charge sign:

$$
F_z = -q\,v_\theta\,B_r \quad \implies \quad F_\parallel = -|q|\,v_\perp\left(\frac{r_L}{2}\frac{\partial B}{\partial s}\right) = -\frac{m\,v_\perp^2}{2\,B}\,\frac{\partial B}{\partial s} = -\mu\,\frac{\partial B}{\partial s}.
$$

To verify that $\mu$ is conserved along the orbit in a static magnetic field ($dW/dt = 0$, where $W = W_\parallel + W_\perp$ is total kinetic energy), multiply the parallel equation of motion $m\,dv_\parallel / dt = -\mu\,(\partial B / \partial s)$ by $v_\parallel = ds/dt$:

$$
\frac{d}{dt}\left(\frac{1}{2} m v_\parallel^2\right) = -\mu\,\frac{dB}{dt}.
$$

Since $d(W_\parallel + W_\perp)/dt = 0$ and $W_\perp = \mu B$, we immediately obtain

$$
\frac{d(\mu B)}{dt} = \mu\,\frac{dB}{dt} + B\,\frac{d\mu}{dt} = -\frac{dW_\parallel}{dt} = \mu\,\frac{dB}{dt} \quad \implies \quad \frac{d\mu}{dt} = 0.
$$

Thus kinetic energy transfers reversibly from parallel motion into perpendicular gyration as $B(s)$ climbs, slowing the particle until $v_\parallel = 0$ at the **reflection (turning) field** $B_{\mathrm{ref}}$.

### 2. Reflection field, loss-cone angle ($\theta_c$), and isotropic trapped fraction

Let a particle pass through the midplane minimum field $B_0 = B_{\min}$ with total kinetic energy $W$ and pitch angle $\theta_0$ measured between its velocity vector and $\mathbf{B}_0$ (so $v_{\perp,0} = v\sin\theta_0$, $v_{\parallel,0} = v\cos\theta_0$, and $\mu = W\sin^2\theta_0 / B_0$). At any turning point where $v_\parallel = 0$, all kinetic energy sits in perpendicular gyration ($W = \mu B_{\mathrm{ref}}$), determining the exact reflection field:

$$
B_{\mathrm{ref}} = \frac{W}{\mu} = \frac{B_0}{\sin^2\theta_0}.
$$

A magnetic mirror with throat peak field $B_{\max}$ and **mirror ratio** $R_m = B_{\max} / B_{\min} > 1$ reflects the particle if and only if $B_{\mathrm{ref}} \le B_{\max}$, which defines the critical **loss-cone half-angle** $\theta_c$:

$$
\sin^2\theta_0 \ge \frac{B_{\min}}{B_{\max}} = \frac{1}{R_m} \quad \implies \quad \theta_c = \arcsin\!\left(\frac{1}{\sqrt{R_m}}\right).
$$

Remarkably, the loss cone depends **purely on velocity pitch angle $\theta_0$**, completely independent of particle speed, mass, or charge! Particles with $\theta_0 < \theta_c$ (or $\theta_0 > \pi - \theta_c$) stream straight through the magnetic throat and escape in a single transit time. For an isotropic velocity distribution covering total solid angle $4\pi$, integrating $\sin\theta\,d\theta\,d\phi$ across the trapped band $\theta_c \le \theta \le \pi - \theta_c$ yields the exact **isotropic trapped fraction**:

$$
f_{\mathrm{trap}} = \frac{1}{2}\int_{\theta_c}^{\pi - \theta_c} \sin\theta\,d\theta = \cos\theta_c = \sqrt{1 - \sin^2\theta_c} = \sqrt{1 - \frac{1}{R_m}}.
$$

Notice the critical limitation of simple open magnetic mirrors: even if $R_m = 5.0$ initially traps $89.4\%$ of an isotropic distribution, Coulomb pitch-angle collisions continuously scatter trapped ions into the empty loss cone on the ion–ion collision time $\tau_{ii}$, imposing severe axial end-losses that limit simple mirror fusion gain $Q$ near unity unless electrostatic plugging (tandem mirrors) or closed toroidal topology is adopted.

### 3. Tokamak magnetic trapping and banana orbit width ($\Delta_b$)

Every toroidal tokamak contains an intrinsic magnetic mirror along every helical field line! On a circular flux surface of minor radius $r$ and major radius $R_0$ (inverse aspect ratio $\epsilon = r / R_0 < 1$), toroidal field strength varies as $B(\theta_{\mathrm{pol}}) \approx B_0 / (1 + \epsilon\cos\theta_{\mathrm{pol}})$ from minimum $B_{\min} = B_0 / (1 + \epsilon)$ on the outer midplane ($\theta_{\mathrm{pol}} = 0$) to maximum $B_{\max} = B_0 / (1 - \epsilon)$ on the inner high-field wall ($\theta_{\mathrm{pol}} = \pi$). The intrinsic tokamak mirror ratio is therefore

$$
R_{m,\mathrm{tok}} = \frac{B_{\max}}{B_{\min}} = \frac{1 + \epsilon}{1 - \epsilon} \quad \implies \quad f_{\mathrm{trap,tok}} = \sqrt{1 - \frac{1 - \epsilon}{1 + \epsilon}} = \sqrt{\frac{2\epsilon}{1 + \epsilon}}.
$$

Trapped particles on the outboard low-field side bounce back and forth between poloidal turning points while simultaneously drifting vertically at $\mathbf{v}_D$ (Module 2). Because the direction of $v_\parallel$ reverses between the outward-drifting leg and inward-drifting leg, projecting the closed bounce trajectory onto the poloidal $(R, Z)$ plane traces a crescent-shaped **banana orbit**! Conserving canonical toroidal angular momentum $P_\phi = m R v_\phi + q \psi$ across the turning point ($v_\parallel = 0$) where poloidal flux changes by $\delta\psi = R B_\theta \Delta r$ relates radial excursion $\Delta r$ to the parallel bounce speed $v_\parallel \sim \sqrt{\epsilon}\,v$:

$$
\Delta_b \approx 2\,\Delta r \sim \frac{m\,v_\parallel}{|q|\,B_\theta} = \frac{B_0}{B_\theta}\frac{m\,\sqrt{\epsilon}\,v}{|q|\,B_0} \approx \frac{q\,r_L}{\sqrt{\epsilon}},
$$

using safety factor $q = r B_0 / (R_0 B_\theta) = \epsilon B_0 / B_\theta$ (Module 5). Because $q \sim 2$–$4$ and $\sqrt{\epsilon} \sim 0.4$–$0.5$, a banana orbit is roughly $4\times$ to $10\times$ **wider** than the particle's Larmor radius $r_L$! When a trapped particle suffers a pitch-angle collision of effective rate $\nu_{\mathrm{eff}} = \nu / \epsilon$, it steps radially by $\Delta_b$ rather than $r_L$, enhancing classical cross-field diffusion ($D_{\mathrm{cl}} \sim \nu r_L^2$) into **neoclassical banana-regime diffusion** by the large Pfirsch–Schlüter/banana multiplier $D_{\mathrm{neo}} \sim f_{\mathrm{trap}} \nu_{\mathrm{eff}} \Delta_b^2 \sim (q^2 / \epsilon^{3/2})\,D_{\mathrm{cl}}$.

## Fully worked example

Evaluate mirror confinement and tokamak trapped-particle orbit scales across synthetic open-mirror and compact-tokamak parameters.

1. **Linear magnetic mirror loss cone and isotropic trapped fraction ($B_{\min} = 1.00\ \mathrm{T}$, $B_{\max} = 4.00\ \mathrm{T}$):**
   - Mirror ratio $R_m = 4.00 / 1.00 = 4.00$. Critical loss-cone pitch angle:

$$
\theta_c = \arcsin\!\left(\frac{1}{\sqrt{4.00}}\right) = \arcsin(0.500) = 30.00^\circ.
$$

   If the throat field is halved to $B_{\max} = 2.00\ \mathrm{T}$ ($R_m = 2.00$), the loss cone widens sharply to $\theta_c = \arcsin(1/\sqrt{2}) = 45.00^\circ$!
   - Increasing mirror ratio to $R_m = 5.00$ gives an isotropic trapped fraction of

$$
f_{\mathrm{trap}} = 100\,\sqrt{1 - \frac{1}{5.00}} = 100\,\sqrt{0.800} = 89.44\%.
$$

2. **Reflection-field audit against throat limit ($B_0 = 1.50\ \mathrm{T}$, $\theta_0 = 30.0^\circ$, $B_{\max} = 5.00\ \mathrm{T}$):**
   - Required turning field:

$$
B_{\mathrm{ref}} = \frac{B_0}{\sin^2(30.0^\circ)} = \frac{1.50\ \mathrm{T}}{(0.500)^2} = 6.00\ \mathrm{T}.
$$

   Because $B_{\mathrm{ref}} = 6.00\ \mathrm{T} > B_{\max} = 5.00\ \mathrm{T}$, the particle never reaches $v_\parallel = 0$ inside the mirror throat—it lies inside the loss cone ($\theta_c = \arcsin(\sqrt{1.5/5.0}) = 33.2^\circ > 30.0^\circ$) and **escapes axially** in a single transit!

3. **Tokamak trapped-particle fraction and banana orbit width ($\epsilon = r / R_0 = 0.250$, $q = 2.00$, $r_L = 4.00\ \mathrm{mm}$):**
   - Intrinsic mirror ratio $R_{m,\mathrm{tok}} = (1 + 0.250)/(1 - 0.250) = 1.667$, yielding isotropic trapped fraction:

$$
f_{\mathrm{trap,tok}} = 100\,\sqrt{\frac{2(0.250)}{1 + 0.250}} = 100\,\sqrt{0.400} = 63.25\%.
$$

   Over three-fifths of all thermal ions on this flux surface execute trapped banana orbits rather than circulating freely around the torus!
   - Characteristic banana orbit radial half-width/width scale:

$$
\Delta_b = \frac{q\,r_L}{\sqrt{\epsilon}} = \frac{2.00 \times 4.00\ \mathrm{mm}}{\sqrt{0.250}} = \frac{8.00}{0.500} = 16.00\ \mathrm{mm}.
$$

   Even though the deuteron's Larmor radius is only $4.00\ \mathrm{mm}$, its radial banana excursion spans $16.0\ \mathrm{mm}$—and for a $3.52\ \mathrm{MeV}$ fusion alpha particle ($r_{L\alpha} \approx 30\ \mathrm{mm}$), $\Delta_{b\alpha} \approx 120\ \mathrm{mm}$, underscoring why high plasma current $I_p$ (lowering $q$) and high toroidal field $B_0$ (shrinking $r_L$) are vital to keep trapped fusion alphas well inside the plasma minor radius!

## Regimes, assumptions, and non-operational scope boundaries

Exact adiabatic invariance of $\mu$ holds strictly in the limit $r_L |\nabla B|/B \ll 1$ and $\omega / \omega_c \ll 1$; steep magnetic-throat gradients or resonant RF waves introduce non-adiabatic jumps $\Delta\mu/\mu \sim \exp(-L_B / r_L)$ that eject energetic particles rapidly. Likewise, the simplified banana-width formula $\Delta_b \approx q r_L / \sqrt{\epsilon}$ assumes thin orbits ($\Delta_b \ll r$) on circular nested flux surfaces and omits finite-orbit potato orbits near the magnetic axis ($r \to 0$) as well as anomalous microturbulence (ITG/TEM gyrokinetic transport), which routinely exceeds neoclassical banana ion heat transport by $5\times$ to $20\times$ in real tokamaks. All numerical mirror and tokamak orbit scenarios in this personal hobby and learning open-source STEM module are `synthetic-original` unclassified educational models developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no reactor licensing, strong-magnetic-field or RF safety clearance, mechanical magnet design certification, PE stamp, university academic credit, or HR credentialing**.
