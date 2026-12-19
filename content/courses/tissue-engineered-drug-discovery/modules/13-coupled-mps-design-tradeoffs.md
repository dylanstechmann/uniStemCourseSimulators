# Coupled Multi-Constraint MPS Design Trade-Offs: Oxygen, Shear, Sorption, and Throughput

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Competing Physical Constraints in a Single Microfluidic Chamber

Designing an engineered tissue assay requires satisfying hydrodynamic, mass-transport, material-partitioning, barrier-integrity, and statistical-throughput constraints simultaneously. Adjusting one engineering knob—such as perfusion flow rate $Q$, channel height $h$, hydrogel thickness $L$, or polymer material—typically improves one metric while degrading another:

1. **Flow rate $Q$ trade-off (shear vs. Peclet supply & dilution):** Increasing $Q$ raises convective oxygen delivery and reduces axial nutrient depletion ($\Delta C \propto Q^{-1}$), yet increases endothelial/parenchymal wall shear stress linearly ($\tau_w = 6\mu Q / (w h^2)$) and dilutes secreted biomarkers or transient metabolites in single-pass effluent.
2. **Channel height $h$ trade-off (shear vs. sorption ratio):** Doubling channel height $h$ at fixed $Q$ reduces wall shear stress by $4\times$ ($\tau_w \propto h^{-2}$) and reduces hydraulic resistance by $8\times$, while also increasing media volume $V_{\text{med}}$ and lowering $V_{\text{PDMS}}/V_{\text{med}}$; however, larger $h$ increases transverse diffusion time $t_D = h^2 / D$ and lowers the channel Peclet equilibration rate $\text{Gz}$.
3. **Hydrogel thickness $L$ trade-off (normoxia vs. signal mass):** Increasing 3D gel thickness $L$ raises total parenchymal cell count and assay signal amplitude ($\mu_p - \mu_n$), yet increases the oxygen Damkohler number quadratically ($\text{Da} \propto L^2$), risking midplane hypoxia when $\text{Da} > 1.00$.

## 2. Multi-Constraint Feasibility Envelopes

Evaluating a candidate chip across five simultaneous screening inequalities—$\tau_w \le \tau_{\max}$, $\text{Da} \le 1.00$, $f_{\text{free}} \ge 0.600$, $\text{TEER}_{\text{net}} \ge 250\ \Omega\cdot\text{cm}^2$, and $Z' \ge 0.500$—defines a bounded **operating envelope**. Decoupled levers resolve single-channel failures cleanly: switching from bulk PDMS to COC lowers $r_V$ and lifts $f_{\text{free}}$ without perturbing $\tau_w$ or $\text{Da}$, whereas widening channel width $w$ reduces $\tau_w$ without changing hydrogel thickness $L$ or $\text{Da}$.

## 3. Sensitivity Propagation Across Coupled Levers

Suppose a design decreases channel height $h$ by a factor of $2$ at constant volumetric flow $Q$ while keeping $w$, $L$, and $\mu$ unchanged. Wall shear stress jumps by $2^2 = 4\times$, hydraulic pressure drop jumps by $2^3 = 8\times$, while hydrogel Damkohler number $\text{Da}$ stays unchanged (assuming surface $C_0$ remains well-perfused). Recognizing which levers are tightly coupled versus orthogonal prevents trial-and-error redesigns.

## 4. Worked Example: Synthetic Coupled MPS Operating Envelope Check

Consider a synthetic liver–barrier MPS concept with $Q = 16.0\ \mu\text{L/min}$, $w = 500\ \mu\text{m}$, $h = 100\ \mu\text{m}$, $\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, hydrogel $L = 175\ \mu\text{m}$, $R_{\max} = 6.50 \times 10^{-3}\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$, $D_{\text{eff}} = 1.70 \times 10^{-9}\text{ m}^2/\text{s}$, $C_0 = 0.200\text{ mol}/\text{m}^3$, $K_{\text{PDMS}} = 1.20$, $r_V = 0.45$, $\text{TEER}_{\text{net}} = 340\ \Omega\cdot\text{cm}^2$, and $Z' = 0.680$:

1. **Wall shear stress:** $\tau_w = \frac{6(8.00 \times 10^{-4})(16.0 \times 10^{-9}/60)}{5.00 \times 10^{-4}(1.00 \times 10^{-4})^2} = 0.2560\text{ Pa} \le 0.500\text{ Pa}$.
2. **Hydrogel Damkohler number:** $\text{Da} = \frac{6.50 \times 10^{-3} (1.75 \times 10^{-4})^2}{1.70 \times 10^{-9} (0.200)} = 0.5855 \le 1.00$.
3. **PDMS free fraction:** $f_{\text{free}} = \frac{1}{1 + 1.20 \times 0.45} = 0.6494 \ge 0.600$.
All five feasibility bounds are satisfied simultaneously; if channel height $h$ were halved to $50\ \mu\text{m}$ at constant $Q$, $\tau_w$ would quadruple to $1.024\text{ Pa}$, violating the shear limit while leaving $\text{Da}$ and $f_{\text{free}}$ intact.

## 5. Model Assumptions and Scope Boundaries

Algebraic feasibility envelopes assume steady uniform perfusion, negligible bubble perturbation, and uncoupled control noise across batches. Satisfying five synthetic inequality thresholds establishes conceptual screening feasibility only and confers no clinical validation, human dosing guidance, or regulatory approval.
