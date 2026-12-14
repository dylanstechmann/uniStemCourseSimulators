# Case Analysis: Causal Mechanism vs. Associative Confounding in Molecular Perturbation Audits

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with strictly non-clinical boundaries.

## 1. Why High Correlation in Perturbation Assays Does Not Prove Direct Causation

Molecular biology experiments routinely measure correlative signatures—co-expression of two transcripts across time points, ChIP-seq peak co-localization with a gene promoter, or steady-state RNA knockdown after siRNA/CRISPRi perturbation. Yet observational association alone leaves competing mechanistic models confounded:

1. **Direct regulation vs. shared upstream regulator (confounding fork $X \to A, X \to B$):** A strong positive Pearson correlation between TF $A$ mRNA and target gene $B$ mRNA across conditions can arise even when $A$ has zero causal effect on $B$, if an unobserved upstream factor $X$ (such as cell-cycle progression, metabolic stress, or a chromatin remodeler) drives both $A$ and $B$.
2. **Transcriptional repression vs. post-transcriptional NMD or mRNA destabilization:** Observing lower steady-state mRNA $m_{\text{ss}} = \alpha_m / \gamma_m$ after a perturbation cannot distinguish a $4\times$ drop in transcription initiation ($\alpha_m$) from a $4\times$ acceleration in mRNA decay ($\gamma_m$) without time-resolved nascent RNA labeling or decay-chase dynamics.
3. **Promoter ChIP occupancy vs. functional regulation:** A transcription factor can bind an accessible enhancer (producing a strong ChIP-seq enrichment ratio $E_w \gg 1$) purely opportunistically without contributing to Mediator recruitment or transcriptional burst frequency ($k_{\text{on}}$).
4. **Splicing rate change vs. isoform-specific NMD clearance:** Shifting steady-state exon-inclusion fraction $\Psi_{\text{ss}}$ can stem either from direct spliceosome modulation ($k_{\text{inc}}/k_{\text{skip}}$) or from altering NMD efficiency ($\gamma_S$) on a PTC-containing skipped isoform.
5. **Direct CRISPRi on-target block vs. off-target or global compositional TPM artifact:** Apparent downregulation in TPM can result from massive induction of another transcript shrinking the denominator $\sum_j (k_{j,s} / L_j)$, or from an off-target guide match in a high-concentration regime ($C \gg K_d(\text{off})$).

## 2. Discriminating Perturbation Logic: Orthogonal Counterfactual Controls

To separate direct causal mechanisms from associative or measurement artifacts, a rigorous perturbation audit tests **orthogonal interventional counterfactuals**:
- **Acute degradation / fast optogenetic or degron-like kinetic perturbation** ($\tau_{\text{pert}} \ll \tau_{\text{indirect}}$) separates primary transcriptional targets (whose nascent RNA shifts immediately) from secondary cascade targets (which shift only after intermediate proteins turn over).
- **Rescue / epistatic complementation** (expressing a guide-resistant synonymous mutant allele alongside CRISPRi/siRNA) tests whether a phenotype stems from on-target knockdown versus off-target sequence matches.
- **Nascent RNA vs. steady-state RNA comparison** separates synthesis ($\alpha_m$) from post-transcriptional decay ($\gamma_m$), while **DESeq2 size-factor normalization** (or spike-in calibration) protects against TPM compositional shifts.
- **Dual-reporter variance covariance** separates gene-specific intrinsic promoter switching from global extrinsic physiological state shifts.

## 3. Worked Example: Disentangling Competing Synthetic Perturbation Hypotheses

Suppose a synthetic perturbation study `SynthAudit-15A` yields two seemingly contradictory observations after introducing a synthetic perturbation $P$:
- **Observation 1:** Target gene `Locus-Z` shows a $5$-fold drop in RNA-seq TPM (from $250\text{ TPM}$ to $50\text{ TPM}$), yet DESeq2 median-of-ratios normalized counts stay unchanged ($1000$ vs. $1020$ normalized reads) because an induced stress gene expanded total library RPK $5$-fold.
- **Observation 2:** At `Locus-W`, steady-state mRNA drops $4$-fold (from $80$ to $20\text{ molecules}$), while nascent intron-spanning transcription rate remains constant ($\alpha_m = 8.0\text{ min}^{-1}$).

**Quantitative causal audit:**
1. For `Locus-Z`, calculating DESeq2 size-factor ratio $1020 / 1000 = 1.02$ refutes direct transcriptional repression; the $5$-fold TPM drop is purely a **compositional library-depth artifact** ($\sum_j \text{RPK}_j$ inflation).
2. For `Locus-W`, steady-state balance $\gamma_m = \alpha_m / m_{\text{ss}}$ implies that decay rate increased from $\gamma_{\text{ctrl}} = 8.0 / 80 = 0.100\text{ min}^{-1}$ ($t_{1/2} = 6.93\text{ min}$) to $\gamma_{\text{pert}} = 8.0 / 20 = 0.400\text{ min}^{-1}$ ($t_{1/2} = 1.73\text{ min}$). Because nascent synthesis $\alpha_m$ did not change, the causal mechanism is **post-transcriptional destabilization** (e.g., RISC/miRNA or NMD activation) rather than promoter repression!
3. If an investigator additionally checks a dual-reporter covariance shift ($\eta_{\text{ext}}^2$ rising from $0.04$ to $0.25$ while $\eta_{\text{int}}^2$ stays $0.03$), cell-cycle or global resource stress—not direct promoter-specific regulation—explains the correlated variance surge.

## 4. Scope Exclusions and Honest Limits

This case analysis teaches mechanistic versus associative causal reasoning in synthetic molecular perturbation models. It explicitly excludes clinical trial inference, diagnostic biomarker qualification, therapeutic target validation, human dosing, regulatory submission standards (FDA/EMA), and wet-lab perturbation protocols. All values and loci are synthetic instructional abstractions.
