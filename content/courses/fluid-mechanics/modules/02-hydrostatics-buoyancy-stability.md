# Hydrostatics, Manometry, Submerged-Surface Forces, and Metacentric Stability

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no marine classification, dam-safety licensing, or structural certification claims.

## 1. Hydrostatic Equilibrium and Manometry

In a fluid at rest (or undergoing rigid-body translation without relative shear), viscous stresses vanish identically and Newton's second law reduces to the static pressure gradient balance:
$$\nabla p = \rho \mathbf{g}.$$
Taking the $z$-axis vertically upward ($\mathbf{g} = -g\hat{\mathbf{k}}$), pressure depends solely on elevation: $dp/dz = -\rho g$. For an incompressible liquid of constant density $\rho$, integrating downward by depth $h = z_0 - z$ gives the hydrostatic distribution $p = p_0 + \rho g h$, independent of container shape (the hydrostatic paradox). For a compressible ideal gas ($p = \rho R T$) in an isothermal atmosphere at temperature $T_0$, separating variables yields exponential decay $p(z) = p_0 \exp(-g z / (R T_0))$.

Manometers exploit connected fluid columns at equal elevation within a continuous static phase. Walking along a U-tube or differential manometer from station $1$ to station $2$ and adding $+\rho_i g \Delta h_i$ for downward steps and $-\rho_i g \Delta h_i$ for upward steps directly relates unknown pressure differences to measured meniscus deflections $\Delta h$. When measuring small pressure drops, inclining the gauge leg at angle $\theta$ to the horizontal amplifies meniscus travel $L = \Delta h / \sin\theta$ for higher reading resolution.

## 2. Hydrostatic Force and Center of Pressure on Submerged Surfaces

Consider a flat planar gate of area $A$ inclined at angle $\theta$ beneath a free liquid surface where atmospheric pressure $p_{\text{atm}}$ acts on both the free surface and the dry back side of the gate. Measuring slant coordinate $y$ down along the plane of the gate from the free-surface intersection ($h = y\sin\theta$), the local gauge pressure is $p_g(y) = \rho g y \sin\theta$. Integrating over the gate yields the resultant hydrostatic force:
$$F_R = \int_A \rho g y \sin\theta\, dA = \rho g (y_c \sin\theta) A = p_c A,$$
where $y_c$ is the slant distance to the area centroid and $p_c = \rho g h_c$ is the gauge pressure at the centroid depth $h_c$.

Because pressure increases linearly with depth, the resultant force acts below the centroid at the center of pressure $(x_{cp}, y_{cp})$. Taking moments about the free-surface intersection line gives:
$$y_{cp} = \frac{\int_A y^2\, dA}{y_c A} = y_c + \frac{I_{xx,c}}{y_c A},$$
where $I_{xx,c}$ is the centroidal second moment of area about the horizontal axis parallel to the surface ($I_{xx,c} = b L^3 / 12$ for a rectangle of width $b$ and slant height $L$). Notice that $y_{cp} - y_c = I_{xx,c} / (y_c A) > 0$ always, and shrinks asymptotically toward zero as submergence depth $y_c \to \infty$. For curved surfaces, the horizontal force component equals the hydrostatic force on the vertical projection, while the vertical component equals the weight of the real or imaginary liquid column above the curved surface.

## 3. Buoyancy and Metacentric Rotational Stability

Integrating vertical hydrostatic pressure over a submerged or floating body of displaced volume $\forall_{\text{disp}}$ recovers Archimedes' principle: the buoyant force $F_B = \rho_f g \forall_{\text{disp}}$ acts vertically upward through the center of buoyancy $B$, which is the centroid of the displaced fluid volume.

For a floating vessel of weight $W = F_B$, a small roll heel angle $\delta\phi$ shifts the submerged wedge geometry and moves $B$ laterally to $B'$. The line of action of $F_B$ intersects the body's symmetry centerline at the metacenter $M$. The distance from $B$ to $M$ is the metacentric radius:
$$BM = \frac{I_0}{\forall_{\text{disp}}},$$
where $I_0$ is the second moment of area of the waterplane cross section about the roll axis ($I_0 = L_{\text{hull}} B_{\text{beam}}^3 / 12$ for a rectangular barge). Measuring heights above the keel $K$, the metacentric height is:
$$GM = KB + BM - KG.$$
If $GM > 0$ ($M$ lies above the center of gravity $G$), the shifted buoyant force creates a restoring couple $W \cdot GM \sin(\delta\phi)$ returning the vessel upright; if $GM < 0$, the vessel is rotationally unstable and capsizes under infinitesimal roll.

## 4. Worked Example: Vertical Rectangular Gate

Consider a vertical ($\theta = 90^\circ$) rectangular sluice gate of width $b = 2.00\text{ m}$ and height $L = 3.00\text{ m}$ holding water ($\rho = 1000\text{ kg/m}^3$) with its top edge submerged $1.00\text{ m}$ below the free surface:
1. **Centroid depth and area:** $A = 2.00 \times 3.00 = 6.00\text{ m}^2$, and $y_c = h_c = 1.00 + 3.00 / 2 = 2.50\text{ m}$.
2. **Resultant force:**
   $$F_R = 1000 \times 9.81 \times 2.50 \times 6.00 = 147{,}150\text{ N} = 147.15\text{ kN}.$$
3. **Center of pressure offset:** $I_{xx,c} = \frac{b L^3}{12} = \frac{2.00 \times 3.00^3}{12} = 4.50\text{ m}^4$, so
   $$y_{cp} - y_c = \frac{4.50}{2.50 \times 6.00} = 0.300\text{ m}, \qquad y_{cp} = 2.800\text{ m}.$$

## 5. Model Assumptions and Scope Boundaries

Hydrostatic integration assumes zero fluid shear stress, uniform gravitational acceleration, and constant liquid density. Small-angle metacentric height $GM$ applies strictly to infinitesimal roll perturbations with fixed waterplane geometry and does not capture large-angle righting-arm ($GZ$) curves, free-surface sloshing in partially filled internal tanks, or structural dam/hull code certification.
