# Exact-Constraint Design, Kinematic Couplings & Monolithic Compliant Flexures

## Learning aims

Bolting a machined aluminum plate down to an imperfect optical table with four rigid screws creates an **over-constrained** assembly: microscopic flatness errors warp the plate elastically, introduce unpredictable preload hysteresis, and cause micrometer-scale drift every time the assembly is unbolted and re-mounted. Precision machine design (exemplified by MIT 2.75) solves that pathology by applying **exact-constraint design**—constraining each rigid body in exactly the six degrees of freedom needed for deterministic location—together with friction-free, backlash-free **monolithic compliant flexures** for fine motion. This lesson develops rigid-body degree-of-freedom counting, Maxwell and Kelvin kinematic couplings, Hertzian point-contact stress and deflection mechanics, and monolithic parallel-blade flexure stiffness, stress, stroke, parasitic error, and dynamic resonance.

## Exact-constraint principles and kinematic couplings

An unconstrained rigid body in three-dimensional space possesses exactly **six degrees of freedom (DOF)**: three orthogonal translations ($x, y, z$) and three orthogonal rotations ($\theta_x, \theta_y, \theta_z$). Removing $N_c$ independent, non-redundant point contacts leaves

$$
N_{\mathrm{DOF}} = 6 - N_c.
$$

- If $N_c < 6$, the body is **under-constrained** and retains free kinematic motion (useful for linear bearings or hinges when intentional).
- If $N_c = 6$ with six linearly independent contact normal vectors and an applied nesting preload keeping every contact closed, the body is **exactly constrained (kinematically coupled)**. Because every contact rests on a unique mathematical intersection, repeatability upon removal and replacement reaches sub-micrometer levels ($0.1\text{ to }1.0\ \mu\mathrm{m}$) without requiring ultra-flat lapped mating surfaces!
- If $N_c > 6$, the body is **over-constrained**: manufacturing tolerances fight each other, generating uncontrolled internal stresses, rocking instability (like a four-legged chair on an uneven floor), and non-repeatable thermal distortion.

Two classical six-contact **kinematic couplings** anchor precision instrumentation:

1. **Maxwell coupling (symmetric 3-V-groove):** Three precision hardened spheres mounted on the upper plate seat into three radial $90^\circ$ V-grooves spaced $120^\circ$ apart on the lower plate. Each sphere touches two groove flanks ($3 \times 2 = 6$ point contacts). Because the three groove bisectors intersect at the geometric center, uniform thermal expansion of either plate slides the spheres radially along the grooves without shifting the coupling's center!
2. **Kelvin coupling (cone-groove-flat, 3-2-1):** Three spheres seat respectively into a tetrahedral trihedral pit or cone ($3$ contacts constraining $x, y, z$), a single V-groove pointing toward the cone ($2$ contacts constraining yaw and one tilt), and a flat pad ($1$ contact constraining the final tilt): $3 + 2 + 1 = 6$ contacts. The Kelvin layout mirrors the GD&T 3-2-1 datum scheme (Module 9), though its asymmetric stiffness makes the Maxwell layout preferable for high-symmetry optical mounts.

## Hertzian contact stress and approach deflection in couplings

Because kinematic couplings concentrate preload onto six tiny elliptical or circular contact patches, their load capacity and repeatability are governed by **Hertzian elastic contact mechanics**. Consider a hardened sphere of radius $R$ pressed against a flat groove wall by normal contact load $P_n$. Define the **reduced (effective) contact modulus** $E^*$ from the elastic moduli $(E_1, E_2)$ and Poisson's ratios $(\nu_1, \nu_2)$ of the ball and groove:

$$
\frac{1}{E^*} = \frac{1 - \nu_1^2}{E_1} + \frac{1 - \nu_2^2}{E_2}.
$$

For identical steel-on-steel components ($E_1 = E_2 = E$, $\nu_1 = \nu_2 = \nu$), $E^* = \frac{E}{2(1 - \nu^2)}$. Hertz's theory yields the circular contact patch radius $a$, mutual elastic approach deflection $\delta_H$, and peak compressive contact pressure $p_0$ at the patch center:

$$
a = \left(\frac{3\, P_n\, R}{4\, E^*}\right)^{1/3}, \qquad \delta_H = \frac{a^2}{R} = \left(\frac{9\, P_n^2}{16\, R\, (E^*)^2}\right)^{1/3}, \qquad p_0 = \frac{3\, P_n}{2\pi a^2}.
$$

Watch out for Brinelling (permanent plastic denting of the groove flanks): maximum subsurface von Mises shear stress occurs at depth $\approx 0.48 a$ with magnitude $\tau_{\mathrm{max}} \approx 0.31 p_0$, so designers keep $p_0$ below roughly $1.5\text{ to }2.5\ \mathrm{GPa}$ for hardened tool steel ($60\ \mathrm{HRC}$) and far lower for unhardened aluminum—which is why open-hardware aluminum plates use pressed-in hardened dowel-pin V-grooves rather than running steel balls directly against soft 6061 aluminum!

## Derivation: monolithic parallel-blade compliant flexures

Sliding dovetails and rolling ball bearings suffer from stick-slip friction, lubricant outgassing, and mechanical backlash when positioning optics or probes over millimeter-scale strokes. **Monolithic compliant flexures** eliminate every sliding joint by machining thin elastic leaf springs directly into one solid block of aluminum, titanium, or stainless steel via CNC milling or wire EDM.

Consider a **parallel-blade (double-cantilever) translation stage** supported by $n_b$ identical rectangular flexure blades (commonly $n_b = 2$ or $n_b = 4$ arranged symmetrically), each of free length $L_f$, axial width $b_f$, thickness $t_f$, and Young's modulus $E$. Because the rigid shuttle block keeps both ends of every blade parallel (zero end slope, $\theta(0) = \theta(L_f) = 0$), each blade bends in an antisymmetric S-curve with an inflection point (zero bending moment) at mid-span $x = L_f / 2$.

Splitting one blade at its mid-span inflection point reduces it to two end-loaded cantilevers of length $L_f / 2$, each deflecting by $\Delta x / 2$ under shear force $F_b = F_x / n_b$. Applying cantilever deflection $\frac{\Delta x}{2} = \frac{F_b (L_f/2)^3}{3 E I_b}$ with blade second moment of area $I_b = \frac{b_f t_f^3}{12}$ gives

$$
\Delta x = \frac{F_b L_f^3}{12 E I_b} = \frac{F_b L_f^3}{E b_f t_f^3} \implies k_x = \frac{F_x}{\Delta x} = n_b\,\frac{E\, b_f\, t_f^3}{L_f^3}.
$$

Notice the sharp cubic stiffness dependence on blade aspect ratio $(t_f / L_f)^3$: a $+10\%$ machining undercut error that leaves blades $1.10 t_f$ thick stiffens the stage by $(1.10)^3 = +33.1\%$!

At the clamped roots ($x = 0$ and $x = L_f$), the bending moment on each blade reaches $M_{\mathrm{max}} = F_b (L_f / 2)$. Substituting $F_b = E b_f t_f^3 \Delta x / L_f^3$ into the flexural stress formula $\sigma_{\mathrm{max}} = \frac{M_{\mathrm{max}} (t_f / 2)}{I_b}$ yields the exact **maximum bending stress** and **yield safety factor** $\mathrm{SF}_{\mathrm{flex}}$:

$$
\sigma_{\mathrm{max}} = \frac{3\, E\, t_f\, \Delta x}{L_f^2}, \qquad \mathrm{SF}_{\mathrm{flex}} = \frac{\sigma_y}{\sigma_{\mathrm{max}}}, \qquad \Delta x_{\mathrm{max}} = \frac{\sigma_{\mathrm{all}}\, L_f^2}{3\, E\, t_f}.
$$

Notice that $\sigma_{\mathrm{max}}$ is independent of blade width $b_f$ and favors materials with high **elastic resilience ratio** $\sigma_y / E$ (such as 7075-T6 aluminum, Ti-6Al-4V, and beryllium copper, which achieve roughly $2\times\text{ to }3\times$ larger elastic stroke than mild steel!).

Because the blades preserve arc length while bending into an S-curve, displacing the shuttle laterally by $\Delta x$ pulls it slightly inward along the blade axis by a second-order **parasitic arc shortening** error:

$$
\Delta y \approx \frac{3\, (\Delta x)^2}{5\, L_f}.
$$

Finally, modeling the moving shuttle of mass $m$ on linear stiffness $k_x$ gives the fundamental undamped **natural frequency** $f_n$:

$$
f_n = \frac{1}{2\pi}\sqrt{\frac{k_x}{m}},
$$

which governs vibration isolation and closed-loop servo bandwidth.

## Fully worked example

Audit a synthetic open-hardware kinematic baseplate and monolithic 6061-T6 aluminum translation stage:

1. **Maxwell kinematic coupling Hertzian contact check:**
   Three hardened steel spheres ($R = 6.00\ \mathrm{mm}$, $E = 210.0\ \mathrm{GPa}$, $\nu = 0.30$) nest in three $90^\circ$ hardened steel V-grooves under total vertical preload $F_z = 90.0\ \mathrm{N}$ ($30.0\ \mathrm{N}$ per sphere). Each sphere contacts two $45^\circ$ flanks, so the normal load per contact is $P_n = 30.0 / (2\cos 45^\circ) = 21.21\ \mathrm{N}$. With $E^* = 210{,}000 / [2(1 - 0.09)] = 115{,}385\ \mathrm{MPa}$:
   $$
   a = \left(\frac{3(21.21)(6.00)}{4(115{,}385)}\right)^{1/3} = 0.0939\ \mathrm{mm} = 93.9\ \mu\mathrm{m},
   $$
   $$
   \delta_H = \frac{0.0939^2}{6.00} = 0.00147\ \mathrm{mm} = 1.47\ \mu\mathrm{m}, \qquad p_0 = \frac{3(21.21)}{2\pi(0.0939)^2} = 1149\ \mathrm{MPa}.
   $$
   The peak Hertz pressure ($1.15\ \mathrm{GPa}$) sits safely below the Brinelling threshold for hardened bearing steel ($\approx 2.5\ \mathrm{GPa}$), while $1.47\ \mu\mathrm{m}$ elastic compliance confirms high joint stiffness.

2. **Monolithic parallel-blade flexure stage (`R_STAGE_1` baseline):**
   Four 6061-T6 aluminum blades ($n_b = 4$, $L_f = 40.0\ \mathrm{mm}$, $b_f = 12.0\ \mathrm{mm}$, $t_f = 1.00\ \mathrm{mm}$, $E = 69.0\ \mathrm{GPa}$, $\sigma_y = 276.0\ \mathrm{MPa}$) carry shuttle mass $m = 0.150\ \mathrm{kg}$ over required stroke $\Delta x = 0.80\ \mathrm{mm}$:
   - Stiffness and required actuation force:
     $$
     k_x = 4\,\frac{(69{,}000)(12.0)(1.00)^3}{40.0^3} = 51.75\ \mathrm{N/mm} = 51{,}750\ \mathrm{N/m}, \qquad F_x = 51.75(0.80) = 41.40\ \mathrm{N}.
     $$
   - Peak root bending stress and yield safety factor:
     $$
     \sigma_{\mathrm{max}} = \frac{3(69{,}000)(1.00)(0.80)}{40.0^2} = 103.50\ \mathrm{MPa}, \qquad \mathrm{SF}_{\mathrm{flex}} = \frac{276.0}{103.50} = 2.667.
     $$
   - Parasitic arc shortening and fundamental resonance:
     $$
     \Delta y = \frac{3(0.80)^2}{5(40.0)} = 0.00960\ \mathrm{mm} = 9.60\ \mu\mathrm{m}, \qquad f_n = \frac{1}{2\pi}\sqrt{\frac{51{,}750}{0.150}} = 93.5\ \mathrm{Hz}.
     $$

## Regimes and model breakdown

Pure kinematic couplings trade load capacity and structural damping for exact constraint; under heavy CNC milling impact loads, point contacts brinell or micro-slip, which is why machine tool tables use quasi-kinematic elastic averaging or clamped hardened pads during cutting while metrology fixtures use true six-point kinematic seats. For monolithic flexures, the slender-blade formula ignores root **stress-concentration factors** ($K_t \approx 1.3\text{ to }1.8$ at small end-mill corner fillets), cyclic high-cycle fatigue endurance limits (far below static $\sigma_y$ in aluminum alloys, which have no true endurance plateau), axial load-stiffening/buckling effects, and transverse shear deformation in stubby blades ($L_f / t_f < 10$). All coupling and flexure calculations here are synthetic educational models and do not constitute structural engineering sign-off or fatigue certification.
