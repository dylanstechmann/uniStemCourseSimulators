# Additive Manufacturing Physics: FDM/SLA/SLS Thermal Warping, Anisotropy & Layer-Bond Limits

## Learning aims

Additive manufacturing decouples geometric complexity from hard tooling cost, allowing research laboratories to print monolithic optical shrouds, conformal cooling manifolds, and custom assembly fixtures overnight. Yet printed parts are not isotropic miniature versions of cast or machined solids. Every layer-by-layer build couples directional thermal gradients, incomplete polymer chain diffusion or melt-pool fusion, photopolymer optical attenuation, and discrete geometric staircasing—producing parts whose out-of-plane $Z$-axis tensile strength can drop $35\%\text{ to }60\%$ below in-plane $XY$ strength and whose corners lift off the build plate unless residual stress is controlled. This lesson establishes first-principles quantitative models for fused deposition modeling (FDM/FFF), vat photopolymerization (SLA/DLP), and laser powder-bed fusion (SLS/LPBF): volumetric extrusion rate, inclined staircase cusp error, Euler-Bernoulli thermal warping curl, Jacobs Beer-Lambert cure depth, volumetric laser energy density, and interlayer mechanical anisotropy.

## Layer kinematics, extrusion throughput, and staircase cusp error

In **fused deposition modeling (FDM)**, a heated nozzle extrudes molten thermoplastic along horizontal raster roads of bead width $w_{\mathrm{bead}}$ and discrete layer thickness $h_L$ at print-head travel speed $v_p$. Neglecting small elliptical bead corner voids, the volumetric material deposition rate is

$$
Q_{\mathrm{ext}} = w_{\mathrm{bead}}\, h_L\, v_p.
$$

Typical open-hardware desktop hotends melt polymer reliably up to a heat-transfer ceiling of $Q_{\mathrm{max}} \approx 8\text{ to }15\ \mathrm{mm^3/s}$ (with high-flow heaters reaching $25\text{ to }40\ \mathrm{mm^3/s}$). Commanding $v_p$ so that $Q_{\mathrm{ext}} > Q_{\mathrm{max}}$ outruns conductive melting inside the nozzle throat, causing extrusion pressure spikes, skipped extruder motor steps, and porous under-extruded walls.

Layer slicing inevitably discretizes curved and sloped surfaces into discrete horizontal steps. Consider a planar wall inclined at angle $\theta$ measured upward from the horizontal build plate ($0^\circ < \theta < 90^\circ$). Each horizontal layer of height $h_L$ overhangs or recedes horizontally by $h_L \cot\theta$, leaving a triangular cusp protruding normal to the ideal sloped plane by the **staircase cusp error**:

$$
\delta_{\mathrm{stair}} = h_L \cos\theta.
$$

Notice the angular extrema: on a nearly vertical wall ($\theta \to 90^\circ$), $\delta_{\mathrm{stair}} \to 0$ (surface finish is limited instead by layer-to-layer bead bulging and $XY$ axis repeatability), whereas on a shallow ramp ($\theta \to 10^\circ$), $\cos\theta \approx 0.985$ and the staircase cusp nearly equals the full layer height $h_L$! Adaptive layer slicing lowers $h_L$ selectively on shallow domes without multiplying print time across vertical walls.

## Photopolymer cure depth and powder-bed energy density

In **stereolithography (SLA)** and digital light processing (DLP), ultraviolet light of incident surface energy dose $E_{\mathrm{max}}$ ($\mathrm{mJ/cm^2}$) penetrates liquid monomer resin and attenuates exponentially with depth $z$ according to the Beer-Lambert law, $E(z) = E_{\mathrm{max}} \exp(-z / D_p)$, where $D_p$ is the resin optical **penetration depth**. Gelation occurs wherever local exposure reaches or exceeds the resin **critical gelation exposure** $E_c$. Setting $E(C_d) = E_c$ yields the **Jacobs working curve** for cured thickness $C_d$:

$$
C_d = D_p \ln\left(\frac{E_{\mathrm{max}}}{E_c}\right).
$$

To cross-link each new layer firmly to the previously solidified layer below, SLA process recipes deliberately over-cure beyond the nominal layer step ($C_d \approx 1.3 h_L\text{ to }1.6 h_L$). Excessive over-cure ($C_d \gg 2 h_L$) bleeds UV energy through downward-facing overhanging features, clogging precision microfluidic or optical apertures ("print-through"), whereas under-cure ($C_d \le h_L$) causes delamination during peel separation from the vat film.

In **selective laser sintering (SLS)** of semicrystalline polymers and **laser powder-bed fusion (LPBF)** of engineering alloys (316L stainless, Ti-6Al-4V, AlSi10Mg), a scanning beam of power $P$ ($\mathrm{W}$) traverses at scan speed $v_s$ ($\mathrm{mm/s}$) with lateral hatch spacing $h_s$ ($\mathrm{mm}$) across powder layers of thickness $t_L$ ($\mathrm{mm}$). The primary process screening parameter is the **volumetric energy density** $E_v$:

$$
E_v = \frac{P}{v_s\, h_s\, t_L}.
$$

With $P$ in $\mathrm{W} = \mathrm{J/s}$ and $(v_s, h_s, t_L)$ in $\mathrm{mm/s}$ and $\mathrm{mm}$, $E_v$ carries units of $\mathrm{J/mm^3}$. Real powder-bed processes operate inside a narrow density window: insufficient $E_v$ leaves unmelted powder particles and jagged **lack-of-fusion pores** perpendicular to the build direction, whereas excessive $E_v$ vaporizes metal into an unstable **keyhole depression** that traps spherical gas pores and amplifies thermal residual stress.

## Derivation: thermal-gradient warping curl and interlayer anisotropy

### 1. Euler-Bernoulli thermal warping deflection

When a newly deposited thermoplastic road or melted metal track cools from its solidification or glass-transition locking temperature $T_{\mathrm{lock}}$ down to the surrounding build-chamber temperature $T_{\mathrm{ch}}$ ($\Delta T = T_{\mathrm{lock}} - T_{\mathrm{ch}}$), it tries to contract linearly by free thermal strain $\varepsilon_{\mathrm{th}} = \alpha \Delta T$, where $\alpha$ is the linear coefficient of thermal expansion. Because underlying cooled layers constrain this contraction, upper layers develop tensile residual stress while lower layers go into compression—imposing a net bending curvature $\kappa$ across the part thickness $H$.

Modeling a long unconstrained rectangular bar of length $L$ and height $H$ subjected to an effective top-to-bottom linear thermal-contraction difference $\Delta \varepsilon = \alpha \Delta T$ across depth $H$, pure bending geometry relates longitudinal strain difference to beam curvature:

$$
\kappa = \frac{1}{R_{\mathrm{curv}}} = \frac{\alpha\, \Delta T}{H}.
$$

Integrating $\frac{d^2 w}{dx^2} = \kappa$ across a symmetric span $x \in [-L/2, +L/2]$ with zero slope at midspan ($w(0) = w'(0) = 0$) gives $w(x) = \frac{1}{2} \kappa x^2$. The total end-to-center **warping lift deflection** $\delta_{\mathrm{warp}} = w(L/2)$ is therefore

$$
\delta_{\mathrm{warp}} = \frac{\kappa L^2}{8} = \frac{\alpha\, \Delta T\, L^2}{8 H}.
$$

Inspect every term in that formula because each one represents an actionable additive-manufacturing lever:
- **Quadratic length sensitivity ($L^2$):** Doubling the uninterrupted flat footprint of an optical rail quadruples corner lifting stress! Splitting long bases with stress-relief slots or modular dovetails slashes curl dramatically.
- **Thermal delta ($\Delta T = T_{\mathrm{lock}} - T_{\mathrm{ch}}$):** Heating an enclosed FDM chamber from $25^\circ\mathrm{C}$ to $70^\circ\mathrm{C}$ for ABS ($T_g \approx 105^\circ\mathrm{C}$) cuts $\Delta T$ from $80\ \mathrm{K}$ to $35\ \mathrm{K}$—a $56\%$ reduction in warping deflection!
- **Polymer crystallinity and CTE ($\alpha$):** Semicrystalline polymers (nylon, polypropylene, PEEK) experience additional volumetric crystallization shrinkage on top of $\alpha \Delta T$, making them far more warp-prone than amorphous PLA or PETG.

### 2. Interlayer weld anisotropy

In FDM thermoplastics, strength parallel to extruded beads ($XY$ plane) approaches bulk polymer tensile strength $\sigma_{XY}$, whereas tensile strength perpendicular to layer planes ($Z$ axis) relies on thermally activated reptation (interdiffusion) of polymer chains across the hot bead interface during the brief seconds before temperature falls below $T_g$. Modeling the bond neck area fraction and reptation healing factor by a single empirical **interlayer efficiency factor** $\eta_Z \in (0, 1]$ gives

$$
\sigma_Z = \eta_Z\, \sigma_{XY}.
$$

For typical open-frame FDM prints, $\eta_Z \approx 0.45\text{ to }0.65$: a cantilever bracket printed upright so bending tension pulls across layers carries roughly half the failure load of the identical bracket laid flat! Designing open-hardware mounts so principal tensile loads travel within the $XY$ plane—or orienting screw bosses to put layers in compression via heat-set inserts and through-bolts—prevents premature brittle delamination.

## Fully worked example

An engineering team evaluates three additive processes for a synthetic open-hardware sensor housing and flexure prototype:

1. **FDM extrusion flow, staircase error, and ABS thermal warping:**
   - Nozzle bead width $w_{\mathrm{bead}} = 0.45\ \mathrm{mm}$, layer height $h_L = 0.20\ \mathrm{mm}$, travel speed $v_p = 60.0\ \mathrm{mm/s}$:
     $$
     Q_{\mathrm{ext}} = 0.45 \times 0.20 \times 60.0 = 5.40\ \mathrm{mm^3/s} < 12\ \mathrm{mm^3/s}\ \text{(within hotend melt limit)}.
     $$
   - On an inclined baffle sloped at $\theta = 30.0^\circ$ from horizontal, staircase cusp height is $\delta_{\mathrm{stair}} = 0.20 \cos 30^\circ = 0.173\ \mathrm{mm} = 173\ \mu\mathrm{m}$.
   - For an unconstrained ABS bar ($L = 120.0\ \mathrm{mm}$, $H = 8.0\ \mathrm{mm}$, $\alpha = 85.0 \times 10^{-6}\ \mathrm{K}^{-1}$) cooled across $\Delta T = 70.0\ \mathrm{K}$ in an unheated open frame:
     $$
     \delta_{\mathrm{warp}} = \frac{(85.0 \times 10^{-6})(70.0)(120.0)^2}{8(8.0)} = \frac{85.68}{64.0} = 1.339\ \mathrm{mm}.
     $$
     Enclosing the build chamber so $\Delta T$ drops to $25.0\ \mathrm{K}$ cuts predicted curl proportionally to $\delta_{\mathrm{warp}} = 0.478\ \mathrm{mm}$.
   - With in-plane tensile strength $\sigma_{XY} = 48.0\ \mathrm{MPa}$ and interlayer efficiency $\eta_Z = 0.55$, the $Z$-axis tensile limit is $\sigma_Z = 0.55 \times 48.0 = 26.4\ \mathrm{MPa}$.

2. **SLA Jacobs cure depth:**
   A precision resin with $D_p = 120.0\ \mu\mathrm{m}$ and $E_c = 10.0\ \mathrm{mJ/cm^2}$ exposed to $E_{\mathrm{max}} = 35.0\ \mathrm{mJ/cm^2}$ cures to
   $$
   C_d = 120.0 \ln\left(\frac{35.0}{10.0}\right) = 120.0 \times 1.2528 = 150.3\ \mu\mathrm{m},
   $$
   providing a $1.50\times$ interlayer bond ratio for a $100\ \mu\mathrm{m}$ slice height.

3. **Metal LPBF volumetric energy density:**
   For laser power $P = 200.0\ \mathrm{W}$, scan speed $v_s = 800.0\ \mathrm{mm/s}$, hatch spacing $h_s = 0.100\ \mathrm{mm}$, and layer thickness $t_L = 0.040\ \mathrm{mm}$:
   $$
   E_v = \frac{200.0}{800.0 \times 0.100 \times 0.040} = \frac{200.0}{3.20} = 62.5\ \mathrm{J/mm^3}.
   $$

## Regimes and model breakdown

The single-beam thermal curl formula neglects build-plate adhesive restraint, viscoelastic stress relaxation near $T_g$, and local infill raster orientation; real prints can remain flat on a heated bed until peel stress at the corners exceeds bed adhesion, at which point sudden corner delamination occurs. Similarly, volumetric energy density $E_v$ alone is non-unique in metal LPBF: doubling both laser power $P$ and scan speed $v_s$ leaves $E_v$ unchanged yet alters melt-pool aspect ratio, conduction-versus-keyhole transition, and balling instability! Photopolymer post-cure UV heating induces additional volumetric shrinkage ($1\%\text{ to }3\%$) and viscoelastic creep under sustained bolt preload, so precision optical mounts generally restrict polymer SLA/FDM to non-structural covers or hybrid assemblies with metallic datum inserts. All additive models here are synthetic instructional approximations and do not provide structural sign-off, laser/resin occupational safety clearance, or production release approval.
