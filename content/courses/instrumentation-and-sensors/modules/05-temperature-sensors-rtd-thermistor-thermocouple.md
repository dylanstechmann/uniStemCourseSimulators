# Temperature Sensors: RTDs, NTC Thermistors, and Seebeck Thermocouples

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Comparing Primary Electrical Temperature Transducers

Precision thermometry spans three complementary physical mechanisms—metallic phonon scattering in **Resistance Temperature Detectors (RTDs)**, thermally activated hopping in **Negative Temperature Coefficient (NTC) ceramic thermistors**, and diffusive carrier entropy gradients in **Seebeck thermocouples**. Each trades sensitivity against linearity, operating span, lead-wire immunity, and excitation self-heating.

Pure platinum RTDs (Pt100 with $R_0 = 100\ \Omega$ or Pt1000 with $R_0 = 1000\ \Omega$ at $t = 0^\circ\text{C}$) deliver exceptional long-term stability ($\pm 0.05\text{ K}$) across $-200^\circ\text{C}$ to $+850^\circ\text{C}$ at a modest sensitivity ($\alpha \approx 0.385\%/\text{K}$). Because $R_0$ is small, two-wire cable resistance adds severe positive error ($\sim 2.6\text{ K}$ per ohm of lead resistance on a Pt100). **Four-wire Kelvin sensing** separates two current-forcing leads ($I_{\text{ex}}$) from two high-impedance voltage-sense leads ($R_{\text{in}} \gg R_{\text{lead}}$), driving sense-lead current toward zero so terminal voltage $V = I_{\text{ex}} R(t)$ becomes strictly immune to lead resistance and lead thermal drift.

## First-Principles Derivation

### Callendar–Van Dusen RTD Quadratic Inversion vs. Steinhart–Hart and NTC Beta Sensitivity

Across $0^\circ\text{C} \le t \le 850^\circ\text{C}$ (where $t = T - 273.15\text{ K}$), the IEC-60751 **Callendar–Van Dusen (CVD)** polynomial models platinum resistance as:

$$R(t) = R_0\!\left(1 + A t + B t^2\right), \qquad A = 3.9083 \times 10^{-3}\ ^\circ\text{C}^{-1}, \quad B = -5.775 \times 10^{-7}\ ^\circ\text{C}^{-2}.$$

(Below $0^\circ\text{C}$, an extra quartic term $C(t - 100)t^3$ enters.) Notice that $B < 0$ imparts slight downward curvature: the chord slope over $0\text{–}100^\circ\text{C}$ is $\alpha = A + 100 B = 3.85055 \times 10^{-3}\ ^\circ\text{C}^{-1}$, while local sensitivity $dR/dt = R_0(A + 2Bt)$ decreases gradually at higher temperatures. Rearranging $B t^2 + A t + (1 - R/R_0) = 0$ and selecting the physical root passing through $t = 0$ at $R = R_0$ yields the exact closed-form quadratic inversion:

$$t = \frac{-A + \sqrt{A^2 - 4 B\!\left(1 - R / R_0\right)}}{2 B}, \qquad T = t + 273.15\text{ K}.$$

By contrast, metal-oxide NTC thermistors obey thermally activated Arrhenius conduction $\sigma(T) \propto \exp(-E_a / (k_B T))$, producing the two-parameter **Beta model** relative to reference $(T_0, R_0)$:

$$R(T) = R_0 \exp\!\left[\beta\!\left(\frac{1}{T} - \frac{1}{T_0}\right)\right], \qquad \beta = \frac{E_a}{k_B}.$$

Differentiating $\ln R(T) = \ln R_0 + \beta(T^{-1} - T_0^{-1})$ with respect to $T$ derives the fractional temperature coefficient of resistance $\alpha(T)$:

$$\alpha(T) \equiv \frac{1}{R}\frac{dR}{dT} = \frac{d\ln R}{dT} = -\frac{\beta}{T^2}.$$

At $T = 298.15\text{ K}$ with $\beta = 3950\text{ K}$, $\alpha(298.15) = -0.0444\text{ K}^{-1}$ ($-4.44\%/\text{K}$)—over ten times steeper than a platinum RTD—yet sensitivity drops rapidly with warming ($T^{-2}$ scaling) and requires nonlinear inversion. Over spans exceeding $\sim 50\text{ K}$, the constant-$\beta$ approximation accumulates $\pm 0.5\text{–}2\text{ K}$ curvature error, so metrology instruments adopt the empirical three-parameter **Steinhart–Hart equation**:

$$\frac{1}{T} = a + b\ln R + c\,(\ln R)^3,$$

which removes the $(\ln R)^2$ term empirically to achieve sub-millikelvin fit residuals across $0\text{–}100^\circ\text{C}$.

### Seebeck Thermocouple Loop Integral and Law of Intermediate Metals

In a conducting wire carrying zero electric current under a spatial temperature gradient $\nabla T$, mobile carriers diffuse from hot to cold ends until the internal electric field balances thermal diffusion: $\mathbf{E} = S(T)\nabla T$, where $S(T)$ [$\mu\text{V/K}$] is the material's absolute Seebeck coefficient. Integrating the electric field around an open-circuit thermocouple loop starting at terminal 1 (temperature $T_{\text{ref}}$), traveling through conductor $A$ to the sensing junction ($T_m$), and returning through conductor $B$ to terminal 2 (also at $T_{\text{ref}}$) yields the exact open-circuit voltage:

$$V_{\text{meas}} = -\int_{\text{path}} \mathbf{E}\cdot d\mathbf{l} = \int_{T_{\text{ref}}}^{T_m} S_A(T)\,dT + \int_{T_m}^{T_{\text{ref}}} S_B(T)\,dT = \int_{T_{\text{ref}}}^{T_m} \!\left[S_A(T) - S_B(T)\right] dT.$$

Two foundational thermoelectric theorems follow directly as exact path-integral identities:
1. **Law of Homogeneous Circuits:** If a single homogeneous wire ($S_A = S_B$) forms a loop, $\oint S_A(T)\,dT = 0$ identically regardless of intermediate hot spots—meaning **thermocouple EMF is generated along the temperature gradient in the wires**, not at the junction weld itself.
2. **Law of Intermediate Metals:** Inserting a third conductor $C$ (copper PCB traces, solder, or terminal screws) at any uniform isothermal temperature $T_{\text{iso}}$ adds $\int_{T_{\text{iso}}}^{T_{\text{iso}}} S_C(T)\,dT = 0$. Even across a finite span $[T_1, T_2]$ where both legs enter an isothermal block at $T_{\text{ref}}$ and exit via identical copper leads to the voltmeter at $T_{\text{amb}}$, the copper contributions $\int_{T_{\text{amb}}}^{T_{\text{ref}}} S_{\text{Cu}}\,dT + \int_{T_{\text{ref}}}^{T_{\text{amb}}} S_{\text{Cu}}\,dT = 0$ cancel identically.

Because $V_{\text{meas}}$ depends strictly on $T_m$ relative to $T_{\text{ref}}$, recovering absolute $T_m$ requires **Cold-Junction Compensation (CJC)**: measuring the isothermal terminal block $T_{\text{ref}}$ with an independent RTD or IC thermometer and summing in voltage space (not temperature space, since $S_{AB}(T)$ is nonlinear):

$$V_{\text{abs}}(T_m) = \int_{T_0}^{T_m} S_{AB}(T)\,dT = V_{\text{meas}} + \int_{T_0}^{T_{\text{ref}}} S_{AB}(T)\,dT = V_{\text{meas}} + V_{\text{table}}(T_{\text{ref}}).$$

### Excitation Self-Heating Error

Both RTDs and NTC thermistors require electrical excitation current $I$ to convert resistance into voltage, dissipating Joule power $P = I^2 R(T)$ inside the sensing element. In steady thermal balance against ambient conductance $G_{\text{th}}$ [W/K] (often quoted as a dissipation constant in $\text{mW/K}$):

$$\Delta T_{\text{sh}} = \frac{P}{G_{\text{th}}} = \frac{I^2 R(T)}{G_{\text{th}}}.$$

Crucially, for an NTC thermistor with negative sensitivity $\alpha(T) = -\beta / T^2$, constant-voltage excitation ($P = V^2 / R$) creates positive feedback (warming lowers $R$, raising $P$, risking thermal runaway), whereas constant-current excitation ($P = I^2 R$) is self-stabilizing—though still inducing first-order apparent fractional resistance shift $\Delta R / R \approx \alpha(T)\,\Delta T_{\text{sh}} = -(\beta / T^2)\,(I^2 R / G_{\text{th}})$.

## Quantitative Scaling & Regime Comparison

| Sensor Type | Typical Sensitivity near $298\text{ K}$ | Governing Law | Excitation & Lead Issue | Practical Span & Primary Strength |
| --- | --- | --- | --- | --- |
| Pt100 / Pt1000 RTD | $+0.385\%/\text{K}$ ($0.385\ \Omega/\text{K}$ Pt100) | Quadratic CVD $R_0(1 + At + Bt^2)$ | Needs $I_{\text{ex}}$ + 4-wire Kelvin | $-200\text{ to }+850^\circ\text{C}$; high repeatability & stability |
| NTC ceramic thermistor | $-3.5\%\text{ to }-4.5\%/\text{K}$ ($-\beta/T^2$) | Beta or Steinhart–Hart cubic | High $R$ minimizes lead error; watch $\Delta T_{\text{sh}}$ | $-50\text{ to }+150^\circ\text{C}$; highest resolution over narrow bands |
| Type K / Type T thermocouple | $\sim 41\ \mu\text{V/K}$ (Type K/T) | $\int_{T_{\text{ref}}}^{T_m} (S_A - S_B)\,dT$ | Self-powered ($I = 0$, no $\Delta T_{\text{sh}}$); needs CJC | $-200\text{ to }+1250^\circ\text{C}$ (K); fast, wide range, rugged |
| Silicon bandgap IC | $+10\text{ mV/K}$ or $+1\ \mu\text{A/K}$ | $\Delta V_{BE} = (k_B T / q)\ln(N)$ | Active supply needed | $-55\text{ to }+150^\circ\text{C}$; ideal on-board CJC reference |

## 4. Worked Example: NTC Scaling, Four-Wire RTD Error, and Self-Heating

Consider a synthetic NTC thermistor with $R_0 = 5000\ \Omega$ at $T_0 = 298.15\text{ K}$ ($25.00^\circ\text{C}$) and $\beta = 3800\text{ K}$.

1. **Resistance and sensitivity at $333.15\text{ K}$ ($60.00^\circ\text{C}$):**
   $$R(333.15) = 5000 \exp\!\left[3800\!\left(\frac{1}{333.15} - \frac{1}{298.15}\right)\right] = 5000 \exp(-1.3390) = 1310.7\ \Omega,$$
   with local fractional sensitivity $\alpha(333.15) = -3800 / 333.15^2 = -3.424\%/\text{K}$.
2. **Two-wire vs. four-wire Pt100 lead error:** On a Pt100 RTD (slope $\approx 0.385\ \Omega/\text{K}$), two $1.50\ \Omega$ cable leads add $3.00\ \Omega$, creating an apparent offset of $3.00 / 0.385 = +7.79\text{ K}$, which four-wire Kelvin sensing reduces to zero.
3. **Self-heating check:** Driving the $5000\ \Omega$ NTC at $T_0$ with $I = 0.250\text{ mA}$ in still air ($G_{\text{th}} = 1.50\text{ mW/K}$) dissipates $P = (2.50 \times 10^{-4})^2 \times 5000 = 0.3125\text{ mW}$, elevating bead temperature by $\Delta T_{\text{sh}} = 0.3125 / 1.50 = 0.2083\text{ K}$ and shifting resistance by $\Delta R / R_0 = -(3800 / 298.15^2)(0.2083) = -0.891\%$.

## Model Breakdown & Hardware Confounders

Temperature transducers suffer distinct physical failure modes beyond their nominal equations:

- **Non-isothermal CJC terminal blocks:** A $0.5\text{ K}$ thermal gradient between the thermocouple screw terminals and the PCB CJC sensor maps 1-to-1 into an uncorrectable $0.5\text{ K}$ systematic temperature error, exacerbated by nearby power regulators or airflow.
- **Thermocouple metallurgical inhomogeneity:** Cold-working, oxidation, or chemical contamination alters $S_A(T)$ locally; if that damaged segment sits inside a steep thermal gradient, parasitic EMFs appear that recalibration in a uniform furnace fails to detect.
- **Medium-dependent dissipation constant $G_{\text{th}}$:** A thermistor's $G_{\text{th}}$ drops $5\text{–}10\times$ between stirred liquid and still air, causing a safe excitation current in water to introduce multikelvin self-heating bias in gas.
- **Parasitic thermal EMFs in DC RTD bridges:** Dissimilar metal contacts across an RTD connector add microvolt Seebeck offsets indistinguishable from $I_{\text{ex}} R(t)$; reversing excitation polarity ($\pm I_{\text{ex}}$ chopping) cancels thermal EMFs algebraically.

All sensor parameters above are synthetic instructional models; clinical fever thermometry, ITS-90 primary realization, and industrial furnace safety interlocks lie outside course scope.
