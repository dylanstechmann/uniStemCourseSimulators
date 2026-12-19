# Solar Photovoltaic and Electrochemical Storage Systems

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Photovoltaic Cell Physics and Storage Coupling

Solar photovoltaic (PV) arrays and electrochemical battery energy storage systems (BESS) form the DC energy backbone of facility microgrids. Whereas PV arrays act as irradiance- and temperature-dependent current-limited nonlinear sources requiring maximum-power-point tracking (MPPT), battery packs behave as bidirectional state-of-charge-dependent voltage sources whose internal impedance governs terminal sag, ohmic heating, and high-rate capacity fade.

## 2. First-Principles Derivation

### 2.1 Single-Diode PV $I\text{--}V$ Law and Open-Circuit Temperature Sensitivity

Modeling an illuminated semiconductor $p\text{--}n$ junction as a photogenerated current source $I_{\text{ph}}$ (proportional to plane-of-array irradiance $G$) shunted by a forward-biased Shockley diode, leakage resistance $R_{\text{sh}}$, and series metallization/contact resistance $R_s$ yields the **single-diode equation**:

$$I = I_{\text{ph}} - I_0\left[\exp\!\left(\frac{V + I R_s}{n V_T}\right) - 1\right] - \frac{V + I R_s}{R_{\text{sh}}}, \qquad V_T = \frac{k_B T}{q},$$

where $n \in [1, 2]$ is the diode ideality factor, $I_0$ is dark saturation current, and $V_T \approx 25.69\text{ mV}$ at $T_{\text{STC}} = 298.15\text{ K}$ ($25^\circ\text{C}$). In the ideal limit ($R_s \to 0$, $R_{\text{sh}} \to \infty$), setting $V = 0$ gives $I_{\text{sc}} = I_{\text{ph}} \propto G$, while setting $I = 0$ solves explicitly for open-circuit voltage:

$$V_{\text{oc}} = n V_T \ln\!\left(\frac{I_{\text{ph}}}{I_0} + 1\right) \approx n V_T \ln\!\left(\frac{I_{\text{sc}}}{I_0}\right).$$

Because $I_{\text{sc}} \propto G$, changing irradiance at fixed cell temperature shifts $V_{\text{oc}}$ only logarithmically: $\Delta V_{\text{oc}} = n V_T \ln(G_2/G_1)$. In contrast, temperature strongly alters $V_{\text{oc}}$ through the exponential sensitivity of dark saturation current $I_0(T) = B T^3 \exp(-E_{g0}/(k_B T))$, where $E_{g0} \approx 1.21\text{ eV}$ is extrapolated silicon bandgap energy. Writing $V_{\text{oc}} = \frac{n k_B T}{q}\left[\ln I_{\text{sc}} - \ln B - 3\ln T + \frac{E_{g0}}{k_B T}\right]$ (taking $n = 1$ for diffusion-dominated silicon) and differentiating with respect to $T$ at constant $I_{\text{sc}}$ proves:

$$\frac{dV_{\text{oc}}}{dT} = \frac{V_{\text{oc}} - E_{g0}/q - 3 V_T}{T}.$$

At $T = 298.15\text{ K}$ with single-cell $V_{\text{oc}} \approx 0.65\text{ V}$, this yields $\frac{dV_{\text{oc}}}{dT} \approx \frac{0.65 - 1.21 - 0.077}{298.15} \approx -2.1\text{ mV/K}$ per cell (roughly $-0.32\%/\text{K}$). For a module of $N_s$ series cells (e.g., $60\text{–}72$ cells), the aggregate open-circuit temperature coefficient is $\beta_V = N_s (dV_{\text{oc}}/dT) < 0$, so hot summer roofs depress array voltage and peak power linearly: $V_{\text{oc}}(T_c) \approx V_{\text{oc,STC}} + \beta_V(T_c - 25^\circ\text{C})$.

### 2.2 Maximum Power Point (MPP) Condition and Fill Factor

Electrical output power $P(V) = V I(V)$ vanishes at both $V = 0$ and $V = V_{\text{oc}}$ and attains a unique maximum at the $I\text{--}V$ knee $(V_{\text{mpp}}, I_{\text{mpp}})$ where $\frac{dP}{dV} = 0$:

$$\frac{d(VI)}{dV} = I + V\frac{dI}{dV} = 0 \implies \left.\frac{dI}{dV}\right|_{\text{mpp}} = -\frac{I_{\text{mpp}}}{V_{\text{mpp}}}.$$

Substituting the ideal diode law $I = I_{\text{sc}} - I_0(e^{V/(n V_T)} - 1)$ and its derivative $\frac{dI}{dV} = -\frac{I_0}{n V_T} e^{V/(n V_T)}$ into the optimality condition gives the transcendental MPP relation:

$$\left(1 + \frac{V_{\text{mpp}}}{n V_T}\right)\exp\!\left(\frac{V_{\text{mpp}}}{n V_T}\right) = \frac{I_{\text{sc}}}{I_0} + 1 = \exp\!\left(\frac{V_{\text{oc}}}{n V_T}\right).$$

Summarizing the ratio of maximum power to the bounding rectangle $V_{\text{oc}} I_{\text{sc}}$ defines the dimensionless **fill factor**:

$$\text{FF} = \frac{V_{\text{mpp}} I_{\text{mpp}}}{V_{\text{oc}} I_{\text{sc}}} \implies P_{\text{mpp}} = \text{FF} \cdot V_{\text{oc}} I_{\text{sc}}.$$

For normalized open-circuit voltage $v_{\text{oc}} = V_{\text{oc}}/(n V_T) > 10$, solving the transcendental MPP equation closely matches Green's analytical fill-factor approximation $\text{FF}_0 = \frac{v_{\text{oc}} - \ln(v_{\text{oc}} + 0.72)}{v_{\text{oc}} + 1}$ (around $0.82\text{–}0.84$ for ideal silicon), while parasitic series resistance $R_s$ degrades fill factor linearly via $\text{FF} \approx \text{FF}_0(1 - r_s)$ with normalized resistance $r_s = R_s I_{\text{sc}} / V_{\text{oc}}$.

### 2.3 Thévenin Battery Efficiency, Constant-Power Root, and Peukert/C-Rate Sag

Representing an electrochemical battery rack at a given state of charge ($\text{SoC}$) by open-circuit EMF $V_{\text{oc}}(\text{SoC})$ in series with lumped internal resistance $R_{\text{int}}$ gives terminal voltage under discharge ($I > 0$) and charge ($I_{\text{chg}} > 0$):

$$V_t = V_{\text{oc}} - I R_{\text{int}} \quad (\text{discharge}), \qquad V_t = V_{\text{oc}} + I_{\text{chg}} R_{\text{int}} \quad (\text{charge}).$$

Instantaneous electrochemical-to-terminal **discharge efficiency** equals the ratio of delivered terminal power $P_t = V_t I$ to internal chemical power drawn $P_{\text{chem}} = V_{\text{oc}} I$:

$$\eta_{\text{dis}} = \frac{V_t I}{V_{\text{oc}} I} = \frac{V_t}{V_{\text{oc}}} = 1 - \frac{I R_{\text{int}}}{V_{\text{oc}}}, \qquad P_{\text{loss,int}} = I^2 R_{\text{int}}.$$

When a battery supplies a regulated DC-link inverter drawing constant terminal power $P_t$, terminal sag forces discharge current higher than the lossless estimate $P_t / V_{\text{oc}}$. Solving the exact quadratic power balance $P_t = V_{\text{oc}} I - I^2 R_{\text{int}} \implies R_{\text{int}} I^2 - V_{\text{oc}} I + P_t = 0$ yields two roots; only the lower-current, higher-voltage branch is stable:

$$I = \frac{V_{\text{oc}} - \sqrt{V_{\text{oc}}^2 - 4 R_{\text{int}} P_t}}{2 R_{\text{int}}}, \qquad P_{t,\max} = \frac{V_{\text{oc}}^2}{4 R_{\text{int}}} \quad (\text{at } \eta_{\text{dis}} = 50\%).$$

Normalizing discharge current by nameplate capacity $Q_{\text{nom}}$ ($\text{Ah}$) defines **C-rate** $C_{\text{rate}} = I / Q_{\text{nom}}$ ($\text{h}^{-1}$). Beyond ohmic $I R_{\text{int}}$ voltage sag, solid-state and electrolyte ion-diffusion limits cause accessible discharge capacity to shrink at high C-rates, captured empirically by **Peukert's law**:

$$t_{\text{dis}} = H_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^k \implies Q_{\text{eff}}(I) = I\,t_{\text{dis}} = Q_{\text{ref}}\left(\frac{I_{\text{ref}}}{I}\right)^{k - 1},$$

where $k = 1.00$ for an ideal rate-independent cell, $k \approx 1.02\text{–}1.08$ for lithium iron phosphate (LFP) cells, and $k \approx 1.15\text{–}1.30$ for flooded lead-acid batteries. Bounding depth of discharge ($\text{DoD}_{\max} < 1$) further trades per-cycle usable energy ($E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}}$) for extended cycle lifetime.

## 3. Quantitative Scaling & Regime Comparison

| Resource / Operating Regime | Key Scaling Law | Typical Parameter Range | Efficiency / Derating Behavior | Primary Physical Bottleneck |
| --- | --- | --- | --- | --- |
| PV STC ($1000\text{ W/m}^2, 25^\circ\text{C}$) | $P_{\text{mpp}} = \text{FF}\cdot V_{\text{oc}} I_{\text{sc}}$ | $\text{FF} \approx 0.75\text{–}0.82$ | Reference rating baseline | Series $R_s$ & recombination $n$ |
| PV hot roof ($T_c = 65^\circ\text{C}$) | $\Delta V_{\text{oc}} = \beta_V \Delta T$ | $\beta_V \approx -0.35\%/\text{K}$ | $-12\text{–}16\%$ power loss vs. STC | Bandgap & $I_0(T)$ rise shrink $V_{\text{oc}}$ |
| PV low irradiance ($200\text{ W/m}^2$) | $I_{\text{sc}} \propto G$; $V_{\text{oc}} \propto \ln G$ | Shunt $R_{\text{sh}}$ dominates | Slight $\text{FF}$ drop if $R_{\text{sh}}$ is low | Shunt leakage current $V / R_{\text{sh}}$ |
| LFP BESS slow discharge ($0.25\text{C}$) | $\eta_{\text{dis}} = 1 - I R_{\text{int}}/V_{\text{oc}}$ | $k \approx 1.03$, $\text{DoD}_{\max} \approx 0.85$ | $\eta_{\text{dis}} \approx 96\text{–}98\%$ | Minimal sag; long cycle life |
| High-rate BESS ($1.0\text{–}2.0\text{C}$) | $P_{\text{loss}} = I^2 R_{\text{int}}$ | $4\times\text{–}16\times$ joule heat | Strong sag + Peukert capacity loss | Thermal cooling & polarization overpotential |
| Lead-acid BESS ($0.5\text{C}$) | $Q_{\text{eff}} \propto I^{1-k}$ | $k \approx 1.20$, $\text{DoD}_{\max} \approx 0.50$ | Steep capacity derating at high rate | Sulfation & electrolyte diffusion |

## 4. Worked Example: PV Derating and Storage Discharge (`SynthPVBatt-8`)

Consider synthetic PV string `SynthPV-8` ($V_{\text{oc,STC}} = 44.0\text{ V}$, $I_{\text{sc,STC}} = 10.0\text{ A}$, $\text{FF} = 0.770$, $\beta_V = -0.150\text{ V/K}$) paired with battery rack `SynthBatt-8` ($E_{\text{nom}} = 256.0\text{ kWh}$, $V_{\text{oc}} = 512.0\text{ V}$, $Q_{\text{nom}} = 500.0\text{ Ah}$, $R_{\text{int}} = 0.128\ \Omega$).

1. **PV STC peak power and cell-temperature shift at $T_c = 55.0^\circ\text{C}$:**
   $P_{\text{mpp,STC}} = 0.770 \times 44.0 \times 10.0 = 338.8\text{ W}$ per module. At $T_c = 55^\circ\text{C}$ ($\Delta T = +30\text{ K}$), $V_{\text{oc}} = 44.0 - 0.150(30) = 39.50\text{ V}$ (a $10.23\%$ voltage drop).
2. **Battery discharge at $0.40\text{C}$ ($I = 0.40 \times 500.0 = 200.0\text{ A}$):**
   Terminal voltage drops to $V_t = 512.0 - 200.0(0.128) = 486.4\text{ V}$, giving $\eta_{\text{dis}} = 486.4 / 512.0 = 95.00\%$, terminal power $P_t = 486.4 \times 200.0 = 97.28\text{ kW}$, and internal heat dissipation $P_{\text{loss,int}} = 200^2(0.128) = 5.120\text{ kW}$.
3. **Constant-power root check:** Requiring $P_t = 97.28\text{ kW}$ via $I = [512.0 - \sqrt{512.0^2 - 4(0.128)(97{,}280)}] / (2 \times 0.128) = (512.0 - 460.8)/0.256 = 200.0\text{ A}$ recovers the exact operating current—$5.26\%$ above the naive lossless estimate $97{,}280 / 512.0 = 190.0\text{ A}$.

## 5. Model Breakdown & Engineering Confounders

- **Partial shading and multi-peak PV curves:** Shading a single cell in a series PV string forces bypass-diode conduction, creating multiple local maxima on the $P(V)$ curve that trap simple perturb-and-observe MPPT trackers far below global peak power.
- **Transient electrochemical RC polarization and hysteresis:** Real cells exhibit two-time-constant $RC$ charge-transfer ($\sim 1\text{–}10\text{ s}$) and solid-diffusion ($\sim 100\text{–}1000\text{ s}$) voltage relaxation plus charge/discharge open-circuit hysteresis, making flat-plateau LFP state-of-charge estimation ambiguous from voltage alone.
- **Cold-temperature impedance growth and lithium plating:** Internal resistance $R_{\text{int}}(T)$ rises exponentially below $10^\circ\text{C}$ (Arrhenius kinetics), simultaneously collapsing discharge power headroom and accelerating lithium plating during cold charging.
- **Calendar and cycle capacity fade (SoH):** Solid-electrolyte interphase (SEI) growth and active-material loss gradually shrink $Q_{\text{nom}}$ and raise $R_{\text{int}}$ over years, tightening end-of-life autonomy budgets relative to beginning-of-life nameplate ratings.

All cell and rack parameters are synthetic teaching models; this reading provides no battery management system (BMS) setpoint, UL fire-code compliance, electrical licensing, or field installation instruction.
