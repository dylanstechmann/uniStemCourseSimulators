# Solar Photovoltaic and Electrochemical Storage Systems

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Single-Diode PV Model, Fill Factor, and Irradiance/Temperature Scaling

A solar photovoltaic (PV) cell is modeled electrically as a light-generated current source $I_{\text{ph}}$ in parallel with an exponential p–n junction diode, shunted by leakage resistance $R_{\text{sh}}$ and coupled through series contact resistance $R_s$:

$$I = I_{\text{ph}} - I_0\left[\exp\!\left(\frac{V + I R_s}{n V_T}\right) - 1\right] - \frac{V + I R_s}{R_{\text{sh}}},$$

where $n$ is the diode ideality factor and $V_T = k_B T / q \approx 25.69\text{ mV}$ at $298.15\text{ K}$. Two boundary points anchor every I–V curve: short-circuit current $I_{\text{sc}}$ (at $V = 0$) and open-circuit voltage $V_{\text{oc}}$ (at $I = 0$). Neither boundary delivers electrical power ($P = VI = 0$). Maximum power $P_{\text{mpp}} = V_{\text{mpp}} I_{\text{mpp}}$ occurs at the knee of the I–V curve, summarized by the dimensionless **fill factor**:

$$\text{FF} = \frac{V_{\text{mpp}} I_{\text{mpp}}}{V_{\text{oc}} I_{\text{sc}}}.$$

High-quality crystalline cells typically achieve $\text{FF} \approx 0.75\text{–}0.82$; elevated series resistance $R_s$ rounds the knee and degrades $\text{FF}$. Away from Standard Test Conditions ($G_{\text{STC}} = 1000\text{ W/m}^2$, $T_{\text{STC}} = 25^\circ\text{C}$):
- Short-circuit current scales nearly linearly with plane-of-array irradiance: $I_{\text{sc}}(G) \approx I_{\text{sc,STC}}(G / G_{\text{STC}})$.
- Open-circuit voltage varies logarithmically with irradiance and falls linearly with cell temperature $T_c$: $V_{\text{oc}}(T_c) \approx V_{\text{oc,STC}} + \beta_V (T_c - 25^\circ\text{C})$, where $\beta_V < 0$ (typically $-0.30\%/\text{K}$ to $-0.40\%/\text{K}$ for silicon). Maximum-power-point tracking (MPPT) DC–DC stages adjust input impedance continuously so the PV array stays near $(V_{\text{mpp}}, I_{\text{mpp}})$ as $G$ and $T_c$ drift.

## 2. Thévenin Battery Equivalent, Discharge Efficiency, and C-Rate Bounds

For energy-budget and steady-state microgrid sizing, an electrochemical battery pack at a given state of charge ($\text{SoC}$) is modeled by an open-circuit voltage source $V_{\text{oc}}(\text{SoC})$ in series with lumped internal resistance $R_{\text{int}}$ (combining ohmic electrolyte/tab resistance and linearized polarization):

$$V_t = V_{\text{oc}} - I R_{\text{int}} \quad (\text{discharge } I > 0), \qquad V_t = V_{\text{oc}} + |I| R_{\text{int}} \quad (\text{charge}).$$

Instantaneous electrochemical-to-terminal **discharge efficiency** is the ratio of terminal power $V_t I$ to internal chemical power $V_{\text{oc}} I$:

$$\eta_{\text{dis}} = \frac{V_t}{V_{\text{oc}}} = 1 - \frac{I R_{\text{int}}}{V_{\text{oc}}}, \qquad P_{\text{loss,int}} = I^2 R_{\text{int}}.$$

Because internal joule heating scales quadratically with current, high-rate operation degrades both efficiency and usable capacity. Current rate is normalized by nameplate capacity $Q_{\text{nom}}$ (in $\text{Ah}$) as **C-rate**: $C_{\text{rate}} = I / Q_{\text{nom}}$ in $\text{h}^{-1}$ (so $0.5\text{C}$ discharges nominal capacity in $2.0\text{ h}$). Bounding depth-of-discharge ($\text{DoD}$) below $100\%$ (e.g., $\text{DoD}_{\max} = 0.80$) limits electrode strain and lithium plating, trading usable energy per cycle ($E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}}$) for extended cycle life.

## 3. Worked Example: PV Derating and Storage Discharge (`SynthPVBatt-8`)

Consider synthetic PV string `SynthPV-8` ($V_{\text{oc,STC}} = 44.0\text{ V}$, $I_{\text{sc,STC}} = 10.0\text{ A}$, $\text{FF} = 0.770$, $\beta_V = -0.150\text{ V/K}$) paired with battery rack `SynthBatt-8` ($E_{\text{nom}} = 256.0\text{ kWh}$, $V_{\text{oc}} = 512.0\text{ V}$, $Q_{\text{nom}} = 500.0\text{ Ah}$, $R_{\text{int}} = 0.128\ \Omega$).

1. **PV STC peak power and cell-temperature shift at $T_c = 55.0^\circ\text{C}$:**
   $P_{\text{mpp,STC}} = 0.770 \times 44.0 \times 10.0 = 338.8\text{ W}$ per module. At $T_c = 55^\circ\text{C}$ ($\Delta T = +30\text{ K}$), $V_{\text{oc}} = 44.0 - 0.150(30) = 39.50\text{ V}$ (a $10.23\%$ voltage drop).
2. **Battery discharge at $0.40\text{C}$ ($I = 0.40 \times 500.0 = 200.0\text{ A}$):**
   Terminal voltage drops to $V_t = 512.0 - 200.0(0.128) = 486.4\text{ V}$, giving $\eta_{\text{dis}} = 486.4 / 512.0 = 95.00\%$, terminal power $P_t = 486.4 \times 200.0 = 97.28\text{ kW}$, and internal heat dissipation $P_{\text{loss,int}} = 200^2(0.128) = 5.120\text{ kW}$.

## 4. Modeling Assumptions and Non-Operational Boundaries

Single-diode and lumped Thévenin models neglect partial shading mismatch, RC diffusion polarization transients, state-of-health fade, and thermal runaway kinetics. All cell and rack parameters are synthetic teaching models; this reading provides no battery management system (BMS) setpoint, UL fire-code compliance, or field installation instruction.
