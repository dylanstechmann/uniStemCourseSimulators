# Wall Shear Stress, Velocity Gradients & Mechanobiology of Cultured Monolayers

## Learning aims

Cells lining blood vessels, renal tubules, and airway epithelium do not experience fluid pressure alone—they sense the tangential frictional drag per unit area exerted by moving fluid, known as **wall shear stress** ($\tau_w$). Microfluidic perfusion chips are widely used in preclinical mechanobiology research because a single millimeter-wide channel can reproduce tightly controlled laminar shear profiles using microliters of culture medium. This module derives exact wall shear stress expressions for parallel-plate slits and circular microvessels, compares constant-flow versus constant-pressure sensitivity to channel geometry, evaluates sidewall uniformity limits, and reconciles shear constraints with residence time and metabolic supply.

## Shear stress and shear rate in Newtonian microchannels

For an incompressible Newtonian fluid of constant viscosity $\mu$, tangential shear stress at a stationary solid wall is proportional to the normal velocity gradient (wall shear rate $\dot{\gamma}_w$):

$$
\tau_w = \mu \dot{\gamma}_w = \mu \left. \left|\frac{\partial u_x}{\partial n}\right| \right|_{\text{wall}},
$$

measured in pascals ($\mathrm{Pa} = \mathrm{N/m^2}$). Biomedical and mechanobiology literature frequently expresses wall shear stress in dynes per square centimeter ($\mathrm{dyn/cm^2}$); the exact SI conversion is

$$
1\ \mathrm{Pa} = 10\ \mathrm{dyn/cm^2}, \qquad 0.1\ \mathrm{Pa} = 1\ \mathrm{dyn/cm^2}.
$$

In teaching reference models of mammalian physiology (strictly non-clinical educational context), venous endothelial monolayers typically experience $\sim 0.1\text{–}0.5\ \mathrm{Pa}$ ($1\text{–}5\ \mathrm{dyn/cm^2}$), arterial endothelium experiences $\sim 1.0\text{–}2.5\ \mathrm{Pa}$ ($10\text{–}25\ \mathrm{dyn/cm^2}$), while fragile hepatocytes or stem-cell monolayers in low-shear sinusoid mimics often target $\lesssim 0.05\text{–}0.2\ \mathrm{Pa}$ ($0.5\text{–}2\ \mathrm{dyn/cm^2}$) to prevent detachment or unintended mechanotransduction.

## Derivation: slit and circular wall shear stress from force balance and Poiseuille profiles

### 1. Wide parallel-plate slit ($h \ll w$)

Recall from Lesson 2 the parabolic velocity profile between plates at $z = \pm h/2$:

$$
u_x(z) = \frac{\Delta P}{2\mu L}\left(\frac{h^2}{4} - z^2\right) = \frac{6Q}{wh^3}\left(\frac{h^2}{4} - z^2\right).
$$

Differentiating with respect to $z$ and evaluating at the bottom wall ($z = -h/2$, where monolayers adhere):

$$
\dot{\gamma}_w = \left. \frac{du_x}{dz} \right|_{z = -h/2} = \frac{6Q}{wh^3}\left(-2\left(-\frac{h}{2}\right)\right) = \frac{6Q}{w h^2}.
$$

Multiplying by $\mu$ gives the canonical slit wall shear stress in terms of either volumetric flow rate $Q$ or pressure gradient $\Delta P / L$:

$$
\tau_{w,\mathrm{slit}} = \frac{6\mu Q}{w h^2} = \frac{h}{2}\frac{\Delta P}{L}.
$$

Verify the second equality by an elementary control-volume force balance! On a fluid slab of length $L$, width $w$, and height $h$, the net pressure force driving the slab forward is $\Delta P (wh)$. Neglecting sidewalls ($h \ll w$), viscous drag acts equally on the top and bottom plates of combined area $2wL$, producing resisting force $2 w L \tau_w$. Equating driving and resisting forces yields $\Delta P (wh) = 2wL\tau_w \implies \tau_w = \frac{h}{2}\frac{\Delta P}{L}$, independent of whether the fluid is Newtonian or non-Newtonian!

### 2. Circular microvessel of radius $r$

From the circular Poiseuille profile $u_x(r') = \frac{\Delta P}{4\mu L}(r^2 - r'^2)$ and $Q = \frac{\pi r^4 \Delta P}{8\mu L}$:

$$
\tau_{w,\mathrm{circ}} = \mu \left|\frac{du_x}{dr'}\right|_{r'=r} = \frac{r}{2}\frac{\Delta P}{L} = \frac{4\mu Q}{\pi r^3} = \frac{32\mu Q}{\pi D^3}.
$$

Notice a vital distinction between **flow-controlled (syringe-pump)** and **pressure-controlled** operation when channel height $h$ varies due to fabrication tolerances or cell-layer thickness:
- At fixed volumetric flow rate $Q$: $\tau_w \propto h^{-2}$, so a $-10\%$ reduction in height increases wall shear stress by $0.90^{-2} - 1 = +23.5\%$.
- At fixed pressure drop $\Delta P$: $\tau_w = \frac{h}{2}\frac{\Delta P}{L} \propto h^{+1}$, so a $-10\%$ reduction in height *decreases* wall shear stress by $-10\%$ (because $Q \propto h^3$ drops sharply!).

## Sidewall shear non-uniformity and design aspect ratio

In a rectangular channel of finite width $w$, no-slip sidewalls force $\tau_w \to 0$ at the bottom corners ($y = \pm w/2$) and raise centerline bottom shear slightly above $6\mu Q/(wh^2)$ for a fixed $Q$. By Son's rectangular correction approximation (valid for $h \le w$), the centerline floor shear stress is approximately

$$
\tau_{w,\mathrm{center}} \approx \frac{6\mu Q}{w h^2}\left(1 + \frac{h}{w}\right) f^*(h/w),
$$

while the fraction of the channel floor experiencing shear within $\pm 5\%$ of the plateau value grows rapidly with aspect ratio $w/h$: for $w/h = 2$, nearly the entire floor varies steeply; for $w/h \ge 10$, roughly $80\text{–}85\%$ of the floor sits in a flat uniform-shear plateau. Mechanobiology culture channels therefore intentionally choose high aspect ratios ($w/h \ge 5\text{–}10$) so cultured cells experience homogeneous shear rather than a wide distribution of corner artifacts.

## Fully worked example

Evaluate wall shear stress, wall shear rate, and height-error sensitivity for synthetic capstone rehearsal chip **R_CHIP_1**: width $w = 200\ \mu\mathrm{m}$, height $h = 50\ \mu\mathrm{m}$, length $L = 25\ \mathrm{mm}$, culture medium viscosity $\mu = 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$, and flow rate $Q = 5.0\ \mu\mathrm{L/min} = 8.333 \times 10^{-11}\ \mathrm{m^3/s}$.

1. **Wide-slit wall shear stress and shear rate:**
   $$
   \tau_w = \frac{6\mu Q}{w h^2} = \frac{6(1.00 \times 10^{-3})(8.333 \times 10^{-11})}{(2.0 \times 10^{-4})(5.0 \times 10^{-5})^2} = \frac{5.00 \times 10^{-13}}{5.00 \times 10^{-13}} = 1.000\ \mathrm{Pa} = 10.0\ \mathrm{dyn/cm^2}.
   $$
   The wall shear rate is $\dot{\gamma}_w = \tau_w / \mu = 1.000 / (1.00 \times 10^{-3}) = 1000\ \mathrm{s}^{-1}$. This sits cleanly in the center of the synthetic endothelial teaching window ($0.50\text{–}2.00\ \mathrm{Pa}$).

2. **Check the force-balance relationship:** In the wide-slit limit ($\Delta P_{\mathrm{slit}} = 12\mu L Q / (wh^3) = 1000\ \mathrm{Pa}$), $\frac{h}{2}\frac{\Delta P_{\mathrm{slit}}}{L} = \frac{5.0 \times 10^{-5}}{2}\frac{1000}{0.025} = 1.000\ \mathrm{Pa}$, confirming consistency. (With the finite-aspect-ratio $h/w = 0.25$ total pressure drop $\Delta P_{\mathrm{rect}} = 1186.9\ \mathrm{Pa}$, the extra $186.9\ \mathrm{Pa}$ balances viscous drag on the two vertical sidewalls.)

3. **Effect of monolayer thickness:** Suppose a confluent cellular monolayer plus glycocalyx is $5\ \mu\mathrm{m}$ thick, reducing the effective lumen height from $50\ \mu\mathrm{m}$ to $45\ \mu\mathrm{m}$ ($-10\%$). Under constant syringe-pump flow $Q = 5.0\ \mu\mathrm{L/min}$, the actual shear stress experienced by the apical cell surface jumps to
   $$
   \tau_w' = 1.000 \times \left(\frac{50}{45}\right)^2 = 1.235\ \mathrm{Pa} \quad (+23.5\%).
   $$
   In ultra-shallow channels ($h \lesssim 30\ \mu\mathrm{m}$), ignoring cell thickness introduces substantial shear-stress error.

## Regimes and model breakdown

The ideal formula $\tau_w = 6\mu Q / (w h^2)$ assumes rigid planar walls, steady Newtonian flow, negligible aspect-ratio edge zones ($w \gg h$), and zero surface roughness. It breaks down when: (i) cell domes or micro-pillars protrude substantially into the channel lumen, creating localized shear spikes; (ii) pulsatile pumping has Womersley number $Wo = h\sqrt{\omega / \nu} \gtrsim 1$, causing velocity gradients to lag pressure; (iii) culture media supplemented with high-molecular-weight dextran or whole blood exhibit shear-thinning viscosity; or (iv) elastomeric PDMS ceilings deflect upward under elevated backpressure, widening $h$ and reducing true shear below the rigid-wall prediction. All physiological shear windows cited here are teaching reference intervals and do not constitute clinical, veterinary, or medical-device culture specifications.
