# Core Thermal Limits: Axial Cosine Heat Flux, 1D Fuel-Pin Conduction, and Coolant Enthalpy Rise

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Connecting Neutron Flux to Linear Heat Generation Rate

Fission energy deposited inside solid fuel elements must be conducted radially outward across fuel pellets, helium-filled or bonded gap, and structural cladding, then convected axially away by a single-phase coolant stream. In a uniform cylindrical core of physical height $H$ (with extrapolated height $\tilde{H} = H + 2d$ centered at $z = 0$, $z \in [-H/2, +H/2]$), the fundamental axial diffusion flux profile follows a cosine shape $\phi(z) = \phi_{\text{max}}\cos(\pi z / \tilde{H})$. Consequently, the local **linear heat generation rate** $q'(z)$ ($\text{W/m}$ or $\text{kW/m}$) along a fuel pin of channel total thermal power $P_{\text{pin}}$ obeys:

$$q'(z) = q'_{\text{max}}\cos\!\left(\frac{\pi z}{\tilde{H}}\right), \qquad q'_{\text{avg}} = \frac{P_{\text{pin}}}{H}.$$

Integrating $q'(z)$ from $-H/2$ to $+H/2$ defines the **axial nuclear peaking factor** $F_z = q'_{\text{max}} / q'_{\text{avg}}$:

$$F_z = \frac{q'_{\text{max}}}{q'_{\text{avg}}} = \frac{\frac{\pi H}{2\tilde{H}}}{\sin\!\left(\frac{\pi H}{2\tilde{H}}\right)}.$$

When axial extrapolation $d \to 0$ ($\tilde{H} \to H$), $F_z \to \pi/2 \approx 1.5708$. Non-zero reflector savings ($2d > 0$) flatten the cosine profile slightly, lowering $F_z$ toward $1.3\text{–}1.5$.

## 2. Single-Phase Coolant Axial Enthalpy Rise

Consider steady upward single-phase liquid coolant flow at mass flow rate $\dot{m}$ ($\text{kg/s}$) and constant specific heat capacity $c_p$ ($\text{J/(kg}\cdot\text{K)}$) entering a fuel subchannel at inlet temperature $T_{\text{in}}$. Applying a 1D control-volume energy balance from inlet $z = -H/2$ to axial position $z$ gives the bulk coolant temperature $T_c(z)$:

$$T_c(z) = T_{\text{in}} + \frac{1}{\dot{m}\,c_p}\int_{-H/2}^{z} q'(z')\,dz' = T_{\text{in}} + \frac{\Delta T_{\text{core}}}{2}\left[1 + \frac{\sin(\pi z / \tilde{H})}{\sin(\pi H / (2\tilde{H}))}\right],$$

where $\Delta T_{\text{core}} = P_{\text{pin}} / (\dot{m}\,c_p)$ is the total channel temperature rise from inlet to outlet. Because $T_c(z)$ rises monotonically upward while heat flux $q''(z) = q'(z) / (2\pi R_o)$ peaks at core midplane $z = 0$, the **peak cladding surface temperature** occurs *above* the core midplane ($z > 0$)! Specifically, adding convective film drop $q'(z) / (2\pi R_o h)$ to $T_c(z)$ gives $T_{\text{co}}(z) = T_c(z) + \frac{q'_{\text{max}}}{2\pi R_o h}\cos(\pi z/\tilde{H})$, whose derivative $dT_{\text{co}}/dz = 0$ locates the hot-spot elevation:

$$\tan\!\left(\frac{\pi z_{\text{max}}}{\tilde{H}}\right) = \frac{h\,(2\pi R_o)\,\tilde{H}}{\pi\,\dot{m}\,c_p} \quad \text{or equivalently} \quad z_{\text{max}} = \frac{\tilde{H}}{\pi}\arctan\!\left(\frac{\Delta T_{\text{core}}}{2\,\Delta T_{\text{film,max}}\sin(\pi H/(2\tilde{H}))}\right).$$

## 3. 1D Radial Fuel-Pin Conduction Resistance Chain

At any axial elevation $z$, steady radial heat transfer from fuel centerline ($r = 0$, temperature $T_{\text{max}}$) across a cylindrical fuel pellet of radius $R_f$ (uniform volumetric heat generation $q''' = q' / (\pi R_f^2)$, effective constant conductivity $k_f$), across a thin pellet–clad gap of conductance $h_g$ ($\text{W/(m}^2\cdot\text{K)}$), through cladding of inner radius $R_i$ and outer radius $R_o$ (conductivity $k_c$), and into coolant via convective coefficient $h$ sums four thermal resistances in series:

1. **Convective boundary layer drop:** $\Delta T_{\text{film}} = \frac{q'}{2\pi R_o h}$.
2. **Cladding conduction drop:** $\Delta T_{\text{clad}} = \frac{q'}{2\pi k_c}\ln\!\left(\frac{R_o}{R_i}\right)$.
3. **Pellet–clad gap drop:** $\Delta T_{\text{gap}} = \frac{q'}{2\pi R_f h_g}$.
4. **Fuel pellet parabolic drop:** Solving $-\frac{k_f}{r}\frac{d}{dr}\!\left(r\frac{dT}{dr}\right) = q'''$ with symmetry $T'(0) = 0$ yields $T(0) - T(R_f) = \frac{q''' R_f^2}{4 k_f} = \frac{q'}{4\pi k_f}$—independent of pellet radius $R_f$ for a fixed linear heat rate $q'$!

Adding these drops to local bulk coolant temperature $T_c(z)$ gives fuel centerline temperature:

$$T_{\text{max}}(z) = T_c(z) + q'(z)\left[\frac{1}{2\pi R_o h} + \frac{1}{2\pi k_c}\ln\!\left(\frac{R_o}{R_i}\right) + \frac{1}{2\pi R_f h_g} + \frac{1}{4\pi k_f}\right].$$

Notice the profound physical consequence: at constant linear heat rate $q'$, shrinking fuel pellet radius $R_f$ does *not* reduce the radial fuel $\Delta T_f = q' / (4\pi k_f)$, though it lowers the required heat flux at the cladding surface and increases total core surface area per unit fuel volume.

## 4. Worked Example: Synthetic Fuel-Pin Radial Temperature Drop and Hot-Spot Shift

Consider a synthetic cylindrical fuel pin of height $H = 3.60\text{ m}$ ($\tilde{H} = 4.00\text{ m}$) generating $P_{\text{pin}} = 72.0\text{ kW}$, cooled by upward single-phase flow at $\dot{m} = 0.400\text{ kg/s}$ with $c_p = 4500\text{ J/(kg}\cdot\text{K)}$ and $T_{\text{in}} = 560.0\text{ K}$. Pin dimensions and thermal parameters are $R_f = 4.20\text{ mm}$, $R_i = 4.30\text{ mm}$, $R_o = 4.90\text{ mm}$, $k_f = 2.80\text{ W/(m}\cdot\text{K)}$, $k_c = 18.0\text{ W/(m}\cdot\text{K)}$, $h_g = 6000\text{ W/(m}^2\cdot\text{K)}$, and $h = 3.20 \times 10^4\text{ W/(m}^2\cdot\text{K)}$:

1. **Peaking factor and midplane linear heat rate:**
   $$\frac{\pi H}{2\tilde{H}} = \frac{\pi \times 3.60}{8.00} = 1.4137\text{ rad}, \qquad \sin(1.4137) = 0.9877,$$
   $$F_z = \frac{1.4137}{0.9877} = 1.4313, \qquad q'_{\text{avg}} = \frac{72{,}000}{3.60} = 20{,}000\text{ W/m}, \qquad q'_{\text{max}} = 1.4313 \times 20{,}000 = 28{,}626\text{ W/m}.$$
2. **Coolant temperature rise and midplane coolant temperature ($z = 0$):**
   $$\Delta T_{\text{core}} = \frac{72{,}000}{0.400 \times 4500} = 40.0\text{ K}, \qquad T_c(0) = 560.0 + \frac{40.0}{2} = 580.0\text{ K}.$$
3. **Radial temperature drops at midplane ($q'(0) = 28{,}626\text{ W/m}$):**
   - Film drop: $\Delta T_{\text{film}} = \frac{28{,}626}{2\pi (0.00490)(32{,}000)} = 29.06\text{ K}$.
   - Clad drop: $\Delta T_{\text{clad}} = \frac{28{,}626}{2\pi (18.0)}\ln(4.90/4.30) = 253.1 \times 0.1306 = 33.05\text{ K}$.
   - Gap drop: $\Delta T_{\text{gap}} = \frac{28{,}626}{2\pi (0.00420)(6000)} = 180.8\text{ K}$.
   - Fuel centerline drop: $\Delta T_{\text{fuel}} = \frac{28{,}626}{4\pi (2.80)} = 813.6\text{ K}$.
   - Total midplane centerline temperature: $T_{\text{max}}(0) = 580.0 + 29.06 + 33.05 + 180.8 + 813.6 = 1636.5\text{ K}$.

## 5. Model Assumptions and Scope Boundaries

This introductory conduction–enthalpy model assumes single-phase coolant with constant properties, temperature-independent thermal conductivities ($k_f, k_c$), purely radial 1D heat conduction (neglecting axial conduction), and zero coolant boiling. Full two-phase flow regimes, departure from nucleate boiling (DNB) correlations, subchannel cross-flow, and temperature-dependent ceramic $k_f(T)$ integrals are deferred to the dedicated follow-on course (`nuclear-thermal-hydraulics-materials`). All parameters above are synthetic models; operational safety limits and fuel licensing are excluded.
