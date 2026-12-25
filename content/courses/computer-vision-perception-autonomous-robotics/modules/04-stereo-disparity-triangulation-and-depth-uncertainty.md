# Stereo Disparity Triangulation & Quadratic Depth Uncertainty Scaling

## Learning aims

Once stereo rectification aligns left and right images onto common horizontal scanlines, metric three-dimensional depth follows from a remarkably compact inverse relationship between depth $z$ and horizontal pixel **disparity** $d = u_L - u_R$. Yet that very simplicity hides one of the sharpest physical trade-offs in robotic perception: because depth varies inversely with disparity, a fixed sub-pixel matching error $\delta d$ causes depth uncertainty $\delta z$ to explode **quadratically** with standoff distance $z$. Mounting an overhead stereo bar twice as high to keep it clear of a tall robotic arm quadruples its depth error—potentially turning a sub-millimeter pick-and-place cell into a collision-prone failure.

This lesson derives the rectified stereo triangulation equations for $(X, Y, Z)$, establishes the exact quadratic depth-uncertainty law $\delta z = z^2 \delta d / (f B)$, quantifies the minimum working range and stereo baseline-occlusion trade-off, and explains how sub-pixel cost-curve interpolation sharpens disparity matching. Both algebraic formulas derived here (`f * B / d` and `z**2 * dd / (f * B)`) serve as core symbolic checks, and the quadratic standoff curve anchors our first interactive plotting exercise. All examples are original synthetic teaching constructions and provide no ISO-10218 physical safety certification, live actuator authorization, or clinical automation validation.

## Rectified stereo triangulation geometry

Consider a rectified horizontal stereo rig consisting of two identical pinhole cameras with common focal length $f$ (in pixels), common principal point $(c_x, c_y)$, parallel optical axes aligned with $+Z$, and right camera center displaced by baseline $+B$ along $+X$ relative to the left camera origin $\mathbf{O}_L$. Let a 3D scene point have coordinates $(X, Y, z)$ expressed in the left camera frame $\mathcal{F}_L$. In the right camera frame $\mathcal{F}_R$, the same point has coordinates $(X - B, Y, z)$.

Applying pinhole projection to both cameras yields horizontal pixel coordinates $u_L$ and $u_R$ alongside shared vertical coordinate $v_L = v_R$:

$$
u_L = f \frac{X}{z} + c_x, \qquad u_R = f \frac{X - B}{z} + c_x, \qquad v_L = v_R = f \frac{Y}{z} + c_y.
$$

Define the horizontal **disparity** $d = u_L - u_R$ (strictly positive for every finite point in front of the cameras, approaching $0$ at optical infinity):

$$
d = u_L - u_R = \left(f \frac{X}{z} + c_x\right) - \left(f \frac{X - B}{z} + c_x\right) = \frac{f\, B}{z}.
$$

Solving directly for depth $z$ and substituting back into the left-camera projection equations recovers the full three-dimensional metric point $(X, Y, z)$ in $\mathcal{F}_L$:

$$
z = \frac{f\, B}{d}, \qquad X = \frac{(u_L - c_x)\, B}{d}, \qquad Y = \frac{(v_L - c_y)\, B}{d}.
$$

Inspect the units carefully: because $f$ and $d$ are both measured in pixels, their ratio $f / d$ is dimensionless, so depth $z$ inherits the exact physical length unit of baseline $B$ (meters if $B$ is in meters, millimeters if $B$ is in millimeters). Notice also that lateral coordinates $X$ and $Y$ scale directly with baseline-per-disparity ratio $B / d = z / f$, which is identical to the monocular ground sampling distance $\Delta s$ derived in Lesson 1.

Because real stereo block-matching or semi-global matching (SGM) pipelines search over a finite maximum disparity window $d \in (0, d_{\max}]$ to bound compute time and reject wild false matches, every stereo head also exhibits a hard **minimum working range**:

$$
z_{\min} = \frac{f\, B}{d_{\max}}.
$$

Targets closer than $z_{\min}$ shift farther than $d_{\max}$ pixels between left and right images and disappear into the stereo **near-field blind zone**, where parts of the workspace visible to the left camera fall outside the right camera's field of view or become shadowed by tall neighboring vessels (baseline occlusion).

## Derivation: quadratic depth uncertainty scaling and baseline design bounds

Now propagate finite sub-pixel disparity matching uncertainty $\delta d$ (arising from sensor noise, finite window correlation, discrete quantization, and residual rectification tilt) into metric depth uncertainty $\delta z$. Differentiate the exact triangulation law $z(d) = f B / d$ with respect to disparity $d$:

$$
\frac{\partial z}{\partial d} = -\frac{f\, B}{d^2}.
$$

Substitute $d = f B / z$ into the denominator to express depth sensitivity purely in terms of working standoff distance $z$ and stereo hardware product $f B$:

$$
\left|\frac{\partial z}{\partial d}\right| = \frac{f\, B}{(f B / z)^2} = \frac{z^2}{f\, B}.
$$

Applying first-order uncertainty propagation $\delta z = |\partial z / \partial d|\, \delta d$ yields the foundational **quadratic stereo depth-uncertainty equation**:

$$
\delta z = \frac{z^2\, \delta d}{f\, B}.
$$

Pause to examine every single exponent in this expression—it governs the entire mechanical and optical architecture of 3D robotic perception:

1. **Quadratic standoff penalty ($\delta z \propto z^2$):** Doubling camera standoff height $z$ quadruples depth error ($2^2 = 4\times$), and tripling standoff height magnifies depth error ninefold ($3^2 = 9\times$). Meanwhile, lateral monocular pixel uncertainty grows only linearly ($\delta X = z\,\delta u / f \propto z^1$). Consequently, stereo error ellipsoids stretch rapidly into elongated "cigars" pointing along the optical $Z$ axis as range increases!
2. **Inverse focal-baseline product ($\delta z \propto (f B)^{-1}$):** Doubling either focal length $f$ (narrower lens or denser pixel pitch) or stereo baseline $B$ halves depth uncertainty at fixed $z$. Solving directly for the **minimum required baseline** $B_{\min}$ needed to satisfy a target depth tolerance $\delta z_{\max}$ at working range $z$ gives
   $$
   B_{\min} = \frac{z^2\, \delta d}{f\, \delta z_{\max}}.
   $$
3. **Sub-pixel disparity matching leverage ($\delta z \propto \delta d$):** Integer pixel block matching limits $\delta d \approx 0.5\ \mathrm{px}$ (peak quantization error) or $0.29\ \mathrm{px}$ RMS. Fitting a three-point parabola to matching costs $C(d_0 - 1)$, $C(d_0)$, and $C(d_0 + 1)$ around the integer minimum $d_0$,
   $$
   d^* = d_0 + \frac{C(d_0 - 1) - C(d_0 + 1)}{2\left[C(d_0 - 1) - 2 C(d_0) + C(d_0 + 1)\right]},
   $$
   routinely sharpens disparity noise to $\delta d \approx 0.10\text{ to }0.20\ \mathrm{px}$ on well-textured matte surfaces, cutting depth error three- to fivefold without changing hardware!

Yet widening baseline $B$ cannot be pushed arbitrarily far: wider baselines enlarge the near-field blind zone ($z_{\min} \propto B$), increase perspective foreshortening between left and right views (making template correlation harder), and cause tall labware such as $50\ \mathrm{mL}$ bottle racks to occlude adjacent microplate wells in one of the two cameras. Optimal benchtop stereo design balances the quadratic depth budget against minimum range and occlusion geometry—usually placing the stereo head as close as robot arm clearance permits rather than mounting a wide-baseline rig high on the ceiling.

## Fully worked example

Design and audit a synthetic benchtop stereo vision head for a microplate pick-and-place cell with focal length $f = 1000.0\ \mathrm{px}$, baseline $B = 0.100\ \mathrm{m}$ ($100.0\ \mathrm{mm}$), sub-pixel disparity matching uncertainty $\delta d = 0.20\ \mathrm{px}$, and maximum disparity search window $d_{\max} = 250.0\ \mathrm{px}$. Notice the hardware focal-baseline product is $f B = 1000.0 \times 0.100 = 100.0\ \mathrm{px \cdot m}$.

1. **Triangulated depth and minimum working range:**
   For a vial cap matched at disparity $d = 125.0\ \mathrm{px}$, metric depth is
   $$
   z = \frac{f\, B}{d} = \frac{1000.0 \times 0.100}{125.0} = \frac{100.0}{125.0} = 0.800\ \mathrm{m}.
   $$
   At the upper edge of the disparity search window ($d_{\max} = 250.0\ \mathrm{px}$), the minimum working range is
   $$
   z_{\min} = \frac{f\, B}{d_{\max}} = \frac{100.0}{250.0} = 0.400\ \mathrm{m}.
   $$

2. **Quadratic depth uncertainty across standoff distances $z = 0.50, 1.00, 1.50, 2.00\ \mathrm{m}$:**
   Converting $\delta z$ to millimeters ($\times 1000\ \mathrm{mm/m}$) yields the clean quadratic curve $\delta z\,[\mathrm{mm}] = 1000 \times (0.20 / 100.0)\, z^2 = 2.00\, z^2$:
   - At $z = 0.50\ \mathrm{m}$ ($d = 200.0\ \mathrm{px}$): $\delta z = 2.00 \times 0.50^2 = 0.50\ \mathrm{mm}$.
   - At $z = 1.00\ \mathrm{m}$ ($d = 100.0\ \mathrm{px}$): $\delta z = 2.00 \times 1.00^2 = 2.00\ \mathrm{mm}$ ($4\times$ larger than at $0.50\ \mathrm{m}$).
   - At $z = 1.50\ \mathrm{m}$ ($d = 66.67\ \mathrm{px}$): $\delta z = 2.00 \times 1.50^2 = 4.50\ \mathrm{mm}$ ($9\times$ larger than at $0.50\ \mathrm{m}$).
   - At $z = 2.00\ \mathrm{m}$ ($d = 50.0\ \mathrm{px}$): $\delta z = 2.00 \times 2.00^2 = 8.00\ \mathrm{mm}$ ($16\times$ larger than at $0.50\ \mathrm{m}$!).

   Check the intermediate $0.80\ \mathrm{m}$ vial target as well: $\delta z(0.80) = 2.00 \times 0.64 = 1.28\ \mathrm{mm}$, whereas doubling standoff to $1.60\ \mathrm{m}$ explodes uncertainty $4\times$ to $5.12\ \mathrm{mm}$—exceeding typical pipette-tip vertical clearance tolerances.

3. **Required baseline upgrade to hold $\delta z \le 1.00\ \mathrm{mm}$ at $z = 1.00\ \mathrm{m}$:**
   If the gantry cannot be lowered below $z = 1.00\ \mathrm{m}$ ($1000\ \mathrm{mm}$) while keeping $f = 1000.0\ \mathrm{px}$ and $\delta d = 0.20\ \mathrm{px}$, solving for required baseline yields
   $$
   B_{\min} = \frac{z^2\, \delta d}{f\, \delta z_{\max}} = \frac{1.00^2 \times 0.20}{1000.0 \times 0.00100} = 0.200\ \mathrm{m} = 200.0\ \mathrm{mm}.
   $$
   Doubling baseline from $100\ \mathrm{mm}$ to $200\ \mathrm{mm}$ cuts $\delta z$ at $1.00\ \mathrm{m}$ exactly in half (from $2.00\ \mathrm{mm}$ to $1.00\ \mathrm{mm}$), while raising $z_{\min}$ from $0.40\ \mathrm{m}$ to $0.80\ \mathrm{m}$ unless $d_{\max}$ is simultaneously expanded.

## Regimes and model breakdown

Passive stereo triangulation relies fundamentally on **unique visual texture** along horizontal scanlines. Transparent borosilicate flasks, glossy polypropylene microplate lids, uniform anodized aluminum decks, and repetitive arrays of identical sample wells violate that assumption: textureless regions produce flat matching-cost curves with wild disparity noise ($\delta d \gg 1\ \mathrm{px}$), transparent refractive surfaces bend rays out of the epipolar plane, and periodic well arrays cause **aliasing jumps** where left well $k$ matches right well $k + 1$! Active structured-light projection (speckle IR dot patterns) partially relieves textureless surfaces, yet still struggles with specular mirrors and transparent liquids. Additionally, any mechanical twist or thermal bend of the stereo camera mount injects vertical epipolar mismatch and systematic vergence error $\Delta d_0$ that mimics a false depth bias across the entire workspace. All stereo specifications here are synthetic teaching models and provide no physical robot safety certification or operational deployment approval.
