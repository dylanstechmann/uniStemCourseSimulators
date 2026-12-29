# Linear Viscoelasticity: Maxwell & Kelvin–Voigt Models, Storage/Loss Moduli ($G'$, $G''$) & Crossover Frequency

## Learning aims

Polymer melts, uncrosslinked bioinks, and physically crosslinked hydrogels are neither purely Hookean elastic solids nor purely Newtonian viscous liquids—they are **viscoelastic**, storing elastic energy over rapid deformations while dissipating energy through viscous chain relaxation over longer timescales. Whether a Gelatin–Alginate bioink flows cleanly as a liquid or snaps elastically as a solid depends on the ratio of its intrinsic molecular relaxation time $\tau$ to the experimental observation time $t_{\mathrm{obs}}$—the dimensionless **Deborah number** $\mathrm{De} = \tau / t_{\mathrm{obs}}$. Small-amplitude oscillatory shear (SAOS) rheometry resolves this duality directly across angular frequency $\omega$ via the **storage modulus** $G'(\omega)$ (in-phase elastic response) and **loss modulus** $G''(\omega)$ (out-of-phase viscous dissipation).

This module derives the constitutive ODEs, stress relaxation $G(t)$, and creep compliance $J(t)$ of the canonical **Maxwell** (viscoelastic liquid) and **Kelvin–Voigt** (viscoelastic solid) spring–dashpot models, derives the sinusoidal dynamic moduli $G'(\omega)$, $G''(\omega)$, loss tangent $\tan\delta = G''/G'$, complex viscosity $|\eta^*(\omega)|$, and crossover frequency $\omega_c = 1/\tau$, and formulates the **Winter–Chambon rheological gel-point criterion** used to pinpoint covalent or physical gelation in situ during bioprinting. All moduli and oscillatory sweeps are `synthetic-original` computational teaching models from an AI-assisted personal hobby/learning STEM project; they remain unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Spring–dashpot mechanical analogs and the Boltzmann superposition principle

In the **linear viscoelastic region (LVR)**—small shear strains $\gamma_0$ below roughly $0.5\text{–}5\%$ where microstructure remains unperturbed—stress responds linearly to strain history via Boltzmann superposition:

$$
\sigma(t) = \int_{-\infty}^{t} G(t - t')\,\dot{\gamma}(t')\,dt'.
$$

Two elementary two-element models capture the opposite behavioral poles of soft matter:

1. **Maxwell model (spring $G_0$ in series with dashpot $\eta$):** Both elements experience identical stress $\sigma$, while total shear strain rate sums elastic and viscous contributions:
   $$
   \dot{\gamma} = \frac{\dot{\sigma}}{G_0} + \frac{\sigma}{\eta} \implies \sigma + \tau \dot{\sigma} = \eta \dot{\gamma}, \qquad \tau = \frac{\eta}{G_0}.
   $$
   Applying an instantaneous step strain $\gamma_0$ at $t = 0$ ($\dot{\gamma} = 0$ for $t > 0$) yields pure exponential **stress relaxation**:
   $$
   G(t) = \frac{\sigma(t)}{\gamma_0} = G_0 \exp\!\left(-\frac{t}{\tau}\right).
   $$
   Under constant step stress $\sigma_0$, however, the Maxwell dashpot flows forever ($\gamma(t) = \sigma_0 / G_0 + (\sigma_0 / \eta) t$), confirming that a Maxwell element represents a **viscoelastic liquid** (such as an uncrosslinked entangled polymer melt or shear-remodeling physical gel).

2. **Kelvin–Voigt model (spring $G_0$ in parallel with dashpot $\eta$):** Both elements experience identical strain $\gamma$, while total stress sums elastic and viscous stresses:
   $$
   \sigma = G_0 \gamma + \eta \dot{\gamma} = G_0\!\left(\gamma + \tau_{\mathrm{ret}} \dot{\gamma}\right), \qquad \tau_{\mathrm{ret}} = \frac{\eta}{G_0}.
   $$
   Under constant step stress $\sigma_0$ applied at $t = 0$, integrating yields bounded **retarded elastic creep**:
   $$
   \gamma(t) = \frac{\sigma_0}{G_0}\!\left[1 - \exp\!\left(-\frac{t}{\tau_{\mathrm{ret}}}\right)\right], \qquad J(t) = \frac{\gamma(t)}{\sigma_0} = \frac{1}{G_0}\!\left[1 - \exp\!\left(-\frac{t}{\tau_{\mathrm{ret}}}\right)\right].
   $$
   Because the parallel spring halts infinite flow, Kelvin–Voigt models a **viscoelastic solid** (such as a covalently crosslinked hydrogel), though it cannot capture finite instantaneous elastic jump or complete stress relaxation.

## Derivation: Sinusoidal SAOS moduli ($G'$, $G''$), crossover frequency & Winter–Chambon gelation

### 1. Dynamic storage and loss moduli of a Maxwell fluid

Impose a small harmonic shear strain $\gamma^*(t) = \gamma_0 e^{i\omega t}$ (so $\dot{\gamma}^* = i\omega \gamma^*$) and seek the steady harmonic stress $\sigma^*(t) = G^*(\omega)\,\gamma^*(t)$, where complex modulus splits into in-phase storage and quadrature loss components: $G^*(\omega) = G'(\omega) + i G''(\omega)$. Substituting into the Maxwell ODE $\sigma^* + i\omega \tau \sigma^* = i\omega \eta \gamma^* = i\omega \tau G_0 \gamma^*$ yields:

$$
G^*(\omega) = G_0\,\frac{i\omega\tau}{1 + i\omega\tau}.
$$

Multiplying numerator and denominator by the complex conjugate $(1 - i\omega\tau)$ separates the exact real and imaginary parts:

$$
G'(\omega) = G_0\,\frac{\omega^2\tau^2}{1 + \omega^2\tau^2}, \qquad G''(\omega) = G_0\,\frac{\omega\tau}{1 + \omega^2\tau^2}.
$$

Inspect the rich asymptotic physics encoded inside these two rational functions:
- **Terminal liquid regime ($\omega\tau \ll 1$, $\mathrm{De} \ll 1$):** $G'(\omega) \approx G_0 \omega^2 \tau^2 \propto \omega^2$ and $G''(\omega) \approx G_0 \omega \tau = \eta \omega \propto \omega$, so $G'' \gg G'$ and the bioink flows like a viscous liquid.
- **Crossover frequency ($\omega_c = 1/\tau$, $\mathrm{De} = 1$):** Exactly where $\omega\tau = 1$, $G'(\omega_c) = G''(\omega_c) = G_0 / 2$ and phase lag $\delta = 45^\circ$ ($\tan\delta = 1$). Directly reading $\omega_c$ off a frequency sweep immediately measures the dominant molecular relaxation time $\tau = 1 / \omega_c$!
- **Elastic plateau regime ($\omega\tau \gg 1$, $\mathrm{De} \gg 1$):** $G'(\omega) \to G_0$ while $G''(\omega) \approx G_0 / (\omega\tau) \to 0$, so $G' \gg G''$ and the material holds elastic shape on short timescales.

### 2. Loss tangent, complex viscosity & Winter–Chambon gel point

Across any linear viscoelastic material, the ratio of energy dissipated per cycle to energy stored per cycle defines the **loss tangent**, and dividing stress amplitude by strain-rate amplitude defines **complex viscosity magnitude**:

$$
\tan\delta = \frac{G''(\omega)}{G'(\omega)} \quad \left(\text{for Maxwell: }\tan\delta = \frac{1}{\omega\tau}\right), \qquad |\eta^*(\omega)| = \frac{|G^*(\omega)|}{\omega} = \frac{\sqrt{G'(\omega)^2 + G''(\omega)^2}}{\omega}.
$$

During in-situ hydrogel crosslinking on a rheometer (time-sweep gelation test), practitioners often approximate gelation by the crossover $G'(t) = G''(t)$. Strictly, however, the single-frequency crossover shifts with probe frequency $\omega$! **Winter and Chambon** proved that at the exact fractal chemical gel point, stress relaxation obeys a scale-free power law $G(t) = S t^{-n_g}$ ($0 < n_g < 1$), forcing both dynamic moduli to scale identically as $G'(\omega) \propto G''(\omega) \propto \omega^{n_g}$—so **$\tan\delta = \tan(n_g \pi / 2)$ becomes strictly independent of frequency $\omega$**! Multi-frequency $\tan\delta(t)$ curves therefore intersect at one razor-sharp gel time $t_{\mathrm{gel}}$.

## Fully worked example

Evaluate five synthetic linear-viscoelasticity bioink benchmarks:

1. **Maxwell relaxation time $\tau = \eta / G_0$ ($G_0 = 2{,}000\ \mathrm{Pa}$) at $\eta = 500.0$ vs. $1{,}200\ \mathrm{Pa\cdot s}$:**
   $$
   \tau(500.0) = \frac{500.0\ \mathrm{Pa\cdot s}}{2{,}000\ \mathrm{Pa}} = 0.2500\ \mathrm{s}, \qquad \tau(1{,}200) = \frac{1{,}200}{2{,}000} = 0.6000\ \mathrm{s}.
   $$

2. **Maxwell storage modulus $G'(\omega)$ and loss tangent $\tan\delta$ at $\omega = 8.00\ \mathrm{rad/s}$ ($G_0 = 2{,}000\ \mathrm{Pa}$, $\tau = 0.250\ \mathrm{s}$):**
   Dimensionless frequency $\omega\tau = (8.00)(0.250) = 2.00$:
   $$
   G'(8.00\ \mathrm{rad/s}) = (2{,}000\ \mathrm{Pa})\,\frac{2.00^2}{1 + 2.00^2} = (2{,}000)\!\left(\frac{4}{5}\right) = 1{,}600\ \mathrm{Pa},
   $$
   $$
   G''(8.00\ \mathrm{rad/s}) = (2{,}000\ \mathrm{Pa})\,\frac{2.00}{1 + 2.00^2} = 800.0\ \mathrm{Pa}, \qquad \tan\delta = \frac{800.0}{1{,}600} = 0.5000.
   $$
   Because $\omega = 8.00\ \mathrm{rad/s}$ exceeds crossover $\omega_c = 1 / 0.250 = 4.00\ \mathrm{rad/s}$, the ink behaves elastically ($\tan\delta < 1$).

3. **Kelvin–Voigt creep strain at $t = 2.00\ \mathrm{s}$ ($\sigma_0 = 100.0\ \mathrm{Pa}$, $G_0 = 1{,}000\ \mathrm{Pa}$, $\tau_{\mathrm{ret}} = 2.00\ \mathrm{s}$):**
   $$
   \gamma(2.00\ \mathrm{s}) = \frac{100.0}{1{,}000}\!\left(1 - e^{-2.00/2.00}\right) = (0.100)(1 - 0.36788) = 0.06321 = 6.321\%.
   $$

4. **Complex viscosity magnitude at $\omega = 10.0\ \mathrm{rad/s}$ ($G' = 600.0\ \mathrm{Pa}$, $G'' = 800.0\ \mathrm{Pa}$):**
   $$
   |\eta^*(10.0\ \mathrm{rad/s})| = \frac{\sqrt{600.0^2 + 800.0^2}}{10.0} = \frac{1{,}000}{10.0} = 100.0\ \mathrm{Pa\cdot s}.
   $$
   Here $\tan\delta = 800.0 / 600.0 = 1.333 > 1$, diagnosing a viscous-liquid-dominated state at $10.0\ \mathrm{rad/s}$.

## Regimes and model breakdown

Single-mode linear viscoelastic models require four cautious physical qualifications in real rheometry:

- **Broad relaxation spectra (Generalized Maxwell / Prony series):** Polydisperse entangled polymer melts and dynamic covalent hydrogels exhibit decades-wide distributions of relaxation times rather than a single Debye exponential; fitting real SAOS data requires summing multiple parallel Maxwell branches $G(t) = G_\infty + \sum_k G_k e^{-t/\tau_k}$ (or Rouse $t^{-1/2}$ / reptation dynamics).
- **Nonlinear strain amplitude breakdown (LAOS):** Every SAOS frequency sweep must be preceded by an amplitude sweep to locate the linear viscoelastic region (LVR). Outside the LVR, stress waveforms distort with odd higher harmonics ($3\omega, 5\omega$), invalidating single-$G'/G''$ linear interpretation.
- **Cox–Merz rule breakdown in structured bioinks:** While homogeneous polymer melts often satisfy the empirical Cox–Merz equivalence $|\eta^*(\omega)| = \eta(\dot{\gamma})\big|_{\dot{\gamma}=\omega}$, physically crosslinked yield-stress bioinks, microgel slurries, and filled suspensions routinely violate Cox–Merz strongly because steady shear ruptures physical junctions that survive gentle SAOS oscillation!
- **Tool inertia and drying artifacts:** High-frequency SAOS ($\omega > 100\ \mathrm{rad/s}$) on soft low-modulus hydrogels suffers from rheometer head inertia errors, while unsealed parallel plates evaporate water at the rim—forming a stiff dried skin that falsely elevates measured $G'$.

All viscoelastic moduli, relaxation times, and SAOS benchmarks above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero ISO 10993 or cGMP claims.
