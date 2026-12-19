# Random Walks, Diffusion Scaling, Stokes–Einstein, and Smoluchowski Capture

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Microscopic Random Walks and Diffusive Scaling

Inside cells and microfluidic compartments, dissolved ions, metabolites, and globular proteins move via unbiased thermal collisions rather than ballistic inertia. Consider a one-dimensional discrete random walk taking steps of length $\delta$ every time interval $\tau$, moving left or right with equal probability $1/2$. Because steps are uncorrelated ($\langle \Delta x_i \Delta x_j \rangle = 0$ for $i \neq j$), the mean displacement after $N = t/\tau$ steps is zero, $\langle x(t) \rangle = 0$, while the mean-squared displacement (MSD) grows linearly in time:

$$\langle x^2(t) \rangle = N \delta^2 = \left(\frac{\delta^2}{\tau}\right) t = 2 D t, \qquad D \equiv \frac{\delta^2}{2\tau}.$$

In $d$ orthogonal spatial dimensions ($d = 1, 2, 3$), independence across axes gives $\langle r^2(t) \rangle = 2 d D t$. Consequently, the root-mean-square (RMS) excursion scales as the square root of time:

$$r_{\text{rms}}(t) = \sqrt{2 d D t}, \qquad \tau_{\text{diff}}(L) \sim \frac{L^2}{2 d D}.$$

This $L^2$ scaling has profound biological consequences. Doubling a bacterial radius increases diffusive transit time fourfold; across a $10\ \mu\text{m}$ eukaryotic cell, a protein with $D = 50\ \mu\text{m}^2/\text{s}$ diffuses across in $\sim 0.33\text{ s}$ ($3\text{D}$), whereas along a $1\text{ m}$ axon that same passive diffusion would require $\tau_{\text{diff}} \sim 1^2 / (6 \times 5 \times 10^{-11}) \approx 3.3 \times 10^{9}\text{ s} \approx 105\text{ years}$—making active motor transport mandatory over macroscopic neuronal distances.

## 2. Low-Reynolds-Number Hydrodynamics and Stokes–Einstein

In the continuum limit for a spherical particle of hydrodynamic radius $a$ moving through an incompressible Newtonian fluid of dynamic viscosity $\eta$, inertia is quantified by the dimensionless Reynolds number:

$$Re = \frac{\rho v a}{\eta}.$$

For a $1\ \mu\text{m}$ bacterium swimming at $v = 30\ \mu\text{m/s}$ in water ($\rho = 1000\text{ kg/m}^3$, $\eta \approx 10^{-3}\text{ Pa}\cdot\text{s}$), $Re \approx 3 \times 10^{-5} \ll 1$. Viscous drag completely dominates fluid inertia, so motion stops instantaneously (over sub-microsecond viscous relaxation scales) once driving forces cease. Under no-slip boundary conditions at low $Re$, Stokes' law gives the drag coefficient $\gamma = 6\pi \eta a$. Equating thermal dissipation to fluctuation via Einstein's relation ($D \gamma = k_B T$) yields the **Stokes–Einstein equation**:

$$D = \frac{k_B T}{6\pi \eta a}.$$

Notice the weak scaling with molecular mass $M$: since a compact globular protein's volume scales as $a^3 \propto M$, its diffusivity scales only as $D \propto M^{-1/3}$. An eightfold increase in molecular mass reduces $D$ by merely a factor of $2$.

## 3. First-Principles Derivation: Langevin Dynamics, Einstein–Smoluchowski & 3D Capture

### 3.1 From Langevin Dynamics to the Einstein–Smoluchowski Relation
Consider a Brownian particle of mass $m$ in one dimension subjected to viscous friction $-\gamma \dot{x}$ and a fluctuating zero-mean thermal force $\xi(t)$ arising from rapid solvent collisions:

$$m \ddot{x} + \gamma \dot{x} = \xi(t), \qquad \langle \xi(t) \rangle = 0, \qquad \langle \xi(t)\xi(t') \rangle = 2 \Gamma \delta(t - t').$$

To derive the exact MSD without assuming $D$ in advance, multiply the Langevin equation by $x(t)$ and apply the identity $x \ddot{x} = \frac{d}{dt}(x \dot{x}) - \dot{x}^2 = \frac{1}{2}\frac{d^2(x^2)}{dt^2} - \dot{x}^2$:

$$\frac{m}{2}\frac{d^2(x^2)}{dt^2} - m \dot{x}^2 + \frac{\gamma}{2}\frac{d(x^2)}{dt} = x(t)\xi(t).$$

Take the ensemble average over realizations of the thermal bath. Because $\xi(t)$ is uncorrelated with prior position ($\langle x(t)\xi(t)\rangle = 0$) and the equipartition theorem fixes thermal kinetic energy to $\frac{1}{2}m\langle \dot{x}^2\rangle = \frac{1}{2}k_B T$, the variable $u(t) \equiv \frac{d\langle x^2 \rangle}{dt}$ obeys a linear first-order ODE:

$$\frac{m}{2}\frac{du}{dt} + \frac{\gamma}{2} u = k_B T \implies u(t) = \frac{2 k_B T}{\gamma}\left(1 - e^{-t/\tau_p}\right), \qquad \tau_p \equiv \frac{m}{\gamma},$$

where $\tau_p$ is the momentum relaxation time (for a $4\text{ nm}$ protein in water, $\tau_p \sim 10^{-12}\text{ s}$). Integrating once more for $t \gg \tau_p$ (the **overdamped regime**, where inertial acceleration $m\ddot{x}$ is negligible compared with $\gamma \dot{x}$) gives:

$$\langle x^2(t) \rangle = \frac{2 k_B T}{\gamma}\left[t - \tau_p\left(1 - e^{-t/\tau_p}\right)\right] \xrightarrow{t \gg \tau_p} \frac{2 k_B T}{\gamma}\, t \equiv 2 D t \implies D = \frac{k_B T}{\gamma}.$$

Equivalently, integrating the overdamped Langevin equation $\gamma \dot{x} = \xi(t)$ directly yields $\langle x^2(t) \rangle = \frac{1}{\gamma^2}\int_0^t \int_0^t \langle \xi(t_1)\xi(t_2)\rangle\,dt_1\,dt_2 = \frac{2\Gamma}{\gamma^2}t$, which matches $2(k_B T/\gamma)t$ if and only if $\Gamma = \gamma k_B T$—a direct realization of the fluctuation–dissipation theorem.

### 3.2 Steady-State 3D Spherical Boundary-Value Derivation of the Smoluchowski Rate
Now consider two freely diffusing spherical species $A$ and $B$ with diffusivities $D_A, D_B$ and radii $a_A, a_B$. In relative coordinates $\mathbf{r} = \mathbf{r}_A - \mathbf{r}_B$, the mean-squared relative displacement is $\langle |\Delta \mathbf{r}_A - \Delta \mathbf{r}_B|^2 \rangle = 6(D_A + D_B)t$, so the pair diffuses with relative diffusivity $D_{\text{rel}} = D_A + D_B$ toward an absorbing capture sphere of radius $R_{\text{cap}} = a_A + a_B$.

In steady state ($\partial c / \partial t = 0$) with spherical symmetry, the 3D diffusion equation $\nabla \cdot (D_{\text{rel}}\nabla c) = 0$ reduces to:

$$\frac{1}{r^2}\frac{d}{dr}\!\left(r^2 \frac{dc}{dr}\right) = 0 \implies r^2 \frac{dc}{dr} = C_1 \implies c(r) = C_2 - \frac{C_1}{r}.$$

Applying the bulk reservoir condition $c(r \to \infty) = c_\infty$ fixes $C_2 = c_\infty$. Applying the perfectly absorbing contact boundary condition $c(R_{\text{cap}}) = 0$ fixes $C_1 = c_\infty R_{\text{cap}}$, yielding the steady-state depletion profile:

$$c(r) = c_\infty \left(1 - \frac{R_{\text{cap}}}{r}\right), \qquad r \ge R_{\text{cap}}.$$

By Fick's first law, the inward diffusive flux density is $j_{\text{in}}(r) = D_{\text{rel}} \frac{dc}{dr} = \frac{D_{\text{rel}} R_{\text{cap}} c_\infty}{r^2}$. Integrating over any concentric sphere of area $4\pi r^2$ gives a radius-independent total molecular capture rate $\Phi$:

$$\Phi = 4\pi r^2 j_{\text{in}}(r) = 4\pi (D_A + D_B) R_{\text{cap}}\, c_\infty \implies k_D = \frac{\Phi}{c_\infty} = 4\pi (D_A + D_B) R_{\text{cap}}\quad [\text{m}^3/\text{s}].$$

Converting molecular volume concentration to molarity ($1\text{ M} = 1000\,N_A\text{ molecules/m}^3$) yields the **Smoluchowski diffusion-limited bimolecular rate constant**:

$$k_{\text{on, max}} = 4\pi (D_A + D_B) R_{\text{cap}} (1000\,N_A) \quad [\text{M}^{-1}\text{s}^{-1}].$$

When contact does not guarantee instantaneous reaction—modeled by a finite intrinsic reaction rate $k_{\text{rxn}}$ via the Collins–Kimball radiation boundary condition $4\pi R_{\text{cap}}^2 D_{\text{rel}} c'(R_{\text{cap}}) = k_{\text{rxn}} c(R_{\text{cap}})$—solving the same ODE yields resistances in series:

$$\frac{1}{k_{\text{eff}}} = \frac{1}{k_D} + \frac{1}{k_{\text{rxn}}},$$

smoothly interpolating between diffusion-controlled ($k_{\text{rxn}} \gg k_D$) and activation-controlled ($k_{\text{rxn}} \ll k_D$) binding.

## 4. Quantitative Scaling & Regime Comparison

| Transport / Capture Regime | Characteristic Scale or Ratio | Governing Law | Typical Biological Order of Magnitude |
| --- | --- | --- | --- |
| Ballistic inertial regime | $t \ll \tau_p = m/\gamma$ | $\langle x^2 \rangle \approx (k_B T / m) t^2$ | $\tau_p \sim 1\text{–}10\text{ ps}$ for globular proteins |
| Overdamped 3D diffusion | $t \gg \tau_p,\; Re \ll 1$ | $\langle r^2 \rangle = 6 D t$, $D = k_B T / (6\pi\eta a)$ | $D \approx 50\text{–}100\ \mu\text{m}^2/\text{s}$ ($a \approx 2\text{–}4\text{ nm}$) |
| Subcellular vs. axonal transit | $\tau_{\text{diff}} = L^2 / (6D)$ | Quadratic length penalty ($\propto L^2$) | $\sim 0.3\text{ s}$ across $10\ \mu\text{m}$; $\sim 10^2\text{ yr}$ across $1\text{ m}$ |
| Globular mass dependence | $a \propto M^{1/3}$ | $D \propto M^{-1/3}$ | $8\times$ mass halves $D$ |
| Diffusion-limited capture | $k_{\text{rxn}} \gg k_D$ | $k_D = 4\pi(D_A + D_B)R_{\text{cap}}$ | $k_{\text{on, max}} \approx 10^9\text{–}10^{10}\text{ M}^{-1}\text{s}^{-1}$ |
| Reaction-limited association | $k_{\text{rxn}} \ll k_D$ | $k_{\text{eff}} \approx k_{\text{rxn}}$ (viscosity-independent) | $10^4\text{–}10^7\text{ M}^{-1}\text{s}^{-1}$ (steric/barrier gated) |

## 5. Worked Example: Synthetic Hydrodynamic Radius & Capture Time

Suppose a fictional spherical macromolecule `SynthTracer-2` has radius $a = 3.20\text{ nm}$ in synthetic aqueous buffer of viscosity $\eta = 0.890\text{ mPa}\cdot\text{s} = 8.90 \times 10^{-4}\text{ Pa}\cdot\text{s}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114 \times 10^{-21}\text{ J}$).

1. **Drag coefficient:** $\gamma = 6\pi (8.90 \times 10^{-4})(3.20 \times 10^{-9}) = 5.368 \times 10^{-11}\text{ N}\cdot\text{s/m}$.
2. **Translational diffusivity:** $D = k_B T / \gamma = 4.114 \times 10^{-21} / 5.368 \times 10^{-11} = 7.664 \times 10^{-11}\text{ m}^2/\text{s} = 76.6\ \mu\text{m}^2/\text{s}$.
3. **3D diffusive crossing time across $L = 15.0\ \mu\text{m}$:** $\tau_{\text{diff}} = \frac{L^2}{6 D} = \frac{225\ \mu\text{m}^2}{6 \times 76.64\ \mu\text{m}^2/\text{s}} = 0.489\text{ s}$.
4. **Smoluchowski limit for binding to an immobilized target ($D_{\text{rel}} = D$, $R_{\text{cap}} = 5.0\text{ nm}$):**
   $$k_{\text{on, max}} = 4\pi (7.664 \times 10^{-11})(5.0 \times 10^{-9})(6.02214 \times 10^{26}) = 2.90 \times 10^{9}\text{ M}^{-1}\text{s}^{-1}.$$
5. **Collins–Kimball check:** If steric alignment restricts the intrinsic contact rate to $k_{\text{rxn}} = 5.0 \times 10^8\text{ M}^{-1}\text{s}^{-1}$, the observed association constant falls to $k_{\text{eff}} = (k_D^{-1} + k_{\text{rxn}}^{-1})^{-1} = 4.26 \times 10^8\text{ M}^{-1}\text{s}^{-1}$—mostly reaction-limited despite rapid diffusion.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Macromolecular crowding and viscoelastic cytoplasm:** At physiological volume fractions ($\phi \approx 20\text{–}30\%$), steric obstacles and transient nonspecific sticking depress effective $D$ by $3\text{–}10\times$ relative to dilute buffer and induce anomalous subdiffusion ($\langle r^2 \rangle \propto t^\alpha$, $\alpha < 1$) on intermediate timescales, decoupling local micro-viscosity from macroscopic shear viscosity.
- **Nonspherical shape and hydration shells:** Intrinsically disordered chains, rods, and multi-domain complexes experience larger translational friction (Perrin shape factors $> 1$) and drag tightly bound hydration water, making hydrodynamic radius $a_H$ exceed dry crystallographic radius.
- **Electrostatic steering and steric patches:** Long-range Coulomb attraction between oppositely charged binding surfaces (Debye–Smoluchowski correction) can boost $k_{\text{on}}$ above the neutral steric-patch limit by $10\text{–}100\times$, whereas narrow active-site solid angles reduce isotropic Smoluchowski capture by $10^{-2}\text{–}10^{-4}$.
- **Hydrodynamic wall interactions:** Near membranes or microscope coverslips ($h \sim a$), Faxén's boundary correction increases drag $\gamma$ and breaks isotropic 3D diffusion assumptions.

All numbers above are synthetic calculations for instruction; no wet-lab assay or clinical pharmacokinetic parameter is implied.
