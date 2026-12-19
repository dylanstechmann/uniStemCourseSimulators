# Module 6: Intravascular Transport & Margination — Stokes Drag, Péclet Number & MPS Clearance

**Scope notice:** Flow velocities, shear rates, viscosities, and clearance constants in this module are synthetic microvascular continuum models. This module does not supply clinical pharmacokinetics, human dosing schedules, regulatory assessments, or vascular intervention guidance.

## Learning objectives

1. Derive and apply the Stokes–Einstein translational diffusivity and evaluate both particle shear Péclet ($\text{Pe}_s$) and vessel convective Péclet ($\text{Pe}_v$) numbers in Poiseuille microflow.
2. Explain how particle size, shape, and red-blood-cell (RBC) volume exclusion govern near-wall margination versus parabolic Poiseuille centering and $R_h^2$-scaled wall shear detachment.
3. Quantify parallel competing intravascular clearance sinks across the renal glomerular cutoff ($< 6\text{ nm}$) and mononuclear phagocyte system (MPS) sequestration.

## Brownian transport and hydrodynamic length scales

Once introduced into a microvessel, a nanocarrier of hydrodynamic radius $R_h$ experiences simultaneous thermal Brownian bombardment by solvent molecules and convective shearing by plasma flow of dynamic viscosity $\eta$. In low-Reynolds-number creeping flow ($\text{Re}_p = \rho v R_h / \eta \ll 1$), viscous drag completely dominates fluid inertia. Balancing thermal fluctuation energy against Stokes hydrodynamic friction yields the **Stokes–Einstein diffusivity**:

$$D = \frac{k_B T}{6\pi \eta R_h}.$$

Over elapsed time $t$, one-dimensional Brownian dispersion spreads a particle by a root-mean-square distance:

$$x_{\text{rms}}(t) = \sqrt{2 D t}.$$

At synthetic physiological temperature $T = 310\text{ K}$ ($k_B T = 4.28 \times 10^{-21}\text{ J}$) and plasma viscosity $\eta = 1.2 \times 10^{-3}\text{ Pa}\cdot\text{s}$, a carrier with $R_h = 50\text{ nm} = 5.0 \times 10^{-8}\text{ m}$ exhibits $D = 3.78 \times 10^{-12}\text{ m}^2/\text{s}$ ($3.78\text{ }\mu\text{m}^2/\text{s}$), yielding $x_{\text{rms}}(10\text{ s}) = \sqrt{2(3.78)(10)} = 8.70\text{ }\mu\text{m}$. That distance spans a $5\text{–}10\text{ }\mu\text{m}$ capillary easily, but crosses only a tiny fraction of a $100\text{ }\mu\text{m}$ arteriole or venule during a single transit.

## First-Principles Derivation

### Stokes–Einstein diffusivity, Poiseuille wall shear, and shear Péclet number ($\text{Pe}_s$)

Begin from the Einstein–Smoluchowski fluctuation–dissipation balance in a dilute suspension at steady thermal equilibrium under a weak external force $F_{\text{ext}} = -\frac{dU}{dx}$. Boltzmann equilibrium requires $c(x) \propto \exp(-U(x)/k_B T)$, so $\frac{dc}{dx} = \frac{F_{\text{ext}}}{k_B T} c$. Setting total flux $J = -D \frac{dc}{dx} + v_{\text{drift}} c = 0$ with terminal creeping-flow velocity $v_{\text{drift}} = F_{\text{ext}} / \xi$ (where Stokes friction for a no-slip sphere is $\xi = 6\pi\eta R_h$) directly yields:

$$-D \frac{F_{\text{ext}}}{k_B T} c + \frac{F_{\text{ext}}}{\xi} c = 0 \implies D = \frac{k_B T}{\xi} = \frac{k_B T}{6\pi\eta R_h}.$$

Next, consider steady laminar Poiseuille flow of volumetric rate $Q$ in a cylindrical vessel of radius $R_v$. The axial velocity profile is parabolic:

$$u(r) = u_{\max}\left(1 - \frac{r^2}{R_v^2}\right), \qquad Q = \int_0^{R_v} u(r)\,2\pi r\,dr = \frac{\pi R_v^2 u_{\max}}{2} \implies u_{\max} = \frac{2 Q}{\pi R_v^2}.$$

Differentiating $u(r)$ at the endothelial wall ($r = R_v$) gives the **wall shear rate** $\dot{\gamma}_w$:

$$\dot{\gamma}_w = \left|-\frac{du}{dr}\right|_{r = R_v} = \frac{2 u_{\max}}{R_v} = \frac{4 Q}{\pi R_v^3}.$$

Comparing the characteristic particle-scale diffusive time $\tau_{\text{diff}} = R_h^2 / D$ against the shear-advection time $\tau_{\text{shear}} = \dot{\gamma}_w^{-1}$ defines the **wall-shear Péclet number** $\text{Pe}_s$ (with particle radius $a \equiv R_h$):

$$\text{Pe}_s \equiv \frac{\tau_{\text{diff}}}{\tau_{\text{shear}}} = \frac{\dot{\gamma}_w R_h^2}{D}.$$

Substituting both Stokes–Einstein $D = k_B T / (6\pi\eta R_h)$ and Poiseuille $\dot{\gamma}_w = 4 Q / (\pi R_v^3)$ reveals a striking **cubic dependence on carrier radius**:

$$\text{Pe}_s = \frac{6\pi\eta \dot{\gamma}_w R_h^3}{k_B T} = \frac{24 \eta Q R_h^3}{k_B T R_v^3}.$$

Notice that $\pi$ cancels completely when written in terms of $Q$! Because $\text{Pe}_s \propto R_h^3$, doubling carrier radius from $50\text{ nm}$ to $100\text{ nm}$ increases $\text{Pe}_s$ eight-fold (shifting from Brownian-dominated $\text{Pe}_s = 0.33$ to shear-dominated $\text{Pe}_s = 2.64$ at $\dot{\gamma}_w = 500\text{ s}^{-1}$). Meanwhile, at the macroscopic vessel scale (mean axial velocity $U = Q/(\pi R_v^2)$ across half-width $H = R_v$), the **vessel convective Péclet number** $\text{Pe}_v = U H / D$ typically exceeds $10^4$, proving that axial convection vastly outpaces radial diffusion across arterioles and venules.

### Near-wall margination, Poiseuille centering, and $R_h^2$ wall detachment drag

To engage endothelial ligands or fenestrations, carriers must migrate radially out of the central stream into the near-wall **cell-free layer (CFL)**—a process called **margination**. In pure Newtonian Poiseuille flow of rigid spheres, reversibility of Stokes equations prevents lateral migration; weak inertial lift (Segré–Silberberg centering) scales with $\text{Re}_p$ and is negligible for sub-micron carriers. In whole blood, however, deformable biconcave red blood cells experience viscoelastic wall-repulsion lift that concentrates RBCs toward the vessel centerline, generating an RBC-depleted plasma rim ($2\text{–}5\text{ }\mu\text{m}$ thick) at the wall. Continuous shear-induced collisions with RBCs preferentially expel stiff, non-spherical, or larger ($500\text{ nm–}2\text{ }\mu\text{m}$) particles outward into the CFL, whereas small isotropic nanoparticles ($R_h < 50\text{ nm}$) remain largely mixed with plasma streamlines and rely on Brownian fluctuations once near the wall.

Once a carrier contacts the endothelial wall, fluid shear at center-of-mass height $y_c \approx R_h$ exerts velocity $v_{\text{flow}} \approx \dot{\gamma}_w R_h$, generating a wall-corrected Stokes peeling force (Goldman–Cox–Brenner wall correction factor $f_{\text{wall}} \approx 1.7005$ for a touching sphere):

$$F_{\text{drag}} \approx 6\pi \eta R_h (\dot{\gamma}_w R_h) f_{\text{wall}} = 6\pi \eta f_{\text{wall}} \dot{\gamma}_w R_h^2.$$

Because $F_{\text{drag}} \propto R_h^2 \dot{\gamma}_w$, doubling particle radius **quadruples** hydrodynamic peeling force, creating a direct conflict between RBC-assisted margination (favored by larger or oblate shapes) and endothelial adhesion survival (favored by smaller radii or multivalent avidity).

### Parallel competing MPS and renal clearance branching fraction

Let intravascular carriers leave the circulating blood pool $A_1(t)$ through three parallel first-order sinks: renal glomerular filtration ($k_{\text{renal}}$, rapid for hydrodynamic diameters $d_h < 5\text{–}6\text{ nm}$), mononuclear phagocyte system (MPS) uptake in liver Kupffer cells and splenic macrophages ($k_{\text{MPS}}$, steep above $150\text{–}200\text{ nm}$ or upon opsonin corona formation), and productive target extravasation/binding ($k_{\text{target}}$):

$$\frac{dA_1}{dt} = -\left(k_{\text{renal}} + k_{\text{MPS}} + k_{\text{target}}\right) A_1 = -k_{\text{elim}} A_1 \implies A_1(t) = A_1(0)\,e^{-k_{\text{elim}} t}.$$

Integrating the target flux $k_{\text{target}} A_1(t)$ from $t = 0$ to $\infty$ yields the exact **parallel branching fraction** reaching the target before systemic clearance:

$$f_{\text{target}} = \frac{1}{A_1(0)} \int_0^\infty k_{\text{target}} A_1(t)\,dt = \frac{k_{\text{target}}}{k_{\text{renal}} + k_{\text{MPS}} + k_{\text{target}}}.$$

Even if target affinity is improved marginally, whenever $k_{\text{MPS}} \gg k_{\text{target}}$, the vast majority of circulating carriers are sequestered by the liver and spleen.

## Worked numerical check

At $T = 310\text{ K}$ ($k_B T = 4.28 \times 10^{-21}\text{ J}$) in synthetic plasma ($\eta = 1.2 \times 10^{-3}\text{ Pa}\cdot\text{s}$), a sphere of $R_h = 50\text{ nm}$ has:

$$D = \frac{4.28 \times 10^{-21}}{6\pi (1.2 \times 10^{-3})(5.0 \times 10^{-8})} = 3.78 \times 10^{-12}\text{ m}^2/\text{s}.$$

At wall shear rate $\dot{\gamma}_w = 500\text{ s}^{-1}$, the shear Péclet number is $\text{Pe}_s = \frac{500 (5.0 \times 10^{-8})^2}{3.78 \times 10^{-12}} = 0.331 < 1$ (Brownian-dominated at the particle scale), while across a vessel of half-width $H = 50\text{ }\mu\text{m}$ and mean speed $U = 5.0\text{ mm/s}$, $\text{Pe}_v = \frac{(5.0 \times 10^{-3})(5.0 \times 10^{-5})}{3.78 \times 10^{-12}} = 6.61 \times 10^4 \gg 1$. In a parallel clearance model with $k_{\text{renal}} = 0.020\text{ h}^{-1}$, $k_{\text{MPS}} = 0.350\text{ h}^{-1}$, and $k_{\text{target}} = 0.030\text{ h}^{-1}$, total elimination is $k_{\text{elim}} = 0.400\text{ h}^{-1}$ and the target branching fraction is $f_{\text{target}} = 0.030 / 0.400 = 7.50\%$.

## Quantitative Scaling & Design Trade-Off Table

Intravascular transport parameters across five carrier radii at $T = 310\text{ K}$, $\eta = 1.2 \times 10^{-3}\text{ Pa}\cdot\text{s}$, $\dot{\gamma}_w = 500\text{ s}^{-1}$, and wall factor $f_{\text{wall}} = 1.7$.

| Radius $R_h$ (nm) | Diffusivity $D$ ($\mu\text{m}^2/\text{s}$) | $10\text{ s}$ RMS Spread ($\mu\text{m}$) | Shear Péclet $\text{Pe}_s$ | Wall Drag $F_{\text{drag}}$ (pN) | Dominant Intravascular Constraint |
| ---: | ---: | ---: | ---: | ---: | --- |
| 3 | 63.07 | 35.52 | 0.0001 | 0.0002 | Below $\sim 6\text{ nm}$ diameter renal cutoff; ultra-fast glomerular filtration |
| 15 | 12.61 | 15.88 | 0.0089 | 0.0043 | Escapes renal clearance; fast capillary diffusion, minimal shear detachment |
| 50 | 3.78 | 8.70 | 0.330 | 0.048 | Classic stealth window; Brownian-dominated locally, weak RBC margination |
| 100 | 1.89 | 6.15 | 2.64 | 0.192 | Enters shear-dominated regime ($\text{Pe}_s > 1$); $4\times$ higher drag than $50\text{ nm}$ |
| 250 | 0.76 | 3.89 | 41.3 | 1.202 | Stronger RBC margination, but $25\times$ higher wall drag and rapid splenic/MPS capture |

## Common mistakes

- Leaving $R_h$ in nanometers instead of meters when computing Stokes–Einstein $D$, $\text{Pe}_s$, or $F_{\text{drag}}$.
- Confusing the particle-scale shear Péclet number ($\text{Pe}_s \propto R_h^3$, often $< 1$ for sub-$60\text{ nm}$ spheres) with the vessel-scale convective Péclet number ($\text{Pe}_v = U H / D \gg 1$).
- Assuming smaller particles always marginate faster while overlooking RBC volume exclusion into the cell-free layer, or forgetting that wall drag rises quadratically ($R_h^2$) for larger carriers.

## Comparator link

Compare vascular transport and endothelial interactions with [MIT OCW 20.441J](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/).
