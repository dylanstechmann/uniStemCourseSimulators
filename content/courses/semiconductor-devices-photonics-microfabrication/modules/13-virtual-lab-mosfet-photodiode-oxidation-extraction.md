# Virtual Lab: Synthetic MOSFET, Photodiode & Deal-Grove Oxidation Parameter Extraction

## Learning aims

Textbook equations feel deceptively clean until you confront real—or realistically structured—metrology tables containing missing measurement sweeps, nonlinear regime boundaries, and high-bias or high-temperature breakdowns. Blindly pushing all six rows of a semiconductor wafer-probe table through an unweighted spreadsheet trendline produces quietly biased threshold voltages, false quantum efficiencies, and corrupted oxidation constants that propagate errors through every downstream circuit and process decision. This virtual laboratory trains disciplined semiconductor metrology across three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/mosfet-transfer-output-synthetic.csv` — NMOS saturation transfer sweep $I_D(V_{GS})$ for square-law $(k_n, V_{th})$ extraction and high-overdrive roll-off detection;
2. `labs/photodiode-qe-dark-current-synthetic.csv` — silicon PIN photodiode spectral responsivity and dark-current table for constant-$\mathrm{EQE}$ fitting and bandgap-cutoff / thermal-drift detection;
3. `labs/deal-grove-oxidation-synthetic.csv` — $1000\ ^\circ\mathrm{C}$ silicon oxidation thickness series for Deal-Grove $(A, B)$ linearization and $< 25\ \mathrm{nm}$ ultra-thin rapid-growth gating.

Every table intentionally embeds **one missing/blank observation** (`M4`, `D4`, `X4`) and **one out-of-regime physical breakdown point** (`M6`, `D6`, `X6`). Your task is to apply physical regime gates *before* fitting, preserve blank cells strictly un-imputed while labeling model predictions separately, and quantify residuals honestly.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV tables carries `data_status = synthetic-original`. No commercial wafer-probe traces, foundry PDK runs, or third-party experimental datasets were imported. Two invariant laboratory data-integrity rules govern every calculation in this module:

- **Rule 1 — Never silently impute blank cells:** Missing instrument sweeps (`M4` at $V_{GS} = 2.20\ \mathrm{V}$, `D4` at $\lambda = 750\ \mathrm{nm}$, and `X4` at $t = 5.00\ \mathrm{h}$) represent genuine unmeasured gaps (such as a parameter-analyzer compliance dropout, monochromator shutter skip, or ellipsometer autofocus miss). Never fill blanks with zeros, never overwrite the measured column with fitted numbers, and never drop the row silently. Keep the measured column blank and place any computed model forecast in a clearly separated `model_predicted` column!
- **Rule 2 — Gate physical regimes before regression:** Linearizing a model works only inside the physical domain where its governing assumptions hold. Inspect residual curvature and operating metadata ($V_{GS}$, $\lambda$, $T$, $x_o$) to quarantine high-field MOSFET roll-off (`M6`), sub-bandgap / heated photodiode operation (`D6`), and ultra-thin rapid initial oxidation (`X6`) before extracting baseline parameters.

## Derivation: linearized parameter-extraction transformations and regime diagnostics

Each of the three virtual-lab models converts cleanly into an exact linear form inside its valid physical window:

### Lab 1 — MOSFET square-law transfer extraction (`labs/mosfet-transfer-output-synthetic.csv`)

In ideal long-channel saturation ($V_{DS} \ge V_{GS} - V_{th}$ with negligible $\lambda_c$, $R_s$, and velocity saturation), taking the square root of $I_D = \frac{1}{2} k_n (V_{GS} - V_{th})^2$ produces a straight line in $(V_{GS}, \sqrt{I_D})$ coordinates:

$$
y \equiv \sqrt{I_D} = m_{\mathrm{mos}}\,V_{GS} + b_{\mathrm{mos}}, \qquad m_{\mathrm{mos}} = \sqrt{\frac{k_n}{2}}, \qquad b_{\mathrm{mos}} = -\sqrt{\frac{k_n}{2}}\,V_{th}.
$$

Fitting slope $m_{\mathrm{mos}}$ and intercept $b_{\mathrm{mos}}$ across clean saturation rows recovers:

$$
k_n = 2\,m_{\mathrm{mos}}^2, \qquad V_{th} = -\frac{b_{\mathrm{mos}}}{m_{\mathrm{mos}}}.
$$

At high gate overdrive, vertical-field interface-roughness scattering, lateral velocity saturation, and parasitic source/drain resistance $R_s$ bend $\sqrt{I_D}$ **downward** below the extrapolated straight line, flagging a negative residual $\Delta I_D = I_{D,\mathrm{meas}} - I_{D,\mathrm{sq}} < 0$ that must be excluded from long-channel fitting.

### Lab 2 — Photodiode spectral responsivity and dark-current audit (`labs/photodiode-qe-dark-current-synthetic.csv`)

Inside silicon's visible-to-near-IR absorption band ($\lambda \ll \lambda_g = 1107\ \mathrm{nm}$) at constant temperature ($T = 300\ \mathrm{K}$), constant external quantum efficiency predicts a zero-intercept proportional line between responsivity $\mathcal{R}$ (in $\mathrm{A/W}$) and wavelength $\lambda_{\mathrm{nm}}$:

$$
\mathcal{R}(\lambda) = \left(\frac{\mathrm{EQE}}{1239.842}\right)\lambda_{\mathrm{nm}}, \qquad \mathrm{EQE} = \frac{1239.842\,\mathcal{R}(\lambda)}{\lambda_{\mathrm{nm}}}, \qquad I_{\mathrm{ph}} = \mathcal{R}(\lambda)\,P_{\mathrm{opt}}.
$$

Two physical breakdown signatures appear sharply in optical metrology: (1) once $\lambda > 1107\ \mathrm{nm}$ ($E_{\mathrm{ph}} < 1.12\ \mathrm{eV}$), silicon turns nearly transparent and apparent $\mathrm{EQE}$ collapses toward zero; (2) elevating sensor temperature by $\Delta T$ multiplies dark current exponentially by $2^{\Delta T / 10\ \mathrm{K}}$.

### Lab 3 — Deal-Grove oxidation linearization (`labs/deal-grove-oxidation-synthetic.csv`)

On bare silicon ($\tau = 0$) above the $\sim 25\ \mathrm{nm}$ ultra-thin anomaly, dividing Deal-Grove $x_o^2 + A x_o = B t$ by $x_o$ converts quadratic oxidation kinetics into a linear plot of $x_o$ versus $u \equiv t / x_o$:

$$
x_o = B\left(\frac{t}{x_o}\right) - A.
$$

Linear regression across valid intermediate-to-thick rows yields parabolic rate constant $B$ directly as the slope and $-A$ as the vertical intercept (from which linear rate constant $B / A$ follows immediately). In the ultra-thin $< 25\ \mathrm{nm}$ rapid initial growth regime, measured thickness sits noticeably **above** the Deal-Grove prediction, creating a positive residual that would distort both slope $B$ and intercept $-A$ if pooled uncritically.

## Fully worked example

Reconcile all three synthetic CSV tables row by row and verify every parameter, blank forecast, and breakdown residual:

1. **Table 1 (`labs/mosfet-transfer-output-synthetic.csv`, $V_{DS} = 4.00\ \mathrm{V}$, $T = 300\ \mathrm{K}$):**
   - Clean rows: `M1` ($1.00\ \mathrm{V}, 0.160\ \mathrm{mA}, \sqrt{I_D} = 0.400$), `M2` ($1.40\ \mathrm{V}, 0.640\ \mathrm{mA}, 0.800$), `M3` ($1.80\ \mathrm{V}, 1.440\ \mathrm{mA}, 1.200$), and `M5` ($2.60\ \mathrm{V}, 4.000\ \mathrm{mA}, 2.000$).
   - Every clean pair gives identical slope $m_{\mathrm{mos}} = (2.000 - 0.400) / (2.60 - 1.00) = 1.000\ \mathrm{mA}^{1/2}/\mathrm{V}$ and intercept $b_{\mathrm{mos}} = 0.400 - 1.000(1.00) = -0.600\ \mathrm{mA}^{1/2}$, recovering exact long-channel parameters:
     $$
     k_n = 2(1.000)^2 = 2.00\ \mathrm{mA/V^2}, \qquad V_{th} = -\frac{-0.600}{1.000} = 0.600\ \mathrm{V}.
     $$
   - Blank row `M4` ($V_{GS} = 2.20\ \mathrm{V}$): measured cell remains blank; separately labeled model prediction is:
     $$
     I_{D,\mathrm{pred}}(2.20\ \mathrm{V}) = \frac{1}{2}(2.00)(2.20 - 0.60)^2 = 2.560\ \mathrm{mA}.
     $$
     (At $V_{GS} = 2.00\ \mathrm{V}$, the model similarly forecasts $1.960\ \mathrm{mA}$.)
   - Breakdown row `M6` ($V_{GS} = 3.40\ \mathrm{V}$): long-channel square-law forecasts $0.5(2.00)(2.80)^2 = 7.840\ \mathrm{mA}$, whereas measured current is only $5.450\ \mathrm{mA}$—a $-2.390\ \mathrm{mA}$ ($-30.5\%$) roll-off driven by velocity saturation, vertical-field mobility loss, and source/drain resistance despite $V_{DS} = 4.00\ \mathrm{V} > V_{\mathrm{ov}} = 2.80\ \mathrm{V}$ staying in saturation.

2. **Table 2 (`labs/photodiode-qe-dark-current-synthetic.csv`, $P_{\mathrm{opt}} = 100.0\ \mu\mathrm{W}$):**
   - Clean $300\ \mathrm{K}$ visible/NIR rows `D1` ($450\ \mathrm{nm}, 0.2904\ \mathrm{A/W}$), `D2` ($550\ \mathrm{nm}, 0.3549\ \mathrm{A/W}$), `D3` ($650\ \mathrm{nm}, 0.4194\ \mathrm{A/W}$), and `D5` ($850\ \mathrm{nm}, 0.5485\ \mathrm{A/W}$) all recover $\mathrm{EQE} = 1239.842\,\mathcal{R} / \lambda_{\mathrm{nm}} = 0.8000$ ($80.0\%$) with steady dark current $I_{\mathrm{dark}} = 2.00\ \mathrm{nA}$.
   - Blank row `D4` ($\lambda = 750\ \mathrm{nm}$): measured cell stays blank; separately labeled constant-EQE model forecast is:
     $$
     \mathcal{R}_{\mathrm{pred}}(750\ \mathrm{nm}) = 0.800 \times \frac{750}{1239.842} = 0.4839\ \mathrm{A/W}, \qquad I_{\mathrm{ph,pred}} = 48.39\ \mu\mathrm{A}.
     $$
   - Breakdown row `D6` ($\lambda = 1150\ \mathrm{nm}$, $T = 330\ \mathrm{K}$): photon energy is $1239.842 / 1150 = 1.078\ \mathrm{eV} < E_g(\mathrm{Si}) = 1.12\ \mathrm{eV}$, collapsing responsivity to $0.0150\ \mathrm{A/W}$ (apparent $\mathrm{EQE} = 1.62\%$, versus $0.742\ \mathrm{A/W}$ naive linear extrapolation!). Simultaneously, $+30\ \mathrm{K}$ heating multiplies dark current $2^{30/10} = 8\times$ from $2.00\ \mathrm{nA}$ to $16.00\ \mathrm{nA}$.

3. **Table 3 (`labs/deal-grove-oxidation-synthetic.csv`, $1000\ ^\circ\mathrm{C}$ wet $\mathrm{H_2O}$):**
   - Clean rows: `X1` ($t = 0.500\ \mathrm{h}, x_o = 0.3000\ \mu\mathrm{m}, t/x_o = 1.6667$), `X2` ($1.500\ \mathrm{h}, 0.6000\ \mu\mathrm{m}, 2.5000$), `X3` ($3.000\ \mathrm{h}, 0.9000\ \mu\mathrm{m}, 3.3333$), and `X5` ($7.500\ \mathrm{h}, 1.5000\ \mu\mathrm{m}, 5.0000$).
   - Computing slope and intercept of $x_o$ versus $t / x_o$ across `X1`–`X5` gives exact constants:
     $$
     B = \frac{1.5000 - 0.3000}{5.0000 - 1.6667} = \frac{1.2000}{3.3333} = 0.360\ \mu\mathrm{m}^2/\mathrm{h}, \qquad A = B(1.6667) - 0.3000 = 0.300\ \mu\mathrm{m}.
     $$
   - Blank row `X4` ($t = 5.000\ \mathrm{h}$): measured cell remains blank; separately labeled Deal-Grove forecast is:
     $$
     x_{o,\mathrm{pred}}(5.00\ \mathrm{h}) = 0.150\left(\sqrt{1 + 16.0(5.00)} - 1\right) = 0.150\,(9 - 1) = 1.200\ \mu\mathrm{m}.
     $$
   - Breakdown row `X6` ($t = 0.020\ \mathrm{h}$, dry rapid thin regime): standard Deal-Grove predicts $0.02234\ \mu\mathrm{m}$ ($22.3\ \mathrm{nm}$), whereas measured thickness is $0.0420\ \mu\mathrm{m}$ ($42.0\ \mathrm{nm}$, $+19.7\ \mathrm{nm}$ excess from anomalous rapid thin-oxide growth).

## Regimes and model breakdown

Even clean regressions leave critical diagnostic caveats that every engineer must document:
- **Errors-in-variables in Deal-Grove linearization:** Because $x_o$ appears on both the vertical axis ($x_o$) and the denominator of the horizontal axis ($t / x_o$), measurement noise in $x_o$ introduces correlated errors into ordinary least squares; for noisy laboratory datasets, nonlinear least squares on $x_o(t)$ directly is statistically preferable after obtaining initial guesses from $x_o$ vs. $t / x_o$.
- **Unidentifiable single-bias states:** Extracting $(k_n, V_{th})$ from `M1`–`M5` assumes $R_s \approx 0$; separating modest source resistance from reduced mobility requires high-overdrive curvature or multi-length TLM structures (Module 17).
- **Zero physical lab equivalence:** These virtual-lab CSVs are strictly `synthetic-original` teaching tables from an AI-assisted personal hobby and learning project; they are unreviewed, formative-only, and strictly non-operational, providing zero probe-station electrical safety certification, cleanroom ellipsometer/furnace authorization, or foundry PDK sign-off.
