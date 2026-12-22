# Applying strain to cells: engineering and true strain, Poisson contraction and strain rate

Many experiments in mechanobiology stretch a culture substrate and ask how cells respond. A flexible membrane is clamped, pulled and released, perhaps cyclically, and the cells on it are imaged or lysed afterward. The experiment is described by a handful of numbers: how much the membrane is stretched, in which directions, how fast and how often. They are easy to confuse. A stretch of 10% along one axis is a different mechanical condition from an area change of 10%; the membrane also contracts in the transverse direction; the stress and the force are not the same as the strain; and the rate matters for a viscoelastic material. This lesson defines the strain measures, computes the transverse and area strains from the Poisson effect, relates strain to stress and force, and computes the strain rate of a cyclic protocol. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute engineering strain, true strain, transverse strain and area strain for a stretched membrane.
2. Compute the stress and total force from a modulus and a strain, and the strain rate of a cyclic stretch.
3. Evaluate what a reported strain does and does not specify about the mechanical condition of the cells.

## Strain measures for a uniaxial stretch

Consider a flexible membrane of initial gauge length $L_0$, width $w_0$, and thickness $h_0$ extended axially by $\Delta L$ to length $L = L_0 + \Delta L$. With stretch ratio $\lambda = L / L_0 = 1 + \varepsilon$, the **engineering strain** $\varepsilon$ and **true (Hencky) strain** $\varepsilon_{\mathrm{true}}$—which sums infinitesimal length increments $d\ell / \ell$ relative to the current length—are

$$
\varepsilon = \frac{\Delta L}{L_0}, \qquad \varepsilon_{\mathrm{true}} = \int_{L_0}^{L}\frac{d\ell}{\ell} = \ln\!\left(\frac{L}{L_0}\right) = \ln(1 + \varepsilon) = \varepsilon - \frac{\varepsilon^2}{2} + \frac{\varepsilon^3}{3} - \cdots.
$$

For small strains, the relative gap between the two is $|\varepsilon_{\mathrm{true}} - \varepsilon| / \varepsilon \approx \varepsilon / 2$. Under uniaxial tension of an isotropic linear membrane with Poisson's ratio $\nu$, free lateral edges contract by $\varepsilon_t = -\nu\varepsilon$, giving the small-strain surface **area strain** $\varepsilon_A = \Delta A / A_0$:

$$
\varepsilon_t = -\nu\varepsilon, \qquad \varepsilon_A = (1 + \varepsilon)(1 + \varepsilon_t) - 1 = (1 - \nu)\varepsilon - \nu\varepsilon^2,
$$

whereas **equibiaxial stretch** ($\varepsilon_1 = \varepsilon_2 = \varepsilon$) expands both in-plane axes identically:

$$
\varepsilon_{A,\mathrm{eq}} = (1 + \varepsilon)^2 - 1 = 2\varepsilon + \varepsilon^2.
$$

(At finite uniaxial stretch of an exactly incompressible elastomer, volume conservation $\lambda_1\lambda_2\lambda_3 = 1$ implies $\lambda_2 = \lambda_3 = \lambda_1^{-1/2}$ and finite area ratio $\lambda_1\lambda_2 = \sqrt{\lambda_1}$.)

**Synthetic membrane:** a PDMS-like sheet with $L_0 = 20\;\mathrm{mm}$, $w_0 = 10\;\mathrm{mm}$, and $h_0 = 0.5\;\mathrm{mm}$ is stretched axially by $\Delta L = 2\;\mathrm{mm}$ ($\nu = 0.5$):

$$
\begin{aligned}
\varepsilon &= \frac{2\;\mathrm{mm}}{20\;\mathrm{mm}} = 0.10 \; (10\%), \qquad \varepsilon_{\mathrm{true}} = \ln(1.10) = 0.0953 \; (9.53\%), \\
\varepsilon_t &= -0.5 \times 0.10 = -0.050 \; (-5\%), \qquad \varepsilon_A = (1.10)(0.95) - 1 = 0.045 \; (4.5\%).
\end{aligned}
$$

Here engineering and true strain differ by about $5\%$ of their value, and the surface area expands by only $4.5\%$, less than half the axial stretch. By contrast, an equibiaxial $10\%$ stretch yields $\varepsilon_{A,\mathrm{eq}} = 1.10^2 - 1 = \mathbf{0.21}$ ($21\%$), more than four times the uniaxial area change. A report of "10% strain" is incomplete unless it states uniaxial versus equibiaxial and engineering versus true strain.

## From strain to stress and force

In the linear elastic uniaxial regime, axial stress $\sigma$ and clamp load $F$ across initial cross-sectional area $A_0 = w_0 h_0$ are

$$
\sigma = E\,\varepsilon, \qquad F = \sigma A_0 = E\,\varepsilon\,w_0 h_0.
$$

(Under isotropic plane-stress equibiaxial stretch $\varepsilon_1 = \varepsilon_2 = \varepsilon$, Hooke's law gives $\sigma_{\mathrm{eq}} = \frac{E}{1 - \nu}\varepsilon$, which is twice as large as uniaxial stress when $\nu = 0.5$.)

For $E = 1.5\;\mathrm{MPa}$ and $\varepsilon = 0.10$, the uniaxial membrane stress is $\sigma = 1.5 \times 10^6 \times 0.10 = \mathbf{150\;\mathrm{kPa}}$. With cross-sectional area $A_0 = (10\;\mathrm{mm})(0.5\;\mathrm{mm}) = 5.0\;\mathrm{mm}^2 = 5.0 \times 10^{-6}\;\mathrm{m}^2$, the required clamp force is

$$
F = (150 \times 10^3\;\mathrm{Pa})(5.0 \times 10^{-6}\;\mathrm{m}^2) = 0.75\;\mathrm{N}.
$$

The stress inside the thick elastomer membrane is **not** the stress inside an adherent cell: cells are orders of magnitude softer than PDMS and follow the substrate's surface strain $\varepsilon$ through their focal adhesions as long as attachments hold. Strain therefore defines the mechanical stimulus delivered to the cells; clamp force governs actuator sizing and grip slippage, while membrane thinning changes both true stress and optical focal plane.

## Rate and cycles

For a sinusoidal cyclic stretch with mean strain $\varepsilon_{\mathrm{mean}}$, amplitude $\varepsilon_a$, and frequency $f$ (angular frequency $\omega = 2\pi f$), the strain waveform and instantaneous strain rate are

$$
\varepsilon(t) = \varepsilon_{\mathrm{mean}} + \varepsilon_a \sin(2\pi f t), \qquad \dot{\varepsilon}(t) = 2\pi f \varepsilon_a \cos(2\pi f t), \qquad \dot{\varepsilon}_{\max} = 2\pi f \varepsilon_a.
$$

A protocol oscillating between $0$ and $10\%$ strain at $f = 1\;\mathrm{Hz}$ has $\varepsilon_{\mathrm{mean}} = 0.05$, $\varepsilon_a = 0.05$, and peak strain rate

$$
\dot{\varepsilon}_{\max} = 2\pi (1\;\mathrm{Hz})(0.05) = 0.314\;\mathrm{s}^{-1}.
$$

For a viscoelastic membrane or cell with relaxation time $\tau$, the dimensionless product $\omega\tau = 2\pi f \tau$ determines whether cyclic stretch probes the instantaneous modulus ($\omega\tau \gg 1$) or allows relaxation during each cycle ($\omega\tau \ll 1$; see the rheology lesson). Reports must therefore state waveform, frequency, minimum and maximum strain, duration, and total cycle count; an average strain alone omits the dynamic stimulus.

## What a reported strain leaves unspecified

The formulas above describe the nominal membrane strain. Actual strain experienced by cells can be lower if the membrane slips in the clamps, if a stiff coating or cellular contractility resists local stretch, or if the strain field is nonuniform across the culture well (typically lower near clamped edges and varying with aspect ratio). Local surface strain should be verified by tracking fiducial markers on the membrane and computing the displacement gradient rather than assuming ideal transfer from clamp displacement.

## Common mistakes

- Reporting a percentage strain without stating uniaxial versus equibiaxial loading.
- Confusing engineering strain $\varepsilon$ and true strain $\ln(1 + \varepsilon)$ at large stretches.
- Ignoring transverse Poisson contraction ($\varepsilon_t = -\nu\varepsilon$) when estimating area change.
- Treating the bulk stress inside the PDMS membrane as the stress experienced by adherent cells.
- Reporting only mean strain for a cyclic protocol without amplitude, frequency, and waveform.
- Taking actuator clamp displacement as the true local strain in the cell-culture region.

## Worked example

**Problem.** A synthetic membrane has $L_0 = 30\;\mathrm{mm}$, width $w_0 = 12\;\mathrm{mm}$, thickness $h_0 = 0.4\;\mathrm{mm}$, and $E = 1.0\;\mathrm{MPa}$, and is stretched axially by $\Delta L = 1.5\;\mathrm{mm}$. Find engineering strain, transverse and area strains ($\nu = 0.5$), uniaxial stress and force, and the peak strain rate of a $0.5\;\mathrm{Hz}$ cycle with amplitude $\varepsilon_a = 0.04$.

**Step 1: axial strain.**

$$
\varepsilon = \frac{1.5\;\mathrm{mm}}{30\;\mathrm{mm}} = 0.050.
$$

**Step 2: transverse and area strain.**

$$
\varepsilon_t = -0.5(0.050) = -0.0250, \qquad \varepsilon_A = (1 + 0.050)(1 - 0.0250) - 1 = 0.02375 \approx 0.0237.
$$

**Step 3: stress and force.** With cross-sectional area $A_0 = (12\;\mathrm{mm})(0.4\;\mathrm{mm}) = 4.8\;\mathrm{mm}^2 = 4.8 \times 10^{-6}\;\mathrm{m}^2$:

$$
\sigma = (1.0 \times 10^6\;\mathrm{Pa})(0.050) = 50\;\mathrm{kPa}, \qquad F = (50 \times 10^3\;\mathrm{Pa})(4.8 \times 10^{-6}\;\mathrm{m}^2) = 0.240\;\mathrm{N}.
$$

**Step 4: cyclic peak strain rate.**

$$
\dot{\varepsilon}_{\max} = 2\pi (0.5\;\mathrm{Hz})(0.04) = 0.126\;\mathrm{s}^{-1}.
$$

## Limits of this lesson

All numbers are synthetic. The small-strain relations assume a linear elastic, isotropic, nearly incompressible membrane and a uniform strain field; real elastomers are nonlinear at large strains and viscoelastic, and the strain in the culture area needs to be measured. Nothing here is a protocol for stretching cells.
