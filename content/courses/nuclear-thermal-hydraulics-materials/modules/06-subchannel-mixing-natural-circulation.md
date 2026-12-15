# Subchannel Enthalpy Mixing and Natural-Circulation Decay-Heat Loops

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Coupled Subchannel Enthalpy Balance with Turbulent Mixing

Real fuel assemblies contain hotter and cooler subchannels sharing open lateral rod-to-rod gaps. Neglecting lateral pressure-driven diversion cross-flow as a first approximation, turbulent eddies exchange mass equally in both directions at a **turbulent mixing rate per unit length** $W'_{ij}$ ($\text{kg/(m}\cdot\text{s)}$). Over an axial slice $\Delta z$ between adjacent subchannels $1$ and $2$ with mass flow rates $\dot{m}_1, \dot{m}_2$ and linear heat additions $q'_1, q'_2$, steady energy conservation yields:

$$\dot{m}_1 \frac{dh_1}{dz} = q'_1 - W'_{12}(h_1 - h_2), \qquad \dot{m}_2 \frac{dh_2}{dz} = q'_2 + W'_{12}(h_1 - h_2).$$

Turbulent mixing attenuates hot-channel enthalpy peaking exponentially toward an asymptotic enthalpy difference $\Delta h_\infty$ without altering total assembly power $(q'_1 + q'_2)$. Spacer grids equipped with mixing vanes boost $W'_{ij}$ substantially, spreading thermal margins across neighboring coolant lanes.

## 2. Single-Phase Natural Circulation Decay-Heat Loop Scaling

During passive shutdown decay-heat removal without forced pumps, coolant flow is driven solely by the density difference between a heated core and an elevated heat sink separated vertically by thermal-center elevation difference $\Delta z_{\text{th}}$ ($\text{m}$). Under the Boussinesq approximation ($\rho(T) \approx \rho_0 [1 - \beta(T - T_0)]$) at decay power $\dot{Q}_{\text{dec}} = \dot{m} c_p \Delta T_{\text{loop}}$, equating buoyancy driving head to total loop hydraulic resistance $R_{\text{loop}} = \sum_i \frac{f_i L_i / D_i + K_i}{A_i^2}$ ($\text{m}^{-4}$) gives:

$$\Delta p_{\text{buoy}} = \rho_0 \beta g \Delta T_{\text{loop}} \Delta z_{\text{th}} = R_{\text{loop}} \frac{\dot{m}^2}{2\rho_0}.$$

Substituting $\Delta T_{\text{loop}} = \dot{Q}_{\text{dec}} / (\dot{m} c_p)$ produces the classic **one-third power scaling law** for steady single-phase natural circulation:

$$\dot{m} = \left(\frac{2 \rho_0^2 \beta g \dot{Q}_{\text{dec}} \Delta z_{\text{th}}}{c_p R_{\text{loop}}}\right)^{1/3}, \qquad \Delta T_{\text{loop}} = \left(\frac{\dot{Q}_{\text{dec}}^2 R_{\text{loop}}}{2 \rho_0^2 \beta g c_p^2 \Delta z_{\text{th}}}\right)^{1/3}.$$

Doubling decay power increases passive mass flow only by $2^{1/3} \approx 1.260$ while raising loop temperature rise by $2^{2/3} \approx 1.587$.

## 3. Worked Example: Subchannel Mixing Step and Natural-Circulation Loop

First, consider two subchannels with $\dot{m}_1 = \dot{m}_2 = 0.300\text{ kg/s}$, $q'_1 = 36.0\text{ kW/m}$, $q'_2 = 24.0\text{ kW/m}$, entering an axial step $\Delta z = 0.50\text{ m}$ at $h_1 - h_2 = 20.0\text{ kJ/kg}$ with $W'_{12} = 0.120\text{ kg/(m}\cdot\text{s)}$. Hot-channel enthalpy rise over $\Delta z$ is:

$$\Delta h_1 = \frac{\left[36.0 - 0.120(20.0)\right]\!(0.50)}{0.300} = \frac{16.80}{0.300} = 56.00\text{ kJ/kg},$$

compared with $60.00\text{ kJ/kg}$ without mixing.

Next, evaluate a passive decay-heat loop removing $\dot{Q}_{\text{dec}} = 10.0\text{ MW}$ with $\Delta z_{\text{th}} = 8.00\text{ m}$, $R_{\text{loop}} = 2500\text{ m}^{-4}$, $\rho_0 = 780.0\text{ kg/m}^3$, $\beta = 1.40 \times 10^{-3}\text{ K}^{-1}$, $c_p = 4500\text{ J/(kg}\cdot\text{K)}$, and $g = 9.81\text{ m/s}^2$:

$$\dot{m} = \left(\frac{2(780.0)^2(1.40 \times 10^{-3})(9.81)(1.00 \times 10^7)(8.00)}{(4500)(2500)}\right)^{1/3} = (1.1886 \times 10^5)^{1/3} = 49.17\text{ kg/s},$$
$$\Delta T_{\text{loop}} = \frac{1.00 \times 10^7}{49.17 \times 4500} = 45.20\text{ K}, \qquad \Delta p_{\text{buoy}} = (780.0)(1.40 \times 10^{-3})(9.81)(45.20)(8.00) = 3.874\text{ kPa}.$$

## 4. Assumptions and Boundaries

The Boussinesq natural-circulation formula assumes constant loop resistance $R_{\text{loop}}$ (neglecting Reynolds dependence of $f$), linear axial density profiles inside heat exchangers, and zero vapor flashing in upper plenums (which can trigger geysering oscillations at low pressure). All parameters are synthetic teaching models.
