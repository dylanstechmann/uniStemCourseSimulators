# Electric dipoles: field, torque, energy and force

The [superposition lesson](07-superposition-potential-and-gauss-boundaries.md) added the fields and potentials of separate point charges. The most important arrangement built that way is the **electric dipole**: two equal and opposite charges held a small distance apart. A dipole is neutral overall, yet it produces a field, turns in a uniform field, and is pulled by a nonuniform one. The same three behaviours reappear for the magnetic dipole of a current loop in the [field-sources lesson](16-sources-of-magnetic-fields-biot-savart-ampere-and-dipoles.md), and many small aligned dipoles are the microscopic picture behind the [dielectrics lesson](08-capacitance-dielectrics-and-energy-boundaries.md). All charges, distances, and fields here are synthetic teaching values, and the rounded Coulomb constant $k = 9.00 \times 10^9\,\mathrm{N\cdot m^2/C^2}$ is stipulated, as in the superposition lesson.

Both comparators treat dipoles early. The [MIT OCW 8.02 Physics II: Electricity and Magnetism (Spring 2007) class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) name dipoles in session 2, beside electric fields and continuous charge distributions, and [Open Yale Courses PHYS 201, Lecture 2: Electric Fields](https://oyc.yale.edu/physics/phys-201/lecture-2) has a chapter on electric dipoles. Both are used here only as link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Build the field and potential of a two-charge dipole by superposition, and use the far-field forms on its axis and on its perpendicular bisector.
2. Calculate the torque, potential energy and rotation work for a dipole in a uniform field, and identify its stable and unstable orientations.
3. Find the net force on a dipole in a nonuniform field, check it against the force on the source charge, and judge when the point-dipole approximation is adequate.

## Two charges, one moment

Place $+q$ at $+d/2$ and $-q$ at $-d/2$ along the dipole axis, separated by displacement vector $\mathbf{d}$ pointing **from the negative charge to the positive charge**. The **electric dipole moment** is

$$
\mathbf{p} = q\,\mathbf{d}, \qquad |\mathbf{p}| = q d \quad (\text{units: }\mathrm{C\cdot m}).
$$

Electric field lines point from $+$ to $-$, opposite the direction of $\mathbf{p}$ inside the pair—a frequent source of sign errors. For a synthetic pair with $q = 2.0\,\mathrm{nC} = 2.0 \times 10^{-9}\,\mathrm{C}$ and $d = 4.0\,\mathrm{mm} = 4.0 \times 10^{-3}\,\mathrm{m}$,

$$
p = q d = \left(2.0 \times 10^{-9}\,\mathrm{C}\right)\left(4.0 \times 10^{-3}\,\mathrm{m}\right) = 8.0 \times 10^{-12}\,\mathrm{C\cdot m}.
$$

Only the product $p = q d$ enters the far field: doubling $q$ while halving $d$ yields the identical distant field.

## The far field falls as $1/r^3$

On the dipole axis at distance $z > d/2$ from the centre on the positive side, the $+q$ and $-q$ contributions point in opposite directions. Putting them over a common denominator and taking the far-field limit $z \gg d$ yields

$$
\begin{aligned}
E_{\mathrm{axis}}(z) &= k q\left[\frac{1}{(z - d/2)^2} - \frac{1}{(z + d/2)^2}\right]
= k q\,\frac{(z + d/2)^2 - (z - d/2)^2}{\left(z^2 - d^2/4\right)^2} \\
&= \frac{2 k q z d}{\left(z^2 - d^2/4\right)^2}
= \frac{2 k p}{z^3\left(1 - d^2/(4 z^2)\right)^2}
\approx \frac{2 k p}{z^3} \qquad (z \gg d).
\end{aligned}
$$

The axial field points parallel to $\mathbf{p}$ on both sides of the dipole. At $z = 4.0\,\mathrm{cm} = 10 d$ for the example dipole ($p = 8.0 \times 10^{-12}\,\mathrm{C\cdot m}$), the exact superposition gives $E_{\mathrm{axis}} = 2261\,\mathrm{N/C}$, whereas the far-field form $2kp/z^3$ gives $2250\,\mathrm{N/C}$—about $0.5\%$ low.

On the perpendicular bisector at distance $y$ from the centre, both charges lie at distance $r = \sqrt{y^2 + d^2/4}$. By symmetry, components perpendicular to $\mathbf{p}$ cancel while components opposite $\mathbf{p}$ add with factor $\cos\alpha = (d/2)/\sqrt{y^2 + d^2/4}$:

$$
E_{\mathrm{bisector}}(y) = 2\left(\frac{k q}{y^2 + d^2/4}\right)\frac{d/2}{\sqrt{y^2 + d^2/4}}
= \frac{k p}{\left(y^2 + d^2/4\right)^{3/2}}
\approx \frac{k p}{y^3} \qquad (y \gg d),
$$

directed **opposite** to $\mathbf{p}$. At $y = 4.0\,\mathrm{cm}$, this yields $1121\,\mathrm{N/C}$ exactly and $1125\,\mathrm{N/C}$ from the far-field form. At equal large distance, the axial field has twice the magnitude of the bisector field.

Why $1/r^3$ rather than $1/r^2$? Because the monopole ($+q - q = 0$) terms cancel identically, leaving only their first-order spatial difference, which falls one power of distance faster than either charge's field alone.

With potential zero at infinity, scalar superposition at angle $\theta$ from $\mathbf{p}$ yields the far-field dipole potential and exact axial expression:

$$
\begin{aligned}
V(r, \theta) &= k q\left(\frac{1}{r_+} - \frac{1}{r_-}\right) \approx \frac{k p\cos\theta}{r^2} \qquad (r \gg d), \\
V_{\mathrm{axis}}(z) &= \frac{k q d}{z^2 - d^2/4} \approx \frac{k p}{z^2}, \qquad V_{\mathrm{bisector}}(y) = 0.
\end{aligned}
$$

On the axis at $z = 4.0\,\mathrm{cm}$, the exact potential $kqd/(z^2 - d^2/4)$ is $45.1\,\mathrm{V}$, compared with $45.0\,\mathrm{V}$ from $kp/z^2$. On the perpendicular bisector every point is equidistant from $+q$ and $-q$, so **$V = 0$ exactly**, even though $E_{\mathrm{bisector}} \ne 0$: zero potential implies nothing about the local gradient $-\nabla V$.

## Torque and energy in a uniform field

In a uniform electric field $\mathbf{E}$, the forces $+q\mathbf{E}$ and $-q\mathbf{E}$ cancel ($\mathbf{F}_{\mathrm{net}} = \mathbf{0}$), forming a pure couple about the centre with moment arm $\frac{d}{2}\sin\theta$ on each charge. Summing torques and integrating $dU = \tau\,d\theta$ from the reference $\theta = \pi/2$ gives

$$
\begin{aligned}
\boldsymbol{\tau} &= \left(\frac{\mathbf{d}}{2}\times q\mathbf{E}\right) + \left(-\frac{\mathbf{d}}{2}\times(-q\mathbf{E})\right) = \mathbf{p} \times \mathbf{E}, \qquad |\boldsymbol{\tau}| = p E\sin\theta, \\
U(\theta) &= -\mathbf{p} \cdot \mathbf{E} = -p E\cos\theta, \\
W_{\theta_1 \to \theta_2} &= U(\theta_2) - U(\theta_1) = p E(\cos\theta_1 - \cos\theta_2).
\end{aligned}
$$

The torque turns $\mathbf{p}$ toward $\mathbf{E}$. Potential energy is minimal at $\theta = 0$ (**stable** equilibrium) and maximal at $\theta = 180^\circ$ (**unstable** equilibrium, where any small tilt grows).

For the example dipole ($p = 8.0 \times 10^{-12}\,\mathrm{C\cdot m}$) in a uniform field $E = 5.0 \times 10^4\,\mathrm{N/C}$, the maximum torque (at $90^\circ$) is $p E = 4.0 \times 10^{-7}\,\mathrm{N\cdot m}$, half as large at $30^\circ$, and flipping from aligned to anti-aligned requires external work $2 p E = 8.0 \times 10^{-7}\,\mathrm{J}$. These match $\boldsymbol{\tau} = \boldsymbol{\mu}\times\mathbf{B}$ and $U = -\boldsymbol{\mu}\cdot\mathbf{B}$ for a magnetic dipole.

## A net force needs a nonuniform field

When the external field varies across the dipole separation $d$, the forces on $+q$ and $-q$ no longer cancel. Expanding $E(x \pm d/2) \approx E(x) \pm \frac{d}{2}\frac{dE}{dx}$ for a dipole aligned along the field gives the general dipole force $\mathbf{F} = (\mathbf{p}\cdot\nabla)\mathbf{E}$, which pulls an aligned dipole **toward the stronger field** (an anti-aligned dipole is pushed toward weaker field, but that orientation is unstable).

Near a fixed point charge $Q$ whose radial field is $E(r) = kQ/r^2$, an aligned dipole on the radial line at distance $r \gg d$ experiences

$$
F \approx p\left|\frac{dE}{dr}\right| = p\left|-\frac{2 k Q}{r^3}\right| = \frac{2 k Q p}{r^3},
$$

directed toward $Q$. For the example dipole at $r = 10\,\mathrm{cm} = 0.10\,\mathrm{m}$ from a fixed $Q = +5.0\,\mathrm{nC}$ charge, the point-dipole formula gives $F \approx 7.2 \times 10^{-7}\,\mathrm{N}$, while exact two-charge Coulomb subtraction gives

$$
F_{\mathrm{exact}} = k Q q\left[\frac{1}{(r - d/2)^2} - \frac{1}{(r + d/2)^2}\right] = 7.21 \times 10^{-7}\,\mathrm{N}.
$$

Newton's third law provides an independent cross-check: the dipole's own axial far field at $Q$ is $2kp/r^3 = 144\,\mathrm{N/C}$, exerting force $Q(2kp/r^3) = (5.0\,\mathrm{nC})(144\,\mathrm{N/C}) = 7.2 \times 10^{-7}\,\mathrm{N}$ on $Q$—equal in magnitude and opposite in direction. Attraction between a charged rod and neutral scraps rests on this same field-gradient mechanism once the external field induces or aligns dipoles.

## When is a point dipole good enough?

The point-dipole formulas retain only the leading term in $d/r$. Along the axis, the exact-to-far-field ratio is

$$
\frac{E_{\mathrm{axis,exact}}(z)}{2 k p / z^3} = \left(1 - \frac{d^2}{4 z^2}\right)^{-2},
$$

which evaluates to about $1.005$ at $z = 10d$, $1.020$ at $z = 5d$, and $1.138$ at $z = 2d$. Within a few separations of the charges, use direct two-charge superposition instead. Dielectric polarization extends this picture by averaging huge numbers of microscopic dipoles into a continuum permittivity, as treated in the dielectrics lesson.

## Common mistakes

- Pointing $\mathbf{p}$ from $+$ to $-$; by definition $\mathbf{p}$ points from the negative charge to the positive charge.
- Using a $1/r^2$ law for a dipole's far field; the leading field falls as $1/r^3$.
- Concluding that $\mathbf{E} = \mathbf{0}$ on the bisector because $V = 0$ there.
- Forgetting the factor of $2$ on the axis, or the reversed field direction ($-\hat{\mathbf{p}}$) on the bisector.
- Expecting a net translational force on a dipole in a uniform field; only a torque acts.
- Treating $U = -pE\cos\theta$ as an absolute energy; only orientation differences $\Delta U$ matter.
- Applying far-field point-dipole formulas within a few separations $d$ of the charges.

## Worked example

**Problem.** A synthetic dipole has charges $\pm 3.0\,\mathrm{nC}$ separated by $d = 2.0\,\mathrm{mm}$. Find its field on the axis $z = 3.0\,\mathrm{cm}$ from the centre, the torque on it at $\theta = 60^\circ$ in a uniform $E = 2.0 \times 10^4\,\mathrm{N/C}$ field, the external work to turn it there from alignment ($\theta = 0^\circ$), and the net force when aligned on the radial line $r = 5.0\,\mathrm{cm}$ from a $Q = +4.0\,\mathrm{nC}$ point charge.

**Steps 1–5: moment, axial field, torque, work, and gradient force.**

$$
\begin{aligned}
p &= q d = \left(3.0 \times 10^{-9}\,\mathrm{C}\right)\left(2.0 \times 10^{-3}\,\mathrm{m}\right) = 6.0 \times 10^{-12}\,\mathrm{C\cdot m}, \\
E_{\mathrm{axis}} &\approx \frac{2 k p}{z^3} = \frac{2\left(9.00 \times 10^9\right)\left(6.0 \times 10^{-12}\right)}{(0.030)^3} = 4000\,\mathrm{N/C} \quad (z = 15d), \\
\tau &= p E\sin 60^\circ = \left(6.0 \times 10^{-12}\right)\left(2.0 \times 10^4\right)\frac{\sqrt{3}}{2} = 1.04 \times 10^{-7}\,\mathrm{N\cdot m}, \\
W_{0^\circ \to 60^\circ} &= p E(\cos 0^\circ - \cos 60^\circ) = \left(1.2 \times 10^{-7}\,\mathrm{J}\right)(0.5) = 6.0 \times 10^{-8}\,\mathrm{J}, \\
F &\approx \frac{2 k Q p}{r^3} = \frac{2\left(9.00 \times 10^9\right)\left(4.0 \times 10^{-9}\right)\left(6.0 \times 10^{-12}\right)}{(0.050)^3} = 3.46 \times 10^{-6}\,\mathrm{N}.
\end{aligned}
$$

The exact two-charge axial sum gives $4009\,\mathrm{N/C}$, about $0.2\%$ higher than $4000\,\mathrm{N/C}$. The torque turns $\mathbf{p}$ toward $\mathbf{E}$, and the nonuniform force pulls the dipole toward $Q$.

**Step 6: Newton's third-law check.** The dipole's axial far field at $Q$ is $2kp/r^3 = 864\,\mathrm{N/C}$, exerting force $Q(2kp/r^3) = \left(4.0 \times 10^{-9}\,\mathrm{C}\right)(864\,\mathrm{N/C}) = 3.46 \times 10^{-6}\,\mathrm{N}$ on $Q$—equal in size and opposite in direction, confirming consistency.

## Limits of this lesson

All charges, separations, and fields are synthetic. The analysis uses point charges in vacuum, rigid dipoles, and fields that are either uniform or produced by a single fixed point charge. The general off-axis field of a dipole is stated only through the potential, and quadrupole and higher multipole terms, molecular polarizability, and the microscopic theory of dielectrics are not developed. Nothing here describes a real molecule, device, or material. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
