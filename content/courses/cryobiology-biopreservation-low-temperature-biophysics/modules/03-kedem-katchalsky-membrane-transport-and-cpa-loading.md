# Kedem–Katchalsky Coupled Membrane Transport ($L_p$, $P_s$, $\sigma$) & Stepwise CPA Loading/Unloading

## Learning aims

Boyle–van 't Hoff equilibrium tells us where a cell's volume settles when exposed to strictly *non-permeating* solutes, yet cryoprotective agents such as dimethyl sulfoxide (DMSO), ethylene glycol (EG), glycerol, and propylene glycol are chosen precisely because they *do* permeate plasma membranes to protect the intracellular space! Because water traverses lipid bilayers and aquaporin channels much faster than larger polar CPA molecules, exposing a cell to a permeating CPA generates a classic **shrink-and-swell transient**: water rushes *out* first (shrinking the cell rapidly toward a sharp minimum volume $V_{\min,\mathrm{trans}}$), and only later does CPA diffuse *inward* (dragging water back in until volume rebounds toward isotonic $V_0$). Reversing the process during thawing produces the mirror-image **swell-and-shrink transient**, where rapid water influx can burst the cell unless buffered carefully.

This module derives and applies the foundational **Kedem–Katchalsky (K–K) nonequilibrium thermodynamics equations** for coupled water and permeating solute transport across semipermeable membranes: hydraulic conductivity $L_p$, solute permeability $P_s$, Staverman reflection coefficient $\sigma$, the spherical CPA equilibration time constant $\tau_s = (1 - V_b) r / (3 P_s)$, Arrhenius temperature scaling of $L_p(T)$ and $P_s(T)$, and rational design of **multi-step CPA loading** and **sucrose-buffered osmotic washout** protocols that keep volume strictly inside $[V_{\min}, V_{\max}]$.

Every permeability constant, cell geometry, and protocol calculation in this module is a `synthetic-original` computational teaching model built for an AI-assisted personal hobby and learning STEM project. It is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, carrying zero clinical preservation, human organ/gamete banking, or FDA/AATB regulatory claims.

## Coupled fluxes and the three Kedem–Katchalsky parameters

Derived from linear irreversible thermodynamics (Onsager reciprocity) for a membrane separating intracellular ($i$) and extracellular ($e$) compartments containing both non-permeating solutes ($\mathrm{np}$) and a single permeating cryoprotectant ($\mathrm{cpa}$), the **Kedem–Katchalsky model** describes membrane transport completely through three phenomenological parameters:

1. **Hydraulic conductivity $L_p$** (units $\mathrm{m/(s\cdot Pa)}$ or $\mu\mathrm{m/(min\cdot MPa)}$): quantifies volumetric water flow velocity per unit osmotic or hydrostatic pressure difference. Aquaporin-rich membranes exhibit high $L_p$, accelerating both shrinkage during loading and dehydration during slow freezing.
2. **Solute permeability $P_s$** (units $\mathrm{m/s}$ or $\mu\mathrm{m/min}$): quantifies diffusive permeating-CPA molar flux per unit transmembrane concentration difference at zero net volume flow ($J_v = 0$). Smaller, less polar CPAs (such as ethylene glycol or DMSO) generally show larger $P_s$ than bulkier glycerol.
3. **Staverman reflection coefficient $\sigma \in [0, 1]$** (dimensionless): measures membrane selectivity against the permeating solute and captures frictional solute–solvent coupling inside shared pores:
   - $\sigma = 1$: an **ideally semipermeable** membrane where water and CPA move through completely separate pathways (zero solvent drag; CPA exerts $100\%$ of its full van 't Hoff osmotic pressure).
   - $\sigma = 0$: a **non-selective open pore** where CPA passes as freely as water (CPA generates zero osmotic driving force for water flow, and solute rides along purely by bulk convection).
   - $0 < \sigma < 1$: **coupled partial selectivity**, where CPA generates fractional osmotic pressure $\sigma R T \Delta C^{\mathrm{cpa}}$ and experiences convective solvent drag $(1 - \sigma)\bar{c}_s J_v$.

## Derivation: Kedem–Katchalsky ODEs, equilibration time $\tau_s$, and Arrhenius kinetics

For a cell of fixed membrane surface area $A$, total volume $V(t) = V_{\mathrm{solid}} + V_w(t) + \bar{V}_s n_s(t)$, and intracellular permeating-CPA mole count $n_s(t)$ (neglecting hydrostatic $\Delta P \approx 0$ before lytic tension), the coupled K–K flux equations are:

$$
\frac{1}{A}\frac{dV}{dt} = J_v = -L_p\,R\,T\,\Bigl[\bigl(C_e^{\mathrm{np}} - C_i^{\mathrm{np}}\bigr) + \sigma\bigl(C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}\bigr)\Bigr],
$$

$$
\frac{1}{A}\frac{dn_s}{dt} = J_s = (1 - \sigma)\,\bar{c}_s\,J_v + P_s\,\bigl(C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}\bigr),
$$

where $\bar{c}_s = (C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}) / \ln(C_e^{\mathrm{cpa}} / C_i^{\mathrm{cpa}})$ is the logarithmic mean CPA concentration across the membrane (often approximated by the arithmetic mean $\frac{1}{2}(C_e^{\mathrm{cpa}} + C_i^{\mathrm{cpa}})$ for modest gradients), and $C_i^{\mathrm{np}} = n_i^{\mathrm{np}} / V_w$, $C_i^{\mathrm{cpa}} = n_s / V_w$. Note the sign convention carefully: when $C_e > C_i$, the bracket is positive, so $J_v < 0$ (water flows **out** of the cell, shrinking $V$) while $P_s(C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}) > 0$ (CPA diffuses **into** the cell, raising $n_s$).

To extract the **characteristic CPA equilibration timescale $\tau_s$**, consider a spherical cell of radius $r$ (surface area $A = 4\pi r^2$, total isotonic volume $V_0 = \frac{4}{3}\pi r^3$, osmotically active water volume $V_w \approx (1 - V_b)V_0$) undergoing pure diffusive permeation ($\sigma \approx 1$, $V_w$ near equilibrium):

$$
\frac{dC_i^{\mathrm{cpa}}}{dt} \approx \frac{1}{V_w}\frac{dn_s}{dt} = \frac{A\,P_s}{V_w}\bigl(C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}\bigr) = \frac{1}{\tau_s}\bigl(C_e^{\mathrm{cpa}} - C_i^{\mathrm{cpa}}\bigr).
$$

Substituting the spherical volume-to-area ratio $V_0 / A = r / 3$ yields the exact **spherical CPA equilibration time constant** and first-order loading trajectory:

$$
\tau_s = \frac{V_w}{A\,P_s} = \frac{(1 - V_b)\,r}{3\,P_s}, \qquad C_i^{\mathrm{cpa}}(t) = C_e^{\mathrm{cpa}}\left[1 - \exp\!\left(-\frac{t}{\tau_s}\right)\right].
$$

Look closely at the geometric scaling $\tau_s \propto r / P_s$! A $50\ \mu\mathrm{m}$ radius synthetic oocyte model equilibrates **$10\times$ more slowly** than a $5\ \mu\mathrm{m}$ radius lymphocyte model at identical $P_s$, forcing radically longer CPA exposure windows and tighter coupling to chemical toxicity (Module 7).

Membrane permeation is a thermally activated process involving transient lipid free-volume cavities and hydrogen-bond breaking at the water–bilayer interface. Both $L_p$ and $P_s$ therefore plummet exponentially on cooling according to the **Arrhenius permeability law**:

$$
L_p(T) = L_{p,\mathrm{ref}}\,\exp\!\left[-\frac{E_{a,L_p}}{R}\left(\frac{1}{T} - \frac{1}{T_{\mathrm{ref}}}\right)\right], \qquad P_s(T) = P_{s,\mathrm{ref}}\,\exp\!\left[-\frac{E_{a,P_s}}{R}\left(\frac{1}{T} - \frac{1}{T_{\mathrm{ref}}}\right)\right].
$$

Typical activation energies sit near $E_{a,L_p} \approx 35\text{–}60\ \mathrm{kJ/mol}$ (lower when aquaporin channels dominate, higher for pure lipid diffusion) and $E_{a,P_s} \approx 50\text{–}85\ \mathrm{kJ/mol}$. Because $E_{a,P_s}$ often exceeds $E_{a,L_p}$, cooling reduces $P_s$ even faster than $L_p$, widening the ratio $L_p / P_s$ and deepening the shrink-swell volume excursion if CPA is added too abruptly at $0^\circ\mathrm{C}$.

Finally, how do we prevent osmotic lysis during **CPA unloading** after thawing? Rather than plunging a $1.50\ \mathrm{M}$ CPA-loaded cell directly into $0.300\ \mathrm{M}$ saline, protocols step cells into a **non-permeating osmotic buffer** (typically $0.50\text{–}1.00\ \mathrm{M}$ sucrose plus $0.300\ \mathrm{M}$ saline). The external sucrose counterbalances intracellular CPA osmolality immediately so water does *not* surge inward, holding $V(t) < V_{\max}$ while intracellular CPA diffuses peacefully down its concentration gradient to zero; a final transfer to isotonic saline then lets cells re-expand safely to $V_0$.

## Fully worked example

Evaluate five Kedem–Katchalsky membrane transport quantities on a synthetic spherical cell model ($r = 12.0\ \mu\mathrm{m}$, $V_b = 0.250$, $L_p = 0.400\ \mu\mathrm{m/(min\cdot MPa)}$, $P_s = 1.50\ \mu\mathrm{m/min}$, $\sigma = 0.800$, $T = 293.15\ \mathrm{K}$):

1. **Initial water efflux velocity $|J_v|$ upon stepping into $1.50\ \mathrm{M}$ vs. $3.00\ \mathrm{M}$ permeating CPA (isotonic non-permeating salts balanced, $\Delta C^{\mathrm{np}} = 0$, $C_i^{\mathrm{cpa}}(0) = 0$):**
   First convert external CPA osmolarity to ideal osmotic pressure:
   $$
   \Pi_{\mathrm{cpa}}(1.50\ \mathrm{M}) = \frac{(1.50)(8.31446)(293.15)}{1000} = 3.6561\ \mathrm{MPa}.
   $$
   Multiplying by $L_p$ and Staverman reflection coefficient $\sigma = 0.800$ gives initial water efflux magnitude:
   $$
   |J_v(0)| = L_p\,\sigma\,\Pi_{\mathrm{cpa}} = (0.400)(0.800)(3.6561) = 1.170\ \mu\mathrm{m/min}.
   $$
   Doubling external CPA to $3.00\ \mathrm{M}$ doubles initial water efflux velocity linearly to $|J_v(0)| = 2.340\ \mu\mathrm{m/min}$.

2. **Spherical CPA equilibration time constant $\tau_s$:**
   $$
   \tau_s = \frac{(1 - 0.250)(12.0\ \mu\mathrm{m})}{3(1.50\ \mu\mathrm{m/min})} = \frac{9.00}{4.50} = 2.00\ \mathrm{min}.
   $$
   Reaching $95\%$ intracellular CPA equilibration ($1 - e^{-t/\tau_s} = 0.95$) requires $t = 3.00\,\tau_s = 6.00\ \mathrm{min}$.

3. **Arrhenius cooling drop in $L_p$ from $T_{\mathrm{ref}} = 295.15\ \mathrm{K}$ ($L_{p,\mathrm{ref}} = 0.500\ \mu\mathrm{m/(min\cdot MPa)}$) to $T = 273.15\ \mathrm{K}$ with $E_a = 50.0\ \mathrm{kJ/mol}$:**
   $$
   \frac{E_a}{R}\left(\frac{1}{273.15} - \frac{1}{295.15}\right) = (6013.62)\bigl(2.7289 \times 10^{-4}\bigr) = 1.6411,
   $$
   $$
   L_p(273.15\ \mathrm{K}) = 0.500\,\exp(-1.6411) = 0.09689\ \mu\mathrm{m/(min\cdot MPa)} \quad (5.16\times\ \text{slower}).
   $$

4. **Initial diffusive CPA molar influx $J_s$ in the pure-diffusive ($\sigma = 1$) limit ($P_s = 2.00 \times 10^{-7}\ \mathrm{m/s}$, $\Delta C = 1.50\ \mathrm{M} = 1500\ \mathrm{mol/m^3}$):**
   $$
   J_s = P_s\,\Delta C = \bigl(2.00 \times 10^{-7}\ \mathrm{m/s}\bigr)(1500\ \mathrm{mol/m^3}) = 3.00 \times 10^{-4}\ \mathrm{mol/(m^2\cdot s)} = 0.300\ \mathrm{mmol/(m^2\cdot s)}.
   $$

5. **Intracellular CPA uptake after $t = 3.00\ \mathrm{min}$ when $\tau_s = 1.50\ \mathrm{min}$ and $C_e = 1.50\ \mathrm{M}$:**
   $$
   C_i^{\mathrm{cpa}}(3.00\ \mathrm{min}) = (1.50\ \mathrm{M})\bigl(1 - e^{-3.00/1.50}\bigr) = 1.50(1 - 0.13534) = 1.297\ \mathrm{M} \quad (86.5\%\ \text{loaded}).
   $$

## Regimes and model breakdown

Standard two-parameter/three-parameter Kedem–Katchalsky models simplify transport across three boundary regimes that computational modelers must track explicitly:

- **Concentrated vitrification mixtures (non-constant $L_p$, $P_s$, and solution viscosity):** In $5\text{–}8\ \mathrm{M}$ vitrification cocktails, external viscosity rises sharply and CPA partitions directly into the lipid bilayer, altering membrane fluidity and making $L_p$, $P_s$, and $\sigma$ concentration-dependent functions rather than fixed constants.
- **Subzero lipid phase transitions:** When membranes cool past their phospholipid liquid-crystalline-to-gel phase transition ($T_{\mathrm{lipid}} \approx 0\text{–}15^\circ\mathrm{C}$ depending on cholesterol content), Arrhenius plots of $\ln L_p$ versus $1/T$ develop sharp slope breaks and transient solute leaks.
- **Multicellular / tissue diffusion barriers:** Isolated cell suspensions see spatially uniform $C_e(t)$, whereas thick tissues or hydrogel constructs introduce extracellular Fickian diffusion resistance ($t_{\mathrm{diff}} \propto L^2 / D_{\mathrm{eff}}$), requiring coupled PDE reaction-diffusion models rather than single-cell ODEs.

All transport coefficients, cell radii, and equilibration profiles in this lesson are `synthetic-original` computational models belonging to an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical preservation, human organ/tissue-banking, or FDA/AATB certification claims.
