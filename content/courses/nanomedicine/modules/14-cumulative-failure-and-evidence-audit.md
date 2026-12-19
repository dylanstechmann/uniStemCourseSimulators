# Module 14: Cumulative Failure & Evidence Audit — Batch Heterogeneity, Corona Masking & Non-Clinical Limits

**Scope notice:** This module audits synthetic failure cascades and experimental evidence gaps. It does not assess clinical safety, regulatory compliance, GMP release criteria, or therapeutic efficacy.

## Learning objectives

1. Quantify how upstream metrology defects (high PDI, aggregate skew, unrecovered mass) compound downstream biological transport bottlenecks.
2. Perform a sensitivity audit identifying which uncertain kinetic or corona parameter dominates uncertainty in net cytosolic delivery Y_net.
3. State explicit evidence boundaries separating synthetic continuum model validation from preclinical, manufacturing, and clinical claims.

## Compounding failure cascades in nanomedicine

Nanomedicine pipelines frequently fail not because a single idealized equation is wrong, but because small independent losses compound multiplicatively across stages while metrology averages mask tail populations. Consider an engineered carrier batch whose nominal specification calls for d_z = 80 nm, PDI ≤ 0.10, brush PEG ratio D/R_F = 0.45, burst f_burst ≤ 0.10, and escape yield Y_esc = 0.25. Suppose four seemingly modest deviations occur simultaneously:
1. **Batch aggregation tail:** A small 0.2% number fraction of 300 nm aggregates drives PDI to 0.38 and diverts 30% of payload mass into oversized particles rapidly cleared by the MPS (dropping effective f_circ from 0.60 to 0.42).
2. **Surface PEG defect & Vroman corona:** Uneven grafting leaves patches in the mushroom regime, shifting f_exposed from 0.85 to 0.35.
3. **Unwashed surface drug:** Burst release jumps from f_burst = 0.10 to f_burst = 0.35.
4. **Suboptimal endosomal acidification:** pKa mismatch drops Y_esc from 0.25 to 0.08.

With f_extr = 0.50 unchanged, nominal net yield was 0.90 × 0.60 × 0.50 × 0.85 × 0.25 = 0.0574 (5.74%). After the four modest shifts, actual yield collapses to 0.65 × 0.42 × 0.50 × 0.35 × 0.08 = 0.00382 (0.38%)—a **15-fold collapse**! Yet bulk UV-vis drug assay alone might still read 80% encapsulation efficiency, and bulk fluorescence cell uptake might still appear high.

## Sensitivity and evidence-gap auditing

When auditing a synthetic delivery dossier, separate three classes of claims:
- **Mathematically verified within the stated model:** e.g., checking whether A/α + B/β matches reported AUC, whether D = σ^(−1/2) places chains in the brush regime, and whether MBR closes within 5%.
- **Model-sensitive but unmeasured:** e.g., corona ligand exposure f_exposed measured only in protein-free buffer rather than complex serum, or endosomal escape inferred from bulk cellular fluorescence rather than functional cytosolic reporter assays.
- **Strictly out-of-scope:** any inference from synthetic preclinical mass balance to human pharmacokinetics, Phase I starting dose, FDA/EMA regulatory equivalence, GMP batch-release limits, or commercial viability.

## Common mistakes

- Attributing a 15-fold delivery failure to a single variable when four moderate upstream/downstream losses multiplied together.
- Treating buffer-only colloidal stability (low salt, protein-free) as evidence against Vroman corona masking.
- Allowing unvalidated or blank instrument fields to be interpolated or zero-filled in audit summaries.

## Comparator link

Compare systems failure auditing and biomaterials-tissue evidence limits with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/) and [MIT OCW 20.441J](https://ocw.mit.edu/courses/20-441j-biomaterials-tissue-interactions-fall-2009/pages/syllabus/).
