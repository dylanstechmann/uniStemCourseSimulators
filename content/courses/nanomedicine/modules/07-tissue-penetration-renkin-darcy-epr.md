# Module 7: Tissue Penetration & ECM Hindrance — Renkin–Pappenheimer Partitioning, Darcy Flow & EPR Heterogeneity

**Scope notice:** All pore radii, Darcy permeabilities, and interstitial pressure gradients in this module are synthetic continuum models. This module does not represent clinical tumor imaging, human dosing protocols, regulatory predictions, or patient prognosis.

## Learning objectives

1. Derive cylindrical-pore steric partitioning $\Phi = (1 - \lambda)^2$ and apply the Renkin–Pappenheimer hindered-diffusivity equation to porous extracellular matrix (ECM) and vascular fenestrations.
2. Derive Darcy–Starling interstitial convective velocity and evaluate the interstitial Péclet number $\text{Pe}_i$ when elevated interstitial fluid pressure (IFP) collapses transmural and intralesional pressure gradients.
3. Diagnose the perivascular binding-site barrier (Damköhler number $\text{Da}_b$) and structural origins of enhanced permeability and retention (EPR) heterogeneity.

## Navigating porous fenestrations and hydrated extracellular matrix

Extravasating out of blood microvessels is only the entry gate into target tissue. Once past endothelial gaps, a nanocarrier of hydrodynamic radius $R_h$ must traverse a crowded extracellular matrix (ECM) composed of cross-linked collagen fibers, proteoglycans, and glycosaminoglycan gels with characteristic effective pore radius $r_p$. Defining the dimensionless **size-to-pore ratio**:

$$\lambda \equiv \frac{R_h}{r_p} \qquad (0 \le \lambda < 1),$$

two distinct physical penalties compound sharply as $\lambda$ increases: (1) geometric steric exclusion from pore walls reduces equilibrium carrier concentration inside the pore relative to free solution, and (2) hydrodynamic shear against stationary pore walls amplifies drag far above unbounded Stokes drag.

## First-Principles Derivation

### Cylindrical-pore steric partitioning ($\Phi$) and Renkin–Pappenheimer hindered diffusivity

Model a porous ECM channel or endothelial fenestration as a smooth cylindrical pore of radius $r_p$ and cross-sectional area $A_{\text{pore}} = \pi r_p^2$. Because a hard spherical carrier of radius $R_h$ cannot penetrate the solid wall, its center of mass is strictly excluded from an annular rim of thickness $R_h$ adjacent to the boundary; the accessible radial region is a concentric inner disk of radius $r_p - R_h$ and area $A_{\text{acc}} = \pi (r_p - R_h)^2$. Assuming uniform spatial probability density of particle centers in the absence of long-range wall potentials, the equilibrium **steric partition coefficient** $\Phi$—defined as the ratio of pore-averaged concentration to bulk solution concentration—is purely geometric:

$$\Phi(\lambda) = \frac{\langle C_{\text{pore}} \rangle}{C_{\text{bulk}}} = \frac{A_{\text{acc}}}{A_{\text{pore}}} = \frac{\pi (r_p - R_h)^2}{\pi r_p^2} = \left(1 - \frac{R_h}{r_p}\right)^2 = (1 - \lambda)^2.$$

When $\lambda \ge 1$, steric access vanishes ($\Phi = 0$).

Inside the accessible core of the pore, solvent displaced by a diffusing sphere must squeeze back through the narrow annular gap between particle and stationary pore wall, raising the hydrodynamic drag coefficient from unbounded Stokes drag $\xi_0 = 6\pi\eta R_h$ to $\xi_{\text{pore}} = K(\lambda)\,\xi_0$ with centerline drag enhancement factor $K(\lambda) > 1$. By the Einstein relation, intra-pore diffusivity drops to $D_{\text{pore}} = D_0 K^{-1}(\lambda)$. Because macroscopic Fickian flux across a porous membrane of porosity $\varepsilon$ scales with the product of intra-pore concentration ($\Phi C_{\text{bulk}}$) and intra-pore diffusivity ($D_0 K^{-1}$), the **effective hindered diffusivity ratio** combines both penalties:

$$\frac{D_{\text{eff}}}{D_0} = \Phi(\lambda)\,K^{-1}(\lambda).$$

Using Faxén's low-Reynolds-number wall-drag expansion for a sphere translating along the centerline of a rigid cylinder, Renkin and Pappenheimer obtained the classical polynomial approximation valid for $0 \le \lambda \lesssim 0.8$:

$$K^{-1}(\lambda) \approx 1 - 2.104\,\lambda + 2.09\,\lambda^3 - 0.95\,\lambda^5,$$

yielding the full **Renkin–Pappenheimer equation**:

$$\frac{D_{\text{eff}}}{D_0} = (1 - \lambda)^2 \left(1 - 2.104\,\lambda + 2.09\,\lambda^3 - 0.95\,\lambda^5\right).$$

Both factors decay steeply with $\lambda$, creating a nonlinear cliff: increasing $\lambda$ from $0.20$ to $0.75$ reduces $D_{\text{eff}}/D_0$ by nearly two orders of magnitude.

### Darcy–Starling interstitial flow and interstitial Péclet balance ($\text{Pe}_i$)

Fluid filtration across the microvascular wall is governed by the **Starling equation**, where local transvascular fluid flux $J_v$ depends on hydraulic conductivity $L_p$, hydrostatic pressure difference $(P_v - P_i)$, osmotic reflection coefficient $\sigma_T$, and oncotic pressure difference $(\Pi_v - \Pi_i)$:

$$J_v = L_p \left[(P_v - P_i) - \sigma_T (\Pi_v - \Pi_i)\right].$$

Once inside the porous interstitium, bulk interstitial fluid velocity $v_i$ follows **Darcy's law** through matrix permeability $\kappa_{\text{ECM}}$ and interstitial fluid viscosity $\eta$ (combined as hydraulic conductivity $K_H \equiv \kappa_{\text{ECM}} / \eta$):

$$v_i = -\frac{\kappa_{\text{ECM}}}{\eta}\frac{dP_i}{dx} = -K_H \frac{dP_i}{dx}.$$

Comparing convective transport ($v_i C$) against hindered diffusive transport ($-D_{\text{eff}} \frac{dC}{dx}$) over an inter-capillary tissue depth $L$ yields the **interstitial Péclet number**:

$$\text{Pe}_i = \frac{v_i L}{D_{\text{eff}}} = \frac{K_H |\nabla P_i|\,L}{D_0\,\Phi(\lambda)\,K^{-1}(\lambda)}.$$

In normal well-drained tissue, functioning lymphatics maintain $P_i \approx 0\text{ kPa}$, preserving both a transvascular Starling driving gradient ($P_v > P_i$) and a spatial interstitial pressure gradient $|\nabla P_i| > 0$ that drives convective delivery ($\text{Pe}_i > 1$). In poorly drained solid lesions with hyperpermeable vessels and collapsed lymphatics, fluid accumulates until core interstitial fluid pressure rises nearly to microvascular pressure ($P_i \to P_v$). Consequently, both the Starling driving force $(P_v - P_i)$ and the core spatial gradient $dP_i/dx$ flatten toward zero, causing $v_i \to 0$ and $\text{Pe}_i \ll 1$. Transport inside the core then falls back exclusively onto severely hindered diffusion, whose characteristic penetration time scales quadratically with distance:

$$\tau_{\text{diff}} \sim \frac{L^2}{2 D_{\text{eff}}}.$$

This Darcy–Starling collapse explains why the idealized **enhanced permeability and retention (EPR)** effect—leaky vasculature plus poor lymphatic clearance—produces highly heterogeneous peripheral rim accumulation rather than uniform deep-tissue penetration.

### The perivascular binding-site barrier (Damköhler scaling)

Even when carriers enter the interstitium, excessively high receptor binding affinity can stall penetration. Comparing characteristic receptor immobilization rate $k_{\text{on}} R_{\text{total}}$ against hindered diffusive transit rate $D_{\text{eff}} / L^2$ defines the **binding Damköhler number**:

$$\text{Da}_b = \frac{k_{\text{on}} R_{\text{total}} L^2}{D_{\text{eff}}}.$$

When $\text{Da}_b \gg 1$, carriers are captured quantitatively by the first layer of receptors immediately outside the vessel wall and fail to diffuse deeper into the tissue—the **binding-site barrier**. Overcoming high $\text{Da}_b$ requires moderating individual bond affinity (Module 8), saturating perivascular sites, or using stimulus-cleavable/sheddable size-shrinking designs.

## Worked numerical check

Consider a synthetic hydrated ECM model with effective pore radius $r_p = 60\text{ nm}$. Compare Carrier X ($R_h = 12\text{ nm}$, $\lambda = 0.20$) against Carrier Y ($R_h = 45\text{ nm}$, $\lambda = 0.75$):
- **Carrier X ($\lambda = 0.20$):** $\Phi = (1 - 0.20)^2 = 0.640$, hydrodynamic factor $K^{-1}(0.20) = 1 - 2.104(0.20) + 2.09(0.008) - 0.95(0.00032) = 0.5956$, so $D_{\text{eff}}/D_0 = 0.640 \times 0.5956 = 0.381$ ($38.1\%$ of bulk diffusivity).
- **Carrier Y ($\lambda = 0.75$):** $\Phi = (1 - 0.75)^2 = 0.0625$, hydrodynamic factor $K^{-1}(0.75) = 1 - 2.104(0.75) + 2.09(0.4219) - 0.95(0.2373) = 0.0783$, giving $D_{\text{eff}}/D_0 = 0.0625 \times 0.0783 = 0.00489$ ($0.49\%$ of bulk diffusivity).

Increasing carrier radius $3.75$-fold cuts $D_{\text{eff}}/D_0$ by a factor of $78$—and because bulk $D_0 \propto R_h^{-1}$ also drops $3.75$-fold, actual hindered diffusivity $D_{\text{eff}}$ plunges nearly **$290$-fold**, stretching $100\text{ }\mu\text{m}$ diffusion time from $14\text{ minutes}$ to nearly $3\text{ days}$!

## Quantitative Scaling & Design Trade-Off Table

Renkin–Pappenheimer hindrance and characteristic diffusive transit time $\tau_{\text{diff}} = L^2 / (2 D_{\text{eff}})$ across $L = 100\text{ }\mu\text{m}$ in a synthetic ECM with $r_p = 60\text{ nm}$ ($T = 310\text{ K}$, $\eta = 1.2 \times 10^{-3}\text{ Pa}\cdot\text{s}$).

| Radius $R_h$ (nm) | Ratio $\lambda = R_h/r_p$ | Steric $\Phi = (1-\lambda)^2$ | Wall Drag $K^{-1}(\lambda)$ | $D_{\text{eff}}/D_0$ | Bulk $D_0$ ($\mu\text{m}^2/\text{s}$) | Transit $\tau_{\text{diff}}$ across $100\text{ }\mu\text{m}$ (h) | Interstitial Transport Regime |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| 6 | 0.10 | 0.8100 | 0.7917 | 0.6413 | 31.54 | 0.07 | Rapid deep penetration; borders renal filtration risk |
| 12 | 0.20 | 0.6400 | 0.5956 | 0.3812 | 15.77 | 0.23 | Efficient diffusive penetration across capillary spacing |
| 24 | 0.40 | 0.3600 | 0.2824 | 0.1017 | 7.88 | 1.73 | Order-of-magnitude hindrance; multi-hour core transit |
| 36 | 0.60 | 0.1600 | 0.1152 | 0.0184 | 5.26 | 14.34 | Steep steric/hydrodynamic bottleneck; shallow penetration |
| 45 | 0.75 | 0.0625 | 0.0783 | 0.00489 | 4.20 | 67.51 | Severe ECM exclusion; perivascular trapping dominates |

## Common mistakes

- Applying the Renkin–Pappenheimer polynomial for $\lambda \ge 1$, where the truncated polynomial becomes unphysical and true steric partitioning is strictly zero.
- Computing tissue penetration time $\tau_{\text{diff}} = L^2/(2 D)$ with unbounded Stokes–Einstein $D_0$ instead of hindered $D_{\text{eff}}$.
- Treating passive EPR accumulation as spatially uniform without accounting for elevated core IFP ($dP_i/dx \to 0$) and perivascular binding-site immobilization ($\text{Da}_b \gg 1$).

## Comparator link

Compare microvascular extravasation and tissue-matrix transport with [MIT OCW 20.441J](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/).
