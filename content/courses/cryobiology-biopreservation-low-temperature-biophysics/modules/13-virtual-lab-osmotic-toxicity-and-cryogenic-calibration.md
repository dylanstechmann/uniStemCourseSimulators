# Synthetic Virtual Lab: Osmotic Boyle–van 't Hoff, Arrhenius CPA Toxicity & Cryogenic Dewar Boil-Off Calibration

## Learning aims

Clean textbook derivations assume every data point obeys one idealized straight line with zero dropout and zero regime violation. In real cryobiology metrology—and in well-crafted computational benchmarks—calibration logs inevitably include **missing acquisition sweeps** alongside **physical out-of-regime breakdown points**: hypotonic osmotic lysis capping cell swelling, high-temperature protein denaturation bending an Arrhenius CPA toxicity curve upward, or vacuum-jacket frost-bridge degradation inflating LN2 dewar boil-off! Feeding raw un-gated CSV tables blindly into an unweighted linear spreadsheet regression silently corrupts extracted $V_b$, biases activation energy $E_a$, and overestimates cryogenic latent heat!

This virtual laboratory builds disciplined quantitative reconciliation across three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/boyle-vant-hoff-osmotic-synthetic.csv` — six-point synthetic Coulter-counter equilibrium cell volume sweep across external non-permeating osmolarity $C_e$ ($C_0 = 0.300\ \mathrm{M}$);
2. `labs/cpa-toxicity-arrhenius-synthetic.csv` — six-temperature isothermal CPA chemical hazard rate sweep ($273.15\text{–}310.15\ \mathrm{K}$);
3. `labs/cryogenic-dewar-boiloff-cooling-synthetic.csv` — six-point electrical calibration heater sweep measuring LN2 dewar volumetric boil-off ($\mathrm{mL/h}$) versus added heat load ($\mathrm{W}$).

Each CSV intentionally embeds **one blank missing observation** (`O4`, `A4`, `D4`) and **one physical out-of-regime breakdown row** (`O6`, `A6`, `D6`). Your mission is to enforce physical regime gating *before* parameter extraction, keep missing cells strictly blank while labeling model forecasts separately, and quantify breakdown residuals transparently.

All three tables belong to an AI-assisted personal hobby and learning open-source STEM project; every row carries `data_status = synthetic-original`. The virtual lab is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, conveying zero clinical QA sign-off, zero human preservation or transplant protocols, and zero FDA or tissue-bank certification.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV files is explicitly tagged `data_status = synthetic-original`; zero clinical cryobank logs, hospital tissue-bank records, or vendor calibration tables were imported. Two strict metrology hygiene rules govern every lab reconciliation:

- **Rule 1 — Never silently impute or zero-fill missing observations:** Blank rows (`O4` at $C_e = 0.750\ \mathrm{M}$, `A4` at $288.15\ \mathrm{K}$, and `D4` at $3.00\ \mathrm{W}$) reflect real instrumentation gaps (missed Coulter aperture pulse, interrupted plate readout, dropped mass-flow log). Never overwrite blank cells with `0`, never paste fitted predictions directly into the measured column, and never delete the row silently! Preserve blank cells intact and report every model forecast in a separately labeled `model_predicted` column.
- **Rule 2 — Gate physical validity regimes before linear regression:** Linearized cryobiology transforms hold exclusively inside their physical assumptions. Always inspect metadata and residuals to quarantine hypotonic lysis (`O6`), warm thermal protein-denaturation synergy (`A6`), and frost-bridge vacuum-loss excess (`D6`) *before* fitting $V_b$, $E_a$, or parasitic heat leak $\dot{Q}_0$.

## Derivation: linearized calibration transforms and physical regime gates

Each of the three virtual-lab models maps cleanly onto an exact straight-line transform inside its valid physical domain:

### Lab 1 — Boyle–van 't Hoff osmotic linearization (`labs/boyle-vant-hoff-osmotic-synthetic.csv`)

Inside the intact elastic membrane tolerance window ($V_{\min} \le V/V_0 \le V_{\max}$), equilibrium normalized volume $y = V/V_0$ is strictly linear in reciprocal normalized external osmolarity $x = C_0 / C_e$:

$$
y = (1 - V_b)\,x + V_b, \qquad V_b = y(0) = 1 - m_{\mathrm{BVH}}.
$$

Once severe hypotonicity ($C_e = 0.120\ \mathrm{M}$, $x = 2.500$, row `O6`) unfolds all membrane surface reserves past $V_{\max} \approx 1.50$, lipid bilayer tension and osmotic lysis cap measured volume sharply **below** the linear ideal ($\Delta(V/V_0) < 0$).

### Lab 2 — Arrhenius CPA toxicity linearization (`labs/cpa-toxicity-arrhenius-synthetic.csv`)

Inside the cold-to-ambient single-mechanism toxicity window ($273\text{–}295\ \mathrm{K}$), taking the natural logarithm of $k(T) = k_{\mathrm{ref}}\exp\bigl(-(E_a / R)(1/T - 1/T_{\mathrm{ref}})\bigr)$ linearizes $\ln k$ against inverse temperature $1/T$ (or scaled coordinate $u = 1000 / T$ in $\mathrm{K}^{-1}$):

$$
\ln k(T) = \ln k_{\mathrm{ref}} - \frac{E_a}{R}\left(\frac{1}{T} - \frac{1}{T_{\mathrm{ref}}}\right) \implies E_a = -R\,\frac{\Delta \ln k}{\Delta(1/T)}.
$$

At physiological warmth ($310.15\ \mathrm{K} = 37^\circ\mathrm{C}$, row `A6`), concentrated CPA triggers cooperative protein unfolding and membrane destabilization—bending measured $\ln k$ sharply **above** the cold Arrhenius straight line ($\Delta\ln k > 0$)!

### Lab 3 — Cryogenic dewar boil-off heat-load linearization (`labs/cryogenic-dewar-boiloff-cooling-synthetic.csv`)

In an intact vacuum-jacketed LN2 dewar subjected to known calibration resistor power $\dot{Q}_{\mathrm{add}}$ ($\mathrm{W}$) atop steady baseline parasitic heat leak $\dot{Q}_0$ ($\mathrm{W}$), steady volumetric boil-off rate $\dot{V}$ ($\mathrm{mL/h}$) obeys:

$$
\dot{V}(\dot{Q}_{\mathrm{add}}) = m_{\mathrm{LN2}}\,\dot{Q}_{\mathrm{add}} + b_0, \qquad m_{\mathrm{LN2}} = \frac{3.600 \times 10^6}{\rho_{\mathrm{LN2}}\,h_{fg}}, \qquad \dot{Q}_0 = \frac{b_0}{m_{\mathrm{LN2}}}.
$$

When heavy vapor discharge at high heater power ($\dot{Q}_{\mathrm{add}} = 8.00\ \mathrm{W}$, row `D6`) induces neck frost bridging and partial vacuum-jacket degradation, extra unmeasured parasitic leak enters the dewar, kicking measured boil-off sharply **above** the clean latent-heat line!

## Fully worked example

Reconcile all three synthetic CSV files row by row and verify every recovered parameter, blank-row forecast, and breakdown residual:

1. **Table 1 (`labs/boyle-vant-hoff-osmotic-synthetic.csv`, $C_0 = 0.300\ \mathrm{M}$):**
   - Clean rows: `O1` ($x = 1.500, y = 1.3750$), `O2` ($x = 1.000, y = 1.0000$), `O3` ($x = 0.600, y = 0.7000$), and `O5` ($x = 0.300, y = 0.4750$).
   - Slope across clean rows is $(1.3750 - 0.4750)/(1.500 - 0.300) = 0.9000 / 1.200 = 0.7500$, recovering exact osmotically inactive fraction $V_b = 1 - 0.7500 = 0.2500$ ($25.0\%$).
   - Blank row `O4` ($C_e = 0.750\ \mathrm{M}$, $x = 0.400$): preserve measured cell blank; separately labeled model forecast is:
     $$
     \left(\frac{V}{V_0}\right)_{\mathrm{pred}}(\mathrm{O4}) = 0.2500 + 0.7500(0.400) = 0.5500 \quad (55.0\%).
     $$
     (At a stronger hypertonic point $C_e = 1.500\ \mathrm{M}$, $x = 0.200$, the same clean line forecasts $0.2500 + 0.7500(0.200) = 0.4000$, or $40.0\%$.)
   - Breakdown row `O6` ($C_e = 0.120\ \mathrm{M}$, $x = 2.500$): ideal BVH predicts $2.1250$, whereas measured volume saturates at $1.5800$ ($-0.5450$ osmotic-lysis shortfall)—requiring quarantine prior to regression.

2. **Table 2 (`labs/cpa-toxicity-arrhenius-synthetic.csv`, $T_{\mathrm{ref}} = 277.15\ \mathrm{K}$):**
   - Clean rows: `A1` ($273.15\ \mathrm{K}, k = 0.001266, \ln k = -6.672162$), `A2` ($277.15\ \mathrm{K}, k = 0.002000, \ln k = -6.214608$), `A3` ($283.15\ \mathrm{K}, k = 0.003878, \ln k = -5.552516$), and `A5` ($295.15\ \mathrm{K}, k = 0.013446, \ln k = -4.309090$).
   - Computing Arrhenius slope between `A1` ($1000/T = 3.660992$) and `A5` ($1000/T = 3.388108$):
     $$
     \frac{\Delta\ln k}{\Delta(1/T)} = \frac{-4.309090 - (-6.672162)}{(3.388108 - 3.660992) \times 10^{-3}} = -8659.61\ \mathrm{K} \implies E_a = (8.31446)(8.65961) = 72.00\ \mathrm{kJ/mol}.
     $$
   - Blank row `A4` ($288.15\ \mathrm{K}$, $1/T = 3.470415 \times 10^{-3}\ \mathrm{K}^{-1}$): preserve blank cells; separately labeled Arrhenius forecast is:
     $$
     k_{\mathrm{pred}}(\mathrm{A4}) = 0.002000\,\exp\!\bigl(-8.65961(3.470415 - 3.608154)\bigr) = 0.002000\,\exp(1.19277) = 0.006592\ \mathrm{M^{-2}\cdot min^{-1}}.
     $$
   - Breakdown row `A6` ($310.15\ \mathrm{K}$): clean Arrhenius predicts $0.05557\ \mathrm{M^{-2}\cdot min^{-1}}$ ($\ln k = -2.890$), whereas measured hazard jumps to $0.1450\ \mathrm{M^{-2}\cdot min^{-1}}$ ($\ln k = -1.931$, over $2.6\times$ excess from thermal protein-denaturation synergy)—must be quarantined!

3. **Table 3 (`labs/cryogenic-dewar-boiloff-cooling-synthetic.csv`):**
   - Clean rows: `D1` ($0.00\ \mathrm{W}, 33.55\ \mathrm{mL/h}$), `D2` ($1.00\ \mathrm{W}, 55.92\ \mathrm{mL/h}$), `D3` ($2.00\ \mathrm{W}, 78.28\ \mathrm{mL/h}$), and `D5` ($4.00\ \mathrm{W}, 123.02\ \mathrm{mL/h}$).
   - Slope across clean rows is $(123.02 - 33.55)/4.00 = 22.367\ \mathrm{mL/(h\cdot W)}$, matching $\rho_{\mathrm{LN2}} h_{fg} = 160{,}954\ \mathrm{J/L}$, and intercept $b_0 = 33.55\ \mathrm{mL/h}$ recovers baseline parasitic leak $\dot{Q}_0 = 33.55 / 22.367 = 1.500\ \mathrm{W}$.
   - Blank row `D4` ($\dot{Q}_{\mathrm{add}} = 3.00\ \mathrm{W}$): keep measured cell blank; separately labeled forecast is:
     $$
     \dot{V}_{\mathrm{pred}}(\mathrm{D4}) = (1.500 + 3.00)(22.3667) = 100.65\ \mathrm{mL/h}.
     $$
   - Breakdown row `D6` ($\dot{Q}_{\mathrm{add}} = 8.00\ \mathrm{W}$): linear model predicts $212.48\ \mathrm{mL/h}$, whereas frost-bridge vacuum loss pushes measured boil-off to $295.00\ \mathrm{mL/h}$ ($+82.5\ \mathrm{mL/h}$ excess)—quarantine before fitting!

## Regimes and model breakdown

Even gated linear regressions deserve statistical scrutiny in every computational lab memo:
- **Heteroscedastic weighting in Arrhenius fitting:** Measuring $k(T)$ across a $10\times$ dynamic range makes constant relative error in $k$ map cleanly to constant additive error in $\ln k$, validating ordinary least squares in $(\ln k, 1/T)$—whereas constant additive noise in $k$ would overweight noisy low-temperature points unless weighted!
- **Thermocouple & neck-pressure drift in boil-off metrology:** Barometric pressure shifts change LN2 saturation enthalpy slightly; rigorous dewar tests normalize mass-flow readings to standard $101.325\ \mathrm{kPa}$.
- **Zero clinical QA equivalence:** These three CSV files are strictly `synthetic-original` computational teaching datasets from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero hospital tissue-bank QA sign-off or FDA/AATB certification.
