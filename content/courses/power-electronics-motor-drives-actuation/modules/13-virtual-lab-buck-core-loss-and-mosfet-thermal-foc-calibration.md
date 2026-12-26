# Virtual Lab: Synthetic Buck/DCM Ripple, Ferrite Core Loss & MOSFET Thermal/FOC Calibration

## Learning aims

Closed-form converter equations feel effortless on paper until you inherit real—or realistically structured—bench characterization tables marred by missed oscilloscope triggers, missing calorimeter sweeps, light-load mode transitions, ferrite core saturation knees, and electro-thermal runaway. Pushing all six rows of a power-stage metrology CSV straight through an unweighted spreadsheet trendline extracts silently corrupted inductance $L$, inflated Steinmetz exponent $\beta$, and underestimated motor torque constant $K_t$ that poison every downstream compensator and thermal heatsink design.

This virtual laboratory trains disciplined power-electronics metrology across three `synthetic-original` CSV tables stored in `labs/`:
1. `labs/buck-ripple-dcm-synthetic.csv` — synthetic $48.0\ \mathrm{V} \to 12.0\ \mathrm{V}$ asynchronous buck frequency and load sweep for CCM inductance $L$ extraction and DCM voltage-jump detection;
2. `labs/ferrite-steinmetz-core-loss-synthetic.csv` — synthetic $100.0\ \mathrm{kHz}$ MnZn ferrite core-loss sweep across peak flux density $\hat{B}$ for log-log Steinmetz $\beta$ extraction and saturation-knee detection;
3. `labs/mosfet-thermal-foc-torque-synthetic.csv` — synthetic $48.0\ \mathrm{V}$ robotic PMSM FOC torque and MOSFET junction-temperature calibration sweep for linear $(K_t, R_{\mathrm{on}})$ extraction and coupled stator-saturation / thermal-runaway detection.

Every table deliberately embeds **one blank missing observation** (`B4`, `C4`, `F4`) and **one out-of-regime physical breakdown point** (`B6`, `C6`, `F6`). Your objective is to apply physical regime gates *before* fitting, preserve blank cells strictly un-imputed while separating labeled model forecasts, and quantify residuals transparently.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV tables carries `data_status = synthetic-original`. No commercial oscilloscope captures, vendor ferrite datasheets, or live dynamometer bench traces were imported. Two non-negotiable laboratory data-integrity rules govern every calculation in this module:

- **Rule 1 — Preserve blank observations strictly un-imputed:** Missing instrument rows (`B4` at $f_{\mathrm{sw}} = 125.0\ \mathrm{kHz}$, `C4` at $\hat{B} = 160.0\ \mathrm{mT}$, and `F4` at $I_q = 16.0\ \mathrm{A}$) represent real acquisition dropouts (an untriggered current probe, a dropped calorimeter log frame, or a skipped thermocouple sample). Never fill blanks with zeros, never overwrite raw measured columns with fitted numbers, and never delete the row silently! Keep raw measured cells empty and report any model forecast in a separate `model_predicted` column.
- **Rule 2 — Quarantine physical regime breakdowns before regression:** Linearizing a power-electronics law succeeds only inside the domain where its physical assumptions hold. Inspect operating metadata ($I_{\mathrm{load}}$ vs. $I_{\mathrm{crit}}$, $\hat{B}$ vs. $B_{\mathrm{sat}}$, and $I_q$ / $T_J$ curvature) to exclude DCM row `B6`, magnetically saturated core row `C6`, and coupled stator-saturation / thermal-runaway row `F6` prior to parameter fitting.

## Derivation: linearized calibration transformations and breakdown diagnostics

Each of the three virtual-lab datasets linearizes cleanly inside its valid physical window:

### Lab 1 — Buck CCM inductance extraction & DCM gate (`labs/buck-ripple-dcm-synthetic.csv`)

Inside Continuous Conduction Mode ($I_{\mathrm{load}} \ge I_{\mathrm{crit}} = \Delta I_L / 2$) at fixed $V_{\mathrm{in}}$ and duty ratio $D$ ($V_{\mathrm{out}} = D V_{\mathrm{in}}$), inductor ripple scales inversely with switching frequency $f_{\mathrm{sw}}$:

$$
\Delta I_L = \left[\frac{V_{\mathrm{out}}(1 - D)}{L}\right]\left(\frac{1}{f_{\mathrm{sw}}}\right) \implies L = \frac{V_{\mathrm{out}}(1 - D)}{f_{\mathrm{sw}}\,\Delta I_L}.
$$

Plotting $\Delta I_L$ against $u \equiv 1 / f_{\mathrm{sw}}$ produces a straight line through the origin of slope $m_{\mathrm{buck}} = V_{\mathrm{out}}(1 - D) / L$, recovering $L$ immediately! Whenever an asynchronous (diode-rectified) buck drops below $I_{\mathrm{crit}}$, it enters Discontinuous Conduction Mode (Lesson 1) where output voltage jumps sharply above $D V_{\mathrm{in}}$:

$$
V_{\mathrm{out,DCM}} = \frac{V_{\mathrm{in}}}{1 + \dfrac{2 L f_{\mathrm{sw}} I_{\mathrm{load}}}{D^2 V_{\mathrm{in}}}}, \qquad I_{\mathrm{pk,DCM}} = \frac{(V_{\mathrm{in}} - V_{\mathrm{out,DCM}}) D}{L f_{\mathrm{sw}}}.
$$

Any row displaying $V_{\mathrm{out}} > D V_{\mathrm{in}}$ at light load must be quarantined from CCM inductance regression!

### Lab 2 — Steinmetz ferrite core-loss linearization & saturation gate (`labs/ferrite-steinmetz-core-loss-synthetic.csv`)

At constant switching frequency $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$ and core volume $V_e = 10.0\ \mathrm{cm}^3$, sinusoidal Steinmetz core-loss density follows $P_v(\hat{B}) = C_f (\hat{B} / B_{\mathrm{ref}})^\beta$, which transforms into a straight line in log-log coordinates:

$$
\ln P_v = \ln C_f + \beta \ln\!\left(\frac{\hat{B}}{B_{\mathrm{ref}}}\right), \qquad P_{\mathrm{core}} = P_v\,V_e.
$$

Regressing $\ln P_v$ on $\ln(\hat{B} / B_{\mathrm{ref}})$ recovers flux exponent $\beta$ as the slope and reference density $C_f$ as the intercept. Once peak flux crosses ferrite saturation $B_{\mathrm{sat}} \approx 380\ \mathrm{mT}$, magnetic permeability collapses, exciting huge harmonic currents, minor hysteresis loop expansion, and steep excess heating above the Steinmetz line!

### Lab 3 — PMSM FOC linear torque & constant-$R_{DS(\text{on})}$ thermal fit (`labs/mosfet-thermal-foc-torque-synthetic.csv`)

In an unsaturated surface-mounted PMSM ($i_d = 0$, $p = 7$, $\psi_f = 0.0250\ \mathrm{V\cdot s}$) driven by an inverter stage with constant warm on-resistance $R_{\mathrm{on}}$, fixed switching loss $P_{\mathrm{sw},0}$, and series thermal resistance $R_{\theta JA}$, electromagnetic torque is linear in $I_q$ while junction temperature is linear in $I_q^2$:

$$
T_{\mathrm{em}}(I_q) = K_t\,I_q = \left(\frac{3}{2} p\,\psi_f\right) I_q, \qquad T_J(I_q) = \bigl(T_A + R_{\theta JA} P_{\mathrm{sw},0}\bigr) + \bigl(R_{\theta JA} R_{\mathrm{on}}\bigr) I_q^2.
$$

At severe overload $I_q$, two coupled nonlinearities break both linear lines simultaneously: (1) stator tooth saturation bends $T_{\mathrm{em}}$ **downward** below $K_t I_q$, and (2) positive temperature coefficient of $R_{DS(\text{on})}(T_J)$ bends $T_J$ **sharply upward** above the quadratic constant-$R_{\mathrm{on}}$ forecast!

## Fully worked example

Reconcile all three synthetic CSV files row by row and verify every parameter, blank forecast, and breakdown residual:

1. **Table 1 (`labs/buck-ripple-dcm-synthetic.csv`, $V_{\mathrm{in}} = 48.0\ \mathrm{V}$, $D = 0.250$, $V_{\mathrm{out,CCM}} = 12.00\ \mathrm{V}$):**
   - Clean CCM rows (`I_load = 5.00 A`): `B1` ($50\ \mathrm{kHz}, 4.000\ \mathrm{A}$), `B2` ($100\ \mathrm{kHz}, 2.000\ \mathrm{A}$), `B3` ($150\ \mathrm{kHz}, 1.333\ \mathrm{A}$), and `B5` ($200\ \mathrm{kHz}, 1.000\ \mathrm{A}$). Every clean row satisfies $f_{\mathrm{sw}} \Delta I_L = 200.0\ \mathrm{kHz\cdot A}$, recovering exact inductance:
     $$
     L = \frac{12.00(1 - 0.250)}{200{,}000} = \frac{9.00}{200{,}000} = 45.0\ \mu\mathrm{H}.
     $$
   - Blank row `B4` ($f_{\mathrm{sw}} = 125.0\ \mathrm{kHz}$): measured cells remain blank; separately labeled CCM model prediction is:
     $$
     \Delta I_{L,\mathrm{pred}}(125.0\ \mathrm{kHz}) = \frac{9.00}{(45.0 \times 10^{-6})(125{,}000)} = 1.600\ \mathrm{A}, \qquad V_{\mathrm{out,pred}} = 12.00\ \mathrm{V}.
     $$
     (At $80.0\ \mathrm{kHz}$, the same model forecasts $\Delta I_L = 2.500\ \mathrm{A}$.)
   - Breakdown row `B6` ($f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $I_{\mathrm{load}} = 0.250\ \mathrm{A} < I_{\mathrm{crit}} = 1.000\ \mathrm{A}$): asynchronous DCM boosts output voltage from $12.00\ \mathrm{V}$ up to:
     $$
     V_{\mathrm{out}} = \frac{48.0}{1 + \dfrac{2(45.0 \times 10^{-6})(100{,}000)(0.250)}{(0.250)^2(48.0)}} = \frac{48.0}{1 + 0.750} = 27.43\ \mathrm{V},
     $$
     with triangular peak current $I_{\mathrm{pk}} = (48.0 - 27.43)(0.250) / 4.50 = 1.143\ \mathrm{A}$.

2. **Table 2 (`labs/ferrite-steinmetz-core-loss-synthetic.csv`, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $V_e = 10.0\ \mathrm{cm}^3$):**
   - Clean unsaturated rows: `C1` ($50\ \mathrm{mT}, 17.68\ \mathrm{kW/m^3}, 0.177\ \mathrm{W}$), `C2` ($80\ \mathrm{mT}, 57.24\ \mathrm{kW/m^3}, 0.572\ \mathrm{W}$), `C3` ($100\ \mathrm{mT}, 100.00\ \mathrm{kW/m^3}, 1.000\ \mathrm{W}$), and `C5` ($200\ \mathrm{mT}, 565.69\ \mathrm{kW/m^3}, 5.657\ \mathrm{W}$). Log-log slope across `C1`–`C5` recovers exact Steinmetz exponent:
     $$
     \beta = \frac{\ln(565.69 / 17.68)}{\ln(200.0 / 50.0)} = \frac{\ln(32.0)}{\ln(4.0)} = 2.50, \qquad C_f = 100.0\ \mathrm{kW/m^3}\ \text{at}\ 100\ \mathrm{mT}.
     $$
   - Blank row `C4` ($\hat{B} = 160.0\ \mathrm{mT}$): measured cells stay blank; labeled Steinmetz forecast is:
     $$
     P_{v,\mathrm{pred}} = 100.0\left(\frac{160.0}{100.0}\right)^{2.50} = 323.82\ \mathrm{kW/m^3} \implies P_{\mathrm{core,pred}} = 3.238\ \mathrm{W}.
     $$
   - Breakdown row `C6` ($\hat{B} = 420.0\ \mathrm{mT} > B_{\mathrm{sat}}$): Steinmetz extrapolates $3614.6\ \mathrm{kW/m^3}$ ($36.15\ \mathrm{W}$), whereas saturated core loss leaps to $6850.0\ \mathrm{kW/m^3}$ ($68.50\ \mathrm{W}$, a **$+32.35\ \mathrm{W}$** excess saturation surge!).

3. **Table 3 (`labs/mosfet-thermal-foc-torque-synthetic.csv`, $V_{\mathrm{dc}} = 48.0\ \mathrm{V}$, $T_A = 300.0\ \mathrm{K}$):**
   - Clean rows: `F1` ($4\ \mathrm{A}, 1.050\ \mathrm{N\cdot m}, 311.20\ \mathrm{K}$), `F2` ($8\ \mathrm{A}, 2.100\ \mathrm{N\cdot m}, 320.80\ \mathrm{K}$), `F3` ($12\ \mathrm{A}, 3.150\ \mathrm{N\cdot m}, 336.80\ \mathrm{K}$), and `F5` ($20\ \mathrm{A}, 5.250\ \mathrm{N\cdot m}, 388.00\ \mathrm{K}$). Clean fits recover exact $K_t = 0.2625\ \mathrm{N\cdot m/A}$ and thermal baseline $T_J = 308.0 + 0.200\,I_q^2$.
   - Blank row `F4` ($I_q = 16.0\ \mathrm{A}$): measured cells stay blank; labeled predictions are $T_{\mathrm{em,pred}} = 4.200\ \mathrm{N\cdot m}$ and:
     $$
     T_{J,\mathrm{pred}}(16.0\ \mathrm{A}) = 308.0 + 0.200\,(16.0)^2 = 308.0 + 51.20 = 359.20\ \mathrm{K}.
     $$
   - Breakdown row `F6` ($I_q = 30.0\ \mathrm{A}$): linear torque predicts $7.875\ \mathrm{N\cdot m}$ while measured torque drops to $6.450\ \mathrm{N\cdot m}$ ($-1.425\ \mathrm{N\cdot m}$ stator saturation roll-off!), and constant-$R_{\mathrm{on}}$ thermal fit predicts $488.00\ \mathrm{K}$ while positive-TC $R_{DS(\text{on})}(T_J)$ thermal runaway drives $T_J$ up to $542.00\ \mathrm{K}$ ($+54.0\ \mathrm{K}$ excess!).

## Regimes and model breakdown

Three diagnostic caveats remain even after clean gating:
- **Slight DC-bias inductance roll-off inside CCM:** Real powdered-iron and weakly gapped inductors soften gradually with DC bias $I_{\mathrm{load}}$, whereas our clean `B1`–`B5` rows hold fixed $I_{\mathrm{load}} = 5.0\ \mathrm{A}$; sweeping $I_{\mathrm{load}}$ at fixed $f_{\mathrm{sw}}$ is needed to map incremental inductance $L(I)$.
- **Core temperature drift during calorimetry:** Ferrite Steinmetz losses vary with core temperature; high-flux calorimeter sweeps require forced temperature regulation so thermal drift does not masquerade as higher $\beta$.
- **Strict non-operational virtual-lab boundary:** All three CSV files are `synthetic-original` teaching tables from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie/utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
