# Organoid Scaling, Self-Organization & Necrotic-Core Boundaries

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Self-Organization Meets Geometric Transport Scaling

Organoids—3D multicellular assemblies derived from pluripotent or tissue-resident progenitors—recapitulate local epithelial folding, lumen polarity, and multi-lineage spatial patterning via self-organizing reaction–diffusion and cell-sorting mechanisms. Yet the very 3D geometry that enables emergent morphogenesis imposes a sharp physical scaling barrier: as an organoid grows in outer radius $R(t)$, metabolic oxygen demand scales with volume ($\propto R^3$) whereas diffusive nutrient import scales only with outer surface area ($\propto R^2$). Beyond a solid-sphere critical radius $R_{\text{crit}}$, an inner **hypoxic/necrotic core** of radius $r_n$ (also written $R_{\text{nec}}$) forms, distorting lineage trajectories and releasing inflammatory damage signals.

## First-Principles Derivation

### A. Two-Zone Spherical Organoid Diffusion Model

Consider a spherically symmetric organoid of outer radius $R > R_{\text{crit}}$ suspended in well-mixed oxygenated medium at surface concentration $C_0$, with effective tissue oxygen diffusivity $D$ (also denoted $D_{O_2}$). Partition the sphere into two concentric zones separated by an initially unknown free boundary $r = r_n \in (0, R)$:
1. **Outer viable metabolizing rim ($r_n \le r \le R$):** Cells respire uniformly at zero-order volumetric rate $Q > 0$, maintaining $C(r) \ge C_{\text{crit}}$.
2. **Inner hypoxic/necrotic core ($0 \le r \le r_n$):** Cells have ceased oxidative consumption ($Q = 0$) and oxygen remains pinned at $C(r) = C_{\text{crit}}$.

In the outer viable shell ($r_n \le r \le R$), steady spherical oxygen conservation obeys:

$$\frac{D}{r^2} \frac{d}{dr}\!\left(r^2 \frac{dC}{dr}\right) = Q.$$

Because the free boundary $r_n$ is unknown, three boundary conditions are required to solve the second-order ODE and determine $r_n$ simultaneously:

$$C(R) = C_0, \qquad C(r_n) = C_{\text{crit}}, \qquad \left.\frac{dC}{dr}\right|_{r = r_n} = 0.$$

The third condition enforces continuity of diffusive flux across $r = r_n$: since zero oxygen is consumed inside $r < r_n$, zero net diffusive flux can enter the dead core!

### B. Exact Double Integration and Cubic Shell-Thickness Relationship

Multiply the governing ODE by $r^2 / D$ and integrate once with respect to $r$:

$$r^2 \frac{dC}{dr} = \frac{Q}{3 D} r^3 + A_1.$$

Apply the zero-flux inner boundary condition $\left.\frac{dC}{dr}\right|_{r = r_n} = 0$:

$$0 = \frac{Q}{3 D} r_n^3 + A_1 \implies A_1 = -\frac{Q r_n^3}{3 D}.$$

Divide through by $r^2$ to isolate the radial oxygen gradient across the viable shell:

$$\frac{dC}{dr} = \frac{Q}{3 D} \left(r - \frac{r_n^3}{r^2}\right).$$

Integrate a second time from the necrotic interface $r_n$ (where $C(r_n) = C_{\text{crit}}$) to an arbitrary radius $r \in [r_n, R]$:

$$C(r) - C_{\text{crit}} = \frac{Q}{3 D} \int_{r_n}^{r} \left(u - \frac{r_n^3}{u^2}\right) du = \frac{Q}{3 D} \left[\frac{r^2 - r_n^2}{2} + r_n^3 \left(\frac{1}{r} - \frac{1}{r_n}\right)\right].$$

Combine the $-r_n^2 / 2$ and $-r_n^2$ terms cleanly over a common denominator of $6 D$:

$$C(r) - C_{\text{crit}} = \frac{Q}{6 D} \left(r^2 - 3 r_n^2 + \frac{2 r_n^3}{r}\right).$$

Now evaluate this exact concentration profile at the outer organoid surface $r = R$ where $C(R) = C_0$:

$$C_0 - C_{\text{crit}} = \frac{Q R^2}{6 D} \left[1 - 3\left(\frac{r_n}{R}\right)^2 + 2\left(\frac{r_n}{R}\right)^3\right].$$

Dividing both sides by $\frac{Q R^2}{6 D}$ establishes the exact **two-zone spherical organoid cubic equation**:

$$1 - 3\left(\frac{r_n}{R}\right)^2 + 2\left(\frac{r_n}{R}\right)^3 = \frac{6 D (C_0 - C_{\text{crit}})}{Q R^2}.$$

Recalling the solid-sphere critical radius $R_{\text{crit}} = \sqrt{6 D (C_0 - C_{\text{crit}}) / Q}$ (from setting $r_n = 0$) and defining normalized necrotic radius $\xi = r_n / R \in [0, 1)$, the cubic reads compactly:

$$1 - 3\xi^2 + 2\xi^3 = \left(\frac{R_{\text{crit}}}{R}\right)^2, \qquad f_{\text{viable}} = 1 - \xi^3.$$

### C. Viable Rim Thickness Collapse from $R_{\text{crit}}$ to Planar Limit $L_{\max}$

Factor the left-hand cubic explicitly in terms of the dimensionless viable rim thickness $\delta = h_{\text{rim}} / R = 1 - \xi$ (where $h_{\text{rim}} = R - r_n$):

$$1 - 3\xi^2 + 2\xi^3 = (1 - \xi)^2 (1 + 2\xi) = \left(\frac{h_{\text{rim}}}{R}\right)^2 \left(3 - 2\frac{h_{\text{rim}}}{R}\right) = \left(\frac{R_{\text{crit}}}{R}\right)^2.$$

Multiplying through by $R^2$ reveals the exact scaling law for viable shell thickness $h_{\text{rim}}$:

$$h_{\text{rim}}^2 \left(3 - \frac{2 h_{\text{rim}}}{R}\right) = R_{\text{crit}}^2 = 3 L_{\max}^2.$$

Inspect both geometric extremes:
1. **Threshold onset ($R = R_{\text{crit}}$):** $h_{\text{rim}} = R_{\text{crit}}$ (no dead core; factor $3 - 2 = 1$).
2. **Large-organoid limit ($R \gg R_{\text{crit}}$, so $h_{\text{rim}} / R \to 0$):** $3 h_{\text{rim}}^2 \to 3 L_{\max}^2 \implies h_{\text{rim}} \to L_{\max} = R_{\text{crit}} / \sqrt{3} \approx 0.5774\,R_{\text{crit}}$!

This proves algebraically a counterintuitive organoid paradox: **as an oversized organoid grows larger, its viable outer rim thickness $h_{\text{rim}}$ shrinks strictly below $R_{\text{crit}}$** and approaches the flat planar slab limit $L_{\max}$ because flattening surface curvature eliminates 3D radial flux focusing! For example, at $R = 2 R_{\text{crit}}$, $(R_{\text{crit}}/R)^2 = 0.25$, yielding $\xi \approx 0.6736$ and $h_{\text{rim}} = 0.3264 R = 0.6528 R_{\text{crit}}$—already losing a third of its initial radial penetration depth.

## 3. Turing Morphogen Wavelength vs. Organoid Diameter

Self-organizing patterning (crypt–villus spacing, cortical layering, or branching morphogenesis) relies on activator–inhibitor reaction–diffusion motifs (Gierer–Meinhardt / Turing systems) whose pattern wavelength $\lambda_{\text{pat}}$ scales with inhibitor decay length $\sim \sqrt{D_{\text{inh}} / k_{\text{inh}}}$. Sustaining at least one pattern domain requires $R \gtrsim \lambda_{\text{pat}} / 2$, while avoiding a necrotic core requires $R \le R_{\text{crit}}$, defining the **patterning–viability window**:

$$\frac{\lambda_{\text{pat}}}{2} \lesssim R \le R_{\text{crit}}.$$

Whenever $\lambda_{\text{pat}} / 2 > R_{\text{crit}}$, avascular organoids cannot simultaneously pattern and remain core-viable—motivating internal vascularization or perfused microchannels spaced at $S_{\text{ch}} \le 2 L_{\max}$.

## Quantitative Scaling & Regime Comparison

| Organoid Size / Architecture Regime | Dimensionless Ratio | Governing Relation | Viable Rim & Core Fraction | Engineering Intervention |
| --- | --- | --- | --- | --- |
| Sub-critical solid spheroid | $R \le R_{\text{crit}}$ | $\xi = 0$, $C(0) \ge C_{\text{crit}}$ | $h_{\text{rim}} = R$, $f_{\text{viable}} = 1.00$ | No perfusion needed; check $R \ge \lambda_{\text{pat}}/2$ |
| Moderate necrosis onset | $R = \sqrt{2}\,R_{\text{crit}}$ | $(R_{\text{crit}}/R)^2 = 0.500 \implies \xi = 0.500$ | $h_{\text{rim}} = 0.707\,R_{\text{crit}}$, $f_{\text{viable}} = 0.875$ | Mild stirring or higher $C_0$ restores core |
| Deeply necrotic oversized spheroid | $R = 2 R_{\text{crit}}$ | $(R_{\text{crit}}/R)^2 = 0.250 \implies \xi = 0.674$ | $h_{\text{rim}} = 0.653\,R_{\text{crit}}$, $f_{\text{viable}} = 0.694$ | Internal vascularization or air–liquid interface required |
| Asymptotic macro-assembloid | $R \gg R_{\text{crit}}$ | $h_{\text{rim}} \to L_{\max} = R_{\text{crit}} / \sqrt{3}$ | $f_{\text{viable}} \approx 3 L_{\max} / R \to 0$ | Perfusable microchannel array spaced $\le 2 L_{\max}$ |
| Patterning–viability conflict | $\lambda_{\text{pat}} / 2 > R_{\text{crit}}$ | Empty window $[\lambda_{\text{pat}}/2, R_{\text{crit}}]$ | Cannot pattern without inner hypoxia | Hollow cystic lumen geometry or perfused microfluidic core |

## 4. Worked Example: Necrotic Core Fraction and Perfusion Channel Spacing

Consider a synthetic hepatic organoid model with $D = 1800\ \mu\text{m}^2/\text{s}$, $C_0 = 0.200\text{ mol/m}^3$, $C_{\text{crit}} = 0.020\text{ mol/m}^3$, and $Q = 0.020\text{ mol}/(\text{m}^3\cdot\text{s})$.

1. **Critical radius:**
   $$R_{\text{crit}} = \sqrt{\frac{6 \times 1800 \times (0.200 - 0.020)}{0.020}} = \sqrt{97200} = 311.8\ \mu\text{m} \qquad \left(L_{\max} = \frac{311.8}{\sqrt{3}} = 180.0\ \mu\text{m}\right).$$
2. **Oversized organoid necrotic fraction:** At $R = 440.9\ \mu\text{m}$, $(R_{\text{crit}} / R)^2 = 97200 / 194400 = 0.500$. Solving $1 - 3\xi^2 + 2\xi^3 = 0.500$ gives exact root $\xi = 0.500$ ($1 - 0.750 + 0.250 = 0.500$):
   - Necrotic core radius: $r_n = 0.500 \times 440.9 = 220.4\ \mu\text{m}$.
   - Viable rim thickness: $h_{\text{rim}} = 440.9 - 220.4 = 220.4\ \mu\text{m}$ (strictly between $L_{\max} = 180.0\ \mu\text{m}$ and $R_{\text{crit}} = 311.8\ \mu\text{m}$).
   - Viable volume fraction: $f_{\text{viable}} = 1 - (0.500)^3 = 0.875$ ($87.5\%$).
3. **Channel spacing bound:** Perforating a large assembloid with parallel perfused microchannels requires inter-wall spacing $S_{\text{ch}} \le 2 L_{\max} = 360.0\ \mu\text{m}$.

## Model Breakdown & Experimental Confounders

1. **Hollow cystic lumens and fluid-pumping inflation:** Intestinal, hepatic ductal, and kidney organoids frequently form central fluid-filled epithelial lumens rather than solid cell spheres. Because an acellular lumen consumes zero oxygen, a hollow cyst of radius $R > R_{\text{crit}}$ with wall thickness $h_{\text{wall}} < L_{\max}$ remains $100\%$ viable—invalidating solid-sphere necrotic predictions if lumen architecture is ignored.
2. **External Matrigel dome and static boundary layers:** Embedding organoids inside millimeter-thick extracellular-matrix domes introduces an additional outer diffusion resistance ($C_{\text{surf}} < C_{\text{bulk}}$), causing core necrosis at smaller radii than bare-suspension $R_{\text{crit}}$ predicts.
3. **Quiescent hypoxic shell and HIF-1$\alpha$ glycolytic shift:** Between the fully normoxic outer rim and the dead core sits a living, metabolically down-regulated hypoxic ring where cells survive at reduced $Q$ via glycolysis while acidifying the core with lactate—creating a three-zone rather than sharp two-zone boundary.
4. **Clearing and whole-mount imaging attenuation:** Confocal fluorescence microscopy scatters deeply beyond $\sim 100\text{–}150\ \mu\text{m}$ in opaque spheroids, producing dark centers that falsely resemble necrotic cores unless tissue optical clearing or physical cryosectioning confirms cell death.
5. **Non-clinical scope boundary:** All organoid transport radii, cubic solutions, and spacing bounds are synthetic instructional models; no clinical organoid transplantation or biomanufacturing recipe is implied.
