# Core Thermal Limits: Axial Cosine Heat Flux, 1D Fuel-Pin Conduction, and Coolant Enthalpy Rise

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Connecting Neutron Flux to Linear Heat Generation Rate

Fission energy deposited inside solid fuel pellets must conduct radially outward across the ceramic pellet, helium-filled or bonded pellet–clad gap, and metallic cladding wall, then convect axially away into a single-phase coolant stream. In a uniform bare or mildly reflected cylindrical core of active physical height $H$ (centered at midplane $z = 0$, $z \in [-H/2, +H/2]$, with extrapolated height $\tilde{H} = H + 2d$), the fundamental axial diffusion flux profile $\phi(z) = \phi_{\max}\cos(\pi z / \tilde{H})$ drives a proportional **linear heat generation rate** $q'(z)$ ($\text{W/m}$):

$$q'(z) = q'_{\max}\cos\!\left(\frac{\pi z}{\tilde{H}}\right), \qquad q'_{\text{avg}} = \frac{P_{\text{pin}}}{H},$$

where $P_{\text{pin}}$ is the total thermal power removed by one fuel-pin subchannel. Maintaining thermal margins requires tracking both the maximum cladding outer-surface temperature $T_{\text{co}}(z)$ (to avoid corrosion or boiling onset) and the maximum fuel centerline temperature $T_{\text{CL}}(z)$ (to stay safely below fuel melting).

## 2. First-Principles Derivations

### 2.1 Axial Cosine Flux Peaking Factor $F_z$ and 1D Coolant Enthalpy Rise

Integrate $q'(z) = q'_{\max}\cos(\pi z / \tilde{H})$ over the active fuel length $[-H/2, +H/2]$ to conserve total channel thermal power $P_{\text{pin}}$:

$$P_{\text{pin}} = \int_{-H/2}^{+H/2} q'_{\max}\cos\!\left(\frac{\pi z}{\tilde{H}}\right)dz = q'_{\max}\,\frac{\tilde{H}}{\pi}\left[\sin\!\left(\frac{\pi H}{2\tilde{H}}\right) - \sin\!\left(-\frac{\pi H}{2\tilde{H}}\right)\right] = q'_{\max}\,\frac{2\tilde{H}}{\pi}\sin\!\left(\frac{\pi H}{2\tilde{H}}\right).$$

Dividing by $H$ gives $q'_{\text{avg}} = P_{\text{pin}} / H$ and proves the exact **axial nuclear peaking factor** $F_z = q'_{\max} / q'_{\text{avg}}$:

$$F_z = \frac{q'_{\max}}{q'_{\text{avg}}} = \frac{\dfrac{\pi H}{2\tilde{H}}}{\sin\!\left(\dfrac{\pi H}{2\tilde{H}}\right)}.$$

Notice two clean bounds: as axial extrapolation shrinks ($d \to 0$, $\tilde{H} \to H$), $\sin(\pi/2) = 1$ and $F_z \to \pi/2 \approx 1.5708$; as axial reflector savings increase ($\tilde{H} > H$), $\frac{\pi H}{2\tilde{H}}$ decreases and $F_z$ flattens toward $1$.

Now apply steady-state 1D energy conservation to a differential axial slice $dz$ of upward single-phase coolant flowing at mass flow rate $\dot{m}$ ($\text{kg/s}$) with constant specific heat capacity $c_p$ ($\text{J/(kg}\cdot\text{K)}$) and inlet temperature $T_{\text{in}}$ at $z = -H/2$:

$$\dot{m}\,c_p\,\frac{dT_c}{dz} = q'(z) = q'_{\max}\cos\!\left(\frac{\pi z}{\tilde{H}}\right).$$

Integrating from $-H/2$ to axial height $z$ and substituting $q'_{\max}\frac{\tilde{H}}{\pi} = \frac{P_{\text{pin}}}{2\sin(\pi H / (2\tilde{H}))}$ alongside total channel temperature rise $\Delta T_{\text{core}} = P_{\text{pin}} / (\dot{m}\,c_p)$ yields the closed-form **bulk coolant temperature profile**:

$$T_c(z) = T_{\text{in}} + \frac{q'_{\max}\tilde{H}}{\pi\,\dot{m}\,c_p}\left[\sin\!\left(\frac{\pi z}{\tilde{H}}\right) + \sin\!\left(\frac{\pi H}{2\tilde{H}}\right)\right] = T_{\text{in}} + \frac{\Delta T_{\text{core}}}{2}\left[1 + \frac{\sin(\pi z / \tilde{H})}{\sin(\pi H / (2\tilde{H}))}\right].$$

At midplane ($z = 0$), $\sin(0) = 0$ gives $T_c(0) = T_{\text{in}} + \Delta T_{\text{core}} / 2$ identically by symmetry.

### 2.2 Cylindrical Radial Fuel Conduction, Gap Conductance, and Series Resistance Chain

At any fixed axial elevation $z$, neglect axial conduction ($\partial^2 T / \partial z^2 \ll \frac{1}{r}\frac{\partial}{\partial r}(r \frac{\partial T}{\partial r})$ because $R_f \ll H$) and solve steady cylindrical heat conduction inside a solid fuel pellet ($0 \le r \le R_f$) with uniform volumetric heat generation $q''' = q'(z) / (\pi R_f^2)$ and constant thermal conductivity $k_f$:

$$-\frac{k_f}{r}\frac{d}{dr}\!\left(r\frac{dT}{dr}\right) = q'''.$$

Multiplying by $r$ and integrating once gives $-k_f r\,\frac{dT}{dr} = \frac{q''' r^2}{2} + C_1$. Symmetry at the centerline ($\left.\frac{dT}{dr}\right|_{r=0} = 0$) forces $C_1 = 0$, leaving $\frac{dT}{dr} = -\frac{q''' r}{2 k_f}$. Integrating a second time from $r$ to the pellet surface $R_f$ yields the **parabolic fuel temperature profile**:

$$T(r) - T(R_f) = \frac{q'''}{4 k_f}\left(R_f^2 - r^2\right) = \frac{q'}{4\pi k_f}\left(1 - \frac{r^2}{R_f^2}\right).$$

Evaluating at $r = 0$ proves the celebrated radius-independence result: $\Delta T_{\text{fuel}} = T_{\text{CL}} - T(R_f) = \frac{q'}{4\pi k_f}$ depends **only** on linear heat rate $q'$ and fuel conductivity $k_f$, *not* on pellet radius $R_f$! (For temperature-dependent $k_f(T)$, integrating $-k_f(T)\,dT = \frac{q''' r}{2}\,dr$ yields the Kirchhoff **conductivity integral** $\int_{T(R_f)}^{T_{\text{CL}}} k_f(T)\,dT = \frac{q'}{4\pi}$.)

Outside the pellet ($q''' = 0$), radial heat flow $q'$ is conserved across three successive cylindrical layers:
1. **Pellet–clad gap** (effective gap conductance $h_g$ at radius $R_f$, combining gas conduction, solid contact, and thermal radiation): $\Delta T_{\text{gap}} = \frac{q'}{2\pi R_f h_g}$.
2. **Annular cladding wall** ($R_i \le r \le R_o$, conductivity $k_c$): integrating $-2\pi r k_c \frac{dT}{dr} = q'$ yields $\Delta T_{\text{clad}} = \frac{q'}{2\pi k_c}\ln\!\left(\frac{R_o}{R_i}\right)$.
3. **Convective coolant boundary film** (heat transfer coefficient $h$ at outer cladding radius $R_o$): $\Delta T_{\text{film}} = \frac{q'}{2\pi R_o h}$.

Summing all four thermal resistances in series defines the total pin linear thermal resistance $R_{\text{pin}}$ ($\text{m}\cdot\text{K/W}$) and centerline temperature:

$$T_{\text{CL}}(z) = T_c(z) + q'(z)\,R_{\text{pin}}, \qquad R_{\text{pin}} = \frac{1}{2\pi R_o h} + \frac{1}{2\pi k_c}\ln\!\left(\frac{R_o}{R_i}\right) + \frac{1}{2\pi R_f h_g} + \frac{1}{4\pi k_f}.$$

### 2.3 Exact Axial Hot-Spot Location $z_{\max}$ Calculus Derivation

For any radial station inside the pin characterized by cumulative thermal resistance $R_{\text{eff}}$ between that station and bulk coolant ($R_{\text{eff}} = R_{\text{film}} = \frac{1}{2\pi R_o h}$ for outer cladding temperature $T_{\text{co}}(z)$, or $R_{\text{eff}} = R_{\text{pin}}$ for fuel centerline $T_{\text{CL}}(z)$), the axial temperature distribution is:

$$T(z) = T_c(z) + q'_{\max}\,R_{\text{eff}}\cos\!\left(\frac{\pi z}{\tilde{H}}\right).$$

Differentiating with respect to $z$ and substituting $\frac{dT_c}{dz} = \frac{q'_{\max}}{\dot{m}\,c_p}\cos\!\left(\frac{\pi z}{\tilde{H}}\right)$ sets the stationary hot-spot condition $\frac{dT}{dz} = 0$:

$$\frac{q'_{\max}}{\dot{m}\,c_p}\cos\!\left(\frac{\pi z_{\max}}{\tilde{H}}\right) - q'_{\max}\,R_{\text{eff}}\,\frac{\pi}{\tilde{H}}\sin\!\left(\frac{\pi z_{\max}}{\tilde{H}}\right) = 0.$$

Dividing by $q'_{\max}\cos(\pi z_{\max}/\tilde{H})$ cancels $q'_{\max}$ identically and proves the exact **axial hot-spot elevation**:

$$\tan\!\left(\frac{\pi z_{\max}}{\tilde{H}}\right) = \frac{\tilde{H}}{\pi\,\dot{m}\,c_p\,R_{\text{eff}}} \quad \Longrightarrow \quad z_{\max} = \frac{\tilde{H}}{\pi}\arctan\!\left(\frac{\tilde{H}}{\pi\,\dot{m}\,c_p\,R_{\text{eff}}}\right).$$

Specifically, for the cladding outer surface ($R_{\text{eff}} = (2\pi R_o h)^{-1}$):

$$\tan\!\left(\frac{\pi z_{\max,\text{co}}}{\tilde{H}}\right) = \frac{(2\pi R_o h)\,\tilde{H}}{\pi\,\dot{m}\,c_p} = \frac{\Delta T_{\text{core}}}{2\,\Delta T_{\text{film,max}}\sin(\pi H / (2\tilde{H}))}.$$

Because the right-hand side is strictly positive, both the cladding and centerline hot spots shift **downstream above midplane** ($z_{\max} > 0$). Moreover, since $R_{\text{pin}} \gg R_{\text{film}}$ ($\Delta T_{\text{pin}} \sim 1000\text{ K}$ vs. $\Delta T_{\text{film}} \sim 30\text{ K}$), the fuel centerline hot spot sits much closer to core midplane ($z_{\max,\text{CL}} \ll z_{\max,\text{co}}$), whereas the cladding surface peak shifts significantly toward the channel outlet!

## 3. Quantitative Scaling & Regime Comparison

| Thermal Layer / Axial Feature | Governing Resistance / Metric | Scaling with Pin Radius $R_f$ (Fixed $q'$) | Typical $\Delta T$ Share & Dominant Uncertainty |
| --- | --- | --- | --- |
| Bulk coolant enthalpy rise | $\Delta T_{\text{core}} = P_{\text{pin}} / (\dot{m} c_p)$ | Independent of $R_f$ at fixed channel flow | $\sim 30\text{–}50\text{ K}$; scales inversely with pumping flow $\dot{m}$ |
| Convective coolant film | $R_{\text{film}} = (2\pi R_o h)^{-1}$ | $\propto R_o^{-1}$ (smaller pins raise $q''$) | $\sim 20\text{–}40\text{ K}$; Dittus–Boelter $Nu = 0.023\,Re^{0.8} Pr^{0.4}$ |
| Metallic cladding wall | $R_{\text{clad}} = \frac{1}{2\pi k_c}\ln(R_o/R_i)$ | Depends on ratio $R_o / R_i$ | $\sim 30\text{–}60\text{ K}$; outer oxide fouling adds extra resistance |
| Pellet–clad gap | $R_{\text{gap}} = (2\pi R_f h_g)^{-1}$ | $\propto R_f^{-1}$ | $\sim 100\text{–}250\text{ K}$; huge burnup sensitivity (fission-gas dilution vs. gap closure) |
| Ceramic fuel pellet | $R_{\text{fuel}} = (4\pi k_f)^{-1}$ | **Strictly independent of $R_f$** | $\sim 700\text{–}1100\text{ K}$ (largest share); $k_f(T, B)$ drops with temperature & burnup |

## 4. Worked Example: Synthetic Fuel-Pin Radial Temperature Drop and Hot-Spot Shift

Consider a synthetic cylindrical fuel pin of height $H = 3.60\text{ m}$ ($\tilde{H} = 4.00\text{ m}$) generating $P_{\text{pin}} = 72.0\text{ kW}$, cooled by upward single-phase flow at $\dot{m} = 0.400\text{ kg/s}$ with $c_p = 4500\text{ J/(kg}\cdot\text{K)}$ and $T_{\text{in}} = 560.0\text{ K}$. Pin dimensions and thermal parameters are $R_f = 4.20\text{ mm}$, $R_i = 4.30\text{ mm}$, $R_o = 4.90\text{ mm}$, $k_f = 2.80\text{ W/(m}\cdot\text{K)}$, $k_c = 18.0\text{ W/(m}\cdot\text{K)}$, $h_g = 6000\text{ W/(m}^2\cdot\text{K)}$, and $h = 3.20 \times 10^4\text{ W/(m}^2\cdot\text{K)}$:

1. **Peaking factor and midplane linear heat rate:**
   $$\frac{\pi H}{2\tilde{H}} = \frac{\pi \times 3.60}{8.00} = 1.4137\text{ rad}, \qquad \sin(1.4137) = 0.9877,$$
   $$F_z = \frac{1.4137}{0.9877} = 1.4313, \qquad q'_{\text{avg}} = \frac{72{,}000}{3.60} = 20{,}000\text{ W/m}, \qquad q'_{\max} = 1.4313 \times 20{,}000 = 28{,}626\text{ W/m}.$$
2. **Coolant temperature rise and midplane coolant temperature ($z = 0$):**
   $$\Delta T_{\text{core}} = \frac{72{,}000}{0.400 \times 4500} = 40.0\text{ K}, \qquad T_c(0) = 560.0 + \frac{40.0}{2} = 580.0\text{ K}.$$
3. **Radial temperature drops at midplane ($q'(0) = 28{,}626\text{ W/m}$):**
   - Film drop: $\Delta T_{\text{film}} = \frac{28{,}626}{2\pi (0.00490)(32{,}000)} = 29.06\text{ K}$.
   - Clad drop: $\Delta T_{\text{clad}} = \frac{28{,}626}{2\pi (18.0)}\ln(4.90/4.30) = 253.1 \times 0.1306 = 33.05\text{ K}$.
   - Gap drop: $\Delta T_{\text{gap}} = \frac{28{,}626}{2\pi (0.00420)(6000)} = 180.8\text{ K}$.
   - Fuel centerline drop: $\Delta T_{\text{fuel}} = \frac{28{,}626}{4\pi (2.80)} = 813.6\text{ K}$.
   - Midplane centerline temperature: $T_{\text{CL}}(0) = 580.0 + 29.06 + 33.05 + 180.8 + 813.6 = 1636.5\text{ K}$.
4. **Hot-spot shift comparison:** For outer cladding, $\tan(\pi z_{\max,\text{co}} / 4.00) = \frac{40.0}{2(29.06)(0.9877)} = 0.6968 \implies z_{\max,\text{co}} = 0.775\text{ m}$ above midplane; for fuel centerline ($\Delta T_{\text{pin}} = 1056.5\text{ K}$), $\tan(\pi z_{\max,\text{CL}} / 4.00) = 0.01917 \implies z_{\max,\text{CL}} = 0.024\text{ m}$ (virtually at midplane!).

## 5. Model Breakdown & Engineering Confounders

- **Temperature- and burnup-dependent ceramic conductivity $k_f(T, B)$:** Phonon-dominated conductivity in oxide fuels drops substantially as temperature rises and fission-product defects accumulate, steepening the centerline gradient above constant-$k_f$ predictions and requiring the Kirchhoff conductivity integral.
- **Pellet restructuring, fission-gas release, and gap closure:** Irradiation swelling narrows the radial gap while released xenon/krypton degrades helium fill-gas conductivity, making $h_g$ the single largest uncertainty in pin thermal modeling.
- **Axial flux skew and radial power peaking:** Coolant density variation along the channel shifts the real axial flux profile downward (bottom-peaked early in cycle) or double-humped at high burnup, breaking pure cosine symmetry; core-wide hot-channel audits also multiply $F_z$ by radial assembly/pin peaking $F_{xy}$.
- **Subcooled nucleate boiling and departure from nucleate boiling (DNB):** Once $T_{\text{co}}(z)$ exceeds coolant saturation temperature $T_{\text{sat}}$, two-phase boiling invalidates single-phase Newton cooling ($h$ jumps sharply until critical heat flux triggers vapor blanketing); two-phase boiling and CHF correlations are deferred to `nuclear-thermal-hydraulics-materials`.

All parameters above are synthetic models; operational safety limits and fuel licensing remain strictly excluded.
