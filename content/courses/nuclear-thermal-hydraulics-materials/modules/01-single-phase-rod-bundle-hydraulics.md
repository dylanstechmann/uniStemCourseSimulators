# Single-Phase Core Hydraulics, Friction Losses, and Rod-Bundle Hydraulic Diameter

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Subchannel Geometry and Hydraulic Diameter in Fuel Rod Lattices

Heat generated inside cylindrical nuclear fuel rods is transferred into axial coolant streams flowing through parallel subchannels bounded by neighboring cladding surfaces. In a square-pitch fuel array of center-to-center rod pitch $P$ and cladding outer diameter $D$, each interior coolant subchannel encloses four quarter-rods. Subtracting one full rod cross-section from a pitch cell gives the axial flow area $A_f$ and wetted perimeter $P_w$:

$$A_f = P^2 - \frac{\pi D^2}{4}, \qquad P_w = \pi D, \qquad D_h = \frac{4 A_f}{P_w} = \frac{4 P^2 - \pi D^2}{\pi D}.$$

Using the hydraulic diameter $D_h$ allows single-phase momentum correlations to be written in terms of channel mass flux $G = \dot{m} / A_f$ ($\text{kg/(m}^2\cdot\text{s)}$) and channel Reynolds number $Re = G D_h / \mu$. However, reducing a non-circular lattice gap to a single scalar $D_h$ smears out azimuthal shear variations between narrow rod-to-rod gaps and wide subchannel centers. When pitch-to-diameter ratios $P/D$ drop below $1.15$, secondary turbulent vortices and peripheral velocity defects shift the bundle friction factor away from circular-pipe curves, motivating geometry multipliers such as Rehme's laminar/turbulent lattice correction.

## 2. Axial Momentum Balance: Friction, Spacer Form Losses, and Elevation Head

For steady incompressible single-phase upward flow along a heated or unheated vertical subchannel of length $L$ with constant density $\rho$, the axial pressure drop decomposes into distributed wall friction, localized spacer-grid form drag, and hydrostatic gravity:

$$\Delta p_{\text{tot}} = \Delta p_{\text{fric}} + \Delta p_{\text{form}} + \Delta p_{\text{grav}} = \left(f\frac{L}{D_h} + \sum_i K_i\right)\frac{G^2}{2\rho} + \rho g L.$$

In smooth turbulent pressurized-water channels ($3\times 10^4 < Re < 10^6$), the McAdams Darcy friction factor $f = 0.184\,Re^{-0.20}$ provides an explicit algebraic closure, while spacer grids, mixing vanes, and inlet orifices contribute discrete loss coefficients $K_i$. Notice the scaling contrast: dynamic losses ($\Delta p_{\text{fric}} + \Delta p_{\text{form}}$) grow nearly quadratically with mass flux ($G^{1.8}$ for smooth turbulent friction and $G^2$ for grid drag), whereas the gravitational head $\rho g L$ is independent of flow velocity and depends only on fluid density and vertical elevation.

## 3. Worked Example: Synthetic Interior Subchannel Pressure Drop

Consider a synthetic square-pitch interior subchannel with $P = 12.6\text{ mm}$ and $D = 9.50\text{ mm}$:

$$A_f = (0.0126)^2 - \frac{\pi (0.00950)^2}{4} = 1.5876 \times 10^{-4} - 7.0882 \times 10^{-5} = 8.7878 \times 10^{-5}\text{ m}^2,$$
$$P_w = \pi (0.00950) = 0.029845\text{ m}, \qquad D_h = \frac{4(8.7878 \times 10^{-5})}{0.029845} = 11.778\text{ mm}.$$

Suppose pressurized liquid coolant at $\rho = 740.0\text{ kg/m}^3$ and dynamic viscosity $\mu = 9.00 \times 10^{-5}\text{ Pa}\cdot\text{s}$ flows upward through $L = 3.60\text{ m}$ at $G = 3200\text{ kg/(m}^2\cdot\text{s)}$ across spacers with $\sum K_i = 5.40$. Then $Re = (3200)(0.011778)/(9.00 \times 10^{-5}) = 4.188 \times 10^5$, giving McAdams friction factor $f = 0.184\,(4.188 \times 10^5)^{-0.20} = 0.01381$. Dynamic pressure is $\frac{G^2}{2\rho} = \frac{3200^2}{2(740.0)} = 6918.9\text{ Pa}$. Summing components:
- Distributed friction: $\Delta p_{\text{fric}} = 0.01381 \times \frac{3.60}{0.011778} \times 6918.9 = 29.21\text{ kPa}$.
- Spacer form drag: $\Delta p_{\text{form}} = 5.40 \times 6918.9 = 37.36\text{ kPa}$.
- Hydrostatic gravity ($g = 9.81\text{ m/s}^2$): $\Delta p_{\text{grav}} = 740.0 \times 9.81 \times 3.60 = 26.13\text{ kPa}$.
- Total channel drop: $\Delta p_{\text{tot}} = 29.21 + 37.36 + 26.13 = 92.70\text{ kPa}$.

## 4. Assumptions and Boundaries

This single-phase formulation assumes constant thermophysical properties, fully developed velocity profiles between spacer grids, zero cross-flow diversion, and zero subcooled void generation. When local wall temperature exceeds saturation superheat or bulk enthalpy reaches boiling, two-phase density reduction and bubble drag alter every pressure-drop term. All geometric dimensions and loss coefficients are synthetic instructional parameters without regulatory or plant licensing relevance.
