# Hydrogel networks: stiffness, crosslink density and mesh size

A hydrogel is a polymer network swollen with water, and three of its properties are linked by the same few numbers: how stiff it is, how tightly it is crosslinked, and how large the gaps in the network are. The links matter for design. Cells feel stiffness, cargo molecules feel the gaps, and degradation changes both at once. This lesson uses the theory of an ideal rubbery network to turn a measured modulus into a crosslink density, a molar mass between crosslinks and a mesh size, compares the mesh with the size of a cargo, and states where the ideal picture fails. All values are synthetic and illustrative; the formulas are textbook-level estimates, not predictions for a real gel.

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate a gel's shear modulus to the density of elastically active chains and the molar mass between crosslinks using ideal rubber elasticity.
2. Estimate the mesh size from the modulus and how it changes when crosslinks are lost.
3. Compare the size of a cargo with the mesh size to judge diffusion hindrance, and evaluate the limits of the ideal-network picture.

## Modulus and the density of chains: affine versus phantom rubber elasticity

In rubber-elasticity theory, stretching a Gaussian polymer chain reduces its conformational entropy ($S(r) = S_0 - \frac{3k_B r^2}{2 N b^2}$). Summing over $\nu_{\text{eff}}$ moles of elastically active chains per unit volume under incompressible uniaxial stretch ($\lambda_x = \lambda$, $\lambda_y = \lambda_z = \lambda^{-1/2}$) yields the elastic free-energy density $\Delta F_{\text{el}} = \frac{1}{2}\nu_{\text{eff}} R T (\lambda^2 + 2\lambda^{-1} - 3)$ and true stress $\sigma = \lambda\,\partial(\Delta F_{\text{el}})/\partial\lambda = \nu_{\text{eff}} R T (\lambda^2 - \lambda^{-1})$. For small strains ($\lambda = 1 + \varepsilon$), this defines the **affine network** shear modulus (where crosslink junctions move rigidly with macroscopic strain):

$$G_{\text{aff}} = \nu_{\text{eff}} R T, \qquad E \approx 3 G$$

where $\nu_{\text{eff}}$ is the molar concentration of elastically active chains ($\text{mol/m}^3$), $R = 8.314\text{ J/(mol}\cdot\text{K)}$ and $T$ is the temperature in kelvin.

In a real swollen gel, crosslink junctions of functionality $f$ (number of chains meeting at each junction, e.g., $f = 4$ for tetrafunctional crosslinks) are not pinned rigidly; they fluctuate thermally around their mean positions. In the **phantom network model**, those fluctuations relax part of the stored elastic energy by the factor $(1 - 2/f)$:

$$G_{\text{phantom}} = \left(1 - \frac{2}{f}\right) \nu_{\text{eff}} R T$$

For $f = 4$, $G_{\text{phantom}} = \frac{1}{2}\nu_{\text{eff}} R T$—meaning that inferring $\nu_{\text{eff}}$ from a measured shear modulus using the affine formula underestimates chain density by a factor of $2$ (and overestimates $\bar{M}_c$ by a factor of $2$) relative to a tetrafunctional phantom network.

**Synthetic values (affine baseline):** $G = 12\text{ kPa}$ at $T = 310\text{ K}$ ($37\text{ }^\circ\text{C}$). Then $\nu = 12000 / (8.314 \times 310) =$ **4.66 mol/m³** and $E =$ **36 kPa**. If the polymer concentration is $c = 100\text{ kg/m}^3$ ($10\%\text{ w/v}$), the molar mass of polymer per elastically active chain is $\bar{M}_c = c/\nu = 100 / 4.66 =$ **21.5 kg/mol** ($21.5\text{ kDa}$). A gel made from longer chains between crosslinks is softer. The polymer concentration follows from the swelling: a gel that swells to $Q_v = 10$ times its dry volume has a polymer volume fraction $\phi_p = 1/Q_v = 0.1$, which for a polymer density of $1000\text{ kg/m}^3$ gives $c = \phi_p \rho = 100\text{ kg/m}^3$.

Real networks contain loops, dangling ends and entanglements, so not every nominal crosslink is elastically active and the effective $\nu_{\text{eff}}$ is smaller than the amount of crosslinker added. The ideal formula is a way of reading a measured modulus, not of predicting it from the recipe.

## Flory–Rehner equilibrium swelling and hydrogel mesh-size scaling

At equilibrium in excess solvent, the osmotic driving force of polymer–water mixing (governed by the Flory–Huggins interaction parameter $\chi$ and solvent molar volume $V_1$) balances the entropic elastic retraction of stretched network chains ($\Delta\mu_{\text{mix}} + \Delta\mu_{\text{el}} = 0$). For a neutral network crosslinked in the dry state with primary chain molar mass $\bar{M}_n$ and polymer specific volume $\bar{v}$, the **Flory–Rehner equation** relates equilibrium polymer volume fraction $\phi_p = 1/Q_v$ to $\bar{M}_c$:

$$\frac{1}{\bar{M}_c} = \frac{2}{\bar{M}_n} - \frac{(\bar{v}/V_1)\left[\ln(1 - \phi_p) + \phi_p + \chi \phi_p^2\right]}{\phi_p^{1/3} - \phi_p/2}$$

From the unperturbed root-mean-square end-to-end distance $(\bar{r}_0^2)^{1/2} = \ell (2 C_n \bar{M}_c / M_r)^{1/2}$ (with bond length $\ell$, Flory characteristic ratio $C_n$, and repeat-unit molar mass $M_r$) stretched isotropically by the linear swelling factor $Q_v^{1/3} = \phi_p^{-1/3}$, the Canal–Peppas **swollen mesh size** scales as:

$$\xi = Q_v^{1/3}\left(\bar{r}_0^2\right)^{1/2} = Q_v^{1/3}\,\ell\left(\frac{2 C_n \bar{M}_c}{M_r}\right)^{1/2} \propto Q_v^{1/3} \bar{M}_c^{1/2}$$

Equivalently, from blob/thermal-energy scaling where each elastically active chain occupies a volume of roughly $\xi^3$, the spacing between crosslinks can be estimated directly from the measured shear modulus:

$$\xi \approx \left(\frac{k_B T}{G}\right)^{1/3}$$

which is the same as the cube root of the volume per chain, since $G = n k_B T$ with $n$ chains per $\text{m}^3$. With $k_B = 1.381 \times 10^{-23}\text{ J/K}$, $\xi = ((1.381 \times 10^{-23} \times 310) / 12000)^{1/3} =$ **7.1 nm**. Because $\xi$ depends on the cube root, large changes in stiffness give small changes in mesh size: doubling the crosslink density doubles $G$ and shrinks $\xi$ only by $2^{-1/3} =$ 0.79, to 5.6 nm, and a gel ten times stiffer has a mesh only 2.15 times smaller. This is why stiffness and mesh size cannot be tuned independently by changing the crosslinker alone, and why a stiffer gel releases a cargo more slowly while also resisting cell spreading.

## Cargo size against mesh size

A cargo's size is expressed by its hydrodynamic radius $r_h$. In water at $310\text{ K}$ and viscosity $\eta = 0.69\text{ mPa}\cdot\text{s}$, the **Stokes–Einstein relation** gives:

$$D_0 = \frac{k_B T}{6\pi \eta r_h}$$

For $r_h = 3.5\text{ nm}$, **D₀ = 94 μm²/s**, so free diffusion over $1\text{ mm}$ would take about $L^2/D_0 =$ 2.95 h (compare the release estimates in the lesson on hydrogel degradation). Inside the gel the cargo moves more slowly, and the ratio $r_h/\xi$ is the first thing to look at: $3.5\text{ nm}$ against $7.1\text{ nm}$ gives 0.49, whereas a larger cargo with $r_h = 6\text{ nm}$ gives 0.85, close to the point at which it is trapped and moves only when the network fluctuates or breaks down. Several models (obstruction, hydrodynamic and free-volume) turn this ratio into a diffusion coefficient, each with fitted parameters; none is derived here.

## What degradation does to the network

When crosslinks are cleaved, $\nu$ falls. If $40\%$ of the elastically active chains are lost, $G$ falls to $0.6 \times 12 = 7.2\text{ kPa}$ and the mesh grows to $\xi = 7.1 \times (1/0.6)^{1/3} =$ **8.4 nm**. The larger cargo's ratio falls from 0.85 to 0.71, so it is released more readily as the gel weakens, even though most of the mass is still present. The ideal formula changes linearly with the loss of chains; real gels lose stiffness faster near the point where the network stops being connected, so the formula understates the loss of stiffness late in degradation.

### Quantitative hydrogel network trade-off table

All synthetic gels below are evaluated at $T = 310\text{ K}$ against a model protein cargo of hydrodynamic radius $r_h = 3.5\text{ nm}$:

| Synthetic network state | Model | $G$ (kPa) | $c$ ($\text{kg/m}^3$) | $\nu_{\text{eff}}$ ($\text{mol/m}^3$) | $\bar{M}_c$ (kg/mol) | $\xi \approx (k_B T/G)^{1/3}$ (nm) | $r_h/\xi$ | Transport vs. mechanics trade-off |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Soft loose gel | Affine | $3.0$ | $50$ | $1.16$ | $43.0$ | $11.3$ | $0.31$ | Rapid cargo diffusion, weak mechanical load support |
| Baseline gel | Affine | $12.0$ | $100$ | $4.66$ | $21.5$ | $7.09$ | $0.49$ | Moderate hindrance; balanced baseline |
| Partially cleaved ($40\%$ loss) | Affine | $7.2$ | $100$ | $2.79$ | $35.8$ | $8.41$ | $0.42$ | Mesh opens $19\%$ while stiffness drops $40\%$ before bulk mass loss |
| Stiff tight gel | Affine | $30.0$ | $150$ | $11.64$ | $12.9$ | $5.23$ | $0.67$ | Strong steric hindrance; restricts cell spreading unless proteolytically degradable |
| Tetrafunctional gel ($f = 4$) | Phantom | $22.0$ | $120$ | $17.07$ | $7.03$ | $5.79$ | $0.60$ | Junction fluctuation halves modulus per chain, doubling inferred $\nu_{\text{eff}}$ vs. affine |

## Common mistakes

- Using the Young's modulus where the shear modulus is needed, or the reverse.
- Entering the temperature in degrees Celsius instead of kelvin.
- Equating the amount of crosslinker added with the density of elastically active chains.
- Treating the mesh size as an exact pore diameter.
- Expecting to change the stiffness of a gel without changing its mesh.
- Applying ideal-network formulas to gels with strong entanglement, charge or heterogeneity without checking.

## Worked example

**Problem.** A synthetic gel has G = 30 kPa at 310 K and a polymer concentration of 150 kg/m³. Find ν, Mc, the mesh size and E, and compare it with a cargo of r_h = 3.5 nm.

**Step 1: chains.** ν = 30000 / (8.314 × 310) = 11.64 mol/m³.

**Step 2: molar mass.** Mc = 150 / 11.64 = 12.9 kg/mol.

**Step 3: mesh and modulus.** ξ = (k_B T / G)^(1/3) = 5.23 nm and E ≈ 3 G = 90 kPa.

**Step 4: the cargo.** r_h/ξ = 3.5/5.23 = 0.67: this gel is stiffer and has a tighter mesh than the one above, and the same cargo is considerably more hindered.

## Limits of this lesson

All numbers are synthetic. Ideal rubber elasticity assumes Gaussian chains, affine deformation and no entanglements, and the mesh-size formula is a scaling estimate with an unknown prefactor. Real gels are heterogeneous, may be charged, and show viscoelastic relaxation that a single modulus ignores. Nothing here is a prediction for a real hydrogel or evidence about any cell.
