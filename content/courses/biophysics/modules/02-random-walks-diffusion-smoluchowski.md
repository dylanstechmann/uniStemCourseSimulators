# Random Walks, Diffusion Scaling, Stokes–Einstein, and Smoluchowski Capture

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Microscopic Random Walks and Diffusive Scaling

Inside cells and microfluidic compartments, dissolved ions, metabolites, and globular proteins move via unbiased thermal collisions rather than ballistic inertia. Consider a one-dimensional discrete random walk taking steps of length $\delta$ every time interval $\tau$, moving left or right with equal probability $1/2$. Because steps are uncorrelated ($\langle \Delta x_i \Delta x_j \rangle = 0$ for $i \neq j$), the mean displacement after $N = t/\tau$ steps is zero, $\langle x(t) \rangle = 0$, while the mean-squared displacement (MSD) grows linearly in time:

$$\langle x^2(t) \rangle = N \delta^2 = \left(\frac{\delta^2}{\tau}\right) t = 2 D t, \qquad D \equiv \frac{\delta^2}{2\tau}.$$

In $d$ orthogonal spatial dimensions ($d = 1, 2, 3$), independence across axes gives $\langle r^2(t) \rangle = 2 d D t$. Consequently, the root-mean-square (RMS) excursion scales as the square root of time:

$$r_{\text{rms}}(t) = \sqrt{2 d D t}, \qquad \tau_{\text{diff}}(L) \sim \frac{L^2}{2 d D}.$$

This $L^2$ scaling has profound biological consequences. Doubling a bacterial radius increases diffusive transit time fourfold; across a $10\ \mu\text{m}$ eukaryotic cell, a protein with $D = 50\ \mu\text{m}^2/\text{s}$ diffuses across in $\sim 0.33\text{ s}$ ($3\text{D}$), whereas along a $1\text{ m}$ axon that same passive diffusion would require $\tau_{\text{diff}} \sim 1^2 / (6 \times 5 \times 10^{-11}) \approx 3.3 \times 10^{9}\text{ s} \approx 105\text{ years}$—making active motor transport mandatory over macroscopic neuronal distances.

## 2. Low-Reynolds-Number Hydrodynamics and Stokes–Einstein

In the continuum limit for a spherical particle of hydrodynamic radius $a$ moving through an incompressible Newtonian fluid of dynamic viscosity $\eta$, inertia is quantified by the dimensionless Reynolds number:

$$Re = \frac{\rho v a}{\eta}.$$

For a $1\ \mu\text{m}$ bacterium swimming at $v = 30\ \mu\text{m/s}$ in water ($\rho = 1000\text{ kg/m}^3$, $\eta \approx 10^{-3}\text{ Pa}\cdot\text{s}$), $Re \approx 3 \times 10^{-5} \ll 1$. Viscous drag completely dominates fluid inertia, so motion stops instantaneously (over sub-microsecond viscous relaxation scales) once driving forces cease. Under no-slip boundary conditions at low $Re$, Stokes' law gives the drag coefficient $\gamma = 6\pi \eta a$.

Equating thermal energy dissipation to fluctuation via Einstein's fluctuation–dissipation relation ($D \gamma = k_B T$) produces the **Stokes–Einstein equation**:

$$D = \frac{k_B T}{6\pi \eta a}.$$

Notice the weak scaling with molecular mass $M$: since a compact globular protein's volume scales as $a^3 \propto M$, its diffusivity scales only as $D \propto M^{-1/3}$. An eightfold increase in molecular mass reduces $D$ by merely a factor of $2$.

## 3. Smoluchowski Diffusion-Limited Capture Rate

How fast can two freely diffusing molecules find one another in 3D solution? Marian Smoluchowski modeled a stationary spherical sink of capture radius $R_{\text{cap}} = a_A + a_B$ surrounded by a bulk concentration $c_\infty$ of ligands with relative diffusivity $D_{\text{rel}} = D_A + D_B$. Solving the steady-state spherically symmetric Laplace equation $\nabla^2 c(r) = 0$ with boundary conditions $c(R_{\text{cap}}) = 0$ (perfectly absorbing sphere) and $c(\infty) = c_\infty$ yields $c(r) = c_\infty (1 - R_{\text{cap}}/r)$. Integrating the inward Fickian flux $J = 4\pi r^2 D_{\text{rel}} \frac{dc}{dr}$ gives the per-molecule capture rate $\Phi = 4\pi D_{\text{rel}} R_{\text{cap}} c_\infty$.

Converting concentration to molarity ($1\text{ M} = 1000\,N_A\text{ molecules/m}^3$) yields the **Smoluchowski second-order association rate constant**:

$$k_{\text{on, max}} = 4\pi D_{\text{rel}} R_{\text{cap}} (1000\,N_A) \quad [\text{M}^{-1}\text{s}^{-1}].$$

For typical small proteins ($D_{\text{rel}} \approx 1.5 \times 10^{-10}\text{ m}^2/\text{s}$, $R_{\text{cap}} \approx 4\text{ nm}$), $k_{\text{on, max}} \approx 4.5 \times 10^{9}\text{ M}^{-1}\text{s}^{-1}$. Real biomolecular association rates are typically lower ($10^5\text{–}10^8\text{ M}^{-1}\text{s}^{-1}$) because of orientational steric constraints, electrostatic steering/repulsion, and conformational gating.

## 4. Worked Example: Synthetic Hydrodynamic Radius & Capture Time

Suppose a fictional spherical macromolecule `SynthTracer-2` has radius $a = 3.20\text{ nm}$ in synthetic aqueous buffer of viscosity $\eta = 0.890\text{ mPa}\cdot\text{s} = 8.90 \times 10^{-4}\text{ Pa}\cdot\text{s}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114 \times 10^{-21}\text{ J}$).

1. **Drag coefficient:** $\gamma = 6\pi (8.90 \times 10^{-4})(3.20 \times 10^{-9}) = 5.368 \times 10^{-11}\text{ N}\cdot\text{s/m}$.
2. **Translational diffusivity:** $D = k_B T / \gamma = 4.114 \times 10^{-21} / 5.368 \times 10^{-11} = 7.664 \times 10^{-11}\text{ m}^2/\text{s} = 76.6\ \mu\text{m}^2/\text{s}$.
3. **3D diffusive crossing time across $L = 15.0\ \mu\text{m}$:** $\tau_{\text{diff}} = \frac{L^2}{6 D} = \frac{225\ \mu\text{m}^2}{6 \times 76.64\ \mu\text{m}^2/\text{s}} = 0.489\text{ s}$.
4. **Smoluchowski limit for binding to an immobilized target ($D_{\text{rel}} = D$, $R_{\text{cap}} = 5.0\text{ nm}$):**
   $$k_{\text{on, max}} = 4\pi (7.664 \times 10^{-11})(5.0 \times 10^{-9})(6.02214 \times 10^{26}) = 2.90 \times 10^{9}\text{ M}^{-1}\text{s}^{-1}.$$

## 5. Model Assumptions and Scope Boundaries

Stokes–Einstein assumes a rigid, spherical solute much larger than solvent molecules in an unbounded, homogeneous continuum; macromolecular crowding in cytoplasm slows effective diffusivity and can induce subdiffusion ($\langle r^2 \rangle \propto t^\alpha$, $\alpha < 1$). The Smoluchowski rate assumes no long-range interactions and unity reaction probability upon contact. All numbers above are synthetic calculations for instruction; no wet-lab assay or clinical pharmacokinetic parameter is implied.
