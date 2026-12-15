# 3D Hydrogel and Spheroid Transport: Damkohler Number, Thiele Modulus, and Oxygen Limits

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

the midplane concentration is $C(0) = C_0(1 - \text{Da}/2)$ for a symmetrically bathed slab, or $C(0) = C_0(1 - \text{Da})$ for a slab exposed on only one face ($x = L$ bathed, $x = 0$ impermeable substrate, where $\text{Da} = R_{\max} L^2 / (D_{\text{eff}} C_0)$ yields $C(0) = 0$ at $\text{Da} = 2$ for symmetric and $\text{Da} = 1$? Wait—check carefully!). For a **single-side-perfused** hydrogel resting on an impermeable glass or COC chip floor ($dC/dx|_{x=0} = 0$, $C(L) = C_0$), integrating $D_{\text{eff}} C'' = R_{\max}$ gives the exact same profile $C(0) = C_0 - \frac{R_{\max} L^2}{2 D_{\text{eff}}}$, so complete zero-concentration depletion occurs at $\text{Da} = 2$ (and onset of severe hypoxia below $C_{\text{crit}}$ occurs at $L_{\text{max}} = \sqrt{2 D_{\text{eff}} (C_0 - C_{\text{crit}})/R_{\max}}$). For a **spherical spheroid** of radius $R_s$, radial integration in spherical coordinates gives a factor of $6$ rather than $2$:

$$C(r) = C_0 - \frac{R_{\max}}{6\,D_{\text{eff}}}\left(R_s^2 - r^2\right), \qquad R_{s,\max} = \sqrt{\frac{6\,D_{\text{eff}}\,C_0}{R_{\max}}}.$$

In assay qualification, keeping $\text{Da} = R_{\max} L^2 / (D_{\text{eff}} C_0) \le 1.00$ in a single-side-perfused chip slab guarantees $C(0) \ge 0.50\,C_0$, preserving normoxic metabolism across the entire construct depth.

## 3. First-Order Thiele Modulus and Effectiveness Factor

For enzymatic substrate turnover or first-order prodrug metabolism ($R(C) = k_1 C$) inside a planar gel slab of half-thickness $L$ (or impermeable-base thickness $L$), nondimensionalizing yields the **Thiele modulus** $\phi = L\sqrt{k_1 / D_{\text{eff}}}$ and hyperbolic cosine profile $C(x) = C_0 \cosh(\phi x / L) / \cosh(\phi)$. The **effectiveness factor** $\eta$, defined as actual reaction rate divided by the reaction rate if the entire gel saw $C_0$, is:

$$\eta_{\text{slab}} = \frac{\tanh(\phi)}{\phi}, \qquad \eta_{\text{sphere}} = \frac{3}{\phi_s}\left(\coth(\phi_s) - \frac{1}{\phi_s}\right), \quad \phi_s = R_s\sqrt{\frac{k_1}{D_{\text{eff}}}}.$$

When $\phi \ll 1$, $\eta \to 1$ (reaction-limited regime, uniform drug concentration); when $\phi \gg 1$, $\eta \approx 1/\phi$ (slab) or $3/\phi_s$ (sphere), meaning only a thin outer rim contributes to turnover and apparent $V_{\max}$ or $CL_{\text{int}}$ underestimates true cellular kinetics.

## 4. Worked Example: Synthetic Hydrogel Slab Damkohler and Spheroid Thiele Audit

Consider a synthetic single-side-perfused hepatic hydrogel layer ($L = 180\ \mu\text{m} = 1.80 \times 10^{-4}\text{ m}$) with $D_{\text{eff}} = 1.80 \times 10^{-9}\text{ m}^2/\text{s}$, surface oxygen $C_0 = 0.200\text{ mol}/\text{m}^3$, and zero-order respiration $R_{\max} = 6.00 \times 10^{-3}\text{ mol}\cdot\text{m}^{-3}\cdot\text{s}^{-1}$:

1. **Damkohler number:** $\text{Da} = \frac{6.00 \times 10^{-3} \times (1.80 \times 10^{-4})^2}{1.80 \times 10^{-9} \times 0.200} = \frac{1.944 \times 10^{-10}}{3.60 \times 10^{-10}} = 0.540$.
2. **Basal oxygen concentration:** $C(0) = 0.200\,(1 - 0.540/2) = 0.146\text{ mol}/\text{m}^3$ ($73\%$ of surface oxygen).
3. **First-order substrate Thiele check:** For a separate metabolic probe with $k_1 = 0.100\text{ s}^{-1}$ and $D_{\text{eff}} = 4.00 \times 10^{-10}\text{ m}^2/\text{s}$ in the same slab thickness $L = 1.80 \times 10^{-4}\text{ m}$, $\phi = 1.80 \times 10^{-4}\sqrt{0.100 / 4.00 \times 10^{-10}} = 2.846$, giving effectiveness factor $\eta_{\text{slab}} = \tanh(2.846)/2.846 = 0.3490$ (only $34.9\%$ of the gel operates at full surface concentration).

## 5. Model Assumptions and Scope Boundaries

The analytical slab and sphere profiles assume constant $D_{\text{eff}}$, homogeneous cell distribution, negligible convective interstitial flow, and isothermal $37\ ^\circ\text{C}$ media. Oxygen thresholds apply strictly to synthetic in vitro assay modeling and establish no clinical ischemia criteria, transplant survival claims, or human dosing rules.
