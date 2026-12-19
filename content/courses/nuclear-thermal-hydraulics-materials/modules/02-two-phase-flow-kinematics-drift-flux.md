# Two-Phase Flow Kinematics: Quality, Void Fraction, Slip Ratio, and Drift-Flux Closure

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Flow Quality, Equilibrium Quality, and Phase Superficial Velocities

Once subcooled wall nucleation or saturated boiling begins in a heated nuclear channel, liquid and vapor coexist with large density contrast ($\rho_f / \rho_g \approx 20$ in high-pressure water and $> 1000$ near atmospheric pressure). Two distinct quality definitions must never be conflated:

- **Actual flow quality** $x = \dot{m}_g / (\dot{m}_g + \dot{m}_f) \in [0, 1]$ is the fraction of total mass flow rate moving as vapor.
- **Thermodynamic equilibrium quality** $x_e = (h - h_f)/h_{fg}$ is a dimensionless bulk enthalpy coordinate: $x_e < 0$ in subcooled liquid (where wall nucleation can still create actual $x > 0$ and $\alpha > 0$) and $x_e > 1$ in superheated steam. Only in saturated thermal equilibrium does $x = x_e$.

For channel area $A$, the **superficial velocities** (volumetric fluxes) represent each phase's velocity if it flowed alone through the full cross-section:

$$j_g = \frac{G x}{\rho_g}, \qquad j_f = \frac{G(1 - x)}{\rho_f}, \qquad j = j_g + j_f, \qquad \beta = \frac{j_g}{j}.$$

If vapor instantaneously occupies cross-sectional area fraction $\alpha$ (**void fraction**) and liquid occupies $(1 - \alpha)$, phase continuity links actual area-averaged phase velocities directly to superficial velocities: $v_g = j_g / \alpha$ and $v_f = j_f / (1 - \alpha)$.

## 2. First-Principles Derivation

### 2.1 Area-Averaged Continuity and the Fundamental Slip Relation

Define the cross-sectional area average $\langle \psi \rangle \equiv \frac{1}{A}\int_A \psi\,dA$ and void-weighted average $\langle\langle \psi \rangle\rangle_g \equiv \frac{\langle \alpha_{\text{loc}} \psi \rangle}{\langle \alpha_{\text{loc}} \rangle}$, with cross-sectional void fraction $\alpha \equiv \langle \alpha_{\text{loc}} \rangle$. Integrating local phase mass fluxes across constant-density phases yields exact area-averaged continuity:

$$\dot{m}_g = x G A = \rho_g A \langle j_g \rangle = \rho_g A \alpha v_g, \qquad \dot{m}_f = (1 - x) G A = \rho_f A \langle j_f \rangle = \rho_f A (1 - \alpha) v_f,$$

where $v_g = \langle j_g \rangle / \alpha$ and $v_f = \langle j_f \rangle / (1 - \alpha)$. Dividing these two equations eliminates $G$ and $A$:

$$\frac{x}{1 - x} = \frac{\rho_g}{\rho_f}\,\frac{\alpha}{1 - \alpha}\,\frac{v_g}{v_f}.$$

Introducing the **slip ratio** $S \equiv v_g / v_f$ and solving for $\alpha$ (and inversely for $S$) proves the fundamental kinematic void–quality identity:

$$\alpha = \frac{1}{1 + \left(\frac{1 - x}{x}\right)\left(\frac{\rho_g}{\rho_f}\right) S}, \qquad S = \left(\frac{x}{1 - x}\right)\left(\frac{\rho_f}{\rho_g}\right)\left(\frac{1 - \alpha}{\alpha}\right).$$

Because $\rho_g / \rho_f \ll 1$, even small mass quality ($x = 0.10$) yields large void fraction ($\alpha > 0.55$). Differentiating gives $\frac{\partial \alpha}{\partial S} = -\alpha^2\left(\frac{1-x}{x}\right)\left(\frac{\rho_g}{\rho_f}\right) < 0$, proving that positive slip ($S > 1$, vapor outrunning liquid) strictly lowers void fraction below the no-slip limit.

### 2.2 Zuber–Findlay Drift-Flux Derivation

Empirical slip correlations merge two distinct mechanisms by which vapor outruns liquid: (i) **radial profile covariance**, where vapor concentrates in the fast core rather than the slow wall layer, and (ii) **local relative buoyancy drift** between vapor and surrounding mixture. Zuber and Findlay (1965) decoupled these effects exactly starting from the local drift velocity $v_{gj,\text{loc}} \equiv v_{g,\text{loc}} - j_{\text{loc}}$:

$$j_{g,\text{loc}} = \alpha_{\text{loc}} v_{g,\text{loc}} = \alpha_{\text{loc}} j_{\text{loc}} + \alpha_{\text{loc}} v_{gj,\text{loc}}.$$

Applying the cross-sectional area average $\langle \cdot \rangle$ term by term yields:

$$\langle j_g \rangle = \langle \alpha_{\text{loc}} j_{\text{loc}} \rangle + \langle \alpha_{\text{loc}} v_{gj,\text{loc}} \rangle.$$

Because the average of a product differs from the product of averages whenever radial profiles are non-uniform, divide both sides by $\langle \alpha \rangle$ and normalize the first term by $\langle j \rangle$:

$$\frac{\langle j_g \rangle}{\langle \alpha \rangle} = \underbrace{\frac{\langle \alpha_{\text{loc}} j_{\text{loc}} \rangle}{\langle \alpha \rangle \langle j \rangle}}_{C_0}\,\langle j \rangle + \underbrace{\frac{\langle \alpha_{\text{loc}} v_{gj,\text{loc}} \rangle}{\langle \alpha \rangle}}_{V_{gj}} = C_0 \langle j \rangle + V_{gj}.$$

Solving for $\langle \alpha \rangle$ gives the **Zuber–Findlay drift-flux closure**:

$$\langle \alpha \rangle = \frac{\langle j_g \rangle}{C_0 \langle j \rangle + V_{gj}} = \frac{\beta}{C_0 + V_{gj} / \langle j \rangle}.$$

Here $C_0$ is the dimensionless **distribution parameter**. For power-law axisymmetric profiles $j/j_{\max} = 1 - (r/R)^m$ and $\alpha/\alpha_{\max} = 1 - (r/R)^n$, exact area integration gives $C_0 = \frac{m + 2}{m + n + 2}\left(1 + \frac{n}{2}\right) > 1$ whenever void peaks at the centerline ($C_0 \approx 1.1\text{–}1.2$ in turbulent flow; up to $1.5$ in laminar flow), whereas wall-peaked subcooled nucleation can momentarily produce $C_0 < 1$. The **weighted mean drift velocity** $V_{gj}$ ($\text{m/s}$) captures local buoyancy against interfacial drag, scaling as $V_{gj} \approx 1.41\left[\sigma g (\rho_f - \rho_g)/\rho_f^2\right]^{1/4}$ in churn-turbulent flow and $0.35\sqrt{g D_h (\rho_f - \rho_g)/\rho_f}$ in slug flow.

### 2.3 HEM Limit ($S = 1, C_0 = 1, V_{gj} = 0$) and Effective Slip Equivalence

Setting $C_0 = 1$ (flat radial profiles) and $V_{gj} = 0$ (zero local drift) collapses the drift-flux equation identically to the **Homogeneous Equilibrium Model (HEM)**:

$$\langle \alpha \rangle_{\text{HEM}} = \frac{\langle j_g \rangle}{\langle j \rangle} = \beta = \frac{1}{1 + \left(\frac{1 - x}{x}\right)\left(\frac{\rho_g}{\rho_f}\right)},$$

which reproduces the slip identity at $S = 1$. For general $(C_0, V_{gj})$, substituting $\langle \alpha \rangle = \frac{\beta}{C_0 + V_{gj}/\langle j \rangle}$ into the inverse slip ratio gives the exact effective slip:

$$S_{\text{eff}} = \frac{1 - \langle \alpha \rangle}{\frac{1}{C_0 + V_{gj}/\langle j \rangle} - \langle \alpha \rangle}.$$

Whenever $C_0 + V_{gj}/\langle j \rangle > 1$, the denominator is strictly smaller than $1 - \langle \alpha \rangle$, enforcing $S_{\text{eff}} > 1$ and $\langle \alpha \rangle < \alpha_{\text{HEM}}$. Plotting $v_g = \langle j_g \rangle / \langle \alpha \rangle$ against $\langle j \rangle$ yields a line of slope $C_0$ and intercept $V_{gj}$, enabling experimental parameter separation across flow rates.

## 3. Quantitative Scaling and Regime Comparison

| Two-Phase Flow Regime | Void Range $\langle \alpha \rangle$ | Distribution Parameter $C_0$ | Drift Velocity $V_{gj}$ Scaling | Effective Slip $S_{\text{eff}}$ | Governing Kinematic Physics |
| --- | --- | --- | --- | --- | --- |
| Homogeneous Equilibrium (HEM) | Any $0 < \alpha < 1$ | $1.00$ | $0$ | $1.00$ | Flat profiles, zero drift; upper bound on $\alpha$ |
| Subcooled wall-peaked bubbly | $0 < \alpha \lesssim 0.15$ | $0.80\text{–}1.00$ | $0.10\text{–}0.20\text{ m/s}$ | $\approx 0.9\text{–}1.1$ | Nucleating bubbles cling in slow wall layer |
| Core-peaked bubbly | $0.05 \lesssim \alpha \lesssim 0.25$ | $1.10\text{–}1.20$ | $1.53[\sigma g \Delta\rho/\rho_f^2]^{1/4}(1-\alpha)^{1.75}$ | $1.1\text{–}1.5$ | Lateral lift focuses bubbles in fast core |
| Slug / Taylor-bubble | $0.25 \lesssim \alpha \lesssim 0.55$ | $1.20$ | $0.35\sqrt{g D_h \Delta\rho/\rho_f}$ | $1.4\text{–}2.2$ | Channel-filling vapor slugs; $D_h$-dependent |
| Churn-turbulent | $0.45 \lesssim \alpha \lesssim 0.75$ | $1.10\text{–}1.20$ | $1.41[\sigma g \Delta\rho/\rho_f^2]^{1/4}$ | $1.5\text{–}2.5$ | Oscillatory liquid bridges; $D_h$-independent |
| Annular film + vapor core | $\alpha \gtrsim 0.75$ | $1.00\text{–}1.05$ | Governed by interfacial shear | $2.0\text{–}5.0+$ | Fast vapor core shears thin wall liquid film |

## 4. Worked Example: Slip-Ratio vs. Drift-Flux Void Fraction

Consider synthetic saturated water–steam flow at $G = 2200\text{ kg/(m}^2\cdot\text{s)}$, $x = 0.140$, $\rho_f = 740.0\text{ kg/m}^3$, and $\rho_g = 36.0\text{ kg/m}^3$:

1. **Superficial velocities and volumetric flow fraction:**
   $$j_g = \frac{2200 \times 0.140}{36.0} = 8.5556\text{ m/s}, \qquad j_f = \frac{2200 \times 0.860}{740.0} = 2.5568\text{ m/s}, \qquad j = 11.1123\text{ m/s}.$$
2. **Homogeneous ($S = 1$) vs. separated ($S = 1.75$) void fraction:**
   $$\alpha_{\text{HEM}} = \frac{1}{1 + \frac{0.860}{0.140}\frac{36.0}{740.0}(1.0)} = 0.7699, \qquad \alpha_{\text{slip}} = \frac{1}{1 + (0.29886)(1.75)} = 0.6566.$$
3. **Zuber–Findlay drift-flux ($C_0 = 1.13$, $V_{gj} = 0.24\text{ m/s}$):**
   $$\langle \alpha \rangle = \frac{8.5556}{1.13(11.1123) + 0.24} = \frac{8.5556}{12.7969} = 0.6686.$$
   Phase velocities are $v_g = 12.797\text{ m/s}$ and $v_f = 7.715\text{ m/s}$, yielding effective slip $S_{\text{eff}} = 1.658$. At this high flux, profile covariance $C_0 j = 12.56\text{ m/s}$ accounts for $98.1\%$ of the denominator while $V_{gj}$ accounts for $1.9\%$; at low natural-circulation flux ($j \sim 0.5\text{ m/s}$), $V_{gj}$ dominates void reduction.

## 5. Model Breakdown and Engineering Confounders

- **Counter-current flow limitation (CCFL):** When liquid drains downward against upward steam ($j_f < 0, j_g > 0$), interfacial shear arrests falling films above the Wallis flooding envelope $j_g^{*1/2} + m j_f^{*1/2} = C_W$, outside co-current $(C_0, V_{gj})$ validity.
- **Annular droplet entrainment (three-field kinematics):** High-speed steam strips droplets from the wall film into the core; because droplets travel near $v_g$ while the film lags at $v_{\text{film}} \ll v_g$, a single liquid velocity $v_f$ blurs distinct momentum fields.
- **Subcooled void non-equilibrium ($x \ne x_e$):** Downstream of OSV, bulk $x_e < 0$ coexists with actual $x > 0$; substituting $x_e$ directly into slip or drift-flux formulas yields unphysical negative $\alpha$ unless a profile-fit closure maps $x_e \mapsto x$.
- **Single-point $(C_0, V_{gj})$ non-identifiability:** At a single mixture flux $\langle j \rangle$, infinitely many $(C_0, V_{gj})$ pairs reproduce the same $\langle \alpha \rangle$ yet diverge between low-flow natural circulation and high-flow forced convection; separating $C_0$ from $V_{gj}$ requires wide-range $\langle j \rangle$ sweeps.

One-dimensional area averaging neglects annular droplet entrainment and counter-current flooding limits, and empirical $(C_0, V_{gj})$ closures cannot be extrapolated across geometries or orientations. All parameters are synthetic teaching data without licensing relevance.
