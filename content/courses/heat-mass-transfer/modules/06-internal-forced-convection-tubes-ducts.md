# Internal Forced Convection in Tubes and Noncircular Ducts

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hydraulic piping code or reactor subchannel licensing claims.

## 1. Entrance Lengths, Bulk Mean Temperature, and Energy Balance

Inside a pipe of diameter $D$ and mean velocity $u_m$, wall shear layers grow inward until merging at the hydrodynamic entry length $x_{fd,h}$: roughly $x_{fd,h}/D \approx 0.05\,Re_D$ for laminar flow ($Re_D < 2300$) and $x_{fd,h}/D \approx 10$ for turbulent flow. Similarly, the thermal entry length $x_{fd,t} \approx 0.05\,Re_D\,Pr\,D$ in laminar flow scales with $Pr$. Because no unbounded free stream exists internally, convection is referenced to the mass-flow-weighted **bulk mean temperature** $T_m(x)$:

$$q''_s(x) = h(x)\left(T_s(x) - T_m(x)\right), \qquad \dot{m}c_p\,dT_m = q''_s(x)\,P\,dx,$$

where $P = \pi D$ is the heated perimeter. Two canonical thermal boundary conditions govern tube heating:
1. **Constant surface heat flux ($q''_s = \text{const}$):** $T_m(x)$ rises linearly along $x$: $T_m(x) = T_{m,i} + \frac{q''_s P x}{\dot{m}c_p}$. In fully developed laminar flow, $T_s(x) - T_m(x)$ becomes constant and $Nu_D = 4.364$.
2. **Constant surface temperature ($T_s = \text{const}$):** the temperature difference $\Delta T(x) = T_s - T_m(x)$ decays exponentially toward the outlet:
   $$\frac{T_s - T_{m,o}}{T_s - T_{m,i}} = \exp\left(-\frac{\bar{h} A_s}{\dot{m}c_p}\right), \qquad q = \dot{m}c_p(T_{m,o} - T_{m,i}) = \bar{h} A_s \Delta T_{\text{lm}},$$
   with fully developed laminar $Nu_D = 3.657$.

## 2. Turbulent Internal Correlations and Hydraulic Diameter

For fully developed turbulent flow ($Re_D \ge 10^4$, $0.6 \le Pr \le 160$, $L/D \ge 10$) with moderate property variations, the **Dittus–Boelter correlation** provides a standard baseline:

$$Nu_D = 0.023\,Re_D^{4/5}\,Pr^n, \qquad n = \begin{cases} 0.4 & (T_s > T_m,\text{ heating}), \\ 0.3 & (T_s < T_m,\text{ cooling}). \end{cases}$$

Across the transitional and turbulent regime ($3000 \le Re_D \le 5 \times 10^6$, $0.5 \le Pr \le 2000$), **Gnielinski's correlation** ties heat transfer directly to the Darcy friction factor $f$:

$$Nu_D = \frac{(f/8)(Re_D - 1000)\,Pr}{1 + 12.7\,(f/8)^{1/2}\,(Pr^{2/3} - 1)}.$$

For noncircular ducts (rectangular channels, annuli), turbulent correlations substitute the **hydraulic diameter** $D_h = 4 A_c / P_w$, where $A_c$ is flow cross-sectional area and $P_w$ is wetted perimeter (whereas laminar $Nu_{D_h}$ depends strongly on cross-sectional aspect ratio).

## 3. Worked Example: Constant-Heat-Flux vs. Constant-Wall-Temperature Tube

Consider fluid ($\dot{m} = 0.120\text{ kg/s}$, $c_p = 4180\text{ J}/(\text{kg}\cdot\text{K})$, $k_f = 0.620\text{ W}/(\text{m}\cdot\text{K})$, $\mu = 6.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Pr = 4.045$) entering a smooth circular tube ($D = 0.020\text{ m}$, $L = 3.00\text{ m}$) at $T_{m,i} = 310.0\text{ K}$:
- Reynolds number: $Re_D = \frac{4\dot{m}}{\pi D \mu} = \frac{4(0.120)}{\pi(0.020)(6.00 \times 10^{-4})} = 12{,}732 > 10^4$ (turbulent).
- Under heating ($n = 0.4$), Dittus–Boelter gives $Nu_D = 0.023\,(12{,}732)^{0.8}\,(4.045)^{0.4} = 77.26$, so $h = \frac{77.26 \times 0.620}{0.020} = 2395\text{ W}/(\text{m}^2\cdot\text{K})$.
- If the tube wall is held isothermal at $T_s = 360.0\text{ K}$ ($A_s = \pi D L = 0.1885\text{ m}^2$), $\frac{h A_s}{\dot{m} c_p} = \frac{2395 \times 0.1885}{0.120 \times 4180} = 0.9000$.
- Outlet bulk temperature: $T_{m,o} = 360.0 - 50.0\exp(-0.9000) = 339.67\text{ K}$, delivering $q = 0.120(4180)(339.67 - 310.0) = 14{,}882\text{ W}$.

## 4. Model Assumptions and Scope Boundaries

Fully developed internal correlations neglect axial wall conduction, entrance-region enhancement ($L/D < 10$), wall roughness deviations beyond smooth-tube $f$, and strong radial viscosity distortion. Synthetic pedagogical models only.
