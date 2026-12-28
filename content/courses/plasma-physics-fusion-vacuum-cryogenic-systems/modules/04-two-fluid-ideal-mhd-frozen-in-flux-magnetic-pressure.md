# Two-Fluid Plasma Equations, Ideal MHD, Frozen-In Flux Theorem, Magnetic Pressure & Tension

## Learning aims

Tracking $10^{22}$ individual particle orbits inside a fusion torus is impossible, yet macroscopic equilibrium, bulk wave propagation, and disruptive instabilities depend primarily on averaged fluid moments—mass density $\rho$, bulk velocity $\mathbf{v}$, kinetic pressure $p$, and current density $\mathbf{J}$—coupled self-consistently to Maxwell's equations. Taking velocity moments of the kinetic Boltzmann/Vlasov equation bridges single-particle physics into **two-fluid plasma theory** (distinct electron and ion fluids) and, in the low-frequency, large-scale limit, **single-fluid ideal magnetohydrodynamics (MHD)**. Building on Maxwell's equations (`physics-em`), continuum fluid momentum balances (`fluid-mechanics`), and thermodynamics (`thermodynamics`), this module derives the **diamagnetic drift** $\mathbf{v}_{*j}$ from two-fluid force balance, constructs the resistive and **ideal MHD equations** with generalized Ohm's law, proves **Alfvén's frozen-in magnetic flux theorem** governed by the **magnetic Reynolds number** ($R_m$) and resistive diffusion time ($\tau_R$), decomposes the Lorentz force $\mathbf{J}\times\mathbf{B}$ into **magnetic pressure** $B^2/(2\mu_0)$ and **magnetic field-line tension**, and derives the fundamental **Alfvén wave speed** ($v_A$).

## From two-fluid dynamics to single-fluid ideal MHD

Treating electrons ($s = e$, $q_e = -e$) and a single singly charged ion species ($s = i$, $q_i = +e$) as interpenetrating charged fluids of density $n_s$, velocity $\mathbf{v}_s$, and scalar pressure $p_s$ yields two momentum equations coupled by electromagnetic fields and collisional friction $\mathbf{R}_{ei} = -\mathbf{R}_{ie} = -e n_e \eta\,\mathbf{J}$:

$$
m_s n_s\left(\frac{\partial \mathbf{v}_s}{\partial t} + \mathbf{v}_s\cdot\nabla\mathbf{v}_s\right) = q_s n_s\left(\mathbf{E} + \mathbf{v}_s\times\mathbf{B}\right) - \nabla p_s + \mathbf{R}_s.
$$

Examine the slow, steady perpendicular force balance of species $s$ with negligible inertia and collisions ($q_s n_s (\mathbf{E} + \mathbf{v}_s\times\mathbf{B}) = \nabla p_s$). Crossing with $\mathbf{B}$ from the right exposes a brand-new fluid drift—the **diamagnetic drift** $\mathbf{v}_{*s}$—that has *no counterpart* in single-particle guiding-center motion:

$$
\mathbf{v}_{\perp,s} = \frac{\mathbf{E}\times\mathbf{B}}{B^2} - \frac{\nabla p_s \times \mathbf{B}}{q_s\,n_s\,B^2} \equiv \mathbf{v}_E + \mathbf{v}_{*s}, \qquad |\mathbf{v}_{*s}| = \frac{|\nabla_\perp p_s|}{|q_s|\,n_s\,B}.
$$

Pause and appreciate the profound distinction between guiding-center drifts and diamagnetic drift! In a straight, uniform magnetic field with a radial density or pressure gradient, **zero individual guiding centers drift sideways**—every particle simply circles in place! Yet because more gyro-orbits pass through a fluid control element from the high-density side than from the low-density side, the net fluid velocity averaged over a slice is nonzero! Moreover, because $q_i = +e$ and $q_e = -e$ have opposite signs, ions and electrons exhibit opposite diamagnetic drifts, generating the real macroscopic **diamagnetic current** $\mathbf{J}_\perp = (\mathbf{B}\times\nabla p)/B^2$ that balances plasma pressure against $\mathbf{B}$!

Summing the electron and ion momentum equations using center-of-mass density $\rho = m_i n_i + m_e n_e \approx m_i n$, bulk velocity $\mathbf{v} \approx \mathbf{v}_i$, total pressure $p = p_e + p_i$, quasineutrality ($n_e = n_i = n$), and current density $\mathbf{J} = e n (\mathbf{v}_i - \mathbf{v}_e)$ cancels internal friction $\mathbf{R}_{ei} + \mathbf{R}_{ie} = \mathbf{0}$ and electric forces $e(n_i - n_e)\mathbf{E} = \mathbf{0}$, leaving the **single-fluid MHD momentum equation**:

$$
\rho\left(\frac{\partial \mathbf{v}}{\partial t} + \mathbf{v}\cdot\nabla\mathbf{v}\right) = \mathbf{J}\times\mathbf{B} - \nabla p.
$$

Subtracting the weighted electron momentum equation (in the low-frequency, large-scale regime $m_e \to 0$, neglecting Hall $\mathbf{J}\times\mathbf{B}/(en)$ and electron pressure $\nabla p_e/(en)$ terms valid when $L \gg d_i = c/\omega_{pi}$) yields the **resistive MHD Ohm's law**:

$$
\mathbf{E} + \mathbf{v}\times\mathbf{B} = \eta\,\mathbf{J}.
$$

Together with mass continuity ($\partial\rho/\partial t + \nabla\cdot(\rho\mathbf{v}) = 0$), adiabatic energy closure ($d(p\rho^{-\gamma})/dt = 0$ with $\gamma = 5/3$), Faraday's law ($\partial\mathbf{B}/\partial t = -\nabla\times\mathbf{E}$), and pre-Maxwell Ampère's law ($\nabla\times\mathbf{B} = \mu_0\mathbf{J}$, dropping displacement current for $v_A \ll c$), these equations form the closed **resistive MHD system**; setting $\eta \to 0$ yields **ideal MHD**.

## Derivation: induction equation, frozen-in flux, magnetic stress, and Alfvén speed

### 1. Magnetic induction equation, magnetic Reynolds number ($R_m$), and Alfvén's theorem

Eliminate $\mathbf{E} = -\mathbf{v}\times\mathbf{B} + \eta\mathbf{J}$ and $\mathbf{J} = (\nabla\times\mathbf{B})/\mu_0$ inside Faraday's law assuming spatially uniform resistivity $\eta$ and using $\nabla\times(\nabla\times\mathbf{B}) = \nabla(\nabla\cdot\mathbf{B}) - \nabla^2\mathbf{B} = -\nabla^2\mathbf{B}$:

$$
\frac{\partial \mathbf{B}}{\partial t} = \nabla\times(\mathbf{v}\times\mathbf{B}) + \frac{\eta}{\mu_0}\,\nabla^2\mathbf{B}.
$$

This **magnetic induction equation** stages a direct battle between magnetic **advection** ($\sim v B / L$) and resistive **magnetic diffusion** ($\sim \eta B / (\mu_0 L^2)$). Taking their dimensionless ratio defines the **magnetic Reynolds number** $R_m$ (and when $v = v_A$, the **Lundquist number** $S$) alongside the **global resistive diffusion time** $\tau_R$:

$$
R_m = \frac{\mu_0\,L\,v}{\eta}, \qquad \tau_R = \frac{\mu_0\,L^2}{\eta}.
$$

When $R_m \gg 1$ (ideal MHD, $\mathbf{E} + \mathbf{v}\times\mathbf{B} = \mathbf{0}$), compute the total rate of change of magnetic flux $\Phi_B = \iint_{S(t)} \mathbf{B}\cdot d\mathbf{A}$ passing through any open surface $S(t)$ bounded by a closed material curve $C(t)$ moving with plasma fluid velocity $\mathbf{v}$:

$$
\frac{d\Phi_B}{dt} = \iint_{S(t)} \frac{\partial\mathbf{B}}{\partial t}\cdot d\mathbf{A} + \oint_{C(t)} \mathbf{B}\cdot(\mathbf{v}\times d\boldsymbol{\ell}) = -\oint_{C(t)} \left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right)\cdot d\boldsymbol{\ell} = 0.
$$

This celebrated result is **Alfvén's frozen-in magnetic flux theorem**: in an ideal conducting plasma ($R_m \to \infty$), magnetic field lines move strictly *attached* to fluid elements! Stretching a flux tube intensifies $B$ while squeezing plasma across field lines compresses both $p$ and $B$ together. Only inside ultra-thin resistive current sheets where local thickness $\delta \ll L$ drives local $R_{m,\delta} \sim 1$ can field lines break and reconnect (giving rise to solar flares and resistive tearing modes in Module 6).

### 2. Magnetic pressure and magnetic tension decomposition

Substitute Ampère's law $\mathbf{J} = (\nabla\times\mathbf{B})/\mu_0$ into the Lorentz body force $\mathbf{J}\times\mathbf{B}$ and apply the standard vector calculus identity $(\nabla\times\mathbf{B})\times\mathbf{B} = (\mathbf{B}\cdot\nabla)\mathbf{B} - \frac{1}{2}\nabla(B^2)$:

$$
\mathbf{J}\times\mathbf{B} = -\nabla\!\left(\frac{B^2}{2\mu_0}\right) + \frac{(\mathbf{B}\cdot\nabla)\mathbf{B}}{\mu_0}.
$$

The first term acts identically to an **isotropic magnetic pressure** $p_B = B^2 / (2\mu_0)$ pushing outward perpendicular to field lines, while the second term represents **magnetic tension** of magnitude $B^2/\mu_0$ pulling curved field lines straight like taut elastic strings ($\mathbf{T}_{\mathrm{curv}} = -(B^2 / (\mu_0 R_c))\,\hat{\mathbf{R}}_c$ perpendicular to $\mathbf{B}$)! Notice the quadratic leverage of magnetic field strength: doubling $B$ from $5\ \mathrm{T}$ to $10\ \mathrm{T}$ **quadruples** magnetic confinement pressure from $9.95\ \mathrm{MPa}$ ($98\ \mathrm{atm}$) to $39.79\ \mathrm{MPa}$ ($393\ \mathrm{atm}$)!

### 3. Shear Alfvén wave speed ($v_A$)

Plucking a taut string of tension $T_s$ and linear mass density $\rho_\ell$ launches transverse waves at speed $\sqrt{T_s / \rho_\ell}$. Because ideal MHD freezes plasma of mass density $\rho$ onto magnetic field lines carrying tension $B^2/\mu_0$, linearizing small transverse perturbations $\delta\mathbf{v}_\perp, \delta\mathbf{B}_\perp \propto \exp(i k_\parallel z - i\omega t)$ about uniform $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$ yields $\rho(-i\omega)\delta\mathbf{v}_\perp = (i k_\parallel B_0 / \mu_0)\delta\mathbf{B}_\perp$ and $(-i\omega)\delta\mathbf{B}_\perp = i k_\parallel B_0\,\delta\mathbf{v}_\perp$. Eliminating $\delta\mathbf{B}_\perp$ produces the exact **shear Alfvén wave dispersion relation** $\omega^2 = k_\parallel^2 v_A^2$:

$$
v_A = \frac{B_0}{\sqrt{\mu_0\,\rho}}, \qquad \tau_A = \frac{a}{v_A}.
$$

Alfvén transit time $\tau_A$ sets the fastest macroscopic dynamical timescale on which ideal MHD perturbations and kink disruptions propagate across a confined plasma—typically a fraction of a microsecond in a fusion tokamak!

## Fully worked example

Quantify magnetic pressure, Alfvén speed, resistive diffusion time, diamagnetic fluid drift, and magnetic Reynolds number in a synthetic high-field deuterium plasma ($\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}$, $m_D = 3.344 \times 10^{-27}\ \mathrm{kg}$, $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$).

1. **Magnetic pressure across field strengths ($B = 4.0, 8.0, 10.0, 12.0\ \mathrm{T}$):**
   - At $B = 10.0\ \mathrm{T}$:

$$
p_B(10.0\ \mathrm{T}) = \frac{B^2}{2\mu_0} = \frac{100.0}{2(4\pi \times 10^{-7})} = 3.9789 \times 10^7\ \mathrm{Pa} = 39.79\ \mathrm{MPa}.
$$

   - Checking quadratic $B^2$ scaling: $p_B(4.0\ \mathrm{T}) = 6.366\ \mathrm{MPa}$, $p_B(8.0\ \mathrm{T}) = 25.46\ \mathrm{MPa}$, and $p_B(12.0\ \mathrm{T}) = 57.30\ \mathrm{MPa}$ (over $565$ atmospheres of magnetic stress borne directly by the toroidal-field superconducting magnet casing!).

2. **Alfvén wave speed ($n_i = 1.00 \times 10^{20}\ \mathrm{m^{-3}}$ deuterium, $B = 5.00\ \mathrm{T}$):**
   - Mass density $\rho = n_i m_D = (1.00 \times 10^{20})(3.344 \times 10^{-27}) = 3.344 \times 10^{-7}\ \mathrm{kg/m^3}$.

$$
v_A = \frac{5.00}{\sqrt{(4\pi \times 10^{-7})(3.344 \times 10^{-7})}} = \frac{5.00}{6.4824 \times 10^{-7}} = 7.713 \times 10^6\ \mathrm{m/s} \approx 7713\ \mathrm{km/s}.
$$

   Across a $1.00\ \mathrm{m}$ minor radius, the Alfvén transit time is only $\tau_A = a / v_A = 0.130\ \mu\mathrm{s}$!

3. **Global resistive magnetic diffusion time ($a = 1.00\ \mathrm{m}$, $\eta = 5.00 \times 10^{-8}\ \Omega\cdot\mathrm{m}$):**

$$
\tau_R = \frac{\mu_0\,a^2}{\eta} = \frac{(4\pi \times 10^{-7})(1.00)^2}{5.00 \times 10^{-8}} = 25.13\ \mathrm{s}.
$$

   Notice the staggering eight-order-of-magnitude gap between $\tau_R = 25.1\ \mathrm{s}$ and $\tau_A = 0.13\ \mu\mathrm{s}$ (Lundquist number $S = \tau_R / \tau_A \approx 1.9 \times 10^8$)!

4. **Electron diamagnetic drift speed ($|dp_e/dr| = 4.00 \times 10^5\ \mathrm{Pa/m}$, $n_e = 1.00 \times 10^{20}\ \mathrm{m^{-3}}$, $B = 5.00\ \mathrm{T}$):**

$$
v_{*e} = \frac{|dp_e/dr|}{e\,n_e\,B} = \frac{4.00 \times 10^5}{(1.60218 \times 10^{-19})(1.00 \times 10^{20})(5.00)} = 4993\ \mathrm{m/s} = 4.993\ \mathrm{km/s}.
$$

5. **Magnetic Reynolds number audit ($L = 1.00\ \mathrm{m}$, $v = 100\ \mathrm{km/s} = 1.00 \times 10^5\ \mathrm{m/s}$, $\eta = 1.00 \times 10^{-7}\ \Omega\cdot\mathrm{m}$):**

$$
R_m = \frac{\mu_0\,L\,v}{\eta} = \frac{(4\pi \times 10^{-7})(1.00)(1.00 \times 10^5)}{1.00 \times 10^{-7}} = 1.257 \times 10^6.
$$

   Global bulk flows sit deep inside the ideal frozen-in regime ($R_m \gg 1$); magnetic reconnection occurs only inside narrow rational-surface tearing layers whose local thickness $\delta$ drops by $10^3$–$10^4\times$.

## Regimes, assumptions, and non-operational scope boundaries

Single-fluid ideal MHD requires frequencies well below ion cyclotron frequency ($\omega \ll \omega_{ci}$), spatial gradients much broader than the ion Larmor radius and ion skin depth ($L \gg r_{Li}, d_i$), isotropic scalar pressure ($p_\parallel = p_\perp$), and negligible Hall/electron-inertia decoupling. High-beta energetic fast ions from neutral-beam injection (NBI) violate scalar-pressure isotropy (seen directly in Virtual Lab row `DB5` of Module 13!), and collisionless microturbulence requires full gyrokinetic kinetic theory rather than fluid closure. All MHD numbers and examples in this personal hobby and learning open-source STEM module are `synthetic-original` unclassified educational constructs developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no reactor licensing, ASME structural/vessel stress certification, electromagnetic safety authorization, PE stamp, university academic credit, or HR credentialing**.
