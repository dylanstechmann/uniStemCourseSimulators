# Primary Harvest II: Depth Filtration, Cake Resistance, and $V_{\max}$ Capacity Sizing

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational GMP procedure claims.

## 1. Darcy Cake Filtration vs. Gradual Pore Blocking

Depth filters polish centrate (or clarify low-solids harvests directly) through tortuous cellulose/diatomaceous-earth matrices with cationic charge aids that capture sub-micron debris, DNA, and colloidal particulates. Two classical constant-pressure ($\Delta P = \text{const}$) filtration mechanisms govern flux decay $J(t) = \frac{1}{A}\frac{dV}{dt}$:

1. **Incompressible Cake Filtration (Ruth Equation):** Solids deposit on the surface, adding cake resistance $\alpha c_s (V/A)$ in series with clean medium resistance $R_m$:
   $$\frac{t}{V/A} = \frac{\mu\,R_m}{\Delta P} + \frac{\mu\,\alpha\,c_s}{2\,\Delta P}\,\left(\frac{V}{A}\right).$$
   Plotting $t/V$ versus cumulative volume $V$ yields a straight line with slope proportional to specific cake resistance $\alpha$ [$\text{m/kg}$].
2. **Gradual Pore Blocking ($V_{\max}$ Model):** Fine particles constrict internal pore throats progressively. Integrating standard blocking kinetics at constant $\Delta P$ yields a linear relation between $t/V$ and **elapsed time** $t$:
   $$\frac{t}{V} = \frac{1}{Q_0} + \frac{t}{V_{\max}} \iff V(t) = \frac{Q_0\,t}{1 + Q_0\,t/V_{\max}},$$
   where $Q_0 = J_0 A$ is initial clean flow rate and $V_{\max}$ is the asymptotic throughput capacity as $t \to \infty$. Normalizing by bench test area $A_{\text{test}}$ defines specific volumetric capacity $v_{\max} = V_{\max}/A_{\text{test}}$ [$\text{L/m}^2$].

## 2. Finite-Time Area Sizing with $V_{\max}$ and Safety Margin

When sizing a plant depth-filter bank of area $A$ to process batch volume $V_{\text{batch}}$ within a maximum allowable filtration duration $t_b$ at fixed $\Delta P$, substituting $Q_0 = J_0 A$ and $V_{\max} = v_{\max} A$ into the $V_{\max}$ equation gives:

$$\frac{t_b}{V_{\text{batch}}} = \frac{1}{J_0\,A} + \frac{t_b}{v_{\max}\,A} \implies A_{\min} = \frac{V_{\text{batch}}}{v_{\max}} + \frac{V_{\text{batch}}}{J_0\,t_b}.$$

The first term $V_{\text{batch}}/v_{\max}$ represents the thermodynamic capacity floor (even with infinite time), while the second term $V_{\text{batch}}/(J_0 t_b)$ accounts for finite batch-time hydraulic resistance. Multiplying $A_{\min}$ by an engineering safety factor $SF$ (commonly $1.20\text{–}1.50$) absorbs feed turbidity variability.

## 3. Worked Example: Bench $V_{\max}$ Extraction and Plant Area Sizing

Suppose a $0.0020\text{ m}^2$ ($20\text{ cm}^2$) synthetic depth-filter capsule tested at constant $\Delta P$ delivers $V_1 = 0.250\text{ L}$ at $t_1 = 10.0\text{ min}$ and $V_2 = 0.600\text{ L}$ at $t_2 = 40.0\text{ min}$:

1. **Linear $t/V$ vs. $t$ regression:** $(t_1/V_1) = 40.00\text{ min/L}$ and $(t_2/V_2) = 66.67\text{ min/L}$. Slope $\frac{1}{V_{\max}} = \frac{66.67 - 40.00}{40.0 - 10.0} = 0.8889\text{ L}^{-1}$, so $V_{\max} = 1.125\text{ L}$ and $v_{\max} = \frac{1.125}{0.0020} = 562.5\text{ L/m}^2$.
2. **Initial flux $J_0$:** Intercept $\frac{1}{Q_0} = 40.00 - 0.8889(10.0) = 31.11\text{ min/L}$, so $Q_0 = 0.03214\text{ L/min} = 1.929\text{ L/h}$ and $J_0 = \frac{1.929}{0.0020} = 964.3\text{ L}/(\text{m}^2\cdot\text{h})$.
3. **Plant sizing:** To process $V_{\text{batch}} = 1800\text{ L}$ in $t_b = 2.0\text{ h}$ with $SF = 1.25$:
   $$A_{\text{design}} = 1.25\left(\frac{1800}{562.5} + \frac{1800}{964.3 \times 2.0}\right) = 1.25(3.200 + 0.9333) = 5.17\text{ m}^2.$$

## 4. Model Assumptions and Scope Boundaries

The $V_{\max}$ correlation assumes constant transmembrane pressure, uniform feed particle size distribution, and absence of compressible cake collapse; constant-flux ($P_{\max}$) sizing uses dual pressure-rise extrapolation instead. All numerical parameters are synthetic teaching models.
