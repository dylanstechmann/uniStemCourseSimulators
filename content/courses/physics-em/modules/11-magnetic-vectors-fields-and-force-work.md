# Magnetic vectors, fields and force-work distinctions

## Learning objectives

1. Calculate signed magnetic-force components using a stated charge and coordinate system.
2. Relate ideal circular motion and selected current-source fields to their model assumptions.
3. Distinguish magnetic deflection, electrical work and incomplete force or field evidence.

## The cross product contains the direction

For a nonrelativistic point charge $q$ moving at velocity $\mathbf{v}$ through prescribed electric and magnetic fields $\mathbf{E}$ and $\mathbf{B}$, the Lorentz force is

$$
\mathbf{F} = q(\mathbf{E} + \mathbf{v} \times \mathbf{B}),
\qquad
P_B = \mathbf{F}_B \cdot \mathbf{v} = q(\mathbf{v} \times \mathbf{B}) \cdot \mathbf{v} = 0.
$$

Because the magnetic part $\mathbf{F}_B = q(\mathbf{v} \times \mathbf{B})$ is always perpendicular to $\mathbf{v}$, its instantaneous power on that point charge is identically zero. This statement concerns the magnetic force contribution alone, not every force or energy transfer in an electromagnetic system: electric fields $\mathbf{E}$ still do work at rate $q\mathbf{E}\cdot\mathbf{v}$.

Choose right-handed Cartesian axes $(\hat{\mathbf{x}}, \hat{\mathbf{y}}, \hat{\mathbf{z}})$. Stipulate a synthetic positive charge $q = 2.0\,\mathrm{nC} = 2.0 \times 10^{-9}\,\mathrm{C}$, velocity $\mathbf{v} = (3.0, 0, 0)\,\mathrm{m/s}$, and magnetic field $\mathbf{B} = (0, 0, 0.40)\,\mathrm{T}$. Evaluating the cross product explicitly by determinant:

$$
\begin{aligned}
\mathbf{v} \times \mathbf{B} &= \begin{vmatrix}
\hat{\mathbf{x}} & \hat{\mathbf{y}} & \hat{\mathbf{z}} \\
3.0 & 0 & 0 \\
0 & 0 & 0.40
\end{vmatrix}
= (0,\; -1.20,\; 0)\,\mathrm{m\cdot T/s}, \\
\mathbf{F}_B &= q(\mathbf{v} \times \mathbf{B}) = \left(2.0 \times 10^{-9}\,\mathrm{C}\right)(0,\; -1.20,\; 0)\,\mathrm{m\cdot T/s} = (0,\; -2.4,\; 0)\,\mathrm{nN}.
\end{aligned}
$$

Because $\hat{\mathbf{x}} \times \hat{\mathbf{z}} = -\hat{\mathbf{y}}$, the magnetic force points along $-\hat{\mathbf{y}}$ with signed component $F_y = -2.4\,\mathrm{nN}$. Multiplying magnitudes alone loses the sign that sets the initial deflection.

Reversing the sign of $q$ reverses $\mathbf{F}_B$ for the same $\mathbf{v}$ and $\mathbf{B}$. Reversing $\mathbf{B}$ or $\mathbf{v}$ alone also reverses the cross product, while reversing both leaves it unchanged. A positive-charge right-hand rule must therefore be reversed for a negative charge. Always anchor the geometry to explicit coordinate axes rather than an unlabeled page arrow or presumed observer viewpoint.

## A restricted circular orbit

Now consider a uniform-field motion with $\mathbf{E} = \mathbf{0}$, stipulating synthetic particle mass $m = 1.0 \times 10^{-12}\,\mathrm{kg}$, the same $q = +2.0\,\mathrm{nC}$, and perpendicular initial speed $v_\perp = 3.0\,\mathrm{m/s}$ in $B = 0.40\,\mathrm{T}$. Because $\mathbf{F}_B \cdot \mathbf{v} = 0$, speed stays constant while $\mathbf{F}_B$ supplies centripetal acceleration $v_\perp^2/r$:

$$
\begin{aligned}
|q|\,v_\perp B &= \frac{m v_\perp^2}{r} \implies r = \frac{m v_\perp}{|q| B} = \frac{\left(1.0 \times 10^{-12}\,\mathrm{kg}\right)(3.0\,\mathrm{m/s})}{\left(2.0 \times 10^{-9}\,\mathrm{C}\right)(0.40\,\mathrm{T})} = 0.00375\,\mathrm{m} = 3.75\,\mathrm{mm}, \\
\omega_c &= \frac{v_\perp}{r} = \frac{|q| B}{m} = \frac{\left(2.0 \times 10^{-9}\,\mathrm{C}\right)(0.40\,\mathrm{T})}{1.0 \times 10^{-12}\,\mathrm{kg}} = 800\,\mathrm{rad/s}.
\end{aligned}
$$

Notice that the cyclotron angular frequency $\omega_c = |q|B/m$ is independent of the perpendicular speed $v_\perp$ in this nonrelativistic model. The constructed mass and charge illustrate a mathematical point-particle model; they do not represent a real ion, aerosol, or laboratory confinement procedure. If the initial velocity also has a component $v_\parallel$ along $\mathbf{B}$, only $v_\perp$ enters the circular radius while $v_\parallel$ remains constant, tracing a helix of pitch $p = v_\parallel (2\pi / \omega_c)$.

Constant speed does not mean zero acceleration: a circular trajectory accelerates continuously toward its instantaneous center with magnitude $a_c = v_\perp^2/r = \omega_c v_\perp$ even while kinetic energy $\frac{1}{2}mv^2$ stays constant. Any speed change under this declared magnetic-only model signals either an unmodeled force or a calculation error.

## Forces on ideal current elements

For a straight wire segment carrying steady current $I$ in a uniform magnetic field $\mathbf{B}$, the net magnetic force is $\mathbf{F} = I(\mathbf{l} \times \mathbf{B})$, where $\mathbf{l}$ points along conventional current and has magnitude equal to the segment length. With $I = 0.20\,\mathrm{A}$, $\mathbf{l} = (0.10, 0, 0)\,\mathrm{m}$, and $\mathbf{B} = (0, 0, 0.40)\,\mathrm{T}$,

$$
\mathbf{F} = I(\mathbf{l} \times \mathbf{B}) = (0.20\,\mathrm{A})\bigl[(0.10\,\hat{\mathbf{x}}\,\mathrm{m}) \times (0.40\,\hat{\mathbf{z}}\,\mathrm{T})\bigr] = (0,\; -0.0080,\; 0)\,\mathrm{N} = (0,\; -8.0,\; 0)\,\mathrm{mN}.
$$

A straight segment parallel to $\mathbf{B}$ feels zero magnetic force in this model.

A real closed circuit includes return paths and mechanical supports. The force on one chosen segment is not automatically the net force on the entire loop: in a uniform field, forces on opposite segments of a closed loop cancel in net translation ($\oint I\,d\boldsymbol{\ell} \times \mathbf{B} = \mathbf{0}$) while still producing a net torque. The current supply, mechanical constraints, and every segment belong in a complete force and energy account.

The fact that magnetic force does zero work on an isolated point charge does not forbid a current-carrying motor or rail from moving and delivering mechanical energy. Conductor constraints, electric driving fields, and induced emfs mediate the energy transfer; invoking $q(\mathbf{v}\times\mathbf{B})\cdot\mathbf{v} = 0$ as "no electromagnetic machine can do work" silently drops the rest of the circuit and boundary.

## Two current-source field models

For steady currents with sufficient symmetry, Ampère's circulation law $\oint \mathbf{B} \cdot d\boldsymbol{\ell} = \mu_0 I_{\mathrm{enc}}$ directly determines field magnitude. Stipulate the vacuum permeability $\mu_0 = 4\pi \times 10^{-7}\,\mathrm{H/m}$.

For an ideal infinitely long straight wire carrying current $I = 0.20\,\mathrm{A}$, applying Ampère's law to a coaxial circle of radius $r = 0.010\,\mathrm{m}$ yields

$$
B(2\pi r) = \mu_0 I \implies B(r) = \frac{\mu_0 I}{2\pi r} = \frac{\left(4\pi \times 10^{-7}\,\mathrm{H/m}\right)(0.20\,\mathrm{A})}{2\pi(0.010\,\mathrm{m})} = 4.0 \times 10^{-6}\,\mathrm{T} = 4.0\,\mu\mathrm{T},
$$

directed azimuthally around the wire by the right-hand rule. This idealization neglects finite wire ends and the return current path.

For a separate ideal long vacuum solenoid with winding density $n = 1000\,\mathrm{m}^{-1}$ and current $I = 0.20\,\mathrm{A}$, applying Ampère's law to a rectangular loop straddling the windings (with negligible exterior field) gives

$$
B \ell = \mu_0 (n\ell I) \implies B = \mu_0 n I = \left(4\pi \times 10^{-7}\,\mathrm{H/m}\right)\left(1000\,\mathrm{m}^{-1}\right)(0.20\,\mathrm{A}) \approx 251.327\,\mu\mathrm{T}.
$$

This approximation assumes an observation point well away from the solenoid ends and a uniform winding sheet. A ferromagnetic core, finite aspect ratio, or saturation requires an explicit material model rather than silently replacing $\mu_0$.

Just as Gauss's law needs symmetry to isolate a local electric field, a known enclosed current does not automatically make $B$ uniform around an arbitrarily chosen Amperian path. Nearby conductors, return currents, and time-varying electric fields alter the local distribution while satisfying the complete Maxwell–Ampère law.

## Worked example

Write $\mathbf{v}$ and $\mathbf{B}$ components first, evaluate $\mathbf{v} \times \mathbf{B} = (0, -1.20, 0)\,\mathrm{m\cdot T/s}$, and multiply by signed $q = +2.0\,\mathrm{nC}$ to get $\mathbf{F}_B = (0, -2.4, 0)\,\mathrm{nN}$. For the separate circular-orbit model, equate $|q|vB = mv^2/r$ to get $r = 3.75\,\mathrm{mm}$ and $\omega_c = 800\,\mathrm{rad/s}$ while confirming unchanged kinetic energy. For the wire segment, form $I(\mathbf{l}\times\mathbf{B})$ to get $-8.0\,\mathrm{mN}$ along $\hat{\mathbf{y}}$. Apply the infinite-wire ($4.0\,\mu\mathrm{T}$) and long-solenoid ($251.327\,\mu\mathrm{T}$) expressions only within their declared geometric limits.

## Common mistakes

Do not apply a positive-charge right-hand direction to an electron without reversing it, treat speed as a signed velocity component, or equate one wire segment's force to the whole loop's net force. A circulation law does not isolate a local field magnitude without symmetry. Magnetic deflection and electrical work require separate accounting.

## Limits of this lesson

All charges, masses, currents, and geometries are synthetic. Uniform prescribed fields, point particles, infinite wires, and long solenoids are restricted teaching models. They establish no actual exposure threshold, tissue effect, or equipment setting. No procedure is supplied. Original instruction has substantial AI assistance; human review and workload measurement remain absent. The course stays partial, unreviewed and formative-only.
