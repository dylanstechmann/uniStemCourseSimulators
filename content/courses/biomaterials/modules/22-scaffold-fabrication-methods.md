# Scaffold fabrication methods: electrospinning, extrusion bioprinting rheology, and lyophilization pore control

Porous scaffold models assume a target pore size, strut thickness, and crosslink density, yet every fabrication process imposes coupled physical constraints on fluid shear, solidification rate, fiber drawing, and gelation timing. Selecting a nozzle diameter, freeze-drying cooling rate, or electrospinning voltage alters both microstructure and cell-handling stress at once. Every constitutive parameter, shear threshold, and scaling exponent in this reading is an explicitly synthetic teaching construct; nothing here is a laboratory fabrication recipe, device manufacturing specification, or clinical bioprinting protocol.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute power-law bioink apparent viscosity $\eta(\dot{\gamma}) = K \dot{\gamma}^{n-1}$ and Hagen–Poiseuille extrusion wall shear stress (both constant-viscosity and Rabinowitsch-corrected power-law forms) to evaluate cell-viability shear thresholds.
2. Predict electrospinning fiber-diameter scaling with flow rate and voltage, and lyophilization pore-size scaling with ice-crystal solidification velocity $d_p \propto v^{-m}$.
3. Evaluate crosslink gelation timing relative to layer deposition and compute the printability shape factor $P_r = L_{\text{pore}}^2 / (16 A_{\text{pore}})$ without equating geometric fidelity with biological function.

## Extrusion bioprinting rheology and wall shear stress

Hydrogel bioinks are typically shear-thinning non-Newtonian fluids well approximated over the nozzle shear-rate range by the Ostwald–de Waele power-law model:

$$\eta(\dot{\gamma}) = K \dot{\gamma}^{n-1}, \qquad 0 < n < 1$$

where $K$ is the consistency index ($\text{Pa}\cdot\text{s}^n$), $n$ is the dimensionless flow behavior index, and $\dot{\gamma}$ is the shear rate ($\text{s}^{-1}$). As shear rate increases inside a narrow dispensing needle, apparent viscosity $\eta$ drops, lowering extrusion pressure relative to a Newtonian fluid of the same low-shear viscosity.

For steady laminar flow of a Newtonian fluid of constant viscosity $\eta$ through a cylindrical nozzle of inner radius $R$ and length $L$ at volumetric flow rate $Q$, the classic Hagen–Poiseuille wall shear rate and wall shear stress are:

$$\dot{\gamma}_{w,\text{app}} = \frac{4Q}{\pi R^3}, \qquad \tau_{w,N} = \frac{4 Q \eta}{\pi R^3}$$

### First-principles Rabinowitsch–Mooney pipe-flow integration

For a shear-thinning power-law bioink ($\tau_{rz} = K (-dv_z/dr)^n$), steady axial force balance on a fluid cylinder of radius $r$ and length $L$ requires linear radial shear stress $\tau_{rz}(r) = \frac{r}{2}\frac{\Delta P}{L} = \tau_w \frac{r}{R}$, where $\tau_w = R\Delta P/(2L)$. Solving for the velocity gradient gives:

$$-\frac{dv_z}{dr} = \left(\frac{\tau_w}{K}\right)^{1/n}\left(\frac{r}{R}\right)^{1/n}$$

Integrating radially with no-slip at the wall ($v_z(R) = 0$) yields the blunted plug-like power-law velocity profile:

$$v_z(r) = \frac{n}{n + 1}\left(\frac{\tau_w}{K}\right)^{1/n} R \left[1 - \left(\frac{r}{R}\right)^{(n+1)/n}\right]$$

Integrating across the nozzle cross-section $Q = \int_0^R 2\pi r\,v_z(r)\,dr = \frac{\pi n}{3n + 1} R^3 (\tau_w / K)^{1/n}$ and inverting for the true wall shear rate $\dot{\gamma}_w = (\tau_w / K)^{1/n}$ proves the **Rabinowitsch–Mooney correction**, wall shear stress, and required extrusion pressure drop $\Delta P$:

$$\dot{\gamma}_w = \frac{3n + 1}{4n} \left(\frac{4Q}{\pi R^3}\right), \qquad \tau_w = K \dot{\gamma}_w^n, \qquad \Delta P = \frac{2 L \tau_w}{R}$$

Because $\dot{\gamma}_{w,\text{app}} \propto R^{-3}$, halving the nozzle radius at fixed volumetric flow rate $Q$ multiplies the apparent wall shear rate by $8\times$. For a Newtonian ink at fixed $\eta$, wall shear stress also jumps $8\times$; for a shear-thinning power-law ink with $n = 0.45$, wall shear stress increases by $8^{0.45} \approx 2.55\times$, while driving pressure $\Delta P \propto \tau_w / R$ scales even more steeply as $R^{-(3n+1)}$. For example, extruding a synthetic ink ($K = 40.0\text{ Pa}\cdot\text{s}^{0.45}$, $n = 0.45$) at $Q = 6.00\text{ mm}^3/\text{s}$ through a nozzle of $R = 0.200\text{ mm}$ and $L = 15.0\text{ mm}$ gives $\dot{\gamma}_w = 1247\text{ s}^{-1}$, $\tau_w = 989\text{ Pa}$, and $\Delta P = 2(15.0/0.200)(989) = 148.3\text{ kPa} \approx 0.148\text{ MPa}$. Both forms show why fine-nozzle extrusion can exceed a stipulated cell-viability shear threshold $\tau_{\max}$ or pneumatic cartridge pressure limit unless flow rate is reduced or shear-thinning index $n$ is lowered.

**Synthetic illustration.** Consider a bioink with $K = 28\text{ Pa}\cdot\text{s}^{0.45}$ and $n = 0.45$ dispensed at $Q = 4.0\text{ mm}^3/\text{s} = 4.0 \times 10^{-9}\text{ m}^3/\text{s}$ through a nozzle of radius $R = 0.20\text{ mm} = 2.0 \times 10^{-4}\text{ m}$. Then $\dot{\gamma}_{w,\text{app}} = 4(4.0 \times 10^{-9}) / (\pi (2.0 \times 10^{-4})^3) = \mathbf{636.6\text{ s}^{-1}}$. Applying $(3n+1)/(4n) = 2.35/1.80 \approx 1.3056$ yields $\dot{\gamma}_w = \mathbf{831.1\text{ s}^{-1}}$, apparent wall viscosity $\eta(\dot{\gamma}_w) = 28 \times 831.1^{-0.55} = \mathbf{0.696\text{ Pa}\cdot\text{s}}$, and wall shear stress $\tau_w = 28 \times 831.1^{0.45} = \mathbf{578\text{ Pa}}$—well below a synthetic $5.0\text{ kPa}$ threshold.

## Electrospinning Taylor-cone balance and fiber scaling

In solution electrospinning, a charged polymer droplet at a needle of radius $r_0$ deforms into a **Taylor cone** (theoretical equilibrium half-angle $49.3^\circ$) when outward electrostatic Maxwell stress $\frac{1}{2}\varepsilon_0 E^2$ overcomes inward capillary Laplace pressure $2\gamma_{\text{surf}}/r_0$. Balancing electrostatic stress at field scale $E \sim V_c / [r_0 \ln(4H/r_0)]$ against surface tension across tip-to-collector distance $H$ sets the critical onset voltage scaling:

$$V_c \propto \sqrt{\frac{\gamma_{\text{surf}} r_0}{\varepsilon_0}}\,\ln\!\left(\frac{4H}{r_0}\right)$$

Above onset, whipping instability stretches the charged jet while solvent evaporates, giving simplified synthetic scaling of final dry fiber diameter $d_f$ with volumetric feed rate $Q$ and applied voltage $V$ near an operating point $(Q_0, V_0)$:

$$d_f \approx d_{f,0} \left(\frac{Q}{Q_0}\right)^{1/2} \left(\frac{V_0}{V}\right)^{1/2}$$

Doubling applied voltage $V$ at fixed flow rate $Q$ reduces predicted fiber diameter by $1/\sqrt{2} \approx \mathbf{0.707}$, whereas raising $Q$ without raising voltage or collector distance thickens fibers and risks wet-fiber fusion or beaded defects when flight time becomes shorter than solvent evaporation time. Because polymer concentration also raises solution viscosity exponentially in the entangled regime, changing concentration alters $d_f$ more steeply than voltage alone.

## Lyophilization Stefan / Mullins–Sekerka pore-size scaling

In directional freeze-drying (lyophilization), an aqueous polymer solution solidifies ahead of a planar ice front advancing at velocity $v$. At the ice–liquid interface, the **Stefan latent-heat balance** equates latent heat release $\rho_{\text{ice}} L_f v$ to conductive heat extraction $k_{\text{ice}} G_T$ across thermal gradient $G_T$ ($v \approx k_{\text{ice}} G_T / (\rho_{\text{ice}} L_f)$). Simultaneously, rejected polymer chains accumulate ahead of the advancing ice front, triggering **Mullins–Sekerka** morphological instability whose characteristic lamellar/dendritic spacing scales inversely with front velocity ($\lambda_p \sim \sqrt{D_s \Gamma_G / v} \propto v^{-1/2}$ in the diffusion-limited regime, generalizing empirically to $m \in [0.5, 1.0]$):

$$d_p \propto v^{-m} \quad \Longrightarrow \quad \frac{d_{p,2}}{d_{p,1}} = \left(\frac{v_1}{v_2}\right)^m$$

Increasing front velocity fourfold from $v_1 = 0.50\text{ mm/min}$ ($d_{p,1} = 180\text{ }\mu\text{m}$) to $v_2 = 2.0\text{ mm/min}$ at $m = 0.60$ shrinks pore size to $d_{p,2} = 180 \times 4^{-0.60} = \mathbf{78.3\text{ }\mu\text{m}}$. Linking back to [porous scaffolds](06-porosity-stiffness-and-permeability.md), because Darcy permeability scales roughly with $d_p^2$ at fixed porosity, cutting pore diameter from $180\text{ }\mu\text{m}$ to $78.3\text{ }\mu\text{m}$ lowers permeability by a factor of $(78.3/180)^2 \approx 0.19$—more than fivefold! Rapid freezing therefore increases surface area while sharply penalizing convective perfusion.

## Gelation window and printability shape-distortion table

Extruded filaments hold their designed lattice geometry only if crosslinking kinetics match printing speed. Compare the characteristic layer deposition time $t_{\text{layer}}$ against the ink gelation window $t_{\text{gel}}$. If $t_{\text{layer}} \ll t_{\text{gel}}$ without sufficient yield stress, filaments slump and fuse before solidifying; if gelation finishes inside the cartridge ($t_{\text{print}} > t_{\text{gel}}$), fractured gels extrude irregularly. Shape fidelity of a printed grid pore is quantified geometrically by the dimensionless printability index $P_r$:

$$P_r = \frac{L_{\text{pore}}^2}{16 A_{\text{pore}}}$$

where $L_{\text{pore}}$ is the measured inner pore perimeter and $A_{\text{pore}}$ is the enclosed pore area. An ideal square pore of side $s$ has $L_{\text{pore}} = 4s$ and $A_{\text{pore}} = s^2$, giving $P_r = 16s^2/(16s^2) = 1.00$. Under-gelled spreading rounds corners toward circles ($P_r \to \pi/4 \approx 0.785 < 1$), whereas over-gelled jagged filaments raise perimeter at fixed area ($P_r > 1$). For example, $L_{\text{pore}} = 2.20\text{ mm}$ and $A_{\text{pore}} = 0.25\text{ mm}^2$ yields $P_r = 4.84/4.00 = \mathbf{1.21}$, signaling filament irregularity rather than smooth fusion. Crucially, achieving $P_r \approx 1.0$ verifies geometric shape retention only; it says nothing about cell viability after nozzle shear, crosslinker cytotoxicity, or long-term mechanical stability.

### Quantitative printability $P_r$ and fabrication trade-off table

| Fabrication / printability regime | Synthetic geometry / control | Quantified metric | Physical interpretation | Coupled design trade-off |
| --- | --- | ---: | --- | --- |
| Under-gelled circular pore | $r = 0.30\text{ mm}$ ($L = 1.885\text{ mm}$, $A = 0.283\text{ mm}^2$) | $P_r = 0.785$ | Liquid-like spreading ($t_{\text{layer}} \ll t_{\text{gel}}$) | Low nozzle shear, but collapsed overhanging pores |
| Mildly rounded square pore | $L = 2.15\text{ mm}$, $A = 0.33\text{ mm}^2$ | $P_r = 0.875$ | Partial corner slumping | Borderline fidelity; raise yield stress or shorten $t_{\text{gel}}$ |
| Ideal extruded square pore | $s = 0.50\text{ mm}$ ($L = 2.00\text{ mm}$, $A = 0.25\text{ mm}^2$) | $P_r = 1.000$ | Balanced viscoelastic gelation window | Geometric match only; still verify $\tau_w \le \tau_{\max}$ |
| Mild filament roughness | $L = 2.10\text{ mm}$, $A = 0.25\text{ mm}^2$ | $P_r = 1.103$ | Early pre-gelation drag at nozzle exit | Rising $\Delta P$ and intermittent filament thinning |
| Over-gelled fractured pore | $L = 2.25\text{ mm}$, $A = 0.25\text{ mm}^2$ | $P_r = 1.266$ | Cartridge over-crosslinking ($t_{\text{print}} > t_{\text{gel}}$) | High cell shear damage and poor interlayer adhesion |
| High-speed lyophilization ($4\times v$) | $m = 0.60$, $d_p: 180 \to 78.3\text{ }\mu\text{m}$ | $k_2/k_1 = 0.19$ | Mullins–Sekerka dendritic refinement | Larger surface area, $5.3\times$ penalty in Darcy perfusion |

## Worked example

**Problem.** A synthetic bioink ($K = 32\text{ Pa}\cdot\text{s}^{0.40}$, $n = 0.40$) is extruded at $Q = 5.0\text{ mm}^3/\text{s}$ through a nozzle of radius $R = 0.20\text{ mm}$. Compute (a) the Rabinowitsch-corrected wall shear rate $\dot{\gamma}_w$, (b) the apparent viscosity at $\dot{\gamma}_w$, and (c) the wall shear stress $\tau_w$.

**Solution.** First, $\dot{\gamma}_{w,\text{app}} = 4(5.0 \times 10^{-9}) / (\pi (2.0 \times 10^{-4})^3) = 795.77\text{ s}^{-1}$. Multiplying by $(3(0.40)+1)/(4(0.40)) = 2.20/1.60 = 1.375$ gives $\dot{\gamma}_w = 1094.2\text{ s}^{-1}$. At this wall shear rate, $\eta(\dot{\gamma}_w) = 32 \times 1094.2^{-0.60} = 0.4806\text{ Pa}\cdot\text{s}$ and $\tau_w = 32 \times 1094.2^{0.40} = 525.9\text{ Pa}$.

## Common mistakes

- Using apparent shear rate $4Q/(\pi R^3)$ inside a power-law stress formula without stating whether the Rabinowitsch factor $(3n+1)/(4n)$ was applied.
- Evaluating viscosity at $\dot{\gamma} = 1\text{ s}^{-1}$ instead of the actual nozzle wall shear rate, which overestimates extrusion shear stress by orders of magnitude for shear-thinning inks.
- Overlooking that faster freeze-drying shrinks pore size and depresses Darcy permeability roughly as $d_p^2$.
- Treating a printability shape index $P_r \approx 1$ as evidence of post-print cell viability or functional tissue suitability.

## Limits and owner context

All rheological constants, scaling exponents, and shear thresholds are synthetic teaching numbers. Real bioinks exhibit yield stresses, thixotropy, viscoelastic die swell, and extensional flow at nozzle tapers. The owner [bioprinting-workbench](https://github.com/dylanstechmann/bioprinting-workbench) repository is referenced strictly as link-only hobby/learning context for bioprinting workflow boundaries; no code, CAD, print parameter, protocol, or dataset is imported. Nothing in this lesson provides a manufacturing SOP, clinical device design, or regulatory pathway.
