# Thin-Film Deposition (CVD/PVD/ALD) Step Coverage & Silicon MEMS Cantilevers and Pressure Transducers

## Learning aims

Building multi-layer CMOS interconnects, high-$\kappa$ gate stacks, optical antireflection coatings, and suspended three-dimensional silicon **microelectromechanical systems (MEMS)** requires adding precisely controlled thin films onto patterned wafers and then selectively releasing freestanding elastic microstructures. Choosing between **physical vapor deposition (PVD)**, **chemical vapor deposition (CVD)**, and **atomic layer deposition (ALD)** hinges on a clean physical trade-off between deposition rate, temperature budget, and **step coverage** inside deep trenches. Once structural single-crystal silicon or polysilicon beams and diaphragms are released, classical continuum elasticity predicts their stiffness, resonant frequencies, and electromechanical pressure sensitivities across orders of magnitude in geometry. This lesson compares PVD, LPCVD/PECVD, and ALD step coverage and cycle-controlled thickness, derives rectangular silicon MEMS cantilever stiffness $k$, static deflection $\delta$, and fundamental flexural resonance $f_0$, introduces piezoresistive Wheatstone-bridge pressure transduction, and explains capillary **release stiction** and supercritical drying.

## Thin-film deposition regimes: PVD, CVD, and ALD

Every thin-film deposition method brings vapor-phase atoms or molecular precursors to the wafer surface, yet their conformality over non-planar trenches differs dramatically because of precursor **sticking probability** $s_c$ and transport geometry:

- **Physical vapor deposition (PVD — thermal/e-beam evaporation and magnetron sputtering):** Metal atoms travel ballistically in high vacuum along straight lines of sight from target/crucible to wafer with sticking probability $s_c \approx 1$. Consequently, top trench corners intercept a wider solid angle of incoming flux than deep vertical sidewalls or trench floors, causing **geometric shadowing**, thin sidewalls, and overhanging "breadloafing" that can pinch off voids inside narrow vias. Crucially, poor PVD step coverage is occasionally exploited *deliberately* in **metal lift-off** patterning, where discontinuous resist-sidewall coverage allows solvent to undercut and lift unwanted metal cleanly away!
- **Chemical vapor deposition (CVD — APCVD, LPCVD, PECVD):** Reactive precursor gases flow over a heated wafer (e.g., $\mathrm{SiH_4} \to \mathrm{Si} + 2\,\mathrm{H_2}$ for polysilicon, or silane + ammonia for $\mathrm{Si_3N_4}$). In **low-pressure CVD (LPCVD)** operated in the **surface-reaction-limited regime**, precursor molecules have low sticking probability ($s_c \ll 1$) and long mean free paths, bouncing tens or hundreds of times inside deep trenches before reacting—delivering high **step coverage** ($\mathrm{SC} = 100 \times t_{\mathrm{sidewall}} / t_{\mathrm{top}} \approx 80\text{–}100\%$). When underlying aluminum or CMOS layers cannot tolerate $600\text{–}800\ ^\circ\mathrm{C}$ LPCVD furnaces, **plasma-enhanced CVD (PECVD)** uses RF plasma energy to crack precursors at $200\text{–}400\ ^\circ\mathrm{C}$ with somewhat lower conformality.
- **Atomic layer deposition (ALD):** ALD splits a binary CVD reaction into two sequential, **self-limiting** half-reactions separated by inert purge pulses (for example, trimethylaluminum $\mathrm{Al(CH_3)_3}$ pulse $\to$ purge $\to$ $\mathrm{H_2O}$ pulse $\to$ purge for $\mathrm{Al_2O_3}$). Because each half-cycle terminates automatically once every surface hydroxyl site is saturated, film thickness depends purely on **cycle count** $N$ times the sub-monolayer **growth per cycle** ($\mathrm{GPC}$, typically $0.08\text{–}0.12\ \mathrm{nm/cycle}$):

$$
t_{\mathrm{ALD}} = N \times \mathrm{GPC}, \qquad \mathrm{SC} = 100 \times \frac{t_s}{t_t}.
$$

ALD achieves near-$100\%$ step coverage inside $100:1$ aspect-ratio trenches and sub-angstrom thickness control for modern high-$\kappa$ $\mathrm{HfO_2}$ gate dielectrics, at the trade-off of slow throughput ($\sim 1\text{–}5\ \mathrm{nm/min}$).

## Derivation: silicon MEMS cantilever stiffness, resonance, and piezoresistive pressure sensing

Single-crystal silicon is not merely a semiconductor—it is a near-ideal elastic structural crystal with zero mechanical hysteresis, high yield strength ($\sim 7\ \mathrm{GPa}$ defect-free), low mass density ($\rho_{\mathrm{Si}} = 2329\ \mathrm{kg/m^3}$), and $\langle 110 \rangle$ flexural Young's modulus $E_{\mathrm{Si}} = 169{,}000\ \mathrm{MPa}$ ($1.69 \times 10^{11}\ \mathrm{Pa}$).

Consider a uniform rectangular silicon cantilever beam of width $w$, thickness $t$, and length $L$ clamped rigidly at $x = 0$ and free at $x = L$, with cross-sectional area $A_c = w t$ and second moment of area $I_y = w t^3 / 12$. Applying a transverse point force $F$ at the free tip creates bending moment $M(x) = F(L - x)$. Integrating the Euler-Bernoulli beam equation $E_{\mathrm{Si}} I_y\,(\mathrm{d}^2 u / \mathrm{d}x^2) = M(x)$ twice with clamped boundary conditions $u(0) = 0$ and $u'(0) = 0$ gives tip deflection $\delta = u(L)$ and linear **bending spring constant** $k$:

$$
\delta = \frac{F L^3}{3 E_{\mathrm{Si}} I_y} = \frac{4 F L^3}{E_{\mathrm{Si}} w t^3} \implies k = \frac{F}{\delta} = \frac{E_{\mathrm{Si}}\,w\,t^3}{4\,L^3}.
$$

Look closely at the **cubic geometric sensitivity** $(t / L)^3$: doubling cantilever thickness $t$ multiplies stiffness $8\times$, while doubling length $L$ softens stiffness $8\times$! In real cleanroom fabrication, even a $\pm 5\%$ film-thickness variation shifts $k$ by $\pm 15\%$ ($3\times$ uncertainty amplification).

For free transverse flexural vibrations of a distributed uniform Euler-Bernoulli beam, separation of variables on $E_{\mathrm{Si}} I_y\,(\partial^4 u / \partial x^4) + \rho_{\mathrm{Si}} A_c\,(\partial^2 u / \partial \tau^2) = 0$ yields the clamped-free characteristic equation $\cos(\beta L)\cosh(\beta L) = -1$, whose fundamental mode eigenvalue is $\beta_1 L = 1.875104$. Solving for fundamental **natural resonant frequency** $f_0$ gives:

$$
f_0 = \frac{(\beta_1 L)^2}{2\pi}\,\frac{1}{L^2}\sqrt{\frac{E_{\mathrm{Si}} I_y}{\rho_{\mathrm{Si}} A_c}} = \frac{1.8751^2}{2\pi}\,\frac{t}{L^2}\sqrt{\frac{E_{\mathrm{Si}}}{12\,\rho_{\mathrm{Si}}}} \approx 0.16154\,\frac{t}{L^2}\sqrt{\frac{E_{\mathrm{Si}}}{\rho_{\mathrm{Si}}}}.
$$

Notice two illuminating structural facts: (1) width $w$ cancels identically out of $f_0$ (wider beams add stiffness and mass in exact proportion), so designers can tune $k$ independently via $w$ once $t / L^2$ sets $f_0$ safely above ambient benchtop vibrations; and (2) $f_0$ scales as $t / L^2$ whereas $k$ scales as $w t^3 / L^3$, allowing independent optimization of compliance and acoustic bandwidth.

To convert mechanical strain in a silicon diaphragm or cantilever into an electrical signal for microfluidic pressure sensing, doped silicon exploits a strong **piezoresistive effect**: mechanical stress $\sigma$ shifts silicon's conduction/valence band valleys, altering fractional resistance by $\Delta R / R = \pi_\ell \sigma_\ell + \pi_t \sigma_t$ (with gauge factor $G = (\Delta R / R) / \varepsilon \approx 50\text{–}120$, vastly exceeding metallic foil gauges near $G \approx 2$). Because doped silicon resistance also drifts strongly with temperature, MEMS pressure dies place four matched piezoresistors at the high-stress clamped edges of an etched square diaphragm—two oriented to experience tensile $+\Delta R$ and two compressive $-\Delta R$—wired in a **full Wheatstone bridge** excited by $V_{\mathrm{ex}}$:

$$
V_{\mathrm{out}} = V_{\mathrm{ex}}\,\frac{\Delta R}{R}.
$$

Common-mode temperature shifts raise all four resistors equally and cancel to first order, leaving a clean linear differential pressure voltage!

Finally, releasing surface-micromachined beams by wet-etching an underlying sacrificial oxide (e.g., in $\mathrm{HF}$) creates an infamous failure mode during wet rinse drying: **release stiction**. As liquid rinse water evaporates from the sub-micron gap $d$ beneath a compliant beam, capillary meniscus pressure $\Delta P_{\mathrm{cap}} = 2 \gamma \cos\theta / d$ (hundreds of kilopascals for $d < 1\ \mu\mathrm{m}$!) snaps the cantilever onto the substrate where van der Waals and hydrogen bonds pin it permanently. Process engineers avoid liquid–vapor menisci altogether by using **supercritical $\mathrm{CO_2}$ drying** (routing around the fluid critical point with zero surface tension) or **vapor-phase HF release** combined with hydrophobic anti-stiction self-assembled monolayers.

## Fully worked example

Evaluate five thin-film and silicon MEMS cantilever design quantities ($E_{\mathrm{Si}} = 169{,}000\ \mathrm{MPa} = 1.69 \times 10^{11}\ \mathrm{Pa}$, $\rho_{\mathrm{Si}} = 2329\ \mathrm{kg/m^3}$):

1. **ALD dielectric thickness:** Growing $N = 250$ self-limiting cycles of synthetic $\mathrm{Al_2O_3}$ at $\mathrm{GPC} = 0.110\ \mathrm{nm/cycle}$ produces:
   $$
   t_{\mathrm{ALD}} = 250 \times 0.110\ \mathrm{nm} = 27.50\ \mathrm{nm}.
   $$

2. **CVD trench step coverage:** Cross-sectional inspection measures minimum trench sidewall thickness $t_s = 144\ \mathrm{nm}$ and planar top thickness $t_t = 180\ \mathrm{nm}$, giving:
   $$
   \mathrm{SC} = 100 \times \frac{144}{180} = 80.0\%.
   $$

3. **Silicon MEMS cantilever stiffness:** A rectangular cantilever has $w = 40.0\ \mu\mathrm{m} = 4.00 \times 10^{-5}\ \mathrm{m}$, $t = 4.00\ \mu\mathrm{m}$, and $L = 200.0\ \mu\mathrm{m}$ ($t / L = 0.0200$, $(t/L)^3 = 8.00 \times 10^{-6}$):
   $$
   k = \frac{(1.69 \times 10^{11}\ \mathrm{Pa})(4.00 \times 10^{-5}\ \mathrm{m})(8.00 \times 10^{-6})}{4} = 13.52\ \mathrm{N/m}.
   $$
   Scaling to $w = 50.0\ \mu\mathrm{m}$, $t = 3.00\ \mu\mathrm{m}$, $L = 150.0\ \mu\mathrm{m}$ keeps $t / L = 0.0200$ identical while scaling width $1.25\times$, yielding $k = 16.90\ \mathrm{N/m}$.

4. **Fundamental flexural resonant frequency:** With $t / L^2 = (4.00 \times 10^{-6}) / (2.00 \times 10^{-4})^2 = 100.0\ \mathrm{m}^{-1}$, prefactor $1.8751^2 / (2\pi) = 0.55959$, and acoustic speed factor $\sqrt{(1.69 \times 10^{11}) / (12 \times 2329)} = 2459.0\ \mathrm{m/s}$:
   $$
   f_0 = (0.55959)(100.0)(2459.0) = 137{,}610\ \mathrm{Hz} = 137.61\ \mathrm{kHz},
   $$
   sitting nearly a decade above typical laboratory acoustic interference ($< 15\ \mathrm{kHz}$).

5. **Static tip deflection:** Applying a micro-force $F = 1.352 \times 10^{-5}\ \mathrm{N}$ ($13.52$ micro-Newtons) at the free tip deflects the cantilever by:
   $$
   \delta = \frac{F}{k} = \frac{1.352 \times 10^{-5}\ \mathrm{N}}{13.52\ \mathrm{N/m}} = 1.000 \times 10^{-6}\ \mathrm{m} = 1.000\ \mu\mathrm{m}.
   $$

## Regimes and model breakdown

Four coupled multiphysics effects restrict simple linear beam and ideal deposition equations:

- **Residual thin-film stress and curling:** Deposited PECVD/PVD films carry intrinsic and thermal-expansion mismatch stresses ($\pm 50\text{–}500\ \mathrm{MPa}$); stress gradients across a cantilever's thickness curl released beams upward or downward, shifting stiffness and resonant frequency.
- **Squeeze-film air damping and fluid loading:** Operating a microcantilever in atmospheric air or aqueous microfluidic channels introduces viscous drag and added fluid mass that sharply lower quality factor $Q$ and depress wet resonant frequency below vacuum $f_0$.
- **Electrostatic pull-in instability:** In capacitively actuated MEMS, applying DC bias across a parallel gap $d_0$ becomes unstable once deflection exceeds $d_0 / 3$, snapping the beam violently into contact unless mechanical stoppers or closed-loop charge control intervene.
- **Crystal anisotropy of silicon:** Silicon's elastic modulus varies with orientation ($\sim 130\ \mathrm{GPa}$ along $\langle 100 \rangle$, $169\ \mathrm{GPa}$ along $\langle 110 \rangle$, $187\ \mathrm{GPa}$ along $\langle 111 \rangle$), so MEMS masks must align cleanly to the wafer flat.

All deposition recipes, film stresses, and MEMS dimensions in this reading are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring zero cleanroom HF/vapor-release/pyrophoric-silane safety authorization, supercritical pressure-vessel certification, foundry tape-out sign-off, or academic credit.
