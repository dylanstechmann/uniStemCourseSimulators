# Cumulative Quantitative Synthesis: End-to-End Vector Mass Balance, Editing Partition, and Assay Power

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Chaining Delivery, Persistence, Editing, and Measurement Models

Real quantitative analysis of gene-delivery experiments rarely relies on a single isolated formula; instead, outputs from upstream biophysical modules propagate directly into downstream cellular kinetics and analytical readouts. Consider an integrated synthetic chain connecting five domains:
1. **Capsid purity & effective genome dose:** Given total capsid particle titer $C_{\text{tot}}$ and full-capsid fraction $f_{\text{full}}$ (from UV $A_{260}/A_{280}$), physical vector genome concentration is $C_{\text{vg}} = f_{\text{full}}\,C_{\text{tot}}$. Simultaneously, neutralizing antibody binding at serum dilution $D$ with $D_{50}$ leaves only $f_{\text{free}} = D/(D + D_{50})$ of input particles functional.
2. **Transduction & copy-number partition:** Effective productive MOI becomes $\lambda_{\text{eff}} = \text{MOI}_{\text{vg}}\,f_{\text{free}}\,\eta_{\text{trans}}$, yielding transduced fraction $F_{\text{trans}} = 1 - e^{-\lambda_{\text{eff}}}$ and conditional copy number $\text{VCN}_{\text{pos}} = \lambda_{\text{eff}}/F_{\text{trans}}$.
3. **Intracellular persistence vs. mitotic dilution:** In dividing cells with doubling time $t_{\text{div}}$ ($\mu = \ln 2 / t_{\text{div}}$), episomal templates decay at rate $k_{\text{deg}} + \mu$, whereas integrated cassettes or permanent genomic edits (e.g., Cas9 HDR/NHEJ or base editing) persist across daughter divisions.
4. **Editing outcome yield:** Over window $T$, total edited fraction among transduced cells is $1 - e^{-k_{\text{cut}} T}$, split into desired HDR fraction $f_{\text{HDR}}$ and indel fraction $1 - f_{\text{HDR}}$; population-wide desired HDR allele fraction is therefore $F_{\text{trans}}\cdot f_{\text{HDR}}\,(1 - e^{-k_{\text{cut}} T})$ when transduction gates RNP expression.
5. **Assay verification & error propagation:** Duplex ddPCR confirms bulk copy number $\text{VCN} = 2\,\hat{\lambda}_{\text{vec}}/\hat{\lambda}_{\text{ref}}$ while UMI-collapsed NGS bounds rare off-target events via $p_{\text{upper},95} = 1 - \alpha^{1/n_{\text{UMI}}}$.

## 2. Asymptotic Limiting Checks and Conservation Audits

Every multi-stage calculation should be tested against physical limiting cases before trusting numerical outputs:
- **Zero-MOI / dilute limit ($\lambda_{\text{eff}} \to 0$):** $F_{\text{trans}} \approx \lambda_{\text{eff}}$ and $\text{VCN}_{\text{pos}} \to 1 + \lambda_{\text{eff}}/2 \to 1$.
- **High-MOI saturation ($\lambda_{\text{eff}} \to \infty$):** $F_{\text{trans}} \to 1$ while $\text{VCN}_{\text{pos}} \sim \lambda_{\text{eff}}$ grows linearly without bound.
- **Zero-antibody limit ($D \gg D_{50}$):** $f_{\text{free}} \to 1$; high-antibody limit ($D \ll D_{50}$): $f_{\text{free}} \approx D/D_{50}$.
- **Pure empty/full UV bounds:** $R_{\text{obs}} \to R_E \implies f_{\text{full}} \to 0$; $R_{\text{obs}} \to R_F \implies f_{\text{full}} \to 1$.
- **Zero-background NGS limit ($X = 0$):** $p_{\text{upper},95} \approx 3/n_{\text{UMI}}$ scales inversely with independent UMI families, never with raw PCR duplicates.

## 3. Worked Example: End-to-End Synthetic Chain Audit

Suppose a synthetic capsid lot has $C_{\text{tot}} = 2.00 \times 10^{12}\text{ capsids/mL}$, UV ratio $R_{\text{obs}} = 1.230$ ($R_E = 0.600$, $R_F = 1.350$, $\alpha = 1.250$), $\text{MOI}_{\text{vg}} = 200$, $\eta_{\text{trans}} = 0.0080$, antibody dilution $D = 120$ with $D_{50} = 40$, editing rate $k_{\text{cut}} = 0.10\text{ h}^{-1}$ over $T = 20.0\text{ h}$ with $f_{\text{HDR}} = 0.25$, and post-edit UMI depth $n_{\text{UMI}} = 3000$ showing $0$ off-target reads.

1. **Full-capsid purity and genome titer:**
   $$f_{\text{full}} = \frac{1.230 - 0.600}{0.630 + 1.250(0.120)} = \frac{0.630}{0.780} = 0.8077, \qquad C_{\text{vg}} = 0.8077 \times 2.00 \times 10^{12} = 1.615 \times 10^{12}\text{ vg/mL}.$$
2. **Antibody-attenuated transduction:**
   $$f_{\text{free}} = \frac{120}{120 + 40} = 0.750, \qquad \lambda_{\text{eff}} = 200 \times 0.750 \times 0.0080 = 1.200,$$
   giving $F_{\text{trans}} = 1 - e^{-1.200} = 0.6988$ and $\text{VCN}_{\text{pos}} = 1.200 / 0.6988 = 1.7172$.
3. **Population-wide HDR fraction and $95\%$ off-target bound:**
   $$f_{\text{edited}} = 1 - e^{-0.10 \times 20.0} = 1 - e^{-2.00} = 0.8647, \qquad \text{HDR}_{\text{pop}} = 0.6988 \times 0.25 \times 0.8647 = 0.1511\quad (15.11\%).$$
   At $n_{\text{UMI}} = 3000$ with $0$ variant reads, $p_{\text{upper},95} = 1 - 0.05^{1/3000} = 9.981 \times 10^{-4}$ ($< 0.10\%$).

## 4. Model Assumptions and Scope Boundaries

Chaining deterministic means ignores cell-to-cell variance in $C_{\text{vg}}$ delivery, RNP expression delay, and HDR cell-cycle coupling; full stochastic modeling would integrate over the Poisson distribution of vector copy number rather than multiplying population averages. All parameters are synthetic instructional constructs; clinical translation, human dosing, regulatory submission metrics, and laboratory manufacturing protocols are strictly excluded.
