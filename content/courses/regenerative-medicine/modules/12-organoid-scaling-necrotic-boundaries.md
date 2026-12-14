# Organoid Scaling, Self-Organization & Necrotic-Core Boundaries

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Self-Organization Meets Geometric Transport Scaling

Organoids—3D multicellular assemblies derived from pluripotent or tissue-resident progenitors—recapitulate local epithelial folding, lumen polarity, and multi-lineage spatial patterning via self-organizing reaction–diffusion and cell-sorting mechanisms. Yet the very 3D geometry that enables emergent morphogenesis imposes a sharp physical scaling barrier: as an organoid grows in radius $R(t)$, its metabolic demand scales with volume ($\propto R^3$) whereas diffusive oxygen and nutrient import scales only with outer surface area ($\propto R^2$). Beyond a critical radius $R_{\text{crit}}$, an inner **necrotic core** of radius $R_{\text{nec}}$ forms, distorting gene expression and releasing inflammatory damage signals.

## 2. Spherical Necrotic-Core Radius and Viable Rim Thickness

Model a spherical organoid of outer radius $R > R_{\text{crit}}$ surrounded by oxygenated medium at $C_0$, with uniform metabolic demand $Q$ in the viable outer shell ($R_{\text{nec}} \le r \le R$) and zero oxygen consumption inside the dead core ($0 \le r < R_{\text{nec}}$). Steady spherical diffusion obeys:

$$\frac{D_{O_2}}{r^2} \frac{d}{dr}\left(r^2 \frac{dC}{dr}\right) = Q, \qquad C(R) = C_0, \qquad C(R_{\text{nec}}) = C_{\text{crit}}, \qquad \left.\frac{dC}{dr}\right|_{r = R_{\text{nec}}} = 0.$$

Because no oxygen is consumed inside the necrotic core, the flux at $r = R_{\text{nec}}$ vanishes! Integrating twice gives:

$$C(r) - C_{\text{crit}} = \frac{Q}{6 D_{O_2}} \left(r^2 - R_{\text{nec}}^2\right) - \frac{Q R_{\text{nec}}^3}{3 D_{O_2}} \left(\frac{1}{R_{\text{nec}}} - \frac{1}{r}\right).$$

Evaluating at $r = R$ and recalling the solid-sphere critical radius $R_{\text{crit}} = \sqrt{6 D_{O_2} (C_0 - C_{\text{crit}}) / Q}$ gives a clean dimensionless cubic equation for $\xi = R_{\text{nec}} / R \in [0, 1)$:

$$1 + 2\xi^3 - 3\xi^2 = \left(\frac{R_{\text{crit}}}{R}\right)^2.$$

Look at that polynomial: when $R = R_{\text{crit}}$, $\xi = 0$ (no necrotic core). When $R = 2 R_{\text{crit}}$, $(R_{\text{crit}} / R)^2 = 0.25$, giving $2\xi^3 - 3\xi^2 + 0.75 = 0 \implies \xi \approx 0.6736$, so the **viable rim thickness** $h_{\text{rim}} = R - R_{\text{nec}} = 0.3264 R$ shrinks well below $R_{\text{crit}}$! Why? Because the curved spherical surface focuses inward diffusive flux toward a smaller inner shell, partially compensating for geometric convergence—until the total shell volume demands too much oxygen. Notice also the **viable volume fraction** is $f_{\text{viable}} = 1 - \xi^3$.

## 3. Turing Morphogen Wavelength vs. Organoid Diameter

Self-organizing patterning (crypt–villus spacing, cortical layering, or branching morphogenesis) relies on reaction–diffusion activator–inhibitor motifs (Gierer–Meinhardt or Turing models) whose characteristic pattern wavelength $\lambda_{\text{pat}}$ scales with inhibitor diffusion length $\sim \sqrt{D_{\text{inh}} / k_{\text{inh}}}$. For at least one complete pattern period to emerge without boundary suppression, organoid radius must satisfy $R \gtrsim \lambda_{\text{pat}} / 2$. Simultaneously avoiding a necrotic core requires $R \le R_{\text{crit}}$. Thus self-organization without core necrosis exists only inside the **patterning–viability window**:

$$\frac{\lambda_{\text{pat}}}{2} \lesssim R \le R_{\text{crit}}.$$

When $\lambda_{\text{pat}} / 2 > R_{\text{crit}}$, avascular organoids face a physical impossibility: either they stay small enough to survive without forming multi-domain patterns, or they grow large enough to pattern while developing necrotic cores—motivating engineered internal perfusion channels spaced at $S_{\text{ch}} \le 2 L_{\text{max}}$.

## 4. Worked Example: Necrotic Core Fraction and Perfusion Channel Spacing

Consider a synthetic hepatic organoid model with $D_{O_2} = 1800\ \mu\text{m}^2/\text{s}$, $C_0 = 0.200\text{ mol/m}^3$, $C_{\text{crit}} = 0.020\text{ mol/m}^3$, and $Q = 0.020\text{ mol}/(\text{m}^3\cdot\text{s})$.

1. **Critical radius:**
   $$R_{\text{crit}} = \sqrt{\frac{6 \times 1800 \times (0.200 - 0.020)}{0.020}} = \sqrt{97200} = 311.8\ \mu\text{m}.$$
2. **Oversized organoid necrotic fraction:** Suppose an organoid grows to $R = 440.9\ \mu\text{m}$ so $(R_{\text{crit}} / R)^2 = 97200 / 194400 = 0.500$. Solving $1 + 2\xi^3 - 3\xi^2 = 0.500$ gives $2\xi^3 - 3\xi^2 + 0.500 = 0$. Testing $\xi = 0.500$: $2(0.125) - 3(0.250) + 0.500 = 0.250 - 0.750 + 0.500 = 0$! Exact root $\xi = 0.500$!
   - Necrotic core radius: $R_{\text{nec}} = 0.500 \times 440.9 = 220.4\ \mu\text{m}$.
   - Viable rim thickness: $h_{\text{rim}} = 440.9 - 220.4 = 220.4\ \mu\text{m}$ (notice $h_{\text{rim}} < R_{\text{crit}}$!).
   - Viable volume fraction: $f_{\text{viable}} = 1 - (0.500)^3 = 0.875$ ($87.5\%$).
3. **Channel spacing bound:** If a large slab-like assembloid ($L_{\text{slab}} = R_{\text{crit}} / \sqrt{3} = 180.0\ \mu\text{m}$) is perforated by parallel perfused microchannels, center-to-center channel spacing between wall surfaces must not exceed $2 L_{\text{max}} = 360.0\ \mu\text{m}$.

## 5. Model Boundaries

Continuum necrotic-core equations assume spherical symmetry, uniform cell density, zero convective interstitial fluid pumping (such as lumen inflation in cystic organoids), and constant $Q$ throughout the viable rim. Real organoids remodel extracellular matrix, form hollow fluid-filled lumens that reduce effective metabolic volume, and alter respiration via HIF-1$\alpha$ signaling. No clinical organoid transplantation or biomanufacturing recipe is implied.
