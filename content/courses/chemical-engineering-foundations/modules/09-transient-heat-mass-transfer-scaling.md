# Transient heat and mass transfer and analogy scaling

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$ and $B$ with no exchanger rating, drying schedule, or plant operating claims.

## 1. Unsteady Transport: Thermal Inertia, Diffusive Penetration, and Analogies

Steady resistance networks assume spatial fields are time-invariant, omitting thermal capacitance, transient concentration fronts, and boundary-layer analogies between heat and mass transfer. Transient transport problems—such as quenching a solid catalyst pellet, short-contact gas–liquid absorption, and scaling convective mass transfer from thermal experiments—require comparing **internal diffusive resistance** against **external convective resistance** and matching dimensionless boundary-layer numbers ($\mathrm{Bi}$, $\mathrm{Fo}$, $\mathrm{Pr}$, $\mathrm{Sc}$, $\mathrm{Le}$, $\mathrm{Nu}$, $\mathrm{Sh}$).

## 2. First-Principles Derivation

### A. Biot Criterion and Lumped-Capacitance Exponential Transient

Consider a solid body of volume $V$, external surface area $A_s$, constant density $\rho$, specific heat $c_p$, thermal conductivity $k$, and thermal diffusivity $\alpha = k / (\rho c_p)$, initially at uniform temperature $T_0$ and immersed at $t = 0$ into a well-mixed fluid at constant $T_\infty$ with convective coefficient $h$. Integrating the 3D heat diffusion equation $\rho c_p \frac{\partial T}{\partial t} = k \nabla^2 T$ over volume $V$ and applying Gauss's divergence theorem with Newton's cooling condition $-k\nabla T \cdot \mathbf{n} = h(T_s - T_\infty)$ on $A_s$ yields:

$$\rho c_p V\,\frac{\mathrm{d}\bar{T}}{\mathrm{d}t} = -h A_s\,(T_s - T_\infty).$$

When can we equate surface temperature $T_s$ to volume-averaged temperature $\bar{T}$? Balancing internal conductive flux $q'' \sim k\,\Delta T_{\text{int}} / L_c$ against external convective flux $q'' \sim h\,\Delta T_{\text{ext}}$ using characteristic length $L_c = V / A_s$ proves the exact physical meaning of the **Biot number**:

$$\frac{\Delta T_{\text{int}}}{\Delta T_{\text{ext}}} \sim \frac{h L_c}{k} \equiv \mathrm{Bi}, \qquad L_c = \frac{V}{A_s} = \begin{cases} L & \text{(slab of thickness } 2L\text{)}, \\ R/2 & \text{(infinite cylinder of radius } R\text{)}, \\ R/3 & \text{(sphere of radius } R\text{)}. \end{cases}$$

When $\mathrm{Bi} < 0.1$, internal spatial temperature variation stays under roughly $5\%$ of the fluid–solid driving force, so $T_s \approx \bar{T} \approx T(t)$. Defining dimensionless excess temperature $\theta(t) = (T(t) - T_\infty)/(T_0 - T_\infty)$ and **Fourier number** $\mathrm{Fo} = \alpha t / L_c^2$, the dimensionless product satisfies

$$\mathrm{Bi}\cdot\mathrm{Fo} = \left(\frac{h L_c}{k}\right)\left(\frac{k\,t}{\rho c_p L_c^2}\right) = \frac{h A_s\,t}{\rho V c_p} = \frac{t}{\tau_{\text{th}}}.$$

Separating and integrating $\frac{\mathrm{d}\theta}{\mathrm{d}t} = -\frac{\theta}{\tau_{\text{th}}}$ from $\theta(0) = 1$ proves the **lumped-capacitance decay law**:

$$\theta(t) = \frac{T(t) - T_\infty}{T_0 - T_\infty} = \exp\!\left(-\mathrm{Bi}\cdot\mathrm{Fo}\right) \implies T(t) = T_\infty + (T_0 - T_\infty)\exp\!\left(-\mathrm{Bi}\cdot\mathrm{Fo}\right).$$

### B. Semi-Infinite Fickian Similarity Solution and Higbie Penetration Theory

When $\mathrm{Bi} \ge 0.1$—or when generic solute $A$ diffuses into a thick stagnant liquid layer ($x \ge 0$, constant diffusivity $D_{AB}$, initial concentration $C_{A,0}$, sudden surface concentration $C_{A,s}$ for $t > 0$)—internal spatial gradients govern transport via 1D Fick's second law:

$$\frac{\partial C_A}{\partial t} = D_{AB}\,\frac{\partial^2 C_A}{\partial x^2}, \qquad C_A(x, 0) = C_{A,0}, \quad C_A(0, t) = C_{A,s}, \quad C_A(\infty, t) = C_{A,0}.$$

Introducing the dimensionless **Boltzmann similarity variable** $\eta = \frac{x}{2\sqrt{D_{AB} t}}$ and normalized concentration $\Theta(\eta) = \frac{C_A(x, t) - C_{A,s}}{C_{A,0} - C_{A,s}}$ transforms the PDE into an exact linear ODE:

$$\frac{\partial \Theta}{\partial t} = -\frac{\eta}{2 t}\Theta', \quad \frac{\partial^2 \Theta}{\partial x^2} = \frac{1}{4 D_{AB} t}\Theta'' \implies \Theta''(\eta) + 2\eta\,\Theta'(\eta) = 0.$$

Integrating twice with $\Theta(0) = 0$ and $\Theta(\infty) = 1$ yields the error-function profile:

$$\Theta(x, t) = \operatorname{erf}\!\left(\frac{x}{2\sqrt{D_{AB} t}}\right) = \frac{2}{\sqrt{\pi}}\int_{0}^{\eta} e^{-u^2}\,\mathrm{d}u.$$

Evaluating the instantaneous interfacial molar flux $N_{A,s}(t) = -D_{AB}\left.\frac{\partial C_A}{\partial x}\right|_{x=0}$ using $\left.\frac{\mathrm{d}\,\operatorname{erf}(\eta)}{\mathrm{d}\eta}\right|_{\eta = 0} = \frac{2}{\sqrt{\pi}}$ proves the $t^{-1/2}$ flux decay and penetration-depth scaling $\delta_p = \sqrt{\pi D_{AB} t} \propto \sqrt{D_{AB} t}$:

$$N_{A,s}(t) = (C_{A,s} - C_{A,0})\sqrt{\frac{D_{AB}}{\pi t}} \implies k_c(t) = \sqrt{\frac{D_{AB}}{\pi t}}.$$

In **Higbie penetration theory**, fresh fluid elements contact the interface for uniform exposure time $t_c$. Averaging the instantaneous flux over $0 \le t \le t_c$ integrates $t^{-1/2}$ analytically to produce the exact factor-of-2 time-averaged mass-transfer coefficient:

$$\bar{k}_c = \frac{1}{t_c}\int_{0}^{t_c} \sqrt{\frac{D_{AB}}{\pi t}}\,\mathrm{d}t = \frac{1}{t_c}\sqrt{\frac{D_{AB}}{\pi}}\left[2\sqrt{t}\right]_{0}^{t_c} = 2\sqrt{\frac{D_{AB}}{\pi t_c}}.$$

Notice that penetration theory predicts $\bar{k}_c \propto D_{AB}^{1/2}$ (contrasting with stagnant film theory $k_c = D_{AB}/\delta \propto D_{AB}^{1.0}$), and doubling diffusive penetration depth $\delta \sim \sqrt{D_{AB} t}$ requires quadrupling contact time $t$.

### C. Chilton–Colburn Boundary-Layer Analogy and Lewis Scaling

In dilute forced convection over matching geometries at matching Reynolds number $\mathrm{Re} = v L / \nu$, the dimensionless thermal and species boundary-layer equations share identical differential form when Prandtl number $\mathrm{Pr} = \nu / \alpha$ replaces Schmidt number $\mathrm{Sc} = \nu / D_{AB}$. For laminar flat-plate or turbulent pipe boundary layers, hydrodynamic-to-thermal and hydrodynamic-to-concentration thickness ratios scale as $\delta/\delta_t \approx \mathrm{Pr}^{1/3}$ and $\delta/\delta_c \approx \mathrm{Sc}^{1/3}$, motivating the **Chilton–Colburn $j$-factor analogy**:

$$j_H = \mathrm{St}_H\,\mathrm{Pr}^{2/3} = \frac{\mathrm{Nu}}{\mathrm{Re}\,\mathrm{Pr}^{1/3}} = j_D = \mathrm{St}_D\,\mathrm{Sc}^{2/3} = \frac{\mathrm{Sh}}{\mathrm{Re}\,\mathrm{Sc}^{1/3}},$$

valid inside bounded ranges ($0.6 < \mathrm{Pr} < 60$, $0.6 < \mathrm{Sc} < 3000$). At matched geometry and $\mathrm{Re}$, canceling $\mathrm{Re}$ yields the Nusselt–Sherwood and Lewis-number ($\mathrm{Le} = \mathrm{Sc}/\mathrm{Pr} = \alpha/D_{AB}$) transfer laws:

$$\frac{\mathrm{Sh}}{\mathrm{Sc}^{1/3}} = \frac{\mathrm{Nu}}{\mathrm{Pr}^{1/3}} \implies \mathrm{Sh} = \mathrm{Nu}\left(\frac{\mathrm{Sc}}{\mathrm{Pr}}\right)^{1/3} = \mathrm{Nu}\,\mathrm{Le}^{1/3}, \qquad k_c = \frac{\mathrm{Sh}\,D_{AB}}{L}, \qquad \frac{h}{k_c} = \rho c_p\,\mathrm{Le}^{2/3}.$$

## 3. Quantitative Scaling and Regime Comparison

| Transient / Convective Regime | Dimensionless Criterion | Governing Analytical Law | Physical Dominance | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Lumped capacitance | $\mathrm{Bi} = \frac{h L_c}{k} < 0.1$ | $\theta(t) = \exp(-\mathrm{Bi}\cdot\mathrm{Fo})$ | Surface convection controls; internal $T$ nearly uniform | Using radius $R$ instead of $L_c = R/3$ for spheres |
| Short-time penetration | $\mathrm{Fo} = \frac{\alpha t}{L_c^2}$ or $\frac{D_{AB} t}{L_c^2} < 0.05$ | $\Theta = \operatorname{erf}\!\left(\frac{x}{2\sqrt{D_{AB}t}}\right)$; $\bar{k}_c = 2\sqrt{\frac{D_{AB}}{\pi t_c}}$ | Semi-infinite boundary front; core untouched | Dropping factor 2 in Higbie average or scaling $\delta \propto t$ |
| Long-time finite body | $\mathrm{Bi} \ge 0.1$, $\mathrm{Fo} > 0.2$ | Single leading eigenmode $\theta \approx C_1 e^{-\lambda_1^2 \mathrm{Fo}}$ | Internal diffusion controls core equilibration | Applying lumped exponential decay when $\mathrm{Bi} \gg 0.1$ |
| Dilute forced-convection analogy | Matched $\mathrm{Re}$, $0.6 < \mathrm{Pr} < 60$, $0.6 < \mathrm{Sc} < 3000$ | $\mathrm{Sh} = \mathrm{Nu}(\mathrm{Sc}/\mathrm{Pr})^{1/3}$; $k_c = \mathrm{Sh} D_{AB}/L$ | Similar momentum/thermal/species boundary layers | Using linear $\mathrm{Sc}/\mathrm{Pr}$ instead of cube-root $(\mathrm{Sc}/\mathrm{Pr})^{1/3}$ |
| High-flux / reacting mass transfer | High mass-transfer driving force or $\mathrm{Da}_{\text{film}} \gtrsim 1$ | Blowing/suction factor + enhancement factor $E > 1$ | Bulk convective drift or reaction alters gradient | Applying dilute Chilton–Colburn without flux correction |

## 4. Worked Examples

### Example A: Lumped Sphere Transient and Chilton–Colburn Mass Transfer

1. **Biot and lumped temperature:** A synthetic sphere ($R = 0.03\text{ m}$) has $L_c = R/3 = 0.01\text{ m}$. With $h = 25\text{ W/(m}^2\cdot\text{K)}$ and $k = 5.0\text{ W/(m}\cdot\text{K)}$, $\mathrm{Bi} = 25(0.01)/5.0 = 0.05 < 0.1$. Cooling from $T_0 = 400\text{ K}$ in fluid $T_\infty = 300\text{ K}$ to $\mathrm{Fo} = 10$ gives
   $$T(t) = 300 + (400 - 300)\exp(-0.05 \times 10) = 300 + 100\,e^{-0.50} \approx 360.6531\text{ K}.$$
2. **Sherwood analogy:** Matched forced convection with $\mathrm{Nu} = 60$, $\mathrm{Pr} = 0.729$ ($\mathrm{Pr}^{1/3} = 0.90$), $\mathrm{Sc} = 1.728$ ($\mathrm{Sc}^{1/3} = 1.20$), $D_{AB} = 2.0 \times 10^{-5}\text{ m}^2/\text{s}$, and $L = 0.08\text{ m}$ yields
   $$\mathrm{Sh} = 60 \times \frac{1.20}{0.90} = 80, \qquad k_c = \frac{80 \times 2.0 \times 10^{-5}}{0.08} = 0.020\text{ m/s} = 20\text{ mm/s}.$$

### Example B: Higbie Penetration Time-Averaged Mass-Transfer Coefficient

Consider dilute gas–liquid contact of fictional solute $A$ into a stagnant liquid film with diffusivity $D_{AB} = 4.0 \times 10^{-9}\text{ m}^2/\text{s}$ and surface exposure time $t_c = 0.25\text{ s}$. Applying the integrated Higbie penetration formula:

$$\bar{k}_c = 2\sqrt{\frac{4.0 \times 10^{-9}}{\pi \times 0.25}} = 2\sqrt{\frac{1.6 \times 10^{-8}}{\pi}} \approx 1.42730 \times 10^{-4}\text{ m/s} = 0.142730\text{ mm/s}.$$

Evaluating instantaneous $k_c(t_c)$ without integrating from $0$ to $t_c$ drops the factor of $2$ and understates average mass transfer by exactly $50\%$ ($0.071365\text{ mm/s}$).

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Transient conduction, penetration, and analogy models break down under five physical confounders:
1. **Finite-thickness breakthrough ($\mathrm{Fo}_m \gtrsim 0.05$):** Once the diffusive front hits the far wall or symmetry center, semi-infinite $\operatorname{erf}(\eta)$ and Higbie $t^{-1/2}$ laws overpredict flux.
2. **Internal heat generation or endothermic/exothermic reaction:** Volumetric heat release inside a pellet creates internal temperature peaks even at small $\mathrm{Bi}$, invalidating isothermal lumped decay.
3. **Radiation and temperature-varying $h(T)$:** At high temperatures, nonlinear radiative loss $q_{\text{rad}}'' \propto (T_s^4 - T_{\text{surr}}^4)$ makes $\mathrm{Bi}$ time-dependent and breaks single-exponential decay.
4. **Form drag and opposing buoyancy:** On bluff bodies or rough walls, pressure drag contributes to $f_D$ without an analogous heat or mass transport mechanism, breaking the friction analogy ($j_H \ne f_F/2$) even where $j_H \approx j_D$ still holds; natural convection with coupled thermal–solutal buoyancy also breaks forced-convection scaling.
5. **High-flux Stefan drift:** Concentrated evaporation or absorption generates normal interfacial convection that thickens or thins the boundary layer beyond dilute Chilton–Colburn predictions.

This original text belongs to an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A and B do not identify real chemicals. Worked precision supports reproducible calculations, not physical accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
