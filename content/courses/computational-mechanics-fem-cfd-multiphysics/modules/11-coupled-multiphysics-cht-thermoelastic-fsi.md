# Coupled Multiphysics: Conjugate Heat Transfer, Thermo-Elastic Thermal Stress & Fluid–Structure Interaction

## Learning aims

Engineering hardware rarely obeys a single isolated PDE! Inside an actively cooled electronics cold plate, liquid-cooled rocket nozzle, or turbine blade, turbulent fluid convection sets the solid surface temperature (**Conjugate Heat Transfer, CHT**), the resulting solid temperature distribution drives differential thermal expansion that interacts with mechanical clamping and coolant pressure to generate peak von Mises stress (**Thermo-Elasticity**), and fluid pressure loads deform flexible walls whose motion alters the fluid passage and sheds vortices back onto the structure (**Fluid–Structure Interaction, FSI**)! Coupling separate fluid, thermal, and structural solvers naively can either miss critical failure modes (for example, ignoring thermal stress when pressure stress alone looks small!) or explode numerically—as in explicit partitioned FSI when **fluid added mass** rivals solid structural mass!

Building directly on heat and mass transfer (`heat-mass-transfer`), fluid mechanics (`fluid-mechanics`), mechanics of materials (`mechanics-of-materials`), and Modules 4–10, this module derives exact interface continuity and Biot-number scaling for **Conjugate Heat Transfer**, formulates the **Duhamel–Neumann thermo-elastic stress–strain law** across uniaxial, biaxial, and triaxial constraints, quantifies **FSI added-mass frequency depression** and **vortex-induced vibration (VIV) reduced velocity lock-in**, and contrasts **monolithic** versus **partitioned (loose vs. tight)** multiphysics coupling stability.

## Conjugate heat transfer (CHT) interface coupling and Biot number scaling

Across a stationary fluid–solid interface $\Gamma_{\mathrm{fs}}$, physical conservation demands two simultaneous **interface transmission conditions**—continuity of temperature and continuity of normal heat flux:

$$
T_s\big|_{\Gamma_{\mathrm{fs}}} = T_f\big|_{\Gamma_{\mathrm{fs}}} = T_{\mathrm{int}}, \qquad -k_s\,\frac{\partial T_s}{\partial n}\Big|_{\Gamma_{\mathrm{fs}}} = -k_f\,\frac{\partial T_f}{\partial n}\Big|_{\Gamma_{\mathrm{fs}}} = h\left(T_{\mathrm{int}} - T_b\right).
$$

For a flat solid channel wall of thickness $t_w$ and thermal conductivity $k_s$ receiving steady surface heat flux $q''$ on its heated outer face and cooled by bulk fluid at temperature $T_b$ with convective heat-transfer coefficient $h$, two thermal resistances sit in series—convection ($1/h$) and solid conduction ($t_w / k_s$):

$$
T_{\mathrm{int}} = T_b + \frac{q''}{h}, \qquad T_{\max} = T_{\mathrm{int}} + \frac{q''\,t_w}{k_s} = T_b + q''\left(\frac{1}{h} + \frac{t_w}{k_s}\right).
$$

The ratio of internal conductive resistance to external convective resistance defines the **wall Biot number**:

$$
\mathrm{Bi} = \frac{t_w / k_s}{1 / h} = \frac{h\,t_w}{k_s} = \frac{T_{\max} - T_{\mathrm{int}}}{T_{\mathrm{int}} - T_b}.
$$

Watch how $\mathrm{Bi}$ guides both physical design and numerical coupling! When $\mathrm{Bi} \ll 0.1$, internal solid temperature is nearly uniform ($T_{\max} \approx T_{\mathrm{int}}$), convective resistance dominates cooling, and thermal-gradient bending stresses stay small; when $\mathrm{Bi} \gtrsim 0.5$–$1.0$, steep through-wall temperature gradients develop, requiring full 3D CHT meshing inside the solid wall and triggering significant thermal-bending stresses! Moreover, in **partitioned Dirichlet–Neumann CHT** (where the fluid solver sends heat flux $q''$ to the solid and receives back wall temperature $T_{\mathrm{int}}$), numerical stability depends directly on the Biot/conductivity ratio: sending temperature to the solid (Dirichlet) and heat flux to the fluid (Neumann) is well-posed whenever $k_s \gg k_f$, whereas reversing the transfer direction can diverge without strong Aitken under-relaxation!

## Derivation: thermo-elastic Duhamel–Neumann law and FSI added-mass instability

### 1. Thermo-elastic constitutive law and constraint geometry

Heating an unconstrained isotropic linear elastic solid by $\Delta T = T - T_{\mathrm{ref}}$ induces purely volumetric **free thermal strain** $\varepsilon_{ij}^{\mathrm{th}} = \alpha\,\Delta T\,\delta_{ij}$ with ZERO stress! Stress arises ONLY when external mechanical supports, adjacent cooler material, or internal temperature gradients prevent free thermal expansion, forcing non-zero **elastic strain** $\boldsymbol{\varepsilon}^{\mathrm{el}} = \boldsymbol{\varepsilon}^{\mathrm{tot}} - \alpha\,\Delta T\,\mathbf{I}$. Substituting into Hooke's law gives the **Duhamel–Neumann thermo-elastic stress equation** (whose thermal body-load vector $\mathbf{f}_{\mathrm{th}}^{(e)} = \int \mathbf{B}^T\mathbf{D}\boldsymbol{\varepsilon}^{\mathrm{th}}\,d\Omega$ enters FEM directly on the right-hand side!):

$$
\boldsymbol{\sigma} = \mathbf{D}\left(\boldsymbol{\varepsilon}^{\mathrm{tot}} - \alpha\,\Delta T\,\mathbf{I}\right).
$$

Setting total mechanical strain to zero along constrained axes exposes the sharp geometric amplification across 1D, 2D, and 3D confinement:
- **1D constrained rod** ($\varepsilon_{xx} = 0$, $\sigma_{yy} = \sigma_{zz} = 0$): $|\sigma_{\mathrm{th,1D}}| = E\,\alpha\,\Delta T$.
- **2D constrained flat plate / biaxial plane stress** ($\varepsilon_{xx} = \varepsilon_{yy} = 0$, $\sigma_{zz} = 0$):

$$
\left|\sigma_{\mathrm{th,2D}}\right| = \frac{E\,\alpha\,\Delta T}{1 - \nu}.
$$

- **3D hydrostatically confined solid** ($\varepsilon_{xx} = \varepsilon_{yy} = \varepsilon_{zz} = 0$): $|\sigma_{\mathrm{th,3D}}| = \dfrac{E\,\alpha\,\Delta T}{1 - 2\nu}$ (which diverges like volumetric locking as $\nu \to 0.5$!).

Notice that at $\nu = 0.33$, biaxial constraint amplifies thermal stress by $1 / 0.67 = 1.49\times$ above the uniaxial bar formula, and clamping a through-wall gradient $\Delta T_{\mathrm{grad}} = T_{\max} - T_{\mathrm{int}}$ adds surface thermal-bending stress $\sigma_{\mathrm{th,b}} = E\alpha\Delta T_{\mathrm{grad}} / [2(1 - \nu)]$ directly on top of membrane and pressure stresses (Capstone Link 3)!

### 2. Fluid–Structure Interaction (FSI): added mass, wet frequencies, and VIV lock-in

When a flexible solid of mass $m_s$ and structural stiffness $k_s$ (in-vacuo natural frequency $f_{\mathrm{dry}} = \frac{1}{2\pi}\sqrt{k_s/m_s}$) vibrates inside a dense incompressible fluid of density $\rho_f$, accelerating the solid surface must simultaneously accelerate an entrained mass of surrounding fluid—the **hydrodynamic added mass** $m_a$! For a long circular cylinder of radius $R$ oscillating transversely in an ideal fluid, potential-flow integration proves $m_a = \rho_f\,\pi R^2 L$ (exactly equal to the mass of displaced fluid!), yielding $m_a / m_s = \rho_f / \rho_s$ for a solid cylinder. Adding $m_a$ to the inertial term shifts the submerged **wet natural frequency** downward:

$$
\left(m_s + m_a\right)\ddot{w} + k_s\,w = 0 \implies f_{\mathrm{wet}} = \frac{f_{\mathrm{dry}}}{\sqrt{1 + m_a / m_s}}.
$$

Now inspect what happens numerically in **explicit (loose / staggered) partitioned FSI**—where the CFD solver computes fluid force at step $n$ and hands it to the structural solver without sub-iterating! Causin, Gerbeau, and Nobile proved a landmark **added-mass instability theorem**: for incompressible FSI, an explicit staggered scheme is **unconditionally unstable regardless of how tiny $\Delta t$ is** whenever the ratio of fluid added mass to structural mass exceeds unity ($m_a / m_s > 1$, typical of blood flowing through flexible arterial walls or light composite hydrofoils in water!). Heavy steel structures in air ($\rho_f/\rho_s \approx 1.5 \times 10^{-4}$) run cleanly with loose one-way or explicit staggered FSI; dense-fluid/light-structure FSI strictly demands **tightly coupled (implicit sub-iterated with Aitken/IQN-ILS acceleration)** or **fully monolithic** solvers!

Finally, cross-flow past bluff structures (heat-exchanger tubes, risers, antennas) sheds alternating von Kármán vortices at shedding frequency $f_v = \mathrm{St}\,U / D$ (with Strouhal number $\mathrm{St} \approx 0.20$ for circular cylinders). Scaling flow speed by structural natural frequency $f_n$ and diameter $D$ defines the **reduced velocity**:

$$
U_r = \frac{U}{f_n\,D}.
$$

Resonant **vortex-induced vibration (VIV) lock-in** strikes when $f_v \approx f_n$, i.e., around $U_r \approx 1 / \mathrm{St} \approx 4.5$–$8.0$—making $U_r$ a prime first-pass aeroelastic/hydroelastic screening metric!

| Coupling Architecture | Physical Fidelity | Added-Mass Stability ($m_a / m_s > 1$) | Software Modularity | Typical Application |
|---|---|---|---|---|
| One-way coupling (CFD $\to$ FEA) | Ignores solid feedback on flow | N/A (non-iterative) | Maximum (independent codes) | Stiff metal thermo-elastic stress (cold plates, engines) |
| Explicit staggered partitioned | Weak two-way; lags by $\Delta t$ | **Unconditionally unstable!** | High (simple script glue) | Heavy structures in low-density air ($\rho_f \ll \rho_s$) |
| Implicit partitioned (Aitken / IQN-ILS) | Exact converged two-way | Stable (with strong relaxation) | High (preCICE / OpenFOAM + CalculiX) | Moderate-to-strong CHT & marine/biomedical FSI |
| Monolithic fully coupled | Exact simultaneous Newton solve | Unconditionally robust | Low (single unified codebase) | Extreme added-mass vascular FSI, tight multiphysics |

## Fully worked example

Evaluate steady 1D CHT peak temperature and Biot number, biaxial aluminum thermal stress, submerged cylinder wet frequency, and VIV reduced velocity.

1. **Steady 1D CHT interface and peak wall temperatures plus Biot number:**
   A metallic wall ($t_w = 5.0\ \mathrm{mm} = 0.0050\ \mathrm{m}$, $k_s = 100.0\ \mathrm{W/(m\cdot K)}$) carries uniform heat flux $q'' = 200{,}000\ \mathrm{W/m^2}$ cooled by fluid at $T_b = 300.0\ \mathrm{K}$ with $h = 5000.0\ \mathrm{W/(m^2\cdot K)}$:

$$
\mathrm{Bi} = \frac{h\,t_w}{k_s} = \frac{(5000.0)(0.0050)}{100.0} = 0.250,
$$

$$
T_{\mathrm{int}} = 300.0 + \frac{200{,}000}{5000.0} = 340.0\ \mathrm{K}, \qquad T_{\max} = 340.0 + \frac{(200{,}000)(0.0050)}{100.0} = 340.0 + 10.0 = 350.0\ \mathrm{K}.
$$

   *(Check variant: if fouling cuts the convective coefficient in half to $h = 2500.0\ \mathrm{W/(m^2\cdot K)}$, interface temperature jumps $+40\ \mathrm{K}$ to $380.0\ \mathrm{K}$ and peak solid temperature climbs to $T_{\max} = 390.0\ \mathrm{K}$!)*

2. **Fully constrained biaxial aluminum plate thermal stress:**
   An aluminum plate ($E = 70{,}000\ \mathrm{MPa}$, $\nu = 0.30$, $\alpha = 23.0 \times 10^{-6}\ \mathrm{K^{-1}}$) prevented from expanding in-plane undergoes a $\Delta T = 50.0\ \mathrm{K}$ uniform temperature rise:

$$
\left|\sigma_{\mathrm{th}}\right| = \frac{E\,\alpha\,\Delta T}{1 - \nu} = \frac{(70{,}000)(23.0 \times 10^{-6})(50.0)}{1 - 0.30} = \frac{80.50}{0.70} = 115.0\ \mathrm{MPa}.
$$

   Just $50\ \mathrm{K}$ of constrained heating consumes nearly half the yield strength of standard $6061\text{-T6}$ aluminum!

3. **Submerged cylinder added-mass wet frequency and VIV reduced velocity:**
   - A solid aluminum cylinder ($\rho_s = 2700\ \mathrm{kg/m^3}$, $f_{\mathrm{dry}} = 120.0\ \mathrm{Hz}$) submerged in water ($\rho_f = 1000\ \mathrm{kg/m^3}$) has $m_a / m_s = 1000 / 2700 = 0.37037$:

$$
f_{\mathrm{wet}} = \frac{120.0}{\sqrt{1 + 1000/2700}} = \frac{120.0}{1.17063} = 102.51\ \mathrm{Hz}\ (-14.6\%\text{ frequency shift!}).
$$

   - A heat-exchanger tube of diameter $D = 0.025\ \mathrm{m}$ and natural frequency $f_n = 15.0\ \mathrm{Hz}$ exposed to cross-flow $U = 1.80\ \mathrm{m/s}$ operates at:

$$
U_r = \frac{U}{f_n\,D} = \frac{1.80}{(15.0)(0.025)} = 4.800,
$$

   sitting squarely inside the dangerous Strouhal lock-in band ($U_r \approx 4.5$–$8.0$)!

## Regimes, assumptions, and non-operational scope boundaries

Linear one-way CHT and thermo-elasticity assume small deflections, single-phase non-boiling coolant flow, temperature-independent $E, \alpha, k_s$, and negligible thermal contact resistance across brazed or bolted joints; nucleate boiling, thermal ratcheting, creep relaxation, and large-amplitude aeroelastic flutter require nonlinear multiphysics solvers and experimental qualification rigs. All multiphysics models and calculations in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural or thermal stamp, no ASME BPVC pressure-vessel/nuclear qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
