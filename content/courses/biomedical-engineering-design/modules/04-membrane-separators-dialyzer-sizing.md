# Membrane Separators, Countercurrent Dialyzer $K_o A$, and Hollow-Fiber Sizing

**Course:** Biomedical Engineering Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Overall Mass-Transfer Resistance and Hollow-Fiber Geometry

Hollow-fiber membrane separators—including benchtop hemodialyzers, plasmapheresis cartridges, and microfluidic gas-exchange modules—transfer dissolved solutes across a thin semipermeable wall separating blood-side flow $Q_B$ from sweep or dialysate flow $Q_D$. Solute molecules traverse three resistances in series: the luminal blood boundary layer ($1/k_B$), the porous polymer membrane wall ($1/k_m$), and the shell-side dialysate boundary layer ($1/k_D$):

$$\frac{1}{K_o} = \frac{1}{k_B} + \frac{1}{k_m} + \frac{1}{k_D}, \qquad K_o A = K_o\,(2\pi r_i L N_f),$$

where $K_o$ is the overall mass-transfer coefficient ($\text{m/s}$), $A$ is total active interfacial area across $N_f$ parallel fibers of inner radius $r_i$ and active length $L$, and the mass-transfer-area product $K_o A$ carries volumetric flow units ($\text{mL/min}$ or $\text{m}^3/\text{s}$). Defining the dimensionless **number of transfer units** $N_T$ and **flow-capacity ratio** $Z$ (equivalently $C_r$):

$$N_T = \frac{K_o A}{Q_B}, \qquad Z = C_r = \frac{Q_B}{Q_D},$$

characterizes how strongly membrane diffusive conductance competes against blood-side convective throughput and dialysate sweep capacity.

## 2. First-Principles Derivation: Michaels Countercurrent Clearance, Sieving Coupling, and Poiseuille Hydraulics

### 2.1 Countercurrent Mass-Balance ODEs and Michaels' Dialyzer Clearance Formula

Consider a steady-state, purely diffusive countercurrent hollow-fiber cartridge with negligible net ultrafiltration ($Q_f \ll Q_B$), fresh inlet dialysate ($C_{D,\text{in}} = 0$ at $a = A$), and blood entering at $a = 0$ with inlet concentration $C_{B,\text{in}}$. Let $a \in [0, A]$ measure cumulative membrane area in the direction of blood flow. Across a differential area element $da$, solute leaving the blood equals solute entering the counterflowing dialysate:

$$Q_B\frac{d C_B}{da} = -K_o\,(C_B - C_D), \qquad Q_D\frac{d C_D}{da} = -K_o\,(C_B - C_D).$$

Notice why both derivatives carry a negative sign: blood flows in the $+a$ direction and *loses* solute ($\frac{dC_B}{da} < 0$), whereas dialysate flows in the $-a$ direction and *gains* solute as it moves toward $a = 0$, so $C_D(a)$ also decreases with increasing $a$ ($\frac{dC_D}{da} < 0$). Dividing the first equation by $Q_B$, the second by $Q_D$, and subtracting yields a single linear first-order ODE for the local transmembrane driving force $\Delta C(a) = C_B(a) - C_D(a)$:

$$\frac{d(\Delta C)}{da} = \frac{dC_B}{da} - \frac{dC_D}{da} = -K_o\left(\frac{1}{Q_B} - \frac{1}{Q_D}\right)\Delta C = -\frac{K_o}{Q_B}(1 - Z)\,\Delta C.$$

Separating variables and integrating from $a = 0$ to $a = A$ gives the exponential driving-force ratio:

$$\frac{\Delta C(A)}{\Delta C(0)} = \frac{C_{B,\text{out}} - C_{D,\text{in}}}{C_{B,\text{in}} - C_{D,\text{out}}} = \exp\!\left[-N_T(1 - Z)\right].$$

From global solute conservation across the entire module with $C_{D,\text{in}} = 0$, solute removed from blood equals solute carried away by outlet dialysate: $Q_B(C_{B,\text{in}} - C_{B,\text{out}}) = Q_D C_{D,\text{out}} \implies C_{D,\text{out}} = Z\,(C_{B,\text{in}} - C_{B,\text{out}})$. Defining the solute extraction effectiveness $\varepsilon = \frac{C_{B,\text{in}} - C_{B,\text{out}}}{C_{B,\text{in}}}$ and volumetric clearance $K = Cl = Q_B\,\varepsilon$, we substitute $C_{B,\text{out}} = C_{B,\text{in}}(1 - \varepsilon)$ and $C_{D,\text{out}} = Z\,\varepsilon\,C_{B,\text{in}}$ into the integrated ratio:

$$\frac{1 - \varepsilon}{1 - Z\,\varepsilon} = e^{-N_T(1 - Z)}.$$

Solving linearly for $\varepsilon$ yields **Michaels' countercurrent clearance equation** (written in both positive- and negative-exponent algebraic forms):

$$K = Cl = Q_B\,\frac{1 - e^{-N_T(1 - Z)}}{1 - Z\,e^{-N_T(1 - Z)}} = Q_B\,\frac{e^{N_T(1 - Z)} - 1}{e^{N_T(1 - Z)} - Z} \qquad (Z \neq 1).$$

When flows are balanced ($Z \to 1$), applying L'Hôpital's rule to $\frac{e^{N_T(1-Z)} - 1}{e^{N_T(1-Z)} - Z}$ with respect to $Z$ gives:

$$\lim_{Z \to 1} \varepsilon = \frac{-N_T}{-N_T - 1} = \frac{N_T}{1 + N_T}, \qquad K_{Z=1} = Q_B\frac{N_T}{1 + N_T}.$$

By contrast, reversing the dialysate flow to **cocurrent** flips the sign of $Q_D\frac{dC_D}{da}$, yielding $\frac{d(\Delta C)}{da} = -\frac{K_o}{Q_B}(1 + Z)\Delta C$ and cocurrent effectiveness $\varepsilon_{\text{co}} = \frac{1 - e^{-N_T(1 + Z)}}{1 + Z}$. As $N_T \to \infty$, cocurrent flow asymptotically stalls at $\frac{1}{1 + Z}$ because outlet concentrations equilibrate, whereas countercurrent flow achieves $\min(1,\,1/Z)$, extracting up to $100\%$ of blood-side solute whenever $Q_D \ge Q_B$.

### 2.2 Ultrafiltration Sieving Coefficient and Convective-Diffusive Coupling

When a transmembrane pressure gradient $\Delta P_{\text{TM}}$ drives bulk solvent ultrafiltration $Q_f$ across the membrane, solute flux combines Fickian diffusion and hindered convection via the Kedem–Katchalsky relation $J_s = K_o\Delta C + S_c J_v \bar{C}$, where $J_v = Q_f / A$ is filtration velocity and the dimensionless **sieving coefficient** $S_c = 1 - \sigma_f = C_{\text{filtrate}} / C_{\text{plasma}} \in [0, 1]$ measures convective pore passage ($\sigma_f$ is the Staverman reflection coefficient). Small solutes (e.g., urea) exhibit $S_c \approx 1$, whereas macromolecules approaching membrane pore radius drop sharply toward $S_c \to 0$.

Crucially, total clearance under simultaneous diffusion and ultrafiltration is *less* than the naive sum $K_{\text{diff}} + Q_f S_c$, because convective removal lowers the luminal concentration driving diffusion along the fiber. First-order convective-diffusive perturbation (Villarroel–Jaffrin approximation for $Q_f \ll Q_B$) shows that convective flux only acts on the unextracted fraction $(1 - K_{\text{diff}}/Q_B)$:

$$K_{\text{tot}} \approx K_{\text{diff}} + Q_f\,S_c\left(1 - \frac{K_{\text{diff}}}{Q_B}\right).$$

Thus for small high-diffusivity solutes where $K_{\text{diff}}/Q_B \to 0.85$, ultrafiltration adds very little incremental clearance ($0.15\,Q_f S_c$), whereas for large middle-molecular solutes with tiny $K_o A$ ($K_{\text{diff}}/Q_B \ll 1$), convective sieving $Q_f S_c$ dominates total solute transport.

### 2.3 Blood-Side Hagen–Poiseuille Pressure Drop and Wall Shear Rate

Inside each cylindrical hollow fiber of inner radius $r_i$ and length $L$, steady fully developed laminar flow of a Newtonian fluid (viscosity $\mu$) balances axial pressure gradient $-\Delta P / L$ against viscous shear stress $\tau_{rz} = -\mu\frac{du}{dr}$:

$$\frac{1}{r}\frac{d}{dr}\left(r\mu\frac{du}{dr}\right) = -\frac{\Delta P}{L}.$$

Integrating twice with centerline symmetry $\left.\frac{du}{dr}\right|_{r=0} = 0$ and no-slip wall boundary condition $u(r_i) = 0$ yields the parabolic velocity profile $u(r) = \frac{\Delta P}{4\mu L}(r_i^2 - r^2)$. Integrating $2\pi r\,u(r)\,dr$ from $0$ to $r_i$ gives single-fiber flow $q_f = \frac{\pi r_i^4 \Delta P}{8\mu L}$. Distributing total blood flow $Q_B$ uniformly across $N_f$ parallel fibers ($q_f = Q_B / N_f$) establishes the bundle **axial pressure drop** and **wall shear rate** $\dot{\gamma}_w = -\left.\frac{du}{dr}\right|_{r_i}$:

$$\Delta P = \frac{8\,\mu\,L\,Q_B}{N_f\,\pi\,r_i^4}, \qquad \dot{\gamma}_w = \frac{r_i\,\Delta P}{2\,\mu\,L} = \frac{4\,Q_B}{N_f\,\pi\,r_i^3}, \qquad \tau_w = \mu\,\dot{\gamma}_w.$$

Notice the severe geometric coupling: holding fiber count $N_f$ fixed and halving $r_i$ raises $\Delta P$ by $2^4 = 16\times$ and wall shear $\dot{\gamma}_w$ by $2^3 = 8\times$. Meanwhile, holding total membrane area $A = 2\pi r_i L N_f$ and cartridge volume constant requires trading smaller $r_i$ (higher area-to-volume packing density and thinner boundary layers) against pressure-drop and shear-stress ceilings.

## 3. Quantitative Scaling & Regime Comparison Table

| Separator Operating Regime | Dimensionless / Scaling Group | Asymptotic Clearance or Hydraulic Law | Design Validity Bound | Primary Engineering Failure Mode |
| --- | --- | --- | --- | --- |
| Diffusion-limited (low $N_T$) | $N_T = K_o A / Q_B \ll 1$ | $K \approx K_o A$ (flow-independent) | $N_T \lesssim 0.2$ | Raising $Q_B$ or $Q_D$ fails to increase clearance |
| Flow-limited countercurrent | $N_T \gg 1$, $Z = Q_B/Q_D < 1$ | $K \to Q_B$ ($\varepsilon \to 1$) | $N_T \gtrsim 3$, $Z < 1$ | Adding membrane area yields diminishing returns |
| Balanced countercurrent | $Z = 1$ ($Q_B = Q_D$) | $\varepsilon = \frac{N_T}{1 + N_T}$ | $Q_B = Q_D$, $Q_f \ll Q_B$ | Direct $Z=1$ substitution produces $0/0$ singularity |
| Convective middle-molecule | Membrane Péclet $\mathrm{Pe}_m = \frac{J_v S_c}{K_o}$ | $K_{\text{tot}} \approx K_{\text{diff}} + Q_f S_c(1 - K_{\text{diff}}/Q_B)$ | $\mathrm{Pe}_m \gtrsim 1$, no gel polarization | Protein fouling drops $S_c$ and elevates $\Delta P_{\text{TM}}$ |
| Fiber-bundle laminar flow | Radius scaling $r_i^{-4}$ and $r_i^{-3}$ | $\Delta P \propto \frac{\mu L Q_B}{N_f r_i^4}$, $\dot{\gamma}_w \propto \frac{Q_B}{N_f r_i^3}$ | $\mathrm{Re} = \frac{2\rho \bar{v} r_i}{\mu} \ll 2100$ | Excessive shear stress or axial drop triggers backfiltration |

## 4. Worked Example: Synthetic Countercurrent Hollow-Fiber Module

Evaluate a synthetic countercurrent hollow-fiber module with $K_o A = 600\text{ mL/min}$, blood flow $Q_B = 300\text{ mL/min}$ ($5.00 \times 10^{-6}\text{ m}^3/\text{s}$), and dialysate flow $Q_D = 600\text{ mL/min}$ across $N_f = 8000$ parallel fibers ($r_i = 100\ \mu\text{m}$, $L = 0.250\text{ m}$, $\mu = 3.00 \times 10^{-3}\text{ Pa}\cdot\text{s}$):

1. **Countercurrent vs. cocurrent diffusive clearance:** Here $N_T = 600/300 = 2.00$, $Z = 300/600 = 0.500$, and $N_T(1 - Z) = 1.00$:
   $$\varepsilon = \frac{e^{1.00} - 1}{e^{1.00} - 0.500} = \frac{1.71828}{2.21828} = 0.77460, \qquad K_{\text{diff}} = 300 \times 0.77460 = 232.4\text{ mL/min}.$$
   By comparison, a cocurrent module with identical $K_o A$ and flows yields only $\varepsilon_{\text{co}} = \frac{1 - e^{-3.00}}{1.500} = 0.6335$ ($K_{\text{co}} = 190.0\text{ mL/min}$)—an $18.2\%$ drop in separation efficiency purely from flow configuration.
2. **Ultrafiltration coupling check:** Adding net ultrafiltration $Q_f = 15.0\text{ mL/min}$ for a solute with $S_c = 0.900$ adds only $15.0(0.900)(1 - 0.77460) = 3.04\text{ mL/min}$ rather than $13.5\text{ mL/min}$, bringing total clearance to $K_{\text{tot}} = 235.4\text{ mL/min}$.
3. **Blood-side axial pressure drop and wall shear:**
   $$\Delta P = \frac{8(3.00 \times 10^{-3})(0.250)(5.00 \times 10^{-6})}{8000\,\pi\,(1.00 \times 10^{-4})^4} = 11.94\text{ kPa}, \qquad \dot{\gamma}_w = \frac{4(5.00 \times 10^{-6})}{8000\,\pi\,(1.00 \times 10^{-4})^3} = 795.8\text{ s}^{-1},$$
   corresponding to a laminar wall shear stress $\tau_w = \mu\dot{\gamma}_w = 2.387\text{ Pa}$.

## 5. Model Breakdown & Engineering Confounders

1. **Shell-side channeling and header maldistribution:** Michaels' 1D equation assumes uniform dialysate perfusion around every fiber; in densely packed bundles, dialysate bypasses the core via outer perimeter channels, reducing effective $K_o A$ by $20\text{–}40\%$ unless spacer yarns or baffles homogenize shell flow.
2. **Concentration polarization and protein fouling:** Under high ultrafiltration flux $J_v$, rejected proteins accumulate in a boundary layer along the inner wall, lowering effective hydraulic permeability and reducing middle-molecule sieving $S_c$ over operating duration.
3. **Internal backfiltration along fiber length:** When blood-side axial drop $\Delta P$ is large relative to mean transmembrane pressure, local pressure near the venous outlet can dip below dialysate pressure, driving reverse fluid flux from shell to lumen.
4. **Non-Newtonian blood rheology and Fahraeus–Lindqvist effect:** Whole blood exhibits shear-thinning viscosity (Casson rheology) and red-cell radial migration in micro-lumens ($2r_i \lesssim 300\ \mu\text{m}$), causing apparent viscosity $\mu_{\text{app}}$ to vary with hematocrit and wall shear rate.

All hydraulic and mass-transfer examples in this module are idealized synthetic engineering sizing models and exclude clinical dialysis therapy prescriptions, patient clearance dosing, or medical-device regulatory clearance.
