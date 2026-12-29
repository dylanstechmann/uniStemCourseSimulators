# Flory–Rehner Equilibrium Hydrogel Swelling, $M_c$, Mesh Size $\xi$ & Hindered Solute Diffusivity

## Learning aims

A dry crosslinked PEGDA or GelMA polymer film immersed in water can imbibe ten to thirty times its dry weight in aqueous buffer without dissolving, stabilizing into a soft, hydrated hydrogel whose water content mimics native extracellular matrix. Yet that swelling introduces a central biofabrication engineering tension: tightening crosslink density (decreasing $M_c$) stiffens the scaffold to resist structural collapse, **simultaneously shrinking equilibrium swelling ratio $Q$ and mesh size $\xi$** until essential growth factors, antibodies, or matrix proteins experience severe steric hindrance! Quantitative hydrogel design requires coupling Flory–Huggins mixing thermodynamics (Module 5) directly with rubber-elastic network retraction (Module 6) to predict equilibrium swelling, swollen stiffness $G_{\mathrm{sw}}$, mesh size $\xi$, and hindered solute diffusivity $D_g / D_0$.

This module converts gravimetric mass swelling $Q_m$ to volumetric swelling $Q = 1 / \phi_2$, derives the neutral **Flory–Rehner equilibrium swelling equation**, notes the **Peppas–Merrill** relaxed-state $\phi_0$ correction for hydrogels crosslinked in solution and the **Donnan ionic osmotic term** $\Pi_{\mathrm{ion}}$ for polyelectrolyte gels like alginate, derives the swollen-state shear modulus $G_{\mathrm{sw}} = (\rho_p R T / M_c)\phi_2^{1/3}$, computes the **Canal–Peppas mesh size** $\xi = Q^{1/3} \bar{r}_0$, and evaluates **Lustig–Peppas free-volume hindered solute transport**. All hydrogel formulations and transport constants are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-implant.

## Volumetric swelling and thermodynamic pressure equilibrium

Experimentally, one weighs a swollen hydrogel ($W_{\mathrm{wet}}$) and its lyophilized dry polymer mass ($W_{\mathrm{dry}}$) to obtain the gravimetric mass swelling ratio $Q_m = W_{\mathrm{wet}} / W_{\mathrm{dry}}$. Assuming additive volumes of dry polymer (density $\rho_p$) and absorbed solvent (density $\rho_s$), the **equilibrium volumetric swelling ratio** $Q = V_{\mathrm{wet}} / V_{\mathrm{dry}} = 1 / \phi_2$ follows immediately:

$$
Q = \frac{1}{\phi_2} = \frac{W_{\mathrm{dry}} / \rho_p + (W_{\mathrm{wet}} - W_{\mathrm{dry}}) / \rho_s}{W_{\mathrm{dry}} / \rho_p} = 1 + \frac{\rho_p}{\rho_s}(Q_m - 1).
$$

Why does swelling stop at a finite equilibrium volume fraction $\phi_2$ rather than proceeding to infinite dilution? Because total Helmholtz free energy sums two opposing thermodynamic terms (plus a third Donnan term when chains carry fixed ionizable charges):

$$
\Delta F_{\mathrm{tot}} = \Delta F_{\mathrm{mix}} + \Delta F_{\mathrm{el}} \ (+ \Delta F_{\mathrm{ion}}) \implies \Pi_{\mathrm{tot}} = \Pi_{\mathrm{mix}} + \Pi_{\mathrm{el}} \ (+ \Pi_{\mathrm{ion}}) = 0.
$$

Favorable polymer–water mixing drives water inward ($\Pi_{\mathrm{mix}} > 0$), expanding the network isotropically ($\lambda_x = \lambda_y = \lambda_z = \phi_2^{-1/3} = Q^{1/3}$), while stretching the covalent network strands generates an inward entropic elastic retraction pressure ($\Pi_{\mathrm{el}} < 0$). Equilibrium locks in where $\Pi_{\mathrm{mix}} + \Pi_{\mathrm{el}} = 0$.

## Derivation: Flory–Rehner balance, swollen modulus, mesh size $\xi$ & Lustig–Peppas diffusivity

### 1. Neutral dry-state Flory–Rehner equation and high-swelling scaling

Setting total solvent chemical potential shift $\Delta \mu_1 = \Delta \mu_{1,\mathrm{mix}} + \Delta \mu_{1,\mathrm{el}} = 0$ for an infinite-molecular-weight neutral network crosslinked in the dry state ($\phi_0 = 1$, neglecting chain ends) combines Flory–Huggins mixing (with $N \to \infty$) and affine isotropic swelling elasticity (including Flory's $\phi_2/2$ junction-volume entropy term):

$$
-\left[\ln(1 - \phi_2) + \phi_2 + \chi \phi_2^2\right] = \frac{\rho_p V_1}{M_c}\!\left(\phi_2^{1/3} - \frac{\phi_2}{2}\right),
$$

where $V_1 \approx 1.80 \times 10^{-5}\ \mathrm{m^3/mol}$ is the molar volume of liquid water and $\rho_p$ is dry polymer density (in consistent mass/volume units with $M_c$). Solving explicitly for $M_c$ turns a simple gravimetric swelling measurement into a direct molecular assay of crosslink spacing! Furthermore, in the high-swelling good-solvent limit ($\phi_2 \ll 1$, $\chi < 0.5$), Taylor expanding $-\ln(1 - \phi_2) - \phi_2 \approx \frac{1}{2}\phi_2^2$ yields:

$$
\left(\frac{1}{2} - \chi\right)\phi_2^2 \approx \frac{\rho_p V_1}{M_c}\,\phi_2^{1/3} \implies Q = \phi_2^{-1} \propto \left[\left(\frac{1}{2} - \chi\right) M_c\right]^{3/5}.
$$

Two vital extensions govern real biofabrication gels:
- **Peppas–Merrill solution-crosslinked correction:** Hydrogels photocrosslinked in aqueous precursor solution at volume fraction $\phi_0 < 1$ (e.g., $10\%$ GelMA, $\phi_0 \approx 0.10$) are relaxed at $\phi_0$ rather than $\phi = 1$; replacing $(\phi_2^{1/3} - \phi_2/2)$ with $\phi_0 [(\phi_2 / \phi_0)^{1/3} - \phi_2 / (2\phi_0)]$ corrects the reference chain dimensions!
- **Donnan ionic swelling ($\Pi_{\mathrm{ion}}$):** In anionic gels (alginate, hyaluronic acid, poly(acrylic acid)), fixed polyion charges trap mobile counterions inside the gel to preserve electroneutrality, creating a powerful outward Donnan osmotic pressure $\Pi_{\mathrm{ion}} \approx R T \sum_i (c_{i,\mathrm{gel}} - c_{i,\mathrm{bath}})$. Raising external NaCl concentration from $1\ \mathrm{mM}$ to $150\ \mathrm{mM}$ floods the bath with mobile ions, collapsing $\Pi_{\mathrm{ion}}$ and shrinking the gel sharply!

### 2. Swollen-state shear modulus $G_{\mathrm{sw}}$

When a dry-crosslinked affine network swells isotropically by factor $\lambda_s = \phi_2^{-1/3}$ prior to mechanical testing, strand number density dilutes by $\phi_2$ while strand pre-stretch raises elastic energy per strand by $\lambda_s^2 = \phi_2^{-2/3}$, leaving net swollen shear modulus scaling as $\phi_2 \cdot \phi_2^{-2/3} = \phi_2^{1/3}$:

$$
G_{\mathrm{sw}} = \frac{\rho_p R T}{M_c}\,\phi_2^{1/3}.
$$

### 3. Canal–Peppas mesh size $\xi$ and Lustig–Peppas hindered solute diffusivity

The average linear pore opening between consecutive crosslinks—the **hydrogel mesh size** $\xi$—expands affinely from the unperturbed RMS strand end-to-end distance $\bar{r}_0 = l\sqrt{C_n (2 M_c / M_r)}$ by the linear swelling factor $Q^{1/3} = \phi_2^{-1/3}$:

$$
\xi = Q^{1/3}\,\bar{r}_0 = \phi_2^{-1/3}\,\bar{r}_0.
$$

For a spherical solute (oxygen, glucose, growth factor, or antibody) of hydrodynamic radius $r_s$ and free aqueous diffusivity $D_0$, the **Lustig–Peppas free-volume transport model** combines steric mesh-sieving probability $(1 - r_s / \xi)$ with the solvent free-volume hopping probability $\exp(-Y / (Q - 1))$ (with shape factor $Y \approx 1$):

$$
\frac{D_g}{D_0} = \left(1 - \frac{r_s}{\xi}\right)\exp\!\left(-\frac{Y}{Q - 1}\right) \qquad (r_s < \xi).
$$

Small nutrients like $\mathrm{O_2}$ ($r_s \approx 0.15\ \mathrm{nm}$) diffuse nearly unimpeded ($D_g / D_0 \approx 0.8\text{–}0.9$), whereas $3\text{–}6\ \mathrm{nm}$ growth factors and antibodies slow steeply and halt sterically as $r_s \to \xi$!

## Fully worked example

Evaluate five synthetic hydrogel swelling, mesh-size, and transport benchmarks:

1. **Volumetric swelling ratio $Q$ ($\rho_p = 1.20\ \mathrm{g/cm^3}$, $\rho_s = 1.00\ \mathrm{g/cm^3}$) at $Q_m = 10.0$ vs. $16.0$:**
   $$
   Q(10.0) = 1 + (1.20)(10.0 - 1) = 11.80, \qquad Q(16.0) = 1 + (1.20)(16.0 - 1) = 19.00.
   $$

2. **Flory–Rehner $M_c$ ($\phi_2 = 0.100$, $\chi = 0.450$, $\rho_p = 1.20 \times 10^6\ \mathrm{g/m^3}$, $V_1 = 1.80 \times 10^{-5}\ \mathrm{m^3/mol}$):**
   Mixing term:
   $$
   -\left[\ln(0.900) + 0.100 + (0.450)(0.100)^2\right] = -\left[-0.105361 + 0.100000 + 0.004500\right] = 0.00086052.
   $$
   Elastic factor $\phi_2^{1/3} - \phi_2/2 = 0.464159 - 0.050000 = 0.414159$ and $\rho_p V_1 = 21.60\ \mathrm{g/mol}$:
   $$
   M_c = \frac{(21.60)(0.414159)}{0.00086052} = 10{,}396\ \mathrm{g/mol}.
   $$

3. **Canal–Peppas mesh size ($Q = 27.0$, $\bar{r}_0 = 4.50\ \mathrm{nm}$):**
   $$
   \xi = (27.0)^{1/3}(4.50\ \mathrm{nm}) = (3.00)(4.50) = 13.50\ \mathrm{nm}.
   $$

4. **Lustig–Peppas hindered growth-factor diffusivity ($D_0 = 80.0\ \mu\mathrm{m^2/s}$, $r_s = 3.00\ \mathrm{nm}$, $\xi = 12.0\ \mathrm{nm}$, $Q = 11.0$, $Y = 1.00$):**
   $$
   D_g = (80.0\ \mu\mathrm{m^2/s})\!\left(1 - \frac{3.00}{12.0}\right)\exp\!\left(-\frac{1.00}{11.0 - 1}\right) = (80.0)(0.750)(0.90484) = 54.29\ \mu\mathrm{m^2/s}.
   $$

5. **Swollen affine shear modulus ($T = 310.15\ \mathrm{K}$, $\rho_p = 1{,}200\ \mathrm{kg/m^3}$, $M_c = 100.0\ \mathrm{kg/mol}$, $\phi_2 = 0.125$):**
   Noting $(0.125)^{1/3} = 0.500$:
   $$
   G_{\mathrm{sw}} = \frac{(1{,}200)(8.31446)(310.15)}{100.0}\,(0.500) = (30{,}944)(0.500) = 15{,}472\ \mathrm{Pa}.
   $$

## Regimes and model breakdown

Applying Flory–Rehner and Lustig–Peppas carelessly in biofabrication invites four systematic errors:

- **Sensitive cancellation in $\ln(1 - \phi_2) + \phi_2 + \chi \phi_2^2$:** Notice in Benchmark 2 above that $0.0008605$ emerges from canceling $-0.10536$ against $+0.10450$! A mere $\pm 0.02$ uncertainty in $\chi$ shifts inferred $M_c$ by over $25\%$! Always pair gravimetric swelling with independent oscillatory rheometry $G_{\mathrm{sw}}$ to cross-check crosslink density.
- **Spatial mesh heterogeneity in chain-growth photo-gels:** Chain-growth PEGDA and GelMA form dense hydrophobic poly(acrylate) clusters separated by wide voids, so bulk-averaged $\xi$ underestimates fast percolation channels while overestimating local matrix stiffness felt by integrins.
- **Specific solute–polymer binding:** Electrostatic attraction between cationic growth factors (e.g., VEGF, bFGF) and anionic heparin-functionalized hydrogels retards transport orders of magnitude beyond steric Lustig–Peppas sieving via reversible affinity binding!
- **Swelling-induced residual stress and buckling:** When a swelling hydrogel is bonded to a rigid substrate or printed next to a stiffer non-swelling polymer, constrained swelling generates compressive biaxial stress that drives surface creasing, delamination, or microchannel collapse.

All swelling ratios, crosslink densities, mesh sizes, and diffusivities above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical or ISO 10993 claims.
