# Synthetic Virtual Lab: CT Hounsfield/FBP, MRI SPGR/$T_1$ & Ultrasound Impedance Phantom Calibration

## Learning aims

Analytical equations behave effortlessly on a clean chalkboard, yet real—and realistically constructed—imaging phantom calibration logs inevitably contain missing acquisition sweeps, polychromatic hardening depression on dense inserts, incomplete RF spoiling at large flip angles, and electronic noise-floor clipping at high acoustic frequencies. Pushing every row of a raw phantom CSV blindly into an unweighted linear spreadsheet regression silently corrupts CT Hounsfield calibration slopes, biases MRI $T_1$ extraction, and underestimates ultrasound attenuation $\alpha_0$! This virtual laboratory develops disciplined quantitative metrology across three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/ct-hounsfield-phantom-synthetic.csv` — six-insert CT linear attenuation and Hounsfield Unit calibration table at $70\ \mathrm{keV}$ effective energy;
2. `labs/mri-spgr-t1-phantom-synthetic.csv` — variable-flip-angle (VFA) spoiled gradient-echo (SPGR) $T_1$ and $S_0$ calibration sweep on a $\mathrm{CuSO_4}$-doped water vial ($\mathrm{TR} = 50.0\ \mathrm{ms}$);
3. `labs/ultrasound-impedance-attenuation-synthetic.csv` — multi-frequency two-way pulse-echo acoustic attenuation sweep across a $5.0\ \mathrm{cm}$ graphite-agar phantom ($2d = 10.0\ \mathrm{cm}$).

Each CSV intentionally embeds **one blank missing observation** (`C4`, `R4`, `U4`) and **one physical out-of-regime breakdown point** (`C6`, `R6`, `U6`). Your objective is to apply physical regime gating *before* linear regression, preserve blank cells strictly un-imputed while labeling model forecasts separately, and report exact residuals transparently.

All three phantom tables belong to an AI-assisted personal hobby and learning open-source STEM project; every row is tagged `data_status = synthetic-original`. The virtual lab is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, carrying zero clinical QA acceptance sign-off, zero human imaging procedures, zero patient radiological exposure guidance, and zero FDA 510(k) device claims.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV files carries `data_status = synthetic-original`; zero clinical scanner logs, hospital QA sheets, or vendor calibration tables were imported. Two non-negotiable metrology integrity rules govern every reconciliation step in this virtual lab:

- **Rule 1 — Never silently impute or zero-fill blank observations:** Missing measurements (`C4` Delrin CT rod, `R4` $45^\circ$ MRI flip-angle capture, and `U4` $6.5\ \mathrm{MHz}$ ultrasound transducer capture) represent genuine acquisition gaps (such as a missed detector trigger, interrupted RF pulse capture, or probe swap dropout). Never overwrite blank cells with zeros, never backfill fitted numbers into the measured column, and never drop the row silently. Preserve blank cells intact and write every model forecast into a clearly separated `model_predicted` column!
- **Rule 2 — Gate physical regimes before regression:** Linearizing an imaging calibration law works strictly inside its physical domain of validity. Inspect residuals and physical metadata (insert $Z$, flip angle $\alpha$, carrier frequency $f$) to quarantine polychromatic beam hardening (`C6`), imperfect RF phase spoiling (`R6`), and receiver noise-floor clipping (`U6`) *before* estimating linear calibration parameters.

## Derivation: linearized calibration transforms and regime-gating diagnostics

Each of the three virtual-lab phantom models maps onto an exact linear diagnostic relation inside its valid physical window:

### Lab 1 — CT Hounsfield calibration (`labs/ct-hounsfield-phantom-synthetic.csv`)

Inside the low-to-moderate atomic number ($Z$) monochromatic-equivalent phantom regime (air, polyethylene, distilled water, Delrin, PMMA acrylic), Beer–Lambert transmission across fixed thickness $L = 10.0\ \mathrm{cm}$ and Hounsfield Units obey exact linear calibration anchored at distilled water $\mu_w$:

$$
T = \frac{I}{I_0} = \exp(-\mu\,L), \qquad \mathrm{HU}(\mu) = \left(\frac{1000}{\mu_w}\right)\mu - 1000.
$$

Plotting measured $\mathrm{HU}$ against true narrow-beam $\mu$ across clean low-$Z$ inserts yields intercept $-1000\ \mathrm{HU}$ (air at $\mu = 0$) and slope $1000 / \mu_w$, recovering $\mu_w$ directly. For high-$Z$ dense aluminum (`C6`), however, strong low-energy photoelectric absorption hardens the polychromatic spectrum and unrejected scatter raises apparent transmission above $e^{-\mu L}$, pushing measured HU sharply **below** the linear monochromatic line ($\Delta\mathrm{HU} < 0$).

### Lab 2 — Variable-flip-angle MRI SPGR $T_1$ linearization (`labs/mri-spgr-t1-phantom-synthetic.csv`)

Recall from Module 5 that an ideally spoiled gradient-echo acquisition ($\mathrm{TE} \ll T_2^*$) obeys $S(\alpha) = S_0 (1 - E_1)\sin\alpha / (1 - E_1\cos\alpha)$ with $E_1 = \exp(-\mathrm{TR} / T_1)$. Multiply both sides by $(1 - E_1\cos\alpha)$ and divide through by $\sin\alpha$ (for $0 < \alpha < 180^\circ$):

$$
\frac{S(\alpha)}{\sin\alpha} = E_1\left(\frac{S(\alpha)}{\tan\alpha}\right) + S_0(1 - E_1).
$$

Defining linearized coordinates $y \equiv S(\alpha) / \sin\alpha$ and $x \equiv S(\alpha) / \tan\alpha$ turns the nonlinear SPGR curve into an exact straight line $y = m_{\mathrm{VFA}}\,x + b_{\mathrm{VFA}}$! Extracting slope $m_{\mathrm{VFA}}$ and intercept $b_{\mathrm{VFA}}$ across clean flip angles immediately recovers both relaxation time $T_1$ and equilibrium signal scale $S_0$:

$$
E_1 = m_{\mathrm{VFA}}, \qquad T_1 = -\frac{\mathrm{TR}}{\ln(E_1)}, \qquad S_0 = \frac{b_{\mathrm{VFA}}}{1 - E_1}.
$$

At very large flip angles ($\alpha = 80^\circ$, row `R6`), imperfect RF phase cycling leaves residual transverse coherence that refocused into stimulated echoes on subsequent repetitions, lifting measured signal **above** the ideal SPGR curve ($\Delta S > 0$) and distorting both $T_1$ and $S_0$ if included in the regression!

### Lab 3 — Ultrasound two-way attenuation slope extraction (`labs/ultrasound-impedance-attenuation-synthetic.csv`)

For a planar reflector seated at fixed depth $d = 5.00\ \mathrm{cm}$ (round-trip path $2d = 10.0\ \mathrm{cm}$) inside a uniform graphite-agar phantom, two-way attenuation loss in decibels is strictly proportional to transducer center frequency $f$ (in $\mathrm{MHz}$):

$$
\mathrm{Loss}_{\mathrm{2w}}(f) = \bigl(\alpha_0 \cdot 2d\bigr)\,f, \qquad \alpha_0 = \frac{\text{slope}}{2d}.
$$

Once high-frequency attenuation pushes the returning echo amplitude below the receiver's electronic noise floor (here $54.0\ \mathrm{dB}$ dynamic range in row `U6`), measured loss **flattens** horizontally below the true linear trend—pulling any un-gated regression slope $\alpha_0$ falsely downward!

## Fully worked example

Reconcile all three synthetic CSV files row by row and verify every recovered parameter, blank-row forecast, and breakdown residual:

1. **Table 1 (`labs/ct-hounsfield-phantom-synthetic.csv`, $L = 10.0\ \mathrm{cm}$, $70\ \mathrm{keV}$ effective):**
   - Clean rows: `C1` (Air: $\mu = 0.0000, \mathrm{HU} = -1000.0$), `C2` (Polyethylene: $\mu = 0.1755, T = 0.17291, \mathrm{HU} = -100.0$), `C3` (Water: $\mu = 0.1950, T = 0.14227, \mathrm{HU} = 0.0$), and `C5` (PMMA acrylic: $\mu = 0.2184, T = 0.11259, \mathrm{HU} = +120.0$).
   - Slope across clean rows is $(120.0 - (-1000.0)) / (0.2184 - 0.0000) = 5128.21\ \mathrm{HU\cdot cm}$, recovering exact water anchor $\mu_w = 1000 / 5128.21 = 0.1950\ \mathrm{cm}^{-1}$.
   - Blank row `C4` (Delrin acetal, $\mu = 0.2574\ \mathrm{cm}^{-1}$): preserve measured cells blank; separately labeled model predictions are:
     $$
     \mathrm{HU}_{\mathrm{pred}}(\mathrm{C4}) = 1000\,\frac{0.2574 - 0.1950}{0.1950} = +320.0\ \mathrm{HU}, \qquad T_{\mathrm{pred}} = e^{-2.574} = 0.07623.
     $$
     (For a synthetic glass-acrylic composite rod with $\mu = 0.2925\ \mathrm{cm}^{-1}$, the same calibration forecasts $+500.0\ \mathrm{HU}$.)
   - Breakdown row `C6` (Aluminum rod, $\mu_{\mathrm{true}} = 0.6240\ \mathrm{cm}^{-1}$): monochromatic ideal predicts $+2200.0\ \mathrm{HU}$ ($T = 0.00195$), yet measured reading is only $+1780.0\ \mathrm{HU}$ ($T = 0.00442$)—a $-420.0\ \mathrm{HU}$ polychromatic beam-hardening plus scatter depression requiring exclusion from linear calibration.

2. **Table 2 (`labs/mri-spgr-t1-phantom-synthetic.csv`, $\mathrm{TR} = 50.0\ \mathrm{ms}$):**
   - Clean rows: `R1` ($10^\circ: S = 16.2498, x = 92.1571, y = 93.5788$), `R2` ($20^\circ: S = 26.8802, x = 73.8527, y = 78.5924$), `R3` ($35^\circ: S = 31.5702, x = 45.0869, y = 55.0410$), and `R5` ($60^\circ: S = 26.5788, x = 15.3453, y = 30.6906$).
   - Computing slope and intercept across `R1` and `R5` (and verified identically across `R2`, `R3`) recovers exact $T_1$ and $S_0$:
     $$
     E_1 = \frac{93.5788 - 30.6906}{92.1571 - 15.3453} = \frac{62.8882}{76.8118} = 0.818731, \qquad T_1 = -\frac{50.0}{\ln(0.818731)} = 250.0\ \mathrm{ms},
     $$
     $$
     b_{\mathrm{VFA}} = 30.6906 - (0.818731)(15.3453) = 18.1269 \implies S_0 = \frac{18.1269}{1 - 0.818731} = 100.0\ \text{a.u.}
     $$
   - Blank row `R4` ($\alpha = 45.0^\circ$, $\sin 45^\circ = \cos 45^\circ = 0.707107$): measured cells stay blank; separately labeled SPGR model forecast is:
     $$
     S_{\mathrm{pred}}(45.0^\circ) = 100.0\,\frac{(1 - 0.818731)(0.707107)}{1 - (0.818731)(0.707107)} = \frac{12.8177}{0.42107} = 30.44\ \text{a.u.}
     $$
   - Breakdown row `R6` ($\alpha = 80.0^\circ$): ideal SPGR predicts $20.81\ \text{a.u.}$, whereas measured signal reads $26.50\ \text{a.u.}$—a $+5.69\ \text{a.u.}$ stimulated-echo excess from incomplete RF phase spoiling that must be quarantined before regression.

3. **Table 3 (`labs/ultrasound-impedance-attenuation-synthetic.csv`, $d = 5.00\ \mathrm{cm}$, $2d = 10.0\ \mathrm{cm}$):**
   - Clean rows: `U1` ($2.0\ \mathrm{MHz}, 10.00\ \mathrm{dB}$), `U2` ($3.5\ \mathrm{MHz}, 17.50\ \mathrm{dB}$), `U3` ($5.0\ \mathrm{MHz}, 25.00\ \mathrm{dB}$), and `U5` ($8.0\ \mathrm{MHz}, 40.00\ \mathrm{dB}$).
   - Exact zero-intercept slope equals $5.00\ \mathrm{dB/MHz}$, giving attenuation coefficient:
     $$
     \alpha_0 = \frac{5.00\ \mathrm{dB/MHz}}{10.0\ \mathrm{cm}} = 0.500\ \mathrm{dB/(cm\cdot MHz)}.
     $$
   - Blank row `U4` ($f = 6.50\ \mathrm{MHz}$): measured cell remains blank; separately labeled model prediction is $\mathrm{Loss}_{\mathrm{pred}} = (0.500)(6.50)(10.0) = 32.50\ \mathrm{dB}$.
   - Breakdown row `U6` ($f = 14.0\ \mathrm{MHz}$): linear extrapolation predicts $70.0\ \mathrm{dB}$, whereas measured loss saturates at the receiver's $54.0\ \mathrm{dB}$ electronic noise floor ($-16.0\ \mathrm{dB}$ underestimate).

## Regimes and model breakdown

Even gated linear regressions carry statistical nuances worth flagging in every lab report:
- **Errors-in-variables in linearized VFA $T_1$ fitting:** Because noisy measured signal $S(\alpha)$ enters *both* $y = S/\sin\alpha$ and $x = S/\tan\alpha$, noise is correlated across axes in ordinary least squares; weighted or nonlinear least squares directly on $S(\alpha)$ reduces estimator bias once initial values come from the linear fit.
- **Diffraction correction in ultrasound attenuation:** Near-field and focused beam spreading alter echo amplitude versus depth even in zero-attenuation water unless referenced against a matched calibration reflector at identical depth $d$.
- **Zero clinical acceptance equivalence:** These three CSV tables are strictly `synthetic-original` teaching files from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero hospital QA sign-off, human imaging authorization, or FDA 510(k) device claims.
