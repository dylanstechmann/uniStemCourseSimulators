# Turbulence Modeling Trade-Offs: RANS ($k$–$\epsilon$ / $k$–$\omega$ SST), Wall $y^+$ & LES Resolution Scaling

## Learning aims

Nearly every practical internal cooling channel, aerospace wing, gas-turbine passage, and industrial heat exchanger operates in the **turbulent regime** ($\mathrm{Re} \gg 2300$), filled with three-dimensional, unsteady, chaotic eddies spanning decades of spatial length scales—from the macroscopic duct diameter $L$ all the way down to the microscopic **Kolmogorov dissipation scale** $\eta \sim L\,\mathrm{Re}^{-3/4}$ where molecular viscosity converts turbulent kinetic energy into heat! Resolving every single eddy down to $\eta$ via **Direct Numerical Simulation (DNS)** demands spatial cell counts scaling brutally as $N_{\mathrm{DNS}} \sim \mathrm{Re}^{9/4}$ (hundreds of billions of cells at engineering Reynolds numbers!). Consequently, industrial CFD navigates a stark fidelity-versus-cost hierarchy across **Reynolds-Averaged Navier–Stokes (RANS)** closures ($k$–$\epsilon$ and Menter's $k$–$\omega$ SST) and scale-resolving **Large Eddy Simulation (LES)**.

Building directly on fluid mechanics (`fluid-mechanics`) and Modules 6–9, this module formulates the **Reynolds stress closure problem** and **Boussinesq eddy viscosity**, derives the universal **law of the wall** ($u^+$ versus $y^+$ across viscous sublayer, buffer layer, and log-law region), computes exact first-cell wall spacing $\Delta y_1$ for wall-resolved ($y^+ \le 1$) versus wall-function ($30 \le y^+ \le 100$) grids, explains why the **buffer layer ($5 < y^+ < 30$)** corrupts standard wall models, and quantifies Kolmogorov scale $\eta$, DNS $\mathrm{Re}^{9/4}$, and LES near-wall resolution scaling.

## Reynolds averaging, Boussinesq eddy viscosity, and RANS closure trade-offs

Applying **Reynolds decomposition** $\mathbf{u}(\mathbf{x}, t) = \overline{\mathbf{u}}(\mathbf{x}) + \mathbf{u}'(\mathbf{x}, t)$ to the incompressible Navier–Stokes equations and time-averaging introduces six unknown symmetric **Reynolds stress** components $-\rho\,\overline{u_i' u_j'}$ representing turbulent momentum transport by unresolved eddies. Because six new unknowns enter without six new exact equations, the system is unclosed (**turbulence closure problem**). Linear eddy-viscosity RANS models close the system via the **Boussinesq hypothesis**, modeling anisotropic Reynolds stresses analogously to Newtonian viscous shear using a flow-dependent **turbulent kinematic eddy viscosity** $\nu_t$:

$$
-\overline{u_i' u_j'} = \nu_t\left(\frac{\partial \overline{u}_i}{\partial x_j} + \frac{\partial \overline{u}_j}{\partial x_i}\right) - \frac{2}{3}\,k\,\delta_{ij}, \qquad k = \frac{1}{2}\,\overline{u_m' u_m'}.
$$

Two two-equation RANS closures dominate engineering CFD:
1. **Standard $k$–$\epsilon$ model (Launder & Spalding):** Solves transport PDEs for turbulent kinetic energy $k$ ($\mathrm{m^2/s^2}$) and isotropic dissipation rate $\epsilon$ ($\mathrm{m^2/s^3}$), computing eddy viscosity via:

$$
\nu_t = C_\mu\,\frac{k^2}{\epsilon}, \qquad C_\mu = 0.090.
$$

   Standard $k$–$\epsilon$ performs robustly in free shear layers and fully attached core duct flows, yet suffers from singular damping stiffness right at no-slip walls (requiring **log-law wall functions** at $30 \le y^+ \le 100$) and notoriously **over-predicts eddy viscosity** under adverse pressure gradients, delaying predicted flow separation!
2. **$k$–$\omega$ SST (Shear Stress Transport, Menter):** Solves transport equations for $k$ and specific dissipation rate $\omega \propto \epsilon / k$ ($\mathrm{s^{-1}}$), yielding $\nu_t = k / \omega$ (with a shear-stress limiter near walls). SST uses a smooth wall-distance **blending function $F_1$** to combine the best of both worlds: accurate, wall-function-free **$k$–$\omega$ integration straight down through the viscous sublayer** ($y^+ \le 1$) near solid walls—dramatically improving heat-transfer Nusselt numbers and adverse-pressure-gradient separation—while smoothly blending back to freestream-insensitive **$k$–$\epsilon$** in the outer bulk flow!

## Derivation: law of the wall ($y^+$, $u^+$), near-wall meshing, and DNS/LES scaling

### 1. Friction velocity, dimensionless wall distance $y^+$, and the universal law of the wall

Near a smooth no-slip wall carrying wall shear stress $\tau_w = \frac{1}{2} C_f \rho U^2$, define the characteristic **friction velocity** $u_\tau$, **viscous length scale** $\delta_\nu$, dimensionless wall coordinate **$y^+$**, and dimensionless streamwise velocity **$u^+$**:

$$
u_\tau = \sqrt{\frac{\tau_w}{\rho}} = U\sqrt{\frac{C_f}{2}}, \qquad \delta_\nu = \frac{\mu}{\rho\,u_\tau}, \qquad y^+ = \frac{\rho\,u_\tau\,y}{\mu} = \frac{y}{\delta_\nu}, \qquad u^+ = \frac{\overline{u}}{u_\tau}.
$$

Consequently, placing the first cell center at target $y^+$ requires exact physical wall distance:

$$
\Delta y_1 = \frac{\mu\,y^+}{\rho\,u_\tau}.
$$

Dimensional analysis and asymptotic boundary-layer matching divide the turbulent near-wall profile into three distinct structural zones:
- **Viscous sublayer ($y^+ < 5$):** Molecular viscosity dominates completely; velocity varies linearly with wall distance: $u^+ = y^+$. Wall-resolved $k$–$\omega$ SST and CHT heat-transfer audits demand **$y^+ \le 1.0$** with $10$–$15$ prism layers spanning $y^+ < 30$.
- **Buffer layer ($5 < y^+ < 30$):** Molecular shear and turbulent Reynolds shear are comparable; NEITHER the linear law nor the log law holds! **Placing the first cell center inside $5 < y^+ < 30$ (say $y^+ = 12$) is a classic CFD meshing blunder** that corrupts both standard wall functions (which assume log-law equilibrium) and wall-resolved integration (which misses the viscous sublayer slope), introducing $15$–$40\%$ errors in skin friction and convective heat-transfer coefficient $h$!
- **Logarithmic overlap layer ($30 < y^+ < 300$):** Inertial eddies govern momentum exchange according to the von Kármán **log law** ($\kappa = 0.41$, $B = 5.20$ for smooth walls):

$$
u^+ = \frac{1}{\kappa}\,\ln\!\left(y^+\right) + B = \frac{1}{0.41}\,\ln\!\left(y^+\right) + 5.20.
$$

### 2. Kolmogorov dissipation scale, DNS $\mathrm{Re}^{9/4}$ wall, and LES scaling

In high-Reynolds homogeneous turbulence, large energy-containing eddies of scale $L$ and speed $U$ cascade kinetic energy at rate $\epsilon \sim U^3 / L$ down to microscopic viscous dissipation eddies of **Kolmogorov length scale** $\eta = (\nu^3 / \epsilon)^{1/4}$:

$$
\frac{\eta}{L} \sim \left(\frac{\nu^3}{U^3 L^3}\right)^{1/4} = \mathrm{Re}^{-3/4} \implies \eta = L\,\mathrm{Re}^{-3/4}.
$$

Resolving every eddy in 3D across a cube of side $L$ with mesh spacing $\Delta x \sim \eta$ requires spatial grid points scaling as:

$$
N_{\mathrm{DNS}} \sim \left(\frac{L}{\eta}\right)^3 \sim \left(\mathrm{Re}^{3/4}\right)^3 = \mathrm{Re}^{9/4} = \mathrm{Re}^{2.25}.
$$

Adding CFL time-step constraints pushes total DNS computational operations to $O(\mathrm{Re}^3)$! **Large Eddy Simulation (LES)** reduces bulk cost by filtering out small isotropic subgrid-scale (SGS) eddies (modeled via Smagorinsky or WALE eddy viscosity) while resolving energy-carrying large eddies directly. However, because near-wall turbulent streaks shrink with $\delta_\nu \propto \mathrm{Re}^{-1}$, **wall-resolved LES (WRLES)** still costs $N_{\mathrm{WRLES}} \sim \mathrm{Re}^{13/7} \approx \mathrm{Re}^{1.86}$, motivating hybrid **Wall-Modeled LES (WMLES)** ($N_{\mathrm{WMLES}} \sim \mathrm{Re}^1$) or **Detached Eddy Simulation (DES)** (RANS in attached boundary layers, LES in separated wakes) for high-$\mathrm{Re}$ engineering flows!

| Turbulence Fidelity | Resolved Scales | Near-Wall $y^+$ Target | 3D Grid Scaling | Best Engineering Role |
|---|---|---|---|---|
| Steady RANS ($k$–$\epsilon$ WF) | None (time-averaged) | $30 \le y^+ \le 100$ | Weakly $\ln(\mathrm{Re})$ | Fast attached duct & preliminary pressure drop |
| Steady/URANS ($k$–$\omega$ SST) | Mean / low-freq shedding | **$y^+ \le 1.0$** | Weakly $\mathrm{Re}$ (wall normal) | CHT cooling channels, adverse pressure gradients, separation |
| Wall-Modeled LES / DES | Outer large eddies | Wall model / RANS BL | $O(\mathrm{Re}^1)$ | Massive bluff-body wakes, aeroacoustics, thermal mixing |
| Wall-Resolved LES (WRLES) | Energy-containing + BL streaks | $y^+ \le 1$, $\Delta x^+ \le 40$ | $O(\mathrm{Re}^{13/7})$ | Moderate-$\mathrm{Re}$ transition & separated heat transfer |
| Direct Numerical Simulation (DNS) | All eddies down to $\eta$ | $y^+ < 1$, isotropic $\eta$ | **$O(\mathrm{Re}^{9/4})$** | Fundamental benchmark physics ($10^3 \lesssim \mathrm{Re} \lesssim 10^4$) |

## Fully worked example

Calculate exact wall-resolved first-cell spacing $\Delta y_1$, $k$–$\epsilon$ eddy viscosity, log-law $u^+$, Kolmogorov length $\eta$, and DNS scaling penalty.

1. **Wall-resolved first-cell height $\Delta y_1$ for $y^+ = 1.00$ in liquid water:**
   Water ($\rho = 998.0\ \mathrm{kg/m^3}$, $\mu = 8.90 \times 10^{-4}\ \mathrm{Pa\cdot s}$) flows through a cooling duct at $U = 2.00\ \mathrm{m/s}$ with wall skin-friction coefficient $C_f = 0.0050$:
   - Friction velocity: $u_\tau = U\sqrt{C_f/2} = 2.00\sqrt{0.0025} = 2.00(0.0500) = 0.1000\ \mathrm{m/s}$.
   - First-cell wall center height for $y^+ = 1.00$:

$$
\Delta y_1 = \frac{\mu\,y^+}{\rho\,u_\tau} = \frac{(8.90 \times 10^{-4})(1.00)}{(998.0)(0.1000)} = 8.918 \times 10^{-6}\ \mathrm{m} = 8.918\ \mu\mathrm{m}.
$$

   *(Check variant: doubling bulk coolant velocity to $U = 4.00\ \mathrm{m/s}$ at the same $C_f = 0.0050$ doubles $u_\tau = 0.2000\ \mathrm{m/s}$ and cuts required wall height in half to $\Delta y_1 = 4.459\ \mu\mathrm{m}$!)*

2. **Standard $k$–$\epsilon$ turbulent eddy viscosity ($\nu_t$):**
   At a channel cell reporting $k = 0.400\ \mathrm{m^2/s^2}$ and $\epsilon = 2.40\ \mathrm{m^2/s^3}$ with $C_\mu = 0.090$:

$$
\nu_t = C_\mu\,\frac{k^2}{\epsilon} = 0.090\,\frac{(0.400)^2}{2.40} = \frac{0.0144}{2.40} = 0.00600\ \mathrm{m^2/s}
$$

   (more than $6700\times$ larger than water's molecular kinematic viscosity $\nu = 8.92 \times 10^{-7}\ \mathrm{m^2/s}$!).

3. **Log-law dimensionless velocity ($u^+$) at $y^+ = 50.0$:**

$$
u^+(50.0) = \frac{1}{0.41}\,\ln(50.0) + 5.20 = \frac{3.91202}{0.41} + 5.20 = 9.5415 + 5.20 = 14.74.
$$

4. **Kolmogorov dissipation length ($\eta$) and DNS grid-count explosion:**
   - For a laboratory duct of scale $L = 0.100\ \mathrm{m}$ at $\mathrm{Re} = 1.00 \times 10^4$:

$$
\eta = L\,\mathrm{Re}^{-3/4} = 0.100\,(10^4)^{-3/4} = 0.100 \times 10^{-3}\ \mathrm{m} = 100.0\ \mu\mathrm{m}.
$$

   - Increasing Reynolds number by a factor of $10\times$ multiplies 3D DNS spatial cell count by:

$$
\frac{N_{\mathrm{DNS}}(10\,\mathrm{Re})}{N_{\mathrm{DNS}}(\mathrm{Re})} = 10^{9/4} = 10^{2.25} = 177.8\ \text{fold!}
$$

   That $177.8\times$ per-decade spatial explosion explains why RANS ($k$–$\omega$ SST) and hybrid WMLES remain indispensable across high-$\mathrm{Re}$ engineering design!

## Regimes, assumptions, and non-operational scope boundaries

Linear isotropic Boussinesq RANS closures ($k$–$\epsilon$ and $k$–$\omega$ SST) cannot capture secondary corner vortices driven by Reynolds-stress anisotropy in non-circular ducts, strong streamline-curvature/rotation stabilization, or laminar-to-turbulent bypass transition without dedicated Reynolds-stress transport (RSM) or $\gamma$–$\mathrm{Re}_\theta$ transition models. Furthermore, RANS wall heat-transfer predictions carry substantial epistemic model uncertainty ($\pm 10$–$25\%$) that mesh refinement alone can NEVER eliminate (Module 12). All turbulence scalings and worked exercises in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or nuclear safety qualification, no FAA/EASA aerodynamic certification, no university academic credit, and no HR credentialing**.
