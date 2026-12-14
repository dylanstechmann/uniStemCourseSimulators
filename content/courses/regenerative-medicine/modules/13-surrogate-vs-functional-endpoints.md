# Construct Verification & Surrogate-vs-Functional Endpoint Pitfalls

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Why Marker Expression Does Not Guarantee Tissue Function

A pervasive failure mode in regenerative construct evaluation is **surrogate-endpoint conflation**: treating an easily measured histological stain, fluorescence intensity, or bulk mRNA fold-change as proof of organ-level mechanical, barrier, or metabolic performance. A construct can express albumin mRNA without clearing solute, stain brightly for collagen I while having disordered uncrosslinked fibrils with low tensile modulus, or exhibit high viability dye fluorescence in an outer shell while hiding an anoxic core.

To evaluate construct verification rigorously, we distinguish **structural/molecular surrogates** ($S_{\text{mark}}$) from **functional physical endpoints** ($F_{\text{phys}}$) using sensitivity/specificity bounds, effective-barrier permeability, and assay-artifact normalization.

## 2. Apparent Barrier Permeability vs. Pinhole Defect Leakage

Consider an engineered epithelial or endothelial barrier layer grown on a porous support of area $A$ with target tight-junction permeability $P_{\text{intact}}$ ($\text{cm/s}$). Suppose a tiny unsealed pinhole or edge crack occupies area fraction $f_{\text{defect}} \ll 1$ with unobstructed convective/diffusive leak permeability $P_{\text{defect}} \gg P_{\text{intact}}$. By parallel conductance, apparent bulk permeability $P_{\text{app}}$ is:

$$P_{\text{app}} = (1 - f_{\text{defect}}) P_{\text{intact}} + f_{\text{defect}} P_{\text{defect}}.$$

Even a $1\%$ defect ($f_{\text{defect}} = 0.010$) where $P_{\text{defect}} = 500 P_{\text{intact}}$ raises apparent permeability by:

$$\frac{P_{\text{app}}}{P_{\text{intact}}} = 0.990 + 0.010 \times 500 = 5.99\times!$$

Meanwhile, immunofluorescence staining of ZO-1 tight-junction proteins across $99\%$ of the construct looks virtually indistinguishable from an intact monolayer. Similarly, trans-epithelial electrical resistance ($TEER$, in $\Omega\cdot\text{cm}^2$) adds in parallel conductance ($1 / TEER_{\text{app}} = (1 - f_{\text{defect}})/TEER_{\text{intact}} + f_{\text{defect}}/TEER_{\text{defect}}$), collapsing rapidly under tiny discontinuities.

## 3. Optical Sectioning & Bulk-Lysate Averaging Artifacts

Two common measurement artifacts distort construct quantification:
1. **Bulk-lysate dilution/averaging:** Suppose a construct of outer radius $R$ has a viable oxygenated shell ($f_{\text{viable}} = 1 - \xi^3$) expressing high metabolic enzyme activity $A_{\text{rim}}$ and a hypoxic/necrotic core ($\xi^3$) with zero activity. If an investigator normalizes enzyme output by total input DNA rather than viable cell fraction—or conversely measures only a surface biopsy—apparent specific activity shifts by factor $1 / (1 - \xi^3)$ or misses core necrosis entirely.
2. **Histological shrinkage & cross-sectional bias:** Fixation and dehydration shrink hydrated hydrogels non-uniformly by linear factor $s_L < 1$, shrinking apparent pore area by $s_L^2$ and inflating apparent cell density per unit cross-sectional area by $s_L^{-2}$. If linear shrinkage is $s_L = 0.80$, apparent 2D cell density rises by $1 / 0.64 = 1.5625\times$ ($+56.3\%$) purely from dehydration artifact!

## 4. Surrogate-to-Functional Diagnostic Reliability

If a surrogate marker test (e.g., gene-panel threshold) has sensitivity $\text{Se} = P(+ \mid \text{Func})$ and specificity $\text{Sp} = P(- \mid \neg \text{Func})$ across a synthetic library where true functional success base rate is $\pi_{\text{func}}$, Bayes' theorem gives the **positive predictive value** ($PPV$):

$$PPV = \frac{\text{Se}\,\pi_{\text{func}}}{\text{Se}\,\pi_{\text{func}} + (1 - \text{Sp})(1 - \pi_{\text{func}})}.$$

When the functional base rate is modest ($\pi_{\text{func}} = 0.15$) and specificity is imperfect ($\text{Sp} = 0.80$), even a sensitive marker ($\text{Se} = 0.90$) yields $PPV = \frac{0.135}{0.135 + 0.170} = 0.4426$—more than half of marker-positive constructs still fail functional mechanical or transport criteria!

## 5. Worked Example: Pinhole Leakage, Shrinkage Bias, and Predictive Value

1. **Pinhole permeability artifact:** A synthetic endothelial sheet has intact permeability $P_{\text{intact}} = 2.00 \times 10^{-6}\text{ cm/s}$ ($20.0\text{ nm/s}$) and defect leak $P_{\text{defect}} = 1.00 \times 10^{-3}\text{ cm/s}$ ($10000\text{ nm/s}$). With just $f_{\text{defect}} = 0.0050$ ($0.50\%$ unsealed edge area):
   $$P_{\text{app}} = 0.995(20.0) + 0.0050(10000) = 19.90 + 50.00 = 69.90\text{ nm/s},$$
   a $3.495\times$ inflation despite $99.5\%$ morphological coverage.
2. **Histological shrinkage inflation:** If fixation shrinks linear dimensions to $s_L = 0.750$ ($25\%$ linear shrinkage), a true 2D cell density of $450\text{ cells/mm}^2$ appears as $450 / (0.750^2) = 450 / 0.5625 = 800.0\text{ cells/mm}^2$.
3. **Bayesian surrogate PPV:** With true functional prevalence $\pi_{\text{func}} = 0.20$, marker sensitivity $\text{Se} = 0.90$, and specificity $\text{Sp} = 0.85$:
   $$PPV = \frac{0.90 \times 0.20}{0.90 \times 0.20 + 0.15 \times 0.80} = \frac{0.180}{0.180 + 0.120} = 0.600.$$

## 6. Model Boundaries

Parallel-leakage formulas neglect boundary-layer resistance in unstirred donor/receiver chambers, which can mask high $P_{\text{defect}}$ for rapidly diffusing tracers. Bayesian calculations assume fixed binary functional cutoffs and stationary prevalence across cohorts. No clinical diagnostic device thresholds, regulatory biomarker qualification, or patient selection criteria are implied.
