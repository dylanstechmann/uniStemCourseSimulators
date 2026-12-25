# Stokes Discrete Settling, Reynolds Regime Bounds & Ideal Clarifier Surface Overflow Rate

## Learning aims

Once coagulation and flocculation aggregate microscopic colloids into dense, discrete mineral or hydroxide flocs, gravity sedimentation removes the bulk of suspended mass at negligible energy cost before water reaches granular media filters or membrane skids. Designing a sedimentation basin (clarifier) requires answering two coupled fluid-mechanics questions: how fast does an individual suspended particle sink through quiescent water, and what basin geometry guarantees that particles of a chosen design size reach the sludge zone before exiting over the effluent weir? This module derives Stokes' law for creeping discrete settling ($Re_p < 1$), defines transitional-drag Reynolds boundaries where Stokes overpredicts settling speed, proves the celebrated Camp-Hazen ideal-clarifier theorem showing that discrete removal depends on the **surface overflow rate** $v_c = Q / A_{\mathrm{surf}}$ independently of basin depth, evaluates fractional removal across particle size distributions, and derives the projected-area amplification of inclined-plate (lamella) settlers.

## Force balance on a settling sphere and drag regimes

Consider a rigid spherical particle of diameter $d_p$ ($\mathrm{m}$) and density $\rho_p$ ($\mathrm{kg/m^3}$) falling vertically through stagnant water of density $\rho_w < \rho_p$ and dynamic viscosity $\mu$ ($\mathrm{Pa\cdot s}$). Three vertical forces act on the particle: downward gravity $F_g = \rho_p g (\frac{\pi}{6} d_p^3)$, upward Archimedes buoyancy $F_b = \rho_w g (\frac{\pi}{6} d_p^3)$, and upward hydrodynamic drag $F_D = \frac{1}{2} C_D \rho_w (\frac{\pi}{4} d_p^2) v_s^2$. Within milliseconds of release, acceleration vanishes and the particle attains its **terminal settling velocity** $v_s$ satisfying $F_D = F_g - F_b$:

$$
\frac{1}{2}\,C_D\,\rho_w\,\frac{\pi d_p^2}{4}\,v_s^2 = (\rho_p - \rho_w)\,g\,\frac{\pi d_p^3}{6} \implies v_s = \sqrt{\frac{4\,g\,(\rho_p - \rho_w)\,d_p}{3\,C_D\,\rho_w}}.
$$

The drag coefficient $C_D$ is a function of the **particle Reynolds number** $Re_p = \frac{\rho_w v_s d_p}{\mu}$, dividing discrete settling into three hydrodynamic regimes:
1. **Laminar (Stokes) regime ($Re_p < 1$, strictly $Re_p \lesssim 0.5$):** Viscous shear dominates inertia and exact solution of the creeping Navier-Stokes equations yields $C_D = 24 / Re_p$.
2. **Transitional (Allen) regime ($1 \le Re_p \le 1000$):** Flow separation behind the sphere adds pressure (form) drag; a classic empirical correlation is $C_D = \frac{24}{Re_p} + \frac{3}{\sqrt{Re_p}} + 0.34$. Because $C_D > 24/Re_p$, naive Stokes' law severely *overpredicts* true settling speeds for coarse sand and grit ($d_p > 100\ \mu\mathrm{m}$).
3. **Turbulent (Newton) regime ($Re_p > 1000$):** Form drag dominates completely, $C_D \approx 0.44$ becomes nearly constant, and $v_s \propto d_p^{1/2}$ rather than $d_p^2$.

## Derivation: Stokes' law, the ideal horizontal clarifier theorem, and inclined-plate settlers

### 1. Stokes terminal settling velocity

Substitute $C_D = \frac{24}{Re_p} = \frac{24\,\mu}{\rho_w v_s d_p}$ into the general force-balance equation $F_D = F_g - F_b$:

$$
\frac{1}{2}\left(\frac{24\,\mu}{\rho_w v_s d_p}\right)\rho_w\,\frac{\pi d_p^2}{4}\,v_s^2 = 3\pi\mu d_p v_s = (\rho_p - \rho_w)\,g\,\frac{\pi d_p^3}{6}.
$$

Canceling $\pi d_p$ and isolating $v_s$ yields **Stokes' law**:

$$
v_s = \frac{g\,(\rho_p - \rho_w)\,d_p^2}{18\,\mu}.
$$

Two crucial scalings govern water treatment plant performance: (i) $v_s \propto d_p^2$ means doubling floc diameter via Module 2 flocculation increases settling velocity **$4\times$** (and growing a $2\ \mu\mathrm{m}$ clay colloid into a $60\ \mu\mathrm{m}$ floc raises settling speed nearly $900\times$ at fixed excess density!); (ii) $v_s \propto 1/\mu$ means cold winter water ($\mu$ up $52\%$ at $5\ ^\circ\mathrm{C}$ vs. $20\ ^\circ\mathrm{C}$) cuts Stokes settling velocities by **$34\%$**, frequently turning winter temperature drops into the governing hydraulic bottleneck for clarification. Every Stokes calculation MUST conclude with an explicit check of $Re_p = \rho_w v_s d_p / \mu$: if $Re_p > 1$, the Stokes result is physically invalid and iterative transitional drag calculation is mandatory.

### 2. Ideal horizontal-flow clarifier surface overflow rate ($v_c = Q / A_{\mathrm{surf}}$)

Model a rectangular settling zone of length $L$, width $W$, depth $H$, plan surface area $A_{\mathrm{surf}} = L W$, and volume $V = L W H$ carrying steady volumetric flow $Q$ ($\mathrm{m^3/s}$ or $\mathrm{m^3/h}$). Under the Camp-Hazen ideal-basin assumptions—(a) uniform horizontal plug-flow velocity $v_h = Q / (W H)$ across the inlet cross-section, (b) uniform vertical distribution of entering particles from $z = 0$ to $z = H$, (c) discrete non-interacting settling at constant $v_s$, and (d) permanent capture upon touching the bottom sludge boundary $z = 0$—every particle stays in the settling zone for hydraulic detention time

$$
\tau = \frac{L}{v_h} = \frac{L\,W\,H}{Q} = \frac{V}{Q}.
$$

A particle entering at the very top water surface ($z_0 = H$) settles vertically by $\Delta z = v_s \tau$ during transit. It reaches the bottom right at the outlet weir if and only if its settling velocity equals the **critical settling velocity** $v_c$:

$$
v_c\,\tau = H \implies v_c = \frac{H}{\tau} = \frac{H}{V / Q} = \frac{H\,Q}{A_{\mathrm{surf}}\,H} = \frac{Q}{A_{\mathrm{surf}}}.
$$

Pause and marvel at the cancellation of basin depth $H$! Making an ideal clarifier twice as deep doubles detention time $\tau$, yet simultaneously doubles the vertical distance $H$ a top-entering particle must fall—leaving the critical settling velocity $v_c = Q / A_{\mathrm{surf}}$ (called the **surface overflow rate**, $\mathrm{SOR}$, in $\mathrm{m/h}$ or $\mathrm{m/s}$) completely unchanged! Basin depth $H$ is instead sized to provide sludge storage space and keep horizontal scour velocity $v_h = Q / (W H)$ low enough ($v_h < 0.015\ \mathrm{m/s}$) that settled flocs are not resuspended.

Now evaluate any slower particle class with $v_s < v_c$. During transit time $\tau$, such a particle drops by distance $h = v_s \tau = H (v_s / v_c)$. Only particles entering at or below initial elevation $z_0 \le h$ reach the floor before exiting. Because inlet particles are uniformly distributed over $0 \le z_0 \le H$, the exact fractional removal of class $i$ is

$$
f_i = \min\!\left(1,\,\frac{v_{s,i}}{v_c}\right).
$$

For a discrete suspension partitioned into $M$ equal- or unequal-mass size bins with mass fractions $w_i$ ($\sum w_i = 1$) and settling speeds $v_{s,i}$, total mass removal efficiency is

$$
R_{\mathrm{tot}} = \sum_{i=1}^{M} w_i\,\min\!\left(1,\,\frac{v_{s,i}}{v_c}\right).
$$

### 3. Inclined-plate (lamella) settler area amplification

Because ideal discrete removal depends strictly on horizontal projected settling area rather than tank volume, stacking $N_p$ parallel plates of length $L_p$ and width $W_p$ inclined at angle $\theta$ from the horizontal (typically $\theta = 55^\circ\text{ to }60^\circ$ so settled sludge slides downward by gravity into the hopper) multiplies horizontal projected settling area dramatically inside a tiny laboratory or municipal footprint:

$$
A_{\mathrm{eff}} = N_p\,L_p\,W_p\,\cos\theta, \qquad v_{c,\mathrm{lam}} = \frac{Q}{A_{\mathrm{eff}}}.
$$

## Fully worked example

Audit a synthetic rectangular laboratory water pretreatment clarifier ($Q = 360.0\ \mathrm{m^3/h} = 0.100\ \mathrm{m^3/s}$, length $L = 20.0\ \mathrm{m}$, width $W = 6.0\ \mathrm{m}$, depth $H = 3.0\ \mathrm{m}$) clarifying $20\ ^\circ\mathrm{C}$ water ($\rho_w = 998\ \mathrm{kg/m^3}$, $\mu = 0.00100\ \mathrm{Pa\cdot s}$) carrying discrete silica silt ($\rho_p = 2650\ \mathrm{kg/m^3}$).

1. **Stokes terminal settling velocity and Reynolds check for $d_p = 40.0\ \mu\mathrm{m}$ ($4.00 \times 10^{-5}\ \mathrm{m}$) silica silt:**
   $$
   v_s = \frac{9.81 \times (2650 - 998) \times (4.00 \times 10^{-5})^2}{18 \times 0.00100} = \frac{9.81 \times 1652 \times 1.60 \times 10^{-9}}{0.018} = 1.4405 \times 10^{-3}\ \mathrm{m/s}.
   $$
   Converting units: $v_s = 1.4405\ \mathrm{mm/s} = 1.4405 \times 10^{-3} \times 3600 = 5.186\ \mathrm{m/h}$.
   Verify the Stokes Reynolds bound:
   $$
   Re_p = \frac{998 \times (1.4405 \times 10^{-3}) \times (4.00 \times 10^{-5})}{0.00100} = 0.0575 \ll 1 \quad (\text{Stokes regime valid!}).
   $$

2. **Surface overflow rate, detention time, and horizontal velocity:**
   - Plan surface area: $A_{\mathrm{surf}} = 20.0 \times 6.0 = 120.0\ \mathrm{m^2}$.
   - Surface overflow rate (critical settling velocity):
     $$
     v_c = \frac{Q}{A_{\mathrm{surf}}} = \frac{360.0\ \mathrm{m^3/h}}{120.0\ \mathrm{m^2}} = 3.000\ \mathrm{m/h} = 0.8333\ \mathrm{mm/s}.
     $$
   - Detention time: $\tau = V/Q = (120.0 \times 3.0) / 360.0 = 1.000\ \mathrm{h}$ ($60.0\ \mathrm{min}$).
   - Horizontal plug velocity: $v_h = 0.100 / (6.0 \times 3.0) = 0.00556\ \mathrm{m/s} = 5.56\ \mathrm{mm/s}$ (well below typical $15\ \mathrm{mm/s}$ scour thresholds).

3. **Discrete size-bin removal calculation:**
   Suppose influent suspended solids divide into three discrete silica fractions: $40\%$ at $40\ \mu\mathrm{m}$ ($v_s = 5.186\ \mathrm{m/h}$), $35\%$ at $25\ \mu\mathrm{m}$ ($v_s = 5.186 \times (25/40)^2 = 2.026\ \mathrm{m/h}$), and $25\%$ at $15\ \mu\mathrm{m}$ ($v_s = 5.186 \times (15/40)^2 = 0.729\ \mathrm{m/h}$).
   - $40\ \mu\mathrm{m}$ class: $v_s = 5.186 > 3.000 \implies f_1 = 1.000$ ($100\%$ captured).
   - $25\ \mu\mathrm{m}$ class: $f_2 = 2.026 / 3.000 = 0.6753$ ($67.5\%$ captured).
   - $15\ \mu\mathrm{m}$ class: $f_3 = 0.729 / 3.000 = 0.2431$ ($24.3\%$ captured).
   - Overall mass removal:
     $$
     R_{\mathrm{tot}} = 0.40(1.000) + 0.35(0.6753) + 0.25(0.2431) = 0.4000 + 0.2363 + 0.0608 = 0.6971 \quad (69.7\%).
     $$

4. **Compact inclined-plate retrofit comparison:**
   Installing $N_p = 40$ parallel lamella plates ($L_p = 1.50\ \mathrm{m}$, $W_p = 2.00\ \mathrm{m}$, inclined at $\theta = 60^\circ$, $\cos 60^\circ = 0.50$) inside a compact skid provides effective projected area $A_{\mathrm{eff}} = 40 \times 1.50 \times 2.00 \times 0.50 = 60.0\ \mathrm{m^2}$, achieving $v_c = 1.20\ \mathrm{m/h}$ at $Q = 72.0\ \mathrm{m^3/h}$ in less than one-sixth the floor footprint of an open tank!

## Regimes, assumptions, and non-operational scope boundaries

Real clarifiers depart from Camp-Hazen Type-I ideal settling in four major ways: (i) **Type-II flocculant settling**, where sticky alum flocs coalesce while falling so deeper basins actually *do* improve removal by increasing vertical collision opportunity; (ii) **Type-III hindered (zone) settling** in concentrated activated-sludge secondary clarifiers (Module 9), where upward displaced water slows an entire sludge blanket; (iii) **density currents and hydraulic short-circuiting** driven by wind shear or $1\ \mathrm{K}$ thermal differences between influent and basin water, cutting effective detention time well below $V/Q$; and (iv) **non-spherical fractal floc drag**, where porous alum aggregates have effective densities barely $10\text{ to }50\ \mathrm{kg/m^3}$ above water rather than quartz's $1652\ \mathrm{kg/m^3}$ excess density. All equations and basin ratings in this personal hobby and learning open-source STEM module are AI-assisted original synthetic educational models and confer **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
