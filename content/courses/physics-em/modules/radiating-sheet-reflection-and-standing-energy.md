# A radiating sheet, reflection and standing-field energy

The plane-wave reading describes energy carried far from a source but does not supply a source boundary. The interference reading superposes fields but does not impose a conducting interface. Two separate ideal models now make those boundaries explicit: a prescribed current sheet emitting in both directions, and an incident wave reflected by a perfect conductor. These original mathematical cases are not an antenna design or an equipment procedure.

Use a single internally consistent set of stipulated teaching constants throughout this module:

$$
\mu_0 = 4\pi \times 10^{-7}\,\mathrm{H/m},
\qquad
c = 3.00 \times 10^8\,\mathrm{m/s},
\qquad
\varepsilon_0 = \frac{1}{\mu_0 c^2},
\qquad
Z_0 = \mu_0 c = 120\pi\,\Omega.
$$

The wave speed $c$ is rounded; the derived constants $\varepsilon_0$ and free-space impedance $Z_0 = \sqrt{\mu_0/\varepsilon_0}$ stay exact relative to $\mu_0$ and $c$. Earlier lessons may stipulate their own rounded constants, so never silently mix inconsistent constants inside one numerical ledger.

## Prescribe a source and outgoing-wave condition

An infinite planar current sheet at $z = 0$ carries prescribed surface current density $\mathbf{K}(t) = K_0\cos(\omega t)\,\hat{\mathbf{x}}$ (in $\mathrm{A/m}$), with identical vacuum on both sides ($z > 0$ and $z < 0$) and purely outgoing plane waves radiating away from the sheet. Continuity of tangential electric field across $z = 0$, the Ampère–Maxwell surface-current jump condition $\hat{\mathbf{z}} \times (\mathbf{H}_+ - \mathbf{H}_-) = \mathbf{K}$, and the outgoing plane-wave impedance relations ($H_y = +E_x/Z_0$ for $z > 0$, $H_y = -E_x/Z_0$ for $z < 0$) determine the emitted field uniquely:

$$
\begin{aligned}
E_x(0^+, t) &= E_x(0^-, t) \equiv E_x(0, t), \\
\hat{\mathbf{z}} \times (H_{y,+} - H_{y,-})\,\hat{\mathbf{y}} &= -(H_{y,+} - H_{y,-})\,\hat{\mathbf{x}} = K(t)\,\hat{\mathbf{x}}
\implies -\frac{2 E_x(0, t)}{Z_0} = K(t), \\
E_x(z, t) &= -\frac{Z_0 K_0}{2}\cos\!\left[\omega\!\left(t - \frac{|z|}{c}\right)\right],
\qquad
B_y(z, t) = -\operatorname{sgn}(z)\,\frac{\mu_0 K_0}{2}\cos\!\left[\omega\!\left(t - \frac{|z|}{c}\right)\right].
\end{aligned}
$$

The minus sign on $E_x$ and opposite signs of $B_y$ on the two sides follow directly from the surface-current reference and outgoing radiation condition. At any observation plane $z$, the waveform evaluates the source at the **retarded time** $t_{\mathrm{ret}} = t - |z|/c$, never instantaneously at $t$.

Because the sheet is infinite in area, report electromagnetic power per unit area rather than an infinite total power or a finite antenna gain pattern. No claim is made about how a physical material could sustain a coherent prescribed sheet current across an unbounded plane.

## Close the source and outward-energy ledger

The radiated electric-field amplitude is $E_0 = Z_0 K_0 / 2$. Computing the cycle-averaged outward Poynting flux on each side and comparing with the time-averaged electromagnetic work rate supplied by the source sheet ($-\langle \mathbf{E}(0,t)\cdot\mathbf{K}(t)\rangle$) closes the two-sided power ledger exactly:

$$
\begin{aligned}
I_{\mathrm{one}} &= \langle |\mathbf{S}_\pm| \rangle = \frac{E_0^2}{2 Z_0} = \frac{Z_0 K_0^2}{8}, \\
I_{\mathrm{total}} &= I_+ + I_- = 2 I_{\mathrm{one}} = \frac{Z_0 K_0^2}{4}, \\
P_{\mathrm{source}} &= -\langle \mathbf{E}(0,t)\cdot\mathbf{K}(t) \rangle
= \left\langle \frac{Z_0 K_0^2}{2}\cos^2(\omega t) \right\rangle
= \frac{Z_0 K_0^2}{4} = I_{\mathrm{total}}.
\end{aligned}
$$

The two outward Poynting vectors $\mathbf{S}_+ = +I_{\mathrm{one}}\,\hat{\mathbf{z}}$ and $\mathbf{S}_- = -I_{\mathrm{one}}\,\hat{\mathbf{z}}$ point in opposite coordinate directions, yet each has positive dot product with its outward boundary normal ($\pm\hat{\mathbf{z}}$). Adding $\mathbf{S}_+ + \mathbf{S}_- = \mathbf{0}$ without outward normals would confuse net vector symmetry with total radiated flux leaving a control box around $z = 0$. A microscopic carrier model could also include kinetic-energy storage inside the sheet; a prescribed current $\mathbf{K}(t)$ represents only the electromagnetic transfer ledger.

Evaluating both the worked sheet ($K_0 = 0.02\,\mathrm{A/m}$) and the rehearsal sheet ($K_0 = 0.01\,\mathrm{A/m}$), together with $\omega = 10^8\,\mathrm{rad/s}$ at distance $|z| = 30\,\mathrm{m}$:

$$
\begin{aligned}
K_0 = 0.02\,\mathrm{A/m} &: \quad E_0 = 1.2\pi\,\mathrm{V/m}, \quad I_{\mathrm{one}} = 0.006\pi\,\mathrm{W/m}^2, \quad I_{\mathrm{total}} = 0.012\pi\,\mathrm{W/m}^2, \\
K_0 = 0.01\,\mathrm{A/m} &: \quad E_0 = 0.6\pi\,\mathrm{V/m}, \quad I_{\mathrm{one}} = 0.0015\pi\,\mathrm{W/m}^2, \quad I_{\mathrm{total}} = 0.003\pi\,\mathrm{W/m}^2, \\
\lambda &= \frac{2\pi c}{\omega} = \frac{2\pi\left(3.00 \times 10^8\,\mathrm{m/s}\right)}{10^8\,\mathrm{rad/s}} = 6\pi\,\mathrm{m},
\qquad
\Delta t = \frac{30\,\mathrm{m}}{3.00 \times 10^8\,\mathrm{m/s}} = 0.1\,\mu\mathrm{s}.
\end{aligned}
$$

## A separate conducting-boundary problem

Now remove the radiating sheet. An incident plane wave travels in vacuum ($z < 0$) toward a perfect electrical conductor at $z = 0$: $E_{x,\mathrm{inc}} = E_0\cos(kz - \omega t)$ and $B_{y,\mathrm{inc}} = (E_0/c)\cos(kz - \omega t)$. To satisfy the perfect-conductor boundary condition $E_x(0, t) = 0$ for all $t$, the reflected wave has $E_{x,\mathrm{ref}} = -E_0\cos(kz + \omega t)$ and, because its propagation reverses ($-\hat{\mathbf{z}}$), $B_{y,\mathrm{ref}} = +(E_0/c)\cos(kz + \omega t)$. Summing incident and reflected waves via product-to-sum identities gives the standing wave:

$$
\begin{aligned}
E_x(z, t) &= E_0\bigl[\cos(kz - \omega t) - \cos(kz + \omega t)\bigr] = 2 E_0\sin(kz)\sin(\omega t), \\
B_y(z, t) &= \frac{E_0}{c}\bigl[\cos(kz - \omega t) + \cos(kz + \omega t)\bigr] = \frac{2 E_0}{c}\cos(kz)\cos(\omega t).
\end{aligned}
$$

The conducting wall $z = 0$ is an electric-field node ($E_x = 0$) and a magnetic-field antinode ($|B_y|_{\max} = 2E_0/c$). Electric and magnetic maxima occur shifted by a quarter wavelength in space and a quarter period in time, so the traveling-wave point-by-point identity $E = c B$ does **not** hold for the standing fields.

Evaluating the standing-wave cycle-averaged Poynting flux, cycle-averaged total energy density, and radiation pressure on the ideal mirror yields

$$
\begin{aligned}
\langle S_z \rangle &= \frac{1}{\mu_0}\langle E_x B_y \rangle
= \frac{4 E_0^2}{\mu_0 c}\sin(kz)\cos(kz)\,\langle \sin(\omega t)\cos(\omega t) \rangle = 0, \\
\langle u \rangle &= \frac{1}{2}\varepsilon_0\langle E_x^2 \rangle + \frac{1}{2\mu_0}\langle B_y^2 \rangle
= \varepsilon_0 E_0^2\sin^2(kz) + \varepsilon_0 E_0^2\cos^2(kz) = \varepsilon_0 E_0^2, \\
I_{\mathrm{incident}} &= \frac{E_0^2}{2 Z_0}, \qquad P_{\mathrm{rad}} = \frac{2 I_{\mathrm{incident}}}{c} = \varepsilon_0 E_0^2.
\end{aligned}
$$

Zero time-averaged energy transport ($\langle S_z \rangle = 0$) coexists with a spatially uniform, nonzero average energy density $\langle u \rangle = \varepsilon_0 E_0^2$. Reflection also reverses wave momentum, exerting radiation pressure $P_{\mathrm{rad}} = 2 I_{\mathrm{incident}}/c$ without net energy absorption by the perfect conductor.

For the rehearsal incident amplitude $E_0 = 6\,\mathrm{V/m}$:

$$
\begin{aligned}
B_{\mathrm{wall}} &= \frac{2 E_0}{c} = \frac{12}{3.00 \times 10^8} = 40\,\mathrm{nT},
\qquad
E_{\mathrm{antinode}} = 2 E_0 = 12\,\mathrm{V/m}, \\
I_{\mathrm{incident}} &= \frac{36}{2(120\pi)} = \frac{0.15}{\pi}\,\mathrm{W/m}^2,
\qquad
P_{\mathrm{rad}} = \frac{1}{\pi}\,\mathrm{nPa},
\qquad
\langle u \rangle = \frac{1}{\pi}\,\mathrm{nJ/m}^3.
\end{aligned}
$$

Pressure and energy density share SI dimensions ($\mathrm{N/m}^2 = \mathrm{J/m}^3$); their exact numerical equality here follows specifically from normal-incidence perfect reflection.

## Independent checks and limits

Verify the sheet's magnetic jump sign, evaluate both outward fluxes with outward normals, and integrate source work and wave flux over a cycle. For reflection, check $E_x(0,t) = 0$, Maxwell's curl equations in vacuum, local electric and magnetic energy densities, and $\langle S_z \rangle = 0$. Always superpose fields rather than adding intensities alone. The [MIT OCW 8.02 Spring 2007 class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) and [Chapter 13 scope](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/resources/chapte13em_waves/) include source generation, standing waves and conducting reflection. They are link-only references; no text, figure, problem or animation is imported. All cases are original and AI-assisted. Finite antenna patterns, diffraction, lossy interfaces, and material response remain deferred; the course stays partial and unreviewed.
