# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Cell-Culture Assays

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no clinical diagnostic rule or regulatory validation claim.

## 1. Why Single-Point Matches Are Non-Identifiable

Fitting a multi-parameter laboratory model to a single scalar endpoint guarantees **structural non-identifiability**: infinitely many distinct parameter pairs reproduce the exact same single observation while predicting divergent behavior under perturbation. Four common stem-cell laboratory degeneracies illustrate the danger:
1. **Endpoint growth vs. attachment lag:** At a single harvest time $t_f$, observed $\Delta\text{PDL} = (t_f - t_{\text{lag}})/t_d$ constrains only a line in $(t_d, t_{\text{lag}})$. A fast-dividing line suffering severe post-harvest lag can match the exact same $72\text{ h}$ harvest yield as a slower-dividing line with zero lag.
2. **Single-$\text{pH}$ buffering check:** Measuring $\text{pH} = 7.35$ once constrains only the ratio $[\text{HCO}_3^-]/(K_H p_{\text{CO}_2})$ rather than separating medium formulation error from incubator gas drift.
3. **Single-cooling-rate cryo survival:** Observing $R_{\text{thaw}}(B_0) = e^{-\alpha/B_0 - \beta B_0}$ at one rate $B_0$ specifies only the linear sum $\alpha/B_0 + \beta B_0$, masking whether failure under faster cooling stems from solution injury ($\alpha$) or IIF ($\beta$).
4. **Uncalibrated $\Delta\Delta C_q$ vs. subpopulation mixture:** Bulk RT-qPCR fold change cannot distinguish a uniform $50\%$ drop in per-cell *OCT4* transcription from a $50\%/50\%$ mixture of fully pluripotent and fully differentiated cells.

## 2. Designing Orthogonal Perturbation Probes

Breaking parameter degeneracy requires varying an independent experimental coordinate orthogonal to the degeneracy manifold:
- **Growth vs. lag:** Sample at least one intermediate time point $t_{\text{mid}}$ inside the exponential regime ($t_{\text{lag}} < t_{\text{mid}} < t_f$); the slope $\Delta\text{PDL}/\Delta t$ isolates $t_d$, while the intercept isolates $t_{\text{lag}}$.
- **Bicarbonate vs. $p_{\text{CO}_2}$:** Perturb gas setpoint $p_{\text{CO}_2}$ (or verify sealed media against calibrated $\text{CO}_2$ gas); comparing $\text{pH}$ across two known $p_{\text{CO}_2}$ pressures pins down $[\text{HCO}_3^-]$ directly.
- **Cryo $\alpha$ vs. $\beta$:** Measure $R_{\text{thaw}}$ across both slow ($B < B^*$) and rapid ($B > B^*$) rates; $\ln R_{\text{thaw}}$ versus $B$ separates the $1/B$ solution-effect slope from the linear $-\beta B$ IIF slope.
- **Bulk qPCR vs. single-cell heterogeneity:** Pair bulk RT-qPCR with singlet-gated flow cytometry to distinguish graded per-cell downregulation from bimodal lineage mixtures.

## 3. Worked Example: Quantitative Degeneracy Breaking

Compare two synthetic growth models calibrated to $\Delta\text{PDL}(72.0\text{ h}) = 3.00$ ($8.00\times$ expansion):
- **Hypothesis G1:** $t_d = 20.0\text{ h}$, $t_{\text{lag}} = 12.0\text{ h} \implies \Delta\text{PDL}(72) = (72 - 12)/20 = 3.00$.
- **Hypothesis G2:** $t_d = 24.0\text{ h}$, $t_{\text{lag}} = 0.0\text{ h} \implies \Delta\text{PDL}(72) = 72/24 = 3.00$.

Sampling earlier at $t = 36.0\text{ h}$ cleanly breaks the tie: G1 reaches $(36 - 12)/20 = 1.20\text{ PDL}$ ($2^{1.20} = 2.2974\times$), whereas G2 reaches $36/24 = 1.50\text{ PDL}$ ($2^{1.50} = 2.8284\times$), separating by $0.30\text{ PDL}$. Similarly, two cryo models—C1 ($\alpha=0.144, \beta=0.050$) and C2 ($\alpha=0.072, \beta=0.100$)—both predict $R_{\text{thaw}} = e^{-0.180} = 0.8353$ at $B = 1.20\text{ }^\circ\text{C/min}$, yet diverge sharply at $B = 3.00\text{ }^\circ\text{C/min}$ ($0.8204$ vs. $0.7233$).

## 4. Model Assumptions and Scope Boundaries

Even structurally identifiable synthetic models remain subject to measurement noise and unmodeled biological coupling. Distinguishing parameters mathematically does not constitute physical assay validation, biosafety approval, or clinical decision readiness.
