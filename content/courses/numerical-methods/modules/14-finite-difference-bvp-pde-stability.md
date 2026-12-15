# Finite-Difference BVPs, Parabolic/Hyperbolic PDEs, CFL, and Von Neumann Stability

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Finite-Difference Boundary-Value Problems and Matrix Conditioning

Discretizing the 1D Poisson boundary-value problem $-u''(x) = f(x)$ on $(0, L)$ with Dirichlet boundaries $u(0) = u(L) = 0$ on $N$ intervals ($\Delta x = L / N$, $n = N - 1$ interior nodes) via centered second differences gives:

$$\frac{-u_{i-1} + 2u_i - u_{i+1}}{\Delta x^2} = f(x_i), \qquad i = 1, \dots, n.$$

The resulting tridiagonal matrix $A = \frac{1}{\Delta x^2}\operatorname{tridiag}(-1, 2, -1)$ is symmetric positive definite with known eigenvalues $\lambda_k = \frac{4}{\Delta x^2}\sin^2\left(\frac{k\pi}{2N}\right)$ ($k = 1, \dots, N-1$). Consequently, its 2-norm condition number grows quadratically with grid resolution:

$$\kappa_2(A) = \frac{\lambda_{N-1}}{\lambda_1} = \frac{\cos^2(\pi / 2N)}{\sin^2(\pi / 2N)} \approx \frac{4 N^2}{\pi^2} \qquad (N \gg 1).$$

At $N = 100$, $\kappa_2(A) \approx 4.05 \times 10^3$; doubling $N$ quadruples $\kappa_2(A)$ and doubles unpreconditioned CG iteration counts. For Neumann/Robin boundaries ($u'(0) = g$), introducing a ghost node $u_{-1}$ and eliminating it with centered difference $(u_1 - u_{-1})/(2\Delta x) = g$ preserves full $O(\Delta x^2)$ boundary accuracy.

## 2. Parabolic Diffusion, Advection–Diffusion Peclet Limits, and Hyperbolic CFL

For time-dependent PDEs on step $\Delta t$ and spacing $\Delta x$:
1. **FTCS Heat Equation ($u_t = \alpha u_{xx}$):** Explicit Euler forward in time, centered in space updates $u_i^{n+1} = u_i^n + r(u_{i-1}^n - 2u_i^n + u_{i+1}^n)$, where the parabolic mesh **Fourier number** is $r = Fo = \frac{\alpha \Delta t}{\Delta x^2}$. Von Neumann Fourier mode substitution $u_i^n = G^n e^{i k x_i}$ ($\theta = k \Delta x$) yields amplification factor:
   $$G(\theta) = 1 - 4r \sin^2(\theta / 2).$$
   Requiring $|G(\theta)| \le 1$ for all $\theta \in [0, \pi]$ enforces the strict explicit parabolic step limit **$Fo = r \le \frac{1}{2}$** (or $\le \frac{1}{4}$ in 2D uniform grids).
2. **Advection–Diffusion Cell Peclet Limit ($u_t + c u_x = \alpha u_{xx}$):** Discretizing steady or transient advection with centered differences creates odd-even spatial oscillations unless the **cell Peclet number** obeys:
   $$Pe_h = \frac{|c|\,\Delta x}{\alpha} \le 2.$$
   When $Pe_h > 2$, upwind differencing removes spatial oscillations at the cost of $O(\Delta x)$ numerical diffusion.
3. **Upwind Hyperbolic Advection ($u_t + c u_x = 0$, $c > 0$):** Updating $u_i^{n+1} = u_i^n - \sigma(u_i^n - u_{i-1}^n)$ with **Courant–Friedrichs–Lewy (CFL) number** $\sigma = \frac{c \Delta t}{\Delta x}$ gives $|G(\theta)|^2 = 1 - 4\sigma(1 - \sigma)\sin^2(\theta/2)$, stable for **$0 \le \sigma \le 1$** (matching the domain-of-dependence causality requirement).

## 3. The Lax–Richtmyer Equivalence Theorem

For a well-posed linear initial-boundary-value problem, **consistency** (local truncation error vanishes as $\Delta x, \Delta t \to 0$) plus **stability** (solution operators remain uniformly bounded over $[0, T]$ as $\Delta x, \Delta t \to 0$) is **necessary and sufficient for convergence**:

$$\text{Consistency} + \text{Stability} \iff \text{Convergence}.$$

Neither consistency alone (e.g., unstable FTCS for pure advection $u_t + c u_x = 0$, where $|G(\theta)|^2 = 1 + \sigma^2 \sin^2 \theta > 1$ for every $\Delta t > 0$) nor unconditional stability alone (e.g., DuFort–Frankel with $\Delta t / \Delta x$ held constant, which converges to the wrong PDE!) guarantees convergence.

## 4. Worked Example: Poisson Conditioning, FTCS Fourier Limit, and CFL Time Step

1. **1D Dirichlet Poisson conditioning:** On $N = 80$ intervals ($\Delta x = 1/80$), the asymptotic condition number is $\kappa_2(A) \approx \frac{4(80)^2}{\pi^2} = \frac{25600}{9.869604} \approx 2593.8$ (exact ratio $\cot^2(\pi / 160) = 2592.8$).
2. **FTCS diffusion step limit:** With thermal diffusivity $\alpha = 2.0 \times 10^{-4}\text{ m}^2/\text{s}$ and $\Delta x = 0.010\text{ m}$, stability $Fo = \alpha \Delta t / \Delta x^2 \le 0.50$ restricts:
   $$\Delta t_{\max} = \frac{0.50 \times (0.010)^2}{2.0 \times 10^{-4}} = \frac{5.0 \times 10^{-5}}{2.0 \times 10^{-4}} = 0.250\text{ s}.$$
3. **Advection Peclet & CFL:** With velocity $c = 0.80\text{ m/s}$, $\alpha = 5.0 \times 10^{-3}\text{ m}^2/\text{s}$, and $\Delta x = 0.010\text{ m}$, $Pe_h = \frac{0.80 \times 0.010}{5.0 \times 10^{-3}} = 1.60 \le 2.00$ (oscillation-free central advection), and the hyperbolic CFL bound $\sigma = c\Delta t / \Delta x \le 1$ requires $\Delta t \le 0.010 / 0.80 = 0.0125\text{ s}$.

## 5. Model Assumptions and Scope Boundaries

Von Neumann stability analysis strictly governs linear constant-coefficient periodic Cauchy problems; boundary reflections and nonlinear shocks (e.g., Burgers' equation) require energy estimates, entropy conditions, or total-variation-diminishing limiters. Implicit Crank–Nicolson removes the $Fo \le 0.5$ step cap ($A$-stable) at the cost of solving a tridiagonal system each step, yet still displays high-wavenumber oscillation if $Fo \gg 1$. All examples are synthetic numerical models.
