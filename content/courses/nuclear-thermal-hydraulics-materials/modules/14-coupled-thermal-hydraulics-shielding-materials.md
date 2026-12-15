# Coupled Thermal-Hydraulic, Shielding, and Fuel-Materials Design Margins

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Six Coupled Algebraic Screening Equations

Engineering feasibility across thermal-hydraulics, radiation shielding, and materials endurance links shared design levers—especially linear heat rate $q'$, mass flux $G$, decay power $\dot{Q}_{\text{dec}}$, shield thickness $(t_1, t_2)$, and fast fluence $\phi_{\text{fast}} t_{\text{yr}}$—into six coupled screening relations:

1. **Channel exit void fraction:** $\alpha_{\text{exit}} = \frac{1}{1 + \frac{1 - x_e}{x_e}\frac{\rho_g}{\rho_f} S}$.
2. **Boiling-crisis margin:** $\text{MDNBR} = \frac{q''_{\text{CHF}}}{q''_{\text{peak}}}$.
3. **Passive natural-circulation decay-heat loop temperature rise:**
   $$\Delta T_{\text{nc}} = \left(\frac{\dot{Q}_{\text{dec}}^2 R_{\text{loop}}}{2 \rho_0^2 \beta g c_p^2 \Delta z_{\text{th}}}\right)^{1/3}.$$
4. **Two-layer fast-neutron shield transmission:** $T_n = \exp\!\left[-(\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2)\right]$.
5. **Fuel centerline temperature (phonon conductivity integral, $f_p = (1 - p)/(1 + 1.5 p)$):**
   $$T_{cl} = \frac{(A + B T_s)\,\exp\!\left(\frac{B q'_{\text{peak}}}{4\pi f_p}\right) - A}{B}.$$
6. **Structural alloy void swelling:** $\frac{\Delta V}{V_0} = \max\!\left[0,\; S_0\,(\bar{\sigma}_D \phi_{\text{fast}} t_{\text{yr}}\,(3.1536 \times 10^7) - \text{dpa}_0)\right]$.

## 2. Tightly Coupled vs. Decoupled Sensitivity Levers

Identifying which design parameters couple multiple domains versus which act independently prevents counterproductive design iterations. Raising peak linear heat rate $q'_{\text{peak}}$ simultaneously raises surface heat flux $q''_{\text{peak}}$ (shrinking $\text{MDNBR}$) and drives exponential growth in fuel centerline temperature $T_{cl}$, while increasing fuel porosity $p$ degrades $f_p$ and amplifies $T_{cl}$ without improving hydraulics. Conversely, thickening the outer hydrogenous shield layer $t_2$ or elevating the passive heat sink $\Delta z_{\text{th}}$ resolves $T_n$ or $\Delta T_{\text{nc}}$ violations with zero penalty to $\text{MDNBR}$, $T_{cl}$, or structural swelling.

## 3. Worked Example: Synthetic Coupled Five-Domain Evaluation

Consider a synthetic concept with $x_e = 0.140$, $\rho_f = 740\text{ kg/m}^3$, $\rho_g = 36\text{ kg/m}^3$, $S = 1.65$, $q''_{\text{peak}} = 1.25\text{ MW/m}^2$, $q''_{\text{CHF}} = 2.25\text{ MW/m}^2$, $\dot{Q}_{\text{dec}} = 12.0\text{ MW}$, $R_{\text{loop}} = 2600\text{ m}^{-4}$, $\rho_0 = 780\text{ kg/m}^3$, $\beta = 1.40 \times 10^{-3}\text{ K}^{-1}$, $c_p = 4500\text{ J/(kg}\cdot\text{K)}$, $\Delta z_{\text{th}} = 8.00\text{ m}$, $\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2 = 10.35$, $A = 0.0420\text{ m}\cdot\text{K/W}$, $B = 2.20 \times 10^{-4}\text{ m/W}$, $T_s = 680\text{ K}$, $q'_{\text{peak}} = 32{,}000\text{ W/m}$, $p = 0.050$ ($f_p = 0.88372$), $\bar{\sigma}_D = 8.50 \times 10^{-22}\text{ cm}^2$, $\phi_{\text{fast}} = 2.60 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$, $t_{\text{yr}} = 3.00\text{ yr}$, $\text{dpa}_0 = 10.0$, and $S_0 = 0.250\%/\text{dpa}$:

- $\alpha_{\text{exit}} = 0.6698$, $\text{MDNBR} = 1.800$, $\Delta T_{\text{nc}} = 51.71\text{ K}$, $T_n = e^{-10.35} = 3.200 \times 10^{-5}$, $T_{cl} = 1450.8\text{ K}$, and $\Delta V/V_0 = 2.727\%$.

## 4. Assumptions and Boundaries

Algebraic screening neglects two-phase flashing inside natural-circulation risers, spatial axial flux coupling between void fraction and power shape, and temperature-dependent cladding creep. All constants are synthetic teaching numbers.
