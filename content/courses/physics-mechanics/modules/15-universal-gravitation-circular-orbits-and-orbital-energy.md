# Universal gravitation, circular orbits and orbital energy

The [circular-motion lesson](06-centrifuge-rotation-and-balance.md) required a net inward force of $mv^2/r$ for uniform circular motion and supplied it with a centrifuge rotor. Gravity can supply the same inward force on a planetary scale, which makes it a natural next application. So far this course has treated gravity as a constant downward force $mg$ near a surface. This lesson replaces that local approximation with Newton's universal law of gravitation, derives how the surface field strength $g$ follows from it, and uses it to determine the speed, period, and mechanical energy of circular orbits. It also explains why $mgh$ fails over large altitude changes, and why most of the energy needed to put an object in orbit goes into its orbital speed rather than its height. The planet, satellites and constants are synthetic teaching values.

The undergraduate [MIT OCW 8.01SC Classical Mechanics (Fall 2016)](https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/) introduces the universal law of gravitation in Week 2 (Lesson 5) and returns to it with an orbital circular-motion worked example in Week 3, alongside uniform circular motion. Its energy weeks then develop gravitational potential energy. This lesson follows that pairing within the local circular-motion week. It uses 8.01SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Apply Newton's law of universal gravitation, including the shell result, to find the gravitational force and the field strength $g$ at a distance from a spherical body.
2. Calculate the speed and period of a circular orbit from the gravitational force, apply Kepler's third law for circular orbits, and find the radius for a given period.
3. Use gravitational potential energy $U = -GMm/r$ to calculate the energy of a circular orbit, the energy to reach it, and the escape speed, and explain when $mgh$ is an adequate approximation.

## The universal law

Any two point masses $m_1$ and $m_2$ separated by distance $r$ attract each other along the line joining them with a central force of magnitude

$$
\vec{F}_{2 \leftarrow 1} = -\frac{G m_1 m_2}{r^2}\,\hat{r}_{1 \to 2}, \qquad F = \frac{G m_1 m_2}{r^2}.
$$

This course stipulates $G = 6.67 \times 10^{-11}\,\mathrm{N\cdot m^2/kg^2}$. The mutual attraction is tiny for everyday masses: two $100\,\mathrm{kg}$ spheres with centers $r = 1.0\,\mathrm{m}$ apart attract with only

$$
F = \frac{(6.67 \times 10^{-11}\,\mathrm{N\cdot m^2/kg^2})(100\,\mathrm{kg})(100\,\mathrm{kg})}{(1.0\,\mathrm{m})^2} \approx 6.7 \times 10^{-7}\,\mathrm{N}.
$$

Gravitation becomes dominant when at least one body has planetary mass.

**The shell result.** By Newton's shell theorem, a spherically symmetric mass distribution of total mass $M$ attracts any mass outside its outer radius $R$ identically to a point mass $M$ placed at its center. Distances $r$ in the inverse-square law are therefore measured from the **center** of the sphere ($r \ge R$), not from its surface.

**Surface gravity and local field strength.** Define the gravitational field magnitude $g(r) = F / m = G M / r^2$. Take a synthetic spherical planet of mass $M = 6.0 \times 10^{24}\,\mathrm{kg}$ and radius $R = 6.4 \times 10^6\,\mathrm{m}$, so its gravitational parameter is

$$
GM = (6.67 \times 10^{-11}\,\mathrm{N\cdot m^2/kg^2})(6.0 \times 10^{24}\,\mathrm{kg}) = 4.002 \times 10^{14}\,\mathrm{m^3/s^2} \approx 4.0 \times 10^{14}\,\mathrm{m^3/s^2}.
$$

At the surface ($r = R$) and at altitude $h = R$ ($r = 2R$), the local gravitational field strength evaluates to

$$
\begin{aligned}
g(R) &= \frac{GM}{R^2} = \frac{4.002 \times 10^{14}\,\mathrm{m^3/s^2}}{(6.4 \times 10^6\,\mathrm{m})^2} = 9.77\,\mathrm{m/s^2}, \\
g(2R) &= \frac{GM}{(2R)^2} = \frac{1}{4}\,g(R) = 2.44\,\mathrm{m/s^2}.
\end{aligned}
$$

The familiar constant $g$ is therefore a local surface value. Expanding $g(R + h)$ for small heights $h \ll R$ via the binomial series gives

$$
g(R + h) = \frac{GM}{R^2}\left(1 + \frac{h}{R}\right)^{-2} \approx g(R)\left(1 - \frac{2h}{R}\right),
$$

showing that $g$ drops by a fractional amount of roughly $2h/R$. For $h \ll R$, treating $mg$ as constant is an accurate local approximation.

## Circular orbits

A satellite of mass $m$ moving in a circular orbit of radius $r$ around the planet has only gravity acting radially inward. Setting the gravitational force equal to the required centripetal force $m v^2 / r$ yields the circular orbital speed $v$ and period $T = 2\pi r / v$:

$$
\begin{aligned}
\frac{G M m}{r^2} &= \frac{m v^2}{r} \implies v = \sqrt{\frac{G M}{r}}, \\
T &= \frac{2\pi r}{v} = 2\pi \sqrt{\frac{r^3}{G M}} \implies T^2 = \frac{4\pi^2}{G M}\,r^3.
\end{aligned}
$$

The satellite's mass $m$ cancels identically, so every body at orbital radius $r$ orbits at the same speed. The period–radius relation $T^2 = (4\pi^2 / GM)\,r^3$ is **Kepler's third law** for circular orbits (more generally, $r$ is replaced by the semi-major axis $a$ for elliptical orbits; this lesson treats only the circular case).

For a low synthetic orbit of radius $r = 7.0 \times 10^6\,\mathrm{m}$ (altitude $h = r - R = 600\,\mathrm{km}$ above the surface):

$$
\begin{aligned}
v &= \sqrt{\frac{4.002 \times 10^{14}\,\mathrm{m^3/s^2}}{7.0 \times 10^6\,\mathrm{m}}} = 7.56\,\mathrm{km/s}, \\
T &= \frac{2\pi r}{v} = \frac{2\pi(7.0 \times 10^6\,\mathrm{m})}{7{,}561\,\mathrm{m/s}} = 5817\,\mathrm{s} \approx 97\,\mathrm{min}.
\end{aligned}
$$

A larger orbit is slower ($v \propto r^{-1/2}$) and takes longer ($T \propto r^{3/2}$). Inverting Kepler's third law for a synthetic one-day synchronous period $T = 86{,}400\,\mathrm{s}$ gives

$$
r = \left(\frac{G M T^2}{4\pi^2}\right)^{1/3} = \left(\frac{(4.002 \times 10^{14})(86{,}400)^2}{4\pi^2}\right)^{1/3}\,\mathrm{m} = 4.23 \times 10^7\,\mathrm{m} \approx 6.6\,R.
$$

A satellite in circular orbit is in continuous free fall: gravity is the sole force, curving its trajectory around the planet. Astronauts feel weightless not because gravity vanishes, but because they and their spacecraft accelerate inward together at $g(r) = (R/r)^2 g(R) = (6.4/7.0)^2 g(R) \approx 0.84\,g(R)$ — at $600\,\mathrm{km}$ altitude, the gravitational field is still about 84% of its surface value.

## Gravitational potential energy

Because gravitational force varies as $1/r^2$, the work done over large radial displacements is not $mgh$. Setting zero potential energy at infinite separation ($U(\infty) = 0$) and integrating the conservative radial force $\vec{F}_g = -(GMm/s^2)\,\hat{r}$ from $\infty$ to $r$ gives

$$
U(r) = -\int_{\infty}^{r} \left(-\frac{G M m}{s^2}\right) ds = \left[-\frac{G M m}{s}\right]_{\infty}^{r} = -\frac{G M m}{r}.
$$

Potential energy is negative for all finite $r$ because positive external work must be supplied to separate bound masses to infinity. Between two radii $r_1$ and $r_2 = r_1 + h$, the exact potential-energy increase reduces smoothly to $mgh$ when $h \ll r_1$:

$$
\Delta U = U(r_2) - U(r_1) = G M m\left(\frac{1}{r_1} - \frac{1}{r_2}\right) = \frac{G M m\,h}{r_1(r_1 + h)} = m\,g(r_1)\,h\left(1 + \frac{h}{r_1}\right)^{-1} \approx m\,g(r_1)\,h.
$$

**Energy of a circular orbit.** Using $v^2 = GM/r$, the kinetic energy, potential energy, and total mechanical energy of a circular orbit obey the virial ratios:

$$
\begin{aligned}
K &= \frac{1}{2} m v^2 = \frac{G M m}{2r}, \qquad U = -\frac{G M m}{r}, \\
E &= K + U = \frac{G M m}{2r} - \frac{G M m}{r} = -\frac{G M m}{2r},
\end{aligned}
$$

so $K = -E$ and $U = 2E$. Because $E = -GMm/(2r)$ becomes **less negative** as $r$ increases, moving a satellite to a higher circular orbit **increases** its total energy even though its orbital speed decreases.

**Synthetic example.** Place a $m = 1{,}000\,\mathrm{kg}$ satellite from rest on the non-rotating surface ($E_i = -GMm/R$) into the $r = 7.0 \times 10^6\,\mathrm{m}$ circular orbit ($E_f = -GMm/(2r)$), neglecting air drag and planetary rotation:

$$
\begin{aligned}
\Delta E &= E_f - E_i = G M m\left(\frac{1}{R} - \frac{1}{2r}\right) = 3.39 \times 10^{10}\,\mathrm{J}, \\
\Delta U &= G M m\left(\frac{1}{R} - \frac{1}{r}\right) = 5.4 \times 10^9\,\mathrm{J}, \\
K_f &= \frac{G M m}{2r} = 2.86 \times 10^{10}\,\mathrm{J}.
\end{aligned}
$$

Only $5.4 \times 10^9\,\mathrm{J}$ goes into raising the satellite's gravitational potential energy, while $2.86 \times 10^{10}\,\mathrm{J}$ (over $84\%$ of the total) goes into orbital kinetic energy. Using the constant-field formula $m g(R) h$ for the $600\,\mathrm{km}$ climb gives $(1{,}000)(9.77)(6.0 \times 10^5) = 5.9 \times 10^9\,\mathrm{J}$ — about 9% too large even at this modest altitude.

**Escape speed.** A projectile launched from radius $R$ with zero total mechanical energy ($E = 0$) reaches $r \to \infty$ with $v \to 0$. Solving $K + U = 0$ yields

$$
\frac{1}{2} m v_{\mathrm{esc}}^2 - \frac{G M m}{R} = 0 \implies v_{\mathrm{esc}} = \sqrt{\frac{2 G M}{R}} = \sqrt{2}\,v_{\mathrm{circ}}(R) = 11.2\,\mathrm{km/s}
$$

from the synthetic planetary surface. Escape speed is $\sqrt{2}$ times the circular orbital speed at the same radius and is independent of launch direction in the absence of atmosphere and surface obstacles.

## Common mistakes

- Measuring $r$ from the planet's surface (altitude $h$) instead of from the planet's center ($r = R + h$).
- Applying $mgh$ when height changes are a noticeable fraction of the planetary radius $R$.
- Including the satellite's mass $m$ in the orbital speed $v = \sqrt{GM/r}$ or escape speed $v_{\mathrm{esc}} = \sqrt{2GM/r}$; it cancels.
- Drawing a separate "centripetal force" arrow in addition to gravity; gravity **is** the centripetal force.
- Treating negative potential energy $U < 0$ or negative bound total energy $E < 0$ as an error; the negative sign reflects $U(\infty) = 0$.
- Assuming a higher circular orbit requires less total energy because it is slower; its total energy $E = -GMm/(2r)$ is higher.
- Assuming astronauts in low orbit experience zero gravity.

## Worked example

**Problem.** A synthetic $m = 500\,\mathrm{kg}$ satellite orbits the same planet ($GM = 4.002 \times 10^{14}\,\mathrm{m^3/s^2}$, $R = 6.4 \times 10^6\,\mathrm{m}$) in a circle of radius $r = 8.0 \times 10^6\,\mathrm{m}$. Find its orbital speed, period, total orbital energy, energy required to place it there from rest on the surface, and escape speed from that orbit.

**Step 1 (orbital speed).**

$$
v = \sqrt{\frac{GM}{r}} = \sqrt{\frac{4.002 \times 10^{14}\,\mathrm{m^3/s^2}}{8.0 \times 10^6\,\mathrm{m}}} = 7.07\,\mathrm{km/s}.
$$

**Step 2 (orbital period and Kepler check).**

$$
T = \frac{2\pi r}{v} = \frac{2\pi(8.0 \times 10^6\,\mathrm{m})}{7{,}073\,\mathrm{m/s}} = 7107\,\mathrm{s} \approx 118\,\mathrm{min}.
$$

Cross-check with Kepler's third law against the $7.0 \times 10^6\,\mathrm{m}$ orbit: $(8.0 / 7.0)^{3/2} \times 5817\,\mathrm{s} = 7107\,\mathrm{s}$, matching identically.

**Step 3 (total orbital energy).**

$$
E = -\frac{G M m}{2r} = -\frac{(4.002 \times 10^{14}\,\mathrm{m^3/s^2})(500\,\mathrm{kg})}{2\,(8.0 \times 10^6\,\mathrm{m})} = -1.25 \times 10^{10}\,\mathrm{J}.
$$

**Step 4 (minimum energy to reach orbit from rest on the surface).** Neglecting planetary rotation, atmosphere, and launch-vehicle mass:

$$
\Delta E = G M m\left(\frac{1}{R} - \frac{1}{2r}\right) = (4.002 \times 10^{14})(500)\left(\frac{1}{6.4 \times 10^6} - \frac{1}{1.6 \times 10^7}\right)\,\mathrm{J} = 1.88 \times 10^{10}\,\mathrm{J}.
$$

**Step 5 (escape speed and required tangential boost from orbit).**

$$
\begin{aligned}
v_{\mathrm{esc}}(r) &= \sqrt{\frac{2 G M}{r}} = \sqrt{2}\,v = 10.0\,\mathrm{km/s}, \\
\Delta v_{\mathrm{boost}} &= v_{\mathrm{esc}}(r) - v = (\sqrt{2} - 1)\,v = 10.0 - 7.07 = 2.93\,\mathrm{km/s},
\end{aligned}
$$

so the satellite needs a further 2.93 km/s if the impulse is applied tangentially along its motion.

## Limits of this lesson

All masses, radii and constants are synthetic except the stipulated $G$. The analysis treats spherically symmetric bodies, a stationary non-rotating planet, circular orbits, no atmosphere and two bodies only. Elliptical orbits and Kepler's first and second laws in full, orbital transfers, tides, rotating frames, many-body effects and relativistic corrections are not developed. Nothing here is mission design, a launch requirement or a spacecraft specification. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
