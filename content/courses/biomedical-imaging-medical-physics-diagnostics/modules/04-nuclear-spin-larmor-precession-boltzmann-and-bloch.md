# Nuclear Spin Precession, Larmor Frequency, Boltzmann Polarization & Bloch Equations

## Learning aims

Unlike X-ray computed tomography, which maps electron density through ionizing photon attenuation, magnetic resonance imaging (MRI) probes the weak radiofrequency (RF) magnetic resonance of hydrogen ($^1\mathrm{H}$) atomic nuclei in water, agar, and oil phantoms without ionizing radiation. That entire modality rests on a stunningly delicate thermodynamic balance: at room temperature inside even a strong $1.50\ \mathrm{T}$ magnet, thermal agitation overwhelms nuclear Zeeman magnetic energy by five orders of magnitude, leaving only about five excess aligned protons per million! Only because liquid water packs $6.69 \times 10^{22}$ protons into every cubic centimeter does that tiny Boltzmann excess sum into a measurable macroscopic magnetization $\mathbf{M}_0$. This lesson builds the first-principles spin-physics engine of MRI: Larmor precession frequency $\nu_0 = (\gamma / 2\pi) B_0$ across low-field Halbach permanent magnets and high-field magnets, high-temperature Boltzmann spin-excess polarization and Curie scaling $M_0 \propto B_0 / T$, macroscopic Bloch equation dynamics, transformation into the Larmor rotating frame, on-resonance RF nutation flip angles $\alpha = \gamma B_1 \tau$, and off-resonance field-inhomogeneity precession.

Every spin ensemble, RF pulse duration, and magnetic field calculation in this module represents strictly a `synthetic-original` water-or-agar phantom model authored for an AI-assisted personal hobby and learning STEM project. The material is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, providing zero human imaging protocols, zero MRI clinical safety/Zone IV licensure, and zero FDA 510(k) regulatory clearance claims.

## Nuclear magnetic moments, Zeeman splitting, and Larmor precession

A single $^1\mathrm{H}$ proton possesses intrinsic spin angular momentum quantum number $I = 1/2$, carrying a magnetic dipole moment $\boldsymbol{\mu} = \gamma\,\mathbf{J}$ proportional to angular momentum $\mathbf{J}$ via the **proton gyromagnetic ratio**:

$$
\frac{\gamma}{2\pi} = 42.57748\ \mathrm{MHz/T} = 42{,}577.48\ \mathrm{kHz/T}, \qquad \gamma = 2.67522 \times 10^8\ \mathrm{rad/(s\cdot T)}.
$$

When placed in a static uniform magnetic field $\mathbf{B}_0 = B_0\hat{\mathbf{z}}$, quantum mechanics restricts the longitudinal spin projection $J_z$ to just two eigenstates: spin-up ($m = +1/2$, parallel to $\mathbf{B}_0$, lower energy $E_+ = -\frac{1}{2}\hbar\gamma B_0$) and spin-down ($m = -1/2$, antiparallel to $\mathbf{B}_0$, higher energy $E_- = +\frac{1}{2}\hbar\gamma B_0$). The **Zeeman energy gap** separating these two spin states is:

$$
\Delta E = E_- - E_+ = \hbar\gamma B_0 = h\,\nu_0, \qquad \nu_0 = \frac{\gamma}{2\pi}\,B_0, \qquad \omega_0 = \gamma B_0.
$$

Classically and in quantum expectation value (Ehrenfest's theorem), any macroscopic magnetization vector $\mathbf{M}$ tilted away from $\mathbf{B}_0$ experiences magnetic torque $\boldsymbol{\tau} = \mathbf{M} \times \mathbf{B}_0$, driving angular-momentum precession at the exact same **Larmor frequency** $\omega_0 = \gamma B_0$:

$$
\frac{d\mathbf{M}}{dt} = \gamma\,\mathbf{M} \times \mathbf{B}.
$$

Notice the enormous frequency span across MRI phantom hardware: an educational desktop Halbach permanent-magnet scanner at $B_0 = 50.0\ \mathrm{mT}$ resonates in the low-megahertz AM/shortwave band ($\nu_0 = 2.129\ \mathrm{MHz}$), a $0.500\ \mathrm{T}$ benchtop magnet resonates at $21.29\ \mathrm{MHz}$, and a $1.50\ \mathrm{T}$ superconducting magnet resonates in the VHF band at $63.87\ \mathrm{MHz}$.

## Derivation: Boltzmann spin polarization, Bloch equations & the Larmor rotating frame

In thermal equilibrium at absolute temperature $T$, the relative populations $N_+$ (low-energy parallel) and $N_-$ (high-energy antiparallel) of a large ensemble of $N = N_+ + N_-$ independent protons follow Boltzmann statistics:

$$
\frac{N_-}{N_+} = \exp\!\left(-\frac{\Delta E}{k_B T}\right) = \exp\!\left(-\frac{\hbar\gamma B_0}{k_B T}\right).
$$

Define the dimensionless **fractional spin-excess polarization** $P = (N_+ - N_-) / (N_+ + N_-)$. Substituting $N_- / N_+ = e^{-\Delta E / (k_B T)}$ gives the exact hyperbolic-tangent polarization and its **high-temperature Curie approximation** ($\Delta E \ll k_B T$, valid to better than one part in $10^{10}$ at room temperature):

$$
P = \frac{1 - e^{-\Delta E / (k_B T)}}{1 + e^{-\Delta E / (k_B T)}} = \tanh\!\left(\frac{\hbar\gamma B_0}{2 k_B T}\right) \approx \frac{\hbar\gamma B_0}{2 k_B T} = \frac{h\,\nu_0}{2 k_B T}.
$$

Summing magnetic moment $\mu_z = \frac{1}{2}\hbar\gamma$ over proton number density $\rho_H$ yields the equilibrium longitudinal magnetization $M_0$ of a water phantom:

$$
M_0 = \rho_H\,\left(\frac{\hbar\gamma}{2}\right)\,P \approx \frac{\rho_H\,\gamma^2\,\hbar^2\,B_0}{4\,k_B\,T}.
$$

Observe two foundational consequences: (1) $M_0 \propto B_0 / T$, meaning doubling static field doubles equilibrium magnetization linearly; and (2) $M_0 \propto \gamma^2$, giving $^1\mathrm{H}$ protons far higher intrinsic MRI sensitivity than lower-$\gamma$ nuclei such as $^{13}\mathrm{C}$ or $^{23}\mathrm{Na}$ even before accounting for water's vast abundance.

In real liquid and agar phantoms, spins interact weakly with fluctuating local molecular magnetic dipoles (relaxing $M_z$ back toward $M_0$ with time constant $T_1$) and dephase transversely (damping $M_x, M_y$ toward zero with time constant $T_2$). Combining magnetic torque with phenomenological relaxation yields the laboratory-frame **Bloch equations**:

$$
\frac{d\mathbf{M}}{dt} = \gamma\,\mathbf{M} \times \mathbf{B}(t) - \frac{M_x\hat{\mathbf{x}} + M_y\hat{\mathbf{y}}}{T_2} - \frac{M_z - M_0}{T_1}\,\hat{\mathbf{z}}.
$$

To tip $\mathbf{M}$ away from equilibrium, a transmit RF coil applies a circularly polarized transverse magnetic field $\mathbf{B}_1(t) = B_1\bigl(\cos(\omega_{\mathrm{rf}} t)\hat{\mathbf{x}} - \sin(\omega_{\mathrm{rf}} t)\hat{\mathbf{y}}\bigr)$ oscillating near the Larmor frequency. Solving coupled oscillations directly in the laboratory frame is tedious because $\mathbf{M}$ spirals millions of times during a single millisecond RF pulse. Instead, transform into a **rotating coordinate frame** $(x', y', z')$ spinning clockwise around $\hat{\mathbf{z}}$ at angular velocity $\boldsymbol{\Omega} = -\omega_{\mathrm{rf}}\hat{\mathbf{z}}$. By Coriolis kinematics $(d\mathbf{M}/dt)_{\mathrm{lab}} = (d\mathbf{M}/dt)_{\mathrm{rot}} + \boldsymbol{\Omega} \times \mathbf{M}$, the torque equation transforms into:

$$
\left(\frac{d\mathbf{M}}{dt}\right)_{\mathrm{rot}} = \gamma\,\mathbf{M} \times \mathbf{B}_{\mathrm{eff}} - \frac{M_{x'}\hat{\mathbf{x}}' + M_{y'}\hat{\mathbf{y}}'}{T_2} - \frac{M_{z'} - M_0}{T_1}\,\hat{\mathbf{z}}',
$$

where the **effective rotating-frame magnetic field** is:

$$
\mathbf{B}_{\mathrm{eff}} = \left(B_0 - \frac{\omega_{\mathrm{rf}}}{\gamma}\right)\hat{\mathbf{z}}' + B_1\,\hat{\mathbf{x}}'.
$$

This transformation is pure mathematical magic! Whenever the RF carrier matches exact Larmor resonance ($\omega_{\mathrm{rf}} = \omega_0 = \gamma B_0$), the entire huge static field $B_0$ cancels identically out of $\mathbf{B}_{\mathrm{eff}}$, leaving simply $\mathbf{B}_{\mathrm{eff}} = B_1\hat{\mathbf{x}}'$. For short excitation pulses ($\tau \ll T_1, T_2$), equilibrium magnetization $\mathbf{M}(0) = M_0\hat{\mathbf{z}}'$ simply rotates smoothly in the $y'$–$z'$ plane about the stationary $x'$-axis through **nutation flip angle** $\alpha$:

$$
\alpha = \gamma\,B_1\,\tau = 2\pi\left(\frac{\gamma}{2\pi}\right) B_1\,\tau, \qquad \tau_{90} = \frac{\pi}{2\gamma B_1} = \frac{1}{4\,(\gamma / 2\pi)\,B_1}.
$$

After the RF pulse turns off ($B_1 = 0$), any local static field inhomogeneity $\Delta B_0 = B_{\mathrm{local}} - B_0$ leaves a residual longitudinal effective field $\Delta B_0\hat{\mathbf{z}}'$, causing that spin isochromat to precess slowly in the rotating frame at off-resonance frequency offset:

$$
\Delta\nu = \left(\frac{\gamma}{2\pi}\right)\Delta B_0, \qquad \Delta\omega = \gamma\,\Delta B_0.
$$

This exact off-resonance rotating-frame precession underlies both static $T_2'$ inhomogeneity dephasing (Module 5) and intentional linear-gradient spatial encoding (Module 6)!

## Fully worked example

Compute five foundational proton magnetic-resonance quantities across synthetic Halbach and high-field water phantoms ($T = 300.0\ \mathrm{K}$, $h = 6.62607 \times 10^{-34}\ \mathrm{J\cdot s}$, $k_B = 1.38065 \times 10^{-23}\ \mathrm{J/K}$, $\gamma / (2\pi) = 42{,}577.48\ \mathrm{kHz/T}$):

1. **Larmor frequency in a desktop Halbach magnet ($B_0 = 0.0500\ \mathrm{T}$) vs. $0.500\ \mathrm{T}$ magnet:**
   $$
   \nu_0(50\ \mathrm{mT}) = (42{,}577.48\ \mathrm{kHz/T})(0.0500\ \mathrm{T}) = 2128.9\ \mathrm{kHz} \quad (2.129\ \mathrm{MHz}).
   $$
   At $B_0 = 0.500\ \mathrm{T}$, Larmor frequency scales tenfold to $21{,}289\ \mathrm{kHz}$ ($21.29\ \mathrm{MHz}$).

2. **Boltzmann fractional spin polarization at $B_0 = 1.50\ \mathrm{T}$ and $T = 300.0\ \mathrm{K}$:**
   First compute $\nu_0 = 42.57748 \times 1.50 = 63.8662\ \mathrm{MHz}$, giving Zeeman photon energy $h\nu_0 = (6.62607 \times 10^{-34})(63.8662 \times 10^6) = 4.2318 \times 10^{-26}\ \mathrm{J}$ against thermal energy $2 k_B T = 2(1.38065 \times 10^{-23})(300.0) = 8.2839 \times 10^{-21}\ \mathrm{J}$:
   $$
   P = \frac{4.2318 \times 10^{-26}}{8.2839 \times 10^{-21}} = 5.108 \times 10^{-6} = 5.108\ \mathrm{ppm}.
   $$
   Only $5.11$ protons per million align preferentially with the $1.50\ \mathrm{T}$ magnet!

3. **Duration of an on-resonance rectangular $90^\circ$ RF pulse ($B_1 = 10.0\ \mu\mathrm{T}$):**
   Rotating-frame nutation frequency is $(\gamma / 2\pi) B_1 = (42.57748 \times 10^6)(10.0 \times 10^{-6}) = 425.775\ \mathrm{Hz}$, requiring:
   $$
   \tau_{90} = \frac{1}{4(425.775\ \mathrm{Hz})} = 5.8717 \times 10^{-4}\ \mathrm{s} = 0.5872\ \mathrm{ms}.
   $$

4. **Flip angle for a shorter RF pulse ($B_1 = 5.00\ \mu\mathrm{T}$, $\tau = 0.400\ \mathrm{ms}$):**
   $$
   \alpha = 2\pi(42.57748 \times 10^6)(5.00 \times 10^{-6})(4.00 \times 10^{-4}) = 0.5350\ \mathrm{rad} \quad (30.66^\circ).
   $$

5. **Rotating-frame precession offset from local field inhomogeneity ($\Delta B_0 = 2.00\ \mu\mathrm{T}$):**
   $$
   \Delta\nu = (42.57748 \times 10^6\ \mathrm{Hz/T})(2.00 \times 10^{-6}\ \mathrm{T}) = 85.15\ \mathrm{Hz}.
   $$
   Within just $5.87\ \mathrm{ms}$, this off-resonance isochromat accumulates half a full rotation ($180^\circ$) of phase drift relative to on-resonance water!

## Regimes and model breakdown

Three physical boundaries define where the simple isolated-spin on-resonance Bloch model must be extended:

- **Finite-pulse off-resonance tilting:** Whenever static field offset $|\Delta B_0|$ becomes comparable to $B_1$ (common in unshimmed low-field Halbach magnets or during slice-selective gradients), $\mathbf{B}_{\mathrm{eff}}$ tilts significantly off $\hat{\mathbf{x}}'$, distorting flip angles unless shaped sinc/adiabatic RF pulses are used.
- **Radiation damping and dipole–dipole coupling in solids:** In rigid acrylic phantom walls, strong static proton-proton dipolar couplings shorten $T_2$ into tens of microseconds (invisible to ordinary millisecond MRI echoes), whereas liquid water/agar rapid molecular tumbling averages dipolar fields out (**motional narrowing**).
- **Spatial $B_1^+$ transmit inhomogeneity at high fields:** At $3\ \mathrm{T}$ and above, RF wavelength inside high-permittivity water phantoms shrinks to tens of centimeters, creating standing-wave flip-angle shading across large phantoms.

All nuclear spin calculations in this lesson use `synthetic-original` water-and-agar phantom parameters from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging protocols, zero clinical magnet safety certification, and zero FDA 510(k) device claims.
