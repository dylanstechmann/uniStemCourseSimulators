# Cryogenic Heat Transfer, Biot-Number Cooling Regimes & Stefan Moving-Boundary Solidification Fronts

## Learning aims

Controlling intracellular ice formation (Module 6), bypassing crystallization during vitrification (Module 8), and preventing thermal-shock fracture (Module 10) all hinge on one engineering prerequisite: knowing the actual temperature field $T(\mathbf{r}, t)$ inside a straw, cryovial, or bulk hydrogel construct—not merely the air temperature programmed on a freezer controller! A $0.5\ \mathrm{mm}$ cryostraw plunged into liquid nitrogen cools uniformly from wall to center in seconds, whereas a $20\ \mathrm{mm}$ cryovial develops steep wall-to-center temperature lags, sharp latent-heat recalescence plateaus as water surrenders $333.5\ \mathrm{kJ/kg}$ of enthalpy of fusion, and moving planar or cylindrical solidification fronts governed by the classical **Stefan moving-boundary problem**.

This module bridges general heat transfer to cryogenic biopreservation through four quantitative pillars: the **Biot number** ($\mathrm{Bi} = h L_c / k$) separating lumped uniform cooling from internal conduction-limited gradients, the lumped thermal time constant $\tau_{\mathrm{th}} = \rho c_p L_c / h$, the dimensionless **Stefan number** ($\mathrm{Ste} = c_p \Delta T / L_f$) weighing sensible heat against latent fusion enthalpy, the **1D quasi-steady Stefan moving-boundary freezing depth** $x_f(t) = \sqrt{2 k_i \Delta T t / (\rho_i L_f)}$, and the unforgiving $L_c^2$ conduction-lag scaling law that makes bulk-scale biopreservation fundamentally harder than micro-droplet freezing.

Every geometry, thermal conductivity, and cooling benchmark in this lesson is a `synthetic-original` computational teaching model built for an AI-assisted personal hobby and learning STEM project. It is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, carrying zero clinical freezing SOPs, zero human organ/tissue-banking instructions, and zero FDA or cryogenic-equipment safety certification.

## Biot number regimes, film boiling, and latent-heat plateaus

When a sample of characteristic half-thickness $L_c$ (ratio of volume to cooled surface area: $L_c = a$ for a slab of thickness $2a$, $R/2$ for a long cylinder, $R/3$ for a sphere) and internal thermal conductivity $k$ exchanges heat with a cold vapor or liquid cryogen bath ($T_\infty$) at convective heat-transfer coefficient $h$, internal conduction resistance ($L_c / k$) competes against external surface convective resistance ($1 / h$). Their dimensionless ratio is the **Biot number**:

$$
\mathrm{Bi} = \frac{h\,L_c}{k}.
$$

Two physically distinct regimes emerge immediately:
- **Lumped-capacitance regime ($\mathrm{Bi} < 0.1$):** Internal conduction is rapid relative to surface heat extraction, so spatial temperature differences inside the sample remain under $\sim 5\%$ of $(T_0 - T_\infty)$. Every cell inside the straw or thin bag experiences essentially the same cooling history $T(t)$.
- **Internal-gradient regime ($\mathrm{Bi} \ge 0.1$, especially $\mathrm{Bi} > 1$):** Surface heat extraction outpaces internal conduction, leaving the sample rim much colder than its core. Outer cells may cool faster than Mazur's IIF threshold while core cells linger in freeze-concentrated liquid—or in vitrification, the rim enters glass transition while the core crystallizes!

Cryogenic plunging introduces a crucial boiling nuance: dipping a room-temperature cryovial straight into boiling liquid nitrogen ($77.36\ \mathrm{K}$) immediately creates a thermally insulating nitrogen gas blanket around the wall (**Leidenfrost film boiling**, $h \approx 150\text{–}300\ \mathrm{W/(m^2\cdot K)}$), which sharply caps heat flux until the wall cools enough to collapse the vapor film into violent **nucleate boiling** ($h > 2000\ \mathrm{W/(m^2\cdot K)}$). Meanwhile, whenever bulk extracellular ice nucleates inside a supercooled cryovial, sudden release of latent heat of fusion $L_f = 333.5\ \mathrm{kJ/kg}$ jumps sample temperature back up toward $T_f$ (**recalescence**) and pins the thermocouple trace on an almost flat **isothermal latent-heat plateau** until solidification finishes!

## Derivation: lumped cooling, Stefan number, and moving-boundary front $x_f(t)$

First consider a single-phase lumped sample ($\mathrm{Bi} < 0.1$, no freezing yet) of density $\rho$, specific heat $c_p$, volume $V$, and cooled area $A_s$ ($L_c = V / A_s$). Balancing stored thermal energy against Newton's law of cooling yields:

$$
\rho\,c_p\,V\,\frac{dT}{dt} = -h\,A_s\,(T - T_\infty) \implies \frac{dT}{dt} = -\frac{T - T_\infty}{\tau_{\mathrm{th}}}, \qquad \tau_{\mathrm{th}} = \frac{\rho\,c_p\,L_c}{h}.
$$

Integrating from initial temperature $T_0$ gives exponential cooling $T(t) = T_\infty + (T_0 - T_\infty)\exp(-t / \tau_{\mathrm{th}})$, with initial cooling rate $B(0) = (T_0 - T_\infty) / \tau_{\mathrm{th}}$.

Next consider **1D planar solidification** of a semi-infinite liquid phantom initially at its freezing point $T_m$, whose boundary $x = 0$ is clamped suddenly to cold subzero wall temperature $T_w = T_m - \Delta T$ ($\Delta T > 0$) at $t = 0$. An ice front of thickness $x_f(t)$ advances rightward into the liquid. Across the moving phase interface $x = x_f(t)$, conservation of energy demands the **Stefan boundary condition**: conductive heat flux pulled through the newly formed ice layer must balance the latent heat liberated per unit area as liquid converts to solid ice of density $\rho_i$ and conductivity $k_i$:

$$
k_i\,\left.\frac{\partial T}{\partial x}\right|_{x = x_f^-} = \rho_i\,L_f\,\frac{dx_f}{dt}.
$$

How important is sensible cooling of the frozen ice layer relative to latent heat of fusion? Their ratio defines the dimensionless **Stefan number**:

$$
\mathrm{Ste} = \frac{c_{p,i}\,\Delta T}{L_f}.
$$

Whenever $\mathrm{Ste} \ll 1$ (say $\mathrm{Ste} \lesssim 0.25$, true across typical moderate subzero cryogenic freezing steps because water's $L_f = 333.5\ \mathrm{kJ/kg}$ is enormous!), sensible heat capacity inside the ice is minor compared to latent heat, validating the **quasi-steady linear temperature profile** inside the ice layer: $\partial T / \partial x \approx \Delta T / x_f(t)$. Substituting into the Stefan interface balance separates variables cleanly:

$$
k_i\,\frac{\Delta T}{x_f} = \rho_i\,L_f\,\frac{dx_f}{dt} \implies x_f\,dx_f = \frac{k_i\,\Delta T}{\rho_i\,L_f}\,dt.
$$

Integrating from $x_f(0) = 0$ to $t$ yields the classic **square-root Stefan freezing front progression law**:

$$
x_f(t) = \sqrt{\frac{2\,k_i\,\Delta T\,t}{\rho_i\,L_f}}, \qquad v_f(t) = \frac{dx_f}{dt} = \sqrt{\frac{k_i\,\Delta T}{2\,\rho_i\,L_f\,t}}.
$$

Notice two dramatic physical consequences! First, freezing slows progressively with time ($v_f \propto t^{-1/2}$) because the growing ice crust acts as an ever-thicker thermal insulator between the cold wall and the freezing front. Second, inverting $x_f(t)$ for the total solidification time of a slab of half-thickness $L_c$—and comparing against single-phase conduction via the **Fourier number** $\mathrm{Fo} = \alpha_{\mathrm{th}} t / L_c^2$—reveals the universal **quadratic size-scaling law** of conductive cooling and freezing:

$$
t_{\mathrm{freeze}} \propto L_c^2, \qquad t_{\mathrm{cond}} \propto \frac{L_c^2}{\alpha_{\mathrm{th}}}.
$$

Increasing sample characteristic thickness tenfold (from a $2\ \mathrm{mm}$ straw to a $20\ \mathrm{mm}$ synthetic tissue phantom) multiplies conduction and freezing lag by **$10^2 = 100\times$** while multiplying the Biot number by $10\times$—the exact heat-transfer barrier motivating volumetric nanowarming in Module 9!

## Fully worked example

Evaluate five cryogenic heat-transfer benchmarks on synthetic water/ice phantom geometries ($k_i = 2.22\ \mathrm{W/(m\cdot K)}$, $\rho_i = 917\ \mathrm{kg/m^3}$, $L_f = 333{,}500\ \mathrm{J/kg}$, $c_{p,i} = 2050\ \mathrm{J/(kg\cdot K)}$):

1. **Biot number of a $4.00\ \mathrm{mm}$ half-thickness cryo-slab ($k = 0.600\ \mathrm{W/(m\cdot K)}$) in LN2 vapor vs. boiling bath:**
   In forced cold nitrogen vapor ($h = 45.0\ \mathrm{W/(m^2\cdot K)}$):
   $$
   \mathrm{Bi}_{\mathrm{vapor}} = \frac{(45.0)(0.00400)}{0.600} = 0.300 \quad (\text{moderate internal gradients}).
   $$
   Plunging the same slab into a boiling cryogen bath ($h = 300.0\ \mathrm{W/(m^2\cdot K)}$) elevates $\mathrm{Bi}$ sharply into the gradient-dominated regime:
   $$
   \mathrm{Bi}_{\mathrm{bath}} = \frac{(300.0)(0.00400)}{0.600} = 2.000.
   $$

2. **Quasi-steady 1D Stefan ice-front thickness after $t = 60.0\ \mathrm{s}$ at wall depression $\Delta T = 30.0\ \mathrm{K}$:**
   $$
   x_f(60.0\ \mathrm{s}) = \sqrt{\frac{2(2.22)(30.0)(60.0)}{(917)(333{,}500)}} = \sqrt{\frac{7992.0}{3.0582 \times 10^8}} = 0.005112\ \mathrm{m} = 5.11\ \mathrm{mm}.
   $$
   Observe how $x_f(t) \propto \sqrt{t}$ governs our fixed-axis replicate dataset: for a synthetic calibration front $x_f(t) = 0.60\,\sqrt{t}$ ($\mathrm{mm}$), front depth advances to $6.00\ \mathrm{mm}$ at $100\ \mathrm{s}$, $12.00\ \mathrm{mm}$ at $400\ \mathrm{s}$, and $18.00\ \mathrm{mm}$ at $900\ \mathrm{s}$—requiring nine times longer to triple frozen depth!

3. **Stefan number for frozen ice cooled across $\Delta T = 40.0\ \mathrm{K}$:**
   $$
   \mathrm{Ste} = \frac{(2050)(40.0)}{333{,}500} = 0.2459,
   $$
   confirming latent fusion heat still dominates sensible heat by over fourfold (making quasi-steady Stefan a clean first-order screen while signaling ~4% sensible correction from the exact Neumann transcendental solution).

4. **Lumped thermal time constant of a thin cryostraw ($L_c = 0.500\ \mathrm{mm}$, $\rho = 1050\ \mathrm{kg/m^3}$, $c_p = 3600\ \mathrm{J/(kg\cdot K)}$, $h = 90.0\ \mathrm{W/(m^2\cdot K)}$):**
   First check $\mathrm{Bi} = (90)(5 \times 10^{-4}) / 0.60 = 0.075 < 0.1$ (lumped valid!). Then:
   $$
   \tau_{\mathrm{th}} = \frac{(1050)(3600)(5.00 \times 10^{-4})}{90.0} = 21.00\ \mathrm{s}.
   $$

5. **Conduction-time scale-up from a $2.0\ \mathrm{mm}$ straw to a $20.0\ \mathrm{mm}$ bulk construct ($10\times$ thickness):**
   $$
   \frac{t_2}{t_1} = \left(\frac{L_2}{L_1}\right)^2 = \left(\frac{20.0}{2.0}\right)^2 = 100.0\text{-fold longer conductive lag!}
   $$

## Regimes and model breakdown

Three physical complications push real cryogenic solidification past the 1D quasi-steady Stefan formula:

- **Mushy-zone alloy solidification in CPA solutions:** Unlike pure water freezing sharply at one temperature $T_m$, aqueous CPA/saline solutions solidify over a continuous freezing range $[T_f, T_{\mathrm{eut}}]$ (Module 1), producing a porous dendritic **mushy zone** where ice fraction varies smoothly with temperature rather than jumping discontinuously at a knife-edge plane $x_f(t)$.
- **Large Stefan numbers ($\mathrm{Ste} > 0.5$) during LN2 plunging:** Plunging directly to $77\ \mathrm{K}$ ($\Delta T \approx 196\ \mathrm{K}$) lifts $\mathrm{Ste} > 1.0$, requiring the exact transcendental Neumann similarity solution $\lambda e^{\lambda^2}\mathrm{erf}(\lambda) = \mathrm{Ste}/\sqrt{\pi}$ and temperature-dependent ice conductivity $k_i(T)$ (which rises sharply as $T$ drops toward $77\ \mathrm{K}$!).
- **Cylindrical/spherical curvature and external convective resistance:** Finite wall convection $h$ adds a linear $1/h$ resistance term in series with the growing $x_f/k_i$ crust, modifying early-time front velocity from infinite $t^{-1/2}$ down to finite $h \Delta T / (\rho_i L_f)$.

All geometries, thermal properties, and solidification profiles in this module are `synthetic-original` computational teaching models belonging to an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical freezing SOPs, human organ transplant claims, or FDA/tissue-bank certification.
