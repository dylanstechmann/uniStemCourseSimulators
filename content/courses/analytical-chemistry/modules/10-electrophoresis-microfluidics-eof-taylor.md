# Electrophoretic and Microfluidic Separations: Electroosmotic Mobility, Joule Heating, and Taylor Dispersion

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Electrophoretic Migration and Electroosmotic Flow (EOF)

Capillary electrophoresis (CE) separates charged species inside narrow-bore fused-silica capillaries (inner diameter $d_c \approx 25\text{–}75\ \mu\text{m}$, total length $L_t$, length to detector $L_d$) under a uniform electric field $E = V / L_t$. Balancing electrical driving force $q E$ against Stokes viscous drag $6\pi \eta r v_{\text{ep}}$ defines an ion's **electrophoretic mobility** $\mu_{\text{ep}}$:

$$v_{\text{ep}} = \mu_{\text{ep}} E, \qquad \mu_{\text{ep}} = \frac{q}{6\pi \eta r}.$$

Cations have $\mu_{\text{ep}} > 0$, neutrals have $\mu_{\text{ep}} = 0$, and anions have $\mu_{\text{ep}} < 0$.

Above $\text{pH} \approx 3$, deprotonated silanol groups ($\text{SiO}^-$) on the capillary wall attract a diffuse electrical double layer of mobile buffer cations of thickness $\lambda_D$ (Debye length). Applying $E$ drags this hydrated cation sheath toward the cathode, driving bulk **electroosmotic flow (EOF)** with a nearly flat, plug-like velocity profile across the capillary core:

$$v_{\text{eo}} = \mu_{\text{eo}} E, \qquad \mu_{\text{eo}} = \frac{\varepsilon \zeta}{\eta},$$

where $\varepsilon$ is buffer permittivity and $\zeta$ is wall zeta potential. Because EOF sweeps bulk solution faster than most anionic mobilities ($|\mu_{\text{eo}}| > |\mu_{\text{ep,anion}}|$ at neutral/basic pH), cations, neutrals, and anions all migrate past a single cathodic detector with **apparent mobility** $\mu_{\text{app}}$ and migration time $t_m$:

$$\mu_{\text{app}} = \mu_{\text{ep}} + \mu_{\text{eo}}, \qquad t_m = \frac{L_d}{v_{\text{app}}} = \frac{L_d L_t}{(\mu_{\text{ep}} + \mu_{\text{eo}}) V}.$$

Note that neutral markers travel purely at $v_{\text{eo}}$, enabling direct measurement of $\mu_{\text{eo}} = L_d L_t / (t_{\text{eo}} V)$.

## 2. Efficiency Without Multipath Dispersion—and the Joule Heating Limit

Because CE has no stationary packing ($A = 0$) and plug-like EOF eliminates pressure-driven parabolic velocity gradients ($C_M = 0$ ideally), axial molecular diffusion ($D$) is the sole theoretical band-broadening source. Since migration time is $t_m = L_d L_t / (\mu_{\text{app}} V)$, spatial variance $\sigma_x^2 = 2 D t_m$ gives an idealized plate count $N$ **independent of capillary length** at fixed applied voltage $V$ (when $L_d \approx L_t$):

$$N = \frac{L_d^2}{2 D t_m} = \frac{\mu_{\text{app}} V}{2 D}\left(\frac{L_d}{L_t}\right).$$

Raising voltage $V$ increases $N$ linearly—until **Joule heating** destroys plug flow! Passing ionic current $I_{\text{curr}} = \kappa_{\text{cond}} E (\pi r_c^2)$ dissipates volumetric power $P_{\text{vol}} = \kappa_{\text{cond}} E^2$ ($\text{W/m}^3$), creating a parabolic radial temperature profile $\Delta T(r) \propto \kappa_{\text{cond}} E^2 r_c^2 / (4 k_{\text{th}})$. Because buffer viscosity $\eta(T)$ drops $\sim 2\%\text{ K}^{-1}$, the hotter capillary centerline migrates faster than the wall, re-introducing parabolic velocity dispersion! Keeping radial $\Delta T$ small demands narrow capillary radii ($r_c \le 25\text{–}37.5\ \mu\text{m}$), modest ionic strength ($\kappa_{\text{cond}}$), or active cooling; checking linearity in an **Ohm's law plot** ($I_{\text{curr}}$ vs. $V$) identifies the voltage threshold where self-heating begins.

## 3. Microfluidic Taylor–Aris Dispersion in Pressure-Driven Channels

Unlike flat electroosmotic plug flow, pressure-driven Poiseuille flow in microfluidic channels (characteristic radius $R_c$ or half-depth $h$, average velocity $\bar{u}$) exhibits a parabolic velocity profile ($u(r) = 2\bar{u}(1 - r^2/R_c^2)$). Shear stretches an analyte plug axially while radial diffusion $D$ homogenizes molecules across streamlines. Under long-time dispersion ($t \gg R_c^2 / D$), **Taylor–Aris dispersion** yields an effective axial dispersion coefficient $D_{\text{eff}}$:

$$D_{\text{eff}} = D + \frac{\bar{u}^2 R_c^2}{48 D} = D\left(1 + \frac{\text{Pe}^2}{48}\right), \qquad \text{Pe} = \frac{\bar{u} R_c}{D},$$

for a circular tube (for a wide parallel-plate slit of half-height $h$, the geometric denominator $48$ becomes $105/2 = 52.5$ in $h^2$, or $210$ in full height $2h$). Notice the critical scaling: at high Péclet number ($\text{Pe} \gg 7$), hydrodynamic plate height $H_{\text{Taylor}} = 2 D_{\text{eff}} / \bar{u} \approx \frac{\bar{u} R_c^2}{24 D}$ grows linearly with $\bar{u}$ and quadratically with channel radius $R_c$, explaining why shrinking microfluidic channel dimensions ($R_c \downarrow$) dramatically reduces dispersion!

## 4. Worked Example: CE Migration Times, Ideal Plates, and Taylor Dispersion

1. **CE mobility and migration time:** Consider a synthetic capillary ($L_t = 0.600\text{ m}$, $L_d = 0.500\text{ m}$) operated at $V = 20{,}000\text{ V}$ ($E = 33{,}333\text{ V/m}$) where neutral EOF marker arrives at $t_{\text{eo}} = 150.0\text{ s}$.
   - Electroosmotic mobility:
     $$\mu_{\text{eo}} = \frac{0.500 \times 0.600}{150.0 \times 20{,}000} = 1.000 \times 10^{-7}\text{ m}^2/(\text{V}\cdot\text{s})\quad (= 1.000 \times 10^{-3}\text{ cm}^2/(\text{V}\cdot\text{s})).$$
   - A synthetic anion `SynthAnion-10` with $\mu_{\text{ep}} = -3.00 \times 10^{-8}\text{ m}^2/(\text{V}\cdot\text{s})$ and $D = 6.00 \times 10^{-10}\text{ m}^2/\text{s}$ has $\mu_{\text{app}} = 7.00 \times 10^{-8}\text{ m}^2/(\text{V}\cdot\text{s})$, migrating at:
     $$t_m = \frac{0.500 \times 0.600}{(7.00 \times 10^{-8})(20{,}000)} = 214.3\text{ s}, \qquad N_{\text{ideal}} = \frac{(7.00 \times 10^{-8})(20{,}000)}{2(6.00 \times 10^{-10})}\left(\frac{0.500}{0.600}\right) = 972{,}222\text{ plates}.$$
2. **Taylor–Aris dispersion in a pressure-driven microtube:** For $R_c = 50.0\ \mu\text{m}$, $\bar{u} = 2.00\text{ mm/s}$ ($2.00 \times 10^{-3}\text{ m/s}$), and $D = 5.00 \times 10^{-10}\text{ m}^2/\text{s}$, the Péclet number is $\text{Pe} = \frac{(2.00 \times 10^{-3})(5.00 \times 10^{-5})}{5.00 \times 10^{-10}} = 200.0$, giving:
   $$D_{\text{eff}} = 5.00 \times 10^{-10}\left(1 + \frac{200.0^2}{48}\right) = 4.172 \times 10^{-7}\text{ m}^2/\text{s},$$
   an $834\times$ amplification over pure molecular diffusion!

## 5. Model Boundaries and Non-Operational Scope

Ideal CE plate-count formulas ignore injection-plug width, wall adsorption of analytes, electromigration dispersion when analyte conductivity exceeds background electrolyte, and temperature-dependent viscosity gradients. No high-voltage hardware wiring, buffer recipes, or clinical capillary assays are supplied.
