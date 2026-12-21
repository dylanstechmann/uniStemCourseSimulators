# Electrophoretic and Microfluidic Separations: Electroosmotic Mobility, Joule Heating, and Taylor Dispersion

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Electrophoretic Migration and Electroosmotic Flow (EOF)

Capillary electrophoresis (CE) separates charged species inside narrow-bore fused-silica capillaries (inner diameter $d_c \approx 25\text{–}75\ \mu\text{m}$, total length $L_t$, effective length to detector $L_d$) under a uniform axial electric field $E = V / L_t$. Balancing electrical driving force $q E$ against Stokes viscous drag $6\pi\eta r v_{\text{ep}}$ defines an ion's **electrophoretic mobility** $\mu_{\text{ep}}$:

$$v_{\text{ep}} = \mu_{\text{ep}} E, \qquad \mu_{\text{ep}} = \frac{q}{6\pi\eta r}.$$

Cations have $\mu_{\text{ep}} > 0$, neutrals have $\mu_{\text{ep}} = 0$, and anions have $\mu_{\text{ep}} < 0$.

Above $\text{pH} \approx 3$, deprotonated silanol groups ($\text{SiO}^-$) on the capillary wall attract a diffuse electrical double layer of mobile buffer cations of thickness $\lambda_D$ (Debye length, typically $1\text{–}10\text{ nm}$). Applying axial field $E$ drags this hydrated cation sheath toward the cathode, driving bulk **electroosmotic flow (EOF)** with a nearly flat, plug-like velocity profile across the capillary core:

$$v_{\text{eo}} = \mu_{\text{eo}} E, \qquad \mu_{\text{eo}} = \frac{\varepsilon\zeta}{\eta},$$

where $\varepsilon$ is buffer permittivity and $\zeta$ is wall zeta potential magnitude. Because EOF sweeps bulk solution faster than most anionic mobilities ($|\mu_{\text{eo}}| > |\mu_{\text{ep,anion}}|$ at neutral or basic pH), cations, neutrals, and anions all migrate past a single cathodic detector with **apparent mobility** $\mu_{\text{app}}$ and migration time $t_m$:

$$\mu_{\text{app}} = \mu_{\text{ep}} + \mu_{\text{eo}}, \qquad t_m = \frac{L_d}{v_{\text{app}}} = \frac{L_d L_t}{(\mu_{\text{ep}} + \mu_{\text{eo}}) V}.$$

Neutral markers travel purely at $v_{\text{eo}}$, allowing direct calibration of $\mu_{\text{eo}} = L_d L_t / (t_{\text{eo}} V)$.

## 2. Diffusion-Limited CE Efficiency, Joule Heating, and Pressure-Driven Taylor–Aris Dispersion

Because open-tube CE eliminates stationary packing ($A = 0$) and flat EOF plug flow eliminates pressure-driven radial velocity shear ($C_M = 0$ ideally), axial molecular diffusion ($D$) is the sole theoretical band-broadening source. Since spatial variance grows as $\sigma_x^2 = 2 D t_m$, ideal plate count $N$ scales linearly with voltage $V$ and is **independent of capillary length** when $L_d \approx L_t$:

$$N = \frac{L_d^2}{2 D t_m} = \frac{\mu_{\text{app}} V}{2 D}\left(\frac{L_d}{L_t}\right).$$

Raising $V$ boosts $N$ linearly until volumetric **Joule heating** ($P_{\text{vol}} = \kappa_{\text{cond}} E^2$) generates a radial temperature rise $\Delta T_{\max} \propto \kappa_{\text{cond}} E^2 r_c^2 / (4 k_{\text{th}})$ that bows the viscosity profile and re-introduces parabolic dispersion, detected experimentally as an upward deviation in an **Ohm's law plot** ($I_{\text{curr}}$ vs. $V$).

By contrast, pressure-driven Poiseuille flow in microfluidic tubes of radius $R_c$ and mean velocity $\bar{u}$ inherently possesses a parabolic profile $u(r) = 2\bar{u}(1 - r^2/R_c^2)$. Under long-time mixing ($t \gg R_c^2/D$), **Taylor–Aris dispersion** amplifies axial diffusivity quadratically with Péclet number $\text{Pe} = \bar{u} R_c / D$:

$$D_{\text{eff}} = D + \frac{\bar{u}^2 R_c^2}{48 D} = D\left(1 + \frac{\text{Pe}^2}{48}\right).$$

## 3. First-Principles Derivation: Helmholtz–Smoluchowski Plug Flow, Cylindrical Joule Conduction, Taylor Plate Height, and Counter-EOF Resolution

### 3.1 Helmholtz–Smoluchowski Derivation of Plug-Like Electroosmotic Mobility

Near a negatively charged silica wall ($y = 0$, local coordinate $y$ pointing into the fluid, $\lambda_D \ll r_c$), electrostatic potential $\psi(y)$ and excess mobile charge density $\rho_e(y)$ obey the 1D Poisson equation $\varepsilon\frac{d^2\psi}{dy^2} = -\rho_e(y)$. Under a uniform axial electric field $E$ with zero pressure gradient ($dP/dx = 0$), steady laminar viscous shear balances electrostatic body force:

$$\eta\frac{d^2 u}{dy^2} + \rho_e(y)\,E = 0 \implies \eta\frac{d^2 u}{dy^2} = \varepsilon E \frac{d^2\psi}{dy^2}.$$

Integrate once from the electrically neutral capillary core ($y \to \infty$, where $\psi = 0$, $d\psi/dy = 0$, and $du/dy = 0$):

$$\eta\frac{du}{dy} = \varepsilon E \frac{d\psi}{dy}.$$

Integrate a second time from the shear plane ($y = 0$, where no-slip imposes $u = 0$ and $\psi = -\zeta$ for a negative wall) out to the bulk core ($u = v_{\text{eo}}$, $\psi = 0$):

$$\eta\,(v_{\text{eo}} - 0) = \varepsilon E\,(0 - (-\zeta)) \implies v_{\text{eo}} = \frac{\varepsilon\zeta}{\eta}\,E, \qquad \mu_{\text{eo}} = \frac{\varepsilon\zeta}{\eta}.$$

Notice the remarkable fluid-mechanical result: velocity rises from $0$ to $v_{\text{eo}}$ entirely inside the nanometer-scale double layer ($y \sim \lambda_D \ll r_c$), leaving $du/dy = 0$ across $> 99.9\%$ of the capillary cross section! Unlike Poiseuille flow ($v_{\text{Pois}} \propto r_c^2 \Delta P / \eta$), $\mu_{\text{eo}}$ is **independent of capillary radius** $r_c$, preserving flat plug transport even in $25\ \mu\text{m}$ bores.

### 3.2 Cylindrical Steady-State Joule-Heating Temperature Profile

Passing ionic current density $J = \kappa_{\text{cond}} E$ through a buffer of electrical conductivity $\kappa_{\text{cond}}$ ($\text{S/m}$) and thermal conductivity $k_{\text{th}}$ ($\text{W/(m}\cdot\text{K)}$) generates uniform volumetric heat $P_{\text{vol}} = J E = \kappa_{\text{cond}} E^2$ ($\text{W/m}^3$). In steady axisymmetric cylindrical conduction without axial gradients:

$$\frac{1}{r}\frac{d}{dr}\!\left(r\,k_{\text{th}}\frac{dT}{dr}\right) + \kappa_{\text{cond}} E^2 = 0.$$

Multiply by $r$, integrate once using centerline symmetry ($dT/dr|_{r=0} = 0$ so the integration constant vanishes), and divide by $r k_{\text{th}}$:

$$\frac{dT}{dr} = -\frac{\kappa_{\text{cond}} E^2}{2 k_{\text{th}}}\,r.$$

Integrating a second time from arbitrary radius $r$ to the cooled inner wall at $r = r_c$ ($T(r_c) = T_w$) yields the exact parabolic radial temperature profile and maximum centerline temperature rise:

$$T(r) - T_w = \frac{\kappa_{\text{cond}} E^2}{4 k_{\text{th}}}\left(r_c^2 - r^2\right), \qquad \Delta T_{\max} = T(0) - T_w = \frac{\kappa_{\text{cond}} E^2 r_c^2}{4 k_{\text{th}}}.$$

Because aqueous viscosity falls by $\approx 2\%\text{ K}^{-1}$, a radial $\Delta T_{\max}$ of $5\text{ K}$ lowers centerline viscosity by $\approx 10\%$ relative to the wall, allowing ions along the axis to migrate $10\%$ faster than near the wall and destroying plug-flow efficiency! Because $\Delta T_{\max} \propto r_c^2$, halving capillary radius slashes thermal radial dispersion by $4\times$ (and thermal-dispersion plate height scales as $r_c^6$!).

### 3.3 Taylor–Aris Hydrodynamic Plate Height and Counter-EOF CE Resolution

In pressure-driven flow through a circular microchannel of radius $R_c$, converting $D_{\text{eff}} = D(1 + \text{Pe}^2/48)$ into effective chromatographic plate height $H_{\text{Taylor}} = \sigma_x^2 / L = 2 D_{\text{eff}} t / (\bar{u} t) = 2 D_{\text{eff}} / \bar{u}$ yields a pure Golay-like velocity curve:

$$H_{\text{Taylor}}(\bar{u}) = \frac{2 D}{\bar{u}} + \frac{R_c^2}{24 D}\,\bar{u}.$$

Setting $dH_{\text{Taylor}}/d\bar{u} = 0$ shows minimum dispersion occurs at $\bar{u}_{\text{opt}} = \frac{\sqrt{48}\,D}{R_c}$ (i.e., $\text{Pe}_{\text{opt}} = \sqrt{48} \approx 6.93$), giving $H_{\min} = \frac{2 R_c}{\sqrt{12}} \approx 0.577\,R_c$. For wide parallel-plate slits of half-height $h$, the denominator $48$ becomes $105/2 = 52.5$ in $h^2$ (or $210$ in full height $2h$).

Returning to CE, for two closely migrating ions with average apparent mobility $\bar{\mu}_{\text{app}} = \bar{\mu}_{\text{ep}} + \mu_{\text{eo}}$ and mobility difference $\Delta\mu_{\text{ep}}$, substituting $\Delta t_m / \bar{t}_m \approx \Delta\mu_{\text{ep}} / \bar{\mu}_{\text{app}}$ and $W = 4\bar{t}_m/\sqrt{N}$ into $R_s = \Delta t_m / W$ proves the **CE resolution equation**:

$$R_s = \frac{\sqrt{N}}{4}\left(\frac{\Delta\mu_{\text{ep}}}{\bar{\mu}_{\text{ep}} + \mu_{\text{eo}}}\right) = \frac{1}{4}\sqrt{\frac{V L_d}{2 D L_t}}\,\frac{\Delta\mu_{\text{ep}}}{\sqrt{\bar{\mu}_{\text{ep}} + \mu_{\text{eo}}}}.$$

Notice the extraordinary trade-off: making EOF oppose analyte migration so that $\mu_{\text{eo}} \to -\bar{\mu}_{\text{ep}}$ drives the denominator $\sqrt{\bar{\mu}_{\text{ep}} + \mu_{\text{eo}}} \to 0$ and sends $R_s \to \infty$—at the direct price of diverging migration time $t_m \propto (\bar{\mu}_{\text{ep}} + \mu_{\text{eo}})^{-1} \to \infty$!

## 4. Quantitative Scaling and Regime Comparison

| Electrokinetic / Microfluidic Regime | Velocity Profile | Plate Height / Dispersion Scaling | Radius ($r_c$ or $R_c$) Dependence | Primary Design Limit |
| --- | --- | --- | --- | --- |
| Ideal CZE (diffusion-limited) | Flat plug ($v_{\text{eo}} = \varepsilon\zeta E/\eta$) | $N = \frac{\mu_{\text{app}} V}{2 D}\frac{L_d}{L_t}$ | Independent of $r_c$ (while $\lambda_D \ll r_c$) | Finite injection plug $l_{\text{inj}}^2/12$ |
| Counter-EOF high-resolution CZE | Flat plug opposing ion drift | $R_s \propto \Delta\mu_{\text{ep}}/\sqrt{\bar{\mu}_{\text{app}}}$ | Independent of $r_c$ | Diverging run time $t_m \to \infty$ |
| Joule-heated CZE (high $E$, high $\kappa$) | Thermally bowed parabola | $\Delta T_{\max} = \kappa_{\text{cond}} E^2 r_c^2 / (4 k_{\text{th}})$ | $\Delta T_{\max} \propto r_c^2$ (plate loss $\propto r_c^6$) | Upward break in Ohm's law plot ($I$ vs. $V$) |
| Low-$\text{Pe}$ pressure microchannel | Parabolic Poiseuille | $D_{\text{eff}} \approx D$, $H \approx 2 D/\bar{u}$ | Negligible shear broadening ($\text{Pe} \ll 7$) | Extremely slow throughput |
| High-$\text{Pe}$ pressure microchannel | Parabolic Poiseuille | $D_{\text{eff}} \approx \frac{\bar{u}^2 R_c^2}{48 D}$, $H \approx \frac{\bar{u} R_c^2}{24 D}$ | $H \propto R_c^2$ (shrinking $R_c$ cuts dispersion) | Rapid band smearing without channel miniaturization |

## 5. Worked Example: CE Migration, Ideal Plates, Joule Temperature Rise, and Taylor Dispersion

1. **CE mobility and migration time:** Consider a synthetic capillary ($L_t = 0.600\text{ m}$, $L_d = 0.500\text{ m}$, inner radius $r_c = 37.5\ \mu\text{m}$) operated at $V = 20{,}000\text{ V}$ ($E = 33{,}333\text{ V/m}$) where a neutral EOF marker arrives at $t_{\text{eo}} = 150.0\text{ s}$.
   - Electroosmotic mobility:
     $$\mu_{\text{eo}} = \frac{0.500 \times 0.600}{150.0 \times 20{,}000} = 1.000 \times 10^{-7}\text{ m}^2/(\text{V}\cdot\text{s})\quad (= 1.000 \times 10^{-3}\text{ cm}^2/(\text{V}\cdot\text{s})).$$
   - A synthetic anion `SynthAnion-10` with $\mu_{\text{ep}} = -3.00 \times 10^{-8}\text{ m}^2/(\text{V}\cdot\text{s})$ and $D = 6.00 \times 10^{-10}\text{ m}^2/\text{s}$ has $\mu_{\text{app}} = 7.00 \times 10^{-8}\text{ m}^2/(\text{V}\cdot\text{s})$, migrating at:
     $$t_m = \frac{0.500 \times 0.600}{(7.00 \times 10^{-8})(20{,}000)} = 214.3\text{ s}, \qquad N_{\text{ideal}} = \frac{(7.00 \times 10^{-8})(20{,}000)}{2(6.00 \times 10^{-10})}\left(\frac{0.500}{0.600}\right) = 972{,}222\text{ plates}.$$
2. **Joule-heating temperature check:** With aqueous buffer $\kappa_{\text{cond}} = 0.500\text{ S/m}$ and $k_{\text{th}} = 0.600\text{ W/(m}\cdot\text{K)}$ at $E = 33{,}333\text{ V/m}$:
   $$\Delta T_{\max} = \frac{0.500 \times (33{,}333)^2 \times (3.75 \times 10^{-5})^2}{4 \times 0.600} = 0.326\text{ K},$$
   safely within linear Ohm's-law operation—whereas enlarging capillary radius $4\times$ to $r_c = 150\ \mu\text{m}$ jumps $\Delta T_{\max}$ by $16\times$ to $5.21\text{ K}$, degrading plug efficiency severely.
3. **Taylor–Aris dispersion in a pressure-driven microtube:** For $R_c = 50.0\ \mu\text{m}$, $\bar{u} = 2.00\text{ mm/s}$ ($2.00 \times 10^{-3}\text{ m/s}$), and $D = 5.00 \times 10^{-10}\text{ m}^2/\text{s}$, the Péclet number is $\text{Pe} = \frac{(2.00 \times 10^{-3})(5.00 \times 10^{-5})}{5.00 \times 10^{-10}} = 200.0$, giving:
   $$D_{\text{eff}} = 5.00 \times 10^{-10}\left(1 + \frac{200.0^2}{48}\right) = 4.172 \times 10^{-7}\text{ m}^2/\text{s},$$
   an $834\times$ amplification over pure molecular diffusion!

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Finite injection-plug variance ($\sigma_{\text{inj}}^2 = l_{\text{inj}}^2 / 12$):** Ideal $N \sim 10^6$ assumes an infinitely narrow starting zone. If hydrodynamic injection loads a plug of length $l_{\text{inj}} = 3\text{ mm}$, its variance $\sigma_{\text{inj}}^2 = 0.75\text{ mm}^2$ easily dwarfs diffusive variance $2 D t_m = 0.257\text{ mm}^2$ and caps practical plates below $300{,}000$ unless field-amplified sample stacking is used.
2. **Electromigration dispersion (conductivity mismatch):** Whenever analyte ion mobility differs markedly from the background electrolyte co-ion at elevated sample concentration, the local electric field inside the zone distorts, turning symmetric Gaussians into broad triangular fronting or tailing peaks.
3. **Wall adsorption and $\zeta$-potential drift:** Positively charged peptides and proteins bind electrostatically to anionic $\text{SiO}^-$ walls, causing severe peak tailing and shifting local $\zeta(x)$, which generates internal backpressure gradients that spoil plug flow.
4. **Hydrostatic siphoning and short-time Taylor invalidity:** Even a $2\text{ mm}$ height difference between inlet and outlet buffer vials drives unwanted laminar Poiseuille siphoning inside a CE capillary. Likewise, the Taylor–Aris formula fails on very short microchannels ($L / \bar{u} \lesssim R_c^2 / D$) before solutes have had time to diffuse radially across the channel.

### 6.2 Scope Boundaries

All electrokinetic mobility, conduction, and dispersion formulas represent idealized continuum synthetic models. No high-voltage safety interlocks, capillary coating synthesis recipes, buffer preparation SOPs, or clinical capillary assays are supplied.
