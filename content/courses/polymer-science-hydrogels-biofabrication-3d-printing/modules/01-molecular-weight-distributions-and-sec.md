# Molecular-Weight Distributions ($M_n$, $M_w$, Dispersity $Đ$) & Size-Exclusion Characterization

## Learning aims

Unlike small organic molecules such as ethanol or glucose—where every molecule in a pure flask shares one exact molar mass—synthetic polymers and chemically modified biopolymers such as gelatin methacryloyl (GelMA), poly(ethylene glycol) diacrylate (PEGDA), sodium alginate, and poly(lactic-co-glycolic acid) (PLGA) always emerge from polymerization or enzymatic hydrolysis as statistical distributions of chain lengths. That chain-length spread directly governs every macroscopic property biofabrication engineers care about: dilute viscosity and shear-thinning flow inside a $200\ \mu\mathrm{m}$ extrusion nozzle, critical overlap and entanglement thresholds for electrospinning, equilibrium hydrogel mesh size $\xi$, fracture toughness, and hydrolytic degradation timing. Two hydrogel batches sharing an identical number-average molar mass $M_n = 44{,}000\ \mathrm{g/mol}$ can behave like completely different materials if one is narrowly distributed ($Đ = 1.05$) while the other carries a broad high-molar-mass tail ($Đ = 1.80$) that dominates zero-shear viscosity ($\eta_0 \propto M_w^{3.4}$ in entangled melts) and traps high elastic recoil during extrusion.

This opening module develops the statistical moment definitions of polymer molar-mass averages ($M_n$, $M_w$, and $M_z$), relates IUPAC dispersity $Đ = M_w / M_n$ directly to the variance $\sigma_M^2$ of the number distribution, derives the Mark–Houwink–Sakurada intrinsic viscosity scaling law $[\eta] = K M^a$, and formulates Benoit's universal hydrodynamic-volume calibration for size-exclusion chromatography (SEC) paired with multi-angle laser light scattering (MALS) and differential viscometry. Every polymer blend, calibration constant, and chromatogram benchmark in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, non-implant, and non-GMP: it makes zero ISO 10993, FDA, IRB, clinical biomaterial release, or academic credentialing claims.

## Statistical moments of discrete and continuous molar-mass distributions

Consider a synthetic polymer ensemble composed of discrete chain-length species $i = 1, 2, \dots, k$, where species $i$ has $N_i$ chains of exact molar mass $M_i$ (in $\mathrm{g/mol}$). The total number of chains is $N_{\mathrm{tot}} = \sum_i N_i$, the mole (number) fraction of species $i$ is $x_i = N_i / N_{\mathrm{tot}}$, the total mass of species $i$ is $m_i = N_i M_i / N_A$, and its mass (weight) fraction is $w_i = N_i M_i / \sum_j N_j M_j$. Different physical instruments weight chains differently: colligative probes such as membrane osmometry or $^{1}\mathrm{H}$ NMR end-group analysis count molecules equally regardless of chain length, static light scattering measures excess Rayleigh intensity proportional to $c_i M_i \propto N_i M_i^2$, and equilibrium ultracentrifugation accesses higher moments.

Defining the $r$-th raw moment of the number distribution as $\mu_r = \sum_i x_i M_i^r$ yields a clean hierarchy of canonical polymer molar-mass averages:

$$
M_n = \frac{\sum_i N_i M_i}{\sum_i N_i} = \sum_i x_i M_i = \frac{1}{\sum_i (w_i / M_i)},
$$

$$
M_w = \frac{\sum_i N_i M_i^2}{\sum_i N_i M_i} = \frac{\sum_i x_i M_i^2}{M_n} = \sum_i w_i M_i,
$$

$$
M_z = \frac{\sum_i N_i M_i^3}{\sum_i N_i M_i^2} = \frac{\sum_i w_i M_i^2}{\sum_i w_i M_i}.
$$

Notice a vital practical trap when blending polymer stocks by mass rather than by moles: while $M_w$ is the arithmetic average over mass fractions ($\sum w_i M_i$), $M_n$ is the **harmonic mean** over mass fractions ($1 / \sum (w_i / M_i)$)! Mixing equal masses of a short oligomeric plasticizer ($10{,}000\ \mathrm{g/mol}$) and a long structural chain ($50{,}000\ \mathrm{g/mol}$) introduces five times as many short chains as long chains, pulling $M_n$ far below the arithmetic midpoint ($16{,}667\ \mathrm{g/mol}$ vs. $30{,}000\ \mathrm{g/mol}$).

## Derivation: Dispersity variance identity, Mark–Houwink scaling & universal SEC calibration

### 1. Dispersity $Đ$ as normalized variance of the chain-length distribution

The population variance $\sigma_M^2$ of chain molar mass sampled uniformly by chain count equals the second central moment:

$$
\sigma_M^2 = \sum_i x_i (M_i - M_n)^2 = \left(\sum_i x_i M_i^2\right) - M_n^2.
$$

Substituting the identity $\sum_i x_i M_i^2 = M_n M_w$ immediately produces the exact connection between IUPAC dispersity $Đ = M_w / M_n$ and the relative width of the number distribution:

$$
\sigma_M^2 = M_n M_w - M_n^2 = M_n^2\!\left(\frac{M_w}{M_n} - 1\right) = M_n^2 (Đ - 1) \implies \sigma_M = M_n \sqrt{Đ - 1}.
$$

Because variance is strictly non-negative ($\sigma_M^2 \ge 0$), Cauchy–Schwarz guarantees $M_z \ge M_w \ge M_n$ and $Đ \ge 1$, with equality $Đ = 1$ occurring exclusively for a perfectly monodisperse sequence-defined biopolymer (such as a single recombinant elastin-like polypeptide or synthetic plasmid). Even an apparently modest dispersity $Đ = 1.64$ corresponds to a huge standard deviation $\sigma_M = 0.80\,M_n$!

### 2. Intrinsic viscosity and the Mark–Houwink–Sakurada equation

In dilute polymer solutions below overlap concentration $c^*$, isolated coils perturb viscous solvent streamlines. Expanding relative solution viscosity $\eta / \eta_s$ in mass concentration $c$ defines the **intrinsic viscosity** $[\eta]$ (units of inverse concentration, commonly $\mathrm{mL/g}$):

$$
[\eta] = \lim_{c \to 0} \frac{\eta - \eta_s}{\eta_s c}.
$$

Modeling each solvated polymer coil as an impermeable Einstein hydrodynamic sphere of volume $V_h \propto R_g^3$ yields the Flory–Fox viscosity relation $[\eta] \propto V_h / M \propto R_g^3 / M$. Because chain radius scales with degree of polymerization as $R_g \propto M^\nu$ (with Flory exponent $\nu = 0.50$ in a theta solvent, $\nu \approx 0.588\text{–}0.60$ in a good solvent, and $\nu \to 1$ for rigid rods), substituting $R_g^3 \propto M^{3\nu}$ produces the **Mark–Houwink–Sakurada (MHS) equation**:

$$
[\eta] = K M^a, \qquad a = 3\nu - 1.
$$

Hence $a = 0.50$ diagnoses an ideal unperturbed theta coil, $a \approx 0.65\text{–}0.80$ characterizes expanded flexible bioink chains such as aqueous PEG, dextran, or hyaluronic acid in good solvent, and $a \to 1.8\text{–}2.0$ flags stiff rodlike helical triple-stranded collagen or xanthan. Because $[\eta]$ depends on $M^a$, dilute viscometry of a polydisperse sample yields the viscosity-average molar mass $M_v = \left(\sum w_i M_i^a\right)^{1/a}$, which always lies between $M_n$ and $M_w$ (and equals $M_w$ if $a = 1$).

### 3. Size-exclusion chromatography (SEC) and Benoit universal calibration

Size-exclusion chromatography (SEC, also called gel permeation chromatography, GPC) pumps dilute polymer solution through porous crosslinked bead columns. Separation is purely entropic (zero enthalpic adsorption in ideal SEC): large coils access only a tiny fraction of pore volume ($K_{\mathrm{SEC}} \to 0$) and elute early, whereas small coils diffuse deeply into narrow pores ($K_{\mathrm{SEC}} \to 1$) and elute late. Critically, column partitioning responds to **hydrodynamic volume** $V_h$, not dry molar mass! From the Einstein sphere relation $[\eta] = \frac{5}{2} N_A V_h / M$, hydrodynamic volume is directly proportional to the product $[\eta] M$:

$$
J(M) = [\eta] M = K M^{a + 1} \propto V_h.
$$

Benoit's **universal calibration law** proves that plotting $\log_{10}([\eta] M)$ against elution volume $V_e$ collapses diverse linear polymers onto one column-specific master curve. If a column is calibrated solely with linear standards (subscript $1$) via refractive-index detection alone, inferring an unknown analyte's molar mass (subscript $2$) at matched elution volume requires matching hydrodynamic volume $K_1 M_1^{a_1 + 1} = K_2 M_2^{a_2 + 1}$—or, far better in modern biofabrication metrology (NIST-aligned practice), coupling SEC inline with **multi-angle laser light scattering (MALS)** and a differential viscometer so each narrow elution slice reports absolute $M_i$, $R_{g,i}$, and $[\eta]_i$ simultaneously!

## Fully worked example

Evaluate five synthetic hydrogel-precursor molar-mass benchmarks:

1. **Bimodal PEG blend $M_n$ ($x_1 = 0.600$ at $M_1 = 20{,}000\ \mathrm{g/mol}$, $x_2 = 0.400$ at $M_2 = 80{,}000\ \mathrm{g/mol}$) vs. equimolar ($0.500 / 0.500$):**
   $$
   M_n = (0.600)(20{,}000) + (0.400)(80{,}000) = 12{,}000 + 32{,}000 = 44{,}000\ \mathrm{g/mol}.
   $$
   For an equimolar $0.500 / 0.500$ blend of the same two chains:
   $$
   M_n = (0.500)(20{,}000) + (0.500)(80{,}000) = 10{,}000 + 40{,}000 = 50{,}000\ \mathrm{g/mol}.
   $$

2. **Weight-average molar mass $M_w$ and dispersity $Đ$ of the $0.600 / 0.400$ bimodal PEG blend:**
   $$
   M_w = \frac{(0.600)(20{,}000)^2 + (0.400)(80{,}000)^2}{44{,}000} = \frac{2.40 \times 10^{8} + 2.56 \times 10^{9}}{44{,}000} = \frac{2.80 \times 10^{9}}{44{,}000} = 63{,}636\ \mathrm{g/mol},
   $$
   $$
   Đ = \frac{M_w}{M_n} = \frac{63{,}636}{44{,}000} = 1.446.
   $$
   Even though $60\%$ of chains by number are $20{,}000\ \mathrm{g/mol}$, the heavier $80{,}000\ \mathrm{g/mol}$ subpopulation carries $32{,}000 / 44{,}000 = 72.7\%$ of the total mass and pulls $M_w$ strongly upward!

3. **Harmonic number-average $M_n$ of an equal-mass blend ($w_1 = w_2 = 0.500$ of $10{,}000$ and $50{,}000\ \mathrm{g/mol}$):**
   $$
   \frac{1}{M_n} = \frac{0.500}{10{,}000} + \frac{0.500}{50{,}000} = 0.0000500 + 0.0000100 = 0.0000600\ \mathrm{mol/g} \implies M_n = 16{,}667\ \mathrm{g/mol},
   $$
   whereas $M_w = (0.500)(10{,}000) + (0.500)(50{,}000) = 30{,}000\ \mathrm{g/mol}$, giving broad dispersity $Đ = 30{,}000 / 16{,}667 = 1.800$.

4. **Mark–Houwink intrinsic viscosity ($K = 0.0125\ \mathrm{mL/g}$, $a = 0.750$, $M = 10{,}000\ \mathrm{g/mol}$):**
   Since $10{,}000 = 10^4$, raising to $0.750$ gives $10^3 = 1{,}000$:
   $$
   [\eta] = (0.0125\ \mathrm{mL/g})(10{,}000)^{0.750} = (0.0125)(1{,}000) = 12.50\ \mathrm{mL/g}.
   $$

5. **Standard deviation $\sigma_M$ from SEC–MALS ($M_n = 40{,}000\ \mathrm{g/mol}$, $Đ = 1.640$):**
   $$
   \sigma_M = M_n \sqrt{Đ - 1} = (40{,}000\ \mathrm{g/mol})\sqrt{0.640} = (40{,}000)(0.800) = 32{,}000\ \mathrm{g/mol}.
   $$

## Regimes and model breakdown

Polymer molar-mass metrology fails whenever analytical assumptions silently break down:

- **Branched, star, and hyperbranched architectures:** A 4-arm or 8-arm star PEG macromer has a substantially smaller hydrodynamic radius $R_h$ than a linear PEG chain of identical molar mass $M$ (shrinking factor $g = R_{g,\mathrm{br}}^2 / R_{g,\mathrm{lin}}^2 < 1$). Conventional RI-only SEC against linear standards therefore **systematically underestimates** the true molar mass of star macromers and branched gel precursors unless MALS absolute detection is coupled inline!
- **Polyelectrolyte screening and column adsorption:** Charged biofabrication polysaccharides (alginate, hyaluronic acid, chitosan) expand dramatically in low-salt eluents (polyelectrolyte effect) and suffer electrostatic Donnan exclusion from negatively charged silica/hydroxylated column packings, distorting chromatograms unless buffered with sufficient supporting electrolyte (e.g., $0.1\text{–}0.2\ \mathrm{M}\ \mathrm{NaNO_3}$).
- **Shear degradation and axial band broadening:** Very high-molar-mass chains ($M > 2 \times 10^6\ \mathrm{g/mol}$, common in native hyaluronic acid) can undergo mechanical chain scission inside high-pressure SEC frits and narrow tubing, artificially clipping the high-$M$ tail and lowering measured $M_w$ and $M_z$. Conversely, axial dispersion broadens narrow peaks and inflates apparent $Đ$.
- **Concentration-dependent light scattering:** Extracting $M_w$ from MALS requires either negligible sample dilution inside the SEC slice or explicit Zimm/Berry extrapolation using the second virial coefficient $A_2$ and accurate differential refractive-index increment $dn/dc$ measured in the exact dialyzed mobile phase.

All polymer blends, intrinsic viscosities, and chromatogram parameters above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero ISO 10993, cGMP, or clinical biomaterial release claims.
