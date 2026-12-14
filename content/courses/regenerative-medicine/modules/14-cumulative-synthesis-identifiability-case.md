# Cumulative Synthesis: Construct-Failure Auditing & Model-Identifiability Case Analysis

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Multi-Scale Failure Coupling and Parameter Non-Identifiability

Across the first 13 weeks, we analyzed regenerative constructs through distinct physical lenses: fibrotic versus parenchymal competition, Gibson–Ashby and remodeling modulus trajectories, Krogh and planar hypoxia ceilings, VEGF reaction–diffusion lengths, M1/M2 immune encapsulation, bioreactor shear and viscoelasticity, dECM clearance, power-law printability, morphogen release, organ-module clearance/electromechanics, organoid necrotic rims, and endpoint verification. In real multi-scale modeling, however, failure mechanisms couple across scales—and more subtly, **distinct physical hypotheses can produce identical lumped measurements** (model non-identifiability).

## 2. Two Canonical Identifiability Degeneracies in Construct Data

1. **Hypoxia-vs-Demand Degeneracy in $L_{\text{max}}$:** Observing an anoxic core beyond $L_{\text{max}} = \sqrt{2 D_{O_2} (C_0 - C_{\text{crit}}) / Q}$ constrains only the ratio $D_{O_2} / Q$, not $D_{O_2}$ and $Q$ separately! A dense gel with impaired diffusivity ($D_{O_2}$ halved) yields the exact same $L_{\text{max}}$ as a permeable gel hosting hyper-metabolic cells ($Q$ doubled). Breaking the degeneracy requires an **orthogonal perturbation**: either measuring $D_{O_2}$ independently in acellular matched gel or perturbing surface oxygen $C_0$ and checking whether $L_{\text{max}}^2$ scales linearly with $(C_0 - C_{\text{crit}})$.
2. **Modulus-Trajectory Degeneracy in $E_{\text{net}}(t)$:** Measuring composite construct stiffness $E_{\text{net}}(t^*) = E_{\text{scaf}}(t^*) + E_{\text{neo}}(t^*)$ at a single time-point $t^*$ cannot separate slow scaffold hydrolysis from accelerated neotissue deposition! Breaking this degeneracy requires either longitudinal sampling across multiple $t$, acellular degradation controls ($E_{\text{neo}} = 0$), or biochemical matrix assays (hydroxyproline / sGAG mass) paired with mechanical testing.
3. **Barrier-Conductance Degeneracy:** An elevated $P_{\text{app}}$ or low $TEER$ cannot distinguish uniform junctional immaturity across $100\%$ of the sheet from a $0.5\%$ pinhole defect without size-selective tracer ratios (e.g., small vs. macromolecular dextrans) or spatially resolved impedance/dye mapping.

## 3. End-to-End Synthetic Construct Audit Case (`SynthOrgan-Z1`)

Consider a synthetic vascularized hepatic construct `SynthOrgan-Z1` evaluated after $t = 28.0\text{ d}$ of perfusion conditioning:
- **Geometry & Oxygen:** Parallel microchannels of radius $r_c = 30.0\ \mu\text{m}$ are spaced at Krogh radius $R_K = 120.0\ \mu\text{m}$ in tissue with $D_{O_2} = 1800\ \mu\text{m}^2/\text{s}$, inlet oxygen $C_0 = 0.200\text{ mol/m}^3$, and demand $Q = 0.020\text{ mol}/(\text{m}^3\cdot\text{s})$.
- **Mechanics:** Initial porous scaffold ($E_s = 1800\text{ kPa}$, open-cell porosity $\varepsilon = 0.80$, $C = 1.00$) degrades at $k_{\text{deg}} = 0.040\text{ d}^{-1}$, while neotissue ($E_{\text{neo,max}} = 55.0\text{ kPa}$) deposits at $k_{\text{neo}} = 0.050\text{ d}^{-1}$.
- **Perfusion & Function:** Each channel carries $Q_{\text{ch}} = 0.080\text{ mL/min}$ ($1.333\text{ mm}^3/\text{s}$) of fluid ($\mu = 0.85\text{ mPa}\cdot\text{s}$), and total module intrinsic clearance is $f_u CL_{\text{int}} = 16.0\text{ mL/min}$ across $N_{\text{ch}} = 100$ parallel channels ($Q_H = 8.00\text{ mL/min}$).

Let us audit every coupled subsystem quantitatively:
1. **Krogh oxygen drop:**
   $$\Delta C = \frac{0.020}{4 \times 1800} \left[2(120^2)\ln(4.00) - (120^2 - 30^2)\right] = 2.778 \times 10^{-6} \times [39925.3 - 13500] = 0.0734\text{ mol/m}^3.$$
   Thus $C(R_K) = 0.200 - 0.0734 = 0.1266\text{ mol/m}^3$, well above $C_{\text{crit}} = 0.020\text{ mol/m}^3$.
2. **Initial and day-28 modulus:**
   $$E_{\text{scaf},0} = 1800 \times (0.20)^2 = 72.0\text{ kPa}.$$
   At $t = 28.0\text{ d}$, $E_{\text{scaf}}(28) = 72.0 e^{-1.12} = 23.49\text{ kPa}$ and $E_{\text{neo}}(28) = 55.0 (1 - e^{-1.40}) = 41.44\text{ kPa}$, giving $E_{\text{net}}(28) = 64.93\text{ kPa}$.
3. **Channel wall shear:** With $r_c = 0.030\text{ mm}$ and $Q_{\text{ch}} = 1.333\text{ mm}^3/\text{s}$? Wait—at $0.030\text{ mm}$, $r_c^3 = 2.7 \times 10^{-5}\text{ mm}^3$, which would yield extreme shear! Let us check the exact flow per channel: $Q_H = 8.00\text{ mL/min} = 133.3\text{ mm}^3/\text{s}$; across $N_{\text{ch}} = 100$ channels, $Q_{\text{ch}} = 1.333\text{ mm}^3/\text{s}$ gives $\tau_w = \frac{4 \times 0.85 \times 1.333 \times 10^{-3}}{\pi (0.030)^3} = 53.45\text{ Pa}$—far above the $1.20\text{ Pa}$ endothelial detachment limit! Raising channel radius to $r_c = 0.150\text{ mm}$ ($150\ \mu\text{m}$) drops $\tau_w$ by $(0.150 / 0.030)^3 = 125\times$ to $0.4276\text{ Pa}$, restoring physiological shear while keeping $Q_H = 8.00\text{ mL/min}$!
4. **Hepatic clearance:** Under the well-stirred bound, $CL_{H,\text{WS}} = \frac{8.00 \times 16.0}{8.00 + 16.0} = 5.333\text{ mL/min}$ ($E_H = 0.6667$).

Look how that multi-scale audit caught a hidden design contradiction: a $30\ \mu\text{m}$ channel radius looked favorable for Krogh oxygen spacing, yet carrying $1/100$ of the hepatic perfusion flow created lethal $53.5\text{ Pa}$ wall shear! Only coupled multi-scale checking prevents local optimization from causing systemic construct failure.

## 4. Model Boundaries and Final Scope Reminder

Case analysis in **Case studio** (`regenerative-medicine:case`) asks you to diagnose identifiability degeneracies and design orthogonal non-clinical model checks. All equations and constructs remain synthetic educational models; human dosing, clinical trials, patient engraftment predictions, regulatory pathways, GMP release, and commercialization remain strictly outside this course.
