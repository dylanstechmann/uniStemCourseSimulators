# Polarization States, Fresnel Reflectance, Waveplates & Jones Calculus

## Learning aims

Electromagnetic waves in free space and isotropic dielectrics are transverse vector fields: two orthogonal electric-field components can oscillate with independent amplitudes and relative phase. Controlling polarization suppresses specular glare, boosts differential interference contrast (DIC), drives electro-optic modulators, and determines reflectance at dichroic mirrors and Brewster windows. This lesson develops Fresnel $s$/$p$ reflectance, Brewster's angle, Malus's law, birefringent waveplates, normalized Jones calculus, and the depolarization boundary where Stokes–Mueller calculus becomes mandatory.

## Transverse polarization states and Malus's law

For a monochromatic plane wave propagating along $+z$, the complex electric field vector lies in the $(x, y)$ plane:

$$\mathbf{E}(z, t) = \mathrm{Re}\!\left\{\begin{pmatrix} E_{0x} e^{i\phi_x} \\ E_{0y} e^{i\phi_y} \end{pmatrix} e^{i(kz - \omega t)}\right\}.$$

The polarization state depends on the amplitude ratio $E_{0y}/E_{0x}$ and the relative phase $\Delta\phi = \phi_y - \phi_x$:
- **Linear polarization ($\Delta\phi = 0$ or $\pi$):** $\mathbf{E}$ oscillates along a fixed azimuth $\theta = \arctan(\pm E_{0y}/E_{0x})$.
- **Circular polarization ($E_{0x} = E_{0y}$ and $\Delta\phi = \pm \pi/2$):** The field tip traces a circle of constant magnitude, right-handed or left-handed depending on sign convention.
- **Elliptical polarization (general $E_{0x}, E_{0y}, \Delta\phi$):** The general coherent polarization state.

When linearly polarized light of irradiance $I_0$ passes through an ideal linear polarizer whose transmission axis makes angle $\theta$ with the incident field direction, only the projected amplitude $E_0 \cos\theta$ transmits, yielding **Malus's law**:

$$I(\theta) = I_0 \cos^2\theta.$$

Unpolarized (randomly polarized) light has time-averaged $\langle \cos^2\theta \rangle = 1/2$, so an ideal polarizer transmits $I_0 / 2$ of an unpolarized beam.

## Fresnel reflection equations and Brewster's angle

At a planar boundary between lossless dielectrics of indices $n_1$ and $n_2$ ($\mu_1 = \mu_2 = \mu_0$), electromagnetic boundary conditions separate into two decoupled linear polarizations: **$s$-polarization** (TE, electric field perpendicular to the plane of incidence) and **$p$-polarization** (TM, electric field parallel to the plane of incidence). With incidence angle $\theta_i$ and refracted angle $\theta_t$ linked by Snell's law ($n_1\sin\theta_i = n_2\sin\theta_t$), the **Fresnel amplitude reflection coefficients** are

$$r_s = \frac{n_1\cos\theta_i - n_2\cos\theta_t}{n_1\cos\theta_i + n_2\cos\theta_t}, \qquad r_p = \frac{n_2\cos\theta_i - n_1\cos\theta_t}{n_2\cos\theta_i + n_1\cos\theta_t}.$$

The intensity reflectances are $R_s = |r_s|^2$ and $R_p = |r_p|^2$, and by energy conservation in lossless media, transmittances obey $T_s = 1 - R_s$ and $T_p = 1 - R_p$.
- **Normal incidence ($\theta_i = \theta_t = 0$):** Both polarizations coincide, giving the single-surface reflectance
  $$R_0 = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2.$$
  For an uncoated air–glass interface ($n_1 = 1.00$, $n_2 = 1.50$), $R_0 = (0.5/2.5)^2 = 0.040$ ($4.0\%$ loss per surface, explaining why multi-element microscope objectives require anti-reflection coatings!).
- **Brewster's angle ($\theta_B$):** The numerator of $r_p$ vanishes when $\theta_i + \theta_t = \pi/2$ (so $\cos\theta_t = \sin\theta_i$, physically meaning the induced dipoles in medium 2 point directly along the reflected-ray direction and cannot radiate along their own axis):
  $$\tan\theta_B = \frac{n_2}{n_1}.$$
  At $\theta_i = \theta_B$, $R_p = 0$ identically, so the reflected light is $100\%$ $s$-polarized while $p$-polarized light transmits with zero reflection loss.

## Derivation: Birefringent waveplates and Jones matrix calculus

In a uniaxial birefringent crystal (such as quartz or calcite) cut with its optic axis parallel to the plate faces, rays polarized along the ordinary ($o$) and extraordinary ($e$) axes experience distinct refractive indices $n_o$ and $n_e$. Traversing physical thickness $d$ introduces a relative phase retardance

$$\Gamma = \frac{2\pi |n_e - n_o|\,d}{\lambda_0}.$$

- A **quarter-wave plate ($\lambda/4$, $\Gamma = \pi/2$)** has minimum zero-order thickness $d_{\lambda/4} = \lambda_0 / (4|n_e - n_o|)$ and converts linear polarization oriented at $45^\circ$ to its fast axis into circular polarization (and vice versa).
- A **half-wave plate ($\lambda/2$, $\Gamma = \pi$)** has $d_{\lambda/2} = \lambda_0 / (2|n_e - n_o|)$ and reflects linear polarization across its fast axis: an input polarization at angle $\alpha$ to the fast axis rotates to angle $-\alpha$ (a net rotation by $2\alpha$ relative to the fast axis, or if the plate is rotated by $\theta$ with fixed horizontal input, the output rotates by $2\theta$).

For completely polarized coherent light, normalize the complex electric-field amplitude into a $2\times 1$ **Jones vector** $\mathbf{J}$ with $\mathbf{J}^\dagger \mathbf{J} = 1$:
- Horizontal $|H\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$, vertical $|V\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, $+45^\circ$ diagonal $|D\rangle = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix}$;
- Circular states: $\mathbf{J}_{\pm} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ \pm i \end{pmatrix}$.

Optical elements act as $2\times 2$ **Jones matrices** multiplied right-to-left ($\mathbf{J}_{\mathrm{out}} = \mathbf{M}_k \cdots \mathbf{M}_1 \mathbf{J}_{\mathrm{in}}$), with transmitted intensity fraction $I_{\mathrm{out}}/I_{\mathrm{in}} = \mathbf{J}_{\mathrm{out}}^\dagger \mathbf{J}_{\mathrm{out}}$. Key Jones matrices (fast axis horizontal unless rotated by $\mathbf{R}(-\theta)\mathbf{M}\mathbf{R}(\theta)$):

$$\mathbf{P}_H = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}, \quad \mathbf{P}_V = \begin{pmatrix} 0 & 0 \\ 0 & 1 \end{pmatrix}, \quad \mathbf{W}_{\lambda/4}(0) = \begin{pmatrix} 1 & 0 \\ 0 & i \end{pmatrix}, \quad \mathbf{W}_{\lambda/2}(0) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}.$$

Rotating an element by angle $\theta$ uses the $2\times 2$ rotation matrix $\mathbf{R}(\theta) = \begin{pmatrix} \cos\theta & \sin\theta \\ -\sin\theta & \cos\theta \end{pmatrix}$ via $\mathbf{M}(\theta) = \mathbf{R}(-\theta)\mathbf{M}(0)\mathbf{R}(\theta)$. For example, a half-wave plate with fast axis at angle $\theta$ simplifies to

$$\mathbf{W}_{\lambda/2}(\theta) = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix},$$

and a linear polarizer at transmission angle $\theta$ is $\mathbf{P}(\theta) = \begin{pmatrix} \cos^2\theta & \sin\theta\cos\theta \\ \sin\theta\cos\theta & \sin^2\theta \end{pmatrix}$.

### Optical-isolator (quarter-wave double-pass) derivation

Trace a horizontal beam $|H\rangle = \begin{pmatrix} 1 \\ 0 \end{pmatrix}$ passing through a horizontal polarizer $\mathbf{P}_H$, then a quarter-wave plate oriented at $\theta = 45^\circ$, reflecting off a mirror, and passing back through the same quarter-wave plate. Forward through $\mathbf{W}_{\lambda/4}(45^\circ)$ converts $|H\rangle$ to circular polarization $\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ i \end{pmatrix}$ (up to global phase). A second pass through the same quarter-wave plate adds another $\pi/2$ retardance (total $\pi$, equivalent to a $\lambda/2$ plate at $45^\circ$), rotating $|H\rangle$ cleanly into vertical polarization $|V\rangle = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$! Upon returning to $\mathbf{P}_H$, $\mathbf{P}_H |V\rangle = \mathbf{0}$, blocking back-reflections from re-entering a laser cavity or glare from reaching a reflected-light microscope detector.

## Fully worked example

1. **Three-polarizer cascade:** Horizontally polarized light of irradiance $I_0 = 80.0\text{ W/m}^2$ passes sequentially through a polarizer at $\theta_1 = 30^\circ$ and a vertical analyzer at $\theta_2 = 90^\circ$.
   By Malus's law (or Jones multiplication $\mathbf{P}_V \mathbf{P}(30^\circ) |H\rangle$):
   - After polarizer 1: $I_1 = I_0 \cos^2(30^\circ) = 80.0 \times (3/4) = 60.0\text{ W/m}^2$, now polarized at $30^\circ$.
   - Angle between polarizer 1 and vertical analyzer is $90^\circ - 30^\circ = 60^\circ$:
     $$I_2 = I_1 \cos^2(60^\circ) = 60.0 \times \frac{1}{4} = 15.0\text{ W/m}^2.$$
   Note that removing the middle polarizer drops transmission to $0$, whereas inserting the $30^\circ$ polarizer restores $18.75\%$ transmission—a crisp consequence of vector projection.
2. **Fresnel reflectance and Brewster angle for synthetic crown glass ($n_1 = 1.00$, $n_2 = 1.52$):**
   $$\theta_B = \arctan(1.52) = 56.66^\circ\ (0.9889\text{ rad}), \qquad R_0 = \left(\frac{1.52 - 1.00}{1.52 + 1.00}\right)^2 = \left(\frac{0.52}{2.52}\right)^2 = 0.04258\ (4.26\%).$$
   At Brewster's angle ($\theta_i = 56.66^\circ$, $\theta_t = 90^\circ - 56.66^\circ = 33.34^\circ$), $R_p = 0$, while
   $$r_s = \frac{\cos(56.66^\circ) - 1.52\cos(33.34^\circ)}{\cos(56.66^\circ) + 1.52\cos(33.34^\circ)} = \frac{0.5496 - 1.2699}{0.5496 + 1.2699} = -0.3959 \implies R_s = 0.1567\ (15.7\%).$$
3. **Synthetic zero-order quartz quarter-wave plate** at $\lambda_0 = 532\text{ nm}$ with birefringence $\Delta n = |n_e - n_o| = 0.0091$:
   $$d_{\lambda/4} = \frac{532\text{ nm}}{4(0.0091)} = 14615\text{ nm} = 14.62\,\mu\text{m}.$$
   Because $14.6\,\mu\text{m}$ is too thin to polish alone, commercial zero-order waveplates cement two thicker multi-order plates with crossed axes whose thickness difference equals $d_{\lambda/4}$.

## Regimes and model breakdown

Jones calculus requires **completely coherent, fully polarized** light and strictly non-depolarizing linear elements. Whenever light is unpolarized, partially polarized, or scattered by rough biological tissue or turbid suspensions (depolarization), $2\times 2$ complex Jones vectors cannot represent the statistical mixture; one must switch to $4\times 1$ real **Stokes vectors** $(S_0, S_1, S_2, S_3)^T$ and $4\times 4$ real **Mueller matrices**. Similarly, Fresnel equations at a sharp planar dielectric break down for absorbing metals (complex index $\tilde{n} = n + i\kappa$), graded-index coatings, or curved high-NA objectives where $s$/$p$ amplitudes vary across the pupil rim. All indices and polarization setups here are synthetic teaching models and do not constitute physical laser-isolator assembly or eye-safety guidance.
