# Case Analysis: Parameter Identifiability and Artifact Diagnostics in Synthetic MPS Models

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Non-Uniqueness and Degeneracy in Lumped Microphysiological Models

Matching a single macroscopic readout in a tissue-engineered assay rarely identifies underlying biological or transport parameters uniquely. Four canonical degeneracies arise across synthetic MPS data analysis:

1. **Apparent permeability vs. unstirred boundary layer and sorption ($P_{\text{cell}}$ vs. $P_{\text{UBL}}$ / $f_{\text{free}}$):** At a single flow rate and nominal dose, observing low receiver appearance $J / C_{\text{nom}}$ cannot distinguish tight cellular junctions ($P_{\text{cell}}$ small), a thick unstirred boundary layer ($P_{\text{UBL}}$ small), or hydrophobic PDMS sequestration ($f_{\text{free}}$ small). Varying flow rate $Q$ (which shrinks $\delta_{\text{UBL}}$ without changing intrinsic $P_{\text{cell}}$) and quantifying mass-balance recovery $R_{\text{MB}}$ across COC vs. PDMS breaks the degeneracy.
2. **TEER intact barrier vs. pinhole defect fraction ($\text{TEER}_{\text{intact}}$ vs. $f_{\text{gap}}$):** A single low-frequency resistance measurement of $200\ \Omega\cdot\text{cm}^2$ could represent a uniformly leaky monolayer ($\text{TEER}_{\text{intact}} = 200\ \Omega\cdot\text{cm}^2$, $f_{\text{gap}} = 0$) or a super-tight monolayer ($2000\ \Omega\cdot\text{cm}^2$) compromised by a $0.9\%$ uncovered edge defect ($f_{\text{gap}} = 0.009$, $R_{\text{gap}} = 2.0\ \Omega\cdot\text{cm}^2$). Pairing TEER with size-selective paracellular fluorescent tracers (e.g., $4\text{ kDa}$ vs. $70\text{ kDa}$ dextran) or spatial impedance mapping resolves the ambiguity.
3. **Well-stirred vs. parallel-tube extraction at low $\kappa$:** When $f_u CL_{\text{int}} \ll Q_H$, both models yield nearly identical $E_H$, rendering hydrodynamic mixing geometry unidentifiable. Increasing residence time (lowering $Q_H$ so $\kappa > 1$) amplifies $E_{H,\text{PT}} - E_{H,\text{WS}}$, enabling model discrimination.
4. **Apparent $EC_{50}$ vs. free-fraction shift:** A nominal $EC_{50,\text{nom}} = 10\ \mu\text{M}$ could stem from weak target affinity ($EC_{50,\text{true}} = 10\ \mu\text{M}$, $f_{\text{free}} = 1$) or high target affinity masked by $90\%$ sorption/protein binding ($EC_{50,\text{true}} = 1\ \mu\text{M}$, $f_{\text{free}} = 0.1$). Measuring $EC_{50,\text{nom}}$ across two distinct $r_V$ or albumin concentrations separates true potency from partitioning artifacts.

## 2. Diagnostic Signatures in Synthetic Datasets

When auditing synthetic traces (`labs/mps-assay-traces.csv`), apply strict diagnostic rules:
- **Nominal vs. free normalization mismatch:** Check mass-balance recovery and $f_{\text{free}}$ whenever $P_{\text{app}}$ shifts between PDMS and COC runs for lipophilic compounds.
- **Unrecorded sensor channels:** Blank TEER entries must remain explicitly flagged as unrecorded rather than coerced to $0\ \Omega\cdot\text{cm}^2$.
- **Correlated device batches:** Sequential runs sharing chip geometry and blank resistance belong to correlated batches, not independent replicates.

## 3. Worked Example: Breaking Two Parameter Degeneracies

Suppose two competing liver-chip models yield the exact same observed extraction ratio $E_H = 0.600$ at $Q_H = 20.0\ \mu\text{L/min}$:
- **Model M1 (Well-stirred):** requires $\kappa_1 = \frac{E_H}{1 - E_H} = 1.50$, i.e., $f_u CL_{\text{int},1} = 30.0\ \mu\text{L/min}$.
- **Model M2 (Parallel-tube):** requires $\kappa_2 = -\ln(1 - E_H) = -\ln(0.400) = 0.9163$, i.e., $f_u CL_{\text{int},2} = 18.33\ \mu\text{L/min}$.

At $Q_H = 20.0\ \mu\text{L/min}$, both predict $E_H = 0.600$ identically! Halving flow rate to $Q_H' = 10.0\ \mu\text{L/min}$ doubles $\kappa$ to $\kappa_1' = 3.00$ and $\kappa_2' = 1.8326$:
- **Model M1 predicts:** $E_{H,1}' = \frac{3.00}{1 + 3.00} = 0.7500$ ($F_{H,1}' = 0.2500$).
- **Model M2 predicts:** $E_{H,2}' = 1 - e^{-1.8326} = 0.8400$ ($F_{H,2}' = 0.1600$).

Perturbing flow $Q_H$ separates M1 and M2 by $9.0$ percentage points in extraction ($56\%$ difference in escape fraction $F_H$).

Similarly, if two compound-response fits match $EC_{50,\text{nom}} = 8.00\ \mu\text{M}$ at $r_V = 2.0$, repeating the assay in a low-sorption COC chip ($r_V = 0.10$) leaves hydrophilic low-sorption $EC_{50,\text{nom}}$ unchanged while collapsing hydrophobic $K_{\text{PDMS}} = 4.5$ apparent potency from $8.00\ \mu\text{M}$ down to $0.800 \times 1.45 = 1.160\ \mu\text{M}$.

## 4. Scope Exclusions and Honest Limits

This case analysis addresses mathematical parameter identifiability and artifact separation in synthetic microphysiological equations. It establishes no clinical trial criteria, human dosing guidance, FDA/EMA regulatory qualification, or commercial assay validation.
