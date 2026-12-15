# Chromatography Thermodynamics & Plate Theory: Langmuir Isotherms and Van Deemter Dispersion

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational purification claims.

## 1. Single-Component and Competitive Langmuir Adsorption

Preparative bioprocess chromatography (affinity capture, ion-exchange, and hydrophobic-interaction polishing) operates in nonlinear overload regimes where stationary-phase binding sites saturate. The Langmuir isotherm relates equilibrium bound concentration $q$ [$\text{g/L}$ resin] to mobile-phase concentration $C$ [$\text{g/L}$]:

$$q(C) = \frac{q_{\max}\,K_L\,C}{1 + K_L\,C}.$$

Here $q_{\max}$ is maximum monolayer binding capacity and $K_L$ [$\text{L/g}$] is the adsorption affinity constant. In the dilute Henry limit ($K_L C \ll 1$), $q \approx (q_{\max} K_L) C$; at high feed load ($K_L C \gg 1$), $q \to q_{\max}$. When $m$ solutes compete for the same ligand pool (such as monoclonal antibody monomer and product-related aggregates), competitive Langmuir coupling suppresses individual uptake:

$$q_i(C_1, \dots, C_m) = \frac{q_{\max,i}\,K_{L,i}\,C_i}{1 + \sum_{j=1}^m K_{L,j}\,C_j}.$$

Because a concave-downward ($dq/dC$ decreasing) favorable isotherm propagates high-concentration waves faster than low-concentration waves, frontal loading develops a self-sharpening **shock front**, whereas desorption develops a **diffuse tail**.

## 2. Van Deemter Plate Height and Optimal Velocity

Finite mass transfer and axial dispersion broaden chromatographic bands. The Van Deemter equation expresses height equivalent to a theoretical plate $H$ (HETP, in $\text{cm}$) as a function of linear velocity $u$ [$\text{cm/h}$]:

$$H(u) = A + \frac{B}{u} + C\,u,$$

where $A$ represents eddy dispersion across packed-bed channels, $B/u$ represents longitudinal molecular diffusion, and $C u$ represents mobile/stationary mass-transfer resistance (which dominates for slowly diffusing macromolecules such as $150\text{ kDa}$ antibodies). Minimizing $H(u)$ with $dH/du = 0$ yields the optimal velocity $u_{\text{opt}}$, minimum plate height $H_{\min}$, and column plate count $N$ for bed height $L$:

$$u_{\text{opt}} = \sqrt{\frac{B}{C}}, \qquad H_{\min} = A + 2\sqrt{B C}, \qquad N = \frac{L}{H}.$$

## 3. Purnell Chromatographic Resolution

When separating two closely eluting species with selectivity $\alpha = k'_2 / k'_1 > 1$ and retention factor $k'_2$, resolution $R_s$ improves with $\sqrt{N}$:

$$R_s = \frac{\sqrt{N}}{4}\,\left(\frac{\alpha - 1}{\alpha}\right)\,\left(\frac{k'_2}{1 + k'_2}\right).$$

## 4. Worked Example: Synthetic Affinity Resin Equilibrium and Dispersion

Consider a synthetic affinity resin with $q_{\max} = 90.0\text{ g/L}$, $K_L = 0.500\text{ L/g}$, bed height $L = 20.0\text{ cm}$, and Van Deemter parameters $A = 0.025\text{ cm}$, $B = 1.60\text{ cm}^2/\text{h}$, and $C = 0.0025\text{ h}$:

1. **Single-component capacity at $C = 3.00\text{ g/L}$:** $q = \frac{90.0 \times 0.500 \times 3.00}{1 + 0.500 \times 3.00} = \frac{135.0}{2.50} = 54.00\text{ g/L}$.
2. **Competitive displacement:** If a competing impurity at $C_2 = 1.00\text{ g/L}$ ($K_{L,2} = 0.900\text{ L/g}$) co-adsorbs, the denominator rises to $2.50 + 0.900 = 3.40$, dropping $q_1$ to $135.0/3.40 = 39.71\text{ g/L}$.
3. **Van Deemter optimum:** $u_{\text{opt}} = \sqrt{1.60 / 0.0025} = 25.30\text{ cm/h}$, giving $H_{\min} = 0.025 + 2\sqrt{0.0040} = 0.1515\text{ cm}$ ($1.515\text{ mm}$) and $N = 20.0 / 0.1515 = 132.0$ plates.

## 5. Model Assumptions and Scope Boundaries

Langmuir theory assumes energetically uniform binding sites without lateral adsorbate interactions or steric pore exclusion; preparative protein columns typically run well above $u_{\text{opt}}$ to balance cycle time against resolution. All figures are synthetic pedagogical models.
