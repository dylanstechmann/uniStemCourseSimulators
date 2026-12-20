# 3D Hydrogel and Spheroid Transport: Damkohler Number, Thiele Modulus, and Oxygen Limits

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Effective Diffusivity and Steady Reaction–Diffusion Balances

Cells encapsulated within 3D hydrogels or assembled into multicellular spheroids rely on passive molecular diffusion through hydrated polymer networks or interstitial spaces to receive oxygen and soluble test compounds. Relative to free aqueous diffusivity $D_0$, macromolecular crowding and polymer-chain obstacles reduce effective diffusivity $D_{\text{eff}}$ via porosity $\varepsilon$, steric partition factor $K_p$, and tortuosity $\tau_{\text{tort}}$:

$$D_{\text{eff}} = D_0\,\frac{\varepsilon\,K_p}{\tau_{\text{tort}}}.$$

At steady state within a uniform planar hydrogel slab of half-thickness $L$ bathed symmetrically on both faces at oxygen concentration $C_0$, Fickian diffusion balances volumetric cellular oxygen consumption $R(C)$:

$$D_{\text{eff}}\,\frac{d^2 C}{dx^2} = R(C), \qquad C(\pm L) = C_0, \qquad \left.\frac{dC}{dx}\right|_{x=0} = 0.$$

## 2. Zero-Order Damkohler Number and Critical Hypoxia Thickness

When local oxygen remains well above the mitochondrial Michaelis constant ($C \gg K_m \approx 1\text{–}5\ \mu\text{M}$), cellular respiration operates at near-constant zero-order rate $R(C) \approx R_{\max} = \rho_c\,q_{\text{O}_2}$ ($\text{mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$). Integrating twice gives the parabolic concentration profile:

$$C(x) = C_0 - \frac{R_{\max}\,L^2}{2\,D_{\text{eff}}}\left(1 - \frac{x^2}{L^2}\right).$$

Defining the dimensionless zero-order **Damkohler number** as the ratio of maximum reaction capacity to diffusive supply,

$$\text{Da} = \frac{R_{\max}\,L^2}{D_{\text{eff}}\,C_0},$$

the midplane concentration is $C(0) = C_0(1 - \text{Da}/2)$ for a symmetrically bathed slab of half-thickness $L$. For a **single-side-perfused** hydrogel of thickness $L$ resting on an impermeable glass or COC chip floor ($dC/dx|_{x=0} = 0$, $C(L) = C_0$), integrating $D_{\text{eff}} C'' = R_{\max}$ gives the exact same profile $C(0) = C_0(1 - \text{Da}/2)$, so complete zero-concentration depletion occurs at $\text{Da} = 2$ (and onset of severe hypoxia below $C_{\text{crit}}$ occurs at $L_{\max} = \sqrt{2 D_{\text{eff}} (C_0 - C_{\text{crit}})/R_{\max}}$). For a **spherical spheroid** of radius $R_s$, radial integration in spherical coordinates gives a factor of $6$ rather than $2$:

$$C(r) = C_0 - \frac{R_{\max}}{6\,D_{\text{eff}}}\left(R_s^2 - r^2\right), \qquad R_{s,\max} = \sqrt{\frac{6\,D_{\text{eff}}\,C_0}{R_{\max}}}.$$

In assay qualification, keeping $\text{Da} = R_{\max} L^2 / (D_{\text{eff}} C_0) \le 1.00$ in a single-side-perfused chip slab guarantees $C(0) \ge 0.50\,C_0$, preserving normoxic metabolism across the entire construct depth.

## 3. First-Order Thiele Modulus and Effectiveness Factor

For enzymatic substrate turnover or first-order prodrug metabolism ($R(C) = k_1 C$) inside a planar gel slab of half-thickness $L$ (or impermeable-base thickness $L$), nondimensionalizing yields the **Thiele modulus** $\phi = L\sqrt{k_1 / D_{\text{eff}}}$ and hyperbolic cosine profile $C(x) = C_0 \cosh(\phi x / L) / \cosh(\phi)$. The **effectiveness factor** $\eta$, defined as actual reaction rate divided by the reaction rate if the entire gel saw $C_0$, is:

$$\eta_{\text{slab}} = \frac{\tanh(\phi)}{\phi}, \qquad \eta_{\text{sphere}} = \frac{3}{\phi_s}\left(\coth(\phi_s) - \frac{1}{\phi_s}\right), \quad \phi_s = R_s\sqrt{\frac{k_1}{D_{\text{eff}}}}.$$

When $\phi \ll 1$, $\eta \to 1$ (reaction-limited regime, uniform drug concentration); when $\phi \gg 1$, $\eta \approx 1/\phi$ (slab) or $3/\phi_s$ (sphere), meaning only a thin outer rim contributes to turnover and apparent $V_{\max}$ or $CL_{\text{int}}$ underestimates true cellular kinetics.

## 4. First-Principles Derivation: 1D/Spherical Reaction–Diffusion PDE, Thiele Effectiveness Factor, and Damkohler Crossover

### 4.1 Nondimensionalizing the Hydrogel Reaction–Diffusion PDE and Deriving $\eta_{\text{slab}} = \tanh(\Phi)/\Phi$

Start from transient species mass conservation inside a differential planar hydrogel slice of area $A$ and thickness $dx$ with diffusive flux $J_x = -D_{\text{eff}} \frac{\partial C}{\partial x}$ and first-order volumetric consumption $R(C) = k_1 C$:

$$\frac{\partial C}{\partial t} = -\frac{\partial J_x}{\partial x} - k_1 C = D_{\text{eff}}\,\frac{\partial^2 C}{\partial x^2} - k_1 C.$$

At steady state ($\partial C / \partial t = 0$) with an impermeable chip floor at $x = 0$ ($\left.\frac{dC}{dx}\right|_{x=0} = 0$) and well-mixed surface concentration $C(L) = C_0$, introduce dimensionless variables $\theta = C / C_0$ and $\xi = x / L$:

$$\frac{d^2\theta}{d\xi^2} - \Phi^2\,\theta = 0, \qquad \Phi^2 = \frac{k_1\,L^2}{D_{\text{eff}}}, \qquad \left.\frac{d\theta}{d\xi}\right|_{\xi=0} = 0, \qquad \theta(1) = 1.$$

Here $\Phi^2$ equals the ratio of characteristic diffusive time $\tau_{\text{diff}} = L^2 / D_{\text{eff}}$ to first-order reaction time $\tau_{\text{rxn}} = 1 / k_1$. The general solution is $\theta(\xi) = A\cosh(\Phi \xi) + B\sinh(\Phi \xi)$. Applying the zero-flux floor condition $\theta'(0) = \Phi B = 0$ forces $B = 0$, and applying $\theta(1) = 1$ yields $A = 1 / \cosh(\Phi)$, hence:

$$\theta(\xi) = \frac{\cosh(\Phi\,\xi)}{\cosh(\Phi)}.$$

The **effectiveness factor** $\eta_{\text{slab}}$ compares actual volume-integrated turnover to the ideal diffusion-free turnover at uniform $C_0$. Equivalently, by Gauss's divergence theorem, steady-state total consumption inside the slab equals the diffusive flux entering at $\xi = 1$:

$$\eta_{\text{slab}} = \frac{\int_0^L k_1 C(x)\,dx}{k_1 C_0 L} = \int_0^1 \theta(\xi)\,d\xi = \frac{1}{\Phi^2}\left.\frac{d\theta}{d\xi}\right|_{\xi=1} = \frac{\Phi\sinh(\Phi)}{\Phi^2 \cosh(\Phi)} = \frac{\tanh(\Phi)}{\Phi}.$$

Expanding $\tanh(\Phi) = \Phi - \frac{1}{3}\Phi^3 + \mathcal{O}(\Phi^5)$ shows $\eta_{\text{slab}} \approx 1 - \frac{1}{3}\Phi^2$ for $\Phi \ll 1$ (so $\Phi \le 0.40$ ensures $\eta \ge 0.95$), whereas for $\Phi \gg 1$, $\tanh(\Phi) \to 1$ and $\eta_{\text{slab}} \sim 1/\Phi$, proving that apparent volumetric clearance scales as $k_{\text{app}} = \eta k_1 \sim \sqrt{k_1 D_{\text{eff}}}/L$ (half-order in true enzyme activity!).

### 4.2 Exact Spherical First-Order Derivation via the $u(r) = r C(r)$ Transformation

In a spherical construct of radius $R_s$, steady-state radial conservation obeys:

$$\frac{D_{\text{eff}}}{r^2}\frac{d}{dr}\!\left(r^2\frac{dC}{dr}\right) - k_1 C = 0, \qquad \left.\frac{dC}{dr}\right|_{r=0} = 0, \qquad C(R_s) = C_0.$$

Substituting $\rho = r / R_s$, $\theta = C / C_0$, and $\Phi_s = R_s \sqrt{k_1 / D_{\text{eff}}}$, then introducing the auxiliary variable $u(\rho) = \rho\,\theta(\rho)$ collapses the spherical Laplacian identically to the 1D Helmholtz equation:

$$\frac{d^2 u}{d\rho^2} - \Phi_s^2\,u = 0, \qquad u(0) = 0, \qquad u(1) = 1.$$

The unique bounded solution is $u(\rho) = \frac{\sinh(\Phi_s \rho)}{\sinh(\Phi_s)}$, giving $\theta(\rho) = \frac{\sinh(\Phi_s \rho)}{\rho\,\sinh(\Phi_s)}$. Equating total spherical reaction to the surface diffusive flux $4\pi R_s^2 D_{\text{eff}} (dC/dr)|_{R_s}$ divided by ideal rate $\frac{4}{3}\pi R_s^3 k_1 C_0$ yields:

$$\eta_{\text{sphere}} = \frac{3}{\Phi_s^2}\left.\frac{d\theta}{d\rho}\right|_{\rho=1} = \frac{3}{\Phi_s^2}\left[\Phi_s\coth(\Phi_s) - 1\right] = \frac{3}{\Phi_s}\left(\coth(\Phi_s) - \frac{1}{\Phi_s}\right).$$

Comparing geometry-normalized characteristic length $L_{\text{char}} = V/A$ ($L_{\text{char}} = L$ for a slab, $L_{\text{char}} = R_s / 3$ for a sphere) collapses both curves onto the single high-modulus asymptote $\eta \sim (L_{\text{char}}\sqrt{k_1/D_{\text{eff}}})^{-1}$.

### 4.3 Michaelis–Menten Unification and the Damkohler Transport-vs-Reaction Crossover

Cellular oxygen respiration and saturable enzymatic drug metabolism follow nonlinear Michaelis–Menten kinetics $R(C) = \frac{R_{\max} C}{K_m + C}$. Nondimensionalizing with $\theta = C / C_0$, $\xi = x / L$, zero-order Damkohler number $\text{Da} = \frac{R_{\max} L^2}{D_{\text{eff}} C_0}$, and dimensionless saturation ratio $\beta = K_m / C_0$ yields:

$$\frac{d^2\theta}{d\xi^2} = \text{Da}\,\frac{\theta}{\beta + \theta}, \qquad \left.\frac{d\theta}{d\xi}\right|_{\xi=0} = 0, \qquad \theta(1) = 1.$$

This single PDE unifies both transport regimes continuously:
- **Zero-order limit ($\beta = K_m / C_0 \ll 1$, typical for normoxic $\text{O}_2$ where $K_m \approx 2\ \mu\text{M} \ll C_0 \approx 200\ \mu\text{M}$):** $\frac{\theta}{\beta + \theta} \to 1$ wherever $\theta \gg \beta$, recovering the parabolic profile $\theta(\xi) = 1 - \frac{\text{Da}}{2}(1 - \xi^2)$ and critical depletion boundary $\text{Da}_{\text{crit}} = 2$ (or $\text{Da}_s = 6$ for spheres).
- **First-order limit ($\beta = K_m / C_0 \gg 1$, typical for low-concentration drug screening $C_0 \ll K_m$):** $\frac{\theta}{\beta + \theta} \approx \frac{\theta}{\beta}$, recovering the exact linear Thiele equation with $\Phi^2 = \frac{\text{Da}}{\beta} = \frac{(R_{\max}/K_m) L^2}{D_{\text{eff}}}$.
- **Observable Weisz–Prater diagnostic ($\Phi_{\text{WP}}$):** Because intrinsic $k_1$ is unknown when diffusion masks the assay, multiplying the unknown $\Phi^2$ by $\eta$ replaces intrinsic $k_1 C_0$ with the **measured** volumetric consumption rate $R_{\text{obs}} = \eta k_1 C_0$:

$$\Phi_{\text{WP}} = \eta\,\Phi^2 = \frac{R_{\text{obs}}\,L^2}{D_{\text{eff}}\,C_0}.$$

In a planar slab, $\Phi_{\text{WP}} = \Phi \tanh(\Phi)$. Requiring $\Phi_{\text{WP}} < 0.30$ directly guarantees $\Phi < 0.57$ and $\eta > 0.90$ using only experimentally measured bulk uptake rate $R_{\text{obs}}$—no prior knowledge of intrinsic $k_1$ required!

## 5. Worked Example: Synthetic Hydrogel Slab Damkohler and Spheroid Thiele Audit

Consider a synthetic single-side-perfused hepatic hydrogel layer ($L = 180\ \mu\text{m} = 1.80 \times 10^{-4}\text{ m}$) with $D_{\text{eff}} = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, surface oxygen $C_0 = 0.200\text{ mol}/\text{m}^3$, and zero-order respiration $R_{\max} = 6.00 \times 10^{-3}\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$:

1. **Damkohler number:** $\text{Da} = \frac{6.00 \times 10^{-3} \times (1.80 \times 10^{-4})^2}{1.80 \times 10^{-9} \times 0.200} = \frac{1.944 \times 10^{-10}}{3.60 \times 10^{-10}} = 0.540$.
2. **Basal oxygen concentration:** $C(0) = 0.200\,(1 - 0.540/2) = 0.146\text{ mol}/\text{m}^3$ ($73\%$ of surface oxygen).
3. **First-order substrate Thiele check:** For a separate metabolic probe with $k_1 = 0.100\text{ s}^{-1}$ and $D_{\text{eff}} = 4.00 \times 10^{-10}\text{ m}^2/\text{s}$ in the same slab thickness $L = 1.80 \times 10^{-4}\text{ m}$, $\phi = 1.80 \times 10^{-4}\sqrt{0.100 / (4.00 \times 10^{-10})} = 2.846$, giving effectiveness factor $\eta_{\text{slab}} = \tanh(2.846)/2.846 = 0.3490$ (only $34.9\%$ of the gel operates at full surface concentration) and observable Weisz–Prater modulus $\Phi_{\text{WP}} = \eta \phi^2 = 0.3490 \times 8.100 = 2.827 \gg 0.30$, confirming severe transport masking.
4. **Spherical comparison:** A spheroid of radius $R_s = 180\ \mu\text{m}$ with identical $k_1$ and $D_{\text{eff}}$ ($\phi_s = 2.846$) achieves $\eta_{\text{sphere}} = \frac{3}{2.846}(\coth(2.846) - 1/2.846) = 0.6909$, nearly double the slab effectiveness because radial convergence supplies surface area as $3/R_s$ rather than $1/L$.

## 6. Quantitative Scaling & Regime Comparison Table

| Transport–Reaction Regime | Dimensionless Criterion | Effectiveness / Profile Scaling | Assay Engineering Consequence |
| --- | --- | --- | --- |
| Reaction-limited (kinetic regime) | $\Phi < 0.4$, $\Phi_{\text{WP}} < 0.15$ | $\eta \approx 1 - \frac{1}{3}\Phi^2 > 0.95$ | Uniform drug concentration; measured turnover equals intrinsic cellular $k_1$ |
| Intermediate crossover | $0.4 \le \Phi \le 3$ | $\eta_{\text{slab}} = \tanh(\Phi)/\Phi$ | Partial concentration gradient; intrinsic $CL_{\text{int}}$ requires Thiele deconvolution |
| Diffusion-limited (strong masking) | $\Phi > 3$, $\Phi_{\text{WP}} > 3$ | $\eta_{\text{slab}} \sim 1/\Phi$, $R_{\text{obs}} \propto \sqrt{k_1 D_{\text{eff}}}/L$ | Only outer shell reacts; apparent enzyme activity and activation energy are halved |
| Normoxic zero-order slab | $\text{Da} \le 1.0$, $\beta \ll 1$ | $C(0)/C_0 = 1 - \text{Da}/2 \ge 0.50$ | Full-depth aerobic respiration maintained across single-side-perfused construct |
| Anoxic zero-order slab | $\text{Da} \ge 2.0$ | $L_{\max} = \sqrt{2 D_{\text{eff}} C_0 / R_{\max}}$ | Basal oxygen hits zero; necrotic layer forms above $L_{\max}$ |
| Spherical spheroid vs. planar slab | Identical $R_{\max}, D_{\text{eff}}, C_0$ | $R_{s,\max} / L_{\max} = \sqrt{3} \approx 1.732$ | 3D radial focusing permits $73\%$ larger diffusion distance before central anoxia |

## 7. Model Breakdown & Experimental Confounders

Analytical slab and spherical reaction–diffusion solutions diverge from experimental hydrogels under five common confounders:

1. **External mass-transfer resistance (finite Biot number):** Fixing $C(L) = C_0$ assumes an infinitely thin liquid boundary layer above the gel. In slow perfusion channels, finite liquid mass-transfer coefficient $k_m$ yields Biot number $\text{Bi}_m = k_m L / D_{\text{eff}}$, lowering the true gel-surface concentration below bulk $C_0$ and reducing effectiveness to $\eta_{\text{tot}}^{-1} = \eta_{\text{slab}}^{-1} + \Phi^2/\text{Bi}_m$.
2. **Dynamic matrix remodeling and compaction:** Fibroblasts, hepatocytes, and endothelial sprouts contract collagen/fibrin gels and deposit dense basement membrane over days of culture, reducing porosity $\varepsilon$, increasing tortuosity $\tau_{\text{tort}}$, and lowering $D_{\text{eff}}$ dynamically.
3. **Interstitial convective perfusion:** Applying a transmural pressure gradient across a permeable hydrogel drives Darcy interstitial velocity $v_D = -(k_{\text{hyd}}/\mu)\nabla P$; once the gel Peclet number $\text{Pe}_{\text{gel}} = v_D L / D_{\text{eff}} > 1$, advective oxygen delivery bypasses pure diffusion limits.
4. **Cell-density gradients and peripheral proliferation:** Cells near the oxygenated surface divide and migrate outward while deeper cells apoptose, creating spatially varying $R_{\max}(x)$ that invalidates constant-coefficient analytical profiles.
5. **Non-operational scope boundaries:** Oxygen thresholds and Thiele bounds apply strictly to synthetic in vitro assay modeling and establish no clinical ischemia criteria, transplant survival claims, human dosing rules, or FDA/EMA regulatory qualification.
