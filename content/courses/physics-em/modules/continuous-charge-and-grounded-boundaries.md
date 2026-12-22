# Continuous charge and a grounded cylindrical boundary

The earlier Gauss-law reading treats point-source superposition and a uniform insulating sphere. A continuous nonuniform distribution requires an actual charge integral before symmetry can simplify the field. This original cylindrical example also connects potential, conductor boundaries, and two independent expressions for field energy. The geometry and charges are synthetic mathematical inputs, not tissue fields or an equipment specification.

## State the source and reference

An infinitely long insulating cylinder has radius $a$ and fixed volume charge density $\rho(r) = \rho_0 (r/a)^2$ for $r < a$. A concentric conducting sleeve has inner radius $b > a$ and is grounded ($V(b) = 0$). Assume electrostatic equilibrium, cylindrical symmetry, no external sources, and vacuum between the prescribed charge and sleeve. The insulator is not a conductor and is not generally an equipotential. All extensive quantities are reported per unit axial length so no infinite total energy appears.

The potential reference is $V(b) = 0$. A logarithmic potential for an unshielded infinite line diverges as $r \to \infty$, so it cannot be assigned zero at infinity by copying a finite point-charge convention. The grounded sleeve and absence of external fields establish a well-posed finite-energy boundary here. An isolated neutral sleeve would be a different boundary problem with an induced outer-surface charge and nonzero exterior field.

## Integrate enclosed charge before applying Gauss

A cylindrical shell of radius $s$ and thickness $ds$ has cross-sectional area $2\pi s\,ds$. Integrating $\rho(s) = \rho_0 (s/a)^2$ from the axis to radius $r < a$ yields the enclosed charge per unit length $\lambda(r)$ and total line charge $\lambda = \lambda(a)$:

$$
\begin{aligned}
\lambda(r) &= \int_0^r \rho_0\left(\frac{s}{a}\right)^2 2\pi s\,ds
= \frac{2\pi\rho_0}{a^2}\int_0^r s^3\,ds
= \frac{\pi\rho_0 r^4}{2 a^2} \qquad (r < a), \\
\lambda &= \lambda(a) = \frac{\pi\rho_0 a^2}{2},
\qquad
\frac{\lambda(r)}{\lambda} = \left(\frac{r}{a}\right)^4.
\end{aligned}
$$

At half the source radius ($r = a/2$), the cylinder encloses $(1/2)^4 = 1/16$ of the total line charge, not one quarter; the area fraction $(r/a)^2$ would apply only to uniform density, which was not stipulated.

Define the characteristic voltage scale $K = \lambda / (2\pi\varepsilon_0)$ (in volts). By cylindrical symmetry, $\mathbf{E} = E_r(r)\,\hat{\mathbf{r}}$ is purely radial and constant on a coaxial Gaussian cylinder of radius $r$ and unit length, with zero flux through the flat end caps. Gauss's law $2\pi r E_r(r) = \lambda_{\mathrm{enc}}(r)/\varepsilon_0$ then yields

$$
E_r(r) = \begin{cases}
K\,\dfrac{r^3}{a^4}, & 0 \le r < a, \\[8pt]
\dfrac{K}{r}, & a \le r < b, \\[8pt]
0, & r \ge b.
\end{cases}
$$

The interior and annular fields match continuously at $r = a$ ($E_r(a^-) = E_r(a^+) = K/a$) because no free surface sheet sits on the insulator boundary. Inside the conducting sleeve ($r \ge b$), electrostatic equilibrium requires $E_r = 0$, so a Gaussian cylinder inside the metal encloses zero net charge. The sleeve's inner surface therefore carries induced line charge $-\lambda$, corresponding to surface charge density

$$
\sigma_b = -\frac{\lambda}{2\pi b},
\qquad
\frac{\sigma_b}{\varepsilon_0} = -\frac{K}{b} = -E_r(b^-).
$$

The negative sign follows directly from Gauss's law at the conductor boundary; dropping it reverses the induced surface-charge sign.

## Recover potential by a reference integral

Integrating $E_r = -dV/dr$ inward from the grounded reference $V(b) = 0$ gives $V(r) = \int_r^b E_r(s)\,ds$. In the vacuum annulus ($a \le r \le b$) and inside the insulating core ($0 \le r < a$, splitting the integral at $s = a$),

$$
\begin{aligned}
V(r) &= \int_r^b \frac{K}{s}\,ds = K\ln\!\left(\frac{b}{r}\right) && (a \le r \le b), \\
V(r) &= \int_r^a K\,\frac{s^3}{a^4}\,ds + \int_a^b \frac{K}{s}\,ds
= K\ln\!\left(\frac{b}{a}\right) + \frac{K}{4}\left[1 - \left(\frac{r}{a}\right)^4\right] && (0 \le r < a).
\end{aligned}
$$

Both $V(r)$ and $E_r(r)$ are continuous across $r = a$, and differentiating confirms $-dV/dr = E_r(r)$ on every smooth interval. At the symmetry axis $r = 0$, $E_r(0) = 0$ while $V(0) = K\bigl[\ln(b/a) + \tfrac{1}{4}\bigr] > 0$, reinforcing that zero field does not imply zero potential.

Evaluating two separate numerical cases explicitly:

$$
\begin{aligned}
\text{Worked } (K = 12\,\mathrm{V},\; a = 0.02\,\mathrm{m},\; b = 0.06\,\mathrm{m}) &:
\quad E_r(a/2) = \frac{K}{8a} = 75\,\mathrm{V/m},
\quad V(a) = 12\ln 3 \approx 13.1833\,\mathrm{V}, \\
&\quad V(0) = V(a) + 3.0\,\mathrm{V},
\quad E_r(b^-) = 200\,\mathrm{V/m},
\quad \frac{\sigma_b}{\varepsilon_0} = -200\,\mathrm{V/m}, \\
\text{Rehearsal } (K = 10\,\mathrm{V},\; a = 0.04\,\mathrm{m},\; b = 0.08\,\mathrm{m}) &:
\quad E_r(a/2) = 31.25\,\mathrm{V/m},
\quad V(a) = 10\ln 2\,\mathrm{V}, \\
&\quad V(0) = 10\ln 2 + 2.5\,\mathrm{V},
\quad E_r(b^-) = 125\,\mathrm{V/m}.
\end{aligned}
$$

Keep both parameter sets distinct from the connected report's third case.

## Two energy calculations with different integrands

Integrating electrostatic field energy density $u_E = \frac{1}{2}\varepsilon_0 E_r^2$ over the full cross section $0 \le r \le b$ gives energy per unit length $U'$:

$$
\begin{aligned}
U' &= \int_0^b \frac{\varepsilon_0 E_r(r)^2}{2}\,2\pi r\,dr
= \pi\varepsilon_0 K^2\left(\int_0^a \frac{r^7}{a^8}\,dr + \int_a^b \frac{dr}{r}\right) \\
&= \pi\varepsilon_0 K^2\left[\frac{1}{8} + \ln\!\left(\frac{b}{a}\right)\right].
\end{aligned}
$$

The $\frac{1}{8}$ comes from integrating $r^6 \cdot r = r^7$ inside the core, while $\ln(b/a)$ comes from the annular $r^{-2}\cdot r = r^{-1}$ field energy; both terms are nonnegative for $b > a$. For the rehearsal ($b/a = 2$), the normalized energy $U'/(\pi\varepsilon_0 K^2)$ equals $\ln 2 + 1/8$.

Independently evaluating the source-potential integral $U' = \frac{1}{2}\iint \rho V\,dA$ (noting the grounded conductor's inner surface charge contributes zero because $V(b) = 0$ and $\rho_0 = 2\lambda/(\pi a^2) = 4\varepsilon_0 K/a^2$) confirms the identical energy per length:

$$
\begin{aligned}
U' &= \frac{1}{2}\int_0^a \rho(r)\,V(r)\,2\pi r\,dr
= \frac{1}{2}\int_0^a \frac{4\varepsilon_0 K r^2}{a^4}\left(K\ln\!\left(\frac{b}{a}\right) + \frac{K}{4}\left[1 - \left(\frac{r}{a}\right)^4\right]\right)2\pi r\,dr \\
&= 4\pi\varepsilon_0 K^2\left[\ln\!\left(\frac{b}{a}\right)\int_0^1 u^3\,du + \frac{1}{4}\int_0^1 \left(u^3 - u^7\right)du\right] \\
&= 4\pi\varepsilon_0 K^2\left[\frac{1}{4}\ln\!\left(\frac{b}{a}\right) + \frac{1}{4}\left(\frac{1}{4} - \frac{1}{8}\right)\right]
= \pi\varepsilon_0 K^2\left[\ln\!\left(\frac{b}{a}\right) + \frac{1}{8}\right].
\end{aligned}
$$

Replacing this weighted volume integral with $\frac{1}{2}\lambda V(0)$ or $\frac{1}{2}\lambda V(a)$ treats the entire nonuniform insulator as though all charge sat at one equipotential and gives the wrong energy. A distributed insulating charge cannot be collapsed into a single lumped capacitor terminal.

## Verification and scope

Compare symbolic integrals with numerical quadrature, differentiate $V(r)$ to check $-dV/dr = E_r(r)$, and test enclosed charge fractions, boundary continuity at $r = a$, and the induced surface sign at $r = b$. Near-axis ($r \to 0$) and large-sleeve ($b \gg a$) limits further constrain the solution. A cylindrical Gaussian surface alone does not justify this reduction for any nonsymmetric source. [MIT OCW 8.02 Spring 2007 class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) supplies link-only scope for continuous charge, potential and Gauss law. All text and parameters are original and AI-assisted. Finite-end fields, general boundary solvers, and material breakdown are outside this model; the course remains partial and unreviewed.
