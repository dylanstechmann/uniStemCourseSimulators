# Displacement current and electromagnetic-wave energy

In a charging capacitor, current flows through the connecting wires, but charge does not cross the gap between the plates in the ideal model. The electric field in that gap changes as charge accumulates. Maxwell's correction to Ampère's law accounts for that changing field and makes the magnetic-field calculation consistent whichever surface spans the same loop. A source-free electromagnetic wave then shows how changing electric and magnetic fields carry energy through space.

## A changing electric flux closes the current balance

For any closed Amperian curve $C$ bounding an open surface $S$, the Ampère–Maxwell law relates the circulation of $\mathbf{B}$ to both conduction current and the time derivative of electric flux through $S$:

$$
\oint_C \mathbf{B} \cdot d\boldsymbol{\ell} = \mu_0 I_{\mathrm{cond}} + \mu_0 \varepsilon_0\,\frac{d\Phi_E}{dt} = \mu_0\left(I_{\mathrm{cond}} + I_D\right),
$$

where the **displacement current** $I_D$ and electric flux $\Phi_E$ are defined by

$$
I_D = \varepsilon_0\,\frac{d\Phi_E}{dt},
\qquad
\Phi_E = \iint_S \mathbf{E} \cdot d\mathbf{A}.
$$

Displacement current is a changing-field source term in Maxwell's equations, not a claim that free charge carriers physically cross a vacuum capacitor gap. The conduction current $I_{\mathrm{cond}}$ and displacement current $I_D$ can take different values on two different surfaces sharing the same boundary $C$, while their sum yields the identical circulation $\oint_C \mathbf{B} \cdot d\boldsymbol{\ell}$.

Consider an ideal parallel-plate capacitor of plate area $A$ with edge fringing neglected. When plate charge is $Q(t)$, the uniform gap electric field is $E(t) = Q(t)/(\varepsilon_0 A)$, so the electric flux through a surface cutting completely across the gap is $\Phi_E = E A = Q/\varepsilon_0$. Differentiating recovers the wire conduction current identically:

$$
I_D = \varepsilon_0\,\frac{d}{dt}\!\left(\frac{Q(t)}{\varepsilon_0}\right) = \frac{dQ}{dt} = I(t).
$$

If a loop $C$ around the lead is spanned by a flat disk piercing the wire, that surface captures $I_{\mathrm{cond}} = I$ and $I_D = 0$. If the same boundary $C$ is spanned by a bag-shaped surface passing through the capacitor gap, that surface captures $I_{\mathrm{cond}} = 0$ and $I_D = I$. Ampère's uncorrected law assigns incompatible magnetic circulations to those two surfaces; Maxwell's displacement term closes the balance.

## Magnetic field between circular plates

Suppose circular plates of radius $R$ charge at a steady current $I$, with uniform electric-field growth across the circular cross-section. For a coaxial Amperian circle of radius $r < R$ inside the gap, the enclosed fraction of displacement current scales with enclosed area:

$$
I_{D,\mathrm{enc}}(r) = I\,\frac{\pi r^2}{\pi R^2} = I\,\frac{r^2}{R^2} \qquad (r < R).
$$

Rotational symmetry makes the azimuthal magnetic field $B(r)$ constant in magnitude and tangent around the circle. Applying the Ampère–Maxwell law both inside ($r < R$) and outside ($r \ge R$, where the full displacement current $I$ is enclosed) yields

$$
\begin{aligned}
B(r)\,(2\pi r) &= \mu_0 I_{D,\mathrm{enc}}(r) = \begin{cases}
\mu_0 I\,\dfrac{r^2}{R^2}, & r < R, \\[8pt]
\mu_0 I, & r \ge R,
\end{cases} \\
B(r) &= \begin{cases}
\dfrac{\mu_0 I r}{2\pi R^2}, & r < R, \\[8pt]
\dfrac{\mu_0 I}{2\pi r}, & r \ge R.
\end{cases}
\end{aligned}
$$

For a synthetic charging capacitor with $I = 0.50\,\mathrm{mA} = 5.0 \times 10^{-4}\,\mathrm{A}$ and plate radius $R = 40\,\mathrm{mm}$, evaluating inside at $r = 20\,\mathrm{mm} = R/2$ and outside at $r = 50\,\mathrm{mm} > R$ gives

$$
\begin{aligned}
r = 20\,\mathrm{mm} &: \quad I_{D,\mathrm{enc}} = (0.50\,\mathrm{mA})\left(\frac{20}{40}\right)^2 = 0.125\,\mathrm{mA}, \\
&\quad B(20\,\mathrm{mm}) = \frac{\left(4\pi \times 10^{-7}\,\mathrm{T\cdot m/A}\right)\left(0.125 \times 10^{-3}\,\mathrm{A}\right)}{2\pi\left(20 \times 10^{-3}\,\mathrm{m}\right)} = 1.25\,\mathrm{nT}, \\
r = 50\,\mathrm{mm} &: \quad I_{D,\mathrm{enc}} = 0.50\,\mathrm{mA}, \\
&\quad B(50\,\mathrm{mm}) = \frac{\left(4\pi \times 10^{-7}\,\mathrm{T\cdot m/A}\right)\left(0.50 \times 10^{-3}\,\mathrm{A}\right)}{2\pi\left(50 \times 10^{-3}\,\mathrm{m}\right)} = 2.00\,\mathrm{nT}.
\end{aligned}
$$

The interior magnetic field grows linearly from zero at the axis to its maximum at $r = R$; outside the plates, the ideal field falls as $1/r$. This calculation assumes circular plates, uniform current density, axial symmetry, a small plate gap, and negligible fringing; it is a prescribed-current field model, not a capacitor or instrument design rule.

## Energy flow in a plane wave

In a sinusoidal electromagnetic plane wave propagating through vacuum far from its sources, $\mathbf{E}$, $\mathbf{B}$, and the propagation direction $\hat{\mathbf{k}}$ are mutually orthogonal ($\mathbf{E} \perp \mathbf{B} \perp \hat{\mathbf{k}}$). Their instantaneous magnitudes and peak amplitudes satisfy $E = c B$ and $E_0 = c B_0$, where the vacuum wave speed is $c = 1/\sqrt{\mu_0\varepsilon_0} = 3.00 \times 10^8\,\mathrm{m/s}$. The instantaneous energy flux (power per unit area) is the **Poynting vector**

$$
\mathbf{S} = \frac{1}{\mu_0}\,(\mathbf{E} \times \mathbf{B}), \qquad [\mathbf{S}] = \frac{\mathrm{W}}{\mathrm{m}^2}.
$$

Its direction $\mathbf{E} \times \mathbf{B}$ points along propagation $\hat{\mathbf{k}}$. Because the sinusoidal electric and magnetic fields oscillate in phase as $E(z,t) = E_0\cos(kz - \omega t)$ and $B(z,t) = B_0\cos(kz - \omega t)$, the instantaneous flux magnitude is $S(z,t) = \frac{E_0 B_0}{\mu_0}\cos^2(kz - \omega t)$. Integrating over one cycle $T = 2\pi/\omega$ uses $\langle\cos^2\rangle = \frac{1}{2}$:

$$
\begin{aligned}
S_{\mathrm{peak}} &= \frac{E_0 B_0}{\mu_0} = c\varepsilon_0 E_0^2, \\
\langle S \rangle &= \frac{1}{T}\int_0^T S_{\mathrm{peak}}\cos^2(kz - \omega t)\,dt = \frac{E_0 B_0}{2\mu_0} = \frac{1}{2} c\varepsilon_0 E_0^2 = \frac{E_{\mathrm{rms}}^2}{\mu_0 c}.
\end{aligned}
$$

For a synthetic wave with peak electric amplitude $E_0 = 120\,\mathrm{V/m}$,

$$
\begin{aligned}
B_0 &= \frac{E_0}{c} = \frac{120\,\mathrm{V/m}}{3.00 \times 10^8\,\mathrm{m/s}} = 4.00 \times 10^{-7}\,\mathrm{T} = 0.400\,\mu\mathrm{T}, \\
S_{\mathrm{peak}} &= \frac{E_0 B_0}{\mu_0} = \frac{(120\,\mathrm{V/m})\left(4.00 \times 10^{-7}\,\mathrm{T}\right)}{4\pi \times 10^{-7}\,\mathrm{H/m}} \approx 38.2\,\mathrm{W/m}^2, \\
\langle S \rangle &= \frac{S_{\mathrm{peak}}}{2} \approx 19.1\,\mathrm{W/m}^2.
\end{aligned}
$$

The factor of one-half comes strictly from cycle-averaging $\cos^2(kz - \omega t)$, not from material absorption or loss.

Equal electric and magnetic energy densities provide an independent check. Using $E = cB$ and $c^2 = (\mu_0\varepsilon_0)^{-1}$,

$$
\begin{aligned}
u_E &= \frac{1}{2}\varepsilon_0 E^2, \qquad u_B = \frac{B^2}{2\mu_0} = \frac{E^2}{2\mu_0 c^2} = \frac{1}{2}\varepsilon_0 E^2 = u_E, \\
u &= u_E + u_B = \varepsilon_0 E^2, \qquad S = c u.
\end{aligned}
$$

The units of $S$ are power per unit area ($\mathrm{W/m}^2$). Do not confuse electromagnetic energy flux with wire conduction current or with static energy stored in a lumped capacitor.

## A checkable workflow and limits

For a charging-capacitor magnetic field, first choose the Amperian loop $C$ and spanning surface $S$, separate $I_{\mathrm{cond}}$ from $I_D = \varepsilon_0\,d\Phi_E/dt$, compute the enclosed flux geometrically, and invoke axial symmetry before dividing by $2\pi r$. For a plane wave, verify whether the supplied electric amplitude is peak or RMS ($E_0 = \sqrt{2}\,E_{\mathrm{rms}}$), compute $B_0 = E_0/c$, and then evaluate peak and average Poynting flux while checking direction ($\mathbf{E} \times \mathbf{B}$), SI units, and the cycle-average factor of $\frac{1}{2}$.

These wave relations assume a source-free monochromatic plane wave in vacuum with no reflecting boundaries, dispersion, or absorption. Dielectrics, conductive media, standing waves, interfaces, and finite antenna radiation patterns require additional boundary conditions and models. This lesson does not design antennas or prescribe electrical equipment. All numerical values are synthetic.

The [source/reflection companion](radiating-sheet-reflection-and-standing-energy.md) develops separate original current-sheet generation and perfect-conductor standing-field models; it does not extend these traveling-wave formulas unchanged to a standing sum.

## Reference

MIT OpenCourseWare, **8.02 Physics II: Electricity and Magnetism**, Spring 2007, [class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/). Its week 12 topics include Maxwell's equations, electromagnetic radiation and energy flow after the circuit units. This is a scope comparator only; the present explanation and problems are original and do not copy MIT notes, activities or problem sets.
