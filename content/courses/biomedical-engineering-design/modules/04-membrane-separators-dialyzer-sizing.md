# Membrane Separators, Countercurrent Dialyzer $K_o A$, and Hollow-Fiber Sizing

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Countercurrent Mass-Exchanger $K_o A$ and Clearance Effectiveness

Hollow-fiber membrane separators—such as blood oxygenators, plasmapheresis cartridges, and benchtop dialyzers—transfer solute across a semipermeable wall separating blood-side flow $Q_b$ from dialysate flow $Q_d$. Treating overall mass transfer resistance $1/K_o = 1/k_b + 1/k_m + 1/k_d$ across total membrane area $A$ gives the mass-transfer-area product $K_o A$ (in $\text{mL/min}$). Defining the number of transfer units $N_T$ and flow-capacity ratio $C_r$:

$$N_T = \frac{K_o A}{Q_b}, \qquad C_r = \frac{Q_b}{Q_d},$$

integrating differential mass balances along a countercurrent cartridge ($C_r \neq 1$) yields the diffusive extraction effectiveness $\varepsilon$ and solute clearance $Cl$:

$$\varepsilon = \frac{1 - \exp\left[-N_T(1 - C_r)\right]}{1 - C_r\,\exp\left[-N_T(1 - C_r)\right]}, \qquad Cl = Q_b\,\varepsilon.$$

In the balanced-flow limit $C_r \to 1$, L'Hopital's rule gives $\varepsilon = N_T / (1 + N_T)$. Because countercurrent flow preserves a favorable concentration gradient along the entire fiber length, as $N_T \to \infty$ effectiveness approaches $\min(1, 1/C_r)$, whereas cocurrent flow plateaus below $1/(1 + C_r)$.

## 2. Hollow-Fiber Hagen-Poiseuille Hydraulics and Wall Shear

To pack large membrane area $A = 2\pi r_i L N_f$ into a compact housing without excessive pumping pressure drop $\Delta P$, designers bundle $N_f$ parallel cylindrical fibers of inner radius $r_i$ and active length $L$. Under steady, laminar, Newtonian flow of viscosity $\mu$, each fiber carries $Q_b / N_f$, yielding axial pressure drop and wall shear rate $\dot{\gamma}_w$:

$$\Delta P = \frac{8\,\mu\,L\,Q_b}{N_f\,\pi\,r_i^4}, \qquad \dot{\gamma}_w = \frac{4\,Q_b}{N_f\,\pi\,r_i^3}.$$

Notice the extreme sensitivity to inner radius: halving $r_i$ at fixed fiber count increases pressure drop by $16\times$ and wall shear rate by $8\times$. Designers must balance high shear (which reduces concentration-polarization boundary layers) against pressure-drop and shear-stress limits.

## 3. Convective Sieving vs. Diffusive Transport

When transmembrane pressure drives ultrafiltration flux $Q_f$, solute transport reflects both diffusion and convective sieving characterized by the dimensionless sieving coefficient $S_c = C_{\text{filtrate}} / C_{\text{plasma}} \in [0, 1]$. Small solutes exhibit $S_c \approx 1$, whereas larger macromolecules approach $S_c \to 0$ as hydrodynamic radius approaches membrane pore size.

## 4. Worked Example: Synthetic Countercurrent Hollow-Fiber Module

Consider a synthetic countercurrent module with $K_o A = 600\text{ mL/min}$, $Q_b = 300\text{ mL/min}$ ($5.00 \times 10^{-6}\text{ m}^3/\text{s}$), and $Q_d = 600\text{ mL/min}$ across $N_f = 8000$ fibers ($r_i = 100\ \mu\text{m}$, $L = 0.250\text{ m}$, $\mu = 3.00 \times 10^{-3}\text{ Pa}\cdot\text{s}$):

1. **Mass-transfer parameters:** $N_T = 600/300 = 2.00$ and $C_r = 300/600 = 0.500$. Thus $N_T(1 - C_r) = 1.00$, giving:
   $$\varepsilon = \frac{1 - e^{-1.00}}{1 - 0.500\,e^{-1.00}} = \frac{0.63212}{0.81606} = 0.7746, \qquad Cl = 300 \times 0.7746 = 232.4\text{ mL/min}.$$
2. **Fiber pressure drop and wall shear rate:**
   $$\Delta P = \frac{8(3.00 \times 10^{-3})(0.250)(5.00 \times 10^{-6})}{8000\,\pi\,(1.00 \times 10^{-4})^4} = 11.94\text{ kPa}, \qquad \dot{\gamma}_w = \frac{4(5.00 \times 10^{-6})}{8000\,\pi\,(1.00 \times 10^{-4})^3} = 795.8\text{ s}^{-1}.$$

## 5. Model Assumptions and Scope Boundaries

The $K_o A$ effectiveness relation assumes negligible net ultrafiltration ($Q_f \ll Q_b$), uniform fiber flow distribution (zero header maldistribution), and constant Newtonian viscosity $\mu$. Non-Newtonian shear-thinning behavior, protein fouling, and clinical prescription dosing lie outside this idealized engineering sizing framework.
