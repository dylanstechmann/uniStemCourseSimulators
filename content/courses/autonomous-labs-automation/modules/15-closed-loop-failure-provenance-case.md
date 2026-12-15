# Case Analysis: Closed-Loop Failure, Provenance Audit & Model Identifiability

When an autonomous closed-loop campaign stalls on poor assay signal or reports erratic replicate variance, a single scalar symptom—such as low optical absorbance—never uniquely identifies a physical root cause. Separating fluidic under-aspiration, clogged tips, plate-barcode swaps, and missing-channel zero imputation requires orthogonal sensing channels and strict model-identifiability reasoning.

## 1. Non-Identifiability of Scalar Optical Output

Suppose an optical plate reader records absorbance $A = 0.320\text{ AU}$ in a target well expected to yield $A_{\text{nom}} = 0.640\text{ AU}$ ($50\%$ drop). From $A$ alone, at least four structurally distinct mechanisms produce the **exact same** scalar reading:
1. **Partial tip clog or air bubble:** Delivered reagent volume dropped by $50\%$, reducing both solute mass and well pathlength $\ell$.
2. **Air-displacement leak / excessive dead volume:** Worn O-ring seal allowed ambient air leakage into $V_d$, short-aspirating the transfer.
3. **Barcode / plate-map permutation:** The gantry swapped destination Plate A with blank-buffer Plate B during a Petri-net lock race.
4. **Missing-channel zero imputation:** The plate reader timed out on half the replicate wells and a post-processing script imputed `0.0` before averaging!

Attempting to tune Bayesian-optimization acquisition weights or re-run the same plate without checking orthogonal channels cannot resolve which failure occurred.

## 2. Orthogonal Disambiguation Matrix

Breaking this degeneracy requires combining four independent diagnostic signals:

| Failure Mechanism | Pressure Waveform $I_p$ | Gravimetric Volume $V_{\text{grav}}$ | Barcode / Audit Hash | Well-Level Distribution |
| --- | --- | --- | --- | --- |
| **Partial tip clog** | Elevated peak $|p_{\min}|$ and slow decay | Drops below $V_{\text{asp}}$ | Valid match | Affected channel column drops |
| **Seal leak / air suction** | Collapsed $|p_{\min}| \ll \Delta P_{\text{nom}}$ | Drops below $V_{\text{asp}}$ | Valid match | Random or progressive drop |
| **Barcode / map swap** | Nominal $p(t)$ | Matches $V_{\text{asp}}$ | Plate ID / deck mismatch | Entire plate shifted |
| **Zero-imputation bug** | Nominal $p(t)$ | Matches $V_{\text{asp}}$ | Raw CSV blank, summary `0` | Bimodal cluster near $0$ |

## 3. Worked Numerical Discrimination Case: `SynthAudit-15`

In synthetic audit scenario `SynthAudit-15`, nominal well absorbance is $A_{\text{nom}} = 0.800\text{ AU}$ ($c = 100.0\ \mu\text{M}$, $\varepsilon = 16000\text{ M}^{-1}\text{cm}^{-1}$, $\ell = 0.500\text{ cm}$). Across four replicate wells on Plate 4, the automated pipeline reports a mean absorbance of $\bar{A} = 0.600\text{ AU}$ and triggers an out-of-control CUSUM alarm. Inspecting the raw records reveals:
- Wells B1–B3 give $A = [0.796,\ 0.804,\ 0.800]\text{ AU}$ ($\bar{A}_{1..3} = 0.800\text{ AU}$, $s = 0.0040\text{ AU}$, $\text{CV} = 0.50\%$).
- Well B4 has raw `absorbance_au = ""` (`evidence_status = "optical-channel-unrecorded"`) due to a reader shutter timeout, yet the summary table filled `0.000` for B4, pulling the 4-well average to $(0.796 + 0.804 + 0.800 + 0.000) / 4 = 0.600\text{ AU}$ and inflating SD to $0.400\text{ AU}$ ($\text{CV} = 66.7\%$).
- Meanwhile, pressure waveform integrals $I_p$ and gravimetric mass $m_{\text{app}}$ on all four transfers fall within $\pm 0.5\%$ of nominal Boyle predictions.

Because pressure and gravimetry are nominal while raw B4 is blank, the root cause is strictly **data-pipeline zero imputation**, not liquid-handling hardware failure. Preserving B4 as blank restores $\bar{A} = 0.800\text{ AU}$ and prevents the BO surrogate from mislabeling a healthy chemical condition as inactive.

## 4. Non-Operational Scope & Safety Boundaries

This cumulative case exercises deterministic engineering troubleshooting on synthetic models only. It provides no clinical diagnostic guidance, regulatory audit approval (FDA/GLP/GMP/21 CFR Part 11), physical robot safety certification, or commercial lab-automation deployment claims.
