# Stress, strain, orientation and time dependence

## Learning objectives

1. Calculate engineering stress, strain and a declared linear modulus from specimen geometry.
2. Solve a stipulated spring–dashpot stress or creep balance with matching units.
3. Distinguish orientation, time dependence, measurement geometry and modulus definitions.

## Force and displacement are not material properties

A specimen's force–elongation stiffness $k = F / \Delta L$ ($\mathrm{N/m}$) depends on both material response and specimen dimensions. Normalizing axial force $F$ by initial cross-sectional area $A_0$ defines **engineering tensile stress** $\sigma$, and normalizing specimen gauge elongation $\Delta L$ by initial gauge length $L_0$ defines **engineering strain** $\varepsilon$. Within a declared uniaxial linear elastic interval ($\sigma = E\varepsilon$), Young's modulus $E$ and stiffness $k$ are linked by geometry:

$$
\sigma = \frac{F}{A_0}, \qquad \varepsilon = \frac{\Delta L}{L_0}, \qquad E = \frac{\sigma}{\varepsilon} = \frac{F / A_0}{\Delta L / L_0} = \frac{k L_0}{A_0}.
$$

Changing $L_0$ or $A_0$ changes stiffness $k = E A_0 / L_0$ even when the assigned modulus $E$ is unchanged.

For synthetic uniaxial loading parameters $F = 10\,\mathrm{N}$, $A_0 = 2.0 \times 10^{-6}\,\mathrm{m^2}$, $L_0 = 0.020\,\mathrm{m}$, and specimen elongation $\Delta L = 0.00020\,\mathrm{m}$ ($0.20\,\mathrm{mm}$):

$$
\begin{aligned}
\sigma &= \frac{10\,\mathrm{N}}{2.0 \times 10^{-6}\,\mathrm{m^2}} = 5.0 \times 10^6\,\mathrm{Pa} = 5.0\,\mathrm{MPa}, \\
\varepsilon &= \frac{0.00020\,\mathrm{m}}{0.020\,\mathrm{m}} = 0.010 \quad (1.0\%), \\
E &= \frac{\sigma}{\varepsilon} = \frac{5.0\,\mathrm{MPa}}{0.010} = 500\,\mathrm{MPa}.
\end{aligned}
$$

These values are a constructed calculation, not measured properties of an actual polymer or tendon; they assume uniform uniaxial loading and a valid linear interpretation over the stated interval.

The [OpenStax stress/strain section](https://openstax.org/books/university-physics-volume-1/pages/12-3-stress-strain-and-elastic-modulus) is a link-only reference for the basic definitions. Stress carries pressure units ($\mathrm{Pa} = \mathrm{N/m^2}$, $\mathrm{MPa} = 10^6\,\mathrm{Pa}$), whereas strain is a dimensionless ratio of lengths. Always convert percentage strain to a decimal fraction before forming $E = \sigma/\varepsilon$: dividing $5.0\,\mathrm{MPa}$ by the percent numeral $1$ instead of $0.010$ understates $E$ by a factor of $100$.

## Specify the deformation measure

Engineering stress $\sigma = F/A_0$ uses initial area $A_0$, whereas **true (Cauchy) stress** $\sigma_{\mathrm{true}} = F/A$ uses the deformed current area $A$. Likewise, engineering strain $\varepsilon = \Delta L / L_0$ differs at finite extension from **logarithmic (true) strain** $\varepsilon_{\mathrm{true}} = \ln(L/L_0) = \ln(1 + \varepsilon)$. Because the present example supplies only initial geometry and small strain ($\varepsilon = 0.010$), it makes no claim about a true-stress curve or a universal large-strain modulus.

Even within engineering variables, nonlinear stress–strain curves $\sigma(\varepsilon)$ admit distinct slope definitions:

$$
E_{\mathrm{sec}}(\varepsilon) = \frac{\sigma(\varepsilon) - \sigma(0)}{\varepsilon}, \qquad E_{\mathrm{tan}}(\varepsilon) = \frac{d\sigma}{d\varepsilon}.
$$

For instance, on a quadratic hardening law $\sigma(\varepsilon) = E_0 \varepsilon + q\varepsilon^2$ ($q > 0$), $E_{\mathrm{sec}} = E_0 + q\varepsilon$ whereas $E_{\mathrm{tan}} = E_0 + 2q\varepsilon > E_{\mathrm{sec}}$ at every $\varepsilon > 0$. Calling secant, tangent, and interval-fitted slopes interchangeably "the modulus" without stating the definition and strain window creates spurious discrepancies across laboratories.

Furthermore, raw crosshead or actuator displacement generally includes deformation of the load frame, fixtures, and grips. Dividing raw crosshead travel by $L_0$ does not automatically recover specimen strain. The next lesson and virtual lab introduce a series-compliance calibration model to separate machine and specimen deformations quantitatively.

## A parallel spring–dashpot construction

To represent a restricted linear viscoelastic (time-dependent) solid, combine an ideal linear spring ($E$) and an ideal linear viscous dashpot ($\eta$) in parallel (a Kelvin–Voigt element). Both elements share the same strain $\varepsilon(t)$ while their stresses add:

$$
\sigma(t) = \sigma_{\mathrm{elastic}} + \sigma_{\mathrm{viscous}} = E\,\varepsilon(t) + \eta\,\frac{d\varepsilon}{dt}.
$$

Here viscosity $\eta$ has SI units $\mathrm{Pa\cdot s}$, so $[\eta\,\dot{\varepsilon}] = (\mathrm{Pa\cdot s})(\mathrm{s^{-1}}) = \mathrm{Pa}$, matching the stress units of $E\varepsilon$. This scalar ODE is a stipulated teaching model, not a claim that any specific biological tissue obeys it.

Take synthetic parameters $E = 100{,}000\,\mathrm{Pa}$ ($100\,\mathrm{kPa}$) and $\eta = 50{,}000\,\mathrm{Pa\cdot s}$. At instantaneous strain $\varepsilon = 0.020$ and strain rate $\dot{\varepsilon} = 0.010\,\mathrm{s^{-1}}$,

$$
\sigma = (100{,}000\,\mathrm{Pa})(0.020) + (50{,}000\,\mathrm{Pa\cdot s})(0.010\,\mathrm{s^{-1}}) = 2{,}000\,\mathrm{Pa} + 500\,\mathrm{Pa} = 2{,}500\,\mathrm{Pa}.
$$

Because the viscous stress depends on $\dot{\varepsilon}$ while the elastic stress depends on $\varepsilon$, two tests evaluated at the exact same strain $\varepsilon = 0.020$ under different loading rates report different stresses even with identical $E$.

Now impose a constant step stress $\sigma(t) = \sigma_0 = 3{,}000\,\mathrm{Pa}$ for $t \ge 0$ starting from $\varepsilon(0) = 0$. Rearranging the constitutive ODE yields a first-order linear creep equation with retardation time constant $\tau = \eta / E$ and asymptotic equilibrium strain $\varepsilon_\infty = \sigma_0 / E$:

$$
\begin{aligned}
\frac{d\varepsilon}{dt} + \frac{E}{\eta}\,\varepsilon &= \frac{\sigma_0}{\eta} \implies \varepsilon(t) = \frac{\sigma_0}{E}\!\left(1 - e^{-t/\tau}\right), \qquad \tau = \frac{\eta}{E}, \\
\tau &= \frac{50{,}000\,\mathrm{Pa\cdot s}}{100{,}000\,\mathrm{Pa}} = 0.50\,\mathrm{s}, \qquad \varepsilon_\infty = \frac{3{,}000\,\mathrm{Pa}}{100{,}000\,\mathrm{Pa}} = 0.030, \\
\varepsilon(\tau) &= 0.030\,(1 - e^{-1}) \approx 0.030\,(0.632121) \approx 0.018964.
\end{aligned}
$$

Rather than jumping instantaneously to $\varepsilon_\infty = 0.030$, strain approaches its asymptote exponentially with time constant $\tau = 0.50\,\mathrm{s}$. The idealized discontinuous stress step is a mathematical boundary condition, not a physical actuator command; finite loading ramps, inertia, and multi-mode spectra alter real early-time curves. Nor is a parallel Kelvin–Voigt element interchangeable with a series Maxwell element ($\dot{\varepsilon} = \dot{\sigma}/E + \sigma/\eta$), which exhibits unbounded linear creep under constant stress and exponential stress relaxation under constant strain.

## Orientation needs a declared model

In an anisotropic (orientation-dependent) material, axial modulus varies with loading direction relative to fibers or crystalline axes, and progressive fiber recruitment can also cause stiffness to vary with strain. The preserved tendon self-assessment case illustrates why a direction-dependent apparent modulus need not imply instrument error. A single scalar $E$ characterizes one declared loading direction and test condition, not a complete anisotropic stiffness tensor.

Supplying two directional moduli for a synthetic comparison does not specify shear moduli, Poisson coupling, or transverse behavior; a full anisotropic constitutive law requires additional independent elastic constants and symmetry assumptions. Similarly, a single fitted creep time constant $\tau$ does not identify all relaxation mechanisms.

At minimum, meaningful material comparisons require reporting initial dimensions ($A_0, L_0$), gauge region, specimen orientation, hydration and temperature state, preload, loading history, strain rate, and the exact modulus definition (secant, tangent, or interval fit). Listing this metadata defines what must be matched before attributing numerical differences to a single material parameter, without prescribing any real biological assay.

## Worked example

**Problem.** Evaluate (a) engineering stress, strain, and Young's modulus for $F = 10\,\mathrm{N}$, $A_0 = 2.0 \times 10^{-6}\,\mathrm{m^2}$, $L_0 = 0.020\,\mathrm{m}$, and $\Delta L = 0.00020\,\mathrm{m}$, and (b) instantaneous stress at $\varepsilon = 0.020$, $\dot{\varepsilon} = 0.010\,\mathrm{s^{-1}}$ plus creep response under constant $\sigma_0 = 3{,}000\,\mathrm{Pa}$ for the parallel model $E = 100{,}000\,\mathrm{Pa}$, $\eta = 50{,}000\,\mathrm{Pa\cdot s}$.

**Step 1 (uniaxial linear elastic geometry).** Divide $\sigma = 10 / (2.0 \times 10^{-6}) = 5.0\,\mathrm{MPa}$ and $\varepsilon = 0.00020 / 0.020 = 0.010$, giving $E = 5.0\,\mathrm{MPa} / 0.010 = 500\,\mathrm{MPa}$.

**Step 2 (rate-dependent stress).** Sum elastic and viscous branches: $\sigma = E\varepsilon + \eta\dot{\varepsilon} = 2{,}000 + 500 = 2{,}500\,\mathrm{Pa}$.

**Step 3 (creep solution).** Solve $d\varepsilon/dt = (\sigma_0 - E\varepsilon)/\eta$ from $\varepsilon(0) = 0$ to obtain $\tau = \eta/E = 0.50\,\mathrm{s}$, $\varepsilon_\infty = \sigma_0/E = 0.030$, and $\varepsilon(\tau) = 0.030(1 - e^{-1}) \approx 0.018964$. Keep geometric stiffness $k$, orientation-specific $E$, and time-dependent $\eta$ cleanly separated.

## Common mistakes

Do not plug percent strain directly into $E = \sigma/\varepsilon$ without converting to a decimal fraction, mix initial and deformed areas without specifying engineering versus true measures, or equate raw crosshead motion with specimen gauge elongation. Do not extrapolate a full anisotropic or viscoelastic constitutive law from a single scalar slope or time constant; always declare test conditions before comparing reported moduli.

## Limits of this lesson

All geometry, stresses and constitutive parameters are synthetic. The selected scalar laws establish no actual tendon modulus, failure threshold or biological recommendation. Qualified subject-matter and accessibility review and workload measurement remain absent. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
