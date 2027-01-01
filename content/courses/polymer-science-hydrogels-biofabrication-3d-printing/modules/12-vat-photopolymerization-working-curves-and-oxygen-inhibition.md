# Vat Photopolymerization (SLA/DLP): Beer–Lambert Working Curves, Photoabsorbers & Oxygen Inhibition

## Learning aims

Extrusion bioprinting struggles to print sub-$100\ \mu\mathrm{m}$ branching microvascular lumens without nozzle clogging or lethal wall shear. **Vat photopolymerization**—encompassing laser stereolithography (SLA), digital light processing (DLP) micromirror projection, and continuous liquid interface production (CLIP)—bypasses nozzle shear completely by patterning 2D light cross-sections directly into a liquid photopolymerizable hydrogel vat (typically GelMA or PEGDA with visible-light water-soluble photoinitiator lithium phenyl-2,4,6-trimethylbenzoylphosphinate, **LAP**, excited at $405\ \mathrm{nm}$). Yet light introduces its own subtle optical physics: if light penetrates too deeply through transparent aqueous resin, overhanging roofs cure right through hollow channels below them, turning vascular networks into solid blocks!

This module derives **Jacobs' Beer–Lambert working curve** ($C_d = D_p \ln(E_0 / E_c)$), calculates exposure time $t_{\mathrm{exp}}$ and overcure print-through $\Delta z_{\mathrm{over}}$, shows how cytocompatible **photoabsorbers** (such as food dye tartrazine) tune penetration depth $D_p$ to sharpen Z-resolution, explains free-radical **oxygen inhibition** (both as an unwanted surface delamination artifact and as the engineered non-stick dead zone of CLIP), contrasts oxygen-tolerant step-growth **thiol–norbornene** photochemistry, and diagnoses lateral Mie scattering blur in dense cell suspensions. All resin optical parameters and working-curve replicates are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Optical attenuation and gelation threshold in a photopolymer vat

When collimated or projected irradiance $I_0$ ($\mathrm{W/m^2}$) illuminates the top or bottom window of a homogeneous resin for duration $t_{\mathrm{exp}}$ (surface exposure dose $E_0 = I_0 t_{\mathrm{exp}}$ in $\mathrm{J/m^2}$), absorption by photoinitiator $I$ and any added photoabsorber $A$ attenuates radiant energy exponentially with depth $z$ into the vat according to the **Beer–Lambert law**:

$$
E(z) = E_0 \exp\!\left(-\frac{z}{D_p}\right), \qquad \frac{1}{D_p} = \mu_{\mathrm{tot}} = \kappa_I [I] + \kappa_A [A] = 2.303\!\left(\varepsilon_I [I] + \varepsilon_A [A]\right),
$$

where $D_p = 1 / \mu_{\mathrm{tot}}$ is the characteristic $1/e$ **optical penetration depth** (Napierian attenuation length) and $\kappa_j = 2.303\,\varepsilon_j$ converts decadic molar extinction $\varepsilon_j$ into Napierian units.

Polymerization solidifies the resin into an insoluble gel wherever local accumulated photon dose $E(z)$ equals or exceeds the **critical gelation dose** $E_c$ required to overcome radical inhibitors and reach the gel-point conversion $p_c$ (Module 2).

## Derivation: Jacobs working curve, photoabsorber tuning, overcure & oxygen inhibition

### 1. Jacobs' working curve and required exposure time

Setting $E(C_d) = E_c$ at the solidified **cure depth** $z = C_d$ and solving for $C_d$ yields the foundational **Jacobs working-curve equation**:

$$
E_c = E_0 \exp\!\left(-\frac{C_d}{D_p}\right) \implies C_d = D_p \ln\!\left(\frac{E_0}{E_c}\right).
$$

Plotting experimental $C_d$ against $\ln(E_0)$ across multiple doses produces a straight line whose **slope equals $D_p$** and whose **horizontal intercept ($C_d = 0$) equals $\ln(E_c)$**. Rearranging for incident exposure time $t_{\mathrm{exp}}$ at projector irradiance $I_0$:

$$
E_0 = E_c \exp\!\left(\frac{C_d}{D_p}\right) \implies t_{\mathrm{exp}} = \frac{E_c}{I_0}\exp\!\left(\frac{C_d}{D_p}\right).
$$

Notice two dramatic engineering consequences of the logarithm:
1. Doubling exposure time adds only a fixed increment $D_p \ln 2 \approx 0.693\,D_p$ to cure depth.
2. Conversely, attempting to cure deep layers much thicker than $D_p$ demands exponentially exploding exposure times!

### 2. Interlayer bonding vs. hollow-channel print-through (photoabsorber design)

In layer-by-layer printing with nominal slice thickness $h_{\mathrm{layer}}$ (commonly $25\text{–}100\ \mu\mathrm{m}$), cure depth $C_d$ must exceed $h_{\mathrm{layer}}$ slightly—typically **$C_d / h_{\mathrm{layer}} \in [1.20, 1.80]$**—so newly cured voxels stitch covalently onto the underlying layer without delamination. Excess **overcure** $\Delta z_{\mathrm{over}} = C_d - h_{\mathrm{layer}}$ beyond $h_{\mathrm{layer}}$, however, penetrates straight into open horizontal fluid channels below an overhang roof! Adding a water-soluble cytocompatible **photoabsorber** (such as tartrazine at $405\ \mathrm{nm}$) increases attenuation additively:

$$
\frac{1}{D_p} = \frac{1}{D_{p,0}} + \kappa_A [A].
$$

Shrinking $D_p$ down toward $\sim 1\text{–}2\,h_{\mathrm{layer}}$ confines photopolymerization sharply near the focal plane, preserving open microvascular roofs while still achieving interlayer bonding—at the deliberate cost of higher exposure dose $E_0$.

### 3. Oxygen inhibition, CLIP dead zones, and cytocompatible wavelengths

In chain-growth methacrylate/acrylate bioresins (GelMA, PEGDA), dissolved molecular $\mathrm{O_2}$ reacts with carbon radicals roughly $10^4\times$ faster than vinyl monomers do, converting active radicals into sluggish peroxyl radicals ($\mathrm{R\text{-}OO}\cdot$) that halt propagation until local $\mathrm{O_2}$ is depleted! Uncontrolled ambient oxygen therefore raises effective $E_c$ and creates undercured tacky/delaminating top surfaces (see quarantined row `D11` in Module 15). **CLIP (Continuous Liquid Interface Production)** turns this liability into a breakthrough: projecting light upward through an oxygen-permeable fluoropolymer window sustains a steady $20\text{–}50\ \mu\mathrm{m}$ liquid **dead zone** where $\mathrm{O_2}$ prevents resin from sticking to the window, enabling fast continuous z-pulling!

Alternatively, **step-growth thiol–norbornene** photogels resist $\mathrm{O_2}$ inhibition because peroxyl radicals rapidly abstract hydrogen from thiol ($\text{–SH}$) groups to regenerate active thiyl radicals! For live-cell DLP bioprinting, $405\ \mathrm{nm}$ visible blue-violet light paired with water-soluble **LAP** photoinitiator avoids direct DNA pyrimidine-dimer photodamage caused by $254\text{–}310\ \mathrm{nm}$ UVB/UVC radiation.

## Fully worked example

Evaluate five synthetic SLA/DLP vat photopolymerization benchmarks:

1. **Jacobs cure depth ($D_p = 120.0\ \mu\mathrm{m}$, $E_c = 120.0\ \mathrm{J/m^2}$) at $E_0 = 600.0$ vs. $360.0\ \mathrm{J/m^2}$:**
   $$
   C_d(600.0) = (120.0\ \mu\mathrm{m})\ln\!\left(\frac{600.0}{120.0}\right) = (120.0)(1.6094) = 193.1\ \mu\mathrm{m},
   $$
   $$
   C_d(360.0) = (120.0\ \mu\mathrm{m})\ln\!\left(\frac{360.0}{120.0}\right) = (120.0)(1.0986) = 131.8\ \mu\mathrm{m}.
   $$
   At $\ln(E_0 / E_c) = 0.5, 1.0, 2.0$, the exact linear working curve yields replicate means $60.0, 120.0$, and $240.0\ \mu\mathrm{m}$.

2. **Required DLP exposure time ($C_d = 150.0\ \mu\mathrm{m}$, $D_p = 100.0\ \mu\mathrm{m}$, $E_c = 150.0\ \mathrm{J/m^2}$, $I_0 = 200.0\ \mathrm{W/m^2}$):**
   $$
   E_0 = (150.0\ \mathrm{J/m^2})\exp\!\left(\frac{150.0}{100.0}\right) = (150.0)(4.4817) = 672.25\ \mathrm{J/m^2},
   $$
   $$
   t_{\mathrm{exp}} = \frac{672.25\ \mathrm{J/m^2}}{200.0\ \mathrm{W/m^2}} = 3.361\ \mathrm{s}.
   $$

3. **Photoabsorber tuning of $D_p$ ($D_{p,0} = 400.0\ \mu\mathrm{m}$, $[A] = 1.50\ \mathrm{mM}$, $\kappa_A = 0.00500\ \mu\mathrm{m^{-1}/mM}$):**
   $$
   \frac{1}{D_p} = \frac{1}{400.0} + (0.00500)(1.50) = 0.00250 + 0.00750 = 0.0100\ \mu\mathrm{m^{-1}} \implies D_p = 100.0\ \mu\mathrm{m}.
   $$

4. **Overcure bleed-through excess ($h_{\mathrm{layer}} = 50.0\ \mu\mathrm{m}$, $D_p = 200.0\ \mu\mathrm{m}$, $E_0 / E_c = e = 2.71828$):**
   $$
   C_d = (200.0)\ln(e) = 200.0\ \mu\mathrm{m} \implies \Delta z_{\mathrm{over}} = 200.0 - 50.0 = 150.0\ \mu\mathrm{m},
   $$
   curing three full extra layers deep into an open hollow channel unless photoabsorber shrinks $D_p$!

## Regimes and model breakdown

Beer–Lambert 1D Jacobs theory loses accuracy in four practical DLP biofabrication regimes:

- **Cell-induced Mie light scattering:** At dense cellular loadings ($> 2 \times 10^7\ \mathrm{cells/mL}$), refractive-index contrast between intracellular organelles ($n \approx 1.38\text{–}1.42$) and aqueous hydrogel prepolymer ($n \approx 1.34$) scatters $405\ \mathrm{nm}$ light laterally, blurring fine XY features and shortening effective axial penetration unless refractive-index-matching additives (such as iodixanol) are formulated.
- **Photobleaching during thick exposures:** As LAP photoinitiator cleaves into non-absorbing fragments during exposure, resin transmittance increases dynamically mid-layer ($D_p(t)$ grows over time), curving high-dose working curves upward relative to constant-$D_p$ Beer–Lambert theory.
- **Dark polymerization and radical diffusion:** Reactive radicals diffuse laterally a few micrometers past projected pixel edges and continue propagating briefly after light shuts off, broadening sub-$25\ \mu\mathrm{m}$ micro-features.
- **Suction peel forces on bottom-up vats:** Detaching soft hydrogels ($G < 10\ \mathrm{kPa}$) from a rigid bottom vat window generates Stefan-adhesion suction stresses that can tear delicate constructs unless fluorinated non-stick films, oxygen dead zones, or top-down projection are used.

All optical depths, exposure times, and working-curve data above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero laser-safety licensing or ISO 10993 claims.
