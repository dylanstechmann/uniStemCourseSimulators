# Sources of magnetic fields: Biot–Savart, Ampère's law and magnetic dipoles

The [magnetic-vectors lesson](11-magnetic-vectors-fields-and-force-work.md) used two field models, $\mu_0 I/(2\pi r)$ for a long straight wire and $\mu_0 n I$ inside a long solenoid, as stipulated formulas. This lesson shows where such formulas come from and when they apply. The **Biot–Savart law** builds the field of any steady current path by integrating the contributions of short segments. **Ampère's law** gives the same answers much faster when the current distribution is symmetric enough. A small current loop then turns out to act as a **magnetic dipole**, which feels a torque in a uniform field and produces a characteristic field far away. All currents, geometries, and fields here are synthetic teaching values, and $\mu_0 = 4\pi \times 10^{-7}\,\mathrm{T\cdot m/A}$ is stipulated.

The undergraduate [MIT OCW 8.02 Physics II: Electricity and Magnetism (Spring 2007) class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) place creating magnetic fields with Biot–Savart and Ampère's law (sessions 14–16) before forces and torques on dipoles and current loops (sessions 17–19), and both before Faraday's law. This lesson follows that order within the local magnetic-fields week. It uses 8.02 as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use the Biot–Savart law to find the field of a circular loop on its axis and of a finite straight segment, and compare the results with idealized infinite models.
2. Apply Ampère's law to symmetric current distributions, including inside a thick wire and in a toroid, and calculate the force per length between parallel wires.
3. Calculate the magnetic dipole moment of a current loop, the torque and potential energy in a uniform field, and the far-field approximation, and state when each model fails.

## The Biot–Savart law

A short wire segment $d\boldsymbol{\ell}$ carrying steady current $I$ contributes a differential magnetic field at displacement $\mathbf{r} = r\hat{\mathbf{r}}$ from the segment to the observation point:

$$
d\mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{I\,d\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2},
\qquad
\mathbf{B} = \frac{\mu_0 I}{4\pi}\int \frac{d\boldsymbol{\ell} \times \hat{\mathbf{r}}}{r^2}.
$$

The cross product makes every contribution perpendicular to both the current element $d\boldsymbol{\ell}$ and the displacement unit vector $\hat{\mathbf{r}}$. Like Coulomb's law for charge elements, each segment's magnitude falls as $1/r^2$, but its direction comes from a cross product rather than pointing radially along $\hat{\mathbf{r}}$.

**Circular loop on its axis.** For a circular loop of radius $R$ carrying current $I$ in the $xy$-plane, every segment lies at the same distance $r = \sqrt{R^2 + z^2}$ from an axial point $(0, 0, z)$, with $d\boldsymbol{\ell} \perp \mathbf{r}$. By axial symmetry, transverse components cancel in opposite pairs while the axial component carries factor $\sin\alpha = R/\sqrt{R^2 + z^2}$. Integrating $d\ell$ around circumference $2\pi R$ gives

$$
\begin{aligned}
B_{\mathrm{axis}}(z) &= \oint \frac{\mu_0 I\,d\ell}{4\pi(R^2 + z^2)}\,\frac{R}{\sqrt{R^2 + z^2}}
= \frac{\mu_0 I R^2}{2(R^2 + z^2)^{3/2}}, \\
B_{\mathrm{axis}}(0) &= \frac{\mu_0 I}{2 R}.
\end{aligned}
$$

For $I = 0.5\,\mathrm{A}$ and $R = 0.020\,\mathrm{m}$, the centre field is $B(0) = \frac{(4\pi \times 10^{-7})(0.5)}{2(0.020)} = \mathbf{15.7\,\mu\mathrm{T}}$, and at $z = R = 0.020\,\mathrm{m}$ it drops by factor $2^{-3/2}$ to $\mathbf{5.55\,\mu\mathrm{T}}$. Direction follows the right-hand rule: curl fingers with $I$, and the thumb points along $\mathbf{B}_{\mathrm{axis}}$.

**Finite straight segment.** For a straight wire at perpendicular distance $d$, parametrizing position along the wire by $y = d\tan\theta$ ($dy = d\sec^2\theta\,d\theta$, $r = d\sec\theta$) integrates Biot–Savart cleanly between end angles $\theta_1$ and $\theta_2$:

$$
\begin{aligned}
B &= \frac{\mu_0 I}{4\pi}\int_{\theta_1}^{\theta_2} \frac{(d\sec^2\theta\,d\theta)\cos\theta}{d^2\sec^2\theta}
= \frac{\mu_0 I}{4\pi d}(\sin\theta_2 - \sin\theta_1), \\
B_{\text{centered}} &= \frac{\mu_0 I}{4\pi d}\left(\frac{2a}{\sqrt{a^2 + d^2}}\right)
= \frac{\mu_0 I}{2\pi d}\,\frac{a}{\sqrt{a^2 + d^2}},
\end{aligned}
$$

for a segment of half-length $a$ centered opposite the observation point ($\sin\theta_2 = -\sin\theta_1 = a/\sqrt{a^2+d^2}$). With $I = 2.0\,\mathrm{A}$, $d = 0.010\,\mathrm{m}$, and $a = 0.010\,\mathrm{m}$, $B = \mathbf{28.3\,\mu\mathrm{T}}$. The infinite-wire formula $\mu_0 I/(2\pi d)$ gives $40.0\,\mu\mathrm{T}$, so a finite segment of length $2a = 2d$ supplies only $1/\sqrt{2} \approx 71\%$ of the infinite-wire field; as $a \gg d$, the factor $a/\sqrt{a^2+d^2} \to 1$ recovers $\mu_0 I/(2\pi d)$.

Four identical centered segments of length $L$ ($a = d = L/2$) form a square loop. Adding all four equal centre contributions yields

$$
B_{\mathrm{square}} = 4 \cdot \frac{\mu_0 I}{2\pi(L/2)}\,\frac{1}{\sqrt{2}} = \frac{2\sqrt{2}\,\mu_0 I}{\pi L}.
$$

For a square of side $L = 0.040\,\mathrm{m}$ carrying $I = 0.5\,\mathrm{A}$, $B_{\mathrm{square}} = \mathbf{14.1\,\mu\mathrm{T}}$, slightly below the $15.7\,\mu\mathrm{T}$ of an inscribed circle of radius $R = L/2 = 0.020\,\mathrm{m}$.

## Ampère's law

For any closed **Amperian loop** $C$ bounding a surface $S$ crossed by steady net current $I_{\mathrm{enclosed}}$,

$$
\oint_C \mathbf{B} \cdot d\boldsymbol{\ell} = \mu_0 I_{\mathrm{enclosed}}.
$$

The circulation identity always holds for steady currents, but it isolates $B$ algebraically only when symmetry makes $\mathbf{B}$ constant in magnitude and tangent along parts of $C$ (and zero or orthogonal on the remainder).

**Long straight wire and inside a thick wire.** For an infinitely long cylindrical wire of radius $a$ carrying steady current $I$ uniformly over its cross-section (current density $J = I/(\pi a^2)$), a coaxial circular Amperian loop of radius $r$ encloses $I_{\mathrm{enc}}(r) = I(r/a)^2$ for $r < a$ and $I$ for $r \ge a$:

$$
B(r) = \begin{cases}
\dfrac{\mu_0 I r}{2\pi a^2}, & r < a, \\[8pt]
\dfrac{\mu_0 I}{2\pi r}, & r \ge a.
\end{cases}
$$

Inside the wire, $B(r)$ grows linearly from zero at the centre. For $I = 10\,\mathrm{A}$ and $a = 2.0\,\mathrm{mm}$, $B = \mathbf{500\,\mu\mathrm{T}}$ at $r = 1.0\,\mathrm{mm}$, peaks at $1000\,\mu\mathrm{T}$ at the surface $r = 2.0\,\mathrm{mm}$, and falls as $1/r$ back to $500\,\mu\mathrm{T}$ at $r = 4.0\,\mathrm{mm}$.

**Toroid.** Inside an ideal ring-shaped coil of $N$ tightly wound turns carrying current $I$, field lines form concentric circles. A circular Amperian loop of radius $r$ inside the windings encloses $N I$, whereas loops inside the inner hole or outside the outer radius enclose zero net current:

$$
B_{\mathrm{toroid}}(r) = \frac{\mu_0 N I}{2\pi r} \quad (\text{inside windings}),
\qquad
B_{\mathrm{toroid}} = 0 \quad (\text{ideal exterior}).
$$

For $N = 200$ and $I = 1.0\,\mathrm{A}$, $B = \mathbf{1.00\,\mathrm{mT}}$ at $r = 0.040\,\mathrm{m}$ and $0.667\,\mathrm{mT}$ at $r = 0.060\,\mathrm{m}$, showing that the field is nonuniform across a thick toroid. The long-solenoid field $B = \mu_0 n I$ follows identically from a rectangular Amperian loop.

**Parallel wires.** One long straight wire creates field $B_1 = \mu_0 I_1/(2\pi d)$ at a parallel wire distance $d$ away, exerting force $F = I_2 L B_1$ on length $L$ (attractive for parallel currents, repulsive for antiparallel currents):

$$
\frac{F}{L} = \frac{\mu_0 I_1 I_2}{2\pi d}.
$$

For $I_1 = 2\,\mathrm{A}$ and $I_2 = 3\,\mathrm{A}$ separated by $d = 5.0\,\mathrm{mm}$, the force per unit length is $\mathbf{240\,\mu\mathrm{N/m}}$.

## Magnetic dipoles

A planar loop of $N$ turns and area $A$ carrying steady current $I$ has **magnetic dipole moment** $\boldsymbol{\mu} = N I A\,\hat{\mathbf{n}}$, where $\hat{\mathbf{n}}$ follows the right-hand curl of $I$. In a uniform magnetic field $\mathbf{B}$, forces on opposite loop segments cancel ($\mathbf{F}_{\mathrm{net}} = \mathbf{0}$), leaving a pure torque and orientation potential energy:

$$
\begin{aligned}
\boldsymbol{\mu} &= N I A\,\hat{\mathbf{n}}, \\
\boldsymbol{\tau} &= \boldsymbol{\mu} \times \mathbf{B}, \qquad |\boldsymbol{\tau}| = \mu B\sin\theta, \\
U(\theta) &= -\boldsymbol{\mu} \cdot \mathbf{B} = -\mu B\cos\theta,
\qquad
W_{0 \to \pi} = U(\pi) - U(0) = 2\mu B.
\end{aligned}
$$

Potential energy is lowest when $\boldsymbol{\mu}$ is aligned with $\mathbf{B}$ ($\theta = 0$). For a synthetic $N = 50$-turn circular coil of radius $R = 1.0\,\mathrm{cm} = 0.010\,\mathrm{m}$ carrying $I = 0.10\,\mathrm{A}$ in $B = 0.20\,\mathrm{T}$ at $\theta = 30^\circ$,

$$
\begin{aligned}
\mu &= 50(0.10\,\mathrm{A})\,\pi(0.010\,\mathrm{m})^2 = \mathbf{1.57 \times 10^{-3}\,\mathrm{A\cdot m}^2}, \\
\tau &= \mu B\sin 30^\circ = \left(1.57 \times 10^{-3}\,\mathrm{A\cdot m}^2\right)(0.20\,\mathrm{T})(0.5) = \mathbf{1.57 \times 10^{-4}\,\mathrm{N\cdot m}}, \\
W_{0 \to \pi} &= 2\mu B = 6.28 \times 10^{-4}\,\mathrm{J}.
\end{aligned}
$$

This torque is the operating principle of a moving-coil meter and of a simple motor.

Far from a small circular loop ($z \gg R$), expanding the exact axial Biot–Savart expression in $(R/z)^2 \ll 1$ yields the axial magnetic dipole far field:

$$
B_{\mathrm{axis}}(z) = \frac{\mu_0 I R^2}{2 z^3\left(1 + R^2/z^2\right)^{3/2}}
\approx \frac{\mu_0(I\pi R^2)}{2\pi z^3} = \frac{\mu_0 \mu}{2\pi z^3} \qquad (z \gg R).
$$

For the single $I = 0.5\,\mathrm{A}$, $R = 0.020\,\mathrm{m}$ loop at $z = 0.20\,\mathrm{m} = 10R$, the far-field dipole estimate exceeds the exact Biot–Savart value by about $1.5\%$. The dipole field falls as $1/z^3$, much faster than an infinite wire's $1/r$. In a nonuniform field, an aligned magnetic dipole also experiences a net force toward stronger field, the mechanism behind magnetic levitation demonstrations.

## Common mistakes

- Treating $d\mathbf{B}$ as pointing along $\hat{\mathbf{r}}$; the cross product $d\boldsymbol{\ell} \times \hat{\mathbf{r}}$ makes it perpendicular to both $d\boldsymbol{\ell}$ and $\hat{\mathbf{r}}$.
- Using $\mu_0 I/(2\pi d)$ for a short wire segment; it assumes an infinitely long straight wire.
- Applying Ampère's law where $\mathbf{B}$ lacks symmetry along the loop and dividing by loop length anyway.
- Counting all of a thick wire's current as enclosed for an interior Amperian loop ($r < a$).
- Expecting a net translational force on a closed current loop in a uniform field; only a torque acts.
- Forgetting the turn count $N$ in $\mu = N I A$, or substituting diameter for radius in $A = \pi R^2$.

## Worked example

**Problem.** A synthetic coil has $N = 100$ turns, a square cross-section of side $L = 2.0\,\mathrm{cm} = 0.020\,\mathrm{m}$, and current $I = 0.05\,\mathrm{A}$. It sits in a uniform $B = 0.10\,\mathrm{T}$ field with its normal perpendicular to $\mathbf{B}$ ($\theta = 90^\circ$). Find the torque, the work needed to turn it from aligned to anti-aligned, and the field at the centre of one turn from Biot–Savart.

**Step 1: dipole moment, torque, and flip work.**

$$
\begin{aligned}
A &= L^2 = (0.020\,\mathrm{m})^2 = 4.0 \times 10^{-4}\,\mathrm{m}^2, \\
\mu &= N I A = 100(0.05\,\mathrm{A})\left(4.0 \times 10^{-4}\,\mathrm{m}^2\right) = 2.0 \times 10^{-3}\,\mathrm{A\cdot m}^2, \\
\tau_{\max} &= \mu B\sin 90^\circ = \left(2.0 \times 10^{-3}\,\mathrm{A\cdot m}^2\right)(0.10\,\mathrm{T}) = 2.0 \times 10^{-4}\,\mathrm{N\cdot m}, \\
W_{0 \to \pi} &= 2\mu B = 4.0 \times 10^{-4}\,\mathrm{J}.
\end{aligned}
$$

**Step 2: centre field of one turn.** Each side is a centered segment with half-length $a = 0.010\,\mathrm{m}$ at distance $d = 0.010\,\mathrm{m}$. Four sides give

$$
B_{\text{1-turn}} = \frac{2\sqrt{2}\,\mu_0 I}{\pi L}
= \frac{2\sqrt{2}\left(4\pi \times 10^{-7}\,\mathrm{T\cdot m/A}\right)(0.05\,\mathrm{A})}{\pi(0.020\,\mathrm{m})}
= 2.83\,\mu\mathrm{T}.
$$

All $100$ closely packed turns together give about $283\,\mu\mathrm{T}$.

**Step 3: self-field check.** The coil's own centre field ($283\,\mu\mathrm{T}$) is about $0.3\%$ of the $0.10\,\mathrm{T}$ external field, so treating the external field as unperturbed by the coil is self-consistent.

## Limits of this lesson

All currents, geometries, and fields are synthetic. The analysis assumes steady currents, thin wires except where a uniform current density is stated, vacuum permeability, and ideal geometries such as infinite wires, ideal toroids, and uniform external fields. Magnetic materials, magnetization, time-varying fields, and relativistic effects are not developed, and the far-field dipole form is stated only on the axis. Nothing here is an exposure limit, a device design, or a safety assessment. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
