# Distributed Transmission Lines, Telegrapher's Equations, Characteristic Impedance & Phase Velocity

## Learning aims

In introductory circuit analysis (`circuits-2`), every copper wire connecting a voltage source to a load resistor is treated as an equipotential node carrying identical instantaneous current from end to end. That lumped-element idealization works cleanly at audio frequencies ($1\ \mathrm{kHz}$, wavelength $\lambda \approx 300\ \mathrm{km}$) and low-speed digital clocks where board dimensions span less than a millionth of a wavelength. Raise the signal frequency to $1.00\ \mathrm{GHz}$ ($1{,}000{,}000\ \mathrm{kHz}$) on a coaxial jumper cable whose guided phase velocity is $v_p = 200{,}000\ \mathrm{km/s}$: the guided wavelength shrinks to $\lambda_g = 20\ \mathrm{cm}$! A single $1.00\ \mathrm{m}$ bench cable now spans **five full electromagnetic wavelengths**. At any frozen instant, the voltage at one centimeter along the coax may be at a positive crest while ten centimeters away it sits at a negative trough, and the current entering the source connector does not equal the current leaving the load connector! This opening module builds distributed transmission-line theory rigorously above foundational electromagnetism (`physics-em`) and AC phasor circuits (`circuits-2`): deriving the coupled **telegrapher's equations** from infinitesimal per-unit-length $R', L', G', C'$ circuit elements, solving for complex **propagation constant** ($\gamma = \alpha + j\beta$), **characteristic impedance** ($Z_0$), and **TEM phase velocity** ($v_p$), proving the **Heaviside distortionless condition** ($R'/L' = G'/C'$), and applying the **low-loss perturbation approximation** to separate conductor ohmic attenuation from dielectric loss across coaxial and twisted-pair RF interconnects.

## Lumped-versus-distributed boundary and physical per-unit-length parameters

The physical crossover between lumped circuit theory and distributed transmission-line theory is governed by the dimensionless **electrical length** $\ell / \lambda_g$. As a practical engineering threshold, whenever a conductor's physical length $\ell$ exceeds roughly $\lambda_g / 10$ (or for digital pulses, whenever one-way flight delay $\tau_d = \ell / v_p$ exceeds roughly $1/6$ of the pulse rise time $t_r$), spatial phase variation and finite electromagnetic propagation delay can no longer be ignored. Between two parallel conductors separated by a dielectric medium (such as a coaxial cable, twin-lead ribbon, or embedded stripline), Maxwell's equations support a **Transverse Electromagnetic (TEM)** wave whose electric and magnetic fields lie purely perpendicular to the propagation axis $z$.

Slice a uniform two-conductor line into infinitesimal segments of length $\Delta z \ll \lambda_g$. Because each $\Delta z$ slice is electrically tiny, ordinary Kirchhoff laws apply locally to four distributed cross-sectional parameters defined per unit length:

1. **Series resistance per unit length $R'$ ($\Omega/\mathrm{m}$):** Ohmic resistance of both signal and return conductors, rising with $\sqrt{f}$ at RF frequencies due to the electromagnetic skin effect (Module 6).
2. **Series inductance per unit length $L'$ ($\mathrm{H/m} = \Omega\cdot\mathrm{s/m}$):** Magnetic flux linkage per unit current stored between the forward and return conductors (plus small internal conductor inductance).
3. **Shunt conductance per unit length $G'$ ($\mathrm{S/m} = (\Omega\cdot\mathrm{m})^{-1}$):** Dielectric leakage and polarization dissipation current flowing transversely across the insulating dielectric ($\omega \varepsilon''$ loss tangent).
4. **Shunt capacitance per unit length $C'$ ($\mathrm{F/m} = \mathrm{s}/(\Omega\cdot\mathrm{m})$):** Electric charge stored per unit voltage between the two conductors across the dielectric of permittivity $\varepsilon = \varepsilon_r \varepsilon_0$.

Crucially, $R', L', G', C'$ depend **exclusively on cross-sectional geometry and material properties**—never on total cable length $\ell$. For any uniform non-magnetic TEM transmission line embedded in a homogeneous dielectric of permittivity $\varepsilon = \varepsilon_r \varepsilon_0$ and permeability $\mu = \mu_0$, Maxwell's boundary-value solution guarantees an exact cross-sectional product invariant independent of conductor shape:

$$
L'\,C' = \mu_0\,\varepsilon_0\,\varepsilon_r = \frac{\varepsilon_r}{c^2}, \qquad v_p = \frac{1}{\sqrt{L'\,C'}} = \frac{c}{\sqrt{\varepsilon_r}},
$$

where $c = 2.99792458 \times 10^8\ \mathrm{m/s}$ is the vacuum speed of light. For a standard coaxial cable with inner conductor radius $a$ and outer shield inner radius $b$, $L' = \frac{\mu_0}{2\pi}\ln(b/a)$ and $C' = \frac{2\pi\varepsilon_0\varepsilon_r}{\ln(b/a)}$, directly yielding $Z_0 = \frac{1}{2\pi}\sqrt{\frac{\mu_0}{\varepsilon_0\varepsilon_r}}\ln(b/a) \approx \frac{59.96}{\sqrt{\varepsilon_r}}\ln(b/a)\ \Omega$. That geometric trade-off explains why $50\ \Omega$ became the universal RF compromise between $30\ \Omega$ (maximum coaxial breakdown power handling) and $77\ \Omega$ (minimum air-filled coaxial attenuation)!

| Representative TEM cable type | Dielectric $\varepsilon_r$ | Typical $Z_0$ ($\Omega$) | $v_p$ ($\mathrm{km/s}$) | Velocity factor $v_p/c$ | Guided $\lambda_g$ at $1.00\ \mathrm{GHz}$ |
|---|---:|---:|---:|---:|---:|
| Air-spaced precision airline | $1.00$ | $50.0$ | $299{,}792$ | $1.000$ | $299.8\ \mathrm{mm}$ |
| Solid PTFE (Teflon) coax | $2.25$ | $50.0$ | $199{,}862$ | $0.667$ | $199.9\ \mathrm{mm}$ |
| Solid polyethylene RG-59 video | $2.25$ | $75.0$ | $199{,}862$ | $0.667$ | $199.9\ \mathrm{mm}$ |
| Foam-dielectric low-loss coax | $1.44$ | $50.0$ | $249{,}827$ | $0.833$ | $249.8\ \mathrm{mm}$ |

## Derivation: telegrapher's equations, propagation constant, distortionless condition, and low-loss attenuation

### 1. Time-domain and frequency-domain telegrapher's equations

Apply Kirchhoff's voltage law around a differential segment $[z, z + \Delta z]$ containing series impedance $(R' + L'\partial/\partial t)\Delta z$ and Kirchhoff's current law at the shunt node containing admittance $(G' + C'\partial/\partial t)\Delta z$:

$$
v(z + \Delta z, t) - v(z, t) = -R'\,\Delta z\,i(z, t) - L'\,\Delta z\,\frac{\partial i(z, t)}{\partial t},
$$

$$
i(z + \Delta z, t) - i(z, t) = -G'\,\Delta z\,v(z + \Delta z, t) - C'\,\Delta z\,\frac{\partial v(z + \Delta z, t)}{\partial t}.
$$

Dividing both equations by $\Delta z$ and taking the limit $\Delta z \to 0$ yields the coupled **time-domain telegrapher's equations**. Converting to sinusoidal steady-state phasors $v(z, t) = \operatorname{Re}\{V(z) e^{j\omega t}\}$ and $i(z, t) = \operatorname{Re}\{I(z) e^{j\omega t}\}$ ($\partial/\partial t \to j\omega$) gives the linear ordinary differential system:

$$
\frac{dV(z)}{dz} = -(R' + j\omega L')\,I(z), \qquad \frac{dI(z)}{dz} = -(G' + j\omega C')\,V(z).
$$

Differentiating the first equation with respect to $z$ and substituting the second eliminates $I(z)$ to produce the one-dimensional complex **Helmholtz wave equation**:

$$
\frac{d^2 V(z)}{dz^2} - \gamma^2\,V(z) = 0, \qquad \gamma \equiv \alpha + j\beta = \sqrt{(R' + j\omega L')(G' + j\omega C')}.
$$

Its general solution is the superposition of a forward ($+z$) and backward ($-z$) traveling wave:

$$
V(z) = V_0^+\,e^{-\gamma z} + V_0^-\,e^{+\gamma z}, \qquad I(z) = \frac{V_0^+}{Z_0}\,e^{-\gamma z} - \frac{V_0^-}{Z_0}\,e^{+\gamma z},
$$

where substituting $V(z)$ back into $dV/dz = -(R' + j\omega L')I(z)$ defines the complex **characteristic impedance** $Z_0$:

$$
Z_0 = \frac{V_0^+}{I_0^+} = -\frac{V_0^-}{I_0^-} = \sqrt{\frac{R' + j\omega L'}{G' + j\omega C'}}.
$$

Pause to appreciate the minus sign on the backward current wave: a wave traveling in the $-z$ direction carries voltage $V^-$ and current flowing toward $-z$, so its $+z$-directed current component is $-V^- / Z_0$. Furthermore, $Z_0$ is NOT a dissipative resistor—it is the ratio of transverse electric to magnetic wave amplitudes on an infinitely long (or matched) line. Doubling cable length never alters $Z_0$.

### 2. Lossless limit and Heaviside's distortionless condition

In an ideal lossless line ($R' = G' = 0$), attenuation vanishes ($\alpha = 0$), phase constant becomes strictly linear in frequency ($\beta = \omega\sqrt{L'C'}$), phase velocity $v_p = \omega / \beta = 1/\sqrt{L'C'}$ is constant across all frequencies, and characteristic impedance simplifies to a purely real resistance $Z_0 = \sqrt{L'/C'}$.

In real cables with nonzero loss ($R' > 0, G' > 0$), $\beta(\omega)$ is generally nonlinear in $\omega$, meaning different Fourier harmonics travel at slightly different phase speeds—smearing sharp RF/digital pulses via **group-velocity dispersion**. Oliver Heaviside proved that factoring $\gamma$ cleanly eliminates phase distortion whenever the conductor and dielectric loss ratios balance identically:

$$
\frac{R'}{L'} = \frac{G'}{C'} \implies \gamma = \sqrt{L'C'}\left(\frac{R'}{L'} + j\omega\right) = \underbrace{R'\sqrt{\frac{C'}{L'}}}_{\alpha\text{ (const)}} + j\underbrace{\omega\sqrt{L'C'}}_{\beta\propto\omega}, \qquad Z_0 = \sqrt{\frac{L'}{C'}}.
$$

Under Heaviside's distortionless condition, $Z_0$ remains purely real and $v_p = 1/\sqrt{L'C'}$ becomes strictly independent of frequency, so waveforms attenuate uniformly without pulse-shape distortion!

### 3. Low-loss RF perturbation approximation

Practical RF coaxial cables and PCB traces operate well into the **low-loss regime** where inductive reactance swamps series resistance ($R' \ll \omega L'$) and capacitive susceptance swamps dielectric conductance ($G' \ll \omega C'$). Factoring out $j\omega\sqrt{L'C'}$ and applying the binomial expansion $\sqrt{1 + \epsilon} \approx 1 + \epsilon/2$ to first order yields:

$$
\gamma = j\omega\sqrt{L'C'}\,\sqrt{\left(1 - j\frac{R'}{\omega L'}\right)\left(1 - j\frac{G'}{\omega C'}\right)} \approx j\omega\sqrt{L'C'}\left[1 - \frac{j}{2}\left(\frac{R'}{\omega L'} + \frac{G'}{\omega C'}\right)\right].
$$

Separating real and imaginary parts recovers the classic low-loss attenuation and phase formulas:

$$
\alpha \approx \frac{1}{2}\left(\frac{R'}{Z_0} + G'\,Z_0\right) \quad (\mathrm{m^{-1}} = \mathrm{Np/m}), \qquad \beta \approx \omega\sqrt{L'C'} = \frac{2\pi\,f}{v_p} \quad (\mathrm{rad/m}),
$$

with $Z_0 \approx \sqrt{L'/C'}$. Notice how cleanly $\alpha$ splits into additive conductor attenuation $\alpha_c = R'/(2Z_0)$ and dielectric attenuation $\alpha_d = G'Z_0/2$! Converting Nepers per meter ($\mathrm{Np/m}$, written as `1/m` in SI base dimensions) to decibels per meter uses the voltage/power factor $20\log_{10}(e) = 8.6859\ \mathrm{dB/Np}$: since wave power decays as $|V(z)|^2 \propto e^{-2\alpha z}$, a one-way attenuation of $\alpha = 0.1220\ \mathrm{m^{-1}}$ corresponds to $8.6859 \times 0.1220 = 1.060\ \mathrm{dB/m}$.

## Fully worked example

Analyze two benchtop coaxial cables and a PTFE synchronization feedline using exact SI units ($c = 2.99792458 \times 10^8\ \mathrm{m/s}$).

1. **Lossless $50\ \Omega$ instrumentation coax ($L' = 250\ \mathrm{nH/m} = 2.50 \times 10^{-7}\ \Omega\cdot\mathrm{s/m}$, $C' = 100\ \mathrm{pF/m} = 1.00 \times 10^{-10}\ \mathrm{s}/(\Omega\cdot\mathrm{m})$):**
   - Characteristic impedance:

$$
Z_0 = \sqrt{\frac{L'}{C'}} = \sqrt{\frac{2.50 \times 10^{-7}}{1.00 \times 10^{-10}}} = \sqrt{2500} = 50.0\ \Omega.
$$

   - *(Comparison check for a $75\ \Omega$ video coax with $L' = 450\ \mathrm{nH/m}$ and $C' = 80.0\ \mathrm{pF/m}$: $Z_0 = \sqrt{450 / 0.080} = \sqrt{5625} = 75.0\ \Omega$.)*
   - TEM phase velocity:

$$
v_p = \frac{1}{\sqrt{L'\,C'}} = \frac{1}{\sqrt{(2.50 \times 10^{-7})(1.00 \times 10^{-10})}} = \frac{1}{5.00 \times 10^{-9}} = 2.00 \times 10^8\ \mathrm{m/s} = 200{,}000\ \mathrm{km/s}.
$$

   - Phase constant and guided wavelength at $f = 1{,}000{,}000\ \mathrm{kHz}$ ($1.00\ \mathrm{GHz}$):

$$
\beta = \frac{2\pi\,f}{v_p} = \frac{2\pi\,(1.00 \times 10^9)}{2.00 \times 10^8} = 10\pi = 31.42\ \mathrm{rad/m}, \qquad \lambda_g = \frac{v_p}{f} = 0.200\ \mathrm{m} = 200.0\ \mathrm{mm}.
$$

2. **Low-loss attenuation perturbation ($R' = 12.0\ \Omega/\mathrm{m}$, $G' = 8.00 \times 10^{-5}\ (\Omega\cdot\mathrm{m})^{-1}$, $Z_0 = 50.0\ \Omega$):**
   - Check low-loss validity at $1.00\ \mathrm{GHz}$: $\omega L' = 2\pi(10^9)(2.50 \times 10^{-7}) = 1571\ \Omega/\mathrm{m} \gg 12.0\ \Omega/\mathrm{m}$, and $\omega C' = 0.628\ \mathrm{S/m} \gg 8.00 \times 10^{-5}\ \mathrm{S/m}$, so first-order perturbation holds to better than $0.01\%$!
   - Evaluate total attenuation constant:

$$
\alpha \approx \frac{1}{2}\left(\frac{R'}{Z_0} + G'\,Z_0\right) = \frac{1}{2}\left(\frac{12.0}{50.0} + (8.00 \times 10^{-5})(50.0)\right) = \frac{1}{2}(0.2400 + 0.0040) = 0.1220\ \mathrm{m^{-1}}.
$$

   Here conductor ohmic loss accounts for $98.4\%$ of total attenuation ($0.1200\ \mathrm{m^{-1}}$) while dielectric conductance contributes only $0.0020\ \mathrm{m^{-1}}$—confirming why thick silver-plated inner conductors matter heavily in flexible microwave jumpers.

3. **One-way propagation delay along a $40.0\ \mathrm{m}$ PTFE coaxial cable ($\varepsilon_r = 2.25$, $\mu_r = 1$):**
   - Phase velocity $v_p = c / \sqrt{2.25} = 2.99792458 \times 10^8 / 1.500 = 1.99862 \times 10^8\ \mathrm{m/s} = 199{,}862\ \mathrm{km/s}$.
   - Propagation delay:

$$
\tau_d = \frac{\ell}{v_p} = \frac{40.0}{1.99862 \times 10^8} = 2.0014 \times 10^{-7}\ \mathrm{s} = 0.2001\ \mu\mathrm{s}.
$$

   Across $40\ \mathrm{m}$, a $100\ \mathrm{MHz}$ clock shifts by $20.01$ full carrier cycles!

## Regimes, assumptions, and non-regulatory scope boundaries

Pure TEM propagation holds only below the first higher-order coaxial waveguide cutoff mode ($\mathrm{TE}_{11}$, occurring near $\lambda_g \approx \pi(a + b)$): exceeding that frequency allows multimode phase distortion inside oversized connectors (explaining why SMA connectors operate to $18$–$26.5\ \mathrm{GHz}$ while $2.92\ \mathrm{mm}$ and $1.85\ \mathrm{mm}$ air-dielectric connectors shrink outer diameter to reach $40$–$67\ \mathrm{GHz}$). Likewise, at audio and low kHz frequencies where $R' \gtrsim \omega L'$, the low-loss approximation fails and full complex $\gamma = \sqrt{(R'+j\omega L')(G'+j\omega C')}$ yields dispersive $Z_0 \propto 1/\sqrt{j\omega}$. All coaxial parameters and numerical cable examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, Professional Engineer (PE) design stamp, university academic credit, or HR credentialing**.
