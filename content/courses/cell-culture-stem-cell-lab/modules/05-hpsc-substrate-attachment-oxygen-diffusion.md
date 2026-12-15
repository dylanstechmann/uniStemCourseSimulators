# hPSC/iPSC Substrate Attachment Mechanics and Aggregate Oxygen Reaction–Diffusion Limits

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no feeder-free reagent recipe or biological validation.

## 1. Receptor–Ligand Substrate Occupancy and Shear Detachment

Feeder-free pluripotent stem-cell maintenance depends on cell-surface integrins binding immobilized extracellular-matrix (ECM) motifs (such as vitronectin or laminin domains) coated onto culture plastic. Under equilibrium mass-action binding between cell-surface receptors and accessible surface ligand density $[L]$ with effective dissociation constant $K_d$, fractional receptor occupancy follows a Langmuir isotherm:

$$\theta = \frac{[L]}{K_d + [L]}.$$

Once attached, cells resist fluid wash-off only while integrated focal-adhesion bond strength exceeds hydrodynamic drag. In a laminar rectangular channel of width $w$ and gap height $h \ll w$ carrying volumetric flow $Q$ of medium with viscosity $\mu$, Poiseuille flow produces wall shear stress

$$\tau_w = \frac{6\,\mu\,Q}{w\,h^2}.$$

Notice the inverse-square sensitivity $1/h^2$: reducing channel gap height or unevenly tilting a dish during aspiration can amplify local wall shear rapidly enough to peel newly seeded colonies off marginal matrix coatings.

## 2. Spherical Aggregate Oxygen Reaction–Diffusion Limits

In suspension embryoid bodies or large hPSC clumps of radius $R$, dissolved oxygen diffuses radially inward with effective diffusivity $D_{O_2}$ while cells consume oxygen at volumetric rate $q_{O_2}$ ($\text{mM/s}$). Assuming constant zero-order consumption and surface concentration $C(R) = C_0$, the steady-state spherical reaction–diffusion equation

$$\frac{D_{O_2}}{r^2}\frac{d}{dr}\!\left(r^2\frac{dC}{dr}\right) = q_{O_2}, \qquad \left.\frac{dC}{dr}\right|_{r=0} = 0, \quad C(R) = C_0$$

integrates directly to the parabolic profile

$$C(r) = C_0 - \frac{q_{O_2}}{6\,D_{O_2}}(R^2 - r^2).$$

Defining the critical hypoxic threshold $C_{\text{crit}}$ below which oxidative phosphorylation fails (or $C_{\text{crit}} \to 0$ at anoxia), setting $C(0) = C_{\text{crit}}$ defines the maximum normoxic aggregate radius:

$$R_{\max} = \sqrt{\frac{6\,D_{O_2}\,(C_0 - C_{\text{crit}})}{q_{O_2}}}.$$

Equivalently, the dimensionless Thiele-like modulus $\phi^2 = \frac{q_{O_2} R^2}{D_{O_2} C_0}$ exceeds $6(1 - C_{\text{crit}}/C_0)$ whenever an aggregate develops a hypoxic core. This geometric constraint explains why routine clump passaging targets a narrow size window: fragments that are too small suffer dissociation-induced anoikis/apoptosis, whereas aggregates exceeding $R_{\max}$ develop central hypoxia and spontaneous differentiation gradients.

## 3. Worked Example: Normoxic Radius and Channel Wall Shear

Take $D_{O_2} = 2.00 \times 10^{-5}\text{ cm}^2/\text{s}$, $C_0 = 0.200\text{ mM}$, $C_{\text{crit}} = 0.020\text{ mM}$, and $q_{O_2} = 6.00 \times 10^{-2}\text{ mM/s}$:
1. **Normoxic radius:** $R_{\max} = \sqrt{\frac{6(2.00 \times 10^{-5})(0.180)}{6.00 \times 10^{-2}}} = \sqrt{3.60 \times 10^{-4}\text{ cm}^2} = 0.01897\text{ cm} = 189.7\text{ }\mu\text{m}$ (diameter $\approx 379\text{ }\mu\text{m}$).
2. **Parallel-plate shear:** For $\mu = 8.0 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Q = 2.50 \times 10^{-7}\text{ m}^3/\text{s}$, $w = 0.010\text{ m}$, and $h = 4.00 \times 10^{-4}\text{ m}$, $\tau_w = \frac{6(8.0 \times 10^{-4})(2.50 \times 10^{-7})}{0.010(4.00 \times 10^{-4})^2} = 0.750\text{ Pa}$.
3. **Ligand occupancy:** At $[L] = 25\text{ nM}$ and $K_d = 15\text{ nM}$, $\theta = 25/(15+25) = 0.625$.

## 4. Model Assumptions and Scope Boundaries

Constant zero-order $q_{O_2}$ ignores Michaelis–Menten consumption drop-off at very low $C(r)$ and ignores convective interstitial flow or external boundary-layer resistance ($Bi_m \to \infty$). Synthetic parameters serve purely conceptual instruction.
