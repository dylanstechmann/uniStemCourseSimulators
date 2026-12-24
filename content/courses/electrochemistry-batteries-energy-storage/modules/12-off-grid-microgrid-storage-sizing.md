# Off-Grid & Microgrid Facility Autonomy Storage Sizing, Inverter Losses & LCOS

## Learning aims

Translating cell-level electrochemistry into a stationary facility energy-storage system requires accounting for every compounding derating factor separating nameplate kilowatt-hours printed on a battery rack from AC kilowatt-hours actually delivered to laboratory equipment at the end of a decade-long service life. Depth-of-discharge limits, DC-to-AC inverter efficiency, cold-weather capacity derating, and end-of-life state-of-health fade all multiply together—shrinking usable energy by $35\text{–}50\%$ relative to nominal ratings. This lesson derives the complete multi-day autonomy nameplate sizing equation, maps DC bus voltage and capacity into series-parallel ($N_s \mathrm{S} N_p \mathrm{P}$) string topology, checks peak-power C-rate and ohmic sag, and formulates levelized cost of storage (LCOS) using synthetic unitless currency while maintaining strict non-operational scope boundaries.

## Compounding derating chain from nameplate to AC autonomy

Consider an off-grid research station or resilient laboratory microgrid requiring daily AC energy $E_{\mathrm{day}}$ ($\mathrm{kW\cdot h/day}$) across $N_{\mathrm{aut}}$ days of zero-generation autonomy (total required AC energy $E_{\mathrm{req}} = E_{\mathrm{day}} N_{\mathrm{aut}}$) with peak AC power demand $P_{\mathrm{peak}}$ ($\mathrm{kW}$). Four independent derating factors reduce the energy a stationary battery bank can deliver at its AC inverter terminals near end of life:

1. **Maximum depth of discharge ($\mathrm{DoD}_{\max}$):** To preserve cycle life and reserve a safe buffer against deep-discharge over-voltage damage, operators restrict cycling to a fraction of capacity (commonly $0.80\text{–}0.90$ for LFP, $0.80$ for VRFB, $0.50$ for lead-acid).
2. **One-way inverter discharge efficiency ($\eta_{\mathrm{inv}}$):** Converting DC rack power to regulated AC facility power consumes $4\text{–}12\%$ in switching, transformer, and auxiliary control losses ($\eta_{\mathrm{inv}} \approx 0.88\text{–}0.96$).
3. **Temperature capacity derating factor ($\eta_{\mathrm{temp}}$):** Cold ambient temperatures raise electrolyte viscosity and internal impedance, reducing deliverable discharge capacity ($\eta_{\mathrm{temp}} = 1.00$ in conditioned rooms near $298\ \mathrm{K}$, dropping to $0.80\text{–}0.88$ near $268\ \mathrm{K}$).
4. **End-of-life state of health ($\mathrm{SOH}_{\mathrm{EOL}}$):** Because autonomy must still hold on the final year of service—not only on commissioning day—sizing uses the end-of-life capacity fraction (commonly $0.80$).

## Derivation: autonomy nameplate sizing, series-parallel topology, and synthetic LCOS

### 1. Required nameplate energy and autonomy margin

Equating end-of-life usable AC energy $E_{\mathrm{usable}} = E_{\mathrm{nameplate}}\,\mathrm{DoD}_{\max}\,\eta_{\mathrm{inv}}\,\eta_{\mathrm{temp}}\,\mathrm{SOH}_{\mathrm{EOL}}$ to required autonomy energy $E_{\mathrm{day}} N_{\mathrm{aut}}$ yields the minimum required nameplate energy capacity:

$$
E_{\mathrm{nameplate,min}} = \frac{E_{\mathrm{day}} \, N_{\mathrm{aut}}}{\mathrm{DoD}_{\max} \, \eta_{\mathrm{inv}} \, \eta_{\mathrm{temp}} \, \mathrm{SOH}_{\mathrm{EOL}}}.
$$

For any candidate bank of installed nameplate energy $E_{\mathrm{nameplate}}$, the dimensionless **autonomy energy margin** $\Psi_E$ is

$$
\Psi_E = \frac{E_{\mathrm{usable}}}{E_{\mathrm{day}} \, N_{\mathrm{aut}}} = \frac{E_{\mathrm{nameplate}}}{E_{\mathrm{nameplate,min}}} \ge 1.00.
$$

Look how severely the four factors compound: even when every individual factor looks comfortable ($\mathrm{DoD}_{\max} = 0.85$, $\eta_{\mathrm{inv}} = 0.94$, $\eta_{\mathrm{temp}} = 0.90$, $\mathrm{SOH}_{\mathrm{EOL}} = 0.80$), their product is only $0.575$—requiring $1 / 0.575 = 1.74\times$ the nameplate capacity of the raw AC outage energy! Ignoring end-of-life fade or depth-of-discharge during initial sizing guarantees blackouts in year eight.

### 2. Series-parallel topology, peak DC current, and voltage sag

To build a DC bank of bus voltage $V_{\mathrm{bus}}$ and nameplate energy $E_{\mathrm{nameplate}}$ ($\mathrm{kW\cdot h}$) from identical cells of nominal voltage $V_{\mathrm{cell}}$ and capacity $Q_{\mathrm{cell}}$ ($\mathrm{A\cdot h}$, single-cell energy $E_{\mathrm{cell}} = V_{\mathrm{cell}} Q_{\mathrm{cell}} / 1000\ \mathrm{kW\cdot h}$):

$$
N_s = \frac{V_{\mathrm{bus}}}{V_{\mathrm{cell}}}, \qquad N_p = \frac{E_{\mathrm{nameplate}}}{N_s \, E_{\mathrm{cell}}}, \qquad N_{\mathrm{tot}} = N_s N_p.
$$

Peak AC load $P_{\mathrm{peak}}$ draws DC bus power $P_{\mathrm{DC}} = P_{\mathrm{peak}} / \eta_{\mathrm{inv}}$, imposing peak pack current, effective pack C-rate, and fractional ohmic voltage sag across total pack resistance $R_{\mathrm{pack}} = (N_s / N_p)\,R_{\mathrm{cell}} + R_{\mathrm{busbar}}$:

$$
I_{\mathrm{peak}} = \frac{1000\,P_{\mathrm{peak}}}{\eta_{\mathrm{inv}} \, V_{\mathrm{bus}}}, \qquad C_{\mathrm{peak}} = \frac{P_{\mathrm{peak}}}{\eta_{\mathrm{inv}} \, E_{\mathrm{nameplate}}}, \qquad \delta V_{\mathrm{sag}} = 100 \times \frac{I_{\mathrm{peak}} \, R_{\mathrm{pack}}}{V_{\mathrm{bus}}}.
$$

Notice a vital distinction between **energy-limited** and **power-limited** sizing: a $2\text{-day}$ off-grid autonomy bank typically runs at gentle C-rates ($0.08\text{–}0.15\mathrm{C}$), whereas a $30\text{-minute}$ peak-shaving battery must be upsized above its energy requirement simply to keep $C_{\mathrm{peak}} \le C_{\max}$ and hold $\delta V_{\mathrm{sag}}$ above inverter undervoltage trip limits!

### 3. Synthetic levelized cost of storage (LCOS)

Upfront capital expenditure ($C_{\mathrm{capex}}$, expressed here in arbitrary synthetic unitless currency $\mathrm{CU}$ rather than live vendor quotes) does not by itself identify the lowest-cost storage architecture: a cheaper chemistry that fades to $80\%$ SOH in $800$ cycles often costs far more per delivered kilowatt-hour than a pricier LFP or VRFB bank lasting $3600\text{–}10{,}000$ cycles. Using average state of health over life $\overline{\mathrm{SOH}} = (1 + \mathrm{SOH}_{\mathrm{pred}}/100)/2$ across $N_{\mathrm{life}}$ equivalent full cycles, total lifetime AC energy delivered is

$$
E_{\mathrm{life}} = N_{\mathrm{life}} \, E_{\mathrm{nameplate}} \, \mathrm{DoD}_{\max} \, \eta_{\mathrm{inv}} \, \overline{\mathrm{SOH}},
$$

and the simplified capital-only **synthetic levelized cost of storage** ($\mathrm{LCOS}$, in $\mathrm{CU/(kW\cdot h)}$) is

$$
\mathrm{LCOS} = \frac{C_{\mathrm{capex}}}{E_{\mathrm{life}}} \quad \left(\text{or } \mathrm{LCOS}_{\mathrm{full}} = \frac{C_{\mathrm{capex}} + C_{\mathrm{O\&M}}}{E_{\mathrm{life}}} + \frac{p_{\mathrm{chg}}}{\eta_{\mathrm{RT,AC}}}\right),
$$

where adding charging electricity price $p_{\mathrm{chg}} / \eta_{\mathrm{RT,AC}}$ shows explicitly how poor round-trip efficiency inflates every delivered kilowatt-hour when charging energy is not free!

## Fully worked example

Size and audit a synthetic stationary LFP battery bank for a fictional off-grid research station needing $E_{\mathrm{day}} = 120.0\ \mathrm{kW\cdot h/day}$ over $N_{\mathrm{aut}} = 2.0\ \mathrm{days}$ ($E_{\mathrm{req}} = 240.0\ \mathrm{kW\cdot h}$) with peak AC load $P_{\mathrm{peak}} = 40.0\ \mathrm{kW}$, DC bus $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $\mathrm{DoD}_{\max} = 0.85$, $\eta_{\mathrm{inv}} = 0.94$, conditioned enclosure ($\eta_{\mathrm{temp}} = 1.00$), and $\mathrm{SOH}_{\mathrm{EOL}} = 0.80$.

1. **Minimum required nameplate energy and installed margin (`R_ESS_1`):**
   $$
   E_{\mathrm{nameplate,min}} = \frac{120.0 \times 2.0}{0.85 \times 0.94 \times 1.00 \times 0.80} = \frac{240.0}{0.6392} = 375.47\ \mathrm{kW\cdot h}.
   $$
   Selecting an installed bank of $E_{\mathrm{nameplate}} = 400.0\ \mathrm{kW\cdot h}$ yields usable EOL energy $E_{\mathrm{usable}} = 255.68\ \mathrm{kW\cdot h}$ and autonomy margin $\Psi_E = 255.68 / 240.0 = 1.0653$ ($+6.5\%$ margin). If the enclosure were instead unheated at $268\ \mathrm{K}$ ($\eta_{\mathrm{temp}} = 0.85$), $E_{\mathrm{nameplate,min}}$ would jump to $375.47 / 0.85 = 441.7\ \mathrm{kW\cdot h}$—immediately breaking the $400\ \mathrm{kW\cdot h}$ bank!

2. **Series-parallel cell array topology:** Using synthetic $3.20\ \mathrm{V}$, $100.0\ \mathrm{A\cdot h}$ LFP cells ($E_{\mathrm{cell}} = 0.320\ \mathrm{kW\cdot h}$):
   $$
   N_s = \frac{400.0}{3.20} = 125\ \text{cells in series}, \qquad E_{\mathrm{string}} = 125 \times 0.320 = 40.0\ \mathrm{kW\cdot h},
   $$
   $$
   N_p = \frac{400.0}{40.0} = 10\ \text{parallel strings}, \qquad N_{\mathrm{tot}} = 125 \times 10 = 1250\ \text{cells}.
   $$

3. **Peak DC current, C-rate, and ohmic voltage sag ($R_{\mathrm{pack}} = 0.120\ \Omega$):**
   $$
   I_{\mathrm{peak}} = \frac{40{,}000}{0.94 \times 400.0} = 106.38\ \mathrm{A} \ (10.64\ \mathrm{A/string}), \qquad C_{\mathrm{peak}} = \frac{40.0}{0.94 \times 400.0} = 0.1064\ \mathrm{h}^{-1},
   $$
   $$
   \delta V_{\mathrm{sag}} = 100 \times \frac{106.383 \times 0.120}{400.0} = 3.19\%.
   $$

4. **Capital-only synthetic LCOS:** With $C_{\mathrm{capex}} = 220{,}000\ \mathrm{CU}$, $N_{\mathrm{life}} = 3600$ cycles, and $\mathrm{SOH}_{\mathrm{pred}} = 85.0\%$ ($\overline{\mathrm{SOH}} = 0.9250$):
   $$
   E_{\mathrm{life}} = 3600 \times 400.0 \times 0.85 \times 0.94 \times 0.9250 = 1{,}064{,}333\ \mathrm{kW\cdot h},
   $$
   $$
   \mathrm{LCOS} = \frac{220{,}000}{1{,}064{,}333} = 0.2067\ \mathrm{CU/(kW\cdot h)}.
   $$
   If a competing pack had the same lifetime throughput but $15\%$ higher CAPEX and poor efficiency $\eta_{\mathrm{RT,AC}} = 64\%$ charging from electricity priced at $0.12\ \mathrm{CU/(kW\cdot h)}$, the energy-cost term $0.12 / 0.64 = 0.1875$ versus $0.12 / 0.8376 = 0.1433$ adds another $0.044\ \mathrm{CU/(kW\cdot h)}$ penalty on every single delivered kilowatt-hour!

## Regimes and model breakdown

Deterministic single-value autonomy sizing treats daily load and solar/wind recharge as flat averages; real off-grid microgrids require multi-year hourly stochastic time-series simulations to quantify loss-of-load probability (LOLP), inverter part-load efficiency curves (inverters drop well below rated $\eta_{\mathrm{inv}}$ at $< 10\%$ load), standby BMS/HVAC parasitic loads, and discount-rate / replacement-year cash flows in full financial LCOS. Most critically, algebraic sizing never addresses electrical fault interrupting ratings, DC arc-flash protection, UL 9540 / UL 9540A thermal-propagation spacing, NFPA 855 building fire codes, NEC Article 706 installation rules, or IEEE 1547 utility grid-interconnection protection relays. All sizing examples and LCOS figures in this package are strictly synthetic-original educational models and are non-operational.
