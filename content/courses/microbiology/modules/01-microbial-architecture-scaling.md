# Microbial Architecture, Envelope Chemistry, and Surface-to-Volume Scaling

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Diffusive Supply Limits and Surface-to-Volume Geometry

Prokaryotic cells generally lack internal membrane-bound organelles and vesicular bulk transport, so nutrient uptake and waste efflux depend on molecular diffusion across the external boundary layer, translocation across the cytoplasmic membrane, and intracellular Brownian diffusion to enzymes. For a cell of characteristic radius $r$, surface area $A$, and active cytoplasmic volume $V$, maximum membrane-bound nutrient import scales with area ($J_{\text{in}} \propto A$) while basal biosynthetic demand scales with volume ($J_{\text{use}} \propto V$). The supply-to-demand ratio therefore scales directly with the surface-to-volume ratio $A/V$.

For a spherical coccus of radius $r$:

$$A_{\text{sphere}} = 4\pi r^2, \qquad V_{\text{sphere}} = \frac{4}{3}\pi r^3, \qquad \left(\frac{A}{V}\right)_{\text{sphere}} = \frac{3}{r}.$$

For a rod-shaped bacillus modeled as a cylinder of length $L$ capped by two hemispheres of radius $r$ (total length $L_{\text{tot}} = L + 2r$):

$$A_{\text{rod}} = 2\pi r L + 4\pi r^2, \qquad V_{\text{rod}} = \pi r^2 L + \frac{4}{3}\pi r^3, \qquad \left(\frac{A}{V}\right)_{\text{rod}} = \frac{2L + 4r}{r L + \frac{4}{3}r^2}.$$

When a rod elongates ($L \gg r$) at constant radius $r$, its surface-to-volume ratio approaches $2/r$, staying nearly independent of length. Inflating a sphere tenfold in radius cuts $A/V$ tenfold and expands volume $1000$-fold, which explains why giant bacteria such as *Thiomargarita* or *Epulopiscium* compress metabolically active cytoplasm into a thin peripheral shell around a central vacuole or deploy extreme polyploidy to preserve micrometer-scale intracellular diffusion.

## 2. First-Principles Derivation: Diffusive Supply Ceiling and Turgor Laplace Wall Stress

### 2.1 External Diffusive Supply vs. Volumetric Demand

Consider an isolated spherical cell of radius $r$ in quiescent fluid containing a limiting solute of diffusivity $D_s$ and bulk concentration $C_\infty$. Under steady-state radial Fickian diffusion, mass conservation ($\nabla \cdot \mathbf{J} = 0$) yields Laplace's equation:

$$\frac{1}{\rho^2}\frac{d}{d\rho}\!\left(\rho^2 \frac{dC}{d\rho}\right) = 0 \qquad (\rho \ge r).$$

Integrating twice gives $C(\rho) = K_2 - K_1 / \rho$. Imposing $C(\infty) = C_\infty$ and the diffusion-limited perfect-sink condition $C(r) = 0$ fixes $K_2 = C_\infty$ and $K_1 = r C_\infty$:

$$C(\rho) = C_\infty\!\left(1 - \frac{r}{\rho}\right).$$

Evaluating radial diffusive flux density $j_r(r) = D_s \left.\frac{dC}{d\rho}\right|_{\rho = r} = \frac{D_s C_\infty}{r}$ and integrating over surface area $4\pi r^2$ gives the Smoluchowski maximum supply rate:

$$J_{\text{diff,max}} = 4\pi r^2\left(\frac{D_s C_\infty}{r}\right) = 4\pi D_s C_\infty r.$$

External diffusive capture scales only linearly with radius ($r^1$), even more restrictively than surface area ($r^2$). Meanwhile, uniform volumetric consumption $q_v$ ($\text{mol}/(\text{m}^3\cdot\text{s})$) demands $Q_{\text{met}} = \frac{4}{3}\pi r^3 q_v$. Equating $J_{\text{diff,max}} = Q_{\text{met}}$ yields the first-principles diffusion ceiling radius:

$$4\pi D_s C_\infty r_{\max} = \frac{4}{3}\pi r_{\max}^3 q_v \quad \Longrightarrow \quad r_{\max} = \sqrt{\frac{3\,D_s\,C_\infty}{q_v}}.$$

Inside the cell, three-dimensional Brownian displacement $\langle \Delta x^2 \rangle = 6 D_{\text{cyt}} t$ sets cytoplasmic crossing time $\tau_{\text{diff}} \approx r^2 / (6 D_{\text{cyt}})$. For a small protein ($D_{\text{cyt}} \approx 5.0\ \mu\text{m}^2/\text{s}$), traversing a $0.50\ \mu\text{m}$ coccus takes $8.3\text{ ms}$, whereas crossing a solid $50\ \mu\text{m}$ sphere would take $83\text{ s}$ ($10^4\times$ slower). Confining cytoplasm of a giant sphere ($R$) to a peripheral shell of thickness $\delta \ll R$ shrinks active volume to $V_{\text{cyt}} \approx 4\pi R^2 \delta$, restoring $A / V_{\text{cyt}} \approx 1/\delta$ and sub-second radial diffusion.

### 2.2 Turgor Pressure and Thin-Walled Laplace Peptidoglycan Stress

Because microbial cytoplasm concentrates ions, metabolites, and macromolecules, internal cytoplasmic osmotic pressure typically exceeds external osmotic pressure in dilute media. Water influx builds an outward hydrostatic **turgor pressure** $\Delta P = P_{\text{in}} - P_{\text{out}} > 0$ ($0.2\text{–}0.5\text{ MPa}$ in Gram-negatives; $1.0\text{–}2.5\text{ MPa}$ in Gram-positives). Since phospholipid bilayers lyse near $\sim 5\text{–}10\text{ mN/m}$, the peptidoglycan wall must carry the tensile load.

Slicing a **spherical coccus** (radius $r$, thin wall thickness $t \ll r$) along an equatorial plane balances outward pressure force $\Delta P (\pi r^2)$ against uniform wall tensile stress $\sigma_{\text{sphere}}$ acting over cross-sectional wall ring $2\pi r t$:

$$\Delta P \cdot (\pi r^2) = \sigma_{\text{sphere}} \cdot (2\pi r t) \quad \Longrightarrow \quad \sigma_{\text{sphere}} = \frac{\Delta P\,r}{2\,t}.$$

On the cylindrical section of a **rod-shaped bacillus** (length $L$, radius $r$, thickness $t \ll r$), an axial cut gives identical longitudinal stress $\sigma_z = \Delta P\,r / (2t)$. However, slicing longitudinally along a diameter exposes projected pressure area $2 r L$ resisted by two wall strips of combined area $2 t L$ bearing circumferential (**hoop**) stress $\sigma_\theta$:

$$\Delta P \cdot (2 r L) = \sigma_\theta \cdot (2 t L) \quad \Longrightarrow \quad \sigma_\theta = \frac{\Delta P\,r}{t} = 2\,\sigma_z.$$

Because cylindrical hoop stress is twice axial stress, stiff glycan strands align predominantly circumferentially while flexible peptide crosslinks span axially. Because $\sigma \propto \Delta P (r/t)$, high-turgor Gram-positive cells build thicker walls ($20\text{–}80\text{ nm}$) than low-turgor Gram-negative cells ($2\text{–}7\text{ nm}$), keeping wall stress safely within the $10\text{–}50\text{ MPa}$ operating window of hydrated murein.

## 3. Bacterial and Archaeal Envelope Architecture

Bacterial cell walls wrap the cytoplasmic bilayer in a cross-linked peptidoglycan (murein) sacculus of alternating $\beta$-(1,4)-linked $N$-acetylglucosamine (NAG) and $N$-acetylmuramic acid (NAM) chains linked by short D-amino-acid stem peptides:

- **Gram-positive architecture:** A thick multilayered peptidoglycan wall ($20\text{–}80\text{ nm}$) covalently anchored to negatively charged wall teichoic and lipoteichoic acids that bind divalent cations ($\text{Mg}^{2+}, \text{Ca}^{2+}$), with no outer lipid membrane.
- **Gram-negative architecture:** A thin peptidoglycan layer ($2\text{–}7\text{ nm}$) inside the periplasm between the inner membrane and an asymmetric outer membrane bearing lipopolysaccharide (LPS: lipid A, core polysaccharide, O-antigen) on its outer leaflet. Transmembrane $\beta$-barrel porins allow passive entry of small hydrophilic solutes ($< 600\text{ Da}$), while Braun's lipoprotein tethers the outer membrane to murein.
- **Archaeal envelopes:** Archaea replace bacterial ester-linked fatty-acid phospholipids on *sn*-glycerol-3-phosphate with ether-linked branched isoprenoid (phytanyl or biphytanyl) chains on *sn*-glycerol-1-phosphate. Hyperthermophiles frequently form covalent tetraether lipid monolayers resisting thermal delamination. Archaeal walls lack murein, employing pseudopeptidoglycan ($\beta$-(1,3)-linked $N$-acetyltalosaminuronic acid), crystalline glycoprotein S-layers, or sulfated polysaccharides.

## 4. Optical Diffraction Limits and Structural Microscopy

Bright-field and fluorescence light microscopy face the Abbe/Rayleigh lateral diffraction limit set by illumination wavelength $\lambda$ and objective numerical aperture $\text{NA} = n \sin\theta$:

$$d_{\min} = \frac{0.61\,\lambda}{\text{NA}}.$$

At oil-immersion apertures ($\text{NA} \approx 1.25\text{–}1.40$) and visible light ($\lambda \approx 488\text{–}520\text{ nm}$), $d_{\min} \approx 210\text{–}250\text{ nm}$. Since bacterial widths ($0.5\text{–}1.0\ \mu\text{m}$) sit only $2\text{–}4\times$ above $d_{\min}$, light microscopy resolves whole-cell morphology cleanly while leaving $4\text{ nm}$ bilayers, $5\text{ nm}$ periplasmic murein, and $15\text{ nm}$ flagellar hooks unresolved. Imaging sub-envelope architecture requires transmission electron microscopy (TEM) or cryo-electron tomography (cryo-ET), where accelerated electrons have picometer de Broglie wavelength $\lambda_e = h / \sqrt{2 m_e e V}$ ($\approx 2.51\text{ pm}$ at $200\text{ kV}$), though practical intact-cell resolution ($0.5\text{–}4\text{ nm}$) is bounded by radiation dose and ice thickness.

## 5. Quantitative Scaling and Regime Comparison

The table compares geometric supply scaling, cytoplasmic diffusion timescale ($D_{\text{cyt}} = 5.0\ \mu\text{m}^2/\text{s}$), Laplace stress amplification, and microscopy regimes across four synthetic architectures:

| Synthetic Architecture | Dimensions | $A/V_{\text{cyt}}$ ($\mu\text{m}^{-1}$) | Intracellular $\tau_{\text{diff}}$ | Dominant Wall Stress Ratio | Microscopy Regime for Envelope Detail |
| --- | --- | ---: | ---: | --- | --- |
| Small Gram-positive coccus | $r = 0.50\ \mu\text{m}$, $t = 40\text{ nm}$ | $6.00$ | $8.3\text{ ms}$ | $\sigma_{\text{sphere}}/\Delta P = 6.25$ | Light resolves cell; TEM/cryo-ET for wall |
| Gram-negative rod | $r = 0.40\ \mu\text{m}$, $L = 2.40\ \mu\text{m}$, $t = 5.0\text{ nm}$ | $5.45$ | $5.3\text{ ms}$ (radial) | $\sigma_\theta/\Delta P = 80.0$ ($\sigma_z/\Delta P = 40.0$) | Light resolves rod; cryo-ET for $5\text{ nm}$ murein |
| Thick filamentous rod | $r = 1.00\ \mu\text{m}$, $L = 10.0\ \mu\text{m}$, $t = 25\text{ nm}$ | $2.12$ | $33\text{ ms}$ (radial) | $\sigma_\theta/\Delta P = 40.0$ | Light resolves filament; EM for septa |
| Giant vacuolated sphere | $R = 200\ \mu\text{m}$, shell $\delta = 2.0\ \mu\text{m}$ | $\approx 0.50$ (shell) vs. $0.015$ (full) | $0.13\text{ s}$ across $\delta$ (vs. $1.3 \times 10^3\text{ s}$ across $R$) | Multi-layer sheath / S-layer | Low-NA light resolves cell and vacuole |

Thus at $\Delta P = 0.30\text{ MPa}$ the thin-walled Gram-negative rod carries $\sigma_\theta = 24.0\text{ MPa}$, comparable to $\sigma_{\text{sphere}} = 12.5\text{ MPa}$ in the high-turgor ($\Delta P = 2.0\text{ MPa}$), thick-walled Gram-positive coccus.

## 6. Worked Example: Synthetic Rod Scaling, Turgor Stress, and Optical Resolution

Consider a synthetic rod-shaped bacterium modeled as a cylinder of length $L = 2.40\ \mu\text{m}$ with hemispherical caps of radius $r = 0.400\ \mu\text{m}$ (total length $3.20\ \mu\text{m}$), wall thickness $t = 5.00\text{ nm}$, and outward turgor pressure $\Delta P = 0.300\text{ MPa}$:

1. **Surface area and volume:**
   $$A = 2\pi(0.400)(2.40) + 4\pi(0.400)^2 = 1.92\pi + 0.64\pi = 2.56\pi\ \mu\text{m}^2 = 8.042\ \mu\text{m}^2,$$
   $$V = \pi(0.400)^2(2.40) + \frac{4}{3}\pi(0.400)^3 = 0.384\pi + 0.08533\pi = 0.46933\pi\ \mu\text{m}^3 = 1.474\ \mu\text{m}^3.$$
2. **Surface-to-volume ratio:** $A/V = 2.56 / 0.46933 = 5.455\ \mu\text{m}^{-1}$, exceeding an equal-volume sphere ($r_{\text{eq}} = 0.706\ \mu\text{m}$, $A/V = 4.25\ \mu\text{m}^{-1}$).
3. **Cylindrical hoop and axial stresses:** With $r/t = 400 / 5.00 = 80.0$:
   $$\sigma_\theta = \frac{\Delta P\,r}{t} = 0.300 \times 80.0 = 24.0\text{ MPa}, \qquad \sigma_z = \frac{\sigma_\theta}{2} = 12.0\text{ MPa}.$$
4. **Rayleigh resolution:** At $\lambda = 488\text{ nm}$ and $\text{NA} = 1.25$, $d_{\min} = 0.61 \times 488 / 1.25 = 238.1\text{ nm}$, resolving whole cells cleanly while leaving $5\text{–}10\text{ nm}$ periplasmic structures unresolved.

## 7. Model Breakdown and Experimental Confounders

Continuum diffusion and thin-shell Laplace models fail under five experimental confounders:

- **Outer-membrane load sharing and periplasmic buffering:** In Gram-negative bacteria, tethered LPS-rich outer membranes bear substantial mechanical tension alongside peptidoglycan, so applying thin-shell stress solely to murein thickness overestimates true peptidoglycan stress, while anionic periplasmic glucans create a Donnan osmotic step across the envelope.
- **Viscoelastic remodeling:** Growing peptidoglycan undergoes continuous enzymatic cleavage and insertion, producing anisotropic strain-stiffening and plastic creep rather than static Hookean elasticity.
- **Transporter saturation and advection:** At micromolar-to-millimolar concentrations, membrane carriers ($V_{\max}, K_m$) saturate well before external diffusion limits uptake, whereas motility or fluid shear thins the boundary layer above the quiescent Smoluchowski ceiling.
- **Macromolecular crowding:** Dense cytoplasmic packing ($200\text{–}300\text{ mg/mL}$) lowers effective protein diffusivity $5\text{–}15\times$ below dilute water and produces subdiffusive transport for large complexes.
- **Optical aberrations and EM fixation shrinkage:** Refractive-index mismatch degrades practical light resolution below $0.61\,\lambda/\text{NA}$, while chemical dehydration in conventional TEM shrinks cell radii unless cryo-preservation is used.

## 8. Scope Boundaries

All geometries, wall stresses, diffusivities, and microscopy calculations above are synthetic instructional models. Physical staining procedures, bacterial culturing or pathogen isolation protocols, clinical diagnostic microscopy, and laboratory certification are strictly excluded from this course.
