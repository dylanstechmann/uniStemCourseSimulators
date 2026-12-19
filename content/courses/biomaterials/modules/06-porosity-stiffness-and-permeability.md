# Porous scaffolds: porosity, stiffness and permeability, and why they pull against each other

Most tissue-engineering scaffolds are porous so that cells can migrate in, nutrients can reach them and new matrix has room to form. Porosity, however, is not free: every percent of void removes load-bearing material and changes how fluid moves through the structure. This lesson quantifies the three properties with standard first-order models: relative density, the Gibson–Ashby scaling of stiffness for open-cell foams and Darcy's law for flow, and uses them to reason about the trade-offs a designer faces.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute porosity from relative density and estimate the modulus of an open-cell scaffold with the Gibson–Ashby scaling.
2. Apply Darcy's law to compute flow through a scaffold and identify how permeability, pressure drop and thickness enter.
3. Analyze the trade-off between porosity, stiffness and transport and evaluate claims that a scaffold's stiffness "matches" a tissue.

## Relative density and porosity

The relative density of a porous solid is $\rho^*/\rho_s$, the scaffold's apparent density divided by the density of the solid it is made from. Porosity is:

$$\phi = 1 - \frac{\rho^*}{\rho_s}$$

A scaffold at relative density $0.1$ has porosity $0.90$: $90\%$ of its volume is void. Porosity alone does not describe a scaffold: pore size, whether pores are interconnected and how tortuous the paths are all matter for cells and fluid, and two scaffolds with the same porosity can differ greatly in each.

## Stiffness falls faster than density: Gibson–Ashby bending-strut derivation

To see why open-cell foam stiffness drops quadratically with solid fraction, model an idealized cubic open cell of cell edge $\ell$ built from struts of square cross-section $t \times t$ ($t \ll \ell$). The solid volume fraction scales as $\rho^*/\rho_s = 1 - \phi \propto (t/\ell)^2$. Under macroscopic compressive stress $\sigma$, each cell wall carries a bending force $F \propto \sigma \ell^2$. From Euler–Bernoulli beam theory for a strut of second moment of area $I = t^4/12$, the midpoint deflection scales as $\delta \propto F \ell^3 / (E_s I) \propto \sigma \ell^5 / (E_s t^4)$. Dividing by $\ell$ gives the macroscopic strain $\varepsilon = \delta/\ell \propto (\sigma / E_s)(\ell/t)^4$, so the effective elastic modulus is:

$$\frac{E^*}{E_s} = C \left(\frac{\rho^*}{\rho_s}\right)^2 = C (1 - \phi)^2$$

where $E_s$ is the modulus of the solid material and $C \approx 1$ for standard open-cell foams. With a synthetic solid modulus $E_s = 1000\text{ MPa}$ and $C = 1$, the scaffold at relative density $0.1$ has $E^* \approx 1000 \times 0.1^2 = 10\text{ MPa}$. Doubling the relative density to $0.2$ quadruples the modulus to $40\text{ MPa}$ while lowering porosity only from $0.90$ to $0.80$. The quadratic dependence is why small changes in porosity at high porosity have large mechanical effects. Closed-cell foams, struts that stretch rather than bend, and lattice designs follow different exponents; the square law is a first estimate for random open-cell structures.

## Flow through a scaffold: Darcy's law and the Kozeny–Carman derivation

Slow laminar flow through a porous medium obeys **Darcy's law**:

$$Q = \frac{k A \Delta P}{\mu L}$$

with $Q$ the volumetric flow, $k$ the hydraulic permeability (units of $\text{m}^2$), $A$ the cross-sectional area, $\Delta P$ the pressure drop across thickness $L$ and $\mu$ the fluid viscosity. **Synthetic values:** $k = 10^{-10}\text{ m}^2$, $A = 1\text{ cm}^2$, $\Delta P = 10\text{ Pa}$, $\mu = 10^{-3}\text{ Pa}\cdot\text{s}$ (close to water at room temperature), $L = 5\text{ mm}$. Then $Q = 2.0 \times 10^{-8}\text{ m}^3/\text{s} = 1.20\text{ mL/min}$, and the superficial velocity $Q/A$ is $0.20\text{ mm/s}$.

How does permeability $k$ depend on porosity $\phi$ and characteristic pore/grain scale $d_p$? Model the connected void space as tortuous capillary channels of hydraulic radius $r_h = \text{void volume} / \text{wetted surface area} = \phi / [S_v (1 - \phi)]$, where the solid specific surface area for equivalent spheres of diameter $d_p$ is $S_v = 6/d_p$. Applying laminar Hagen–Poiseuille flow through channels of tortuosity $\tau_t$ (so pore velocity $v_p = \tau_t Q / (\phi A)$ and path length $L_e = \tau_t L$) with empirical Kozeny factor $c_0 \tau_t^2 \approx 5$ yields the **Kozeny–Carman equation**:

$$k = \frac{\phi^3}{c_0 \tau_t^2 S_v^2 (1 - \phi)^2} = \frac{\phi^3 d_p^2}{180 (1 - \phi)^2}$$

Permeability rises steeply with pore size (as $d_p^2$) and with porosity (as $\phi^3/(1-\phi)^2$), so the same changes that stiffen a scaffold (smaller pores, more solid material) also slash its permeability. In perfusion bioreactors the flow also applies shear stress to cells on the pore walls, which can be a deliberate stimulus or an unwanted stress depending on its magnitude.

## Trade-offs, the stiffness–permeability Pareto frontier, and the "matching stiffness" claim

Multiplying the Gibson–Ashby modulus and Kozeny–Carman permeability cancels the $(1 - \phi)^2$ factor identically:

$$E^* \cdot k = \left[C E_s (1 - \phi)^2\right]\left[\frac{\phi^3 d_p^2}{180(1 - \phi)^2}\right] = \frac{C E_s}{180}\,\phi^3 d_p^2$$

This coupling exposes the core **Pareto trade-off**: for a fixed solid polymer ($E_s$) and characteristic scale ($d_p$), decreasing porosity $\phi$ to raise $E^*$ does not merely trade $k$ off inversely—it penalizes $k$ *faster* than $1/E^*$ because $\phi^3$ also decreases. Pushing the Pareto frontier outward requires a stiffer solid ($E_s$), a stretch-dominated lattice architecture rather than a random foam, or larger interconnected pores ($d_p$, bounded above by cell-bridging and surface-area needs).

### Quantitative stiffness–permeability Pareto trade-off table

All entries below evaluate a synthetic open-cell polymer scaffold ($E_s = 1000\text{ MPa}$, $C = 1$, $d_p = 200\text{ }\mu\text{m}$) perfused at $A = 1\text{ cm}^2$, $\Delta P = 10\text{ Pa}$, $\mu = 10^{-3}\text{ Pa}\cdot\text{s}$, $L = 5\text{ mm}$:

| Porosity $\phi$ | Solid fraction $1 - \phi$ | Gibson–Ashby $E^*$ (MPa) | Kozeny–Carman $k$ ($\mu\text{m}^2$) | Darcy flow $Q$ (mL/min) | Pareto product $E^* k$ ($\text{MPa}\cdot\mu\text{m}^2$) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| $0.60$ | $0.40$ | $160.0$ | $300$ | $3.60$ | $4.80 \times 10^4$ |
| $0.70$ | $0.30$ | $90.0$ | $847$ | $10.2$ | $7.62 \times 10^4$ |
| $0.80$ | $0.20$ | $40.0$ | $2844$ | $34.1$ | $1.14 \times 10^5$ |
| $0.85$ | $0.15$ | $22.5$ | $6065$ | $72.8$ | $1.36 \times 10^5$ |
| $0.90$ | $0.10$ | $10.0$ | $16200$ | $194$ | $1.62 \times 10^5$ |
| $0.95$ | $0.05$ | $2.5$ | $76211$ | $915$ | $1.91 \times 10^5$ |

A designer wants high porosity and large interconnected pores for transport and infiltration, and enough stiffness and strength to carry load and resist collapse during culture or implantation. Lowering porosity from $0.90$ to $0.80$ quadruples stiffness from $10.0$ to $40.0\text{ MPa}$ while cutting Kozeny–Carman permeability by $5.7$-fold. Common responses are graded or lattice architectures, stiffer base materials, and reinforcement that adds strength without filling pores.

Papers often report that a scaffold's modulus "matches" a target tissue. Before accepting that, ask: measured how (compression, tension, indentation), at what strain rate, wet or dry, before or after cell culture, and compared with which tissue values from which method? Native tissues are anisotropic, nonlinear and viscoelastic; a single linear modulus from a dry compression test is a weak basis for a match. Cells respond to the stiffness they sense locally, which can differ from the bulk modulus of the scaffold.

## Common mistakes

- Reporting relative density as porosity instead of φ = 1 − ρ*/ρ_s.
- Assuming stiffness falls in proportion to density, when for open-cell foams it falls roughly as the square.
- Assuming that two scaffolds with the same porosity behave alike, when pore size and interconnection also matter.
- Mixing units in Darcy's law, for example cm² for the area with SI values for the other terms.
- Overlooking that smaller pores and more material both stiffen a scaffold and lower its permeability.
- Accepting that a scaffold's stiffness matches a tissue's from a single dry compression modulus.

## Worked example

**Problem.** A synthetic scaffold made from the 1000 MPa polymer must reach a modulus of at least 40 MPa. What is the highest porosity allowed, and what happens to flow if the required change also shrinks pores from 300 to 200 μm?

**Step 1: required relative density.** 40 / 1000 = (ρ*/ρ_s)², so ρ*/ρ_s = √0.04 = 0.20, and the porosity can be at most 80%.

**Step 2: permeability.** If permeability scales with pore size squared, k falls by a factor of (200/300)² = 0.444. At the same pressure drop, flow falls from 1.20 to 0.53 mL/min.

**Step 3: options.** To restore flow the design could raise the pressure drop, which raises wall shear on cells, or thin the scaffold, which costs volume. An architecture that places material along load paths can reach the modulus with larger pores than a random foam, which is one motivation for printed lattices.

## Limits of this lesson

All values are synthetic. The scaling laws and Darcy's law are first-order models; they omit strut defects, degradation, swelling and the changes that occur as cells fill the pores.
