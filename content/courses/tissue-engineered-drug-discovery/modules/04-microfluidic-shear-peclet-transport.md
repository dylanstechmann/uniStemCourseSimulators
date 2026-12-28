# Microfluidic Channel Flow, Poiseuille Wall Shear Stress, and Peclet Transport

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

## 4. First-Principles Derivation: Poiseuille Wall Shear, Taylor–Aris Dispersion Constant $1/210$, and Peclet Mixing Length

### 4.1 Stokes Flow Integration for Rectangular-Microchannel Wall Shear Stress ($\tau_w = \frac{6\mu Q}{w h^2}$)

Consider steady, fully developed, incompressible Newtonian flow along $x$ between parallel plates located at $y = -h/2$ and $y = +h/2$ ($w \gg h$). Neglecting inertia ($\text{Re} \ll 1$) and lateral curvature ($\partial^2 u/\partial z^2 \approx 0$), the $x$-momentum Navier–Stokes equation reduces to a balance between constant axial pressure gradient $G = -dP/dx = \Delta P / L_{\text{ch}} > 0$ and viscous shear:

$$\mu\,\frac{d^2 u}{dy^2} = \frac{dP}{dx} = -G, \qquad u\!\left(\pm\frac{h}{2}\right) = 0.$$

Integrating twice and applying symmetry ($du/dy|_{y=0} = 0$) plus no-slip at $y = \pm h/2$ yields the parabolic Poiseuille velocity profile:

$$u(y) = \frac{G}{2\mu}\left(\frac{h^2}{4} - y^2\right) = \frac{G\,h^2}{8\mu}\left(1 - \frac{4y^2}{h^2}\right).$$

Integrating $u(y)$ across the channel cross-section gives the volumetric flow rate $Q$ and area-averaged velocity $U = Q/(w h)$:

$$Q = w\int_{-h/2}^{h/2} u(y)\,dy = \frac{w\,G\,h^2}{8\mu}\left[h - \frac{4}{h^2}\cdot\frac{2(h/2)^3}{3}\right] = \frac{w\,h^3\,G}{12\mu} \implies U = \frac{G\,h^2}{12\mu}.$$

Hence $u(y) = \frac{3}{2}U\left(1 - \frac{4y^2}{h^2}\right)$ (centerline speed equals $1.5\,U$) and hydraulic resistance is $R_{\text{hyd}} = \Delta P / Q = 12\mu L_{\text{ch}} / (w h^3)$. Evaluating the magnitude of fluid shear stress at the cell-seeded floor ($y = -h/2$) gives:

$$\tau_w = \mu\left|\frac{du}{dy}\right|_{y = -h/2} = \mu\left(\frac{3U}{2}\cdot\frac{8(h/2)}{h^2}\right) = \frac{6\mu U}{h} = \frac{6\mu Q}{w h^2}.$$

When sidewalls cannot be neglected ($\alpha = h/w > 0$), solving the 2D Poisson equation $\nabla_{yz}^2 u = -G/\mu$ by Fourier series produces the Purday/Shah–London mid-floor shear amplification factor $f_\tau(\alpha) \approx \frac{1 + 0.35\alpha}{1 - 0.630\alpha}$ for $\alpha \le 0.5$: even at $\alpha = 0.20$ ($w = 5h$), sidewall drag elevates mid-width wall shear by $\sim 22\%$ above the infinite-slit estimate.

### 4.2 Taylor–Aris Longitudinal Dispersion Derivation ($D_{\text{eff}} = D(1 + \text{Pe}_h^2/210)$)

Transform the 2D advection–diffusion equation $\frac{\partial C}{\partial t} + u(y)\frac{\partial C}{\partial x} = D\left(\frac{\partial^2 C}{\partial x^2} + \frac{\partial^2 C}{\partial y^2}\right)$ into the frame moving at mean velocity $U$ via $\xi = x - U t$, and decompose concentration into cross-section mean plus transverse fluctuation: $C(\xi, y, t) = \bar{C}(\xi, t) + C'(\xi, y, t)$ with $\overline{C'} = 0$. The velocity deviation from mean flow is:

$$u'(y) = u(y) - U = \frac{U}{2}\left(1 - 12\,\eta^2\right), \qquad \eta = \frac{y}{h} \in \left[-\tfrac{1}{2}, +\tfrac{1}{2}\right].$$

Once solute has diffused across height $h$ ($t \gg h^2/D$), transverse diffusion balances axial shear stretching instantaneously, so $D\frac{\partial^2 C'}{\partial y^2} \approx u'(y)\frac{\partial \bar{C}}{\partial \xi}$, or in dimensionless coordinate $\eta$:

$$\frac{\partial^2 C'}{\partial \eta^2} = \frac{U h^2}{2 D}\,\frac{\partial \bar{C}}{\partial \xi}\left(1 - 12\,\eta^2\right) = \frac{\text{Pe}_h\,h}{2}\,\frac{\partial \bar{C}}{\partial \xi}\left(1 - 12\,\eta^2\right).$$

Integrating twice with symmetric zero-flux walls ($\partial C'/\partial \eta|_{\eta=\pm 1/2} = 0$) and zero transverse average ($\int_{-1/2}^{1/2} C'\,d\eta = 0$) yields the exact quartic concentration perturbation:

$$C'(\eta) = \frac{\text{Pe}_h\,h}{2}\,\frac{\partial \bar{C}}{\partial \xi}\left(\frac{\eta^2}{2} - \eta^4 - \frac{7}{240}\right).$$

Now cross-section average the moving-frame conservation law $\frac{\partial \bar{C}}{\partial t} + \frac{\partial}{\partial \xi}\overline{u' C'} = D\frac{\partial^2 \bar{C}}{\partial \xi^2}$. The shear-induced dispersive flux equals:

$$\overline{u' C'} = \int_{-1/2}^{1/2} u'(\eta)\,C'(\eta)\,d\eta = \frac{U\,\text{Pe}_h\,h}{4}\,\frac{\partial \bar{C}}{\partial \xi}\int_{-1/2}^{1/2} (1 - 12\eta^2)\left(\frac{\eta^2}{2} - \eta^4 - \frac{7}{240}\right) d\eta.$$

Evaluating the elementary polynomial integral across $\left[-1/2, +1/2\right]$ gives:

$$\int_{-1/2}^{1/2}\left(\frac{\eta^2}{2} - 7\eta^4 + 12\eta^6\right) d\eta = 2\left(\frac{1}{48} - \frac{7}{160} + \frac{12}{896}\right) = -\frac{2}{105}.$$

Substituting $U\,\text{Pe}_h\,h = D\,\text{Pe}_h^2$ yields $\overline{u' C'} = -\frac{D\,\text{Pe}_h^2}{210}\,\frac{\partial \bar{C}}{\partial \xi}$, proving the exact 1D effective dispersion equation:

$$\frac{\partial \bar{C}}{\partial t} = D_{\text{eff}}\,\frac{\partial^2 \bar{C}}{\partial \xi^2}, \qquad D_{\text{eff}} = D_{\text{TA}} = D\left(1 + \frac{\text{Pe}_h^2}{210}\right).$$

The crossover where hydrodynamic shear dispersion equals molecular diffusion occurs at $\text{Pe}_h = \sqrt{210} \approx 14.5$; above $\text{Pe}_h \approx 15$, step-front variance grows quadratically with flow speed ($\sigma_x^2 = 2 D_{\text{TA}} t \propto \text{Pe}_h^2$).

### 4.3 Channel Peclet Mixing Length and Lévêque Concentration Boundary Layer

Equating transverse diffusion time $\tau_{\text{diff}} = h^2 / D$ to axial transit time $\tau_{\text{adv}} = L_{\text{mix}} / U$ defines the **channel Peclet mixing length**:

$$L_{\text{mix}} = U\,\tau_{\text{diff}} = \frac{U\,h^2}{D} = \text{Pe}_h\,h.$$

Note that the Graetz number is precisely the ratio of mixing length to channel length: $\text{Gz} = L_{\text{mix}} / L_{\text{ch}}$. Two limiting transport structures emerge:
- **Fully mixed / Taylor–Aris regime ($L_{\text{ch}} \gg L_{\text{mix}}$, i.e., $\text{Gz} \ll 1$):** Solutes sample all streamlines across $h$ repeatedly before exiting, validating the 1D Taylor–Aris coefficient $D_{\text{TA}}$ and linear bulk axial depletion.
- **Developing boundary-layer / Lévêque regime ($L_{\text{ch}} \ll L_{\text{mix}}$, i.e., $\text{Gz} \gg 1$):** Near the cell-seeded wall ($y' = y + h/2 \ll h$), velocity varies linearly with wall shear rate $\dot{\gamma}_w = \tau_w/\mu = 6U/h$ as $u(y') \approx \dot{\gamma}_w y'$. Balancing axial advection $\dot{\gamma}_w y' \frac{\partial C}{\partial x}$ against transverse diffusion $D \frac{\partial^2 C}{\partial y'^2}$ yields the cubic Lévêque boundary-layer thickness:

$$\delta_c(x) \sim \left(\frac{D\,x}{\dot{\gamma}_w}\right)^{1/3} = h\left(\frac{x}{6\,L_{\text{mix}}}\right)^{1/3}.$$

Because mass-transfer coefficient $k_m(x) \sim D / \delta_c(x) \propto x^{-1/3}$, upstream cells near the inlet experience far sharper drug transients and higher oxygen delivery than downstream cells whenever $L_{\text{mix}}$ exceeds $L_{\text{ch}}$.

## 5. Worked Example: Synthetic Endothelial Microchannel Shear and Peclet Audit

Consider a synthetic endothelial microchannel ($w = 500\ \mu\text{m} = 5.00 \times 10^{-4}\text{ m}$, $h = 100\ \mu\text{m} = 1.00 \times 10^{-4}\text{ m}$, $L_{\text{ch}} = 20.0\text{ mm}$) perfused with culture medium ($\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $\rho = 1000\text{ kg/m}^3$) at $Q = 15.0\ \mu\text{L/min} = 2.50 \times 10^{-10}\text{ m}^3/\text{s}$, carrying a solute with $D = 5.00 \times 10^{-10}\text{ m}^2/\text{s}$:

1. **Reynolds number:** $D_h = \frac{2(500)(100)}{600} = 166.7\ \mu\text{m}$, $U = \frac{2.50 \times 10^{-10}}{5.00 \times 10^{-8}} = 5.00 \times 10^{-3}\text{ m/s}$, so $\text{Re} = \frac{1000 \times 5.00 \times 10^{-3} \times 1.667 \times 10^{-4}}{8.00 \times 10^{-4}} = 1.042$ (deeply laminar).
2. **Parallel-plate wall shear stress:** $\tau_w = \frac{6 \times 8.00 \times 10^{-4} \times 2.50 \times 10^{-10}}{5.00 \times 10^{-4} \times (1.00 \times 10^{-4})^2} = 0.240\text{ Pa}$ ($2.40\text{ dyn/cm}^2$).
3. **Transverse Peclet number and mixing length:** $\text{Pe}_h = \frac{5.00 \times 10^{-3} \times 1.00 \times 10^{-4}}{5.00 \times 10^{-10}} = 1000$, giving mixing length $L_{\text{mix}} = \text{Pe}_h h = 1000 \times 0.100\text{ mm} = 100\text{ mm}$. That is five times the $20.0\text{ mm}$ channel ($\text{Gz} = 5.00$), so the drug leaves the chip before it has diffused across the channel height. This channel is in the developing boundary-layer regime of Section 4.3, and the Taylor–Aris coefficient does not describe it.
4. **Macromolecule contrast:** Replacing the small drug with an albumin-sized protein ($D = 5.00 \times 10^{-11}\text{ m}^2/\text{s}$) at the same flow raises $\text{Pe}_h$ to $10{,}000$, $L_{\text{mix}}$ to $1.00\text{ m}$, and $\text{Gz}$ to $50.0$, so the protein is confined to an even thinner layer next to the wall.
5. **When Taylor–Aris does apply:** Slowing the flow $100$-fold to $Q = 0.150\ \mu\text{L/min}$ gives the small drug $\text{Pe}_h = 10.0$ and $L_{\text{mix}} = 1.00\text{ mm} \ll 20.0\text{ mm}$ ($\text{Gz} = 0.0500$). Solute now samples the whole channel height many times before it exits, and $D_{\text{TA}} / D = 1 + 100/210 = 1.476$.

## 6. Quantitative Scaling & Regime Comparison Table

| Microfluidic Hydrodynamic Regime | Controlling Dimensionless Group | Scaling Law | Physical & Assay Implication |
| --- | --- | --- | --- |
| Wide-slit Poiseuille flow | $\text{Re} \ll 10$, $h/w \ll 0.1$ | $\tau_w = \frac{6\mu Q}{w h^2}$, $\Delta P = \frac{12\mu L Q}{w h^3}$ | Uniform mid-width shear; $h^{-2}$ shear and $h^{-3}$ resistance fabrication sensitivity |
| Finite-aspect rectangular channel | $0.1 \le h/w \le 0.5$ | $R_{\text{hyd}} \propto [1 - 0.630(h/w)]^{-1}$ | Sidewall drag elevates central wall shear and creates low-shear corner dead zones |
| Pure molecular axial diffusion | $\text{Pe}_h < 5$, $\text{Gz} \ll 1$ | $D_{\text{TA}} \approx D$ | Sharp concentration switching limited only by molecular diffusivity |
| Taylor–Aris shear dispersion | $\text{Pe}_h > 15$, $L_{\text{ch}} \gg \text{Pe}_h h$ | $D_{\text{TA}} \approx D\,\text{Pe}_h^2 / 210$ | Parabolic shear smears drug pulses axially; front width grows with $Q$ |
| Lévêque boundary-layer entry | $\text{Gz} = \text{Pe}_h h / L_{\text{ch}} \gg 1$ | $\delta_c(x) \propto (D h x / U)^{1/3}$ | Thin floor concentration boundary layer; cells near inlet see stronger uptake/dosing |
| Axial-depletion-limited perfusion | $J_{\text{cell}} w L_{\text{ch}} / (Q C_{\text{in}}) > 0.15$ | $C_{\text{out}} = C_{\text{in}} - J_{\text{cell}} w L_{\text{ch}} / Q$ | Downstream cells experience hypoxic or nutrient-starved microenvironment |

## 7. Model Breakdown & Experimental Confounders

Rigid parallel-plate hydrodynamics and 1D Taylor–Aris theory break down under five recurring experimental confounders:

1. **Elastomeric PDMS channel bulging:** Under elevated driving pressure $\Delta P$, compliant PDMS roofs bow outward ($\Delta h / h \propto \Delta P w / (E_{\text{PDMS}} t_{\text{roof}})$). Because $\tau_w \propto h^{-2}$ and $R_{\text{hyd}} \propto h^{-3}$, a modest $15\%$ height bulge slashes wall shear stress by $24\%$ and introduces nonlinear flow–pressure hysteresis.
2. **Microbubble nucleation and meniscus shear spikes:** Outgassing at $37\ ^\circ\text{C}$ nucleates air bubbles that partially occlude microchannels, diverting flow into parallel branches and sweeping high-curvature air–liquid menisci across endothelial monolayers with transient peeling stresses far exceeding steady $\tau_w$.
3. **Pulsatile pump ripple and syringe compliance:** Stepper-motor syringe pumps and peristaltic rollers superimpose oscillatory flow harmonics onto mean $Q$; even when Womersley number $\text{Wo} = h\sqrt{\omega \rho / \mu} \ll 1$ keeps velocity quasi-steady, endothelial mechanosensors respond differently to pulsatile versus steady shear.
4. **Cell-monolayer roughness and glycocalyx slip:** Confluent endothelial domes protrude $3\text{–}8\ \mu\text{m}$ into shallow channels ($h \le 50\ \mu\text{m}$), perturbing local $\tau_w$ peaks over nuclei while porous glycocalyx layers attenuate shear directly at the lipid bilayer.
5. **Non-operational scope boundaries:** All shear, Peclet, and dispersion calculations are synthetic device-engineering bounds and establish no clinical hemodynamic criteria, vascular-graft approval pathways, human dosing schedules, or regulatory qualification.
