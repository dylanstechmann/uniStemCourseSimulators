# Sheet-Metal Forming, Bend Allowance, Springback & Casting/Molding Shrinkage Tolerances

## Learning aims

Sheet-metal bending, metal casting, and polymer injection molding produce the vast majority of instrument enclosures, optical breadboard brackets, and batch-fabricated structural frames in research and industry because they achieve far lower cycle cost and material waste than hogging thin walls out of solid billet. Yet every formative process introduces predictable geometric transformations between the flat blank or mold cavity and the finished room-temperature part: neutral-axis compression in bent sheet metal, elastic springback after die unloading, solidification shrinkage cavities in castings, and anisotropic thermal contraction in molded polymers. This lesson derives sheet-metal bend allowance, bend deduction, outer-fiber fracture strain, elastic springback over-bend compensation, V-die air-bending force, Chvorinov's solidification modulus rule, and cavity shrinkage scaling.

## Sheet-metal neutral-axis shift, bend allowance, and flat patterns

When ductile sheet metal of thickness $t$ is bent through an angle $\theta$ (measured as the angle through which the flange rotates, with complementary included angle $180^\circ - \theta$) around an inside punch radius $R_i$, material near the inner radius compresses plastically while material near the outer radius stretches in tension. Because radial equilibrium in curved plastic bending pushes the unstretched **neutral axis** inward from mid-thickness ($0.50 t$) toward the compression side, we locate the neutral axis at distance $K t$ from the inside bend surface, where $K \in [0.30, 0.50]$ is the dimensionless **K-factor** (typically $K \approx 0.33\text{ to }0.40$ for tight air bends with $R_i / t \approx 1\text{ to }2$, approaching $0.50$ for gentle bends with $R_i / t > 4$).

The true arc length of the neutral axis across the bend zone—the **bend allowance** $BA$—equals the neutral-axis radius $(R_i + K t)$ multiplied by the bend angle in radians $\theta_{\mathrm{rad}} = \theta_{\mathrm{deg}} \pi / 180$:

$$
BA = \theta_{\mathrm{rad}}\left(R_i + K t\right).
$$

On engineering drawings, flanges are usually dimensioned to sharp virtual outside mold-line intersections $L_1$ and $L_2$. For a bend angle $\theta \le 90^\circ$ (or general angle $\theta$), the **outside setback** ($OSSB$) from the tangent point of the outer bend radius to the sharp virtual corner is $(R_i + t)\tan(\theta/2)$. Subtracting the material actually consumed in the arc ($BA$) from the two overlapping virtual setbacks defines the **bend deduction** $BD$:

$$
BD = 2\left(R_i + t\right)\tan\left(\frac{\theta}{2}\right) - BA, \qquad L_{\mathrm{flat}} = L_1 + L_2 - BD.
$$

For a $90^\circ$ bend, $\tan(45^\circ) = 1$, simplifying to $BD = 2(R_i + t) - \frac{\pi}{2}(R_i + K t)$. Laser-cutting or waterjetting the flat blank to $L_{\mathrm{flat}}$ ensures that both bent flanges hit $L_1$ and $L_2$ accurately on the press brake.

To prevent outer-surface cracking (especially in lower-ductility tempers such as 6061-T6 aluminum, which fractures easily at $R_i < 2 t\text{ to }3 t$ compared with ductile 5052-H32 at $R_i \approx t$), evaluate the nominal **outer-fiber engineering tensile strain** (taking neutral axis near mid-thickness for a conservative fracture bound):

$$
\varepsilon_{\mathrm{out}} = \frac{(R_i + t) - (R_i + t/2)}{R_i + t/2} = \frac{1}{2(R_i / t) + 1}.
$$

Keeping $\varepsilon_{\mathrm{out}}$ well below the alloy's true fracture strain prevents orange-peel crazing and stress-corrosion cracking along the outside bend spine.

## Derivation: elastic springback compensation and V-die air-bending tonnage

### 1. Elastic springback angle recovery

Every real metal possesses both a yield strength $\sigma_y$ and a finite Young's modulus $E$. When the press-brake punch bottoms or reaches target stroke, the sheet carries an internal bending moment approximately equal to the fully plastic rectangular-section moment $M_p = \frac{\sigma_y w t^2}{4}$ (for an elastic-perfectly-plastic sheet of bend width $w$). Because wide sheets ($w \gg t$) suppress lateral Poisson anticlastic contraction along the bend line, bending proceeds in **plane strain** with effective flexural modulus $E' = \frac{E}{1 - \nu^2}$ and second moment of area $I = \frac{w t^3}{12}$.

When the punch retracts, the internal bending moment relaxes elastically from $M_p$ back to zero, imposing an elastic curvature recovery $\Delta\kappa$:

$$
\Delta\kappa = \frac{M_p}{E' I} = \frac{\sigma_y w t^2 / 4}{E' w t^3 / 12} = \frac{3\sigma_y}{E' t}.
$$

Integrating this uniform curvature change across the bent arc length $L_b \approx \theta_{\mathrm{load}} (R_i + t/2)$ yields the **elastic springback angle** $\Delta\theta = \Delta\kappa \cdot L_b$ and fractional springback ratio:

$$
\frac{\Delta\theta}{\theta_{\mathrm{load}}} = \frac{3\sigma_y\left(R_i + \frac{t}{2}\right)}{E' t}, \qquad \Delta\theta = \theta_{\mathrm{load}}\,\frac{3\sigma_y\left(R_i + \frac{t}{2}\right)}{E' t}.
$$

Look closely at the engineering consequences of this equation:
- High-strength, low-modulus alloys (for example, spring steel, 7075-T6 aluminum, or Ti-6Al-4V with large $\sigma_y / E'$) exhibit dramatically larger springback than mild 1018 steel or soft 5052 aluminum.
- Larger bend-radius-to-thickness ratios ($R_i / t$) increase springback linearly because a greater fraction of the cross-section remains elastically strained rather than deeply yielded.
- In air bending, operators deliberately **over-bend** by $\Delta\theta$ (targeting $\theta_{\mathrm{load}} \approx \theta_{\mathrm{target}} + \Delta\theta$) so elastic recovery lands accurately on $\theta_{\mathrm{target}}$.

### 2. V-die air-bending force

In three-point V-die air bending across a die opening width $W_d$ (conventionally selected as $W_d \approx 8 t$ for mild steels and ductile aluminum alloys), equilibrating the punch force $F_b$ against the ultimate plastic hinge moment across span $W_d$ with friction and strain-hardening die factor $K_{bf} \approx 1.33$ yields the standard press-brake sizing formula:

$$
F_b = \frac{K_{bf}\, \sigma_{\mathrm{UTS}}\, w\, t^2}{W_d}.
$$

Notice that doubling sheet thickness $t$ at fixed die width quadruples required press force ($t^2$); widening $W_d$ reduces tonnage proportionally at the expense of a larger natural air-bend inside radius ($R_i \approx 0.16 W_d$) and wider minimum flange length.

## Casting solidification and mold shrinkage cavity scaling

In sand, investment, and permanent-mold casting, molten metal transitions from liquid to solid while shrinking volumetrically ($4\%\text{ to }7\%$ for aluminum alloys). Unless molten feed metal from a **riser** remains liquid longer than the main casting section, isolated hot spots solidify last and collapse internally into shrinkage porosity. Solving one-dimensional semi-infinite heat conduction into the mold wall yields **Chvorinov's rule** for total solidification time $t_s$:

$$
t_s = B_m \left(\frac{V}{A}\right)^2 = B_m M^2,
$$

where $M = V / A$ is the casting **geometric modulus** (volume divided by heat-transfer surface area) and $B_m$ is the mold constant ($\mathrm{min/cm^2}$ or $\mathrm{s/mm^2}$) determined by alloy latent heat, superheat, and mold thermal diffusivity. Ensuring directional solidification requires sizing the riser so $M_{\mathrm{riser}} \ge 1.2 M_{\mathrm{casting}}$, giving $t_{s,\mathrm{riser}} \ge 1.44\, t_{s,\mathrm{casting}}$.

After full solidification, both cast metals and injection-molded polymers contract linearly during cooling to room temperature by a fractional **linear shrinkage** $s$ (typically $s \approx 0.010\text{ to }0.015$ for aluminum castings, $s \approx 0.004\text{ to }0.007$ for amorphous ABS/polycarbonate, and $s \approx 0.015\text{ to }0.025$ for semicrystalline acetal POM or nylon). If a mold cavity has room-temperature dimension $L_{\mathrm{mold}}$, the cooled part contracts to $L_{\mathrm{part}} = L_{\mathrm{mold}}(1 - s)$. Inverting this exact relation determines the required machined cavity size:

$$
L_{\mathrm{mold}} = \frac{L_{\mathrm{part}}}{1 - s}.
$$

Additionally, vertical cavity walls of height $H$ require a **draft angle** $\theta_d$ (typically $1^\circ\text{ to }2^\circ$ for smooth injection molds and $2^\circ\text{ to }3^\circ$ for sand castings) to eject without galling, creating a one-sided wall offset $\Delta x_{\mathrm{draft}} = H \tan\theta_d$ that designers must explicitly accommodate in datum and clearance budgets.

## Fully worked example

Design both a sheet-metal optical-enclosure bracket and a companion molded/cast housing feature:

1. **Sheet-metal bracket (5052-H32 aluminum, $t = 2.00\ \mathrm{mm}$, $R_i = 3.00\ \mathrm{mm}$, $K = 0.40$, $\theta = 90.0^\circ$, $L_1 = 40.0\ \mathrm{mm}$, $L_2 = 60.0\ \mathrm{mm}$, bend width $w = 100.0\ \mathrm{mm}$, V-die $W_d = 16.0\ \mathrm{mm}$, $\sigma_y = 193.0\ \mathrm{MPa}$, $\sigma_{\mathrm{UTS}} = 228.0\ \mathrm{MPa}$, $E = 70.3\ \mathrm{GPa}$, $\nu = 0.33$):**
   - Bend allowance and deduction:
     $$
     BA = \frac{\pi}{2}\left(3.00 + 0.40 \times 2.00\right) = 5.969\ \mathrm{mm}, \qquad BD = 2(3.00 + 2.00)\tan 45^\circ - 5.969 = 4.031\ \mathrm{mm}.
     $$
     Flat-blank length is $L_{\mathrm{flat}} = 40.0 + 60.0 - 4.031 = 95.97\ \mathrm{mm}$.
   - Outer-fiber strain is $\varepsilon_{\mathrm{out}} = 1 / [2(1.50) + 1] = 0.250$ ($25.0\%$).
   - Plane-strain modulus $E' = 70{,}300 / (1 - 0.33^2) = 78{,}891\ \mathrm{MPa}$, giving springback recovery
     $$
     \Delta\theta = 90.0^\circ \times \frac{3(193.0)(3.00 + 1.00)}{78{,}891 \times 2.00} = 1.32^\circ,
     $$
     so the brake bends to approximately $91.3^\circ$ under load to recover cleanly to $90.0^\circ$.
   - V-die bending force ($K_{bf} = 1.33$):
     $$
     F_b = \frac{1.33(228.0)(100.0)(2.00)^2}{16.0} = 7581\ \mathrm{N} = 7.58\ \mathrm{kN}.
     $$

2. **Chvorinov riser check and polymer mold cavity shrinkage:**
   - A cast aluminum plate ($10.0 \times 10.0 \times 2.0\ \mathrm{cm}$, $B_m = 2.50\ \mathrm{min/cm^2}$) has $V = 200\ \mathrm{cm^3}$, $A = 280\ \mathrm{cm^2}$, modulus $M_{\mathrm{cast}} = 0.7143\ \mathrm{cm}$, and solidification time $t_s = 2.50(0.7143)^2 = 1.28\ \mathrm{min}$. A cylindrical side riser ($D = H = 6.0\ \mathrm{cm}$) has $M_{\mathrm{riser}} = D / 6 = 1.00\ \mathrm{cm} = 1.40\, M_{\mathrm{cast}}$, solidifying in $2.50\ \mathrm{min}$—safely after the plate.
   - An injection-molded acetal (POM) housing ($s = 0.020$) targeting $L_{\mathrm{part}} = 80.00\ \mathrm{mm}$ requires mold cavity dimension
     $$
     L_{\mathrm{mold}} = \frac{80.00}{1 - 0.020} = 81.63\ \mathrm{mm},
     $$
     preventing the $0.03\ \mathrm{mm}$ systematic undersize introduced by the sloppy first-order approximation $L_{\mathrm{part}}(1 + s) = 81.60\ \mathrm{mm}$.

## Regimes and model breakdown

Constant-$K$ flat-pattern formulas break down when bends occur parallel versus perpendicular to sheet rolling grain direction, when sharp bottoming/coining thins the bend apex, or when holes sit closer than $2.5 t + R_i$ to the bend tangent line (distorting circular holes into ovals). Elastic-perfectly-plastic springback neglects Bauschinger unloading softening and work hardening, which matter strongly in advanced high-strength automotive steels. In injection molding, real shrinkage varies significantly with wall thickness, packing pressure, gate distance, and glass-fiber alignment (anisotropic flow-vs.-cross-flow shrinkage), causing warpage that uniform $1/(1-s)$ scaling cannot capture. All forming and casting formulas here are synthetic teaching models and do not constitute press-brake setup safety procedures, foundry authorization, or production release approval.
