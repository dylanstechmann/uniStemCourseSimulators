# Case Synthesis: Separating Genuine Pluripotency from Clonal and Transcriptional Artifacts

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. The Potency-vs.-Artifact Integration Problem

Across Modules 1–13, we built quantitative tools spanning Shannon lineage entropy, Galton–Watson branching, bistable gene-regulatory networks, CpG methylation memory, pathway flux, hematopoietic/crypt niches, YAP/TAZ mechanosensing, morphogen scaling, RNA velocity, CRISPR barcoding, aneuploid selective sweeps, and Bayesian assay verification. In realistic synthetic stem-cell datasets, however, **multiple artifacts can conspire simultaneously to mimic healthy pluripotency** when inspected through a single narrow readout.

Consider three classic multi-mechanism illusions that arise in stem-cell biology:
1. **Bulk Mixture Illusion:** A culture of two unipotent or lineage-biased clones displays high bulk lineage entropy $H(\bar{\mathbf{p}})$ despite zero single-clone multipotency ($H(\mathbf{p}_m) = 0$).
2. **Aneuploid Proliferative Masking:** A fast-growing aneuploid subclone ($\Delta r > 0$) boosts apparent colony yield and *OCT4*/*NANOG* bulk signal while steadily eroding euploid lineage competence and differentiating with skewed germ-layer bias.
3. **Marker-Positive Epigenetic Arrest:** Residual somatic DNA methylation ($M_n \gg M_\infty$) or X-chromosome erosion ($X_a X_e$) coexists with high surface/transcriptional marker expression, yielding a high false-positive rate unless challenged with orthogonal functional assays.

## 2. Quantitative Multi-Scale Audit Framework

To separate genuine potency from artifact in a synthetic clone report, an analyst must reconcile four orthogonal conservation and kinetic checks simultaneously:

- **Check A — Clonal vs. Bulk Entropy Decomposition:** Compare bulk entropy $H(\bar{\mathbf{p}})$ against weighted single-clone entropy $\bar{H}_{\text{clone}} = \sum_m w_m H(\mathbf{p}_m)$. Any large Jensen–Shannon excess $\Delta H_{\text{mix}} = H(\bar{\mathbf{p}}) - \bar{H}_{\text{clone}}$ indicates **clonal heterogeneity** rather than cell-intrinsic multipotency.
- **Check B — Branching Survival vs. Selective Sweep:** Check whether apparent bulk expansion ($\mu_{\text{app}} > 1$) reflects balanced euploid self-renewal ($p_{\text{eu}} > q_{\text{eu}}$) or a rising aneuploid fraction $f(t) = \left[1 + \frac{1-f_0}{f_0}e^{-\Delta r t}\right]^{-1}$. Notice that if wild-type euploid cells are homeostatic or subcritical ($p_{\text{eu}} \le q_{\text{eu}}$) while an aneuploid subclone sweeps at rate $\Delta r$, bulk cell counts still grow even as the euploid stem pool decays!
- **Check C — Epigenetic Memory Decay Budget:** Verify that division count $n$ is large enough relative to $(f_m - f_d)$ for $(f_m - f_d)^n$ to approach $M_\infty$, ensuring that residual somatic methylation does not skew lineage output.
- **Check D — Bayesian Assay Updating Under Non-Independence:** Compute posterior probability $\text{PPV}$ using orthogonal functional likelihood ratios $\text{LR}_+ = \text{Se} / (1 - \text{Sp})$, rejecting naive multiplication of correlated marker panels.

## 3. Worked Synthesis: Diagnosing Synthetic Line `SynthLine-14X` vs. `SynthLine-14Y`

Suppose two synthetic pluripotent-candidate lines present identical bulk *OCT4*/*SOX2* positivity and bulk three-germ-layer marker readout $\bar{\mathbf{p}} = (0.34, 0.33, 0.33, 0.00)$ ($H(\bar{\mathbf{p}}) = 1.585\text{ bits}$):

1. **Clonal decomposition of `SynthLine-14X`:** Single-cell barcoding resolves three equal subpopulations ($w_1 = w_2 = w_3 = 1/3$), each restricted to one germ layer ($\mathbf{p}_1 = (1, 0, 0, 0)$, $\mathbf{p}_2 = (0, 1, 0, 0)$, $\mathbf{p}_3 = (0, 0, 1, 0)$). Thus $\bar{H}_{\text{clone}} = 0.00\text{ bits}$ and $\Delta H_{\text{mix}} = 1.585\text{ bits}$ ($100\%$ mixture artifact!). Furthermore, an aneuploid subclone starting at $f_0 = 0.020$ with $\Delta r = 0.10\text{ d}^{-1}$ reaches $f(30.0\text{ d}) = \frac{1}{1 + 49 e^{-3.0}} = \frac{1}{1 + 2.4396} = 0.2907$ ($29.1\%$) at day 30.
2. **Clonal decomposition of `SynthLine-14Y`:** Every single clone samples $\mathbf{p}_m = (0.34, 0.33, 0.33, 0.00)$, giving $\bar{H}_{\text{clone}} = 1.585\text{ bits}$ ($\Delta H_{\text{mix}} = 0.00\text{ bits}$), euploid branching probabilities $p = 0.40, q = 0.20$ ($\pi_{\text{ext}} = 0.500$), and orthogonal functional test $\text{LR}_+ = 0.90 / 0.02 = 45.0$ from prior $\pi = 0.10$, updating $\text{PPV}$ from $0.10$ to $\frac{0.10(0.90)}{0.10(0.90) + 0.90(0.02)} = 0.8333$ ($83.3\%$).

Even though bulk marker expression and bulk entropy appeared identical ($1.585\text{ bits}$), clonal decomposition, sweep kinetics, and orthogonal Bayesian updating cleanly separate the mixture/aneuploid artifact (`SynthLine-14X`) from the genuinely multipotent synthetic model (`SynthLine-14Y`).

## 4. Non-Clinical and Non-Operational Scope Boundaries

All equations, synthetic cell lines, barcode counts, and Bayesian likelihood ratios in this synthesis are educational mathematical models. This course explicitly excludes theoretical human dosing, clinical cell-therapy trials, patient transplantation decisions, FDA/EMA regulatory qualification, GMP cell banking, commercial distribution, and wet-lab culture recipes. Passing any mathematical audit here demonstrates algebraic model consistency only—never biological safety or clinical efficacy.
