# Oscillatory rheology: storage and loss moduli of a viscoelastic gel

The package's case asks for a material characterization before a cell result is interpreted: the modulus and the viscoelastic relaxation of the gel at culture conditions. The standard way to measure both is oscillatory rheology. A small sinusoidal strain is applied to a sample at a chosen frequency, and the stress that comes back is resolved into a part in phase with the strain, which measures stored elastic energy, and a part a quarter of a cycle ahead, which measures energy lost. Repeating the test across frequencies gives the relaxation behavior of the gel without a long hold, and it shows at once whether a single "stiffness" is a fair summary. This lesson defines the storage and loss moduli, computes them for the Maxwell element and the standard linear solid used in the indentation lesson, and states what must be reported for a gel's modulus to be comparable. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the storage modulus, loss modulus, loss tangent and phase angle of a Maxwell element at a given frequency.
2. Identify the crossover frequency and relate the moduli to the relaxation time of a gel.
3. Evaluate what an oscillatory measurement shows and what must be reported with a gel modulus for a cell experiment.

## Storage and loss moduli

Apply a small sinusoidal shear strain $\varepsilon(t) = \varepsilon_0 \sin(\omega t)$ at angular frequency $\omega$ (in $\mathrm{rad/s}$). In the linear viscoelastic regime, the steady-state stress oscillates at the same frequency with amplitude $\sigma_0$ and phase lead $\delta$:

$$
\begin{aligned}
\sigma(t) &= \sigma_0 \sin(\omega t + \delta) = \sigma_0 \cos\delta\,\sin(\omega t) + \sigma_0 \sin\delta\,\cos(\omega t) \\
&= \varepsilon_0 \left[ G'(\omega)\sin(\omega t) + G''(\omega)\cos(\omega t) \right].
\end{aligned}
$$

This decomposition defines the **storage modulus** $G'(\omega)$ (in-phase, elastic energy storage), the **loss modulus** $G''(\omega)$ (quadrature, viscous energy dissipation), the **complex modulus** $G^*(\omega)$, its magnitude $|G^*(\omega)|$, and the **loss tangent** $\tan\delta$:

$$
\begin{aligned}
G'(\omega) &= \frac{\sigma_0}{\varepsilon_0}\cos\delta, \qquad G''(\omega) = \frac{\sigma_0}{\varepsilon_0}\sin\delta, \qquad G^*(\omega) = G'(\omega) + i\,G''(\omega), \\
|G^*(\omega)| &= \sqrt{\bigl(G'(\omega)\bigr)^2 + \bigl(G''(\omega)\bigr)^2} = \frac{\sigma_0}{\varepsilon_0}, \qquad \tan\delta = \frac{G''(\omega)}{G'(\omega)}.
\end{aligned}
$$

A purely elastic solid has $\delta = 0^\circ$ ($G'' = 0$), whereas a purely viscous Newtonian liquid has $\delta = 90^\circ$ ($G' = 0$). Integrating $\sigma\,d\varepsilon$ over one oscillation period $T = 2\pi/\omega$ shows directly why $G''(\omega)$ governs mechanical energy dissipated per unit volume per cycle:

$$
W_d = \oint \sigma\,d\varepsilon = \int_0^{2\pi/\omega} \sigma(t)\,\dot{\varepsilon}(t)\,dt = \pi\,G''(\omega)\,\varepsilon_0^2.
$$

The measurement is valid only in the linear viscoelastic range, with $\varepsilon_0$ small enough that $G'$ and $G''$ do not depend on strain amplitude; an amplitude (strain) sweep at fixed frequency checks this condition first.

## The Maxwell element

For a Maxwell element (shear spring $G$ in series with dashpot $\eta$, relaxation time $\tau = \eta / G$), the constitutive ODE $\dot{\sigma}/G + \sigma/\eta = \dot{\varepsilon}$ can be solved in frequency space using complex phasors $\varepsilon(t) = \varepsilon_0 e^{i\omega t}$ and $\sigma(t) = G^*(\omega)\,\varepsilon_0 e^{i\omega t}$:

$$
\left(\frac{i\omega}{G} + \frac{1}{\eta}\right)G^*(\omega) = i\omega \implies G^*(\omega) = G\,\frac{i\omega\tau}{1 + i\omega\tau} = G\,\frac{(\omega\tau)^2}{1 + (\omega\tau)^2} + i\,G\,\frac{\omega\tau}{1 + (\omega\tau)^2}.
$$

Reading off the real and imaginary parts gives the Maxwell storage modulus, loss modulus, and loss tangent:

$$
G'(\omega) = G\,\frac{(\omega\tau)^2}{1 + (\omega\tau)^2}, \qquad G''(\omega) = G\,\frac{\omega\tau}{1 + (\omega\tau)^2}, \qquad \tan\delta = \frac{G''(\omega)}{G'(\omega)} = \frac{1}{\omega\tau}.
$$

**Synthetic example:** $G = 1000\;\mathrm{Pa}$ and $\tau = 2\;\mathrm{s}$, the element of the indentation lesson.

| $\omega$ ($\mathrm{rad/s}$) | $\omega\tau$ | $G'$ ($\mathrm{Pa}$) | $G''$ ($\mathrm{Pa}$) | $\tan\delta$ |
|---:|---:|---:|---:|---:|
| 0.05 | 0.1 | 9.9 | 99.0 | 10.00 |
| 0.5 | 1 | 500.0 | 500.0 | 1.00 |
| 5 | 10 | 990.1 | 99.0 | 0.10 |

At low frequency ($\omega\tau = 0.1$) the element is mostly viscous: $G''$ is ten times $G'$ ($\tan\delta = 10.00$) and the phase angle is $\delta = \arctan(10) \approx 84.3^\circ$. At high frequency ($\omega\tau = 10$) it is mostly elastic: $G' = 990.1\;\mathrm{Pa}$, close to $G$, and $\tan\delta = \mathbf{0.10}$. The two moduli cross where $\omega\tau = 1$, giving the **crossover frequency**:

$$
\omega_c = \frac{1}{\tau} = 0.5\;\mathrm{rad/s}, \qquad G'(\omega_c) = G''(\omega_c) = \frac{G}{2} = 500\;\mathrm{Pa}, \qquad |G^*(\omega_c)| = \frac{G}{\sqrt{2}} = 707.1\;\mathrm{Pa}, \qquad \delta = 45^\circ.
$$

The crossover frequency $\omega_c = 1/\tau$ is the simplest rheological readout of a single relaxation time. A gel that relaxes slowly crosses over at a low frequency, whereas a fast-relaxing gel crosses over at a high frequency.

## Relating the shear modulus to Young's modulus

Rheometers report the shear modulus $G$, while indentation and compression report Young's modulus $E$. For a linear, isotropic, nearly incompressible material ($\nu \approx 0.5$),

$$
E = 2(1 + \nu)\,G \approx 3G,
$$

so $G = 1000\;\mathrm{Pa}$ corresponds to $E = \mathbf{3000\;\mathrm{Pa}}$. A modulus quoted without specifying whether it is $G$ or $E$, at which frequency $\omega$ and strain $\varepsilon_0$, and at which temperature and medium cannot be compared with another measurement.

## Why a cell experiment needs more than one number

Cells apply forces over seconds to hours, so the relevant moduli are those at frequencies matching cellular pulling rates. Two gels with identical $G'$ at $\omega = 1\;\mathrm{rad/s}$ but different loss tangents $\tan\delta$ dissipate energy and relax stress at different rates, so a cell experiences less sustained resistance on the more dissipative gel. For a **standard linear solid** (equilibrium spring $G_1$ in parallel with a Maxwell arm $G_2, \tau$), adding the parallel complex moduli yields

$$
G_{\mathrm{SLS}}^*(\omega) = G_1 + G_2\,\frac{i\omega\tau}{1 + i\omega\tau} \implies G'(\omega) = G_1 + G_2\,\frac{(\omega\tau)^2}{1 + (\omega\tau)^2}, \qquad G''(\omega) = G_2\,\frac{\omega\tau}{1 + (\omega\tau)^2}.
$$

With $G_1 = 400\;\mathrm{Pa}$, $G_2 = 800\;\mathrm{Pa}$, and $\tau = 2\;\mathrm{s}$, $G'$ rises from $G_1 = 400\;\mathrm{Pa}$ as $\omega \to 0$ to $G_1 + G_2 = 1200\;\mathrm{Pa}$ as $\omega \to \infty$; at $\omega = 0.5\;\mathrm{rad/s}$ ($\omega\tau = 1$), $G' = 800\;\mathrm{Pa}$ and $G'' = 400\;\mathrm{Pa}$. A redesigned experiment that varies crosslinker concentration therefore must report $G'(\omega)$ and $G''(\omega)$ across a frequency sweep in culture medium at $37\;^\circ\mathrm{C}$ with the gel swollen to equilibrium, because stiffness measured on a dry or unswollen gel is not the stiffness cells meet.

## Common mistakes

- Reporting $G'$ at one frequency as "the stiffness" without $G''$ or the frequency $\omega$.
- Measuring outside the linear viscoelastic strain range.
- Treating shear modulus $G$ and Young's modulus $E$ as the same quantity.
- Measuring a gel before it has swollen to equilibrium, or in air instead of culture medium.
- Reading a crossover frequency $\omega_c$ as a stiffness instead of an inverse relaxation time $1/\tau$.
- Ignoring that different gels can match in $G'$ while differing markedly in $\tan\delta$.

## Worked example

**Problem.** A synthetic gel behaves as a standard linear solid with $G_1 = 400\;\mathrm{Pa}$, $G_2 = 800\;\mathrm{Pa}$, and $\tau = 2\;\mathrm{s}$. Find $G'$ and $G''$ at $\omega = 0.1\;\mathrm{rad/s}$ and $\omega = 5\;\mathrm{rad/s}$, and the low- and high-frequency limits of $G'$.

**Step 1: $\omega = 0.1\;\mathrm{rad/s}$.** Here $\omega\tau = 0.2$ and $(\omega\tau)^2 = 0.04$:

$$
G'(0.1) = 400 + 800\,\frac{0.04}{1.04} = 430.8\;\mathrm{Pa}, \qquad G''(0.1) = 800\,\frac{0.2}{1.04} = 153.8\;\mathrm{Pa}.
$$

**Step 2: $\omega = 5\;\mathrm{rad/s}$.** Here $\omega\tau = 10$ and $(\omega\tau)^2 = 100$:

$$
G'(5) = 400 + 800\,\frac{100}{101} = 1192.1\;\mathrm{Pa}, \qquad G''(5) = 800\,\frac{10}{101} = 79.2\;\mathrm{Pa}.
$$

**Step 3: frequency limits.** Taking $\omega\tau \to 0$ and $\omega\tau \to \infty$:

$$
\lim_{\omega \to 0} G'(\omega) = G_1 = 400\;\mathrm{Pa}, \qquad \lim_{\omega \to \infty} G'(\omega) = G_1 + G_2 = 1200\;\mathrm{Pa}.
$$

**Step 4: reading the result.** The gel appears about three times stiffer at high frequency than at low frequency, the same factor as in the indentation lesson, so a single value of "stiffness" depends on the test frequency.

## Limits of this lesson

All numbers are synthetic. The Maxwell element and the standard linear solid are models with one relaxation time; real hydrogels and cells show distributions of times and nonlinear behavior at larger strains. Nothing here is a measurement of any real gel or cell.
