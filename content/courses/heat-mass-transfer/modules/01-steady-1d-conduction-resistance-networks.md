# Steady One-Dimensional Conduction and Thermal Resistance Networks

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational pressure-vessel certification or clinical thermal-therapy claims.

## 1. Fourier's Law and the Heat Diffusion Equation

Conduction transfers thermal energy down temperature gradients through molecular collisions and lattice vibrations without macroscopic fluid motion. Empirically formulated by Jean-Baptiste Joseph Fourier, the heat flux vector $\mathbf{q}''$ ($\text{W/m}^2$) is proportional to the negative temperature gradient:

$$\mathbf{q}'' = -k\,\nabla T,$$

where $k$ ($\text{W}/(\text{m}\cdot\text{K})$) is the material thermal conductivity and the minus sign guarantees energy flows from higher to lower temperature in accordance with the Second Law of Thermodynamics. Applying an energy balance to a stationary differential control volume with volumetric heat generation $\dot{q}$ ($\text{W/m}^3$) and constant $k$ yields the heat diffusion equation:

$$\nabla^2 T + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}, \qquad \alpha = \frac{k}{\rho c_p},$$

in which $\alpha$ ($\text{m}^2/\text{s}$) is thermal diffusivity, measuring how rapidly thermal energy propagates relative to sensible storage capacity $\rho c_p$.

## 2. Planar, Cylindrical, and Spherical Thermal Resistances

At steady state ($\partial T / \partial t = 0$) with zero internal generation ($\dot{q} = 0$), the total heat rate $q$ ($\text{W}$) crossing any orthogonal surface is spatially invariant, permitting an exact analogy between temperature difference $\Delta T$ and electrical voltage, heat rate $q$ and electrical current, and thermal resistance $R_{\text{th}}$ and electrical resistance:

1. **Plane wall** of thickness $L$, cross-sectional area $A$, and uniform conductivity $k$: integrating $q = -kA\,dT/dx$ gives $R_{\text{wall}} = L/(kA)$ [$\text{K/W}$].
2. **Hollow cylindrical shell** of inner radius $r_1$, outer radius $r_2$, and length $L$: because area $2\pi r L$ grows with radius, integrating $q = -k(2\pi r L)\,dT/dr$ yields a logarithmic temperature profile and
   $$R_{\text{cyl}} = \frac{\ln(r_2 / r_1)}{2\pi k L}.$$
3. **Hollow spherical shell** of inner radius $r_1$ and outer radius $r_2$: area $4\pi r^2$ produces a hyperbolic $1/r$ temperature profile and
   $$R_{\text{sph}} = \frac{1}{4\pi k}\left(\frac{1}{r_1} - \frac{1}{r_2}\right).$$

Convective boundaries add series resistances $R_{\text{conv}} = 1/(hA)$, while imperfect solid-to-solid interfaces add contact resistance $R''_{t,c}/A$. Series resistances sum directly ($R_{\text{tot}} = \sum R_i$), whereas parallel pathways across segmented composite walls combine reciprocally ($R_{\text{tot}}^{-1} = \sum R_j^{-1}$) under isothermal-plane or adiabatic-partition approximations.

## 3. Critical Radius of Insulation

Adding insulation around a small-diameter pipe or wire reduces conductive heat loss only if conductive resistance rises faster than exterior convective resistance falls. For an insulated cylinder of outer radius $r_o$ exposed to exterior convection coefficient $h_o$, total outer resistance per unit length is $R'_\text{tot}(r_o) = \frac{\ln(r_o/r_i)}{2\pi k_{\text{ins}}} + \frac{1}{2\pi r_o h_o}$. Differentiating with respect to $r_o$ shows that total resistance reaches a **minimum**—and heat loss reaches a **maximum**—at the critical radius:

$$r_{cr,\text{cyl}} = \frac{k_{\text{ins}}}{h_o}, \qquad r_{cr,\text{sph}} = \frac{2 k_{\text{ins}}}{h_o}.$$

When the bare pipe radius $r_i < r_{cr}$, adding thin insulation initially *increases* heat transfer until $r_o$ surpasses $r_{cr}$ sufficiently to restore $R'_\text{tot}(r_o) > R'_\text{tot}(r_i)$.

## 4. Worked Example: Composite Furnace Wall and Cylindrical Pipe

Consider a synthetic planar wall ($A = 2.00\text{ m}^2$) separating hot gas at $T_{\infty,1} = 900.0\text{ K}$ ($h_1 = 40.0\text{ W}/(\text{m}^2\cdot\text{K})$) from ambient air at $T_{\infty,2} = 300.0\text{ K}$ ($h_2 = 10.0\text{ W}/(\text{m}^2\cdot\text{K})$). The wall consists of a $0.050\text{ m}$ refractory layer ($k_A = 1.25\text{ W}/(\text{m}\cdot\text{K})$) and a $0.100\text{ m}$ insulation layer ($k_B = 0.250\text{ W}/(\text{m}\cdot\text{K})$) with interface contact resistance $R''_{t,c} = 0.0050\text{ m}^2\cdot\text{K/W}$:

1. **Resistances:** $R_{\text{conv},1} = \frac{1}{40.0(2.00)} = 0.0125\text{ K/W}$, $R_A = \frac{0.050}{1.25(2.00)} = 0.0200\text{ K/W}$, $R_c = \frac{0.0050}{2.00} = 0.0025\text{ K/W}$, $R_B = \frac{0.100}{0.250(2.00)} = 0.2000\text{ K/W}$, and $R_{\text{conv},2} = \frac{1}{10.0(2.00)} = 0.0500\text{ K/W}$.
2. **Total resistance and heat rate:** $R_{\text{tot}} = 0.2850\text{ K/W}$, giving $q = \frac{900.0 - 300.0}{0.2850} = 2105.3\text{ W}$.
3. **Critical radius check on a $r_i = 0.010\text{ m}$ tube** insulated with $k_{\text{ins}} = 0.160\text{ W}/(\text{m}\cdot\text{K})$ in $h_o = 8.00\text{ W}/(\text{m}^2\cdot\text{K})$: $r_{cr,\text{cyl}} = 0.160 / 8.00 = 0.020\text{ m} > r_i$, so adding $5\text{ mm}$ of insulation ($r_o = 0.015\text{ m}$) increases heat loss relative to the bare tube.

## 5. Model Assumptions and Scope Boundaries

The resistance network assumes strictly 1D steady conduction, uniform isotropic $k(T) = k_0$, negligible radiation exchange across boundaries, and zero axial spreading. All geometries and parameters are synthetic teaching models without operational thermal-barrier certification or clinical hyperthermia claims.
