# Explicit & Implicit Time Integration, von Neumann Stability, CFL Bounds & Stiff Diffusion Regimes

## Learning aims

Discretizing space via finite elements or finite volumes converts a transient PDE into a coupled system of ordinary differential equations in time, $\mathbf{M}\dot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{f}(t)$. Choosing an inappropriate time-marching integrator—or stepping slightly past an explicit stability boundary—turns an otherwise flawless spatial mesh into exploding floating-point `NaN` overflow within a dozen time steps! Even worse, in **stiff diffusive regimes** (fine boundary-layer meshes in thermal conduction or viscous momentum), explicit time-step limits shrink **quadratically** with grid spacing ($\Delta t \propto \Delta x^2$), while poorly chosen implicit schemes like Crank–Nicolson can remain mathematically stable yet pollute sharp thermal transients with alternating high-frequency ringing!

Building directly on differential equations (`differential-equations`) and numerical methods (`numerical-methods`), this module applies **von Neumann Fourier stability analysis** to derive exact amplification factors $G(\theta)$, proves the explicit **Courant–Friedrichs–Lewy ($\mathrm{CFL} \le 1$)** advective stability bound and the $d$-dimensional diffusive **Fourier number ($\mathrm{Fo} \le 1/(2d)$)** barrier, proves why **FTCS advection is unconditionally unstable**, contrasts **A-stable, L-stable Backward Euler** against **A-stable, non-L-stable Crank–Nicolson**, and summarizes implicit **Newmark-$\beta$** structural time integration.

## Semidiscrete stability, von Neumann Fourier modes, and the CFL/Fourier barriers

Test linear stability on a periodic uniform grid $x_j = j\Delta x$ by inserting a single discrete Fourier harmonic of dimensionless wavenumber $\theta = k\Delta x \in [-\pi, \pi]$ at time level $t^n = n\Delta t$:

$$
u_j^n = G(\theta)^n\,e^{i\,j\,\theta}, \qquad i = \sqrt{-1}.
$$

Here $G(\theta) = u_j^{n+1}/u_j^n$ is the complex **von Neumann amplification factor**; note that $\theta = \pi$ represents the highest-frequency **Nyquist (sawtooth)** grid mode $(-1)^j$. Preventing round-off perturbations from growing exponentially across arbitrary step counts requires the **von Neumann stability condition**:

$$
\left|G(\theta)\right| \le 1 \qquad \forall\,\theta \in [-\pi, \pi].
$$

### 1. Advection: FTCS unconditional instability versus explicit upwind CFL bound

Consider 1D linear advection $\partial u / \partial t + c\,\partial u / \partial x = 0$ ($c > 0$) with dimensionless **Courant–Friedrichs–Lewy number** $\mathrm{CFL} = c\,\Delta t / \Delta x$.
- **Forward-Time Centered-Space (FTCS):** $u_j^{n+1} = u_j^n - \frac{\mathrm{CFL}}{2}(u_{j+1}^n - u_{j-1}^n)$. Substituting $e^{ij\theta}$ yields $G(\theta) = 1 - i\,\mathrm{CFL}\sin\theta$, whose squared modulus is:

$$
|G(\theta)|^2 = 1 + \mathrm{CFL}^2\,\sin^2\theta > 1 \qquad \forall\,\mathrm{CFL} > 0,\ \sin\theta \neq 0!
$$

  **FTCS advection is unconditionally unstable** for EVERY positive time step, no matter how tiny!
- **Forward-Time First-Order Upwind (FTBS):** $u_j^{n+1} = u_j^n - \mathrm{CFL}(u_j^n - u_{j-1}^n)$. Substituting $e^{ij\theta}$ yields $G(\theta) = 1 - \mathrm{CFL}(1 - e^{-i\theta}) = [1 - \mathrm{CFL}(1 - \cos\theta)] - i\,\mathrm{CFL}\sin\theta$, giving:

$$
|G(\theta)|^2 = 1 - 2\,\mathrm{CFL}(1 - \mathrm{CFL})(1 - \cos\theta) \le 1 \iff 0 \le \mathrm{CFL} = \frac{c\,\Delta t}{\Delta x} \le 1.
$$

Physically, the **CFL condition** states a deep causal requirement: the numerical domain of dependence ($[x_{j-1}, x_j]$) MUST contain the physical domain of dependence ($x_j - c\Delta t$)—information cannot leapfrog more than one cell width per explicit time step!

### 2. Explicit heat diffusion: the brutal $\Delta t \propto \Delta x^2$ parabolic stiffness wall

Now discretize the $d$-dimensional heat equation $\partial T / \partial t = \alpha \nabla^2 T$ with explicit Forward Euler in time and second-order central differences in space on an isotropic grid $\Delta x$, defining the **cell Fourier (diffusion) number** $\mathrm{Fo} = \alpha\,\Delta t / \Delta x^2$. In 1D ($d = 1$):

$$
T_j^{n+1} = T_j^n + \mathrm{Fo}\left(T_{j+1}^n - 2T_j^n + T_{j-1}^n\right) \implies G(\theta) = 1 - 4\,\mathrm{Fo}\,\sin^2\!\left(\frac{\theta}{2}\right).
$$

The worst-case Nyquist mode ($\theta = \pi$, $\sin^2(\pi/2) = 1$) gives $G(\pi) = 1 - 4\mathrm{Fo} \ge -1 \iff \mathrm{Fo} \le 1/2$. Extending symmetrically across $d$ orthogonal Cartesian axes multiplies the Nyquist eigenvalue by $d$:

$$
\mathrm{Fo} = \frac{\alpha\,\Delta t}{\Delta x^2} \le \frac{1}{2d} \implies \Delta t_{\max} = \frac{\Delta x^2}{2d\,\alpha} \qquad (d = 1: \tfrac{1}{2},\ d = 2: \tfrac{1}{4},\ d = 3: \tfrac{1}{6}).
$$

Look at the parabolic stiffness penalty: halving $\Delta x$ in 3D cuts the explicit diffusive step by **$4\times$** AND multiplies spatial cells by **$8\times$**, escalating explicit runtime **$32\times$** per refinement! When explicit upwind advection and central diffusion run together in 1D, the combined positivity constraint tightens to $\mathrm{CFL} + 2\mathrm{Fo} \le 1$ (audited directly in Virtual Lab CSV `cfl-peclet-stability-synthetic.csv`, Module 13)!

## Derivation: implicit Backward Euler (L-stable) versus Crank–Nicolson (non-L-stable)

To break free of the $\Delta t \propto \Delta x^2$ explicit stiffness barrier, treat spatial diffusion **implicitly** via the $\theta_t$-method ($\theta_t = 1$ for first-order **Backward Euler**, $\theta_t = 1/2$ for second-order **Crank–Nicolson**). For 1D heat diffusion, the exact amplification factor is:

$$
G(\theta) = \frac{1 - 4(1 - \theta_t)\,\mathrm{Fo}\,\sin^2(\theta/2)}{1 + 4\theta_t\,\mathrm{Fo}\,\sin^2(\theta/2)}.
$$

Compare the two workhorse implicit schemes at the high-frequency Nyquist mode ($\theta = \pi$, $\sin^2(\pi/2) = 1$):

1. **Backward Euler ($\theta_t = 1$, $O(\Delta t)$ accurate):**

$$
G_{\mathrm{BE}}(\pi) = \frac{1}{1 + 4\,\mathrm{Fo}} \in (0, 1) \qquad \forall\,\mathrm{Fo} > 0, \qquad \lim_{\mathrm{Fo}\to\infty} G_{\mathrm{BE}}(\pi) = 0.
$$

   Backward Euler is BOTH **A-stable** ($|G| \le 1$ across the entire left-half complex plane) AND **L-stable** ($\lim_{z\to -\infty} |G(z)| = 0$): stiff high-frequency noise decays smoothly and monotonically to zero in a single large step!
2. **Crank–Nicolson ($\theta_t = 1/2$, $O(\Delta t^2)$ accurate):**

$$
G_{\mathrm{CN}}(\pi) = \frac{1 - 2\,\mathrm{Fo}}{1 + 2\,\mathrm{Fo}}, \qquad \lim_{\mathrm{Fo}\to\infty} G_{\mathrm{CN}}(\pi) = -1.
$$

   While Crank–Nicolson is unconditionally **A-stable** ($|G_{\mathrm{CN}}| < 1$ for all $\mathrm{Fo} > 0$) and second-order accurate in time, it is **NOT L-stable**! Whenever $\mathrm{Fo} > 1/2$, $G_{\mathrm{CN}}(\pi)$ turns **negative** and approaches $-1$ at large $\mathrm{Fo}$—causing sharp thermal shocks or initial discontinuities to ring with undamped alternating sign flips ($+,-,+,-$) step after step! Production multiphysics codes therefore deploy **BDF2** (second-order L-stable backward differentiation) or start Crank–Nicolson with two half-step **Rannacher Backward Euler** damping steps. In structural dynamics ($\mathbf{M}\ddot{\mathbf{u}} + \mathbf{C}\dot{\mathbf{u}} + \mathbf{K}\mathbf{u} = \mathbf{f}$), the analogous second-order unconditionally stable **Newmark-$\beta$ average-acceleration** method ($\gamma_N = 1/2, \beta_N = 1/4$) conserves energy without numerical damping, while the **HHT-$\alpha$** generalization adds controllable high-frequency dissipation to suppress spurious mesh-resolution modes.

| Time Integrator | Order | Stability Limit | High-Frequency Stiff Limit ($z \to -\infty$) | Best Use Case |
|---|---|---|---|---|
| Explicit Upwind / RK4 (advection) | 1st / 4th | $\mathrm{CFL} \le 1$ (or RK4 limit) | Unstable for large $\Delta t$ | Hyperbolic waves, compressible acoustics, explicit crash FEA |
| Explicit FTCS (diffusion) | 1st | $\mathrm{Fo} \le 1/(2d)$ ($\Delta t \propto \Delta x^2$) | Blows up violently | Coarse explicit benchmarks only |
| Backward Euler (BDF1) | 1st | Unconditionally A- & L-stable | $G \to 0$ (strong monotonic damping) | Stiff startup, robust steady pseudo-transients |
| Crank–Nicolson (Trapezoidal) | 2nd | Unconditionally A-stable (NOT L-stable) | $G \to -1$ (alternating ringing!) | Smooth diffusion at moderate $\mathrm{Fo} \lesssim 2$ |
| BDF2 / HHT-$\alpha$ | 2nd | Unconditionally A- & L-stable (damped) | $G \to 0$ (or controlled $\rho_\infty$) | Production transient CFD, CHT, and structural dynamics |

## Fully worked example

Compute explicit advection and diffusion stability ceilings alongside implicit Backward Euler and Crank–Nicolson Nyquist amplification factors.

1. **Explicit upwind advective maximum stable time step ($\mathrm{CFL} \le 1$):**
   On a cell spacing $\Delta x = 2.00\ \mathrm{mm} = 2.00 \times 10^{-3}\ \mathrm{m}$ with advection speed $u = 4.00\ \mathrm{m/s}$:

$$
\Delta t_{\max} = \frac{\Delta x}{u} = \frac{2.00 \times 10^{-3}}{4.00} = 5.00 \times 10^{-4}\ \mathrm{s} = 0.500\ \mathrm{ms}.
$$

   *(Check variant: speeding the flow to $u = 10.0\ \mathrm{m/s}$ on the same $2.00\ \mathrm{mm}$ mesh tightens the explicit step limit to $\Delta t_{\max} = 0.200\ \mathrm{ms}$.)*

2. **Explicit 1D versus 3D FTCS copper heat-diffusion time-step wall:**
   Copper has thermal diffusivity $\alpha = 1.00 \times 10^{-4}\ \mathrm{m^2/s}$. On a mesh with $\Delta x = 0.500\ \mathrm{mm} = 5.00 \times 10^{-4}\ \mathrm{m}$:
   - 1D stability limit ($\mathrm{Fo} \le 1/2$):

$$
\Delta t_{\max,1\mathrm{D}} = \frac{\Delta x^2}{2\alpha} = \frac{(5.00 \times 10^{-4})^2}{2(1.00 \times 10^{-4})} = \frac{2.50 \times 10^{-7}}{2.00 \times 10^{-4}} = 1.250 \times 10^{-3}\ \mathrm{s} = 1.250\ \mathrm{ms}.
$$

   - 3D stability limit ($\mathrm{Fo} \le 1/6$) after halving $\Delta x$ to $0.250\ \mathrm{mm} = 2.50 \times 10^{-4}\ \mathrm{m}$:

$$
\Delta t_{\max,3\mathrm{D}} = \frac{\Delta x^2}{6\alpha} = \frac{(2.50 \times 10^{-4})^2}{6(1.00 \times 10^{-4})} = 1.042 \times 10^{-4}\ \mathrm{s} = 0.1042\ \mathrm{ms}\ (12\times\text{ smaller!}).
$$

3. **Backward Euler versus Crank–Nicolson Nyquist amplification factor:**
   - Backward Euler at $\mathrm{Fo} = 2.00$ ($\theta = \pi$):

$$
G_{\mathrm{BE}}(\pi) = \frac{1}{1 + 4(2.00)} = \frac{1}{9} = 0.1111\ (\text{positive, heavily damped!}).
$$

   - Crank–Nicolson at stiff $\mathrm{Fo} = 10.0$ ($\theta = \pi$):

$$
G_{\mathrm{CN}}(\pi) = \frac{1 - 2(10.0)}{1 + 2(10.0)} = -\frac{19}{21} = -0.9048\ (\text{stable }|G|<1\text{ yet ringing wildly every step!}).
$$

## Regimes, assumptions, and non-operational scope boundaries

von Neumann Fourier analysis strictly assumes linear, constant-coefficient PDEs on periodic domains; boundary conditions, nonlinear convective shocks, or strong variable-property coupling can trigger instabilities even below the linear CFL ceiling, motivating practical safety margins ($\mathrm{CFL} \le 0.5$–$0.8$). Conversely, unconditional implicit stability guarantees ONLY boundedness, never temporal accuracy—time steps must still resolve the physical shedding, thermal-ramp, or vibration timescale! All stability bounds and time-stepping examples in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or nuclear transient-safety qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
