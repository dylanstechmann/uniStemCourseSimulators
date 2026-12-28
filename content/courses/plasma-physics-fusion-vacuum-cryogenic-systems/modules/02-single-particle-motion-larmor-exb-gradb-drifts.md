# Single-Particle Motion in Magnetic Fields: Larmor Gyration, E×B, Grad-B & Curvature Drifts

## Learning aims

Before assembling multi-fluid or magnetohydrodynamic (MHD) plasma models, every magnetic-confinement engineer must master how an individual charged particle moves inside non-uniform electric and magnetic fields. Magnetic fields perform zero mechanical work on a moving charge ($\mathbf{v}\cdot(q\mathbf{v}\times\mathbf{B}) = 0$), yet they bend trajectories into tight helical orbits along field lines—turning unconfined three-dimensional gas expansion into predominantly one-dimensional motion along $\mathbf{B}$. Real magnets, however, never produce perfectly straight, uniform fields: coils curve into toroids, field strength decays radially as $1/R$, and internal electric fields arise from space charge or inductive loop voltages. These small spatial gradients and perpendicular forces superpose slow cross-field **guiding-center drifts** onto rapid cyclotron gyration. Building directly on Lorentz-force dynamics from `physics-em` and ODE methods from `differential-equations`, this module derives cyclotron frequency ($\omega_c, f_c$) and Larmor radius ($r_L$), charge-independent $\mathbf{E}\times\mathbf{B}$ drift, charge-dependent $\nabla B$, curvature, and polarization drifts, and proves quantitatively why a purely toroidal magnetic field without poloidal twist fails catastrophically to confine a plasma.

## Guiding-center separation of scales and drift taxonomy

The exact non-relativistic equation of motion for a particle of mass $m$ and signed charge $q$ ($q = -e$ for electrons, $+Z_i e$ for ions) in electromagnetic fields $\mathbf{E}(\mathbf{r},t)$ and $\mathbf{B}(\mathbf{r},t)$ is the Lorentz force law:

$$
m\,\frac{d\mathbf{v}}{dt} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right).
$$

Whenever the magnetic field varies slowly over one Larmor orbit ($r_L |\nabla B| / B \ll 1$) and slowly over one cyclotron period ($\omega_c^{-1} |\partial B / \partial t| / B \ll 1$), particle velocity decomposes cleanly into fast circular gyration $\mathbf{v}_L(t)$ around a moving **guiding center** $\mathbf{R}_{\mathrm{gc}}(t)$ plus slow parallel streaming $v_\parallel \hat{\mathbf{b}}$ (where $\hat{\mathbf{b}} = \mathbf{B}/B$) and perpendicular guiding-center drift $\mathbf{v}_D$:

$$
\mathbf{v}(t) = v_\parallel\,\hat{\mathbf{b}} + \mathbf{v}_L(t) + \mathbf{v}_D.
$$

Understanding the **charge-sign symmetry** of every drift separates flows that convect the entire plasma wholesale from drifts that drive electric currents and vertical charge separation:

| Drift mechanism | Vector formula | Depends on sign of $q$? | Depends on mass/energy? | Net current $\mathbf{J}$? |
|---|---|---|---|---|
| $\mathbf{E}\times\mathbf{B}$ drift | $\mathbf{v}_E = (\mathbf{E}\times\mathbf{B})/B^2$ | No (identical for $e^-, i^+$) | No | Zero in quasineutral plasma |
| General force drift ($\mathbf{F}$) | $\mathbf{v}_F = (\mathbf{F}\times\mathbf{B})/(q B^2)$ | Yes (opposite directions) | Via $\mathbf{F}$ | Yes |
| $\nabla B$ drift | $\mathbf{v}_{\nabla B} = \frac{W_\perp}{q B^3}(\mathbf{B}\times\nabla B)$ | Yes (opposite directions) | Proportional to $W_\perp$ | Yes (vertical charge separation) |
| Curvature drift | $\mathbf{v}_R = \frac{2 W_\parallel}{q R_c^2 B^2}(\mathbf{R}_c\times\mathbf{B})$ | Yes (opposite directions) | Proportional to $W_\parallel$ | Yes (adds to $\nabla B$ in vacuum!) |
| Polarization drift | $\mathbf{v}_p = \frac{m}{q B^2}\frac{d\mathbf{E}_\perp}{dt}$ | Yes (opposite directions) | Proportional to $m$ (ion-dominated) | Yes (plasma dielectric response) |

## Derivation: Larmor gyration, E×B drift, and toroidal grad-B plus curvature drifts

### 1. Cyclotron frequency and Larmor gyroradius in uniform $\mathbf{B} = B\hat{\mathbf{z}}$

With $\mathbf{E} = \mathbf{0}$ and uniform $\mathbf{B} = B\hat{\mathbf{z}}$, the parallel component obeys $dv_z/dt = 0$ ($v_\parallel = \text{const}$), while the perpendicular components couple as $\dot{v}_x = (qB/m)v_y$ and $\dot{v}_y = -(qB/m)v_x$. Differentiating once gives harmonic gyration at the **cyclotron (Larmor) angular frequency** $\omega_c = |q|B/m$:

$$
\omega_c = \frac{|q|\,B}{m}, \qquad f_c = \frac{\omega_c}{2\pi} = \frac{|q|\,B}{2\pi\,m}, \qquad r_L = \frac{v_\perp}{\omega_c} = \frac{m\,v_\perp}{|q|\,B} = \frac{\sqrt{2\,m\,W_\perp}}{|q|\,B}.
$$

Check the sense of gyration carefully! Positive ions gyrate clockwise when viewed along $+\mathbf{B}$ and electrons gyrate counterclockwise—meaning **every gyrating charge generates a small magnetic dipole moment opposing the applied magnetic field $\mathbf{B}$**. Plasma gyration is therefore inherently **diamagnetic**! Notice also the mass scaling at equal perpendicular kinetic energy $W_\perp$: $r_L \propto \sqrt{m} / |q|$, so a thermal deuteron has a Larmor radius $\sqrt{3671} \approx 60.6$ times larger than an electron of the same energy, while a $3.52\ \mathrm{MeV}$ fusion alpha particle ($m_\alpha \approx 2 m_D$, $q = 2e$) has $r_{L\alpha} \approx 7.4\times$ larger than a $10\ \mathrm{keV}$ thermal deuteron!

### 2. General perpendicular force and $\mathbf{E}\times\mathbf{B}$ drift

Add a uniform perpendicular electric field $\mathbf{E}_\perp$ (or general perpendicular force $\mathbf{F}_\perp$). Transforming into a frame moving at constant perpendicular velocity $\mathbf{v}_D$ shifts velocity to $\mathbf{v}' = \mathbf{v} - \mathbf{v}_D$, transforming the Lorentz equation into

$$
m\,\frac{d\mathbf{v}'}{dt} = q\left(\mathbf{E}_\perp + \mathbf{v}_D\times\mathbf{B}\right) + q\,\mathbf{v}'\times\mathbf{B}.
$$

Eliminating the steady driving force requires $\mathbf{E}_\perp + \mathbf{v}_D\times\mathbf{B} = \mathbf{0}$. Taking the cross product with $\mathbf{B}$ from the right and using $(\mathbf{v}_D\times\mathbf{B})\times\mathbf{B} = (\mathbf{v}_D\cdot\mathbf{B})\mathbf{B} - B^2 \mathbf{v}_D = -B^2 \mathbf{v}_D$ yields the exact **$\mathbf{E}\times\mathbf{B}$ drift**:

$$
\mathbf{v}_E = \frac{\mathbf{E}\times\mathbf{B}}{B^2}, \qquad |\mathbf{v}_E| = \frac{E_\perp}{B}.
$$

Remarkably, neither charge $q$, mass $m$, nor kinetic energy enters $\mathbf{v}_E$! Physically, when an ion moves in the $+\mathbf{E}$ direction it accelerates and its Larmor radius expands, whereas on the return half-cycle it decelerates and its orbit tightens—walking sideways; an electron accelerates in the opposite direction ($-\mathbf{E}$) AND gyrates in the opposite sense, so the two sign flips cancel and electrons walk sideways in the **exact same direction at the exact same speed**! Replacing $q\mathbf{E}$ with any general force $\mathbf{F}$ yields $\mathbf{v}_F = (\mathbf{F}\times\mathbf{B})/(q B^2)$, which explicitly retains $1/q$ and therefore separates opposite charges!

### 3. $\nabla B$ drift, curvature drift, and their toroidal sum

When $|\mathbf{B}|$ varies weakly across a Larmor orbit ($\nabla_\perp B \neq 0$), the tighter radius of curvature on the stronger-field side of each gyro-circle prevents the orbit from closing. Taylor-expanding $\mathbf{B}(\mathbf{r}) \approx \mathbf{B}_0 + (\mathbf{r}_L\cdot\nabla)\mathbf{B}$ and gyro-averaging the Lorentz force over one cyclotron period yields the effective radial gradient force $\mathbf{F}_{\nabla B} = -\mu \nabla_\perp B$, where $\mu = W_\perp / B$ is the orbital magnetic moment (Module 3). Substituting $\mathbf{F}_{\nabla B}$ into the general force-drift formula gives the **$\nabla B$ drift**:

$$
\mathbf{v}_{\nabla B} = \frac{W_\perp}{q\,B^3}\left(\mathbf{B}\times\nabla B\right).
$$

Simultaneously, a particle streaming at parallel speed $v_\parallel$ along a curved magnetic field line of local radius-of-curvature vector $\mathbf{R}_c$ (pointing from the center of curvature outward toward the field line, so $\hat{\mathbf{b}}\cdot\nabla\hat{\mathbf{b}} = -\mathbf{R}_c / R_c^2$) experiences an outward centrifugal force $\mathbf{F}_c = m v_\parallel^2 \mathbf{R}_c / R_c^2 = 2 W_\parallel \mathbf{R}_c / R_c^2$. Plugging $\mathbf{F}_c$ into the force-drift formula produces the **curvature drift**:

$$
\mathbf{v}_R = \frac{2\,W_\parallel}{q\,R_c^2\,B^2}\left(\mathbf{R}_c\times\mathbf{B}\right).
$$

Now specialize to a vacuum toroidal magnetic field where Ampère's law around the central solenoid gives $B(R) \propto 1/R$ ($\nabla B / B = -\mathbf{R}/R^2$, with $\mathbf{R}_c = \mathbf{R}$ pointing radially outward from the torus axis). Because $\nabla B$ points radially *inward* while $\mathbf{R}_c$ points radially *outward*, notice that $\mathbf{B}\times\nabla B = (\mathbf{R}\times\mathbf{B})(B/R^2)$ points in the **exact same vertical direction** as $\mathbf{R}\times\mathbf{B}$! The two drifts therefore **add constructively** rather than canceling:

$$
\mathbf{v}_D = \mathbf{v}_{\nabla B} + \mathbf{v}_R = \frac{W_\perp + 2\,W_\parallel}{q\,R^2\,B^2}\left(\mathbf{R}\times\mathbf{B}\right), \qquad |\mathbf{v}_D| = \frac{W_\perp + 2\,W_\parallel}{|q|\,B\,R}.
$$

Because $q$ carries opposite signs for ions and electrons, ions drift vertically upward (say $+\hat{\mathbf{z}}$) while electrons drift vertically downward ($-\hat{\mathbf{z}}$) in a purely toroidal field. That vertical charge separation immediately generates a downward vertical electric field $\mathbf{E}_{\mathrm{sep}}$, which in turn drives a **charge-independent outward $\mathbf{E}_{\mathrm{sep}}\times\mathbf{B}$ drift** that flings the entire plasma radially into the outer vacuum wall within microseconds! Preventing this catastrophe requires twisting magnetic field lines helically with a poloidal magnetic field $B_\theta$ (creating a tokamak or stellarator, Module 5) so particles pass alternately through the top and bottom of the torus and electrons short out vertical charge buildup along field lines.

### 4. Polarization drift in time-varying electric fields

When $\mathbf{E}_\perp(t)$ varies slowly in time ($\omega \ll \omega_c$), the $\mathbf{E}\times\mathbf{B}$ drift itself accelerates, demanding an inertial reaction force $\mathbf{F}_{\mathrm{in}} = -m\,d\mathbf{v}_E/dt$. Inserting $\mathbf{F}_{\mathrm{in}}$ into the force-drift formula yields the **polarization drift**:

$$
\mathbf{v}_p = \frac{m}{q\,B^2}\,\frac{d\mathbf{E}_\perp}{dt}.
$$

Because $\mathbf{v}_p \propto m/q$, heavy ions drift far further than electrons during an electric-field transient, producing a polarization current $\mathbf{J}_p = (\rho / B^2)\,d\mathbf{E}_\perp / dt$ that gives a magnetized plasma a huge low-frequency perpendicular dielectric constant $\kappa_\perp = 1 + c^2 / v_A^2 \gg 1$ (Module 4).

## Fully worked example

Compute single-particle cyclotron, Larmor, $\mathbf{E}\times\mathbf{B}$, and toroidal drift scales inside a synthetic magnetic-confinement device with toroidal field $B = 5.00\ \mathrm{T}$ at major radius $R = 3.00\ \mathrm{m}$ ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, deuteron mass $m_D = 3.344 \times 10^{-27}\ \mathrm{kg}$, alpha mass $m_\alpha = 6.645 \times 10^{-27}\ \mathrm{kg}$).

1. **Deuteron cyclotron frequency and Larmor radius ($W_\perp = 10.0\ \mathrm{keV}$, $B = 5.00\ \mathrm{T}$):**
   - Cyclotron frequency:

$$
f_{cD} = \frac{e\,B}{2\pi\,m_D} = \frac{(1.60218 \times 10^{-19})(5.00)}{2\pi(3.344 \times 10^{-27})} = 3.813 \times 10^7\ \mathrm{Hz} = 38.13\ \mathrm{MHz}.
$$

   Raising field strength to $B = 8.00\ \mathrm{T}$ increases $f_{cD}$ linearly to $61.00\ \mathrm{MHz}$ (setting the ion cyclotron resonance heating, ICRH, RF transmitter frequency!).
   - Perpendicular speed $v_\perp = \sqrt{2 W_\perp / m_D} = \sqrt{2(10{,}000 \times 1.60218 \times 10^{-19}) / (3.344 \times 10^{-27})} = 9.789 \times 10^5\ \mathrm{m/s}$, giving deuteron Larmor radius:

$$
r_{LD} = \frac{m_D\,v_\perp}{e\,B} = \frac{(3.344 \times 10^{-27})(9.789 \times 10^5)}{(1.60218 \times 10^{-19})(5.00)} = 4.086 \times 10^{-3}\ \mathrm{m} \approx 4.08\ \mathrm{mm}.
$$

2. **Fusion alpha-particle Larmor confinement audit ($W_\perp = 3.52\ \mathrm{MeV}$, $q = 2e$, $B = 9.00\ \mathrm{T}$):**
   - Kinetic energy $W_\perp = 3.52 \times 10^6 \times 1.60217663 \times 10^{-19} = 5.6397 \times 10^{-13}\ \mathrm{J}$.

$$
r_{L\alpha} = \frac{\sqrt{2\,m_\alpha\,W_\perp}}{2\,e\,B} = \frac{\sqrt{2(6.645 \times 10^{-27})(5.6397 \times 10^{-13})}}{2(1.60218 \times 10^{-19})(9.00)} = 0.03009\ \mathrm{m} = 30.09\ \mathrm{mm}.
$$

   At $B = 9.00\ \mathrm{T}$, $30.1\ \mathrm{mm}$ is less than $3\%$ of a $1.10\ \mathrm{m}$ minor radius—ensuring newly born alpha particles remain tightly confined to deposit their $3.52\ \mathrm{MeV}$ energy into the burning core rather than striking the first wall!

3. **$\mathbf{E}\times\mathbf{B}$ drift ($E = 25.0\ \mathrm{kV/m}$, $B = 5.00\ \mathrm{T}$):**

$$
v_E = \frac{E}{B} = \frac{25{,}000\ \mathrm{V/m}}{5.00\ \mathrm{T}} = 5000\ \mathrm{m/s} = 5.000\ \mathrm{km/s}.
$$

   Both electrons and deuterons drift together at $5.000\ \mathrm{km/s}$ perpendicular to $\mathbf{E}$ and $\mathbf{B}$ with zero net current.

4. **Combined vacuum toroidal $\nabla B$ + curvature drift ($W_\perp = W_\parallel = 10.0\ \mathrm{keV}$, $B = 5.00\ \mathrm{T}$, $R = 3.00\ \mathrm{m}$):**
   - Numerator $W_\perp + 2 W_\parallel = 30.0\ \mathrm{keV} = 30{,}000\,e\ \mathrm{J}$. Notice the elementary charge $e$ cancels cleanly:

$$
v_D = \frac{W_\perp + 2\,W_\parallel}{e\,B\,R} = \frac{30{,}000\ \mathrm{V}}{(5.00\ \mathrm{T})(3.00\ \mathrm{m})} = 2000\ \mathrm{m/s} = 2.000\ \mathrm{km/s}.
$$

   Notice the vast separation of velocity scales: $v_\perp \approx 979\ \mathrm{km/s} \gg v_D = 2.00\ \mathrm{km/s}$ ($v_D / v_\perp \sim r_L / R \approx 1.36 \times 10^{-3}$), validating the guiding-center perturbation expansion cleanly!

## Regimes, assumptions, and non-operational scope boundaries

Guiding-center drift theory requires small gyroradius ($r_L / L_B \ll 1$), low frequency ($\omega / \omega_c \ll 1$), and non-relativistic speeds ($v \ll c$, so Lorentz factor $\gamma \approx 1$). For runaway electrons accelerated to mega-electron-volt energies during tokamak disruptions, relativistic mass increase $\gamma m_e$ lowers $\omega_{ce}$ and expands $r_{Le}$ dramatically; similarly, near magnetic null points (such as divertor X-points or field-reversed configurations where $B \to 0$), $r_L$ diverges and exact full-orbit Lorentz integration is mandatory. Every single-particle trajectory calculation in this personal hobby and learning open-source STEM module is a `synthetic-original` unclassified educational model developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no reactor licensing, high-voltage or RF safety approval, strong-magnetic-field occupational clearance, PE stamp, university academic credit, or HR credentialing**.
