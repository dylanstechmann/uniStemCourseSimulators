# Separating substrate stiffness from ligand density: factorial design, interaction effects and traction forces

A widely reproduced observation is that many cell types spread more, build stronger adhesions and change their gene expression on stiffer substrates. But in many materials, making a gel stiffer also changes how much adhesive ligand is presented, how porous the gel is and how tightly the ligand is tethered. An experiment that varies stiffness without controlling those can attribute to stiffness an effect that belongs to ligand density. This lesson designs an experiment that separates the two, analyzes a synthetic factorial result including the interaction, and estimates the forces cells exert.

## Learning objectives

By the end of this lesson, you should be able to:

1. Design a factorial experiment that varies stiffness and ligand density independently, with the measurements needed to confirm each factor.
2. Calculate main effects and an interaction effect from a 2×2 factorial and interpret them.
3. Convert a surface ligand density into molecules per area and spacing, and estimate total traction force from traction stress and adhesion area.

## Why stiffness and ligand are confounded

In polyacrylamide gels, stiffness is tuned by crosslinker and monomer concentration, and ligands are coupled afterward. Changing the network can change how many coupling sites are available and how much protein ends up on the surface. In other systems, ligands bound loosely to a soft surface can be pulled off by cells, so the cell "feels" a different effective tether. If stiff gels also carry more ligand, a correlation between stiffness and spreading tells us nothing about which caused it. Mechanotransduction pathways (integrin clustering, focal-adhesion growth, actomyosin tension, and downstream transcriptional regulators that shuttle to the nucleus on stiff matrices) respond to both.

## A factorial design

Vary the two factors independently in all combinations: soft and stiff gels, each at low and high ligand density. Each condition is made and measured independently, with replicates from separate gel batches. Two confirmations are part of the design, not extras:

- **Measure stiffness** of each gel batch (for example by indentation), not just the nominal recipe.
- **Measure surface ligand** on each gel (for example by fluorescent labeling of the ligand with a standard curve), and adjust coupling so that the "low" and "high" levels match across stiffness.

## Analyzing a 2×2 result

**Synthetic mean spread area ($\mu\mathrm{m}^2$):**

| | low ligand ($L$) | high ligand ($H$) |
|---|---|---|
| soft ($S$) | 900 | 1300 |
| stiff ($T$) | 1400 | 2600 |

Denote the four condition means by $\bar{A}_{SL} = 900$, $\bar{A}_{SH} = 1300$, $\bar{A}_{TL} = 1400$, and $\bar{A}_{TH} = 2600\;\mu\mathrm{m}^2$. Using standard $2\times 2$ factorial effect coding (each factor at $\pm 1$, $\bar{A}_{ij} = \mu + \frac{1}{2}M_E x_E + \frac{1}{2}M_L x_L + \frac{1}{2}I_{EL} x_E x_L$):

$$
\begin{aligned}
M_E &= \frac{(\bar{A}_{TL} + \bar{A}_{TH}) - (\bar{A}_{SL} + \bar{A}_{SH})}{2} = \frac{(1400 + 2600) - (900 + 1300)}{2} = 900\;\mu\mathrm{m}^2, \\
M_L &= \frac{(\bar{A}_{SH} + \bar{A}_{TH}) - (\bar{A}_{SL} + \bar{A}_{TL})}{2} = \frac{(1300 + 2600) - (900 + 1400)}{2} = 800\;\mu\mathrm{m}^2, \\
I_{EL} &= \frac{(\bar{A}_{TH} - \bar{A}_{TL}) - (\bar{A}_{SH} - \bar{A}_{SL})}{2} = \frac{(2600 - 1400) - (1300 - 900)}{2} = \frac{1200 - 400}{2} = 400\;\mu\mathrm{m}^2.
\end{aligned}
$$

- **Main effect of stiffness:** $M_E = 900\;\mu\mathrm{m}^2$ (average of stiff minus soft across ligand levels).
- **Main effect of ligand:** $M_L = 800\;\mu\mathrm{m}^2$ (average of high minus low ligand across stiffness levels).
- **Interaction:** $I_{EL} = 400\;\mu\mathrm{m}^2$, half the difference between the ligand effect on stiff gels ($1200\;\mu\mathrm{m}^2$) and on soft gels ($400\;\mu\mathrm{m}^2$).

A nonzero interaction ($I_{EL} \neq 0$) means the effect of one factor depends on the level of the other: here, extra ligand raises spread area by $1200\;\mu\mathrm{m}^2$ on stiff gels versus $400\;\mu\mathrm{m}^2$ on soft gels. That pattern is consistent with a requirement for both adhesion sites and resistance to pull before adhesions mature, but these are synthetic numbers, and an interaction in data is a statement about the measurement, not proof of a mechanism. With replicate-level data, the effects come with standard errors and are usually tested with a two-way analysis of variance.

## Ligand density in physical terms

Surface densities are often reported as moles per area, $c_{\mathrm{mol}}$. Converting to number density $\rho_{\mathrm{surf}}$ via Avogadro's constant $N_A = 6.022 \times 10^{23}\;\mathrm{mol}^{-1}$ and $1\;\mathrm{cm}^2 = 10^8\;\mu\mathrm{m}^2$, and estimating center-to-center spacing $d_{\mathrm{sq}}$ on an idealized square lattice ($\rho_{\mathrm{surf}}\,d_{\mathrm{sq}}^2 = 1$), gives

$$
\rho_{\mathrm{surf}} = c_{\mathrm{mol}}\,N_A, \qquad d_{\mathrm{sq}} = \frac{1}{\sqrt{\rho_{\mathrm{surf}}}}.
$$

For a synthetic coupling of $c_{\mathrm{mol}} = 10^{-12}\;\mathrm{mol/cm}^2$:

$$
\begin{aligned}
\rho_{\mathrm{surf}} &= \frac{10^{-12}\;\mathrm{mol/cm}^2 \times 6.022 \times 10^{23}\;\mathrm{mol}^{-1}}{10^8\;\mu\mathrm{m}^2/\mathrm{cm}^2} = 6022\;\mathrm{molecules}/\mu\mathrm{m}^2, \\
d_{\mathrm{sq}} &= \frac{1}{\sqrt{6022\;\mu\mathrm{m}^{-2}}} \approx 0.0129\;\mu\mathrm{m} \approx 13\;\mathrm{nm}.
\end{aligned}
$$

(On a hexagonal lattice of the same number density, nearest-neighbor spacing is slightly larger by a geometric factor $(2/\sqrt{3})^{1/2} \approx 1.075$, giving about $14\;\mathrm{nm}$.) Integrin-based adhesion is sensitive to ligand spacing on the scale of tens of nanometers, so spacing can matter more than total amount, and clustered versus evenly spread presentations of the same average density can behave differently.

## Traction forces

Cells pull on their substrate. Traction force microscopy tracks beads embedded in a gel of known stiffness and infers the traction stress field $\mathbf{T}(\mathbf{x})$. The total force magnitude over an adhesive contact area $A_{\mathrm{adh}}$ with mean traction stress $\bar{T}$, and the corresponding elastic strain energy scale on a substrate of modulus $E$ and adhesion size $a \sim \sqrt{A_{\mathrm{adh}}}$, are

$$
F = \iint_{A_{\mathrm{adh}}} \|\mathbf{T}(\mathbf{x})\|\,dA = \bar{T}\,A_{\mathrm{adh}}, \qquad U_{\mathrm{TFM}} = \frac{1}{2}\iint \mathbf{T}\cdot\mathbf{u}\,dA \sim \frac{F^2}{E a}.
$$

With a synthetic average traction stress of $\bar{T} = 300\;\mathrm{Pa} = 300\;\mathrm{N/m}^2$ over $A_{\mathrm{adh}} = 1000\;\mu\mathrm{m}^2 = 1000 \times 10^{-12}\;\mathrm{m}^2$:

$$
F = (300\;\mathrm{N/m}^2) \times (1000 \times 10^{-12}\;\mathrm{m}^2) = 3.00 \times 10^{-7}\;\mathrm{N} = 300\;\mathrm{nN}.
$$

Because traction inversion scales linearly with the substrate's elastic modulus $E$, accurate measurement of gel stiffness is essential before interpreting cell forces.

## Common mistakes

- Comparing gels of different stiffness without measuring ligand on each.
- Treating wells from one gel as independent replicates.
- Reporting only main effects when the interaction is large, which hides that the stiffness effect depends on ligand level.
- Calling the nominal recipe modulus the measured modulus.

## Worked example

**Problem.** A study reports that cells spread $1{,}500\;\mu\mathrm{m}^2$ more on stiff gels than soft gels, but stiff gels in that study carried twice the ligand. Using the synthetic factorial above, how much of that difference could ligand alone explain?

**Step 1.** Compare soft-high with soft-low at fixed (soft) stiffness:

$$
\bar{A}_{SH} - \bar{A}_{SL} = 1300 - 900 = 400\;\mu\mathrm{m}^2.
$$

**Step 2.** The confounded diagonal comparison is stiff-high versus soft-low, which decomposes algebraically into simple stiffness effect, simple ligand effect, and the full difference of differences ($2 I_{EL}$):

$$
\bar{A}_{TH} - \bar{A}_{SL} = (\bar{A}_{TL} - \bar{A}_{SL}) + (\bar{A}_{SH} - \bar{A}_{SL}) + 2 I_{EL} = 500 + 400 + 800 = 1700\;\mu\mathrm{m}^2.
$$

**Step 3.** Without the factorial, the confounded comparison cannot separate those contributions. The factorial shows that stiffness alone at low ligand adds $500\;\mu\mathrm{m}^2$, ligand alone on soft gels adds $400\;\mu\mathrm{m}^2$, and the remaining $800\;\mu\mathrm{m}^2$ is the extra benefit of having both—the difference of differences, equal to twice the interaction effect $I_{EL}$ defined above.

## Limits of this lesson

All numbers are synthetic. Real substrates also differ in porosity, viscoelasticity and protein adsorption from serum, which require their own controls.
