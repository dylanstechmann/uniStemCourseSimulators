# Two-Phase Flow Kinematics: Quality, Void Fraction, Slip Ratio, and Drift-Flux Closure

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Flow Quality, Equilibrium Quality, and Phase Superficial Velocities

Once bulk boiling or subcooled vapor generation begins, two distinct definitions of vapor quality must be tracked carefully. **Flow quality** $x = \dot{m}_g / (\dot{m}_g + \dot{m}_f)$ measures the actual ratio of vapor mass flow rate to total mixture mass flow rate and is bounded physically between $0$ and $1$. By contrast, **thermodynamic equilibrium quality** $x_e = (h - h_f)/h_{fg}$ is simply a dimensionless enthalpy coordinate: $x_e < 0$ in subcooled liquid (where local wall nucleation can still produce non-zero actual $x > 0$ and void fraction $\alpha > 0$), and $x_e > 1$ in superheated steam.

Defining the phase **superficial velocities** (volumetric fluxes divided by total channel area $A$) connects mass flux $G$ to phase kinematics:

$$j_g = \frac{G x}{\rho_g}, \qquad j_f = \frac{G (1 - x)}{\rho_f}, \qquad j = j_g + j_f.$$

If vapor occupies cross-sectional area fraction $\alpha$ (the **void fraction**) and liquid occupies $(1 - \alpha)$, the actual area-averaged phase velocities are $v_g = j_g / \alpha$ and $v_f = j_f / (1 - \alpha)$.

## 2. Fundamental Slip Relation and Zuber–Findlay Drift-Flux Closure

Because buoyancy and radial velocity profiles accelerate vapor faster than liquid in upward heated channels, the **slip ratio** $S = v_g / v_f$ typically exceeds unity ($S > 1$). Eliminating $v_g$ and $v_f$ yields the exact kinematic void–quality identity:

$$\alpha = \frac{1}{1 + \left(\frac{1 - x}{x}\right)\left(\frac{\rho_g}{\rho_f}\right) S}.$$

Setting $S = 1$ recovers the **Homogeneous Equilibrium Model (HEM)**, which predicts higher void fractions than separated flow whenever $S > 1$. To capture both non-uniform radial void/velocity profiles and local relative buoyancy drift systematically, Zuber and Findlay expressed the void-weighted vapor velocity as:

$$\frac{\langle j_g \rangle}{\langle \alpha \rangle} = C_0 \langle j \rangle + V_{gj} \quad \Longrightarrow \quad \langle \alpha \rangle = \frac{\langle j_g \rangle}{C_0 \langle j \rangle + V_{gj}}.$$

Here the **distribution parameter** $C_0 > 1$ (typically $1.05\text{–}1.20$ in upward bubbly/churn flow) reflects the tendency of bubbles to concentrate near the high-velocity channel centerline, while the **weighted mean drift velocity** $V_{gj}$ ($\text{m/s}$) captures local buoyancy rise relative to the mixture volumetric flux. Both $C_0 > 1$ and $V_{gj} > 0$ raise $v_g$ relative to $j$, thereby reducing $\langle \alpha \rangle$ compared with HEM.

## 3. Worked Example: Slip-Ratio vs. Drift-Flux Void Fraction

Consider synthetic saturated water–steam flow at $G = 2200\text{ kg/(m}^2\cdot\text{s)}$, $x = 0.140$, $\rho_f = 740.0\text{ kg/m}^3$, and $\rho_g = 36.0\text{ kg/m}^3$:

1. **Superficial velocities:**
   $$j_g = \frac{2200 \times 0.140}{36.0} = 8.5556\text{ m/s}, \qquad j_f = \frac{2200 \times 0.860}{740.0} = 2.5568\text{ m/s}, \qquad j = 11.1123\text{ m/s}.$$
2. **Homogeneous ($S = 1$) vs. separated ($S = 1.75$) void fraction:**
   $$\alpha_{\text{HEM}} = \frac{1}{1 + \frac{0.860}{0.140}\frac{36.0}{740.0}(1.0)} = 0.7699, \qquad \alpha_{\text{slip}} = \frac{1}{1 + (0.29886)(1.75)} = 0.6566.$$
3. **Zuber–Findlay drift-flux ($C_0 = 1.13$, $V_{gj} = 0.24\text{ m/s}$):**
   $$\langle \alpha \rangle = \frac{8.5556}{1.13(11.1123) + 0.24} = \frac{8.5556}{12.7969} = 0.6686.$$
   The corresponding effective slip ratio is $S_{\text{eff}} = \frac{x}{1-x}\frac{\rho_f}{\rho_g}\frac{1-\alpha}{\alpha} = 1.658$.

## 4. Assumptions and Boundaries

One-dimensional area averaging neglects transient droplet entrainment in annular mist flow and counter-current flooding limits where liquid drains downward against upward steam. Empirical $(C_0, V_{gj})$ pairs depend on flow-regime geometry and pressure and cannot be extrapolated blindly across channel diameters or non-vertical orientations. All parameters are synthetic teaching data.
