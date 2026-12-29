# Multi-Material & Sacrificial Vascular-Channel Biofabrication, Shrinkage & Dimensional Tolerance Audits

## Learning aims

Fabricating millimeter-to-centimeter-scale cell-laden tissue constructs runs headlong into one unforgiving physical wall: **molecular oxygen diffusion**. Metabolically active parenchymal cells consume dissolved $\mathrm{O_2}$ so rapidly that any cell sitting more than $100\text{–}200\ \mu\mathrm{m}$ from a perfused blood vessel or open medium channel suffocates in an anoxic necrotic core! Biofabrication solves thick-tissue transport by embedding **sacrificial (fugitive) vascular templates**—such as thermally liquefying Pluronic F-127, water-dissolving carbohydrate glass, or gelatin printed inside a FRESH yield-stress support bath—and flushing them out after matrix crosslinking to leave perfusable microchannels. Yet even a well-designed vascular network fails if post-cure hydrogel shrinkage narrows lumen radii by $10\%$ (spiking Poiseuille perfusion pressure by $+52.4\%$!) or if DLP overcure clogs overhanging roofs!

This module derives the planar metabolic oxygen diffusion ceiling $L_{\mathrm{O2}} = \sqrt{2 D_{\mathrm{O2}} C_0 / R_{\mathrm{met}}}$, applies Hagen–Poiseuille microvascular pressure drop and endothelial wall shear stress ($\tau_w = 4\mu Q / (\pi R^3)$), derives isotropic volumetric-to-linear **CAD shrinkage pre-compensation** ($L_{\mathrm{CAD}} = L_{\mathrm{target}} / s_{\mathrm{lin}}$), evaluates statistical dimensional **process capability** $C_{pk}$, and guides hands-on reconciliation of `data/photocuring-swelling-audit-synthetic.csv` (quarantining missing-caliper row `D10` and ambient-oxygen-inhibited row `D11`). All vascular dimensions, shrinkage logs, and perfusion figures are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-implant.

## Avascular oxygen limits and sacrificial vascular templating

Consider a planar slab of cell-laden hydrogel supplied with dissolved oxygen at concentration $C_0 \approx 0.200\ \mathrm{mol/m^3}$ (air-equilibrated culture medium at $310.15\ \mathrm{K}$) along a perfused channel boundary ($x = 0$), with zero-order cellular volumetric metabolic uptake $R_{\mathrm{met}} = q_{\mathrm{O2}} \rho_{\mathrm{cell}}$ and effective hydrogel diffusivity $D_{\mathrm{O2}}$. Solving steady 1D reaction-diffusion $D_{\mathrm{O2}} \frac{d^2 C}{dx^2} = R_{\mathrm{met}}$ subject to $C(0) = C_0$ and zero flux ($dC/dx = 0$) at the anoxic plane $x = L_{\mathrm{O2}}$ where $C(L_{\mathrm{O2}}) = 0$ yields the exact **planar anoxic diffusion ceiling**:

$$
C(x) = C_0 - \frac{R_{\mathrm{met}}}{2 D_{\mathrm{O2}}}\!\left(2 L_{\mathrm{O2}} x - x^2\right) \implies L_{\mathrm{O2}} = \sqrt{\frac{2 D_{\mathrm{O2}} C_0}{R_{\mathrm{met}}}}.
$$

Between two parallel perfused channels, center-to-center inter-channel spacing must stay below $2 L_{\mathrm{O2}}$ ($\sim 300\text{–}400\ \mu\mathrm{m}$ at typical tissue cell densities)! Two complementary additive architectures build such embedded lumens:
- **Fugitive sacrificial inks:** Printing Pluronic F-127 (LCST micellar gel solid at $25\text{–}37^\circ\mathrm{C}$, liquid at $4^\circ\mathrm{C}$ for gentle flushing) or coated carbohydrate glass (dissolving in aqueous medium), casting bulk cell-laden GelMA or fibrin around it, crosslinking, and evacuating the fugitive core.
- **Embedded support-bath bioprinting (FRESH):** Extruding soft hydrogels directly inside a Bingham-plastic gelatin microparticle slurry that yields locally around the translating needle and self-heals instantaneously behind it—supporting overhanging vascular bifurcations in 3D until gentle warming melts the bath away!

## Derivation: Perfused channel shear, shrinkage pre-compensation, $C_{pk}$ & synthetic CSV reconciliation

### 1. Perfused channel Poiseuille hydraulics and $R^{-4}$ shrinkage amplification

Under laminar perfusion of aqueous medium (viscosity $\mu \approx 0.00100\ \mathrm{Pa\cdot s}$) at flow rate $Q$ through a circular sacrificial lumen of radius $R$ and length $L$, Hagen–Poiseuille mechanics gives:

$$
\Delta P = \frac{8 \mu L Q}{\pi R^4}, \qquad \tau_w = \frac{4 \mu Q}{\pi R^3}.
$$

Endothelial linings respond sensitively to wall shear stress (venous $0.1\text{–}0.5\ \mathrm{Pa}$, arterial $1.0\text{–}2.0\ \mathrm{Pa}$). Now suppose crosslinking polymerization shrinkage or osmotic deswelling contracts construct volume isotropically from $V_0$ to $V_{\mathrm{final}}$. The **isotropic linear scale factor** $s_{\mathrm{lin}}$ and required pre-compensated CAD dimension $L_{\mathrm{CAD}}$ are:

$$
s_{\mathrm{lin}} = \left(\frac{V_{\mathrm{final}}}{V_0}\right)^{1/3}, \qquad L_{\mathrm{CAD}} = \frac{L_{\mathrm{target}}}{s_{\mathrm{lin}}}.
$$

If shrinkage goes uncompensated ($R_{\mathrm{final}} = s_{\mathrm{lin}} R_0$), fixed-flow perfusion pressure jumps by **$s_{\mathrm{lin}}^{-4}$** and wall shear stress jumps by **$s_{\mathrm{lin}}^{-3}$**! Just $10\%$ linear contraction ($s_{\mathrm{lin}} = 0.900$, corresponding to $27.1\%$ volumetric shrinkage) spikes pressure drop by $1 / 0.900^4 = 1.524\times$ ($+52.4\%$), risking lumen rupture or manifold leakage!

### 2. Dimensional process capability $C_{pk}$ and bench CSV reconciliation (`data/photocuring-swelling-audit-synthetic.csv`)

Following NIST additive biofabrication metrology principles, verifying repeatable construct geometry against lower and upper specification limits ($\mathrm{LSL}, \mathrm{USL}$) uses the **process capability index** $C_{pk}$, which penalizes both variance ($\sigma$) and mean off-centering ($\bar{x}$):

$$
C_{pk} = \min\!\left(\frac{\mathrm{USL} - \bar{x}}{3\sigma},\ \frac{\bar{x} - \mathrm{LSL}}{3\sigma}\right).
$$

In `data/photocuring-swelling-audit-synthetic.csv`, eleven DLP calibration rows span three resin batches (`pegda_10pct`, `gelma_10pct`, `gelma_tartrazine`, three clean replicates each) plus two explicitly flagged audit rows:
- **`D10` (`missing_batch`, `missing-caliper`):** Optical profiler dropout leaves cure depth and shrinkage blank; keep blank un-imputed!
- **`D11` (`o2_inhibited`, `oxygen-inhibition`):** Ambient $\mathrm{O_2}$ radical quenching delaminated the surface ($C_d = 18.0\ \mu\mathrm{m}$, shrinkage $14.50\%$); quarantine strictly from clean batch statistics!
Retaining only the clean replicates yields exact batch means: `pegda_10pct` ($110.0\ \mu\mathrm{m}$, $4.20\%$), `gelma_10pct` ($165.0\ \mu\mathrm{m}$, $6.80\%$), and `gelma_tartrazine` ($75.0\ \mu\mathrm{m}$, $3.10\%$)—quantitatively proving how adding tartrazine photoabsorber simultaneously cuts Z-overcure and trims linear distortion!

## Fully worked example

Evaluate five synthetic vascular biofabrication and dimensional-tolerance benchmarks:

1. **Planar anoxic oxygen diffusion ceiling ($D_{\mathrm{O2}} = 2.00 \times 10^{-9}\ \mathrm{m^2/s}$, $C_0 = 0.200\ \mathrm{mol/m^3}$) at $R_{\mathrm{met}} = 0.0200$ vs. $0.0800\ \mathrm{mol/(m^3\cdot s)}$:**
   $$
   L_{\mathrm{O2}}(0.0200) = \sqrt{\frac{2(2.00 \times 10^{-9})(0.200)}{0.0200}} = \sqrt{4.00 \times 10^{-8}} = 2.00 \times 10^{-4}\ \mathrm{m} = 200.0\ \mu\mathrm{m}.
   $$
   Quadrupling metabolic cell density to $0.0800\ \mathrm{mol/(m^3\cdot s)}$ halves the anoxic ceiling to $L_{\mathrm{O2}} = 100.0\ \mu\mathrm{m}$.

2. **Isotropic CAD shrinkage pre-compensation ($V_{\mathrm{final}} / V_0 = 0.729$, target diameter $450.0\ \mu\mathrm{m}$):**
   $$
   s_{\mathrm{lin}} = (0.729)^{1/3} = 0.900, \qquad L_{\mathrm{CAD}} = \frac{450.0\ \mu\mathrm{m}}{0.900} = 500.0\ \mu\mathrm{m}.
   $$
   Without pre-compensation, shrinking by $s_{\mathrm{lin}} = 0.900$ inflates Poiseuille pressure by $1 / 0.900^4 = 1.524\times$.

3. **Perfused microchannel endothelial wall shear stress ($\mu = 0.00100\ \mathrm{Pa\cdot s}$, $Q = 1.5708 \times 10^{-9}\ \mathrm{m^3/s} = 0.500\pi\ \mathrm{mm^3/s}$, $R = 0.200\ \mathrm{mm} = 2.00 \times 10^{-4}\ \mathrm{m}$):**
   $$
   \tau_w = \frac{4(0.00100)(1.5708 \times 10^{-9})}{\pi (2.00 \times 10^{-4})^3} = \frac{6.2832 \times 10^{-12}}{2.5133 \times 10^{-11}} = 0.2500\ \mathrm{Pa}.
   $$

4. **Channel width process capability $C_{pk}$ ($\mathrm{LSL} = 470.0\ \mu\mathrm{m}$, $\mathrm{USL} = 530.0\ \mu\mathrm{m}$, $\bar{x} = 506.0\ \mu\mathrm{m}$, $\sigma = 6.00\ \mu\mathrm{m}$):**
   $$
   C_{pk} = \min\!\left(\frac{530.0 - 506.0}{3(6.00)},\ \frac{506.0 - 470.0}{3(6.00)}\right) = \min\!\left(\frac{24.0}{18.0},\ \frac{36.0}{18.0}\right) = \min(1.333,\ 2.000) = 1.333.
   $$

## Regimes and model breakdown

Analytical vascular and isotropic tolerance audits miss four important 3D biofabrication realities:

- **Anisotropic XY vs. Z shrinkage and multi-nozzle registration offsets:** Layer-by-layer printing aligns polymer chains along scan paths and varies cure degree across Z-slices, causing Z-shrinkage to differ from XY-shrinkage; industrial dimensional calibration therefore uses a three-axis scaling matrix $(s_x, s_y, s_z)$ plus toolhead registration offsets.
- **Axial oxygen depletion along long microchannels:** The 1D planar Krogh formula assumes constant lumen concentration $C_0$ along the entire channel length; at low perfusion Peclet numbers, upstream cells strip $\mathrm{O_2}$ from the perfusate so downstream tissue experiences hypoxia well before radial $L_{\mathrm{O2}}$!
- **Compliant hydrogel lumen dilation and poroelastic leakage:** Soft hydrogel walls expand elastically under perfusion pressure (reducing effective resistance nonlinearly) and leak transmural fluid into the surrounding porous matrix via Darcy filtration.
- **Cell-driven matrix contraction:** Fibroblasts and myofibroblasts exert active traction forces over days in culture, compacting collagen/fibrin gels by $20\text{–}60\%$ far beyond passive physicochemical swelling or curing shrinkage!

All vascular channels, oxygen ceilings, shrinkage factors, and CSV records above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical implantation or ISO 10993 claims.
