# Construct Mass Transport Ceilings: Krogh Cylinders & Thiele Hypoxia Bounds

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Why Diffusion Limits Thick Tissue Constructs

High cellularity in dense metabolically active parenchyma ($\rho_{\text{cell}} \sim 10^8\text{ cells/cm}^3$) imposes an acute oxygen-supply ceiling whenever vascular perfusion is absent. Unlike glucose, which circulates at millimolar concentration ($\sim 5\text{ mol/m}^3$), dissolved oxygen in aqueous culture medium or interstitial fluid equilibrates at roughly $C_0 \approx 0.18\text{–}0.22\text{ mol/m}^3$ ($0.18\text{–}0.22\text{ mM}$) under standard gas-phase partial pressures. Because oxygen diffusivity in hydrated hydrogels and soft tissues is $D_{O_2} \approx 1.5 \times 10^{-9}\text{ to } 2.5 \times 10^{-9}\text{ m}^2/\text{s}$ ($1500\text{–}2500\ \mu\text{m}^2/\text{s}$), diffusive supply is outpaced by cellular respiration over distances of only a few hundred micrometers.

To quantify construct viability ceilings before committing to microchannel patterning or perfusion bioreactor designs, we solve the steady reaction–diffusion equation across planar, spherical, and cylindrical geometries under both zero-order and first-order Michaelis–Menten respiratory kinetics.

## First-Principles Derivation

### A. Steady Species Conservation and Planar Slab Ceiling ($L_{\max}$)

In an avascular tissue construct with constant effective diffusivity $D_{O_2}$, negligible convection, and local volumetric oxygen consumption rate $R(C)$ ($\text{mol}/(\text{m}^3\cdot\text{s})$), steady-state species conservation $\nabla \cdot (-D_{O_2}\nabla C) = -R(C)$ simplifies to:

$$D_{O_2} \nabla^2 C = R(C).$$

Consider first a symmetric planar slab occupying $-L \le x \le L$ bathed on both faces at $C(\pm L) = C_0$, operating in the well-oxygenated zero-order Michaelis–Menten limit ($C \gg K_m$, so $R(C) \approx Q = \rho_{\text{cell}} q_{O_2} = \text{const}$):

$$D_{O_2} \frac{d^2 C}{dx^2} = Q, \qquad C(\pm L) = C_0, \qquad \left.\frac{dC}{dx}\right|_{x=0} = 0.$$

Integrating once with respect to $x$ gives $\frac{dC}{dx} = \frac{Q}{D_{O_2}} x + A_1$. Midplane symmetry requires zero net flux at $x = 0$, forcing $A_1 = 0$. Integrating a second time yields $C(x) = \frac{Q}{2 D_{O_2}} x^2 + A_2$. Enforcing $C(L) = C_0$ determines $A_2 = C_0 - \frac{Q L^2}{2 D_{O_2}}$, giving the exact parabolic concentration profile:

$$C(x) = C_0 - \frac{Q}{2 D_{O_2}} \left(L^2 - x^2\right).$$

The global minimum occurs at the midplane $x = 0$: $C_{\min} = C_0 - \frac{Q L^2}{2 D_{O_2}}$. Requiring $C_{\min} \ge C_{\text{crit}}$ (the critical hypoxia threshold) yields the **planar oxygen penetration ceiling** and dimensionless **planar hypoxia number** $\Gamma_{\text{slab}}$:

$$L_{\max} = \sqrt{\frac{2 D_{O_2} (C_0 - C_{\text{crit}})}{Q}}, \qquad \Gamma_{\text{slab}} = \frac{Q L^2}{2 D_{O_2} (C_0 - C_{\text{crit}})} = \left(\frac{L}{L_{\max}}\right)^2.$$

Core viability holds if and only if $\Gamma_{\text{slab}} \le 1$.

### B. Spherical Organoid Integration ($R_{\max} = \sqrt{3}\,L_{\max}$)

For an avascular spherical spheroid or organoid of outer radius $R$ bathed at $C(R) = C_0$, the spherically symmetric Laplacian gives:

$$\frac{D_{O_2}}{r^2} \frac{d}{dr}\!\left(r^2 \frac{dC}{dr}\right) = Q, \qquad C(R) = C_0, \qquad \left.\frac{dC}{dr}\right|_{r=0} = 0.$$

Multiplying by $r^2 / D_{O_2}$ and integrating once yields $r^2 \frac{dC}{dr} = \frac{Q}{3 D_{O_2}} r^3 + B_1$. Because concentration and flux must remain finite at the origin $r = 0$, $B_1 = 0$, leaving $\frac{dC}{dr} = \frac{Q}{3 D_{O_2}} r$. Integrating from $r$ to $R$ with $C(R) = C_0$ gives:

$$C(r) = C_0 - \frac{Q}{6 D_{O_2}} \left(R^2 - r^2\right).$$

Setting center concentration $C(0) = C_{\text{crit}}$ gives the **spherical critical radius**:

$$R_{\max} = \sqrt{\frac{6 D_{O_2} (C_0 - C_{\text{crit}})}{Q}} = \sqrt{3}\,L_{\max}.$$

Geometrically, the factor $\sqrt{3} \approx 1.732$ arises because a sphere presents three times the surface-area-to-volume ratio ($3/R$) of an infinite slab ($1/L$), focusing three-dimensional inward diffusive flux toward the center.

### C. Cylindrical Krogh–Erlang Tissue Profile

In a vascularized construct perforated by parallel perfused microchannels of radius $r_c$, each vessel feeds a concentric Krogh tissue cylinder of outer radius $R_K$ (half the inter-channel pitch). With fixed wall concentration $C(r_c) = C_0$ and zero radial flux across the symmetry boundary between neighboring cylinders at $r = R_K$:

$$\frac{D_{O_2}}{r} \frac{d}{dr}\!\left(r \frac{dC}{dr}\right) = Q, \qquad C(r_c) = C_0, \qquad \left.\frac{dC}{dr}\right|_{r = R_K} = 0.$$

Multiplying by $r / D_{O_2}$ and integrating once gives $r \frac{dC}{dr} = \frac{Q}{2 D_{O_2}} r^2 + K_1$. Applying $\left.\frac{dC}{dr}\right|_{R_K} = 0$ fixes $K_1 = -\frac{Q R_K^2}{2 D_{O_2}}$, so:

$$\frac{dC}{dr} = \frac{Q}{2 D_{O_2}} \left(r - \frac{R_K^2}{r}\right).$$

Integrating from $r_c$ to arbitrary $r \in [r_c, R_K]$ yields the classic **Krogh–Erlang concentration profile**:

$$C(r) = C_0 + \frac{Q}{4 D_{O_2}} \left(r^2 - r_c^2\right) - \frac{Q R_K^2}{2 D_{O_2}} \ln\!\left(\frac{r}{r_c}\right) = C_0 - \frac{Q}{4 D_{O_2}} \left[2 R_K^2 \ln\!\left(\frac{r}{r_c}\right) - \left(r^2 - r_c^2\right)\right].$$

At the outer "lethal corner" $r = R_K$, the total radial oxygen drop is $\Delta C = \frac{Q}{4 D_{O_2}}\left[2 R_K^2 \ln(R_K / r_c) - (R_K^2 - r_c^2)\right]$. Unlike planar slabs, the outward diverging cylindrical geometry introduces the logarithmic penalty $2 R_K^2 \ln(R_K / r_c)$: narrowing channel radius $r_c$ at constant spacing $R_K$ forces all tissue oxygen demand through a smaller wall perimeter, sharply increasing the radial drop.

### D. First-Order Michaelis–Menten Thiele Modulus and Effectiveness Factor

When interior oxygen concentration drops near or below the respiratory half-saturation constant $K_m$ (typically $K_m \approx 0.005\text{–}0.020\text{ mol/m}^3$), cellular uptake follows Michaelis–Menten kinetics $R(C) = Q_{\max} C / (K_m + C)$. In the low-oxygen linear limit ($C \ll K_m$), $R(C) \approx k_1 C$ with $k_1 = Q_{\max} / K_m$. Introducing dimensionless position $\xi = x / L$ and concentration $\theta = C / C_0$ in a planar slab transforms $D_{O_2} d^2 C / dx^2 = k_1 C$ into:

$$\frac{d^2 \theta}{d\xi^2} - \Phi^2 \theta = 0, \qquad \theta'(0) = 0, \qquad \theta(1) = 1,$$

where the **first-order Thiele modulus** is:

$$\Phi = L \sqrt{\frac{k_1}{D_{O_2}}} = L \sqrt{\frac{Q_{\max}}{D_{O_2} K_m}}.$$

The general hyperbolic solution is $\theta(\xi) = A \cosh(\Phi \xi) + B \sinh(\Phi \xi)$. Midplane symmetry $\theta'(0) = \Phi B = 0$ sets $B = 0$, and surface boundary $\theta(1) = A \cosh(\Phi) = 1$ gives:

$$\theta(\xi) = \frac{\cosh(\Phi \xi)}{\cosh(\Phi)}.$$

Total actual molar uptake per unit outer surface area equals the diffusive flux entering at $x = L$ (equivalently $\int_0^L k_1 C(x)\,dx$):

$$J_{\text{act}} = \left.D_{O_2} \frac{dC}{dx}\right|_{x=L} = \frac{D_{O_2} C_0}{L} \theta'(1) = \frac{D_{O_2} C_0}{L} \Phi \tanh(\Phi).$$

Dividing $J_{\text{act}}$ by the hypothetical kinetic-limit uptake if every cell saw surface concentration $C_0$, namely $J_{\text{kin}} = k_1 C_0 L = \frac{D_{O_2} C_0}{L} \Phi^2$, yields the exact **effectiveness factor**:

$$\eta = \frac{J_{\text{act}}}{J_{\text{kin}}} = \frac{\tanh(\Phi)}{\Phi}.$$

In the reaction-limited regime ($\Phi \ll 1$), Taylor expansion gives $\eta \approx 1 - \Phi^2/3 \to 1$ (uniform oxygenation). In the strongly diffusion-limited regime ($\Phi \gg 1$), $\tanh(\Phi) \to 1$ so $\eta \sim 1/\Phi$, showing that only an outer active shell of thickness $\sim L / \Phi = \sqrt{D_{O_2} / k_1}$ receives meaningful oxygen while deeper cells starve.

## Quantitative Scaling & Regime Comparison

| Geometry / Kinetic Regime | Governing Parameter | Penetration Ceiling or Profile | Effectiveness / Viability Criterion | Geometric Design Consequence |
| --- | --- | --- | --- | --- |
| Planar slab (zero-order) | $\Gamma_{\text{slab}} = (L / L_{\max})^2$ | $L_{\max} = \sqrt{2 D_{O_2}(C_0 - C_{\text{crit}})/Q}$ | Core oxygenated iff $\Gamma_{\text{slab}} \le 1$ | Symmetric perfusion doubles total viable thickness to $2 L_{\max}$ |
| Spherical spheroid (zero-order) | $\Gamma_{\text{sph}} = (R / R_{\max})^2$ | $R_{\max} = \sqrt{6 D_{O_2}(C_0 - C_{\text{crit}})/Q} = \sqrt{3}\,L_{\max}$ | Solid core viable iff $R \le R_{\max}$ | 3D radial convergence raises radius limit $1.732\times$ over planar slab |
| Cylindrical Krogh annulus | Aspect ratio $\beta_K = R_K / r_c$ | $\Delta C = \frac{Q}{4 D_{O_2}}[2 R_K^2 \ln\beta_K - (R_K^2 - r_c^2)]$ | Lethal corner viable iff $C_0 - \Delta C \ge C_{\text{crit}}$ | Diverging flux worsens steeply as channel radius $r_c$ shrinks |
| Planar first-order (reaction-limited) | Thiele modulus $\Phi \ll 1$ | $\theta(\xi) \approx 1 - \frac{\Phi^2}{2}(1 - \xi^2)$ | $\eta = \frac{\tanh\Phi}{\Phi} \approx 1 - \frac{\Phi^2}{3} \approx 1$ | All cells respire near surface rate; increasing $D_{O_2}$ adds little gain |
| Planar first-order (diffusion-limited) | Thiele modulus $\Phi \gg 1$ | $\theta(\xi) \approx e^{-\Phi(1-\xi)}$ (boundary layer) | $\eta \approx 1 / \Phi \ll 1$ | Active depth saturates at $\sqrt{D_{O_2}/k_1}$; perfusion channels required |

## 5. Worked Example: Slab Ceiling, Spherical Shift, and Krogh Drop

Consider a synthetic construct with $D_{O_2} = 2000\ \mu\text{m}^2/\text{s}$, boundary oxygen $C_0 = 0.200\text{ mol/m}^3$, hypoxia threshold $C_{\text{crit}} = 0.020\text{ mol/m}^3$, and cellular demand $Q = 0.018\text{ mol}/(\text{m}^3\cdot\text{s})$.

1. **Planar ceiling:**
   $$L_{\max} = \sqrt{\frac{2 \times 2000 \times (0.200 - 0.020)}{0.018}} = \sqrt{\frac{720}{0.018}} = \sqrt{40000} = 200.0\ \mu\text{m}.$$
   Thus a symmetrically perfused slab cannot exceed $2 L_{\max} = 400.0\ \mu\text{m}$ total thickness without core hypoxia. For half-thickness $L = 250.0\ \mu\text{m}$, $\Gamma_{\text{slab}} = (250.0 / 200.0)^2 = 1.5625 > 1$, guaranteeing an anoxic interior.
2. **Spherical organoid ceiling:**
   $$R_{\max} = \sqrt{3} \times 200.0 = 346.4\ \mu\text{m}.$$
3. **Krogh cylinder drop:** For a microchannel of radius $r_c = 25.0\ \mu\text{m}$ serving tissue radius $R_K = 100.0\ \mu\text{m}$ ($R_K / r_c = 4.00$):
   $$\Delta C = \frac{0.018}{4 \times 2000} \left[2(100^2)\ln(4.00) - (100^2 - 25^2)\right] = 2.25 \times 10^{-6} \times [27725.9 - 9375] = 0.0413\text{ mol/m}^3.$$
   Hence $C(R_K) = 0.200 - 0.0413 = 0.1587\text{ mol/m}^3 > 0.020\text{ mol/m}^3$, maintaining oxygenation throughout the Krogh cylinder.

## Model Breakdown & Experimental Confounders

1. **Axial oxygen depletion in perfused channels:** The 1D Krogh solution holds capillary $C_0$ constant along vessel length $z$; acellular aqueous perfusate without hemoglobin depletes axially, causing venous-end hypoxia despite safe inlet radial drops.
2. **External unstirred boundary layers:** Static wells create stagnant fluid films above constructs ($k_m L / D_{O_2} \sim 1$), lowering true surface oxygen below bulk incubator equilibration $C_0$.
3. **Metabolic plasticity (HIF-1$\alpha$ switching):** Hypoxic cells suppress oxidative respiration $Q$ and shift to anaerobic glycolysis, surviving beyond $L_{\max}$ while acidifying the core and losing parenchymal function.
4. **Time-evolving diffusivity $D_{O_2}(t)$:** ECM deposition and proliferation raise tortuosity and shrink $L_{\max}(t)$ dynamically over culture weeks.
5. **Non-clinical scope boundary:** These synthetic derivations establish idealized transport ceilings only and prescribe no clinical oxygen targets or patient perfusion protocols.
