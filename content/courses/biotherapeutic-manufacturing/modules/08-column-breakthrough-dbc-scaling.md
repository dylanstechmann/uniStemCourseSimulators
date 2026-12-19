# Column Breakthrough, Dynamic Binding Capacity (DBC), and Mass-Transfer Zone Scaling

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or resin-validation claims.

## 1. Residence Time and Dynamic Binding Capacity ($\text{DBC}_{10\%}$)

In capture chromatography, feed is loaded until outlet breakthrough reaches a specified loss fraction—typically $10\%$ of feed concentration ($C/C_0 = 0.10$)—at cumulative load volume $V_{10\%}$. For column bed volume $V_{\text{col}} = A_c L$ and interstitial void fraction $\varepsilon$, subtracting the dead mobile-phase volume $\varepsilon V_{\text{col}}$ defines the void-corrected $10\%$ dynamic binding capacity:

$$\text{DBC}_{10\%} = \frac{C_0\,(V_{10\%} - \varepsilon\,V_{\text{col}})}{V_{\text{col}}} \quad [\text{g/L resin}].$$

Superficial velocity $u_s = Q / A_c$ and column bed height $L$ establish the superficial residence time $\tau = L / u_s = V_{\text{col}} / Q$. Slower pore diffusion in large proteins lowers $\text{DBC}_{10\%}$ below equilibrium binding capacity (EBC) whenever $\tau$ shrinks.

## 2. Constant-Pattern Breakthrough and Length of Unused Bed (LUB)

Under favorable Langmuir binding, the adsorption mass-transfer zone (MTZ) attains a constant-pattern sigmoidal shape approximated by the Thomas / Bohart–Adams relation:

$$\frac{C(V_{\text{load}})}{C_0} = \frac{1}{1 + \exp\!\left[\frac{k_T}{Q}\,(q_0\,V_{\text{col}} - C_0\,V_{\text{load}})\right]}.$$

Equivalently, if $t_{\text{stoich}}$ is the ideal stoichiometric saturation time and $t_{10\%}$ is the $10\%$ breakthrough time, the Length of Unused Bed (LUB) quantifies the unutilized capacity inside the mass-transfer zone at breakthrough:

$$\text{LUB} = L\,\left(1 - \frac{t_{10\%}}{t_{\text{stoich}}}\right), \qquad \text{DBC}_{10\%}(L) \approx \text{EBC}\,\left(1 - \frac{\text{LUB}}{L}\right).$$

## 3. Constant-$\tau$ Scale-Up and Kozeny–Carman Pressure Drop

Because pore diffusion sets $\text{DBC}_{10\%}$, scaling column diameter $D$ at fixed bed height $L$ and fixed superficial velocity $u_s$ preserves both $\tau$ and $\Delta P$. Conversely, increasing bed height $L_1 \to L_2$ while holding residence time $\tau = L/u_s$ constant forces superficial velocity to scale proportionally ($u_{s,2} = u_{s,1} L_2 / L_1$). Under laminar packed-bed Kozeny–Carman flow:

$$\Delta P = \frac{150\,(1 - \varepsilon)^2}{\varepsilon^3}\,\frac{\mu\,u_s\,L}{d_p^2} \propto u_s\,L.$$

Consequently, doubling bed height at constant $\tau$ **quadruples** pressure drop ($\Delta P_2 / \Delta P_1 = (L_2/L_1)^2$), risking compressible resin collapse in soft agarose matrices.

## 4. Worked Example: Synthetic Breakthrough and Pressure-Drop Scaling

Consider a $V_{\text{col}} = 3.00\text{ L}$ column ($L = 20.0\text{ cm}$, $\varepsilon = 0.36$) loaded at $u_s = 200\text{ cm/h}$ with $C_0 = 2.50\text{ g/L}$ feed until $10\%$ breakthrough occurs at $V_{10\%} = 66.0\text{ L}$ ($t_{10\%} = 44.0\text{ min}$ vs. $t_{\text{stoich}} = 55.0\text{ min}$), with $\Delta P_1 = 0.080\text{ MPa}$:

1. **Residence time:** $\tau = \frac{20.0}{200} = 0.100\text{ h} = 6.00\text{ min}$.
2. **Void-corrected $\text{DBC}_{10\%}$:** $\text{DBC}_{10\%} = \frac{2.50\,(66.0 - 0.36 \times 3.00)}{3.00} = 54.10\text{ g/L}$.
3. **Length of Unused Bed:** $\text{LUB} = 20.0\left(1 - \frac{44.0}{55.0}\right) = 4.00\text{ cm}$.
4. **Constant-$\tau$ doubling to $L_2 = 40.0\text{ cm}$:** $\Delta P_2 = 0.080 \times (40.0/20.0)^2 = 0.320\text{ MPa}$.

## 5. Model Assumptions and Scope Boundaries

Constant-pattern LUB requires a self-sharpening isotherm and sufficient column height to establish asymptotic MTZ shape; rigid silica/polymeric resins tolerate higher $\Delta P$ than compressible agarose beads. All numbers are synthetic teaching values.
