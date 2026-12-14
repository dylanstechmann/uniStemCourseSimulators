# Construct Mass Transport Ceilings: Krogh Cylinders & Thiele Hypoxia Bounds

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Why Diffusion Limits Thick Tissue Constructs

Avogadro-scale cellularity in dense metabolically active parenchyma ($\rho_{\text{cell}} \sim 10^8\text{ cells/cm}^3$) imposes an acute oxygen-supply ceiling whenever vascular perfusion is absent. Unlike glucose, which circulates at millimolar concentration ($\sim 5\text{ mol/m}^3$), dissolved oxygen in aqueous culture medium or interstitial fluid equilibrates at roughly $C_0 \approx 0.18\text{–}0.22\text{ mol/m}^3$ ($0.18\text{–}0.22\text{ mM}$) under standard gas-phase partial pressures. Because oxygen diffusivity in hydrated hydrogels and soft tissues is $D_{O_2} \approx 1.5 \times 10^{-9}\text{ to } 2.5 \times 10^{-9}\text{ m}^2/\text{s}$ ($1500\text{–}2500\ \mu\text{m}^2/\text{s}$), diffusive supply is outpaced by cellular respiration over distances of only a few hundred micrometers.

## 2. Planar Slab and Spherical Tissueoid Critical Thicknesses

Consider a symmetric avascular planar construct of total thickness $2L$ (half-thickness $L$) bathed on both outer faces ($x = \pm L$) at fixed oxygen concentration $C_0$, with uniform volumetric oxygen consumption rate $Q = \rho_{\text{cell}} q_{O_2}$ ($\text{mol}/(\text{m}^3\cdot\text{s})$) in the zero-order Michaelis–Menten limit ($C \gg K_m$). At steady state in 1D:

$$D_{O_2} \frac{d^2 C}{dx^2} = Q, \qquad C(\pm L) = C_0, \qquad \left.\frac{dC}{dx}\right|_{x=0} = 0.$$

Integrating twice gives the parabolic concentration profile:

$$C(x) = C_0 - \frac{Q}{2 D_{O_2}} \left(L^2 - x^2\right).$$

At the midplane ($x = 0$), concentration reaches its minimum $C_{\text{min}} = C_0 - Q L^2 / (2 D_{O_2})$. Requiring $C_{\text{min}} \ge C_{\text{crit}}$ (the critical hypoxia threshold below which cells lose viability or switch to anaerobic arrest) yields the **planar penetration ceiling**:

$$L_{\text{max}} = \sqrt{\frac{2 D_{O_2} (C_0 - C_{\text{crit}})}{Q}}.$$

Defining the dimensionless **planar hypoxia number** (zero-order Thiele modulus squared) $\Gamma_{\text{slab}} = \frac{Q L^2}{2 D_{O_2} (C_0 - C_{\text{crit}})} = (L / L_{\text{max}})^2$, the core remains above $C_{\text{crit}}$ if and only if $\Gamma_{\text{slab}} \le 1$.

Now compare spherical geometry (an avascular cell spheroid or organoid of radius $R$): $\frac{D_{O_2}}{r^2} \frac{d}{dr}\left(r^2 \frac{dC}{dr}\right) = Q$ yields $C(r) = C_0 - \frac{Q}{6 D_{O_2}}(R^2 - r^2)$, so the spherical critical radius is larger by $\sqrt{3}$:

$$R_{\text{max,sphere}} = \sqrt{\frac{6 D_{O_2} (C_0 - C_{\text{crit}})}{Q}} = \sqrt{3}\,L_{\text{max}}.$$

## 3. First-Order Thiele Modulus and Michaelis–Menten Transition

When oxygen falls near or below the respiratory half-saturation constant $K_m$ (typically $K_m \approx 0.005\text{–}0.020\text{ mol/m}^3$), cellular consumption follows Michaelis–Menten kinetics:

$$R(C) = \frac{Q_{\text{max}} C}{K_m + C}.$$

In the low-oxygen linear regime ($C \ll K_m$), $R(C) \approx k_1 C$ with $k_1 = Q_{\text{max}} / K_m$. Nondimensionalizing the planar reaction–diffusion balance gives the **first-order Thiele modulus** $\Phi$:

$$\Phi = L \sqrt{\frac{k_1}{D_{O_2}}} = L \sqrt{\frac{Q_{\text{max}}}{D_{O_2} K_m}},$$

and the **effectiveness factor** $\eta = \frac{\tanh(\Phi)}{\Phi}$, representing the ratio of actual total construct consumption to the hypothetical consumption if the entire slab saw $C_0$. When $\Phi \ll 1$, transport is reaction-limited ($\eta \approx 1$); when $\Phi \gg 1$, transport is diffusion-limited ($\eta \approx 1/\Phi$) and interior cells starve.

## 4. The Krogh Tissue Cylinder Model

For vascularized constructs perforated by parallel microchannels or capillaries of radius $r_c$ supplying a surrounding tissue cylinder of outer radius $R_K$ (half the inter-capillary spacing), cylindrical symmetry gives:

$$\frac{D_{O_2}}{r} \frac{d}{dr}\left(r \frac{dC}{dr}\right) = Q, \qquad C(r_c) = C_0, \qquad \left.\frac{dC}{dr}\right|_{r=R_K} = 0.$$

Integrating with the zero-flux outer boundary condition yields the classic **Krogh–Erlang equation**:

$$C(r) = C_0 - \frac{Q}{4 D_{O_2}} \left[2 R_K^2 \ln\!\left(\frac{r}{r_c}\right) - \left(r^2 - r_c^2\right)\right].$$

At the lethal corner $r = R_K$, the concentration drop is $\Delta C = \frac{Q}{4 D_{O_2}}\left[2 R_K^2 \ln(R_K / r_c) - (R_K^2 - r_c^2)\right]$. Notice that because of the logarithmic term $2 R_K^2 \ln(R_K / r_c)$, shrinking vessel radius $r_c$ at fixed $R_K$ worsens radial transport resistance—a central constraint when patterning perfusable microchannels.

## 5. Worked Example: Slab Ceiling, Spherical Shift, and Krogh Drop

Consider a synthetic construct with $D_{O_2} = 2000\ \mu\text{m}^2/\text{s}$, boundary oxygen $C_0 = 0.200\text{ mol/m}^3$, hypoxia threshold $C_{\text{crit}} = 0.020\text{ mol/m}^3$, and cellular demand $Q = 0.018\text{ mol}/(\text{m}^3\cdot\text{s})$.

1. **Planar ceiling:**
   $$L_{\text{max}} = \sqrt{\frac{2 \times 2000 \times (0.200 - 0.020)}{0.018}} = \sqrt{\frac{720}{0.018}} = \sqrt{40000} = 200.0\ \mu\text{m}.$$
   Thus a symmetrically perfused slab cannot exceed $2 L_{\text{max}} = 400.0\ \mu\text{m}$ total thickness without core hypoxia. For a half-thickness $L = 250.0\ \mu\text{m}$, $\Gamma_{\text{slab}} = (250.0 / 200.0)^2 = 1.5625 > 1$, guaranteeing an anoxic interior.
2. **Spherical organoid ceiling:**
   $$R_{\text{max,sphere}} = \sqrt{3} \times 200.0 = 346.4\ \mu\text{m}.$$
3. **Krogh cylinder drop:** For a microchannel of radius $r_c = 25.0\ \mu\text{m}$ serving tissue radius $R_K = 100.0\ \mu\text{m}$ ($R_K / r_c = 4.00$):
   $$\Delta C = \frac{0.018}{4 \times 2000} \left[2(100^2)\ln(4.00) - (100^2 - 25^2)\right] = 2.25 \times 10^{-6} \times [27725.9 - 9375] = 0.0413\text{ mol/m}^3.$$
   Hence $C(R_K) = 0.200 - 0.0413 = 0.1587\text{ mol/m}^3 > 0.020\text{ mol/m}^3$, maintaining oxygenation throughout the Krogh cylinder.

## 6. Model Boundaries

Zero-order and Krogh steady-state solutions neglect axial oxygen depletion along the capillary length, convective interstitial flow, and metabolic adaptation (hypoxia-inducible factor switching that reduces $Q$ at low $C$). These synthetic derivations define transport ceilings only and prescribe no clinical oxygen targets or patient perfusion parameters.
