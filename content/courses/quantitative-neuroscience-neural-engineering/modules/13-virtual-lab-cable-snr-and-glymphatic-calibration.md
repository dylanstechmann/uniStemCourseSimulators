# Virtual Lab: Cable Attenuation, Spike-Sorting SNR & Glymphatic Clearance Calibration

## Learning aims

Textbook derivations assume every data point falls cleanly on one idealized curve with zero acquisition dropout and zero out-of-regime physical breakdown. Real neuroscience and neuroengineering logs—and rigorous computational benchmarks—inevitably contain **missing sweeps** alongside **physical regime-boundary violations**: active dendritic voltage-gated $\mathrm{Na}^+/\mathrm{Ca}^{2+}$ spikes boosting distal dendritic voltage far above passive cable decay, finite-soma geometry saturating near-field extracellular spike amplitude far below the diverging $1/r$ point-source formula, or slow perivascular fibrillar trapping holding late-time tracer concentration high above mono-exponential glymphatic washout! Passing raw un-gated CSV tables straight into an ordinary least-squares spreadsheet fit silently corrupts extracted electrotonic length constant $\lambda$, distorts extracellular source strength, and underestimates glymphatic clearance rate $k_{\mathrm{cl}}$!

This virtual laboratory builds disciplined calibration reconciliation across three `synthetic-original` CSV datasets stored in `labs/`:
1. `labs/cable-attenuation-synthetic.csv` — six-point synthetic dendritic patch-clamp steady depolarization sweep across axial distance $x$ ($0\text{–}1200\ \mu\mathrm{m}$);
2. `labs/spike-sorting-snr-synthetic.csv` — six-distance synthetic silicon-probe extracellular recording sweep measuring peak spike amplitude $V_{\mathrm{pk}}$ ($\mathrm{mV}$) and $\mathrm{SNR}$ across neuron-to-site separation $r$ ($5\text{–}60\ \mu\mathrm{m}$);
3. `labs/glymphatic-clearance-synthetic.csv` — six-timepoint synthetic slow-wave-sleep interstitial tracer washout sweep ($0\text{–}12\ \mathrm{h}$).

Each CSV intentionally includes **one blank missing observation** (`C4`, `S4`, `G4`) and **one physical out-of-regime breakdown row** (`C6`, `S6`, `G6`). Your task is to apply physical regime gating *before* linear parameter extraction, preserve blank cells strictly un-imputed while recording model predictions in a clearly separated column, and quantify breakdown residuals explicitly.

All three tables belong to an AI-assisted personal hobby and learning open-source STEM project; every row is tagged `data_status = synthetic-original`. This virtual lab is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, conferring zero clinical electrophysiology, diagnostic imaging, human-implant QA, or FDA/IRB sign-off.

## Virtual-lab data hygiene and synthetic provenance

Every row across all three CSV tables carries `data_status = synthetic-original`; zero clinical patient EEGs, human surgical recordings, animal vivarium archives, or vendor calibration sheets were imported. Two non-negotiable metrology hygiene rules govern every lab notebook and analysis script:

- **Rule 1 — Never silently impute, delete, or zero-fill missing measurements:** Blank cells in rows `C4` ($x = 600\ \mu\mathrm{m}$), `S4` ($r = 40.0\ \mu\mathrm{m}$), and `G4` ($t = 4.00\ \mathrm{h}$) represent realistic acquisition gaps (lost patch seal, transient headstage dropout, skipped optical scan). Never replace blanks with `0.0`, never overwrite the measured column silently with fitted numbers, and never strip those rows from the archive! Keep measured fields strictly blank and output every model prediction in a separate `model_predicted` column.
- **Rule 2 — Enforce physical validity gates before regression:** Linearized neuroscience transforms hold strictly inside their physical domain. Always inspect metadata and residual plots to quarantine active dendritic regenerative boost (`C6`), finite-soma near-field saturation (`S6`), and late-time trapped/bound slow-compartment retention (`G6`) *prior* to fitting $\lambda$, source scaling, or $k_{\mathrm{cl}}$.

## Derivation: linearized calibration transforms and physical regime gates

Each virtual-lab dataset maps cleanly onto an exact straight-line coordinate transform inside its linear physical domain:

### Lab 1 — Passive dendritic cable linearization (`labs/cable-attenuation-synthetic.csv`)

Inside the passive subthreshold membrane regime ($V(x) = V_0 \exp(-x / \lambda)$, Module 2), taking the natural logarithm linearizes voltage strictly against axial distance $x$ (in $\mu\mathrm{m}$):

$$
\ln V(x) = \ln V_0 - \frac{x}{\lambda} \implies \lambda = -\frac{\Delta x}{\Delta \ln V}.
$$

Once distal synaptic excitation or back-propagating current crosses local dendritic $\mathrm{Ca}^{2+}/\mathrm{Na}^+$ channel threshold (row `C6` at $x = 1200\ \mu\mathrm{m}$), regenerative inward current kicks measured voltage sharply **above** the passive exponential line ($\Delta\ln V > 0$), making naive unweighted regression overestimate $\lambda$ severely unless `C6` is quarantined!

### Lab 2 — Extracellular point-source $1/r$ & SNR linearization (`labs/spike-sorting-snr-synthetic.csv`)

In the far-field point-source regime ($r \gg a_{\mathrm{soma}}$, Module 10) with constant RMS background noise floor $V_{\mathrm{rms}} = 0.0120\ \mathrm{mV}$ ($12.0\ \mu\mathrm{V}$), peak spike amplitude and spike-sorting SNR are strictly proportional to reciprocal distance $u = 1000 / r$ (in $\mathrm{mm}^{-1}$, with $r$ in $\mu\mathrm{m}$):

$$
V_{\mathrm{pk}}(r) = \frac{K_s}{r}, \qquad \mathrm{SNR}(r) = \frac{V_{\mathrm{pk}}(r)}{V_{\mathrm{rms}}} = \frac{K_{\mathrm{SNR}}}{r}, \qquad K_{\mathrm{SNR}} = \frac{K_s}{V_{\mathrm{rms}}}.
$$

When an electrode approaches within $r = 5.0\ \mu\mathrm{m}$ of the cell membrane (row `S6`, smaller than soma radius $a_{\mathrm{soma}} \approx 10\ \mu\mathrm{m}$!), the distributed membrane current no longer behaves as a singular point sink—finite-soma geometry (and front-end clipping limits) caps measured amplitude sharply **below** the $1/r$ line!

### Lab 3 — Glymphatic mono-exponential washout linearization (`labs/glymphatic-clearance-synthetic.csv`)

During well-mixed first-order interstitial solute clearance ($C(t) = C_0 \exp(-k_{\mathrm{cl}} t)$, Module 11), taking the natural logarithm linearizes concentration strictly against elapsed sleep time $t$ (in $\mathrm{h}$):

$$
\ln C(t) = \ln C_0 - k_{\mathrm{cl}}\,t \implies k_{\mathrm{cl}} = -\frac{\Delta \ln C}{\Delta t}, \qquad t_{1/2} = \frac{\ln 2}{k_{\mathrm{cl}}}.
$$

At late washout times ($t = 12.0\ \mathrm{h}$, row `G6`), a small immobilized tracer fraction bound to perivascular basement membranes or trapped in nascent oligomers produces a slow-compartment plateau lying far **above** the single-exponential decay curve—forcing quarantine before extracting soluble $k_{\mathrm{cl}}$!

## Fully worked example

Reconcile all three synthetic CSV datasets row by row and verify every recovered physical constant, blank-row forecast, and breakdown residual:

1. **Table 1 (`labs/cable-attenuation-synthetic.csv`, $V_0 = 20.0\ \mathrm{mV}$):**
   - Clean rows: `C1` ($0\ \mu\mathrm{m}, 20.000\ \mathrm{mV}, \ln V = 2.995732$), `C2` ($200\ \mu\mathrm{m}, 13.406\ \mathrm{mV}, \ln V = 2.595732$), `C3` ($400\ \mu\mathrm{m}, 8.987\ \mathrm{mV}, \ln V = 2.195732$), and `C5` ($1000\ \mu\mathrm{m}, 2.707\ \mathrm{mV}, \ln V = 0.995732$).
   - Slope across clean rows `C1` to `C5` is $(0.995732 - 2.995732) / 1000.0 = -0.002000\ \mu\mathrm{m}^{-1}$, recovering exact electrotonic length constant $\lambda = 500.0\ \mu\mathrm{m}$!
   - Blank row `C4` ($x = 600.0\ \mu\mathrm{m}$): keep measured cell blank; separately labeled passive forecast is:
     $$
     V_{\mathrm{pred}}(\mathrm{C4}) = (20.00\ \mathrm{mV})\exp\!\left(-\frac{600.0}{500.0}\right) = (20.00)(0.301194) = 6.024\ \mathrm{mV}.
     $$
     (Evaluating the same clean model further distally at $x = 800.0\ \mu\mathrm{m}$ predicts $20.00\,e^{-1.60} = 4.038\ \mathrm{mV}$.)
   - Breakdown row `C6` ($x = 1200.0\ \mu\mathrm{m}$): passive cable theory predicts $20.00\,e^{-2.40} = 1.814\ \mathrm{mV}$, whereas active dendritic $\mathrm{Ca}^{2+}/\mathrm{Na}^+$ regenerative spike boost elevates measured voltage to $6.400\ \mathrm{mV}$ ($3.53\times$ passive ideal)—quarantine before fitting $\lambda$!

2. **Table 2 (`labs/spike-sorting-snr-synthetic.csv`, $V_{\mathrm{rms}} = 0.0120\ \mathrm{mV}$):**
   - Clean rows: `S1` ($15.0\ \mu\mathrm{m}, 0.2400\ \mathrm{mV}, \mathrm{SNR} = 20.00$), `S2` ($25.0\ \mu\mathrm{m}, 0.1440\ \mathrm{mV}, \mathrm{SNR} = 12.00$), `S3` ($30.0\ \mu\mathrm{m}, 0.1200\ \mathrm{mV}, \mathrm{SNR} = 10.00$), and `S5` ($60.0\ \mu\mathrm{m}, 0.0600\ \mathrm{mV}, \mathrm{SNR} = 5.00$).
   - Every clean row satisfies exact constant products $r \cdot V_{\mathrm{pk}} = 3.600\ \mathrm{mV}\cdot\mu\mathrm{m}$ and $r \cdot \mathrm{SNR} = 300.0\ \mu\mathrm{m}$!
   - Blank row `S4` ($r = 40.0\ \mu\mathrm{m}$, $1000/r = 25.00\ \mathrm{mm}^{-1}$): preserve blank cells; separately labeled point-source forecast is:
     $$
     V_{\mathrm{pk,pred}}(\mathrm{S4}) = \frac{3.600}{40.0} = 0.0900\ \mathrm{mV}, \qquad \mathrm{SNR}_{\mathrm{pred}}(\mathrm{S4}) = \frac{300.0}{40.0} = 7.500.
     $$
   - Breakdown row `S6` ($r = 5.0\ \mu\mathrm{m}$): singular $1/r$ extrapolation predicts $0.7200\ \mathrm{mV}$ ($\mathrm{SNR} = 60.00$), whereas finite-soma near-field saturation caps measured amplitude at $0.2400\ \mathrm{mV}$ ($\mathrm{SNR} = 20.00$, a $-66.7\%$ shortfall)—quarantine prior to $1/r$ slope fitting!

3. **Table 3 (`labs/glymphatic-clearance-synthetic.csv`, $C_0 = 100.0\ \mathrm{nM}$):**
   - Clean rows: `G1` ($0.00\ \mathrm{h}, 100.00\ \mathrm{nM}, \ln C = 4.605170$), `G2` ($1.00\ \mathrm{h}, 77.88\ \mathrm{nM}, \ln C = 4.355170$), `G3` ($2.00\ \mathrm{h}, 60.65\ \mathrm{nM}, \ln C = 4.105170$), and `G5` ($6.00\ \mathrm{h}, 22.31\ \mathrm{nM}, \ln C = 3.105170$).
   - Slope across clean rows `G1` to `G5` is $(3.105170 - 4.605170) / 6.00 = -0.2500\ \mathrm{h}^{-1}$, recovering $k_{\mathrm{cl}} = 0.2500\ \mathrm{h}^{-1}$ and washout half-life $t_{1/2} = \ln 2 / 0.2500 = 2.773\ \mathrm{h}$!
   - Blank row `G4` ($t = 4.00\ \mathrm{h}$): keep measured cells blank; separately labeled mono-exponential forecast is:
     $$
     C_{\mathrm{pred}}(\mathrm{G4}) = (100.0\ \mathrm{nM})\exp\bigl(-(0.2500)(4.00)\bigr) = 100.0\,e^{-1} = 36.79\ \mathrm{nM}.
     $$
   - Breakdown row `G6` ($t = 12.00\ \mathrm{h}$): mono-exponential washout predicts $100.0\,e^{-3} = 4.979\ \mathrm{nM}$, whereas late-time trapped perivascular/fibrillar binding holds measured concentration at $22.00\ \mathrm{nM}$ ($4.42\times$ excess)—quarantine before fitting $k_{\mathrm{cl}}$!

## Regimes and model breakdown

Sound virtual-lab metrology requires looking past straight-line fits to residual structure and uncertainty propagation:

- **Log-transform error weighting:** Taking $\ln V$ or $\ln C$ converts constant *multiplicative* relative noise into uniform additive noise (validating ordinary least squares), whereas constant *additive* instrument noise (such as fixed $0.5\ \mathrm{mV}$ baseline drift at small $V$) inflates log-residuals at distal/late points and requires nonlinear weighted least squares on the raw linear scale!
- **Distinguishing genuine physical breakdown from single-point outliers:** In all three CSVs, rows `C6`, `S6`, and `G6` sit systematically at the extreme physical boundary of the independent variable (far distal dendrite, ultra-close near-field $r < a_{\mathrm{soma}}$, late washout tail)—the unmistakable signature of a regime transition rather than random electronic glitches.
- **Zero clinical QA or patient validity:** All three CSV tables are strictly `synthetic-original` computational teaching datasets from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical electrophysiology, medical-imaging, or FDA/IRB compliance claims.
