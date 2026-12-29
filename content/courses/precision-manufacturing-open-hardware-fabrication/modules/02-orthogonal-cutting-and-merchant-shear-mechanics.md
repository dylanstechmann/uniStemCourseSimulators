# Orthogonal Metal Cutting, Chip Compression & Merchant Shear-Plane Mechanics

## Learning aims

Every turning, drilling, broaching, and milling operation shears ductile metal at extreme strain rates ($\dot{\gamma} \sim 10^3\text{ to }10^5\ \mathrm{s}^{-1}$) and severe plastic shear strains ($\gamma_s \sim 1.5\text{ to }4.0$) inside a localized primary deformation zone ahead of the cutting edge. Understanding how tool rake geometry, chip compression, and tool-chip interface friction determine cutting force, thrust force, and specific cutting energy explains why a slightly dull positive-rake insert suddenly doubles spindle load or why high-friction gummy alloys generate built-up edges that ruin surface finish. This lesson formulates the idealized two-dimensional orthogonal metal cutting model, derives the kinematic chip-thickness and shear-strain relations, constructs Eugene Merchant's equilibrium force circle, and bounds where real three-dimensional oblique cutting and segmented chip formation depart from Merchant's minimum-energy theory.

## Orthogonal cutting geometry and chip compression

In **orthogonal cutting**, a straight, sharp cutting edge oriented strictly perpendicular to the cutting velocity vector $\mathbf{V}$ removes a layer of uniform uncut chip thickness $t_0$ and width of cut $w$ (where $w \gg t_0$ enforces plane-strain deformation with negligible side spread). The tool face over which the severed chip slides is tilted back from the vertical normal by the **rake angle** $\alpha$, while a positive **clearance (relief) angle** prevents the tool flank from rubbing against the newly generated workpiece surface.

Because plastic shear compresses the material axially while conserving volume (at constant chip width $w$), the exiting chip emerges thicker and slower than the incoming uncut layer: $t_c > t_0$ and $V_c < V$. Define the **chip thickness ratio** (cutting ratio) $r_c$:

$$
r_c = \frac{t_0}{t_c} = \frac{V_c}{V} < 1.
$$

Its reciprocal $1/r_c = t_c / t_0$ is frequently called the chip compression ratio. Treating the primary deformation zone as a thin planar shear zone inclined at the **shear plane angle** $\phi$ relative to the cutting velocity direction, continuity across the shear plane of length $L_s$ gives two geometric expressions for $L_s$:

$$
L_s = \frac{t_0}{\sin\phi} = \frac{t_c}{\cos(\phi - \alpha)}.
$$

Dividing these equalities yields $r_c = \frac{t_0}{t_c} = \frac{\sin\phi}{\cos(\phi - \alpha)}$. Expanding $\cos(\phi - \alpha) = \cos\phi\cos\alpha + \sin\phi\sin\alpha$ and dividing numerator and denominator by $\cos\phi$ gives the exact kinematic shear-plane angle directly from measurable chip thickness $t_c$ and known rake angle $\alpha$:

$$
\tan\phi = \frac{r_c \cos\alpha}{1 - r_c \sin\alpha}.
$$

Notice the practical metrology value of this equation: a machinist or researcher does not need a high-speed camera to measure $\phi$; weighing a measured length of chip (or measuring $t_c$ with a point micrometer) gives $r_c$, which immediately determines $\phi$.

From the velocity hodograph triangle relating cutting speed $V$, chip sliding velocity $V_c$ (along the rake face at angle $\pi/2 - \alpha$), and shear velocity $V_s$ (along the shear plane at angle $\phi$), the law of sines yields

$$
V_c = V \frac{\sin\phi}{\cos(\phi - \alpha)} = r_c V, \qquad V_s = V \frac{\cos\alpha}{\cos(\phi - \alpha)}.
$$

Viewing the chip as a deck of thin cards sliding along the shear plane gives the plastic **shear strain** $\gamma_s$ imparted in the primary zone:

$$
\gamma_s = \frac{\cos\alpha}{\sin\phi \cos(\phi - \alpha)} = \cot\phi + \tan(\phi - \alpha).
$$

Observe that decreasing the shear plane angle $\phi$ (for example, due to high tool-chip friction or negative rake angle) inflates $\cot\phi$ rapidly, producing thick, heavily strained chips and much higher energy dissipation per unit volume removed.

## Derivation: Merchant force circle, shear stress, and minimum-energy shear angle

In steady orthogonal cutting, the chip behaves as a free body in static equilibrium under two equal and opposite resultant forces of magnitude $R$: the force exerted by the workpiece across the shear plane (resolved into shear force $F_s$ along the plane and normal compressive force $F_n$ perpendicular to it) and the force exerted by the tool rake face (resolved into tangential friction force $F$ up the rake face and normal force $N$ perpendicular to the rake face). Both decompositions represent diameters of the same geometric circle—**Merchant's force circle**—which also contains the laboratory dynamometer components: **cutting force** $F_c$ (parallel to $\mathbf{V}$) and **thrust (feed) force** $F_t$ (perpendicular to $\mathbf{V}$).

Projecting $F_c$ and $F_t$ onto the rake face (tilted by $\alpha$) yields the friction and normal forces on the tool:

$$
F = F_c \sin\alpha + F_t \cos\alpha, \qquad N = F_c \cos\alpha - F_t \sin\alpha.
$$

The average Coulomb **coefficient of friction** $\mu_f$ and **friction angle** $\beta$ along the tool-chip interface follow immediately:

$$
\mu_f = \tan\beta = \frac{F}{N} = \frac{F_t + F_c \tan\alpha}{F_c - F_t \tan\alpha}.
$$

Simultaneously projecting $F_c$ and $F_t$ onto the shear plane (inclined at $\phi$) gives the shear force $F_s$ and normal force $F_n$ across the primary shear zone:

$$
F_s = F_c \cos\phi - F_t \sin\phi, \qquad F_n = F_c \sin\phi + F_t \cos\phi.
$$

Since the shear plane cross-sectional area is $A_s = w L_s = w t_0 / \sin\phi$, the mean dynamic **shear flow stress** $\tau_s$ and **specific cutting energy** $u_c$ (energy expended per unit volume of removed metal, equal to cutting power $F_c V$ divided by volumetric removal rate $w t_0 V$) are

$$
\tau_s = \frac{F_s}{A_s} = \frac{(F_c \cos\phi - F_t \sin\phi)\sin\phi}{w t_0}, \qquad u_c = \frac{F_c V}{w t_0 V} = \frac{F_c}{w t_0}.
$$

Notice the dimensional elegance of $u_c$: $1\ \mathrm{N/mm^2} = 1\ \mathrm{MPa} = 1\ \mathrm{J/cm^3} = 10^{-3}\ \mathrm{J/mm^3}$. Expressing $F_c$ in terms of the resultant $R = F_s / \cos(\phi + \beta - \alpha)$ and $F_s = \tau_s w t_0 / \sin\phi$ produces

$$
F_c = R \cos(\beta - \alpha) = \frac{\tau_s w t_0 \cos(\beta - \alpha)}{\sin\phi \cos(\phi + \beta - \alpha)}.
$$

Eugene Merchant hypothesized that the unconstrained shear plane adopts the angle $\phi_M$ that minimizes total cutting work $F_c V$ (holding $\tau_s$, $\beta$, and $\alpha$ constant). Setting $\frac{d F_c}{d\phi} = 0$ requires maximizing the denominator $\sin\phi \cos(\phi + \beta - \alpha) = \frac{1}{2}\left[\sin(2\phi + \beta - \alpha) - \sin(\beta - \alpha)\right]$, which peaks when $2\phi_M + \beta - \alpha = \frac{\pi}{2}$:

$$
\phi_M = \frac{\pi}{4} + \frac{\alpha}{2} - \frac{\beta}{2}.
$$

This compact equation encapsulates two foundational machining rules: increasing positive rake angle $\alpha$ increases $\phi$ (thinning the chip and lowering cutting force), whereas poor lubrication or sticky chip-tool friction raises $\beta$, collapsing $\phi$ and multiplying cutting forces and heat generation.

## Fully worked example

Consider an orthogonal tube-end turning experiment on a synthetic low-carbon steel specimen ($w = 3.00\ \mathrm{mm}$, uncut chip thickness $t_0 = 0.200\ \mathrm{mm}$, cutting speed $V = 120.0\ \mathrm{m/min} = 2.00\ \mathrm{m/s}$) using a sharp carbide tool with rake angle $\alpha = 10.0^\circ$. Post-cut chip measurement records average chip thickness $t_c = 0.400\ \mathrm{mm}$, while a two-axis dynamometer reads steady cutting force $F_c = 960.0\ \mathrm{N}$ and thrust force $F_t = 420.0\ \mathrm{N}$.

1. **Chip thickness ratio, shear-plane angle, velocities, and shear strain:**
   $$
   r_c = \frac{t_0}{t_c} = \frac{0.200}{0.400} = 0.500.
   $$
   Substituting $r_c = 0.500$ and $\alpha = 10.0^\circ$ ($\cos 10^\circ = 0.98481$, $\sin 10^\circ = 0.17365$) yields
   $$
   \tan\phi = \frac{0.500(0.98481)}{1 - 0.500(0.17365)} = \frac{0.49240}{0.91318} = 0.53922 \implies \phi = 28.33^\circ.
   $$
   The chip slides along the rake face at $V_c = r_c V = 60.0\ \mathrm{m/min}$, while primary shear velocity is $V_s = 120.0 \cos 10^\circ / \cos(18.33^\circ) = 124.5\ \mathrm{m/min}$. Total primary-zone shear strain is
   $$
   \gamma_s = \cot(28.33^\circ) + \tan(18.33^\circ) = 1.855 + 0.331 = 2.186.
   $$

2. **Tool-chip friction, shear stress, and specific cutting energy:**
   With $\tan 10^\circ = 0.17633$:
   $$
   \mu_f = \frac{420.0 + 960.0(0.17633)}{960.0 - 420.0(0.17633)} = \frac{589.27}{885.94} = 0.6651 \implies \beta = \arctan(0.6651) = 33.63^\circ.
   $$
   Resolving onto the shear plane (with the unrounded angle, $\cos\phi = 0.88019$ and $\sin\phi = 0.47462$) gives $F_s = 960.0(0.88019) - 420.0(0.47462) = 645.6\ \mathrm{N}$ across shear area $A_s = (3.00 \times 0.200)/0.47462 = 1.2642\ \mathrm{mm^2}$, yielding dynamic shear stress
   $$
   \tau_s = \frac{645.64}{1.2642} = 510.7\ \mathrm{MPa}.
   $$
   Specific cutting energy and cutting power are
   $$
   u_c = \frac{F_c}{w t_0} = \frac{960.0}{3.00 \times 0.200} = 1600\ \mathrm{MPa} = 1.60\ \mathrm{J/mm^3}, \qquad P_c = F_c V = 960.0 \times 2.00 = 1920\ \mathrm{W}.
   $$
   Notice that roughly $70\%\text{ to }80\%$ of $P_c$ enters the primary shear zone ($F_s V_s \approx 1340\ \mathrm{W}$, mostly carried away in the hot chip at high speed), while the remaining $20\%\text{ to }30\%$ dissipates in secondary rake-face friction ($F V_c \approx 580\ \mathrm{W}$), directly heating the cutting edge.

3. **Comparison with Merchant's minimum-energy prediction:**
   $$
   \phi_M = 45.0^\circ + \frac{10.0^\circ}{2} - \frac{33.63^\circ}{2} = 33.19^\circ.
   $$
   Merchant's ideal equation predicts $\phi_M = 33.19^\circ$, about $4.9^\circ$ higher than the observed $28.33^\circ$—a classic empirical discrepancy caused by assuming $\tau_s$ is independent of normal stress, strain hardening, and sticking-friction zone length along the rake face.

## Regimes and model breakdown

Merchant's thin-plane model presupposes continuous ductile chip formation, an infinitely sharp cutting edge ($r_{\mathrm{edge}} \ll t_0$), and uniform Coulomb sliding friction across the rake face. Four physical effects break those assumptions on real CNC machines. First, when uncut chip thickness approaches the cutting-edge hone radius ($t_0 \lesssim 2 r_{\mathrm{edge}}$), ploughing and elastic rubbing dominate over clean shearing, driving specific cutting energy $u_c$ sharply upward (the **size effect**). Second, at low cutting speeds in carbon steels and soft aluminum alloys, strain-hardened metal welds onto the rake face as a **built-up edge (BUE)**, periodically altering effective rake geometry and tearing the finished surface. Third, in low-thermal-conductivity alloys such as titanium Ti-6Al-4V and nickel superalloys, adiabatic thermal softening triggers **serrated (sawtooth) segmented chips** rather than steady continuous flow. Fourth, practical lathe tools and helical end mills perform **oblique cutting** with nonzero inclination angles and curved nose radii. All orthogonal models here are synthetic instructional frameworks and do not replace shop-floor tooling data or machine-safety qualification.
