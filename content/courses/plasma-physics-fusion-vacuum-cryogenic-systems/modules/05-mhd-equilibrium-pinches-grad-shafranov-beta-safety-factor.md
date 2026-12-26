# MHD Equilibrium: Cylindrical θ/Z-Pinch, Grad–Shafranov Balance, Plasma β & Safety Factor q(r)

## Learning aims

Confining a multi-atmosphere thermonuclear plasma away from solid walls requires static magnetohydrodynamic (MHD) force balance everywhere inside the discharge: the outward kinetic pressure gradient $\nabla p$ must be cancelled at every point by the inward electromagnetic Lorentz force $\mathbf{J}\times\mathbf{B}$. Yet satisfying $\nabla p = \mathbf{J}\times\mathbf{B}$ locally is only half the story: as Module 2 proved, bending a plasma column into a closed torus introduces outward tire-tube expansion forces and vertical charge separation that destroy confinement unless poloidal magnetic flux wraps field lines into nested helical **magnetic flux surfaces**. This module derives the exact radial equilibrium equations of the cylindrical **$\theta$-pinch** and **Bennett $Z$-pinch**, defines dimensionless magnetic confinement efficiency **plasma $\beta$** ($\beta_t, \beta_p$), derives the axisymmetric toroidal **Grad–Shafranov equation** and outward **Shafranov shift**, and computes cylindrical and elongated toroidal **safety factors** $q(r)$ and $q_{95}$—setting up the stability limits of Module 6 and Link 1 of the Week 13 capstone audit.

## Static MHD equilibrium geometry and magnetic flux surfaces

Setting $\mathbf{v} = \mathbf{0}$ and $\partial/\partial t = 0$ in the ideal MHD momentum equation (Module 4) leaves three coupled equilibrium equations:

$$
\nabla p = \mathbf{J}\times\mathbf{B}, \qquad \nabla\times\mathbf{B} = \mu_0\,\mathbf{J}, \qquad \nabla\cdot\mathbf{B} = 0.
$$

Taking dot products of $\nabla p = \mathbf{J}\times\mathbf{B}$ with $\mathbf{B}$ and with $\mathbf{J}$ immediately exposes two fundamental topological theorems of magnetic confinement:

$$
\mathbf{B}\cdot\nabla p = 0, \qquad \mathbf{J}\cdot\nabla p = 0.
$$

Neither magnetic field lines nor electric current streamlines can ever cross a surface of constant pressure! Consequently, in a well-confined torus with nested constant-pressure surfaces (isobars), every magnetic field line and current streamline lies strictly **tangent** to nested closed toroidal **flux surfaces** labeled by poloidal magnetic flux $\psi(R, Z)$, so pressure is strictly a single-variable flux function $p = p(\psi)$. By the Poincaré–Hopf ("hairy ball") theorem, a smooth non-vanishing tangent vector field cannot cover a sphere without singular nulls, whereas a **torus** supports smooth everywhere-nonzero helical $\mathbf{B}$ fields—which is the deep topological reason magnetic fusion reactors (tokamaks and stellarators) are toroidal!

The fundamental figure of merit measuring how efficiently a given magnetic field confines plasma kinetic pressure is **plasma beta** ($\beta$), the dimensionless ratio of kinetic pressure $p = n_e k_B T_e + n_i k_B T_i$ to vacuum magnetic pressure $B^2 / (2\mu_0)$:

$$
\beta = \frac{p}{B^2 / (2\mu_0)} = \frac{2\mu_0\,p}{B^2}.
$$

Because fusion power density scales as $p^2 \propto \beta^2 B^4$ (Modules 8 and 16), engineers push $\beta$ as high as MHD equilibrium and stability allow while respecting the structural cost of strong superconducting coils.

## Derivation: cylindrical θ-pinch, Bennett Z-pinch, Grad–Shafranov equation, and safety factor

### 1. Cylindrical $\theta$-pinch and diamagnetic field depression

Consider an axisymmetric straight plasma cylinder of radius $a$ carrying solely an axial magnetic field $\mathbf{B} = B_z(r)\,\hat{\mathbf{z}}$ and azimuthal diamagnetic current $\mathbf{J} = J_\theta(r)\,\hat{\boldsymbol{\theta}}$. Because straight field lines possess zero curvature tension ($(\mathbf{B}\cdot\nabla)\mathbf{B} = \mathbf{0}$), radial force balance reduces strictly to total pressure conservation:

$$
\frac{d}{dr}\!\left(p(r) + \frac{B_z(r)^2}{2\mu_0}\right) = 0 \quad \implies \quad p(r) + \frac{B_z(r)^2}{2\mu_0} = \frac{B_0^2}{2\mu_0},
$$

where $B_0$ is the vacuum axial magnetic field outside the plasma ($p = 0$ at $r \ge a$). Dividing by the external magnetic pressure $B_0^2 / (2\mu_0)$ yields the exact **diamagnetic depression law**:

$$
\frac{B_{\mathrm{in}}(r)^2}{B_0^2} = 1 - \beta(r) \quad \implies \quad B_{\mathrm{in}} = B_0\,\sqrt{1 - \beta}, \qquad \beta = \frac{2\mu_0\,p}{B_0^2} \le 1.
$$

Thus a straight $\theta$-pinch can sustain up to $\beta = 1$ thermodynamically (excluding all magnetic flux from its core), and measuring the small diamagnetic drop $\Delta\Phi_B$ with an external flux loop provides a direct non-invasive diagnostic of stored plasma thermal pressure $p$ (used in Virtual Lab dataset `debye-beta-scaling-synthetic.csv`!).

### 2. Bennett $Z$-pinch equilibrium

Now flip the field geometry $90^\circ$: drive a pure axial plasma current $I$ along $\hat{\mathbf{z}}$, generating solely a circular azimuthal magnetic field $\mathbf{B} = B_\theta(r)\,\hat{\boldsymbol{\theta}}$ whose field-line curvature tension ($-B_\theta^2 / (\mu_0 r)$) pinches the plasma radially inward! In cylindrical coordinates, radial force balance $\frac{dp}{dr} = -J_z B_\theta$ with Ampère's law $\frac{1}{r}\frac{d(r B_\theta)}{dr} = \mu_0 J_z$ writes cleanly as

$$
\frac{dp}{dr} + \frac{1}{2\mu_0 r^2}\frac{d}{dr}\!\left(r^2 B_\theta^2\right) = 0.
$$

Multiply through by $2\pi r^2\,dr$ and integrate from $r = 0$ to the plasma edge $r = a$ (where $p(a) = 0$ and $B_\theta(a) = \mu_0 I / (2\pi a)$). Integrating $\int_0^a 2\pi r^2 (dp/dr)\,dr$ by parts yields $-2 \int_0^a p(r)\,2\pi r\,dr = -2 N k_B (T_e + T_i)$, where $N = \int_0^a n(r)\,2\pi r\,dr$ ($\mathrm{m^{-1}}$) is the linear particle density per meter of column length. For an isothermal quasineutral plasma ($T_e = T_i = T$, so $p = 2 n k_B T$), equating both terms produces the celebrated **Bennett pinch relation**:

$$
\mu_0\,I^2 = 16\pi\,N\,k_B T \quad \implies \quad I = \sqrt{\frac{16\pi\,N\,k_B T}{\mu_0}}.
$$

Remarkably, the Bennett current depends ONLY on line density $N$ and temperature $T$—not on the radial shape of the current profile or the column radius $a$! (Unfortunately, a pure $Z$-pinch suffers catastrophic $m = 0$ sausage and $m = 1$ kink instabilities on Alfvén timescales, Module 6.)

### 3. Axisymmetric Grad–Shafranov equation and toroidal Shafranov shift

Combine the stabilizing axial field of a $\theta$-pinch with the self-confining poloidal field of a $Z$-pinch inside an axisymmetric torus with cylindrical coordinates $(R, \phi, Z)$ centered on the torus symmetry axis! Because $\partial/\partial\phi = 0$ and $\nabla\cdot\mathbf{B} = 0$, the entire three-dimensional magnetic field is represented identically by two scalar functions—the poloidal magnetic flux function $\psi(R, Z)$ and the poloidal current function $F(\psi) = R B_\phi$:

$$
\mathbf{B} = \frac{1}{R}\,\nabla\psi \times \hat{\boldsymbol{\phi}} + \frac{F(\psi)}{R}\,\hat{\boldsymbol{\phi}}.
$$

Substituting this exact representation into Ampère's law $\mu_0\mathbf{J} = \nabla\times\mathbf{B}$ and forcing $\nabla p(\psi) = \mathbf{J}\times\mathbf{B}$ yields the cornerstone PDE of toroidal MHD equilibrium, the **Grad–Shafranov equation**:

$$
\Delta^* \psi \equiv R\,\frac{\partial}{\partial R}\!\left(\frac{1}{R}\frac{\partial\psi}{\partial R}\right) + \frac{\partial^2\psi}{\partial Z^2} = -\mu_0\,R^2\,\frac{dp}{d\psi} - F(\psi)\,\frac{dF}{d\psi}.
$$

Notice that the toroidal current density driving the equilibrium is $J_\phi = R\,(dp/d\psi) + F F'(\psi) / (\mu_0 R)$: the plasma pressure term scales linearly with $R$ (stronger on the outboard larger-$R$ side!), creating an outward "tire-tube" hoop force plus thermal expansion force that pushes the hot inner flux surfaces radially outward relative to the outer vacuum boundary by the **Shafranov shift** $\Delta_S \propto \beta_p + \ell_i / 2$. External vertical-field poloidal coils ($B_Z$) must apply an inward $\mathbf{J}_\phi \times \mathbf{B}_Z$ Lorentz force to keep the entire plasma ring centered inside the vacuum vessel!

### 4. Cylindrical and shaped tokamak safety factor ($q(r)$ and $q_{95}$)

On a helical flux surface of minor radius $r$ and major radius $R_0$, the **safety factor** $q(r)$ equals the number of toroidal transits ($\Delta\phi / 2\pi$) a magnetic field line completes during one single poloidal transit ($\Delta\theta = 2\pi$) around the minor cross section—the exact inverse of rotational transform ($\iota / 2\pi = 1/q$):

$$
q(r) = \frac{r\,B_\phi}{R_0\,B_\theta(r)}.
$$

At the circular plasma edge ($r = a$), Ampère's law gives $B_\theta(a) = \mu_0 I_p / (2\pi a)$. Substituting $\mu_0 / (2\pi) = 2 \times 10^{-7}\ \mathrm{T\cdot m/A}$ and expressing $I_p$ in mega-amperes ($\mathrm{MA}$), $B_0$ in tesla ($\mathrm{T}$), and lengths in meters gives the practical **cylindrical edge safety factor** and its standard **elongated D-shaped tokamak approximation** ($q_{95}$ at elongation $\kappa = b / a \ge 1$):

$$
q_{\mathrm{cyl}}(a) = \frac{2\pi\,a^2\,B_0}{\mu_0\,R_0\,I_p} = \frac{5\,a^2\,B_0}{R_0\,I_p\ [\mathrm{MA}]}, \qquad q_{95} \approx \frac{5\,a^2\,B_0}{R_0\,I_p\ [\mathrm{MA}]}\left(\frac{1 + \kappa^2}{2}\right).
$$

Examine the shaping leverage factor $(1 + \kappa^2)/2$! Stretching a circular cross section ($\kappa = 1.0$, factor $1.00$) vertically into an elongated D-shape ($\kappa = 1.80$, factor $2.12$) **more than doubles $q_{95}$** at fixed $I_p$, letting a compact tokamak carry over twice as much plasma current (boosting confinement $\tau_E$, Troyon beta, and Greenwald density simultaneously!) without violating external kink stability ($q_{95} \ge 3.0$)!

## Fully worked example

Evaluate pinch equilibria, diamagnetic depression, and tokamak safety factors across synthetic benchmark geometries ($\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H/m}$, $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$).

1. **Cylindrical $\theta$-pinch $\beta$ and diamagnetic field depression ($B_0 = 2.00\ \mathrm{T}$, $p = 0.600\ \mathrm{MPa}$):**
   - Vacuum magnetic pressure $p_{B0} = (2.00)^2 / (2 \times 4\pi \times 10^{-7}) = 1.59155\ \mathrm{MPa}$.
   - Plasma $\beta$:

$$
\beta = 100\,\frac{2\mu_0\,p}{B_0^2} = 100\,\frac{0.600}{1.59155} = 37.70\%.
$$

   *(Raising core pressure $50\%$ to $0.900\ \mathrm{MPa}$ at the same $2.00\ \mathrm{T}$ raises $\beta$ linearly to $56.55\%$.)*
   - Internal diamagnetic magnetic field inside the plasma core:

$$
B_{\mathrm{in}} = B_0\,\sqrt{1 - \beta} = 2.00\,\sqrt{1 - 0.37699} = 2.00 \times 0.7893 = 1.579\ \mathrm{T}.
$$

   Plasma diamagnetic currents depress the internal axial field by $0.421\ \mathrm{T}$ ($-21.1\%$) to balance the $0.600\ \mathrm{MPa}$ core pressure!

2. **Bennett $Z$-pinch equilibrium current ($N = 1.00 \times 10^{20}\ \mathrm{m^{-1}}$, $T_e = T_i = 1.00\ \mathrm{keV}$):**
   - Here $k_B T = 1000 \times 1.60217663 \times 10^{-19} = 1.60218 \times 10^{-16}\ \mathrm{J}$.

$$
I = \sqrt{\frac{16\pi\,(1.00 \times 10^{20})(1.60218 \times 10^{-16})}{4\pi \times 10^{-7}}} = \sqrt{6.4087 \times 10^{11}} = 8.005 \times 10^5\ \mathrm{A} = 0.8005\ \mathrm{MA}.
$$

   Nearly a mega-ampere of pinch current is needed solely to hold a $1\ \mathrm{keV}$ column in radial Bennett balance!

3. **Circular versus elongated tokamak safety factor ($q(a)$ and $q_{95}$):**
   - Circular tokamak ($R_0 = 3.00\ \mathrm{m}$, $a = 1.00\ \mathrm{m}$, $B_0 = 6.00\ \mathrm{T}$, $I_p = 4.00\ \mathrm{MA}$):

$$
q_{\mathrm{cyl}}(a) = \frac{5\,(1.00)^2(6.00)}{(3.00)(4.00)} = 2.500.
$$

   - Elongated compact tokamak rehearsal baseline `R_TOK_1` ($R_0 = 3.30\ \mathrm{m}$, $a = 1.10\ \mathrm{m}$, $\kappa = 1.80$, $B_0 = 9.00\ \mathrm{T}$, $I_p = 10.0\ \mathrm{MA}$):

$$
q_{95} = \frac{5\,(1.10)^2(9.00)}{(3.30)(10.0)}\left(\frac{1 + 1.80^2}{2}\right) = 1.650 \times 2.120 = 3.498.
$$

   Notice how vertical elongation $\kappa = 1.80$ turns an unstable cylindrical factor $q_{\mathrm{cyl}} = 1.65$ into a robust kink-stable $q_{95} = 3.498 > 3.00$!

## Regimes, assumptions, and non-operational scope boundaries

The algebraic $q_{95}$ formula omits finite-aspect-ratio toroidal corrections ($1/(1 - \epsilon^2)^2$), triangularity ($\delta$), and exact X-point separatrix divergence ($q \to \infty$ right at a diverted separatrix, which is why tokamak engineers evaluate $q$ at the $95\%$ poloidal flux surface!). Likewise, static MHD equilibrium neglects bulk toroidal rotation ($\rho \mathbf{v}\cdot\nabla\mathbf{v}$ centrifugal shifts) and anisotropic neutral-beam pressure tensors ($p_\parallel \neq p_\perp$). Real tokamak equilibrium reconstruction solves the nonlinear free-boundary Grad–Shafranov PDE iteratively from magnetic pickup-coil and flux-loop arrays (e.g., EFIT). Every pinch and tokamak equilibrium calculation in this personal hobby and learning open-source STEM module is a `synthetic-original` unclassified educational model developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no nuclear or reactor licensing, ASME mechanical vessel certification, magnet structural approval, PE stamp, university academic credit, or HR credentialing**.
