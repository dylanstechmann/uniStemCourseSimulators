# Liquid-Handling Physics II: Viscous Hagen-Poiseuille Flow, Capillary Retention & Blowout Residual Error

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

When automated pipettes handle glycerol stocks, polymer solutions, DMSO mixtures, or surfactant-laden buffers, static hydrostatics alone cannot predict transfer accuracy. Dynamic viscous pressure drops across narrow tip orifices, viscoelastic air-cushion relaxation lags, capillary retention, and incomplete blowout govern whether the dispensed mass matches the commanded stroke.

## 1. Viscous Hagen-Poiseuille Aspiration Pressure Drop

Model the distal pipette tip orifice as a rigid cylindrical tube of inner radius $r_{\text{tip}}$ and effective hydrodynamic length $L_{\text{tip}}$ carrying laminar, steady, incompressible Newtonian fluid of dynamic viscosity $\mu$ at volumetric flow rate $Q$. Under no-slip wall boundary conditions and Reynolds number $\text{Re} = \frac{2\rho Q}{\pi \mu r_{\text{tip}}} \ll 2100$, the Hagen-Poiseuille pressure drop is:

$$\Delta P_{\text{HP}} = \frac{8 \mu L_{\text{tip}} Q}{\pi r_{\text{tip}}^4} = R_{\text{hyd}}\, Q$$

where $R_{\text{hyd}} = \frac{8 \mu L_{\text{tip}}}{\pi r_{\text{tip}}^4}$ is the hydrodynamic resistance of the tip orifice. The quartic inverse dependence on radius ($r_{\text{tip}}^{-4}$) is the dominant engineering lever: halving tip bore radius from $0.40\text{ mm}$ to $0.20\text{ mm}$ at fixed flow rate $Q$ multiplies $\Delta P_{\text{HP}}$ by $16\times$.

## 2. Pneumatic-Hydraulic RC Relaxation Time Constant

During transient aspiration, the compressible air cushion acts as a pneumatic compliance $C_{\text{air}} \approx V_d / P_0$ in series with tip hydraulic resistance $R_{\text{hyd}}$. Equating piston displacement rate $Q_{\text{piston}}$ to air-cushion expansion plus liquid inflow yields a first-order RC differential equation with time constant:

$$\tau_{\text{lag}} = R_{\text{hyd}}\, C_{\text{air}} = \frac{8 \mu L_{\text{tip}}}{\pi r_{\text{tip}}^4} \cdot \frac{V_d}{P_0}$$

When the piston stops moving at $t = t_{\text{stroke}}$, the air cushion remains under partial vacuum and continues drawing liquid into the tip exponentially as $1 - e^{-t_{\text{wait}}/\tau_{\text{lag}}}$. Retracting the tip out of the source well before waiting $3\tau_{\text{lag}}$ to $5\tau_{\text{lag}}$ pulls air into the orifice and leaves a short-aspirated volume proportional to $e^{-t_{\text{wait}}/\tau_{\text{lag}}}$.

## First-Principles Derivation

### Navier–Stokes Momentum Balance to Hagen–Poiseuille and Tapered-Tip Generalization

Consider steady, axisymmetric, fully developed, incompressible Newtonian flow through a rigid cylindrical orifice of radius $R = r_{\text{tip}}$ and length $L = L_{\text{tip}}$, where radial and swirl velocities vanish ($u_r = u_\theta = 0$) and continuity $\partial u_z / \partial z = 0$ implies $u_z = u_z(r)$. All convective acceleration terms vanish identically, reducing the axial Navier–Stokes momentum equation to a balance between axial pressure gradient and viscous shear stress:

$$\frac{1}{r}\frac{d}{dr}\!\left(r \frac{d u_z}{dr}\right) = \frac{1}{\mu}\frac{dP}{dz} = -\frac{\Delta P}{\mu L}$$

Integrating once with respect to $r$ gives $r \frac{du_z}{dr} = -\frac{\Delta P}{2\mu L} r^2 + C_1$. Finite shear stress on the centerline ($r = 0$) requires $C_1 = 0$. Dividing by $r$ and integrating a second time with the no-slip boundary condition $u_z(R) = 0$ yields the exact parabolic Poiseuille velocity profile:

$$u_z(r) = \frac{\Delta P}{4\mu L}\big(R^2 - r^2\big)$$

Integrating flux across the circular cross-section produces the volumetric flow rate $Q$ and exact viscous pressure drop:

$$Q = \int_{0}^{R} 2\pi r\, u_z(r)\, dr = \frac{\pi \Delta P}{2\mu L}\!\left[\frac{R^2 r^2}{2} - \frac{r^4}{4}\right]_{0}^{R} = \frac{\pi R^4 \Delta P}{8\mu L} \implies \Delta P_{\text{HP}} = \frac{8\mu L Q}{\pi R^4}$$

Because physical pipette tips taper conically from distal orifice radius $r_0$ to upper radius $r_1$ over length $L$ according to $r(z) = r_0 + \frac{r_1 - r_0}{L} z$, applying the local lubrication approximation $dP/dz = -8\mu Q / (\pi r(z)^4)$ and integrating from $z = 0$ to $z = L$ yields the exact conical resistance:

$$R_{\text{cone}} = \int_{0}^{L} \frac{8\mu}{\pi r(z)^4}\,dz = \frac{8\mu L}{3\pi (r_1 - r_0)}\left(\frac{1}{r_0^3} - \frac{1}{r_1^3}\right) = \frac{8\mu L}{3\pi r_0^3 r_1}\left(1 + \frac{r_0}{r_1} + \frac{r_0^2}{r_1^2}\right)$$

Notice that when $r_1 \gg r_0$, $R_{\text{cone}} \approx \frac{8\mu L}{3\pi r_0^3 r_1}$, proving that virtually all viscous pressure loss concentrates in the narrowest few millimeters near the distal tip opening.

### Dimensionless Capillary, Bond, and Weber Numbers and Wall-Film Retention

Let $d = 2 r_{\text{tip}}$ denote tip bore diameter, $v = Q / (\pi r_{\text{tip}}^2)$ denote mean axial velocity, and $\gamma$ denote liquid–air surface tension. Force-ratio dimensional analysis defines three canonical capillary numbers governing automated liquid transfer:

$$\text{Ca} = \frac{\mu v}{\gamma} \quad \left(\frac{\text{viscous drag}}{\text{surface tension}}\right), \qquad \text{Bo} = \frac{\rho g d^2}{\gamma} \quad \left(\frac{\text{gravity}}{\text{surface tension}}\right), \qquad \text{We} = \frac{\rho v^2 d}{\gamma} \quad \left(\frac{\text{inertia}}{\text{surface tension}}\right)$$

(Some texts define radius-based $\text{Bo}_r = \rho g r_{\text{tip}}^2 / \gamma = \text{Bo}/4$; both are $\ll 1$ in sub-millimeter tips.) At $\text{Ca} \ll 1$, balancing viscous drag against Laplace curvature yields the Landau–Levich–Derjaguin wall-film thickness:

$$\frac{h_{\text{film}}}{r_{\text{tip}}} \approx 1.34\,\text{Ca}^{2/3}$$

Raising dispense speed $v$ or viscosity $\mu$ thickens retained wall film as $(\mu v / \gamma)^{2/3}$, while keeping $\text{We} \lesssim 1\text{–}4$ avoids jet splash and foaming in low-$\gamma$ surfactant buffers ($\gamma \sim 30\text{ mN/m}$ vs. $72\text{ mN/m}$ for water). Young–Laplace capillary pressure $\Delta P_{\text{cap}} = \frac{2\gamma\cos\theta}{r_{\text{tip}}}$ sets equilibrium rise $h_c = \frac{2\gamma\cos\theta}{\rho g r_{\text{tip}}}$; because $\text{Bo} \ll 1$, hanging droplets require touch-off or calibrated blowout rather than gravity detachment.

### Liquid-Class Aspiration-Speed Ceiling Against Cavitation and Air Ingestion

During aspiration, absolute liquid pressure just inside the distal orifice drops below barometric pressure $P_0$ by the sum of hydrostatic column weight and Hagen–Poiseuille viscous suction:

$$P_{\text{orifice}}(Q) = P_0 - \rho g h - \frac{8\mu L_{\text{tip}} Q}{\pi r_{\text{tip}}^4}$$

If $P_{\text{orifice}}$ falls below the solvent vapor pressure $P_{\text{vap}}$ (cavitation threshold) or below the dissolved-gas nucleation / air-seal ingestion floor $P_{\text{vap}} + \Delta P_{\text{margin}}$, vapor bubbles nucleate inside the tip lumen or ambient air leaks past the tip collar, destroying volumetric calibration. Imposing $P_{\text{orifice}}(Q) \ge P_{\text{vap}} + \Delta P_{\text{margin}}$ yields the exact **liquid-class aspiration flow-rate ceiling**:

$$Q_{\max} = \frac{\pi r_{\text{tip}}^4}{8 \mu L_{\text{tip}}}\Big(P_0 - \rho g h - P_{\text{vap}} - \Delta P_{\text{margin}}\Big)$$

Because $Q_{\max} \propto r_{\text{tip}}^4 / \mu$, switching from water ($\mu = 1\text{ mPa}\cdot\text{s}$) to $70\%$ glycerol ($\mu \approx 22\text{ mPa}\cdot\text{s}$) requires cutting aspiration rate by more than $20\times$—or widening the tip bore by $2.2\times$—to stay within the same cavitation margin.

## Quantitative Scaling & Regime Comparison

| Fluid / Tip Regime | Viscosity $\mu$ ($\text{mPa}\cdot\text{s}$) | Typical Dimensionless Scale ($\text{Ca}, \text{Bo}, \text{We}$) | Primary Failure Mechanism | Liquid-Class Control Lever |
| --- | ---: | --- | --- | --- |
| Aqueous saline ($r = 0.30\text{ mm}$, $Q = 100\ \mu\text{L/s}$) | $1.0$ | $\text{Ca} \approx 0.005$, $\text{Bo} \approx 0.05$, $\text{We} \approx 1.0$ | Hanging drop retention ($\text{Bo} \ll 1$) | Well-wall touch-off & light blowout |
| Surfactant buffer (0.1% Tween, $\gamma = 32\text{ mN/m}$) | $1.2$ | $\text{Ca} \approx 0.013$, $\text{We} \approx 2.3$ | Micro-foaming & splash aerosols | Lower dispense $Q$ to keep $\text{We} < 1$ |
| 50% Glycerol ($r = 0.25\text{ mm}$, $Q = 40\ \mu\text{L/s}$) | $6.0\text{–}12.0$ | $\text{Ca} \approx 0.02\text{–}0.05$, $\text{Re} \approx 5\text{–}10$ | Pneumatic lag $\tau_{\text{lag}}$ & thick wall film | Enforce $4\tau_{\text{lag}}$ wait & slow dispense |
| High-viscosity polymer / 80% glycerol | $60.0$ | $\text{Ca} > 0.15$, $\Delta P_{\text{HP}} > 20\text{ kPa}$ | Cavitation / dissolved-gas outgassing | Wide-bore tips ($r^4$ gain) & low $Q_{\max}$ |
| Narrow micro-tip ($r = 0.15\text{ mm}$) | $10.0$ | $R_{\text{hyd}}$ rises $16\times$ vs. $0.30\text{ mm}$ | Extreme suction & multi-second $\tau_{\text{lag}}$ | Avoid small bore for viscous stocks |

## 3. Worked Numerical Example: Synthetic Viscous Channel `SynthVisc-03`

Suppose synthetic channel `SynthVisc-03` aspirates a viscous cryoprotectant mix ($\mu = 12.0\text{ mPa}\cdot\text{s} = 0.0120\text{ Pa}\cdot\text{s}$) at $Q = 40.0\ \mu\text{L/s} = 4.00 \times 10^{-8}\text{ m}^3/\text{s}$ through a tip orifice of length $L_{\text{tip}} = 14.0\text{ mm} = 0.0140\text{ m}$ and inner radius $r_{\text{tip}} = 0.25\text{ mm} = 2.50 \times 10^{-4}\text{ m}$, backed by dead volume $V_d = 250\ \mu\text{L} = 2.50 \times 10^{-7}\text{ m}^3$ at $P_0 = 101325\text{ Pa}$.

1. **Tip hydraulic resistance:**
   $$R_{\text{hyd}} = \frac{8 (0.0120)(0.0140)}{\pi (2.50 \times 10^{-4})^4} = \frac{1.344 \times 10^{-3}}{1.22718 \times 10^{-14}} = 1.0952 \times 10^{11}\text{ Pa}\cdot\text{s/m}^3$$
2. **Hagen-Poiseuille pressure drop:**
   $$\Delta P_{\text{HP}} = (1.0952 \times 10^{11})(4.00 \times 10^{-8}) = 4380.8\text{ Pa}$$
3. **Pneumatic-hydraulic lag time constant:**
   $$C_{\text{air}} = \frac{2.50 \times 10^{-7}}{101325} = 2.4673 \times 10^{-12}\text{ m}^3/\text{Pa}, \qquad \tau_{\text{lag}} = R_{\text{hyd}} C_{\text{air}} = 0.2702\text{ s}$$

Waiting $4\tau_{\text{lag}} = 1.08\text{ s}$ after piston motion completes recovers $1 - e^{-4} = 98.2\%$ of the transient viscous lag; extracting the tip immediately after stroke termination leaves unrecovered deficit and risks pulling an air bubble into the orifice. Checking the dimensionless numbers with $\gamma = 0.065\text{ N/m}$ and $v = 0.2037\text{ m/s}$ confirms $\text{Ca} = (0.0120)(0.2037)/0.065 = 0.0376$, predicting a wall-film ratio $h_{\text{film}}/r_{\text{tip}} \approx 0.15$ unless dispense velocity is further reduced.

## Model Breakdown & Hardware Confounders

Cylindrical Hagen–Poiseuille and Landau–Levich scalings deviate from physical pipettes under five recurring confounders:
- **Non-Newtonian shear thinning:** Concentrated DNA, hydrogels, and antibody stocks follow power-law viscosity $\mu(\dot{\gamma}) = K\dot{\gamma}^{n-1}$ ($n < 1$); wall shear $\dot{\gamma}_w = 4Q/(\pi r_{\text{tip}}^3) > 10^4\text{ s}^{-1}$ lowers apparent viscosity during fast aspiration and rebounds as flow slows.
- **Entrance-length kinetic losses:** In short orifices ($L_{\text{tip}}/d < 0.06\,\text{Re}$), undeveloped entry flow adds a quadratic Hagenbach drop $\Delta P_{\text{ent}} \approx \frac{1}{2} K_{\text{ent}} \rho v^2$ atop viscous drag.
- **Tip-molding burrs:** A $5\%$ orifice constriction from molding flash raises $R_{\text{hyd}}$ by $23\%$ ($0.95^{-4}$) and deflects dispense jets off-axis.
- **Dynamic surfactant depletion:** Rapid meniscus expansion depletes interfacial surfactant near moving contact lines, elevating dynamic surface tension and causing erratic droplet pinch-off.
- **Blowout over-travel vs. aerosols:** Strong post-dispense blowout clears hanging drops but atomizes cross-well aerosols across 384-well openings undetected by volumetric checks.

All equations and parameters above are synthetic instructional models providing non-operational scaling limits only; they establish no proprietary vendor liquid-class recipes, hardware actuation procedures, or clinical protocols.
