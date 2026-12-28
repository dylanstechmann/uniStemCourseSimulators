# Strong-to-Weak PDE Variational Forms, Essential vs. Natural Boundary Conditions & Galerkin Orthogonality

## Learning aims

Engineering continua—loaded structural frames, conducting heat sinks, pressurized vessels, and steady potential flows—are governed by partial differential equations (PDEs) expressing pointwise local balance of momentum or energy. Yet exact closed-form classical solutions exist only for a handful of highly idealized geometries with smooth coefficients and simple boundary shapes. Whenever a real component features cutouts, stepped cross sections, mixed material interfaces, or spatially varying loads, the second derivatives demanded by the classical **strong form** fail to exist across material interfaces, and analytical separation of variables breaks down completely. The **Finite Element Method (FEM)** surmounts this impasse by recasting the pointwise PDE into an equivalent integral **weak (variational) form**, cutting the required derivative order in half through integration by parts, embedding flux-type boundary conditions naturally inside the boundary integral, and projecting the infinite-dimensional solution onto a finite-dimensional piecewise polynomial subspace via the **Bubnov–Galerkin method**.

Positioned strictly above linear algebra (`linear-algebra`), differential equations (`differential-equations`), numerical methods (`numerical-methods`), and mechanics of materials (`mechanics-of-materials`), this opening module builds the mathematical backbone of modern finite element analysis: converting 1D elliptic boundary-value problems from strong form to weak form, distinguishing **essential (Dirichlet)** from **natural (Neumann and Robin)** boundary conditions, proving **Galerkin orthogonality** and **Céa's lemma** (best approximation in the energy norm), and quantifying optimal asymptotic error convergence rates in both the energy ($H^1$) and mean-square ($L^2$) norms via the **Aubin–Nitsche duality argument**.

## Strong form versus weak form and Sobolev spaces

Consider a general one-dimensional linear elliptic boundary-value problem governing either axial elastic bar deformation (with axial rigidity $EA(x) > 0$, axial displacement $u(x)$, and distributed axial force $f(x)$ in $\mathrm{N/m}$) or steady 1D heat conduction (with thermal conductivity $k(x) > 0$, temperature $T(x)$, and volumetric heat generation $q'''(x)$ in $\mathrm{W/m^3}$) on an interval $\Omega = (0, L)$:

$$
-\frac{d}{dx}\!\left(p(x)\,\frac{du}{dx}\right) = f(x), \qquad x \in (0, L),
$$

subject to a prescribed value at the left end $x = 0$ and a prescribed flux or traction at the right end $x = L$:

$$
u(0) = g_0, \qquad p(L)\,\frac{du}{dx}\Big|_{x=L} = h_L.
$$

In this classical **strong form**, the candidate solution $u(x)$ must be twice continuously differentiable ($u \in C^2(0, L)$) whenever $p(x)$ is smooth, so that the second derivative $u''(x)$ is defined pointwise everywhere. If the bar abruptly changes cross-sectional area or material stiffness $p(x)$ at an interior step $x = x_s$, the strain $u'(x)$ jumps discontinuously so that flux $p u'$ remains continuous; $u''(x_s)$ ceases to exist in the classical sense!

The variational formulation resolves this regularity barrier cleanly by working in the **Sobolev space** $H^1(0, L)$—the Hilbert space of square-integrable functions whose first weak (distributional) derivative is also square-integrable:

$$
H^1(0, L) = \left\{ v : \int_0^L v(x)^2\,dx < \infty \quad \text{and} \quad \int_0^L \left(\frac{dv}{dx}\right)^2 dx < \infty \right\}.
$$

Piecewise linear continuous functions ("hat" basis functions with kinks at finite element nodes) belong comfortably to $H^1(0, L)$ even though they are not in $C^1(0, L)$ or $C^2(0, L)$! To build the trial space $\mathcal{S}$ for the unknown field $u$ and the test (weight) space $\mathcal{V}$ for arbitrary virtual variations $v$, enforce the **essential (Dirichlet)** condition directly in the function spaces:

$$
\mathcal{S} = \left\{ u \in H^1(0, L) : u(0) = g_0 \right\}, \qquad \mathcal{V} = \left\{ v \in H^1(0, L) : v(0) = 0 \right\}.
$$

Notice a foundational principle of variational mechanics: **essential boundary conditions** constrain the primary field variable ($u$, temperature, or displacement) directly and MUST be built explicitly into $\mathcal{S}$ and homogeneously ($v = 0$) into $\mathcal{V}$. By contrast, **natural boundary conditions** constrain derivatives (heat flux, axial traction, or Robin convective heat loss) and are NEVER imposed directly on $\mathcal{S}$ or $\mathcal{V}$; instead, they emerge automatically from integration by parts!

| Boundary Condition Class | Physical Examples (Structural / Thermal) | Where Enforced in FEM | Effect on Test Space $\mathcal{V}$ |
|---|---|---|---|
| Essential (Dirichlet) | Prescribed displacement $u = g_0$; fixed wall temperature $T = T_0$ | Explicitly constrained in trial space $\mathcal{S}$ (elimination/penalty) | Homogeneous $v = 0$ on $\Gamma_D$ |
| Natural (Neumann) | Prescribed tip traction $EAu' = P$; imposed heat flux $-kT' = q''$ | Added to linear load functional $L(v)$ via boundary term | Free ($v$ arbitrary on $\Gamma_N$) |
| Natural (Robin / Mixed) | Elastic tip spring $EAu' + k_s u = 0$; convection $-kT' = h(T - T_\infty)$ | Contributes diagonal stiffness to $a(u,v)$ and source to $L(v)$ | Free ($v$ arbitrary on $\Gamma_R$) |

## Derivation: integration by parts, Galerkin orthogonality, and energy-norm optimality

### 1. Weighted residual and integration by parts

Multiply the strong-form PDE by an arbitrary admissible test function $v \in \mathcal{V}$ and integrate over the domain $(0, L)$:

$$
-\int_0^L \frac{d}{dx}\!\left(p(x)\,\frac{du}{dx}\right) v(x)\,dx = \int_0^L f(x)\,v(x)\,dx.
$$

Apply integration by parts to shift one derivative from $u$ onto $v$:

$$
\int_0^L p(x)\,\frac{du}{dx}\,\frac{dv}{dx}\,dx - \left[p(x)\,\frac{du}{dx}\,v(x)\right]_0^L = \int_0^L f(x)\,v(x)\,dx.
$$

Evaluate the boundary bracket carefully: at $x = 0$, every admissible test function satisfies $v(0) = 0$, eliminating the unknown reaction force $p(0)u'(0)$ automatically! At $x = L$, substitute the natural Neumann flux $p(L)u'(L) = h_L$ directly into the bracket. Moving the known boundary term to the right-hand side yields the canonical **abstract weak form**: find $u \in \mathcal{S}$ such that

$$
a(u, v) = L(v) \qquad \forall\,v \in \mathcal{V},
$$

where the symmetric, coercive **bilinear energy form** $a(\cdot, \cdot)$ and continuous **linear load functional** $L(\cdot)$ are defined by

$$
a(u, v) = \int_0^L p(x)\,u'(x)\,v'(x)\,dx, \qquad L(v) = \int_0^L f(x)\,v(x)\,dx + h_L\,v(L).
$$

When $a(\cdot, \cdot)$ is symmetric and positive definite on $\mathcal{V}$, solving $a(u, v) = L(v)$ is mathematically equivalent to minimizing the **total potential energy functional** $\Pi(w) = \frac{1}{2}a(w, w) - L(w)$ (the Rayleigh–Ritz principle!). Notice also that for a homogeneous Dirichlet condition $g_0 = 0$, setting $v = u$ gives $a(u, u) = L(u)$, so the exact stored elastic strain energy equals $U = \frac{1}{2}a(u, u) = \frac{1}{2}L(u)$.

### 2. Bubnov–Galerkin discretization and Galerkin orthogonality

Restrict the infinite-dimensional spaces to a finite-dimensional $n$-DOF polynomial subspace $\mathcal{V}_h \subset \mathcal{V}$ (with $\mathcal{S}_h = \mathcal{V}_h$ when $g_0 = 0$) spanned by basis functions $\{N_1(x), \dots, N_n(x)\}$. The **Bubnov–Galerkin** finite element solution $u_h \in \mathcal{V}_h$ satisfies

$$
a(u_h, v_h) = L(v_h) \qquad \forall\,v_h \in \mathcal{V}_h.
$$

Because $\mathcal{V}_h \subset \mathcal{V}$, the exact solution $u$ ALSO satisfies $a(u, v_h) = L(v_h)$ for every $v_h \in \mathcal{V}_h$. Subtracting the discrete equation from the exact weak equation yields **Galerkin orthogonality** for the discretization error $e = u - u_h$:

$$
a(u - u_h, v_h) = 0 \qquad \forall\,v_h \in \mathcal{V}_h.
$$

Defining the **energy norm** $\|w\|_E = \sqrt{a(w, w)}$, Galerkin orthogonality immediately implies a **Pythagorean energy identity**! Since $u_h \in \mathcal{V}_h$, we have $a(u - u_h, u_h) = 0$, whence

$$
\|u\|_E^2 = a(u_h + e, u_h + e) = \|u_h\|_E^2 + 2\,a(e, u_h) + \|e\|_E^2 = \|u_h\|_E^2 + \|e\|_E^2 \quad \implies \quad \|e\|_E^2 = a(u, u) - a(u_h, u_h).
$$

Two profound structural consequences follow instantly:
1. **Conforming FEM always underestimates total strain energy** ($a(u_h, u_h) \le a(u, u)$), meaning conforming displacement-based finite elements are **too stiff** from below in strain energy and approach the true flexibility monotonically from below as meshes are nested and refined!
2. **Best-approximation optimality (Céa's lemma):** For ANY candidate function $v_h \in \mathcal{V}_h$, setting $w_h = u_h - v_h \in \mathcal{V}_h$ gives $a(u - u_h, u_h - v_h) = 0$, so $\|u - v_h\|_E^2 = \|u - u_h\|_E^2 + \|u_h - v_h\|_E^2 \ge \|u - u_h\|_E^2$. Therefore, out of all infinitely many functions in $\mathcal{V}_h$, the Galerkin solution $u_h$ minimizes the exact energy-norm error:

$$
\|u - u_h\|_E = \min_{v_h \in \mathcal{V}_h} \|u - v_h\|_E.
$$

### 3. Optimal $H^1$ and $L^2$ asymptotic convergence rates

Combining Céa's lemma with standard polynomial interpolation theory for degree-$p$ Lagrange elements on a uniform mesh of size $h$ (assuming sufficient solution regularity $u \in H^{p+1}(\Omega)$) establishes the energy/$H^1$ convergence rate, while the **Aubin–Nitsche duality trick** recovers one additional power of $h$ in the $L^2$ field norm:

$$
\|u - u_h\|_{H^1(\Omega)} \le C_1\,h^p\,|u|_{H^{p+1}(\Omega)}, \qquad \|u - u_h\|_{L^2(\Omega)} \le C_2\,h^{p+1}\,|u|_{H^{p+1}(\Omega)}.
$$

Consequently, linear $P_1$ ($p = 1$) elements converge at $O(h)$ in strain/flux ($H^1$) and $O(h^2)$ in displacement/temperature ($L^2$), whereas quadratic $P_2$ ($p = 2$) elements converge at $O(h^2)$ in strain/flux and $O(h^3)$ in displacement/temperature! Whenever a re-entrant geometric corner or point load degrades solution smoothness below $H^{p+1}$, both rates drop below these smooth theoretical ceilings—a critical diagnostic checked in Modules 12 and 13.

## Fully worked example

Apply weak-form integration, Galerkin projection, Pythagorean energy error calculation, and asymptotic scaling across four representative 1D mechanics and conduction problems.

1. **Exact elastic strain energy of a uniformly loaded fixed–free bar:**
   Consider a uniform bar of length $L = 2.00\ \mathrm{m}$ and axial rigidity $EA = 4.00 \times 10^6\ \mathrm{N}$ clamped at $x = 0$ ($u(0) = 0$) and traction-free at $x = L$ ($EAu'(L) = 0$), loaded by uniform distributed axial force $q_0 = 6000\ \mathrm{N/m}$. Integrating $-EAu'' = q_0$ twice with the boundary conditions gives $EAu'(x) = q_0(L - x)$ and $u(x) = \frac{q_0}{EA}(Lx - \frac{1}{2}x^2)$. Evaluating the exact strain energy $U = \frac{1}{2}\int_0^L EA(u')^2\,dx$:

$$
U = \frac{1}{2}\int_0^L \frac{q_0^2}{EA}(L - x)^2\,dx = \frac{q_0^2\,L^3}{6\,EA} = \frac{(6000)^2\,(2.00)^3}{6\,(4.00 \times 10^6)} = \frac{2.88 \times 10^8}{2.40 \times 10^7} = 12.00\ \mathrm{J}.
$$

   Notice the cubic length scaling $U \propto L^3$: lengthening the same bar to $L = 3.00\ \mathrm{m}$ multiplies stored elastic strain energy by $(3/2)^3 = 3.375\times$ to $U = 40.50\ \mathrm{J}$!

2. **Single-element linear Galerkin solution for linearly varying heat generation:**
   Solve $-k T''(x) = f(x)$ on $x \in [0, 1.00\ \mathrm{m}]$ with thermal conductivity $k = 20.0\ \mathrm{W/(m\cdot K)}$, distributed source $f(x) = 240\,x\ \mathrm{W/m^3}$, essential boundary $T(0) = 0\ \mathrm{K}$, and natural insulated boundary $T'(1) = 0$, using a single-DOF linear trial function $T_h(x) = c_1 x \in \mathcal{V}_h$. Compute $a(x, x)$ and $L(x)$ directly:

$$
a(x, x) = \int_0^{1.00} 20.0\,(1)(1)\,dx = 20.0\ \mathrm{W/K}, \qquad L(x) = \int_0^{1.00} (240\,x)(x)\,dx = 240\,\left[\frac{x^3}{3}\right]_0^1 = 80.0\ \mathrm{W},
$$

   yielding $20.0\,c_1 = 80.0 \implies c_1 = 4.000\ \mathrm{K/m}$ and insulated-tip approximate temperature $T_h(1.00) = 4.000\ \mathrm{K}$. (Compare the exact quadratic-cubic solution $T(x) = 6x - 2x^3$, which gives $T(1.00) = 4.000\ \mathrm{K}$—a remarkable 1D superconvergence property where linear Galerkin nodal values are exact for 1D constant-coefficient Poisson equations!)

3. **Pythagorean energy-norm error of a 1-element linear approximation:**
   Now consider constant heat generation $q_0 = 120\ \mathrm{W/m^3}$ on $L = 1.00\ \mathrm{m}$ with $k = 20.0\ \mathrm{W/(m\cdot K)}$, $T(0) = 0$, and $T'(1) = 0$. The exact solution has $kT'(x) = 120(1 - x)$, so its exact energy norm squared is $a(T, T) = \int_0^1 \frac{120^2}{20}(1 - x)^2\,dx = 720 / 3 = 240.0\ \mathrm{W\cdot K/m^2}$. A single linear element $T_h(x) = c_1 x$ yields $a(x, x) = 20.0$, $L(x) = \int_0^1 120 x\,dx = 60.0 \implies c_1 = 3.000\ \mathrm{K/m}$, and discrete energy $a(T_h, T_h) = 20.0(3.000)^2 = 180.0\ \mathrm{W\cdot K/m^2}$. By Galerkin orthogonality:

$$
\|e\|_E^2 = a(T, T) - a(T_h, T_h) = 240.0 - 180.0 = 60.0, \qquad \frac{\|e\|_E}{\|T\|_E} = \sqrt{\frac{60.0}{240.0}} = \sqrt{0.2500} = 50.00\%.
$$

   Even though the nodal temperature $T_h(1) = 3.000\ \mathrm{K}$ matches the exact tip temperature $T(1) = \frac{120(1)^2}{2(20)} = 3.000\ \mathrm{K}$ identically, the interior temperature gradient error still carries $50.0\%$ relative energy error!

4. **Asymptotic $L^2$ and $H^1$ refinement scaling:**
   For linear $P_1$ elements ($p = 1$), $e_{L^2} \propto h^2$: if $e_{L^2} = 6.40\ \mathrm{mm}$ at $h_0 = 40.0\ \mathrm{mm}$, reducing $h$ by $4\times$ to $10.0\ \mathrm{mm}$ cuts $L^2$ error by $4^2 = 16\times$ to $6.40 / 16 = 0.400\ \mathrm{mm}$. For quadratic $P_2$ elements ($p = 2$), $e_{H^1} \propto h^2$: halving $h$ ($r_g = 2$) reduces an $H^1$ strain error of $0.840\%$ by $2^2 = 4\times$ to $0.210\%$, while the corresponding $L^2$ displacement error drops by $2^3 = 8\times$!

## Regimes, assumptions, and non-operational scope boundaries

Céa's energy-norm optimality requires a symmetric, coercive bilinear form ($a(v, v) \ge \alpha\|v\|_{H^1}^2$), which holds for self-adjoint elliptic problems like linear elasticity and steady heat conduction, but breaks down for strongly convection-dominated advection–diffusion (Module 7, where standard Bubnov–Galerkin develops spurious node-to-node oscillations and requires Petrov–Galerkin SUPG stabilization or upwind FVM) and indefinite saddle-point systems like incompressible Navier–Stokes (Module 9, governed by the discrete Ladyzhenskaya–Babuška–Brezzi inf–sup condition). Likewise, optimal $O(h^p)$ rates require smooth solutions without unmeshed crack tips or re-entrant corners. All derivations and examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or safety-critical certification, no FAA/EASA aerospace approval, no university academic credit, and no HR credentialing**.
