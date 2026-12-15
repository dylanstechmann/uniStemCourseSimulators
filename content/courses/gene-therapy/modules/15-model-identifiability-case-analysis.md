# Case Analysis: Model Identifiability and Confounding in Synthetic Gene-Delivery Assays

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Structural Non-Uniqueness in Scalar Gene-Delivery Measurements

A recurring analytical pitfall in vector biology and genome editing is treating a single scalar assay readout as uniquely identifying an underlying mechanistic parameter pair. Across the models studied in this course, four canonical **identifiability degeneracies** recur:
1. **Bulk ddPCR VCN vs. Single-Cell Transduction Heterogeneity:** Bulk ddPCR measures only unconditional mean $\lambda = \text{VCN}_{\text{bulk}}$. Both a homogeneous Poisson culture at $\lambda = 1.20$ ($F_{\text{trans}} = 69.88\%$, $\text{VCN}_{\text{pos}} = 1.717$) and an overdispersed Negative Binomial culture with $\lambda = 1.20, r = 1.5$ ($F_{\text{trans}} = 57.56\%$, $\text{VCN}_{\text{pos}} = 2.085$) yield identical $\text{VCN}_{\text{bulk}} = 1.20$. Bulk ddPCR alone cannot distinguish uniform low-copy delivery from a subpopulation carrying dangerous multi-copy bursts.
2. **UV $A_{260}/A_{280}$ Ratio Confounding by Nucleic Acid Impurity:** A high $A_{260}/A_{280}$ ratio ($R_{\text{obs}} = 1.20$) is routinely interpreted as high full-capsid fraction ($f_{\text{full}} = 0.762$). However, trace unencapsidated host-cell DNA ($R_{\text{DNA}} \approx 1.80$) co-eluting with predominantly empty capsids ($f_{\text{full}} = 0.40$) can produce the exact same composite $A_{260}/A_{280} = 1.20$, inflating apparent purity unless verified orthogonally.
3. **Apparent Editing Efficiency Drop from Cytotoxicity vs. Low Nuclease Activity:** Observing $20\%$ edited alleles at $t = 48\text{ h}$ can reflect slow cleavage ($k_{\text{cut}} = 0.0046\text{ h}^{-1}$ with zero toxicity) OR rapid cleavage ($k_{\text{cut}} = 0.05\text{ h}^{-1}$) paired with selective apoptosis of edited/DSB-bearing cells.
4. **qPCR $\Delta C_q$ vs. Amplification Efficiency:** A $4$-cycle shift at $E = 0.85$ gives $1.85^4 = 11.71$-fold change, identical to a $3.55$-cycle shift at $E = 1.00$ ($2^{3.55} = 11.71$). Single-point $\Delta C_q$ without a measured standard-curve slope confounds template abundance with PCR efficiency.

## 2. Designing Orthogonal Perturbations to Break Degeneracies

Breaking each degeneracy requires an orthogonal measurement or perturbation that changes the two candidate mechanisms differentially:
- **Resolving Poisson vs. overdispersed VCN:** Measure the transduced cell fraction $F_{\text{trans}}$ independently (e.g., single-cell reporter flow cytometry or single-cell ddPCR) alongside bulk ddPCR $\lambda$, or titrate input $\text{MOI}$ across multiple dilutions ($F_{\text{trans}}(\text{MOI})$ tests whether $P(0) = e^{-\eta\text{MOI}}$ vs $(1 + \eta\text{MOI}/r)^{-r}$).
- **Resolving full capsids vs. free DNA impurity:** Treat an aliquot with nuclease (benzonase/DNase) prior to lysis or measure orthogonal sedimentation velocity / mass photometry (AUC) separating empty vs full capsid mass peaks ($3.74\text{ MDa}$ vs $5.19\text{ MDa}$) from free DNA.
- **Resolving cleavage rate vs. selective cell loss:** Track total viable cell count and unedited vs edited absolute allele counts over time (or pair Cas9 with a catalytic-dead dCas9 viability control) rather than relying solely on terminal edited allele fraction.

## 3. Worked Example: Breaking Bulk VCN and UV $A_{260}/A_{280}$ Degeneracies

Consider two synthetic cultures `C1` and `C2` both reporting identical bulk ddPCR $\lambda = 1.50\text{ copies/cell}$. `C1` follows a homogeneous Poisson distribution, whereas `C2` follows a Negative Binomial distribution with shape $r = 1.50$.

1. **Identical bulk metric:** Both report $\text{VCN}_{\text{bulk}} = 1.50\text{ copies/cell}$.
2. **Orthogonal single-cell reporter check ($F_{\text{trans}}$):**
   - For `C1` (Poisson): $P(0) = e^{-1.50} = 0.22313 \implies F_{\text{trans}} = 0.7769$ ($77.69\%$) and $\text{VCN}_{\text{pos}} = 1.50 / 0.7769 = 1.9308$.
   - For `C2` (Negative Binomial, $r = 1.50$): $P(0) = (1 + 1.50/1.50)^{-1.50} = 2.0^{-1.50} = 0.35355 \implies F_{\text{trans}} = 0.6464$ ($64.64\%$) and $\text{VCN}_{\text{pos}} = 1.50 / 0.6464 = 2.3204$.
   The $13.04$ percentage-point drop in $F_{\text{trans}}$ immediately breaks the bulk-VCN degeneracy and reveals that `C2` exceeds a $\text{VCN}_{\text{pos}} \le 2.00$ ceiling.
3. **MOI titration check:** Doubling input MOI to $\lambda = 3.00$ drops $P(0)$ in `C1` from $22.3\%$ to $4.98\%$ ($4.48\times$ reduction), whereas in `C2` $P(0) = (1 + 3.00/1.50)^{-1.50} = 3^{-1.50} = 19.25\%$ (only $1.84\times$ reduction), cleanly separating the two models.

## 4. Model Assumptions and Scope Boundaries

Orthogonal identifiability proofs establish mathematical distinguishability within idealized parametric models; real assays remain subject to fluorescence spillover, droplet rain, DNA extraction recovery variance, and biological reporter lag. All scenarios are purely synthetic analytical case studies; clinical trial biomarker qualification, patient selection, FDA/EMA regulatory submissions, and human dosing decisions are strictly excluded.
