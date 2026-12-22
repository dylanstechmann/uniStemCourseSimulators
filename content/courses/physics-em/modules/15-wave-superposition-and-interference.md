# Wave superposition and two-source interference

An electromagnetic wave can be described by its electric and magnetic fields at each point. When two coherent waves occupy the same region, linear Maxwell's equations imply that their fields add vectorially ($\mathbf{E} = \mathbf{E}_1 + \mathbf{E}_2$). Whether their amplitudes reinforce or cancel depends on their relative phase at the observation point. This reading uses two coherent, same-frequency sources and a far-field double-slit geometry to connect path difference, phase, fringe position, and intensity.

## From path difference to phase

Let two coherent, monochromatic sources of wavelength $\lambda$ (wavenumber $k = 2\pi/\lambda$) start in phase and travel path lengths $r_1$ and $r_2$ to an observation point $P$. Defining the geometric path difference $\delta = r_2 - r_1$, the accumulated phase difference is

$$
\phi = k\,\delta = \frac{2\pi\delta}{\lambda}.
$$

If the sources themselves carry an initial phase offset $\phi_0$, the total relative phase is $\phi = 2\pi\delta/\lambda + \phi_0$. For in-phase sources ($\phi_0 = 0$) and any integer $m \in \mathbb{Z}$, constructive and destructive interference occur when

$$
\begin{aligned}
\text{Constructive (maxima)} &: \quad \phi = 2\pi m \iff \delta = m\lambda, \\
\text{Destructive (minima)} &: \quad \phi = (2m + 1)\pi \iff \delta = \left(m + \frac{1}{2}\right)\lambda.
\end{aligned}
$$

To find the combined intensity, superpose two co-polarized scalar electric-field components $E_1(t) = E_{01}\cos(\omega t)$ and $E_2(t) = E_{02}\cos(\omega t - \phi)$ using complex phasors $\tilde{E} = E_{01} + E_{02}e^{-j\phi}$. Since time-averaged intensity is proportional to $|\tilde{E}|^2$ ($I_1 \propto E_{01}^2$, $I_2 \propto E_{02}^2$),

$$
\begin{aligned}
|\tilde{E}|^2 &= \left(E_{01} + E_{02}e^{-j\phi}\right)\left(E_{01} + E_{02}e^{+j\phi}\right) = E_{01}^2 + E_{02}^2 + 2 E_{01} E_{02}\cos\phi, \\
I(\phi) &= I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\phi.
\end{aligned}
$$

The cross term $2\sqrt{I_1 I_2}\cos\phi$ carries the interference. When both sources have equal individual intensity $I_1 = I_2 = I_0$, applying the half-angle identity $1 + \cos\phi = 2\cos^2(\phi/2)$ gives

$$
I(\phi) = 2 I_0(1 + \cos\phi) = 4 I_0\cos^2\!\left(\frac{\phi}{2}\right).
$$

Peak constructive intensity reaches $4 I_0$ (four times a single source, because the field amplitude doubles), destructive minima vanish completely ($I = 0$), and averaging $\cos^2(\phi/2)$ over fringes yields $\langle I \rangle = 2 I_0 = I_1 + I_2$, conserving total energy by redistributing it from dark minima into bright maxima. Unequal amplitudes ($I_1 \ne I_2$) still interfere, with nonzero minimum intensity $\bigl(\sqrt{I_1} - \sqrt{I_2}\bigr)^2 > 0$. If the relative phase $\phi(t)$ fluctuates rapidly compared with the detector averaging time (incoherent sources), $\langle\cos\phi\rangle = 0$ and the cross term averages away, leaving $I = I_1 + I_2$.

## Fringe positions in the far field

Place two narrow openings separated by distance $d$, illuminating a flat screen at distance $L$. At screen coordinate $y$ measured from the central axis, let $\theta$ be the angle from the midpoint of the slits to $y$ ($\tan\theta = y/L$). In the far-field Fraunhofer regime ($L \gg d$), the two rays from the slits to $P$ are nearly parallel so $\delta \approx d\sin\theta$. Under the additional small-angle approximation ($|y| \ll L$, where $\sin\theta \approx \tan\theta = y/L$),

$$
\delta = r_2 - r_1 \approx d\sin\theta \approx d\tan\theta = \frac{d y}{L}.
$$

Substituting the constructive ($\delta = m\lambda$) and destructive ($\delta = (m + \frac{1}{2})\lambda$) conditions determines the bright and dark fringe coordinates and the uniform adjacent-fringe spacing $\Delta y$:

$$
\begin{aligned}
y_m^{\text{bright}} &\approx m\,\frac{\lambda L}{d}, \qquad m = 0, \pm 1, \pm 2, \dots, \\
y_{m + 1/2}^{\text{dark}} &\approx \left(m + \frac{1}{2}\right)\frac{\lambda L}{d}, \qquad m = 0, \pm 1, \pm 2, \dots, \\
\Delta y &= y_{m+1}^{\text{bright}} - y_m^{\text{bright}} \approx \frac{\lambda L}{d}.
\end{aligned}
$$

Increasing wavelength $\lambda$ or screen distance $L$ spreads the pattern; increasing slit separation $d$ compresses the fringes closer together.

For a synthetic optical example with $\lambda = 600\,\mathrm{nm} = 600 \times 10^{-9}\,\mathrm{m}$, $d = 0.30\,\mathrm{mm} = 0.30 \times 10^{-3}\,\mathrm{m}$, and $L = 2.0\,\mathrm{m}$,

$$
\begin{aligned}
\Delta y &= \frac{\lambda L}{d} = \frac{\left(600 \times 10^{-9}\,\mathrm{m}\right)(2.0\,\mathrm{m})}{0.30 \times 10^{-3}\,\mathrm{m}} = 4.0 \times 10^{-3}\,\mathrm{m} = 4.0\,\mathrm{mm}, \\
y_3^{\text{bright}} &= 3\,\Delta y = 12\,\mathrm{mm}, \qquad
y_{1/2}^{\text{dark}} = \frac{1}{2}\,\Delta y = 2.0\,\mathrm{mm}.
\end{aligned}
$$

The central maximum corresponds to order $m = 0$ ($\delta = 0$, $y_0 = 0$). Do not count the central maximum as the first nonzero-order bright fringe, and note that the first dark minimum ($m = 0$, $\delta = \lambda/2$) lies halfway between $y_0$ and $y_1$ at $2.0\,\mathrm{mm}$.

## A checkable workflow and limits

State the medium and wavelength $\lambda$, verify that the sources are coherent and note any initial source phase offset $\phi_0$, then compute path difference $\delta$ and phase $\phi$ before classifying a point as constructive, destructive, or intermediate. For screen coordinates, check both far-field ($L \gg d$) and small-angle ($|y| \ll L$) validity before applying $\Delta y \approx \lambda L/d$. Confirm that $\lambda L/d$ has dimensions of length ($\mathrm{m\cdot m/m} = \mathrm{m}$) and that larger $d$ gives narrower spacing. Always distinguish coherent field-amplitude superposition from incoherent intensity addition.

This two-source model does not derive how an antenna generates radiation, calculate a finite single-slit diffraction envelope, or treat polarization mismatch, near fields, material interfaces, dispersion, or partial coherence. It assumes monochromatic scalar waves and an ideal far-field screen. All numerical values are synthetic.

## Reference

MIT OpenCourseWare, **8.02 Physics II: Electricity and Magnetism**, Spring 2007, [class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) and [interference problem-solving note](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/resources/solving11/). The schedule places interference after the Maxwell/radiation unit; the problem-solving note identifies coherent double-slit constructive and destructive conditions and intensity. These are link-only scope references. This explanation and its problems are original and do not copy MIT material.
