# Case Analysis: Membrane & Probe Parameter Identifiability and Non-Operational Scope Audit

## Learning aims

When an operating reverse-osmosis skid experiences a $20\%$ permeate flux drop or a UV-C polishing reactor logs declining inactivation, operators frequently collect a single steady-state scalar measurement—one permeate flow rate $J_w$ at nominal transmembrane pressure $\Delta P_0$, or one microbial plate count at nominal lamp wattage—and immediately prescribe either aggressive chemical acid cleaning, higher feed pressure, or premature membrane replacement. Yet a scalar diagnostic reading at a single operating setpoint almost never identifies the underlying physical fault uniquely! Two completely different physical mechanisms can match the calibration reading identically while requiring opposite corrective actions—and diverging wildly when extrapolated to higher recovery or pressure! This capstone case module formalizes **structural versus practical identifiability**, proves sensitivity Jacobian rank deficiency for both single-point RO flux decline and single-dose UV-C monitoring, computes exact model-discrimination Signal-to-Noise Ratios ($\mathrm{SNR}_{\mathrm{disc}}$) for competing RO hypotheses (**Model M1: irreversible permeability fouling** vs. **Model M2: reversible concentration polarization**), designs minimal **orthogonal diagnostic probes**, reports conservative operating bounds under unresolved ambiguity, and performs a strict non-operational scope audit.

## Scalar non-identifiability in membrane and UV-C diagnostics

Two classic structural degeneracies recur across closed-loop water-utility troubleshooting:

1. **Single-point RO flux-decline degeneracy (Model M1 vs. Model M2):** Suppose a brackish RO module ($\Pi_b = 0.400\ \mathrm{MPa}$, negligible $\Pi_p$) running at nominal feed pressure $\Delta P_0 = 1.60\ \mathrm{MPa}$ measures steady permeate flux $J_w(\Delta P_0) = 24.00\ \mathrm{L/(m^2\cdot h)}$—down significantly from its clean baseline of $36.0\ \mathrm{LMH}$ ($A_{w,\mathrm{clean}} = 30.0\ \mathrm{LMH/MPa}$, $\mathrm{CP} = 1.00$). Consider two physically opposite fault hypotheses calibrated identically to $J_w(1.60\ \mathrm{MPa}) = 24.00\ \mathrm{LMH}$:
   - **Model M1 (Irreversible cake/biofilm permeability fouling, low polarization $\mathrm{CP}_1 = 1.00$):** Intrinsic membrane permeability has fallen by one-third to $A_{w,1} = 20.0\ \mathrm{LMH/MPa}$ while wall osmotic pressure remains at bulk $\Pi_{m,1} = 0.400\ \mathrm{MPa}$:
     $$
     J_1(\Delta P) = 20.0\,(\Delta P - 0.400).
     $$
   - **Model M2 (Reversible concentration polarization at stalled crossflow, clean membrane $A_{w,2} = 30.0\ \mathrm{LMH/MPa}$):** Membrane permeability is undamaged, yet clogged feed spacers raised polarization to $\mathrm{CP}_2 = 2.00$, doubling wall osmotic backpressure to $\Pi_{m,2} = 0.800\ \mathrm{MPa}$:
     $$
     J_2(\Delta P) = 30.0\,(\Delta P - 0.800).
     $$
   Check the calibration setpoint $\Delta P_0 = 1.60\ \mathrm{MPa}$: $J_1(1.60) = 20.0(1.20) = 24.00\ \mathrm{LMH}$ and $J_2(1.60) = 30.0(0.80) = 24.00\ \mathrm{LMH}$—**zero discrepancy!** Yet the operational prescriptions are completely opposite: Model M1 requires chemical clean-in-place (CIP) or membrane replacement, whereas Model M2 requires restoring concentrate crossflow velocity (and dosing acid CIP blindly on M2 wastes chemicals without curing the hydraulic spacer bottleneck!).

2. **Single-dose UV-C log-inactivation degeneracy:** Measuring a single depressed $\mathrm{LRV} = k_{\mathrm{UV}}\,f_{\mathrm{lamp}}\,E_{\mathrm{avg}}(\mathrm{UVT})\,\tau$ at one flow rate conflates three distinct faults: (a) lamp aging or quartz-sleeve mineral scaling reducing $f_{\mathrm{lamp}}$; (b) upstream water-clarity degradation raising $\alpha_e = -\ln(\mathrm{UVT}_{1\mathrm{cm}})$; and (c) microbial population resistance or particle shielding lowering apparent $k_{\mathrm{UV}}$. Replicating plate counts at the same steady flow shrinks biological counting error without ever separating optical, lamp, and microbial causes!

## Derivation: logarithmic sensitivity Jacobian, rank deficiency, and orthogonal probes

For a vector of measured observables $\mathbf{y} = (y_1, \dots, y_m)^T$ depending on unknown physical parameters $\boldsymbol{\theta} = (\theta_1, \dots, \theta_p)^T$, the local **logarithmic sensitivity Jacobian** $\mathbf{S}$ has dimensionless entries $S_{ij} = \frac{\partial \ln y_i}{\partial \ln \theta_j} = \frac{\theta_j}{y_i}\frac{\partial y_i}{\partial \theta_j}$. Local structural identifiability requires full column rank: $\operatorname{rank}(\mathbf{S}) = p$.

### 1. Jacobian rank deficiency of single-pressure RO flux

Consider $y_1 = J_w(\Delta P_0) = A_w\,(\Delta P_0 - \mathrm{CP}\,\Pi_b)$ with two unknown fault parameters $\boldsymbol{\theta} = (A_w,\,\mathrm{CP})$. Computing both partial logarithmic derivatives yields a $1 \times 2$ Jacobian row:

$$
S_{1,A_w} = \frac{\partial \ln J_w}{\partial \ln A_w} = 1, \qquad S_{1,\mathrm{CP}} = \frac{\partial \ln J_w}{\partial \ln \mathrm{CP}} = -\frac{\mathrm{CP}\,\Pi_b}{\Delta P_0 - \mathrm{CP}\,\Pi_b},
$$

$$
\mathbf{S}_{\mathrm{RO},1} = \begin{bmatrix} 1 & -\dfrac{\mathrm{CP}\,\Pi_b}{\Delta P_0 - \mathrm{CP}\,\Pi_b} \end{bmatrix}.
$$

Because $m = 1 < p = 2$, $\operatorname{rank}(\mathbf{S}_{\mathrm{RO},1}) = 1 < 2$: an infinite one-dimensional manifold of $(A_w, \mathrm{CP})$ pairs reproduces the identical flux $J_w(\Delta P_0)$! Adding a **second distinct operating pressure** $\Delta P_1 \neq \Delta P_0$ (holding crossflow constant so $\mathrm{CP}$ stays pinned, or even better, running a **zero-salinity deionized water flush** $\Pi_b = 0$) appends an independent second row:

$$
\mathbf{S}_{\mathrm{RO},2} = \begin{bmatrix} 1 & -\dfrac{\mathrm{CP}\,\Pi_b}{\Delta P_0 - \mathrm{CP}\,\Pi_b} \\ 1 & -\dfrac{\mathrm{CP}\,\Pi_b}{\Delta P_1 - \mathrm{CP}\,\Pi_b} \end{bmatrix}, \qquad \det(\mathbf{S}_{\mathrm{RO},2}) = \frac{\mathrm{CP}\,\Pi_b\,(\Delta P_1 - \Delta P_0)}{(\Delta P_0 - \mathrm{CP}\,\Pi_b)(\Delta P_1 - \mathrm{CP}\,\Pi_b)} \neq 0.
$$

Look at the determinant for the **pure-water DI flush probe** ($\Pi_b = 0$ on row 2): row 2 collapses cleanly to $\begin{bmatrix} 1 & 0 \end{bmatrix}$, decoupling $A_w$ completely from $\mathrm{CP}$ with orthogonal rows and zero parameter cross-correlation!

### 2. Practical identifiability and discrimination SNR

Full structural rank guarantees mathematical identifiability only for noiseless instruments. In real utilities with flowmeter standard uncertainty $\sigma_J$, Models M1 and M2 are **practically distinguishable** at diagnostic probe condition $x$ only when their predicted separation comfortably exceeds noise—quantified by the **discrimination Signal-to-Noise Ratio ($\mathrm{SNR}_{\mathrm{disc}}$)**:

$$
\mathrm{SNR}_{\mathrm{disc}}(x) = \frac{|J_{\mathrm{M2}}(x) - J_{\mathrm{M1}}(x)|}{\sigma_J}.
$$

A standard engineering discrimination criterion requires $\mathrm{SNR}_{\mathrm{disc}} \ge 3.0$ ($3\sigma$ separation) to reject one hypothesis confidently.

### 3. Minimal orthogonal probe suite for UV-C reactors

To lift the UV-C single-observation Jacobian ($\mathbf{S}_{\mathrm{UV},1} = \begin{bmatrix} 1 & 1 & 1 \end{bmatrix}$ over $(k_{\mathrm{UV}}, f_{\mathrm{lamp}}, E_{\mathrm{avg}})$, rank $1 < 3$) to full rank $3$, pair the effluent bioassay with two orthogonal physical measurements: (i) an offline **$254\ \mathrm{nm}$ spectrophotometer cuvette reading** measuring $\mathrm{UVT}_{1\mathrm{cm}}$ (pinning $E_{\mathrm{avg}}$ independently); and (ii) a **calibrated dry/reference-water UV intensity photodiode sensor** measuring lamp output $f_{\mathrm{lamp}} E_0$ (pinning lamp aging and sleeve fouling independently).

## Fully worked example

Quantify model discrimination, probe safety trade-offs, and conservative pump-sizing bounds between **Model M1** (fouled permeability: $A_{w,1} = 20.0\ \mathrm{LMH/MPa}$, $\Pi_{m,1} = 0.400\ \mathrm{MPa}$) and **Model M2** (severe polarization: $A_{w,2} = 30.0\ \mathrm{LMH/MPa}$, $\Pi_{m,2} = 0.800\ \mathrm{MPa}$), both matching $J_w(1.60\ \mathrm{MPa}) = 24.00\ \mathrm{LMH}$, given permeate flux sensor standard uncertainty $\sigma_J = 0.80\ \mathrm{LMH}$.

1. **Exact degeneracy at nominal setpoint $\Delta P_0 = 1.60\ \mathrm{MPa}$:**
   - $J_1(1.60) = 20.0(1.60 - 0.40) = 24.00\ \mathrm{LMH}$; $J_2(1.60) = 30.0(1.60 - 0.80) = 24.00\ \mathrm{LMH}$.
   - Separation $= 0.00\ \mathrm{LMH}$, $\mathrm{SNR}_{\mathrm{disc}}(1.60) = 0$: repeating readings at $1.60\ \mathrm{MPa}$ never distinguishes M1 from M2!

2. **Safe low-pressure orthogonal diagnostic probe ($\Delta P_1 = 1.00\ \mathrm{MPa}$, zero risk of mechanical compaction or scaling acceleration):**
   - Model M1 predicts $J_1(1.00) = 20.0(1.00 - 0.40) = 12.00\ \mathrm{LMH}$.
   - Model M2 predicts $J_2(1.00) = 30.0(1.00 - 0.80) = 6.00\ \mathrm{LMH}$ ($-50.0\%$ lower than M1!).
   - Absolute separation $= |6.00 - 12.00| = 6.00\ \mathrm{LMH}$, giving discrimination SNR:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(1.00\ \mathrm{MPa}) = \frac{6.00}{0.80} = 7.50\sigma > 3.0\sigma \quad (\text{cleanly resolved!}).
     $$

3. **Pure-water ($\Pi_b = 0$) DI flush probe at $\Delta P = 1.00\ \mathrm{MPa}$:**
   - With osmotic pressure eliminated, $J_1^{\mathrm{DI}}(1.00) = 20.0(1.00) = 20.00\ \mathrm{LMH}$ versus $J_2^{\mathrm{DI}}(1.00) = 30.0(1.00) = 30.00\ \mathrm{LMH}$—a $10.00\ \mathrm{LMH}$ separation yielding $\mathrm{SNR}_{\mathrm{disc}}^{\mathrm{DI}} = 10.00 / 0.80 = 12.50\sigma$ while directly isolating clean versus fouled intrinsic permeability $A_w$!

4. **High-pressure extrapolation risk ($\Delta P_2 = 2.40\ \mathrm{MPa}$) and conservative capacity bound:**
   - At $\Delta P_2 = 2.40\ \mathrm{MPa}$, M1 predicts $J_1(2.40) = 20.0(2.00) = 40.00\ \mathrm{LMH}$, whereas M2 predicts $J_2(2.40) = 30.0(1.60) = 48.00\ \mathrm{LMH}$ ($+20.0\%$, $\mathrm{SNR} = 10.0\sigma$—yet probing at high pressure risks accelerating cake compaction and calcite precipitation!).
   - Conversely, if an engineer must size emergency pumping pressure to guarantee at least $J_{\mathrm{req}} = 30.0\ \mathrm{LMH}$ *before* running the $1.00\ \mathrm{MPa}$ probe: M1 demands $\Delta P = 30.0/20.0 + 0.40 = 1.90\ \mathrm{MPa}$, whereas M2 demands $\Delta P = 30.0/30.0 + 0.80 = 1.80\ \mathrm{MPa}$. Reporting the **conservative upper-bound pressure** ($1.90\ \mathrm{MPa}$) protects capacity while flagging the unresolved fault explicitly!

## Decision discipline and non-operational scope audit

Passing a $7.5\sigma$ discrimination probe between Model M1 and Model M2 establishes only that one simplified two-parameter curve fits the probe better than its rival—**not** that the winning hypothesis is physically exhaustive! Real spiral-wound elements routinely experience *hybrid* failures (cake-enhanced concentration polarization where biofilm simultaneously lowers $A_w$ AND raises $\mathrm{CP}$), temperature drift ($\pm 2\ \mathrm{K}$ shifts $A_w$ by $\pm 6\%$ unless temperature-normalized!), and feedwater salinity fluctuations during the test.

Finally, conclude every closed-loop water-utility audit with an explicit **non-operational scope boundary verification**: this entire course package is a personal hobby and learning open-source STEM project developed with substantial AI assistance using exclusively `synthetic-original` models and datasets (`unreviewed`, `formative-only`). It provides **no potable-water regulatory certification (EPA SDWA / NSF / WHO), no municipal discharge or water-reuse permit approval, no Professional Engineer (PE) design stamp, no clinical or pharmaceutical Water for Injection (WFI) release authorization, no academic university credit, and no HR credentialing**.
