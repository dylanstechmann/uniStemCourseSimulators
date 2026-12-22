# Applications of multiple integrals: mass, average value and moments of inertia

The [multiple-integrals lesson](10-multiple-integrals-and-jacobian-measures.md) set bounds from a region, changed coordinates with the Jacobian and used a density to total a quantity, as in the annulus whose average density was checked against its extremes. This lesson uses the same tools for three standard applications. The first is the total mass and center of mass of a plate or solid whose density varies. The second is the average value of a function over a region. The third is the **moment of inertia**, which measures how strongly a body resists being spun about an axis and which the [rotation lessons](../../physics-mechanics/modules/10-torque-angular-momentum-and-rolling.md) of the Mechanics course use without deriving. All densities, dimensions and masses here are synthetic.

[MIT OCW 18.02SC Multivariable Calculus (Fall 2010)](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/) gives Unit 3 Part A sessions to "Applications: Mass and Average Value" and "Applications: Moment of Inertia", and [Unit 4 Part A](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/4.-triple-integrals-and-surface-integrals-in-3-space/part-a-triple-integrals/) has "Applications and Examples" for triple integrals. The [Harvard Math 21a (Summer 2003) lecture plan](https://abel.math.harvard.edu/~knill/teaching/summer2003/syllabus.html) names double, triple and surface integrals but no applications by title. Both are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Set up and evaluate integrals for the mass, the first moments and the center of mass of a plate or solid with variable density, and for the average value of a function over a region.
2. Set up the moment of inertia $I = \iint_D d^2\,\delta\,dA$ about a stated axis, evaluate it in rectangular and polar coordinates, and apply the parallel-axis theorem.
3. Use symmetry, weighting and bounds to predict and check where a center of mass lies and which of two bodies of equal mass has the larger moment of inertia.

## Mass and center of mass

A thin planar plate occupying a region $D$ with area mass density $\delta(x, y)$ (in $\mathrm{kg/m}^2$) has total mass $M$, first moments $M_y$ (about the $y$-axis) and $M_x$ (about the $x$-axis), and **center of mass** $(\bar{x}, \bar{y})$:

$$
\begin{aligned}
M &= \iint_D \delta(x, y)\,dA, \\
M_y &= \iint_D x\,\delta(x, y)\,dA, \qquad
M_x = \iint_D y\,\delta(x, y)\,dA, \\
\bar{x} &= \frac{M_y}{M}, \qquad \bar{y} = \frac{M_x}{M}.
\end{aligned}
$$

For a three-dimensional solid $V$ with volume density $\delta(x, y, z)$, replace $dA$ by $dV$ and add $\bar{z} = \frac{1}{M}\iiint_V z\,\delta\,dV$.

Consider the rectangular plate $0 \le x \le 4\;\mathrm{m}$, $0 \le y \le 2\;\mathrm{m}$ with linearly increasing density $\delta(x, y) = 1 + x/2\;\mathrm{kg/m}^2$ (denser toward the right edge):

$$
\begin{aligned}
M &= \int_0^2 \int_0^4 \left(1 + \frac{x}{2}\right) dx\,dy
= 2 \cdot \left[x + \frac{x^2}{4}\right]_0^4 = 2 \cdot 8 = 16\;\mathrm{kg}, \\
M_y &= \int_0^2 \int_0^4 x\left(1 + \frac{x}{2}\right) dx\,dy
= 2 \left[\frac{x^2}{2} + \frac{x^3}{6}\right]_0^4
= 2\left(8 + \frac{32}{3}\right) = \frac{112}{3}\;\mathrm{kg\cdot m}, \\
\bar{x} &= \frac{112/3}{16} = \frac{7}{3} \approx 2.33\;\mathrm{m}, \qquad
\bar{y} = 1.00\;\mathrm{m}.
\end{aligned}
$$

As expected for a density increasing with $x$, $\bar{x} \approx 2.33\;\mathrm{m}$ lies to the right of the geometric midpoint $x = 2\;\mathrm{m}$, while independence of $y$ keeps $\bar{y} = 1.00\;\mathrm{m}$ at mid-height.

Two geometric checks apply to every center of mass: it must lie within the extreme coordinates of the body (here $0 \le \bar{x} \le 4$, $0 \le \bar{y} \le 2$) shifted toward the denser side, and whenever both region and density are symmetric about a line, the center of mass lies on that line.

## Average value

The average value of an integrable function $f$ over a region $D$ of positive area $A = \iint_D dA$ is

$$
\bar{f} = \frac{1}{A}\iint_D f(x, y)\,dA.
$$

For $f(x, y) = x^2 + y$ over the triangle $T = \{0 \le y \le x \le 2\}$ (whose area is $A = \tfrac{1}{2}(2)(2) = 2$),

$$
\begin{aligned}
\iint_T (x^2 + y)\,dA
&= \int_0^2 \int_0^x (x^2 + y)\,dy\,dx
= \int_0^2 \left(x^3 + \frac{x^2}{2}\right) dx
= \left[\frac{x^4}{4} + \frac{x^3}{6}\right]_0^2
= 4 + \frac{4}{3} = \frac{16}{3}, \\
\bar{f} &= \frac{16/3}{2} = \frac{8}{3} \approx 2.67.
\end{aligned}
$$

As a bound check, $\bar{f}$ must lie between the minimum and maximum of $f$ on $T$: here $0 \le f \le 6$ (min at $(0, 0)$, max at $(2, 2)$), and $2.67 \in [0, 6]$. Total mass is simply average density times area ($M = \bar{\delta}\,A$), so $\bar{x}$ and $\bar{y}$ are density-weighted averages of position.

## Moment of inertia

Each mass element $dm = \delta\,dA$ at perpendicular distance $d$ from a chosen rotation axis contributes $d^2\,dm$ to the **moment of inertia** about that axis:

$$
I = \iint_D d^2\,\delta\,dA.
$$

About the $z$-axis (perpendicular to a plate in the $xy$-plane), $d^2 = x^2 + y^2$. For the rectangular plate $0 \le x \le 4$, $0 \le y \le 2$ with $\delta = 1 + x/2$:

$$
\begin{aligned}
I_z &= \iint_D (x^2 + y^2)\left(1 + \frac{x}{2}\right) dA \\
&= 2 \int_0^4 x^2\left(1 + \frac{x}{2}\right) dx
+ \left(\int_0^4 \left(1 + \frac{x}{2}\right) dx\right)\left(\int_0^2 y^2\,dy\right) \\
&= 2\left(\frac{160}{3}\right) + 8\left(\frac{8}{3}\right) = 128\;\mathrm{kg\cdot m}^2.
\end{aligned}
$$

In polar coordinates, the Jacobian factor $r$ multiplies $d^2 = r^2$ to give $r^3\,dr\,d\theta$. For a uniform disk of radius $R$ and mass $M = \delta\pi R^2$,

$$
I = \int_0^{2\pi} \int_0^R r^2 \cdot \delta \cdot r\,dr\,d\theta
= 2\pi\delta\,\frac{R^4}{4} = \frac{1}{2}\,M R^2.
$$

Now suppose the disk's density grows linearly outward, $\delta(r) = k r$, with $k = 12\;\mathrm{kg/m}^3$ and $R = 0.5\;\mathrm{m}$:

$$
\begin{aligned}
M &= \int_0^{2\pi} \int_0^R (kr)\,r\,dr\,d\theta
= \frac{2\pi k R^3}{3} = \pi \approx 3.14\;\mathrm{kg}, \\
I &= \int_0^{2\pi} \int_0^R r^2 (kr)\,r\,dr\,d\theta
= \frac{2\pi k R^5}{5} = 0.15\pi \approx 0.471\;\mathrm{kg\cdot m}^2, \\
\frac{I}{M R^2} &= \frac{2\pi k R^5 / 5}{(2\pi k R^3 / 3) R^2} = \frac{3}{5} = 0.6.
\end{aligned}
$$

This dimensionless shape factor $0.6$ exceeds the uniform disk's $0.5$ because placing more mass toward the outer rim increases resistance to angular acceleration. For any planar disk of mass $M$ and radius $R$, $0 \le I/(MR^2) \le 1$, with the upper bound $1$ attained by a thin hoop carrying all its mass at $r = R$.

**The parallel-axis theorem.** Let an axis pass through the center of mass $(\bar{x}, \bar{y})$, and consider a parallel axis displaced by vector $(a, b)$ of squared distance $d^2 = a^2 + b^2$. Writing $(x - \bar{x} + a)^2 + (y - \bar{y} + b)^2$ and noting that the cross terms vanish by definition of center of mass ($\iint (x - \bar{x})\,\delta\,dA = 0$ and $\iint (y - \bar{y})\,\delta\,dA = 0$) gives

$$
I = I_{\mathrm{cm}} + M d^2.
$$

For the rectangular plate above, the squared distance between the $z$-axis at $(0, 0)$ and the center of mass $(7/3, 1)$ is

$$
d^2 = \bar{x}^2 + \bar{y}^2 = \frac{49}{9} + 1 = \frac{58}{9}\;\mathrm{m}^2, \qquad
I_{\mathrm{cm}} = 128 - 16\left(\frac{58}{9}\right) = \frac{224}{9} \approx 24.9\;\mathrm{kg\cdot m}^2.
$$

The moment about the center-of-mass axis is always strictly smaller than about any parallel displaced axis.

**A three-dimensional solid.** Take a solid cylinder of radius $R = 0.1\;\mathrm{m}$ and height $h = 0.4\;\mathrm{m}$ whose volume density increases with height: $\delta(z) = 1000(1 + z/0.4)\;\mathrm{kg/m}^3$. Integrating by horizontal slices gives

$$
\begin{aligned}
M &= \int_0^{0.4} 1000\left(1 + \frac{z}{0.4}\right) \pi (0.1)^2\,dz
= 1000 \cdot \pi \cdot 0.01 \cdot 0.6 \approx 18.85\;\mathrm{kg}, \\
\bar{z} &= \frac{\int_0^h z(1 + z/h)\,dz}{\int_0^h (1 + z/h)\,dz}
= \frac{h^2/2 + h^2/3}{h + h/2}
= \frac{5h}{9} \approx 0.222\;\mathrm{m}, \\
I &= \iiint_V r^2\,\delta(z)\,dV
= \left(\int_0^{2\pi}\int_0^R r^3\,dr\,d\theta\right)\left(\int_0^h \delta(z)\,dz\right)
= \frac{1}{2}\,M R^2 \approx 0.0942\;\mathrm{kg\cdot m}^2.
\end{aligned}
$$

Here $\bar{z} \approx 0.222\;\mathrm{m}$ sits above the mid-height $0.2\;\mathrm{m}$ because the top is denser, yet $I = \tfrac{1}{2}MR^2$ matches a uniform cylinder because $d^2 = r^2$ depends only on radial distance from the symmetry axis, not on $z$.

## Common mistakes

- Integrating area or volume without the density $\delta$ when computing mass.
- Dividing a first moment $M_x$ or $M_y$ by area $A$ instead of total mass $M$.
- Using linear distance $d$ instead of squared distance $d^2$ (or $x$ instead of $x^2 + y^2$) inside a moment-of-inertia integral.
- Omitting the polar Jacobian factor $r$ (changing $r^3$ to $r^2$ in a disk moment).
- Applying $I = I_{\mathrm{cm}} + M d^2$ between two axes when *neither* passes through the center of mass.
- Averaging $f$ over the wrong bounding region or forgetting to divide by area $A$.

## Worked example

**Problem.** A uniform semicircular plate of radius $R = 0.6\;\mathrm{m}$ has mass $M = 5.0\;\mathrm{kg}$ and occupies the upper half-disk $y \ge 0$, $x^2 + y^2 \le R^2$. Find $\bar{y}$, the moment of inertia $I$ about the $z$-axis through the origin, and $I_{\mathrm{cm}}$ about the parallel axis through the center of mass.

**Step 1 (density).** The semicircular area is $\pi R^2 / 2$, so

$$
\delta = \frac{2M}{\pi R^2} = \frac{10}{\pi \cdot 0.36} \approx 8.84\;\mathrm{kg/m}^2.
$$

**Step 2 (center of mass).** Reflection symmetry across the $y$-axis gives $\bar{x} = 0$. In polar coordinates ($0 \le \theta \le \pi$, $0 \le r \le R$, $y = r\sin\theta$):

$$
\begin{aligned}
M_x &= \iint_D y\,\delta\,dA
= \delta \int_0^\pi \sin\theta\,d\theta \int_0^R r^2\,dr
= \delta \cdot 2 \cdot \frac{R^3}{3}, \\
\bar{y} &= \frac{M_x}{M}
= \frac{2\delta R^3 / 3}{\delta \pi R^2 / 2}
= \frac{4R}{3\pi} = \frac{2.4}{9.42} \approx 0.255\;\mathrm{m}.
\end{aligned}
$$

**Step 3 (moment about the origin).** Integrating $r^2$ with the polar area element $r\,dr\,d\theta$:

$$
I = \delta \int_0^\pi \int_0^R r^2 \cdot r\,dr\,d\theta
= \frac{\delta \pi R^4}{4}
= \frac{1}{2}\,M R^2 = \frac{1}{2}(5.0)(0.36) = 0.90\;\mathrm{kg\cdot m}^2.
$$

A half-disk has half the mass and half the moment of a full disk of equal density, so $I/(MR^2) = 1/2$ is identical.

**Step 4 (parallel-axis transfer to center of mass).** The center of mass $(0, \bar{y})$ sits a distance $\bar{y} \approx 0.2546\;\mathrm{m}$ from the origin axis, so

$$
I_{\mathrm{cm}} = I - M\bar{y}^2
= 0.90 - 5.0\,(0.2546)^2
= 0.90 - 0.324 = 0.576\;\mathrm{kg\cdot m}^2.
$$

**Step 5 (checks).** The center of mass lies on the $y$-axis inside the plate and below the mid-height $R/2 = 0.3\;\mathrm{m}$, because the semicircle is wider near its base $y = 0$ than near its apex $y = R$. Likewise $I_{\mathrm{cm}} = 0.576 < 0.90 = I$, as required whenever $M\bar{y}^2 > 0$.

## Limits of this lesson

All densities, plates, solids and masses are synthetic mathematical models. The treatment covers thin plates and solids with a stated density, and moments about axes whose distance formula is given. The full inertia tensor, products of inertia, principal axes and gravitational attraction between extended bodies are not developed. Nothing here is a design value for any real object. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
