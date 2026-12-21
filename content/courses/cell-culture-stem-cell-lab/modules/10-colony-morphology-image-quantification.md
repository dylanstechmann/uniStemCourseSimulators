# Quantitative Colony Morphology Metrics, Differentiated-Area Fractions, and Edge-to-Core Scaling

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, manual colony-picking SOP, diagnostic image-classifier standard, GMP release rule, or clinical cell-quality criterion.

## 1. Conceptual Overview: Translating Phase-Contrast Morphology into Reproducible Geometry

Healthy feeder-free human pluripotent stem-cell (hPSC) colonies grow as tightly packed, phase-bright epithelial monolayers with crisp, smooth perimeters, whereas spontaneous differentiation manifests as flattened stromal outgrowths, ragged borders, or phase-dark multilayered centers. Relying on subjective verbal labels ("looks mostly clean") produces severe inter-operator drift across passages. Digital segmentation of phase-contrast micrographs replaces qualitative impressions with deterministic geometric descriptors—area, perimeter, circularity, rim fraction, and spatial sampling confidence.

This reading develops first-principles derivations for (1) the isoperimetric circularity quotient $C$ and exact perturbation sensitivity to jagged colony borders, (2) equivalent circular diameter $d_{\text{eq}}$ and residual differentiated-area mass balances, (3) annular edge-to-core differentiation scaling $f_{\text{rim}}$ and its geometric trade-off against oversized-colony hypoxia, and (4) multi-field microscopy sampling probabilities and minimum field-of-view (FOV) planning.

## 2. First-Principles Derivation: Isoperimetric Circularity and Border-Roughening Sensitivity

### 2.1 Isoperimetric Quotient and Equivalent Diameter

Given a segmented 2D colony mask of enclosed area $A$ and boundary arc length (perimeter) $P$, the classic Euclidean **isoperimetric inequality** states that among all simple closed planar curves of perimeter $P$, the circle maximizes enclosed area ($4\pi A \le P^2$). Forming the dimensionless ratio defines **isoperimetric circularity** $C$ alongside the area-equivalent circular diameter $d_{\text{eq}}$:

$$C = \frac{4\pi A}{P^2} \in (0, 1], \qquad A = \frac{\pi d_{\text{eq}}^2}{4} \implies d_{\text{eq}} = 2\sqrt{\frac{A}{\pi}}.$$

For an ideal circle of radius $R$, $A = \pi R^2$ and $P = 2\pi R$, giving $C = 1.000$. For a regular $n$-gon, $C_n = \frac{\pi / n}{\tan(\pi / n)}$ (for instance, a square has $C_4 = \pi / 4 = 0.7854$, whereas a $3:1$ elongated rectangle drops to $C = 3\pi / 16 = 0.5890$).

### 2.2 Perturbation Analysis of Border Roughening

Why does $C$ respond so sensitively to early spontaneous edge differentiation? Model a mildly perturbed circular colony whose boundary radius oscillates radially with small amplitude $\epsilon \ll R_0$ and angular mode number $k \ge 2$ (representing $k$ protruding lobes or spiky outgrowths):

$$r(\theta) = R_0 + \epsilon \cos(k\theta).$$

Evaluating enclosed area via polar integration gives

$$A = \frac{1}{2}\int_0^{2\pi} r(\theta)^2\,d\theta = \frac{1}{2}\int_0^{2\pi} \left(R_0^2 + 2 R_0 \epsilon \cos(k\theta) + \epsilon^2 \cos^2(k\theta)\right) d\theta = \pi R_0^2 \left(1 + \frac{\epsilon^2}{2 R_0^2}\right).$$

Evaluating perimeter arc length via $ds = \sqrt{r^2 + (dr/d\theta)^2}\,d\theta$ with $dr/d\theta = -k\epsilon\sin(k\theta)$ and expanding to second order in $k\epsilon / R_0 \ll 1$ gives

$$P = \int_0^{2\pi} \sqrt{r^2 + k^2 \epsilon^2 \sin^2(k\theta)}\,d\theta \approx 2\pi R_0 \left(1 + \frac{k^2 \epsilon^2}{4 R_0^2}\right).$$

Substituting both expansions into $C = 4\pi A / P^2$ reveals why high-frequency edge roughness crushes circularity:

$$C \approx \frac{1 + \frac{\epsilon^2}{2 R_0^2}}{\left(1 + \frac{k^2 \epsilon^2}{4 R_0^2}\right)^2} \approx 1 - \frac{(k^2 - 1)\,\epsilon^2}{2 R_0^2}.$$

Area barely shifts (scaling as $\epsilon^2 / R_0^2$), whereas perimeter lengthens in proportion to **$k^2 \epsilon^2 / R_0^2$**. Even tiny $5\%$ radial spikes ($\epsilon / R_0 = 0.05$) repeated $k = 12$ times around the border depress circularity by $\sim 18\%$, providing an early quantitative flag for edge differentiation before total colony area changes noticeably.

## 3. First-Principles Derivation: Residual Differentiated Area and Annular Rim Scaling

### 3.1 Conservation of Residual Differentiated Fraction

Suppose whole-well image segmentation identifies total colony area $A_{\text{tot}}$ containing an initial differentiated area $A_{\text{diff},0}$, and selective mechanical or enzymatic clean-up removes an area $A_{\text{rem}} \le A_{\text{diff},0}$. Area conservation sets the post-cleanup **residual differentiated fraction** strictly as

$$f_{\text{res}} = \frac{A_{\text{diff},0} - A_{\text{rem}}}{A_{\text{tot}}} \times 100\%.$$

Because $A_{\text{rem}} < A_{\text{diff},0}$ in realistic handling, selective scraping reduces but rarely zeros out differentiated cells; tracking $f_{\text{res}}$ longitudinally distinguishes static leftover patches from active regrowth driven by degraded matrix or depleted medium.

### 3.2 Annular Edge-to-Core Geometry

Because colony-edge cells lack surrounding E-cadherin neighbors and experience altered mechanical traction and BMP/TGF-$\beta$ ligand gradients, spontaneous differentiation frequently concentrates within an outer annular band of characteristic width $w$ around a circular colony of radius $R > w$. Subtracting the inner undifferentiated core disk of radius $R - w$ from total disk area yields the exact **annular rim area fraction**:

$$f_{\text{rim}} = \frac{\pi R^2 - \pi (R - w)^2}{\pi R^2} = 1 - \left(1 - \frac{w}{R}\right)^2 = \frac{2w}{R} - \frac{w^2}{R^2}.$$

In the thin-rim limit ($w \ll R$), $f_{\text{rim}} \approx 2 w / R$ scales inversely with colony radius $R$ (identical to a planar perimeter-to-area ratio $P/A = 2/R$). This creates a fundamental two-sided colony-size window: overly small colonies carry a large edge-exposed fraction ($f_{\text{rim}} \to 1$ as $R \to w$), whereas overly large, dense multilayered colonies encounter radial oxygen/nutrient transport gradients in their core.

## 4. First-Principles Derivation: Multi-Field Microscopy Sampling Error and FOV Planning

Manual phase-contrast inspection typically samples only a small subset of $m$ non-overlapping random fields of view (FOVs) across a large culture dish containing $M_{\text{tot}} \gg m$ total possible fields. Suppose a fraction $p_{\text{fov}} \in (0, 1)$ of fields across the dish contains at least one atypical differentiated patch. Under independent random sampling (well-approximated by binomial draws when $m \ll M_{\text{tot}}$), each individual FOV misses atypical regions with probability $1 - p_{\text{fov}}$, so inspecting $m$ independent fields fails to spot **any** atypical region with false-negative probability

$$P_{\text{miss}} = (1 - p_{\text{fov}})^m.$$

Inverting $P_{\text{miss}} \le \alpha_{\text{miss}}$ (for target detection confidence $1 - \alpha_{\text{miss}}$, such as $95\%$ where $\alpha_{\text{miss}} = 0.05$) yields the exact minimum number of random fields required:

$$m_{\text{req}} = \left\lceil \frac{\ln(\alpha_{\text{miss}})}{\ln(1 - p_{\text{fov}})} \right\rceil.$$

When $m$ becomes an appreciable fraction of a finite dish ($m / M_{\text{tot}} \gtrsim 0.10$), sampling without replacement follows the tighter hypergeometric distribution $P_{\text{miss,hyp}} = \binom{M_{\text{tot}} - K}{m} / \binom{M_{\text{tot}}}{m}$ (where $K = p_{\text{fov}} M_{\text{tot}}$ is the number of atypical fields), reaching $P_{\text{miss}} = 0$ only under automated whole-well stitched tiling ($m = M_{\text{tot}}$).

## 5. Quantitative Scaling and Regime Comparison

The table below evaluates annular rim scaling at fixed differentiation-band width $w = 90\text{ }\mu\text{m}$ across circular colony radii $R$ alongside independent-FOV detection planning at $95\%$ confidence ($\alpha_{\text{miss}} = 0.05$).

| Colony radius $R$ ($\mu\text{m}$) | Ratio $w / R$ | Exact rim fraction $f_{\text{rim}}$ | Thin-rim approx. $2w / R$ | Colony area $A$ ($\text{mm}^2$) | Atypical FOV prevalence $p_{\text{fov}}$ | $P_{\text{miss}}$ at $m = 5$ | $m_{\text{req}}$ ($95\%$ conf.) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $150$ | $0.600$ | $84.00\%$ | $120\%$ (invalid) | $0.0707$ | $0.05$ | $77.4\%$ | $59$ |
| $300$ | $0.300$ | $51.00\%$ | $60.0\%$ | $0.2827$ | $0.10$ | $59.0\%$ | $29$ |
| $600$ | $0.150$ | $27.75\%$ | $30.0\%$ | $1.131$ | $0.15$ | $44.4\%$ | $19$ |
| $1000$ | $0.090$ | $17.19\%$ | $18.0\%$ | $3.142$ | $0.25$ | $23.7\%$ | $11$ |
| $1500$ | $0.060$ | $11.64\%$ | $12.0\%$ | $7.069$ | $0.40$ | $7.78\%$ | $6$ |

Observe how sparse manual checking ($m = 5$ fields) still misses a $15\%$ atypical culture nearly half the time ($44.4\%$), requiring $19$ independent fields to guarantee $95\%$ detection.

## 6. Worked Example: Colony Geometry, Rim Fraction, and FOV Planning

1. **Circularity and equivalent diameter:** A segmented colony of area $A = 1.25\text{ mm}^2$ and perimeter $P = 4.50\text{ mm}$ has $C = \frac{4\pi(1.25)}{4.50^2} = 0.7757$ and $d_{\text{eq}} = 2\sqrt{1.25 / \pi} = 1.262\text{ mm}$.
2. **Residual differentiated fraction:** Removing $A_{\text{rem}} = 22.0\text{ mm}^2$ from $A_{\text{diff},0} = 28.0\text{ mm}^2$ across $A_{\text{tot}} = 320\text{ mm}^2$ leaves $6.0\text{ mm}^2$, giving $f_{\text{res}} = (6.0 / 320) \times 100\% = 1.875\%$.
3. **Annular rim scaling:** A $w = 90\text{ }\mu\text{m}$ edge band on an $R = 600\text{ }\mu\text{m}$ circular colony ($w/R = 0.150$) spans $f_{\text{rim}} = 1 - (1 - 0.150)^2 = 1 - 0.7225 = 27.75\%$ of total colony area.
4. **Multi-field sampling:** At $p_{\text{fov}} = 0.30$, inspecting $m = 5$ fields misses atypical regions with probability $0.70^5 = 16.81\%$. To guarantee $95\%$ detection ($\alpha_{\text{miss}} = 0.05$) when $p_{\text{fov}} = 0.15$, one needs $m_{\text{req}} = \lceil \ln(0.05) / \ln(0.85) \rceil = \lceil 18.43 \rceil = 19$ independent fields.

## 7. Model Breakdown and Experimental Confounders

Automated and manual morphology metrics suffer several well-known imaging and biological artifacts:
- **Pixel-staircase perimeter inflation (coastline paradox):** On discrete raster grids, raw boundary pixel counting overestimates diagonal lengths by up to $\sim 4/\pi \approx 1.27\times$ unless sub-pixel contour smoothing or standardized magnification is enforced; raw $C$ values cannot be compared across mismatched pixel sizes.
- **Colony coalescence:** Two healthy, undifferentiated circular colonies merging into a figure-eight dumbbell immediately drop $C$ sharply despite zero differentiation—requiring watershed splitting or convex-hull solidity metrics alongside $C$.
- **Spatial clustering and meniscus bias:** Spontaneous differentiation often clusters near well perimeters where liquid meniscus thickness and evaporation differ from well centers; random center-biased spot-checking severely underestimates dish-wide differentiation.
- **Morphology is not molecular proof:** Compact epithelial colonies can harbor silent aneuploidies, mycoplasma infection, or early transcriptional priming that phase-contrast geometry cannot detect.
- **Scope boundary:** All segmentation areas, rim widths, and FOV counts are synthetic conceptual teaching numbers. This reading provides no wet-lab microscopy SOP, colony-picking recipe, clinical imaging classifier, GMP inspection specification, or therapeutic cell-release criterion.
