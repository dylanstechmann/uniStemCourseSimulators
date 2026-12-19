# Two-Dimensional Conduction, Shape Factors, and Finite-Difference Methods

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no commercial CFD software validation or structural safety certification claims.

## 1. Two-Dimensional Conduction and Conduction Shape Factors

Many engineering geometries—buried pipes, corners of rectangular ducts, and eccentric cylinders—exhibit multidimensional temperature gradients governed by Laplace's equation $\partial^2 T/\partial x^2 + \partial^2 T/\partial y^2 = 0$ at steady state with $\dot{q} = 0$. When heat flows exclusively between two isothermal surfaces at $T_1$ and $T_2$, the linearity of Laplace's equation allows total steady heat rate to be expressed through a purely geometric conduction shape factor $S$ (units of length, $\text{m}$):

$$q = S\,k\,(T_1 - T_2), \qquad R_{\text{th},2D} = \frac{1}{S k}.$$

For example, an isothermal cylinder of diameter $D$ and length $L$ buried horizontally at depth $z > 1.5D$ beneath a flat isothermal ground surface has $S = \frac{2\pi L}{\ln(4z/D)}$, while an edge between two perpendicular walls of thickness $L_w$ and length $L_e$ contributes $S_{\text{edge}} = 0.54 L_e$.

## 2. Steady Finite-Difference Discretization (Control-Volume Energy Balance)

When boundary shapes or mixed convective conditions preclude analytical separation of variables, we discretize the domain into a uniform square grid ($\Delta x = \Delta y$) with nodal temperatures $T_{m,n}$. Applying conservation of energy directly to a control volume centered at $(m, n)$ guarantees physical consistency even at boundaries and corners:
- **Interior node** with volumetric generation $\dot{q}$:
  $$T_{m+1,n} + T_{m-1,n} + T_{m,n+1} + T_{m,n-1} - 4 T_{m,n} + \frac{\dot{q}\,\Delta x^2}{k} = 0.$$
- **Flat convective boundary node** (convecting on the right face to $T_\infty$ with mesh Biot number $Bi_{\Delta x} = h\Delta x/k$ and half-cell volume):
  $$2 T_{m-1,n} + T_{m,n+1} + T_{m,n-1} + 2 Bi_{\Delta x} T_\infty - 2(2 + Bi_{\Delta x}) T_{m,n} = 0.$$
- **Insulated (adiabatic) boundary node:** obtained by setting $Bi_{\Delta x} = 0$ (mirror symmetry across the boundary).
- **Exterior convective corner node** (convecting on two perpendicular quarter-cell faces):
  $$T_{m-1,n} + T_{m,n-1} + 2 Bi_{\Delta x} T_\infty - 2(1 + Bi_{\Delta x}) T_{m,n} = 0.$$

## 3. Explicit and Implicit Transient Finite-Difference Formulations

Discretizing $\partial T/\partial t$ with time step $\Delta t$ defines the mesh Fourier number $Fo_{\Delta x} = \alpha \Delta t / \Delta x^2$. In the **explicit Forward-Time Central-Space (FTCS)** scheme, future nodal temperature $T_{m,n}^{p+1}$ depends solely on current neighbors at time level $p$:

$$T_{m,n}^{p+1} = Fo_{\Delta x}\left(T_{m+1,n}^p + T_{m-1,n}^p + T_{m,n+1}^p + T_{m,n-1}^p\right) + (1 - 4 Fo_{\Delta x}) T_{m,n}^p.$$

Thermodynamic positivity requires every coefficient multiplying $T^p$ to be non-negative; otherwise unphysical checkerboard oscillations grow exponentially. Thus:
- **1D interior explicit stability:** $Fo_{\Delta x} \le \frac{1}{2}$.
- **2D interior explicit stability:** $Fo_{\Delta x} \le \frac{1}{4}$.
- **2D flat convective boundary explicit stability:** $Fo_{\Delta x}(2 + Bi_{\Delta x}) \le \frac{1}{2}$, which is stricter than $1/4$ whenever $Bi_{\Delta x} > 0$.
- **2D exterior convective corner explicit stability:** $Fo_{\Delta x}(1 + Bi_{\Delta x}) \le \frac{1}{4}$.

By contrast, the **implicit Backward-Time Central-Space (BTCS)** scheme evaluates spatial differences at time level $p+1$, yielding unconditional numerical stability for any $Fo_{\Delta x} > 0$ at the cost of solving a sparse linear system each step.

## 4. Worked Example: 2D Nodal Update and Explicit Stability Limit

Consider a steady 2D square grid ($\Delta x = \Delta y = 0.025\text{ m}$, $k = 15.0\text{ W}/(\text{m}\cdot\text{K})$, $\dot{q} = 0$) where an interior node has neighbors $T_{m+1,n} = 420.0\text{ K}$, $T_{m-1,n} = 340.0\text{ K}$, $T_{m,n+1} = 380.0\text{ K}$, and $T_{m,n-1} = 300.0\text{ K}$:
- Steady interior temperature: $T_{m,n} = \frac{420.0 + 340.0 + 380.0 + 300.0}{4} = 360.0\text{ K}$.

Now suppose an exterior flat surface node has $h = 120.0\text{ W}/(\text{m}^2\cdot\text{K})$, $\Delta x = 0.025\text{ m}$, $k = 15.0\text{ W}/(\text{m}\cdot\text{K})$, and $\alpha = 5.00 \times 10^{-6}\text{ m}^2/\text{s}$:
- Mesh Biot number: $Bi_{\Delta x} = \frac{120.0 \times 0.025}{15.0} = 0.200$.
- Maximum stable explicit $Fo_{\Delta x}$ at the flat convective surface: $Fo_{\max} = \frac{1}{2(2 + 0.200)} = 0.2273 < 0.250$.
- Maximum stable time step: $\Delta t_{\max} = \frac{0.2273 \times 0.025^2}{5.00 \times 10^{-6}} = 28.41\text{ s}$.

## 5. Model Assumptions and Scope Boundaries

Uniform square meshes assume isotropic constant properties and piece-wise constant boundary $h$. Explicit stability bounds prevent oscillatory blow-up but do not eliminate spatial truncation error $\mathcal{O}(\Delta x^2)$ or temporal truncation error $\mathcal{O}(\Delta t)$. Synthetic pedagogical models only.
