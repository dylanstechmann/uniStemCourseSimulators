# Physiologically Based Pharmacokinetic (PBPK) Multi-Organ Mass Balance

## Learning aims

Empirical one- and two-compartment models fit plasma concentration curves well, yet their fitted volumes ($V_1, V_2$) and intercompartmental rates ($k_{12}, k_{21}$) lack direct anatomical identity. You cannot predict a priori how a compound's exposure responds to altered organ blood flow, lipid composition, transporter inhibition, or species scaling from empirical macro-constants alone. **Physiologically Based Pharmacokinetic (PBPK)** modeling solves this limitation by wiring anatomical organ compartments—lung, arterial blood, venous blood, liver, gut, kidney, brain, muscle, and adipose—into a closed circulatory network governed by exact convective mass conservation, cleanly separating **system-specific physiology** ($V_i, Q_i$) from **compound-specific properties** ($f_u, K_{p,i}, CL_{\mathrm{int}}, PS$).

This module formulates perfusion-limited PBPK organ differential equations from first principles, derives individual organ equilibration time constants $\tau_T = V_T K_{p,T} / Q_T$, verifies closed circulatory flow conservation ($\sum Q_i = Q_{\mathrm{CO}}$) and mixed-venous pooling, assembles whole-body steady-state volume $V_{ss} = V_b + \sum V_i K_{p,i}$, applies eigenvalue-matched lumping to build minimal PBPK models, and contrasts perfusion-limited ($PS \gg Q_T$) against permeability-limited ($PS \ll Q_T$) two-subcompartment organ transport via Renkin–Crone capillary extraction.

All compounds (`Compound X-14`, `Probe L-08`), nominal organ volumes, blood flows, and partition coefficients are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical PBPK patient dosing simulators, zero special-population prescribing software, zero FDA/EMA regulatory PBPK submissions, and zero academic credentialing claims.

## Anatomical circuit topology and system-vs-compound separation

A whole-body PBPK circuit mirrors mammalian hemodynamics:

- **Pulmonary circulation in series:** Mixed venous blood returning from all systemic organs enters the right heart and perfuses the lung at total cardiac output $Q_{\mathrm{CO}}$ (nominal teaching value $300.0\ \mathrm{L/h}$), exiting as arterial blood at concentration $C_{\mathrm{art}}$.
- **Systemic organs in parallel:** Arterial blood splits into parallel organ branches ($Q_i$), conserving volumetric flow strictly:
  $$
  \sum_{i \in \text{parallel}} Q_i = Q_{\mathrm{CO}}.
  $$
- **Portal-hepatic series drainage:** Splanchnic organs (stomach, small/large intestine, spleen, pancreas) drain into the hepatic portal vein rather than directly into the vena cava, joining the hepatic artery ($Q_{\mathrm{HA}}$) so total hepatic blood flow equals $Q_H = Q_{\mathrm{HA}} + Q_{\mathrm{portal}}$.

By separating fixed physiological tables ($V_i, Q_i$, lipid/water fractions) from measurable molecular parameters ($f_u, R_B, K_{p,i}, CL_{\mathrm{int}}, PS$), a PBPK model enables mechanistic "what-if" perturbation analysis across synthetic compound series and physiological states.

## Derivation: perfusion-limited ODEs, whole-body $V_{ss}$ & permeability-limited transport

### 1. Perfusion-limited organ mass balance and equilibration time constant $\tau_T$

When transcapillary and cellular membrane permeation is much faster than blood delivery ($PS \gg Q_T$), tissue unbound concentration equilibrates instantaneously with capillary venous blood leaving the organ. Letting $K_{p,T} \equiv C_T / C_{v,T}$ denote the tissue-to-blood equilibrium partition coefficient gives exit blood concentration $C_{v,T} = C_T / K_{p,T}$. Conservation of mass inside a non-eliminating perfusion-limited organ of anatomical volume $V_T$ perfused by blood flow $Q_T$ reads:

$$
V_T \frac{dC_T}{dt} = Q_T \left(C_{\mathrm{art}} - \frac{C_T}{K_{p,T}}\right) \implies \frac{dC_T}{dt} = \frac{1}{\tau_T}\left(K_{p,T} C_{\mathrm{art}} - C_T\right),
$$

where the **organ equilibration time constant** is:

$$
\tau_T \equiv \frac{V_T\,K_{p,T}}{Q_T}.
$$

Inspect $\tau_T$ across contrasting tissues! Richly perfused organs (kidney, liver, heart) have high flow per unit volume ($Q_T / V_T$) and equilibrate in seconds to minutes. By contrast, adipose tissue has low blood flow ($Q_T$) and enormous lipophilic partition ($K_{p,\mathrm{adipose}} \gg 1$), yielding $\tau_{\mathrm{adipose}}$ of $10\text{–}50\ \mathrm{h}$ and generating a prolonged terminal washout tail as mass drains slowly back out of fat!

### 2. Mixed venous return and whole-body steady-state volume $V_{ss}$

Recombining parallel systemic venous outflows at the vena cava yields the flow-weighted **mixed venous blood concentration**:

$$
C_{\mathrm{ven}} = \frac{1}{Q_{\mathrm{CO}}} \sum_{i} Q_i\,C_{v,i} = \frac{1}{Q_{\mathrm{CO}}} \sum_{i} Q_i \frac{C_{T,i}}{K_{p,i}}.
$$

At whole-body steady state under constant infusion, every non-eliminating organ satisfies $dC_{T,i}/dt = 0 \implies C_{T,i} = K_{p,i} C_{\mathrm{art}}$, so total mass stored across blood volume $V_b$ and all organs equals $A_{\mathrm{tot}} = (V_b + \sum V_i K_{p,i}) C_{\mathrm{art}}$. Dividing by reference blood concentration yields the exact physiological assembly of **steady-state distribution volume**:

$$
V_{ss} = V_b + \sum_{i} V_i\,K_{p,i}.
$$

When reducing a 14-organ PBPK system to a **minimal PBPK** model (preserving blood, liver, plus one fast and one slow lumped tissue), exact linear state-space lumping permits combining non-eliminating perfusion-limited organs only when they share similar equilibration time constants $\tau_T = V_T K_{p,T} / Q_T$!

### 3. Permeability-limited two-subcompartment organs and Renkin–Crone extraction

Polar compounds, large peptides, and compounds crossing tight endothelial barriers (such as the blood–brain barrier) frequently violate $PS \gg Q_T$. Representing the capillary as a distributed axial tube with blood flow $Q_T$ and membrane permeability-surface area product $PS$ ($\mathrm{L/h}$) yields the **Renkin–Crone single-pass capillary extraction fraction**:

$$
E_{\mathrm{cap}} = 1 - \exp\!\left(-\frac{PS}{Q_T}\right).
$$

- When $PS / Q_T \gg 1$ ($E_{\mathrm{cap}} \to 1$), blood equilibrates fully within one capillary pass (**perfusion-limited**).
- When $PS / Q_T \ll 1$ ($E_{\mathrm{cap}} \approx PS / Q_T \ll 1$), capillary membrane passage—not blood flow—restricts entry (**permeability-limited**).

In the permeability-limited regime, the organ must be split into a **vascular subcompartment** ($V_v, C_v$) and an **extravascular/cellular subcompartment** ($V_c, C_c$) coupled by bidirectional passive unbound flux $J = PS (f_{u,v} C_v - f_{u,c} C_c)$ (plus any active influx/efflux clearances):

$$
V_v \frac{dC_v}{dt} = Q_T (C_{\mathrm{art}} - C_v) - PS\left(f_{u,v} C_v - f_{u,c} C_c\right), \qquad V_c \frac{dC_c}{dt} = PS\left(f_{u,v} C_v - f_{u,c} C_c\right) - CL_{\mathrm{met}} f_{u,c} C_c.
$$

## Fully worked example

Evaluate five synthetic PBPK mass-balance, pooling, and capillary-permeability benchmarks for `Compound X-14` and `Probe L-08`:

1. **Perfusion-limited organ equilibration time constants for muscle vs. adipose:**
   For synthetic muscle ($V_T = 28.0\ \mathrm{L}$, $Q_T = 42.0\ \mathrm{L/h}$, $K_{p,T} = 3.00$):
   $$
   \tau_{\mathrm{muscle}} = \frac{(28.0\ \mathrm{L})(3.00)}{42.0\ \mathrm{L/h}} = \frac{84.0}{42.0} = 2.000\ \mathrm{h}.
   $$
   For synthetic adipose ($V_T = 14.0\ \mathrm{L}$, $Q_T = 14.0\ \mathrm{L/h}$, lipophilic $K_{p,T} = 12.0$):
   $$
   \tau_{\mathrm{adipose}} = \frac{(14.0\ \mathrm{L})(12.0)}{14.0\ \mathrm{L/h}} = 12.00\ \mathrm{h},
   $$
   sixfold slower than muscle and producing a distinct late washout depot.

2. **Whole-body minimal PBPK steady-state distribution volume ($V_b = 5.00\ \mathrm{L}$; rapidly perfused $V_1 = 6.00\ \mathrm{L}, K_{p1} = 2.00$; muscle $V_2 = 25.0\ \mathrm{L}, K_{p2} = 1.60$; adipose $V_3 = 12.0\ \mathrm{L}, K_{p3} = 5.00$):**
   $$
   V_{ss} = 5.00 + (6.00)(2.00) + (25.0)(1.60) + (12.0)(5.00) = 5.00 + 12.0 + 40.0 + 60.0 = 117.0\ \mathrm{L}.
   $$

3. **Flow-weighted mixed venous concentration across two parallel branches ($Q_{\mathrm{CO}} = 300.0\ \mathrm{L/h}$; branch 1: $Q_1 = 100.0\ \mathrm{L/h}, C_{v1} = 4.00\ \mathrm{mg/L}$; branch 2: $Q_2 = 200.0\ \mathrm{L/h}, C_{v2} = 7.00\ \mathrm{mg/L}$):**
   $$
   C_{\mathrm{ven}} = \frac{(100.0)(4.00) + (200.0)(7.00)}{300.0} = \frac{400.0 + 1400.0}{300.0} = 6.000\ \mathrm{mg/L}.
   $$

4. **Renkin–Crone single-pass capillary extraction for polar `Probe L-08` ($PS = 4.00\ \mathrm{L/h}$, $Q_T = 40.0\ \mathrm{L/h}$):**
   Here $PS / Q_T = 0.100 \ll 1$, giving:
   $$
   E_{\mathrm{cap}} = 100\left(1 - e^{-0.100}\right) = 9.516\%,
   $$
   confirming strictly permeability-limited organ transport.

5. **Instantaneous net transmembrane mass flux into a permeability-limited cellular compartment ($PS = 2.00\ \mathrm{L/h}$, $f_{u,v} = 0.500$, $C_v = 8.00\ \mathrm{mg/L}$, $f_{u,c} = 0.500$, $C_c = 2.00\ \mathrm{mg/L}$):**
   $$
   J = (2.00\ \mathrm{L/h})\left[(0.500)(8.00) - (0.500)(2.00)\right]\ \mathrm{mg/L} = (2.00)(3.00) = 6.000\ \mathrm{mg/h}.
   $$

## Regimes and model breakdown

Whole-body PBPK models carry high mechanistic fidelity, yet four critical pitfalls constrain their reliability:

- **Severe overparameterization and identifiability collapse:** A 14-organ PBPK system contains $30\text{–}60$ physiological and compound parameters. Fitting all $K_{p,i}$ and $PS_i$ freely to venous plasma concentrations alone yields a massively singular Fisher information matrix (Module 14); valid PBPK workflows fix physiological parameters from independent anatomical references and predict $K_{p,i}$ mechanistically (e.g., Rodgers–Rowland tissue-composition equations) rather than over-fitting plasma curves.
- **Tissue-composition $K_p$ prediction errors:** Mechanistic $K_p$ equations based on neutral lipids, phospholipids, water, and acidic phospholipid ionization routinely deviate $2\text{- to }3\text{-fold}$ for strong bases with lysosomal trapping or amphiphilic zwitterions.
- **Numerical stiffness across disparate timescales:** Coupling a $15$-second pulmonary transit loop with a $50$-hour adipose depot or a $100$-hour monoclonal antibody washout creates stiff ODE systems requiring implicit stiff integrators (BDF/Radau) rather than explicit Euler stepping.
- **Strict teaching-model scope:** Nominal synthetic organ tables teach mass-balance architecture and parametric sensitivity; they do not represent clinical patient cohorts, pediatric/renal-impairment prescribing software, or regulatory PBPK qualification packages.

All compounds, organ volumes, blood flows, and PBPK parameters in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, medical advice, regulatory, or credentialing claims.
