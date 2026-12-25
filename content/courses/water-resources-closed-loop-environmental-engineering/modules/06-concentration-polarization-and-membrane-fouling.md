# Concentration Polarization, Osmotic Backpressure & Membrane Fouling Flux Decline

## Learning aims

In an idealized reverse-osmosis model (Module 5), dissolved salts stay uniformly mixed at bulk feed concentration $C_b$ all the way to the membrane surface. In every real crossflow membrane channel, however, convective water permeation sweeps rejected solutes continuously toward the active polyamide wall while molecular diffusion pushes them back into the bulk crossflow. The resulting steady boundary-layer pileup of retained ions—**concentration polarization (CP)**—triggers a triple operational penalty: higher wall osmotic pressure reduces net driving pressure, steeper wall-to-permeate concentration gradients increase salt passage, and elevated wall ion activities push sparingly soluble salts (calcite, gypsum, silica) past saturation long before bulk brine reaches saturation! Over hours and weeks, particulate cake layers, biofilms, and mineral scale add physical hydraulic resistance $R_f$ in series with intrinsic membrane resistance $R_m$. This module derives film-theory concentration polarization ($\mathrm{CP} = \exp(J_w/k_m)$), exact polarized salt rejection, resistance-in-series and constant-pressure cake-filtration flux decline laws, and the Silt Density Index ($\mathrm{SDI}_{15}$) fouling screen.

## Boundary-layer mass transfer and crossflow hydrodynamics

Inside a thin concentration boundary layer of thickness $\delta_c$ adjacent to the membrane wall, crossflow velocity slows toward zero (no-slip condition) while perpendicular water permeation carries solute toward the wall at convective flux $J_w C$. Rejected ions cannot pass through the membrane, so concentration climbs from bulk $C_b$ at $y = \delta_c$ up to wall value $C_m > C_b$ at $y = 0$, driving a backward Fickian diffusive flux $-D_s (dC/dy)$ away from the wall. The boundary-layer mass-transfer coefficient $k_m = D_s / \delta_c$ ($\mathrm{m/s}$ or $\mathrm{LMH}$) scales with crossflow channel Sherwood correlations of the form

$$
Sh = \frac{k_m\,d_h}{D_s} = a\,Re^{0.5}\,Sc^{0.33},
$$

where $d_h$ is spacer channel hydraulic diameter, $Re$ is crossflow Reynolds number, and $Sc = \mu / (\rho_w D_s)$ is the Schmidt number. Raising crossflow velocity or installing turbulence-promoting feed spacers thins $\delta_c$, raises $k_m$, and suppresses concentration polarization—at the cost of higher axial channel pressure drop!

## Derivation: film-theory concentration polarization, polarized rejection, and fouling flux decline

### 1. Concentration polarization modulus $\mathrm{CP}$

At steady state across the concentration boundary layer ($0 \le y \le \delta_c$, with coordinate $y$ pointing from the membrane wall into the bulk fluid), the net solute flux toward the membrane equals the solute flux actually crossing into the permeate, $J_w C_p$:

$$
J_w\,C(y) + D_s\,\frac{dC}{dy} = J_w\,C_p \implies \frac{dC}{C - C_p} = -\frac{J_w}{D_s}\,dy.
$$

Integrating from the membrane wall ($y = 0$, $C = C_m$) to the outer edge of the boundary layer ($y = \delta_c$, $C = C_b$) yields

$$
\ln\!\left(\frac{C_b - C_p}{C_m - C_p}\right) = -\frac{J_w\,\delta_c}{D_s} = -\frac{J_w}{k_m}.
$$

Inverting and exponentiating defines the dimensionless **concentration polarization modulus ($\mathrm{CP}$)**:

$$
\mathrm{CP} = \frac{C_m - C_p}{C_b - C_p} = \exp\!\left(\frac{J_w}{k_m}\right).
$$

When intrinsic salt rejection is high ($C_p \ll C_b$), $\mathrm{CP} \approx C_m / C_b$. Because $\mathrm{CP}$ depends **exponentially** on the Péclet-like flux ratio $J_w / k_m$, pushing flux too hard at sluggish crossflow causes runaway polarization: at $J_w / k_m = 0.20$, $\mathrm{CP} = 1.22$; at $J_w / k_m = 0.40$, $\mathrm{CP} = 1.49$; and at $J_w / k_m = 0.80$, $\mathrm{CP} = 2.23$ (more than doubling salt concentration directly at the polyamide surface!).

### 2. Osmotic backpressure amplification and exact polarized salt rejection

Because wall osmotic pressure scales with wall ion concentration, $\Pi_m \approx \mathrm{CP}\,\Pi_b$, effective net driving pressure shrinks from $\Delta P - (\Pi_b - \Pi_p)$ down to

$$
\mathrm{NDP}_{\mathrm{eff}} = \Delta P - (\Pi_m - \Pi_p) \approx \Delta P - \mathrm{CP}\,\Pi_b.
$$

Now substitute the exact film-theory relation $C_m - C_p = \mathrm{CP}\,(C_b - C_p)$ directly into the Module 5 solution-diffusion solute balance $J_w C_p = B_s (C_m - C_p)$:

$$
J_w\,C_p = B_s\,\mathrm{CP}\,(C_b - C_p) \implies (J_w + \mathrm{CP}\,B_s)\,C_p = \mathrm{CP}\,B_s\,C_b \implies \frac{C_p}{C_b} = \frac{\mathrm{CP}\,B_s}{J_w + \mathrm{CP}\,B_s}.
$$

Consequently, the **observed (bulk) salt rejection** $R_{\mathrm{obs}} = 1 - C_p / C_b$ falls strictly below the **intrinsic (wall) salt rejection** $R_{\mathrm{int}} = 1 - C_p / C_m = J_w / (J_w + B_s)$:

$$
R_{\mathrm{obs}} = \frac{J_w}{J_w + \mathrm{CP}\,B_s} < R_{\mathrm{int}} = \frac{J_w}{J_w + B_s}.
$$

Notice that salt passage $\mathrm{SP}_{\mathrm{obs}} = 1 - R_{\mathrm{obs}}$ scales almost directly with $\mathrm{CP}$: a $\mathrm{CP} = 1.50$ boundary layer raises permeate salinity by nearly $+50\%$ even when the membrane polymer itself is completely undamaged!

### 3. Resistance-in-series fouling and constant-pressure cake-filtration flux decline

Writing pure-water permeability in Darcy hydraulic resistance form $A_w = 1 / (\mu R_m)$ (where $R_m$ is intrinsic clean-membrane resistance in $\mathrm{m^{-1}}$), deposition of a foulant cake or biofilm adds hydraulic resistance $R_f(t)$ in series with $R_m$:

$$
J_w(t) = \frac{\mathrm{NDP}_{\mathrm{eff}}}{\mu\,(R_m + R_f(t))} = \frac{J_0}{1 + R_f(t)/R_m}.
$$

In dead-end or weakly sheared cake filtration of a feed carrying foulant mass concentration $C_{\mathrm{foul}}$ ($\mathrm{kg/m^3}$) and specific cake resistance $\alpha_c$ ($\mathrm{m/kg}$), deposited foulant mass per unit membrane area grows linearly with cumulative specific permeate volume $V_{\mathrm{spec}}(t) = \int_0^t J_w\,dt'$, so $R_f(t) = \alpha_c C_{\mathrm{foul}} V_{\mathrm{spec}}(t)$. Substituting $J_w = dV_{\mathrm{spec}}/dt$ at constant net driving pressure $\mathrm{NDP}$ yields a separable ODE:

$$
\frac{dV_{\mathrm{spec}}}{dt} = \frac{\mathrm{NDP}}{\mu\,(R_m + \alpha_c C_{\mathrm{foul}} V_{\mathrm{spec}})} \implies \left(R_m + \alpha_c C_{\mathrm{foul}} V_{\mathrm{spec}}\right)\,dV_{\mathrm{spec}} = \frac{\mathrm{NDP}}{\mu}\,dt.
$$

Integrating from $V_{\mathrm{spec}}(0) = 0$, solving the quadratic for $V_{\mathrm{spec}}(t)$, and substituting back into $J_w(t)$ gives the classic **constant-pressure cake-filtration flux decline law**:

$$
\frac{1}{J_w(t)^2} = \frac{1}{J_0^2} + K_c\,t, \qquad K_c = \frac{2\,\mu\,\alpha_c\,C_{\mathrm{foul}}}{\mathrm{NDP}}, \qquad J_0 = \frac{\mathrm{NDP}}{\mu\,R_m}.
$$

Plotting $1 / J_w(t)^2$ versus elapsed filtration time $t$ yields a straight line of slope $K_c$ when compressible-free cake filtration controls fouling!

### 4. Silt Density Index ($\mathrm{SDI}_{15}$) pretreatment fouling screen

Before sending feedwater to spiral-wound RO elements, engineers screen colloidal fouling propensity via the standardized dead-end $0.45\ \mu\mathrm{m}$ membrane test: measure initial time $t_i$ to filter $500\ \mathrm{mL}$ at $207\ \mathrm{kPa}$, continue filtering for $T_f = 15\ \mathrm{min}$, and measure final time $t_f$ to filter another $500\ \mathrm{mL}$:

$$
\mathrm{SDI}_{15} = \frac{1 - t_i / t_f}{15}\times 100\ \mathrm{(\%/min)}.
$$

Spiral-wound RO teaching specifications typically target $\mathrm{SDI}_{15} \le 3.0\text{ to }5.0$ (note the mathematical ceiling: even if $t_f \to \infty$, $\mathrm{SDI}_{15}$ cannot exceed $100/15 = 6.67$).

## Fully worked example

Audit a synthetic brackish RO element operating at flux $J_w = 24.0\ \mathrm{LMH}$, crossflow mass-transfer coefficient $k_m = 60.0\ \mathrm{LMH}$, bulk channel osmotic pressure $\Pi_b = 0.500\ \mathrm{MPa}$ (negligible $\Pi_p$), applied transmembrane pressure $\Delta P = 1.800\ \mathrm{MPa}$, and salt permeability $B_s = 0.150\ \mathrm{LMH}$.

1. **Concentration polarization modulus and wall osmotic backpressure:**
   $$
   \mathrm{CP} = \exp\!\left(\frac{24.0}{60.0}\right) = \exp(0.400) = 1.4918.
   $$
   Wall osmotic pressure climbs nearly $50\%$ above bulk:
   $$
   \Pi_m = 1.4918 \times 0.500 = 0.7459\ \mathrm{MPa} \implies \mathrm{NDP}_{\mathrm{eff}} = 1.800 - 0.7459 = 1.0541\ \mathrm{MPa}.
   $$
   Compare this against unpolarized $\mathrm{NDP}_0 = 1.800 - 0.500 = 1.300\ \mathrm{MPa}$: concentration polarization alone destroys $(1.300 - 1.0541)/1.300 = 18.9\%$ of available net driving pressure!

2. **Intrinsic versus observed salt rejection:**
   - Intrinsic membrane rejection (referenced to wall $C_m$):
     $$
     R_{\mathrm{int}} = 100 \times \frac{24.0}{24.0 + 0.150} = 99.3789\%.
     $$
   - Observed bulk rejection (including $\mathrm{CP} = 1.4918$):
     $$
     R_{\mathrm{obs}} = 100 \times \frac{24.0}{24.0 + 1.4918 \times 0.150} = 100 \times \frac{24.0}{24.2238} = 99.0762\%.
     $$
   Notice how salt passage jumps from $0.621\%$ to $0.924\%$ ($+48.7\%$ more dissolved salt entering the permeate!).

3. **Constant-pressure cake-filtration flux decline:**
   Suppose a pretreatment upset introduces particulate fouling with clean initial flux $J_0 = 24.0\ \mathrm{LMH}$ and cake-decline constant $K_c = 1.302 \times 10^{-4}\ \mathrm{LMH^{-2}\cdot h^{-1}}$. After $t = 24.0\ \mathrm{h}$:
   $$
   \frac{1}{J_w(24)^2} = \frac{1}{24.0^2} + (1.302 \times 10^{-4})(24.0) = 1.7361 \times 10^{-3} + 3.1248 \times 10^{-3} = 4.8609 \times 10^{-3}\ \mathrm{LMH^{-2}},
   $$
   yielding $J_w(24) = 14.34\ \mathrm{LMH}$ (a $-40.2\%$ flux loss, corresponding to $R_f / R_m = 24.0/14.34 - 1 = 0.673$).

4. **Pretreatment $\mathrm{SDI}_{15}$ check:**
   If a $0.45\ \mu\mathrm{m}$ test filter requires $t_i = 25.0\ \mathrm{s}$ initially and $t_f = 50.0\ \mathrm{s}$ after $15\ \mathrm{min}$, then
   $$
   \mathrm{SDI}_{15} = \frac{1 - 25.0 / 50.0}{15} \times 100 = 3.33\ \mathrm{\%/min},
   $$
   flagging marginal colloidal load (acceptable for coarse brackish pre-treatment screening, though warranting media backwash audit if climbing toward $5.0$).

## Regimes, assumptions, and non-operational scope boundaries

Film theory assumes a uniform one-dimensional stagnant boundary layer of constant thickness $\delta_c$ and ignores coupled cake-enhanced concentration polarization (CECP), where a porous foulant cake traps stagnant salt water inside its pores and suppresses back-diffusion $D_s$, amplifying $\mathrm{CP}$ far above clean-channel predictions! Likewise, biological fouling (EPS biofilms) exhibits exponential growth and compressible hydraulic resistance that deviate from simple $1/J_w^2$ rigid-cake linearity, and chemical clean-in-place (CIP) protocols require membrane-vendor chemical compatibility limits rather than textbook equations. All fouling parameters and synthetic examples in this personal hobby and learning open-source STEM module are AI-assisted original educational models conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
