# Microbial Architecture, Envelope Chemistry, and Surface-to-Volume Scaling

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Diffusive Supply Limits and Surface-to-Volume Geometry

Prokaryotic cells typically lack internal membrane-bound organelles and vesicular bulk transport, so nutrient uptake and waste efflux rely heavily on diffusion across the cytoplasmic membrane coupled to cytoplasmic enzyme kinetics. Consider a cell of characteristic radius $r$ with surface area $A$ and cytoplasmic volume $V$. If maximum nutrient import scales with membrane surface area ($J_{\text{in}} \propto A$) while basal metabolic demand scales with volume ($J_{\text{use}} \propto V$), the ratio of supply capacity to volumetric demand scales strictly with the surface-to-volume ratio $A/V$.

For a spherical coccus of radius $r$:

$$A_{\text{sphere}} = 4\pi r^2, \qquad V_{\text{sphere}} = \frac{4}{3}\pi r^3, \qquad \left(\frac{A}{V}\right)_{\text{sphere}} = \frac{3}{r}.$$

For a rod-shaped bacillus modeled as a cylinder of length $L$ capped by two hemispheres of radius $r$ (total cell length $L_{\text{tot}} = L + 2r$):

$$A_{\text{rod}} = 2\pi r L + 4\pi r^2, \qquad V_{\text{rod}} = \pi r^2 L + \frac{4}{3}\pi r^3, \qquad \left(\frac{A}{V}\right)_{\text{rod}} = \frac{2L + 4r}{r L + \frac{4}{3}r^2}.$$

When a rod elongates ($L \gg r$) at constant radius $r$, its surface-to-volume ratio approaches $2/r$, remaining nearly independent of length. By contrast, inflating a sphere by a factor of $10$ in radius reduces $A/V$ tenfold, explaining why giant bacteria such as *Thiomargarita* or *Epulopiscium* require large central vacuoles (compressing metabolically active cytoplasm into a thin peripheral shell) or dense polyploidy to sustain intracellular diffusion.

## 2. Bacterial and Archaeal Envelope Architecture

Bacterial envelopes surround the phospholipid bilayer with a cross-linked peptidoglycan (murein) meshwork built from alternating $\beta$-(1,4)-linked $N$-acetylglucosamine (NAG) and $N$-acetylmuramic acid (NAM) chains cross-linked by short D-amino-acid peptides. Because external osmotic pressure often exceeds cytoplasmic turgor by $0.2\text{–}2\text{ MPa}$, peptidoglycan bears circumferential tensile stress without rupturing the cytoplasmic membrane.

- **Gram-positive architecture:** A thick, multilayered peptidoglycan wall ($20\text{–}80\text{ nm}$) covalently anchored to negatively charged wall teichoic and lipoteichoic acids, with no outer lipid membrane.
- **Gram-negative architecture:** A thin peptidoglycan layer ($2\text{–}7\text{ nm}$) suspended in the periplasmic space between the cytoplasmic inner membrane and an asymmetric outer membrane. The outer leaflet carries lipopolysaccharide (LPS: lipid A, core polysaccharide, and O-antigen), while transmembrane porins permit passive diffusion of small hydrophilic solutes ($< 600\text{ Da}$).
- **Archaeal envelopes:** Archaea replace ester-linked straight-chain fatty acid glycerophospholipids with ether-linked isoprenoid (phytanyl or biphytanyl) chains attached to *sn*-glycerol-1-phosphate. Hyperthermophilic archaea frequently form covalent tetraether lipid monolayers that resist thermal delamination. Archaeal cell walls lack murein and instead deploy pseudopeptidoglycan ($\beta$-(1,3)-linked $N$-acetyltalosaminuronic acid), crystalline S-layer glycoproteins, or sulfated polysaccharides.

## 3. Optical Diffraction Limits and Structural Microscopy

Bright-field and fluorescence light microscopy face the Abbe/Rayleigh lateral diffraction limit set by illumination wavelength $\lambda$ and objective numerical aperture $\text{NA} = n \sin\theta$:

$$d_{\min} = \frac{0.61\,\lambda}{\text{NA}}.$$

Because typical bacterial widths ($0.5\text{–}1.0\ \mu\text{m}$) lie only a few factors above green-light resolution ($\approx 200\text{–}250\text{ nm}$), sub-envelope layers such as the $4\text{ nm}$ lipid bilayer or $15\text{ nm}$ flagellar hook require transmission electron microscopy or cryo-electron tomography, where de Broglie electron wavelengths sit in the picometer regime.

## 4. Worked Example: Synthetic Rod Scaling and Optical Resolution

Consider a synthetic rod-shaped bacterium modeled as a cylinder of length $L = 2.40\ \mu\text{m}$ with hemispherical caps of radius $r = 0.400\ \mu\text{m}$ (total length $3.20\ \mu\text{m}$):

1. **Surface area and volume:**
   $$A = 2\pi(0.400)(2.40) + 4\pi(0.400)^2 = 1.92\pi + 0.64\pi = 2.56\pi\ \mu\text{m}^2 = 8.042\ \mu\text{m}^2,$$
   $$V = \pi(0.400)^2(2.40) + \frac{4}{3}\pi(0.400)^3 = 0.384\pi + 0.08533\pi = 0.46933\pi\ \mu\text{m}^3 = 1.474\ \mu\text{m}^3.$$
2. **Surface-to-volume ratio:** $A/V = 2.56 / 0.46933 = 5.455\ \mu\text{m}^{-1}$. By comparison, a sphere of the same volume ($r_{\text{eq}} = 0.706\ \mu\text{m}$) has $A/V = 3/0.706 = 4.25\ \mu\text{m}^{-1}$, showing how elongation preserves higher specific surface area.
3. **Rayleigh resolution:** Illuminated at $\lambda = 488\text{ nm}$ with a $\text{NA} = 1.25$ objective, $d_{\min} = 0.61 \times 488 / 1.25 = 238.1\text{ nm}$, resolving whole cells cleanly while leaving $10\text{ nm}$ periplasmic structures unresolved.

## 5. Model Assumptions and Scope Boundaries

Idealized spherical and spherocylindrical geometries neglect surface invaginations, pili, and active transport saturation. All dimensions and calculations are synthetic teaching exercises; physical microscopy staining, pathogen isolation, clinical diagnostics, and regulatory laboratory certification are excluded from this course.
