# Quantitative IVIVE & Synthetic ADME/Tox Margin Triage

## Learning aims

Waiting to measure whole-organism clearance empirically for every synthetic chemical analogue is slow and wasteful. **Quantitative In Vitro–In Vivo Extrapolation (IVIVE)** bridges early benchtop enzyme-depletion assays directly to whole-organ hepatic clearance (Module 7) by scaling unbound intrinsic clearance measured in liver microsomes or suspended hepatocytes up through physiological protein-density and organ-mass constants. Simultaneously, coupling predicted unbound exposure ($C_{\max,u}$) to both on-target efficacy potency ($\mathrm{EC}_{50}$) and off-target safety assay potencies ($\mathrm{IC}_{50,\mathrm{off}}$) establishes quantitative **ADME/Tox exposure-margin triage**.

This module derives microsomal substrate-depletion intrinsic clearance in the linear $[S]_0 \ll K_m$ regime, applies mandatory nonspecific incubation-binding correction ($CL_{\mathrm{int},u,\mathrm{mic}} = k_{\mathrm{dep}} / (C_{\mathrm{mic}}\,f_{u,\mathrm{inc}})$), scales microsomal and hepatocyte clearance via MPPGL/HPGL and nominal liver mass into well-stirred liver clearance, diagnoses systematic IVIVE underprediction bias (including microsome vs. hepatocyte transporter gaps), and enforces unbound-to-unbound off-target margin gating ($\mathrm{IC}_{50,\mathrm{off}} / C_{\max,u}$) across synthetic candidates in `labs/adme-tox-dossier-synthetic.csv`.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`, `Candidate D-40`), microsomal depletion rates, scaling factors ($\mathrm{MPPGL} = 40.0\ \mathrm{mg/g}$, nominal teaching liver mass $1250\ \mathrm{g}$), and safety margin thresholds ($\ge 30\text{-fold}$ synthetic triage gate) are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero GLP toxicology certification, zero hERG/cardiac clinical safety claims, zero FDA/EMA IND filing checklists, zero medical advice, and zero academic credentialing claims.

## Linear substrate depletion and the $f_{u,\mathrm{inc}}$ binding correction

In a standard in vitro metabolic stability screen, a synthetic compound is incubated at low initial concentration ($[S]_0 \ll K_m$, typically $0.5\text{–}1.0\ \mu\mathrm{M}$) with liver microsomes (protein concentration $C_{\mathrm{mic}}$ in $\mathrm{mg/mL}$) plus NADPH cofactor. Because $[S] \ll K_m$, Michaelis–Menten turnover stays strictly first order:

$$
\frac{d[S]}{dt} = -\left(\frac{V_{\max}}{K_m}\right)[S] = -k_{\mathrm{dep}}[S] \implies [S]\,(t) = [S]_0\,e^{-k_{\mathrm{dep}} t},
$$

where the semi-log depletion slope $k_{\mathrm{dep}} = (\ln 2) / t_{1/2,\mathrm{inc}}$ ($\mathrm{min}^{-1}$) normalized by protein concentration gives **apparent microsomal intrinsic clearance**:

$$
CL_{\mathrm{int,mic}} = \frac{k_{\mathrm{dep}}}{C_{\mathrm{mic}}} \qquad \left(\mathrm{mL/(min\cdot mg\ protein)}\right).
$$

However, lipophilic compounds partition nonspecifically into microsomal phospholipid membranes! Only the unbound fraction in the incubation ($f_{u,\mathrm{inc}}$) is physically free to enter CYP active sites. Dividing by $f_{u,\mathrm{inc}}$ recovers true **unbound microsomal intrinsic clearance**:

$$
CL_{\mathrm{int},u,\mathrm{mic}} = \frac{CL_{\mathrm{int,mic}}}{f_{u,\mathrm{inc}}} = \frac{k_{\mathrm{dep}}}{C_{\mathrm{mic}}\,f_{u,\mathrm{inc}}}.
$$

Omitting $f_{u,\mathrm{inc}}$ for a lipophilic probe with $f_{u,\mathrm{inc}} = 0.15$ underestimates true $CL_{\mathrm{int},u}$ by $1 / 0.15 = 6.67\text{-fold}$!

## Derivation: physiological whole-liver IVIVE scaling & unbound margin triage

### 1. Whole-liver physiological scaling (microsomes vs. hepatocytes)

To scale in vitro unbound intrinsic clearance up to whole-liver capacity $CL_{\mathrm{int},u,\mathrm{liver}}$ (in $\mathrm{L/h}$), multiply by the biological scaling factors representing total catalytic content of the intact organ:

- **Microsomal scaling** uses microsomal protein per gram of liver ($\mathrm{MPPGL}$, nominal teaching value $40.0\ \mathrm{mg/g}$) and liver mass $W_{\mathrm{liver}}$ (nominal teaching value $1250\ \mathrm{g}$):
  $$
  CL_{\mathrm{int},u,\mathrm{liver}}\ (\mathrm{L/h}) = CL_{\mathrm{int},u,\mathrm{mic}}\ \left(\frac{\mathrm{mL}}{\mathrm{min\cdot mg}}\right) \times \mathrm{MPPGL} \times W_{\mathrm{liver}} \times \frac{60\ \mathrm{min/h}}{1000\ \mathrm{mL/L}}.
  $$
- **Hepatocyte scaling** uses hepatocellularity per gram of liver ($\mathrm{HPGL}$, typically $\approx 100 \times 10^6\ \mathrm{cells/g}$) and liver mass $W_{\mathrm{liver}}$:
  $$
  CL_{\mathrm{int},u,\mathrm{liver}} = CL_{\mathrm{int},u,\mathrm{hep}} \times \mathrm{HPGL} \times W_{\mathrm{liver}} \times \frac{60}{1000}.
  $$

Feeding $CL_{\mathrm{int},u,\mathrm{liver}}$ into the well-stirred liver equation (Module 7) predicts whole-organ hepatic blood clearance:

$$
CL_H = \frac{Q_H\,f_{u,b}\,CL_{\mathrm{int},u,\mathrm{liver}}}{Q_H + f_{u,b}\,CL_{\mathrm{int},u,\mathrm{liver}}}.
$$

Notice the subtle ratio $f_{u,b} / f_{u,\mathrm{inc}}$ embedded inside $f_{u,b} CL_{\mathrm{int},u,\mathrm{liver}}$! When $f_{u,p}$ and $f_{u,\mathrm{inc}}$ happen to be numerically close, errors in binding assays partially cancel—yet relying on accidental cancellation fails whenever plasma albumin binding diverges sharply from microsomal lipid binding (as happens for acidic versus basic scaffolds).

When do **suspended hepatocytes** outperform liver microsomes? Microsomes are disrupted endoplasmic-reticulum vesicles lacking intact plasma membranes, active sinusoidal uptake/efflux transporters (OATP1B1/1B3, NTCP), and cytosolic Phase II enzymes (sulfotransferases, aldehyde oxidase, glutathione S-transferases). Whenever active sinusoidal uptake or Phase II non-CYP clearance governs disposition, intact hepatocytes are indispensable.

### 2. Unbound ADME/Tox exposure-margin triage

In early synthetic lead triage, two simultaneous pharmacodynamic benchmarks are audited against peak unbound concentration $C_{\max,u}$ (in $\mathrm{nM}$):

1. **On-target fractional occupancy** (at $\gamma = 1$):
   $$
   \theta_{\mathrm{target}} = \frac{C_{\max,u}}{\mathrm{EC}_{50,\mathrm{target}} + C_{\max,u}}.
   $$
2. **Unbound off-target safety margin** against a synthetic liability panel (such as an off-target ion channel or kinase assay with unbound $\mathrm{IC}_{50,\mathrm{off}}$):
   $$
   \text{Safety Margin} = \frac{\mathrm{IC}_{50,\mathrm{off}}}{C_{\max,u}}.
   $$

Both numerator and denominator **must** be expressed as unbound concentrations! Comparing total plasma $C_{\max,\mathrm{tot}}$ against an assay $\mathrm{IC}_{50}$ across scaffolds whose $f_u$ varies from $0.005$ to $0.50$ distorts true margins by $100\text{-fold}$ and produces completely inverted compound rankings.

## Fully worked example

Trace the complete microsomal IVIVE pipeline for synthetic `Compound X-14` and execute off-target margin triage against `Candidate D-40` from `labs/adme-tox-dossier-synthetic.csv`:

1. **Unbound microsomal clearance for `Compound X-14` ($k_{\mathrm{dep}} = 0.0250\ \mathrm{min}^{-1}$, $C_{\mathrm{mic}} = 0.500\ \mathrm{mg/mL}$, $f_{u,\mathrm{inc}} = 0.500$) vs. more lipophilic `Probe L-08` ($f_{u,\mathrm{inc}} = 0.250$):**
   Apparent microsomal clearance is $CL_{\mathrm{int,mic}} = 0.0250 / 0.500 = 0.0500\ \mathrm{mL/(min\cdot mg)}$. Correcting for $f_{u,\mathrm{inc}} = 0.500$:
   $$
   CL_{\mathrm{int},u,\mathrm{mic}} = \frac{0.0500}{0.500} = 0.1000\ \mathrm{mL/(min\cdot mg)}.
   $$
   For lipophilic `Probe L-08` with stronger nonspecific binding ($f_{u,\mathrm{inc}} = 0.250$):
   $$
   CL_{\mathrm{int},u,\mathrm{mic}} = \frac{0.0500}{0.250} = 0.2000\ \mathrm{mL/(min\cdot mg)}.
   $$

2. **Scaling `Compound X-14` to whole-liver unbound intrinsic clearance ($\mathrm{MPPGL} = 40.0\ \mathrm{mg/g}$, $W_{\mathrm{liver}} = 1250\ \mathrm{g}$):**
   Total microsomal protein equals $(40.0)(1250) = 50{,}000\ \mathrm{mg}$, giving:
   $$
   CL_{\mathrm{int},u,\mathrm{liver}} = (0.1000)(50{,}000)\ \mathrm{mL/min} = 5000\ \mathrm{mL/min} = 5000 \times \frac{60}{1000}\ \mathrm{L/h} = 300.0\ \mathrm{L/h},
   $$
   matching the `Compound_X14` entry in `labs/adme-tox-dossier-synthetic.csv` identically! Plugging into the well-stirred model ($Q_H = 90.0\ \mathrm{L/h}$, $f_u = 0.100$) reproduces $CL_H = (90.0)(30.0) / (90.0 + 30.0) = 22.50\ \mathrm{L/h}$ and $F_H = 75.00\%$.

3. **Unbound off-target safety margin for `Compound X-14` ($C_{\max,u} = 40.0\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 1600\ \mathrm{nM}$):**
   $$
   \text{Margin}_{\mathrm{X14}} = \frac{1600\ \mathrm{nM}}{40.0\ \mathrm{nM}} = 40.00\text{-fold},
   $$
   clearing the synthetic $\ge 30\text{-fold}$ triage gate alongside $80.0\%$ target occupancy ($40.0 / (10.0 + 40.0)$).

4. **Off-target margin failure of `Candidate D-40` ($C_{\max,u} = 80.0\ \mathrm{nM}$, $\mathrm{EC}_{50} = 20.0\ \mathrm{nM}$, $\mathrm{IC}_{50,\mathrm{off}} = 640.0\ \mathrm{nM}$):**
   Target occupancy reaches $80.0 / (20.0 + 80.0) = 80.0\%$ (passing $\ge 75\%$), yet the unbound off-target safety margin collapses to:
   $$
   \text{Margin}_{\mathrm{D40}} = \frac{640.0\ \mathrm{nM}}{80.0\ \mathrm{nM}} = 8.000\text{-fold},
   $$
   failing the $\ge 30\text{-fold}$ synthetic triage ceiling! Note that lowering dose cannot widen $\mathrm{IC}_{50,\mathrm{off}} / \mathrm{EC}_{50}$—redesigning structural selectivity is required.

## Regimes and model breakdown

Quantitative IVIVE and simple ratio-based margin triage carry four major scientific limitations:

- **Systematic $2\text{- to }5\text{-fold}$ IVIVE underprediction bias:** Even after rigorous $f_{u,\mathrm{inc}}$ and $f_{u,p}$ corrections, scaled in vitro hepatocyte and microsomal clearance systematically underpredicts measured in vivo clearance across diverse chemical libraries due to enzyme activity loss during isolation, unstirred water-layer resistance, missing extrahepatic metabolism, and donor-to-donor CYP variability.
- **Cofactor depletion and $[S]_0 \ge K_m$ curvature:** Running depletion assays too long ($> 60\ \mathrm{min}$) exhausts NADPH or degrades fragile CYP enzymes, while setting $[S]_0$ near $K_m$ violates linear depletion and biases $CL_{\mathrm{int}}$ low.
- **Reactive-metabolite bioactivation blindness:** Reversible parent off-target $\mathrm{IC}_{50} / C_{\max,u}$ ratios cannot detect covalent adduct formation, glutathione depletion, mitochondrial uncoupling, or idiosyncratic immune-mediated toxicity driven by reactive Phase I metabolites!
- **Strict non-regulatory computational boundary:** Synthetic IVIVE scaling and $30\text{-fold}$ triage gates teach multi-parameter optimization logic; they never substitute for GLP safety pharmacology, bioanalytical validation, or regulatory toxicology review.

All compounds, IVIVE scaling constants, and margin gates in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, toxicology certification, regulatory, or credentialing claims.
