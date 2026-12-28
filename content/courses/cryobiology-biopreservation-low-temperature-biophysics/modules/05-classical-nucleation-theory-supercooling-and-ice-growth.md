# Classical Nucleation Theory (CNT): Homogeneous & Heterogeneous Ice Nucleation, Supercooling & Crystal Growth

## Learning aims

Thermodynamics (Module 1) guarantees that hexagonal ice becomes more stable than liquid water the instant temperature dips below $273.15\ \mathrm{K}$, yet pure distilled microdroplets routinely remain completely liquid down to $-38^\circ\mathrm{C}$ ($235\ \mathrm{K}$), and unseeded cryovials routinely supercool to $-10$ or $-15^\circ\mathrm{C}$ before freezing abruptly. Why does liquid water refuse to freeze immediately at $0^\circ\mathrm{C}$? Because creating a tiny nanoscale ice embryo demands paying an energetic **interfacial surface-tension penalty** ($\propto r^2$) before the favorable bulk volume free-energy gain ($\propto r^3$) can take over! Overcoming that activation barrier is a thermally driven stochastic fluctuation governed by **Classical Nucleation Theory (CNT)**.

This module derives CNT from first principles: the free-energy profile $\Delta G(r)$ of a spherical ice embryo, the **critical nucleus radius** $r^* = 2\gamma_{sl} T_m / (\rho_i L_f \Delta T)$, the steep **homogeneous nucleation barrier** $\Delta G_{\mathrm{hom}}^* \propto \gamma_{sl}^3 / \Delta T^2$, **heterogeneous nucleation** catalytic reduction via the spherical-cap wetting factor $f(\theta) = \frac{1}{4}(2 + \cos\theta)(1 - \cos\theta)^2$, stochastic droplet survival $P_{\mathrm{unfrozen}} = \exp(-J V t)$, Gibbs–Thomson curvature melting-point depression, and why deliberate extracellular ice seeding near $-5$ to $-7^\circ\mathrm{C}$ protects cells against catastrophic deep supercooling.

Every interfacial energy, nucleation rate, and microdroplet benchmark in this lesson is a `synthetic-original` computational teaching model authored for an AI-assisted personal hobby and learning STEM project. It is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, conveying zero clinical preservation protocols, zero human organ/gamete banking guidance, and zero FDA or AATB certification.

## Surface penalty versus volume gain: why supercooling exists

Imagine a spontaneous microscopic fluctuation inside supercooled water at temperature $T = T_m - \Delta T$ assembling a spherical ice-like cluster of radius $r$. Forming that cluster alters total Gibbs free energy by two competing terms:

1. **Unfavorable solid–liquid interfacial energy ($+4\pi r^2 \gamma_{sl}$):** Water molecules on the embryo surface satisfy fewer optimal tetrahedral hydrogen bonds than bulk ice molecules, costing interfacial free energy $\gamma_{sl} \approx 0.025\text{–}0.032\ \mathrm{J/m^2}$ per unit area.
2. **Favorable bulk phase-transition driving force ($-\frac{4}{3}\pi r^3 \Delta g_v$):** Molecules inside the embryo interior gain bulk volumetric free energy $\Delta g_v = \rho_i L_f \Delta T / T_m$ (converting molar $\Delta\mu$ from Module 1 into $\mathrm{J/m^3}$ of ice).

At tiny radii, the positive $r^2$ surface term dwarfs the negative $r^3$ volume term, so tiny subcritical clusters ($r < r^*$) spontaneously melt back into liquid. Only an embryo lucky enough to reach **critical radius $r^*$** sits at the peak of the activation hill; adding even a few more water molecules tips it into irreversible macroscopic crystal growth!

## Derivation: critical radius $r^*$, barrier $\Delta G^*$, heterogeneous $f(\theta)$, and droplet survival

Write the spherical embryo formation free energy $\Delta G(r)$ and locate its stationary maximum $d(\Delta G)/dr = 0$:

$$
\Delta G(r) = 4\pi r^2\,\gamma_{sl} - \frac{4}{3}\pi r^3\,\Delta g_v, \qquad \Delta g_v = \frac{\rho_i\,L_f\,\Delta T}{T_m}.
$$

Differentiating with respect to $r$ and setting to zero yields the **critical nucleus radius** $r^*$:

$$
\frac{d(\Delta G)}{dr} = 8\pi r\,\gamma_{sl} - 4\pi r^2\,\Delta g_v = 0 \implies r^* = \frac{2\,\gamma_{sl}}{\Delta g_v} = \frac{2\,\gamma_{sl}\,T_m}{\rho_i\,L_f\,\Delta T}.
$$

Notice the exact inverse dependence $r^* \propto 1 / \Delta T$: at shallow supercooling ($\Delta T = 2\ \mathrm{K}$), a critical ice embryo must exceed $r^* \approx 25\ \mathrm{nm}$ (holding over $2 \times 10^6$ water molecules—virtually impossible to assemble randomly!), whereas at deep supercooling ($\Delta T = 40\ \mathrm{K}$), $r^*$ collapses to barely $\sim 1.25\ \mathrm{nm}$ (roughly $250$ water molecules—accessible to thermal fluctuations!). Note too that solving $r^*(\Delta T)$ in reverse gives the **Gibbs–Thomson curvature melting-point depression** $\Delta T_{\mathrm{GT}} = 2\gamma_{sl} T_m / (\rho_i L_f r)$: tiny nanoscale ice crystals melt at lower temperatures than flat bulk ice, driving **Ostwald ripening (recrystallization)** where large crystals grow at the expense of smaller ones during warm storage or slow thawing!

Substituting $r^*$ back into $\Delta G(r)$ yields the **homogeneous nucleation free-energy barrier** $\Delta G_{\mathrm{hom}}^*$:

$$
\Delta G_{\mathrm{hom}}^* = 4\pi (r^*)^2\gamma_{sl} - \frac{4}{3}\pi (r^*)^3 \Delta g_v = \frac{16\pi\,\gamma_{sl}^3}{3\,\Delta g_v^2} = \frac{16\pi\,\gamma_{sl}^3\,T_m^2}{3\,(\rho_i L_f)^2\,\Delta T^2}.
$$

Inspect the extraordinary sensitivity of this barrier! Because $\Delta G_{\mathrm{hom}}^* \propto \gamma_{sl}^3 / \Delta T^2$ sits inside a Boltzmann exponential in the **steady-state homogeneous nucleation rate** $J(T)$ (nucleation events per unit volume per second, $\mathrm{m^{-3}\cdot s^{-1}}$):

$$
J(T) = J_0(T)\,\exp\!\left(-\frac{\Delta G^*}{k_B\,T}\right),
$$

a mere $5\ \mathrm{K}$ drop near $-35^\circ\mathrm{C}$ sends $J(T)$ rocketing upward by **ten orders of magnitude**, creating the razor-sharp **homogeneous ice nucleation limit** ($T_h \approx -38\text{ to }-40^\circ\mathrm{C}$ for pure water).

Why, then, do macroscopic flasks and cryovials freeze around $-10$ to $-15^\circ\mathrm{C}$ instead of $-38^\circ\mathrm{C}$? Because dust specks, rough polymer cryovial walls, and foreign nucleating particles catalyze **heterogeneous nucleation**! When an ice cap forms on a flat foreign substrate with solid-liquid-substrate contact angle $\theta \in [0^\circ, 180^\circ]$, the radius of curvature stays identical to $r^*$, yet the cap volume and free-energy barrier shrink by the exact geometric **spherical-cap wetting factor** $f(\theta)$:

$$
\Delta G_{\mathrm{het}}^* = f(\theta)\,\Delta G_{\mathrm{hom}}^*, \qquad f(\theta) = \frac{1}{4}\bigl(2 + \cos\theta\bigr)\bigl(1 - \cos\theta\bigr)^2.
$$

Check the limits: complete non-wetting ($\theta = 180^\circ$, $\cos\theta = -1$) gives $f = 1$ (no catalysis; homogeneous limit); half-sphere ($\theta = 90^\circ$, $\cos\theta = 0$) cuts the barrier in half ($f = 0.50$); strong lattice-matched wetting ($\theta = 30^\circ$) slashes the barrier by $98.7\%$ ($f = 0.0129$), letting ice nucleate at tiny supercoolings!

Finally, treating independent nucleation fluctuations across liquid volume $V$ over isothermal hold time $t$ as a homogeneous Poisson process with expected event count $\lambda = J V t$ yields the **unfrozen droplet survival probability**:

$$
P_{\mathrm{unfrozen}}(V, t) = \exp(-J\,V\,t).
$$

This volume-scaling law explains why **emulsifying water into picoliter microdroplets** ($1\ \mathrm{pL} = 10^{-15}\ \mathrm{m^3}$) suppresses freezing dramatically: shrinking volume by $10^6\times$ both slashes $J V t$ and isolates scarce heterogeneous dust nuclei into a tiny minority of droplets! Conversely, in macroscopic slow freezing of cell suspensions, allowing unseeded cryovials to supercool randomly down to $-15^\circ\mathrm{C}$ is dangerous: spontaneous freezing at $-15^\circ\mathrm{C}$ hits cells with instant severe osmotic imbalance and violent recalescence, triggering lethal intracellular ice formation. Controlled **extracellular ice seeding** (touching the vial wall with a liquid-nitrogen-chilled forceps or adding ice-nucleating inert crystals at $-5$ to $-7^\circ\mathrm{C}$) initiates gentle, reproducible extracellular freezing early so cells can dehydrate safely along the equilibrium curve!

## Fully worked example

Evaluate five classical nucleation benchmarks on synthetic water/ice parameters ($\gamma_{sl} = 0.0280\ \mathrm{J/m^2}$, $T_m = 273.15\ \mathrm{K}$, $\rho_i = 917\ \mathrm{kg/m^3}$, $L_f = 333{,}500\ \mathrm{J/kg}$, $k_B = 1.38065 \times 10^{-23}\ \mathrm{J/K}$):

1. **Critical ice embryo radius $r^*$ at $\Delta T = 20.0\ \mathrm{K}$ vs. $\Delta T = 40.0\ \mathrm{K}$:**
   First compute volumetric latent heat $\rho_i L_f = (917)(333{,}500) = 3.0582 \times 10^8\ \mathrm{J/m^3}$. At $\Delta T = 20.0\ \mathrm{K}$:
   $$
   \Delta g_v = \frac{(3.0582 \times 10^8)(20.0)}{273.15} = 2.2392 \times 10^7\ \mathrm{J/m^3},
   $$
   $$
   r^*(20.0\ \mathrm{K}) = \frac{2(0.0280)}{2.2392 \times 10^7} = 2.501 \times 10^{-9}\ \mathrm{m} = 2.501\ \mathrm{nm}.
   $$
   Doubling supercooling to $\Delta T = 40.0\ \mathrm{K}$ ($T = 233.15\ \mathrm{K}$) halves critical radius cleanly to $r^*(40.0\ \mathrm{K}) = 1.251\ \mathrm{nm}$.

2. **Dimensionless homogeneous nucleation barrier $\Delta G_{\mathrm{hom}}^* / (k_B T)$ at $T = 233.15\ \mathrm{K}$ ($\Delta T = 40.0\ \mathrm{K}$):**
   At $\Delta T = 40.0\ \mathrm{K}$, $\Delta g_v = 4.4784 \times 10^7\ \mathrm{J/m^3}$:
   $$
   \Delta G_{\mathrm{hom}}^* = \frac{16\pi (0.0280)^3}{3(4.4784 \times 10^7)^2} = \frac{1.1034 \times 10^{-3}}{6.0168 \times 10^{15}} = 1.8339 \times 10^{-19}\ \mathrm{J}.
   $$
   Dividing by thermal energy $k_B T = (1.38065 \times 10^{-23})(233.15) = 3.2190 \times 10^{-21}\ \mathrm{J}$ yields:
   $$
   \frac{\Delta G_{\mathrm{hom}}^*}{k_B T} = \frac{1.8339 \times 10^{-19}}{3.2190 \times 10^{-21}} = 56.97,
   $$
   right in the physical homogeneous-nucleation threshold band ($\sim 50\text{–}65\,k_B T$) where laboratory-timescale freezing turns on abruptly!

3. **Heterogeneous spherical-cap wetting factor at contact angle $\theta = 60.0^\circ$ ($\cos 60^\circ = 0.500$):**
   $$
   f(60.0^\circ) = \frac{1}{4}(2 + 0.500)(1 - 0.500)^2 = \frac{1}{4}(2.500)(0.250) = 0.15625 \quad (15.63\%\ \text{of }\Delta G_{\mathrm{hom}}^*).
   $$
   Cutting the activation barrier by over $84\%$ raises $\exp(-\Delta G^*/(k_B T))$ by tens of orders of magnitude!

4. **Unfrozen microdroplet survival ($V = 1.00\ \mathrm{pL} = 10^{-15}\ \mathrm{m^3}$, $t = 10.0\ \mathrm{s}$, $J = 5.00 \times 10^{12}\ \mathrm{m^{-3}\cdot s^{-1}}$):**
   Expected nucleation count is $\lambda = J V t = (5.00 \times 10^{12})(10^{-15})(10.0) = 0.0500$, giving:
   $$
   P_{\mathrm{unfrozen}} = 100\,\exp(-0.0500) = 95.12\%.
   $$

5. **Microdroplet volume-scaling audit ($V = 1.00\ \mathrm{pL}$, $t = 20.0\ \mathrm{s}$, $J = 2.00 \times 10^{12}\ \mathrm{m^{-3}\cdot s^{-1}}$):**
   With $\lambda = J V t = 0.0400$, $96.08\%$ of $1\ \mathrm{pL}$ microdroplets survive unfrozen—whereas $1\ \mathrm{nL}$ droplets ($1000\times$ larger volume, $\lambda = 40.0$) freeze completely ($P_{\mathrm{unfrozen}} < 10^{-15}\%$)!

## Regimes and model breakdown

Three important nuances refine textbook CNT in realistic aqueous cryobiology mixtures:

- **Capillarity approximation breakdown at $r^* \sim 1\ \mathrm{nm}$:** At deep supercooling, a critical nucleus contains only a few hundred molecules, where curvature-dependent Tolman corrections make effective $\gamma_{sl}(r, T)$ deviate from macroscopic planar ice–water interfacial tension.
- **Kinetic diffusion prefactor arrest near $T_g$:** CNT's prefactor $J_0(T)$ scales inversely with liquid viscosity $\eta(T)$. While thermodynamic $\Delta G^*$ shrinks continuously on cooling, rising viscosity in concentrated CPA solutions chokes off molecular attachment below $-60^\circ\mathrm{C}$, bending total nucleation rate $J(T)$ back down to zero—the exact mechanism creating the TTT C-curve nose of vitrification (Module 8)!
- **Cubic ice ($\mathrm{I}_c$) and stacking-disordered ice ($\mathrm{I}_{sd}$):** Rapid deep supercooling and devitrification frequently nucleate metastable stacking-disordered cubic/hexagonal ice first rather than pure equilibrium hexagonal ice $\mathrm{I}_h$.

All nucleation constants, contact angles, and droplet survival curves in this lesson are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical preservation, human organ transplant, or FDA/AATB certification claims.
