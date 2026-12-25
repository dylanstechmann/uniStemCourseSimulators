# Shockley Diode I–V Characteristics & Solar PV Fill-Factor / Series-Resistance Loss Budgets

## Learning aims

Applying an external voltage across a PN junction breaks the delicate balance between drift and diffusion currents inside the depletion layer, unleashing an exponential diode current that switches across ten decades over less than one volt. Shining above-bandgap light onto that exact same junction generates electron-hole pairs that the built-in electric field sweeps into an external load, turning the diode into either a precision photodetector or a solar photovoltaic (PV) energy converter. This lesson derives the **Shockley ideal diode equation** from minority-carrier diffusion continuity, shifts the $I$–$V$ curve into the fourth-quadrant photovoltaic power regime, formulates open-circuit voltage $V_{oc}$, fill factor $\mathrm{FF}$, and power conversion efficiency $\eta$, constructs explicit **series-resistance ($R_s$) and shunt-resistance ($R_{\mathrm{sh}}$) loss budgets**, and summarizes temperature and Shockley-Queisser bandgap limits.

## Minority-carrier injection and the Law of the Junction

Under forward bias $V_D > 0$ (p-side positive relative to n-side), the electrostatic potential barrier across the depletion layer drops from $V_{bi}$ to $V_{bi} - V_D$. Because equilibrium carrier populations on opposite sides of the barrier differ by $\exp(q V_{bi} / (k_B T))$, lowering the barrier by $V_D$ raises minority-carrier densities at the depletion edges exponentially—the **Law of the Junction** (valid under low-level injection where excess minority carriers stay well below majority doping):

$$
p_n(x_n) = p_{n0} \exp\!\left(\frac{V_D}{V_T}\right), \qquad n_p(-x_p) = n_{p0} \exp\!\left(\frac{V_D}{V_T}\right),
$$

where $p_{n0} = n_i^2 / N_d$ and $n_{p0} = n_i^2 / N_a$ are equilibrium minority densities. Subtracting equilibrium levels gives the excess minority boundary concentrations $\Delta p_n(x_n) = p_{n0}(e^{V_D/V_T} - 1)$ and $\Delta n_p(-x_p) = n_{p0}(e^{V_D/V_T} - 1)$. Under reverse bias ($V_D < 0$), $e^{V_D/V_T} \to 0$, extracting minority carriers down to near zero at the depletion edges.

## Derivation: Shockley diode equation, illuminated PV shift, and loss budgets

Once injected into the field-free quasi-neutral n-region ($x \ge x_n$), excess holes diffuse away from the junction while recombining with majority electrons over a mean minority lifetime $\tau_p$. In steady state, the one-dimensional minority-carrier diffusion-recombination continuity equation is:

$$
D_p \frac{\mathrm{d}^2 \Delta p_n}{\mathrm{d}x^2} - \frac{\Delta p_n}{\tau_p} = 0 \implies \Delta p_n(x) = \Delta p_n(x_n)\,\exp\!\left(-\frac{x - x_n}{L_p}\right), \qquad L_p = \sqrt{D_p \tau_p},
$$

where $L_p$ is the hole diffusion length (assuming a long diode much thicker than $L_p$). Evaluating Fick's diffusion current at the edge $x = x_n$ gives the hole current density $J_p(x_n) = -q D_p (\mathrm{d}\Delta p_n / \mathrm{d}x)|_{x_n} = (q D_p p_{n0} / L_p)(e^{V_D/V_T} - 1)$. Adding the symmetric electron diffusion current injected into the p-side and assuming negligible generation-recombination inside the narrow depletion layer yields the **Shockley ideal diode equation**:

$$
I_D = I_0 \left[\exp\!\left(\frac{V_D}{n V_T}\right) - 1\right], \qquad I_0 = q A n_i^2 \left(\frac{D_p}{L_p N_d} + \frac{D_n}{L_n N_a}\right),
$$

where ideality factor $n = 1$ for pure quasi-neutral diffusion and $n \to 2$ when Shockley-Read-Hall (SRH) midgap trap recombination inside the depletion region dominates at low forward bias. Notice how strongly $I_0$ depends on temperature: because $n_i^2 \propto \exp(-E_g / (k_B T))$, $I_0$ grows exponentially with $T$. For $n = 1$ at $T = 300\ \mathrm{K}$ ($V_T = 0.025852\ \mathrm{V}$) in forward bias ($V_D \gg V_T$), multiplying $I_D$ by a factor of $10$ requires raising forward voltage by exactly one thermal decade:

$$
\Delta V_D = n V_T \ln(10) = 59.53\ \mathrm{mV/dec} \quad (n = 1,\; 300\ \mathrm{K}).
$$

Now illuminate the junction uniformly with optical power, generating a steady reverse-directed **photocurrent** $I_L$ (proportional to incident photon flux above $E_g$). Adopting the solar photovoltaic **power-quadrant sign convention** (positive output current $I$ leaving the positive terminal while forward voltage $V > 0$ develops across the load) shifts the dark diode curve upward by $I_L$:

$$
I(V) = I_L - I_0 \left[\exp\!\left(\frac{V}{n V_T}\right) - 1\right].
$$

Setting $V = 0$ defines the **short-circuit current** $I_{sc} = I_L$. Setting $I = 0$ (open terminals, where forward dark recombination exactly cancels photogeneration) solves directly for the **open-circuit voltage** $V_{oc}$:

$$
V_{oc} = n V_T \ln\!\left(\frac{I_L}{I_0} + 1\right).
$$

Because $I_L$ enters logarithmically, doubling sunlight intensity boosts $I_{sc}$ $2\times$ while adding only $V_T \ln(2) \approx 17.9\ \mathrm{mV}$ to $V_{oc}$. Conversely, heating a silicon module rapidly increases $I_0 \propto n_i^2$, pulling silicon $V_{oc}$ downward by roughly $-2.0\ \mathrm{mV/K}$.

Electrical power delivered to the load is $P(V) = V I(V)$, vanishing at both endpoints ($V = 0$ and $V = V_{oc}$) and peaking at the **maximum power point** $(V_{mp}, I_{mp})$ with $P_{mp} = V_{mp} I_{mp}$. Two dimensionless figures of merit summarize solar cell performance under reference irradiance $P_{\mathrm{in}}$ (standard AM1.5G synthetic reference is $100.0\ \mathrm{mW/cm^2} = 1000\ \mathrm{W/m^2}$):

$$
\mathrm{FF} = \frac{V_{mp} J_{mp}}{V_{oc} J_{sc}}, \qquad \eta = \frac{P_{mp}}{P_{\mathrm{in}}} = \frac{\mathrm{FF}\,V_{oc} J_{sc}}{P_{\mathrm{in}}}.
$$

Real cells lose power through two lumped parasitic resistances: **series resistance** $R_s$ (metal grid fingers, emitter sheet resistance, contact resistance) and **shunt resistance** $R_{\mathrm{sh}}$ (junction edge leaks, pinholes, crystal defects), giving the implicit single-diode circuit model:

$$
I = I_L - I_0 \left[\exp\!\left(\frac{V + I R_s}{n V_T}\right) - 1\right] - \frac{V + I R_s}{R_{\mathrm{sh}}}.
$$

Near the maximum power point, a modest series resistance $R_s$ drops terminal voltage by $I_{mp} R_s$ and dissipates Joule power $P_{\mathrm{loss},s} = I_{mp}^2 R_s$ (or $J_{mp}^2 R_s$ per unit area), rounding the knee of the $I$–$V$ curve and lowering $\mathrm{FF}$ while leaving $V_{oc}$ untouched (because $I = 0$ at open circuit!). In contrast, a low shunt resistance $R_{\mathrm{sh}}$ drains leakage current $V / R_{\mathrm{sh}}$ even near $V = 0$, tilting the flat current plateau downward and severely degrading low-light $V_{oc}$.

## Fully worked example

Evaluate four coupled diode and solar PV calculations at $T = 300\ \mathrm{K}$ ($V_T = 0.025852\ \mathrm{V}$, $n = 1.00$):

1. **Forward Shockley diode current:** A synthetic silicon diode has $I_0 = 2.00 \times 10^{-12}\ \mathrm{A}$. At forward bias $V_D = 0.620\ \mathrm{V}$, $V_D / V_T = 23.9827$ and $\exp(23.9827) = 2.6034 \times 10^{10}$, yielding:
   $$
   I_D = (2.00 \times 10^{-12})(2.6034 \times 10^{10} - 1) = 0.05207\ \mathrm{A} = 52.07\ \mathrm{mA}.
   $$
   Lowering forward bias by $40\ \mathrm{mV}$ to $V_D = 0.580\ \mathrm{V}$ drops current nearly five-fold to $I_D = 11.08\ \mathrm{mA}$.

2. **Illuminated silicon photodiode / PV curve and $V_{oc}$:** Consider a $1.00\ \mathrm{cm}^2$ silicon cell with $I_L = 35.0\ \mathrm{mA}$ ($J_{sc} = 35.0\ \mathrm{mA/cm^2}$) and $I_0 = 1.00 \times 10^{-11}\ \mathrm{A}$ ($1.00 \times 10^{-8}\ \mathrm{mA}$). Its open-circuit voltage is:
   $$
   V_{oc} = 0.025852 \ln\!\left(\frac{35.0 \times 10^{-3}}{1.00 \times 10^{-11}} + 1\right) = 0.025852 \ln(3.50 \times 10^9) = 0.5681\ \mathrm{V}.
   $$
   Tracing the power-quadrant curve $I(V) = 35.0 - 1.00 \times 10^{-8}(e^{V/V_T} - 1)\ \mathrm{mA}$ illustrates the abrupt exponential knee:
   - At $V = 0.00\ \mathrm{V}$: $I = 35.00\ \mathrm{mA}$.
   - At $V = 0.50\ \mathrm{V}$: $I = 35.00 - 2.51 = 32.49\ \mathrm{mA}$ (still $92.8\%$ of $I_{sc}$!).
   - At $V = 0.55\ \mathrm{V}$: $I = 35.00 - 17.36 = 17.64\ \mathrm{mA}$ (plunging halfway to zero over just $50\ \mathrm{mV}$!).

3. **Fill factor and efficiency:** A higher-quality synthetic silicon cell exhibits $V_{oc} = 0.640\ \mathrm{V}$, $J_{sc} = 38.0\ \mathrm{mA/cm^2}$, $V_{mp} = 0.540\ \mathrm{V}$, and $J_{mp} = 35.2\ \mathrm{mA/cm^2}$ under $P_{\mathrm{in}} = 100.0\ \mathrm{mW/cm^2}$. Maximum power density is $P_{mp} = (0.540)(35.2) = 19.008\ \mathrm{mW/cm^2}$ ($190.08\ \mathrm{W/m^2}$), yielding:
   $$
   \mathrm{FF} = 100 \times \frac{19.008}{(0.640)(38.0)} = \frac{1900.8}{24.32} = 78.16\%, \qquad \eta = 100 \times \frac{19.008}{100.0} = 19.01\%.
   $$

4. **Series-resistance power loss budget:** Adding parasitic series resistance $R_s = 1.50\ \Omega\cdot\mathrm{cm}^2$ at $J_{mp} = 0.0352\ \mathrm{A/cm^2}$ dissipates $J_{mp}^2 R_s = (0.0352)^2(1.50) = 0.001859\ \mathrm{W/cm^2} = 1.859\ \mathrm{mW/cm^2}$ ($18.59\ \mathrm{W/m^2}$), cutting net output power density to:
   $$
   P_{\mathrm{out}} = 190.08 - 18.59 = 171.5\ \mathrm{W/m^2},
   $$
   a $9.8\%$ relative power loss caused solely by ohmic metallization and emitter resistance.

## Regimes and model breakdown

Four physical limits constrain single-diode Shockley and PV models:

- **High-level injection and series ohmic roll-off:** At large forward currents where injected minority densities rival bulk doping or $I_D R_s$ becomes significant, the semilog $\ln(I_D)$–$V_D$ curve bends downward from its $59.5\ \mathrm{mV/dec}$ slope toward $n = 2$ high-injection behavior and linear ohmic clamping.
- **Depletion-region SRH and Auger recombination:** Real silicon cells require a two-diode model ($n = 1$ diffusion plus $n = 2$ depletion SRH) plus three-carrier Auger recombination at high excess carrier concentrations.
- **Shockley-Queisser single-junction ceiling ($\sim 33\%$ for Si under AM1.5G):** Photons below $E_g = 1.12\ \mathrm{eV}$ transmit unabsorbed, while photons far above $E_g$ shed excess kinetic energy $(h\nu - E_g)$ rapidly as lattice heat (thermalization). Multi-junction tandems stack complementary bandgaps to push past this single-junction thermodynamic ceiling.
- **Non-uniform shading and hot spots:** Shading a single cell inside a series-connected PV string forces it into reverse bias, dissipating power from unshaded cells unless bypass diodes protect the subarray.

All cell parameters, $I$–$V$ curves, and loss budgets in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they remain unreviewed, formative-only, and strictly non-operational, conferring zero electrical/laser safety certification, UL/IEC PV qualification, cleanroom chemical authorization, or academic credit.
