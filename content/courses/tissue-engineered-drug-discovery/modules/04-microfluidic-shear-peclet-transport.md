# Microfluidic Channel Flow, Poiseuille Wall Shear Stress, and Peclet Transport

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Laminar Microchannel Hydrodynamics and Hydraulic Resistance

Microfluidic organ-on-a-chip devices typically operate in the creeping or low-Reynolds-number laminar regime inside rectangular channels of width $w$, height $h$ ($h \le w$), and length $L_{\text{ch}}$. Using hydraulic diameter $D_h = \frac{2 w h}{w + h}$ and mean velocity $U = Q / (w h)$, the channel Reynolds number is:

$$\text{Re} = \frac{\rho\,U\,D_h}{\mu} = \frac{2\,\rho\,Q}{\mu\,(w + h)},$$

which typically sits below $10$ in perfusion chips, ensuring deterministic laminar streamlines without turbulent mixing. For a shallow rectangular channel ($h \ll w$, parallel-plate approximation), the Hagen–Poiseuille pressure drop and mid-width wall shear stress $\tau_w$ are:

$$\Delta P = \frac{12\,\mu\,L_{\text{ch}}\,Q}{w\,h^3}, \qquad \tau_w = \frac{6\,\mu\,Q}{w\,h^2}.$$

When aspect ratio $\alpha = h/w$ is non-negligible, sidewalls increase resistance by the standard series correction factor $[1 - 0.630\,(h/w)]^{-1}$ (accurate within $0.2\%$ for $h/w \le 0.5$). Notice the inverse-square sensitivity of wall shear stress to channel height ($\tau_w \propto h^{-2}$) and inverse-cube sensitivity of hydraulic resistance ($R_{\text{hyd}} \propto h^{-3}$): halving channel height quadruples wall shear stress at fixed flow rate $Q$.

## 2. Peclet Number, Graetz Entry Length, and Axial Nutrient Depletion

Soluble drugs and nutrients delivered by channel flow undergo simultaneous axial advection at speed $U$ and transverse diffusion across channel height $h$. The transverse **channel Peclet number** compares advective transport rate to cross-channel diffusive rate:

$$\text{Pe}_h = \frac{U\,h}{D} = \frac{Q}{w\,D},$$

while the axial **channel-length Peclet / Graetz inverse** scales as $\text{Gz} = \frac{U\,h^2}{D\,L_{\text{ch}}} = \text{Pe}_h\,\frac{h}{L_{\text{ch}}}$. When $\text{Gz} \ll 1$, solutes equilibrate fully across channel height before exiting; when $\text{Gz} \gg 1$, solutes form a thin concentration boundary layer along the cell-seeded floor, creating axial concentration gradients.

Along a channel floor seeded with cells at areal oxygen or glucose uptake $J_{\text{cell}}$ ($\text{mol}\cdot\text{m}^{-2}\cdot\text{s}^{-1}$), steady mass conservation across the channel gives linear axial depletion:

$$C_{\text{out}} = C_{\text{in}} - \frac{J_{\text{cell}}\,w\,L_{\text{ch}}}{Q},$$

provided $C_{\text{out}} > 0$. Setting $C_{\text{out}}/C_{\text{in}} \ge 0.85$ constrains minimum perfusion flow rate $Q_{\min}$ independently of channel height $h$, decoupling nutrient supply ($Q$) from shear stress ($\tau_w = 6\mu Q / (w h^2)$) through geometric adjustment of $h$.

## 3. Taylor–Aris Dispersion in Microfluidic Pulses

When switching drug concentrations in a microfluidic pulse or step assay, parabolic Poiseuille velocity shear stretches the concentration front axially while transverse diffusion smears it radially. In a wide slit channel of height $h$, the effective axial Taylor–Aris dispersion coefficient is:

$$D_{\text{TA}} = D\left(1 + \frac{\text{Pe}_h^2}{210}\right).$$

For a small drug ($D = 5 \times 10^{-10}\text{ m}^2/\text{s}$) at $\text{Pe}_h = 40$, $D_{\text{TA}} = 8.62\,D$, broadening concentration step fronts by nearly an order of magnitude relative to pure molecular diffusion.

## 4. Worked Example: Synthetic Endothelial Microchannel Shear and Peclet Audit

Consider a synthetic endothelial microchannel ($w = 500\ \mu\text{m} = 5.00 \times 10^{-4}\text{ m}$, $h = 100\ \mu\text{m} = 1.00 \times 10^{-4}\text{ m}$, $L_{\text{ch}} = 20.0\text{ mm}$) perfused with culture medium ($\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $\rho = 1000\text{ kg/m}^3$) at $Q = 15.0\ \mu\text{L/min} = 2.50 \times 10^{-10}\text{ m}^3/\text{s}$, carrying a solute with $D = 5.00 \times 10^{-10}\text{ m}^2/\text{s}$:

1. **Reynolds number:** $D_h = \frac{2(500)(100)}{600} = 166.7\ \mu\text{m}$, $U = \frac{2.50 \times 10^{-10}}{5.00 \times 10^{-8}} = 5.00 \times 10^{-3}\text{ m/s}$, so $\text{Re} = \frac{1000 \times 5.00 \times 10^{-3} \times 1.667 \times 10^{-4}}{8.00 \times 10^{-4}} = 1.042$ (deeply laminar).
2. **Parallel-plate wall shear stress:** $\tau_w = \frac{6 \times 8.00 \times 10^{-4} \times 2.50 \times 10^{-10}}{5.00 \times 10^{-4} \times (1.00 \times 10^{-4})^2} = 0.240\text{ Pa}$ ($2.40\text{ dyn/cm}^2$).
3. **Transverse Peclet and Taylor–Aris dispersion:** $\text{Pe}_h = \frac{5.00 \times 10^{-3} \times 1.00 \times 10^{-4}}{5.00 \times 10^{-10}} = 1.000$, giving $D_{\text{TA}} = 5.00 \times 10^{-10}(1 + 1.000^2/210) = 5.024 \times 10^{-10}\text{ m}^2/\text{s}$ (minimal dispersion broadening).

## 5. Model Assumptions and Scope Boundaries

The parallel-plate equations assume rigid, non-deforming walls, steady Newtonian fluid properties, and fully developed velocity profiles beyond the short entrance region ($L_e \approx 0.05\,\text{Re}\,D_h$). All shear and transport targets are synthetic device design bounds and provide no clinical hemodynamic or vascular-graft approval criteria.
