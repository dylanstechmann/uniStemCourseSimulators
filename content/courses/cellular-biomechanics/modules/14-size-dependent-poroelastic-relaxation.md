# Does relaxation time grow with specimen size? A poroelastic scaling study

The previous reading showed that a simple standard linear solid can relax even when the specimen dimensions do not change. A different mechanism appears when fluid must move through a porous solid: the time needed to redistribute fluid can grow with the square of the drainage distance. A controlled size comparison can therefore test a useful distinction between a simple, size-independent viscoelastic time and a poroelastic transport time.

## Learning objectives

By the end of this reading, you should be able to:

1. Estimate an effective diffusivity from a characteristic relaxation time and drainage length, with consistent length units.
2. Compare a constant-time viscoelastic model with an approximate poroelastic ($L^2$) scaling model using size-dependent data.
3. Design a size-scaling experiment that respects boundary conditions, independent specimens and the limits of model selection.

## Two candidate time scales

For a simple standard linear solid with fixed material parameters, an intrinsic viscoelastic relaxation time $\tau_v = \eta / E_2$ depends on local polymer friction and crosslink stiffness rather than macroscopic specimen size $L$:

$$
\tau_v = \frac{\eta}{E_2} \propto L^0.
$$

Its value can vary with composition, temperature, strain regime, and loading protocol, but if those conditions are held fixed, changing specimen size $L$ alone does not multiply $\tau_v$.

In a **poroelastic** hydrogel or tissue, deformation pressurizes the interstitial fluid (pore pressure $p$) and drives Darcy seepage flux $\mathbf{q}$ through a permeable solid skeleton of hydraulic permeability $\kappa_{\mathrm{perm}}$ and fluid viscosity $\eta_f$. Coupling Darcy's law, fluid mass conservation with volumetric strain $\varepsilon_v$, and drained linear elasticity (aggregate modulus $H_A = 2G(1-\nu)/(1-2\nu)$) produces a linear **poroelastic diffusion equation** for pore pressure:

$$
\mathbf{q} = -\frac{\kappa_{\mathrm{perm}}}{\eta_f}\,\nabla p, \qquad \frac{\partial \varepsilon_v}{\partial t} + \nabla\cdot\mathbf{q} = 0 \implies \frac{\partial p}{\partial t} = D_{\mathrm{eff}}\,\nabla^2 p, \qquad D_{\mathrm{eff}} \sim \frac{\kappa_{\mathrm{perm}} H_A}{\eta_f}.
$$

For a geometry with one dominant drainage length $L$, dimensional analysis of the diffusion PDE yields the characteristic **poroelastic relaxation time**:

$$
\tau_p \approx \frac{L^2}{D_{\mathrm{eff}}},
$$

where $D_{\mathrm{eff}}$ is an effective poroelastic diffusivity (folding any geometry- and boundary-condition-dependent prefactor into $D_{\mathrm{eff}}$ so the equation serves as a clean comparison model under fixed shape and drainage conditions). Taking logarithms distinguishes the two mechanisms by their power-law exponent $\alpha$:

$$
\ln\tau = \ln\!\left(\frac{1}{D_{\mathrm{eff}}}\right) + \alpha\,\ln L, \qquad \alpha = \frac{d\ln\tau}{d\ln L} \approx \begin{cases} 2 & \text{(poroelastic drainage)}, \\ 0 & \text{(size-independent viscoelasticity)}. \end{cases}
$$

Doubling $L$ predicts roughly four times the relaxation time under poroelastic scaling ($\alpha \approx 2$), versus no change ($\alpha \approx 0$) for a purely intrinsic viscoelastic time.

## A synthetic specimen-size study

Suppose three independently prepared hydrogel specimens are tested at each drainage length. The table lists characteristic times fitted from synthetic normalized stress-relaxation curves. These invented values are for calculation practice; they are not measurements of a real gel, tissue or cell.

| Effective drainage length $L$ | Fitted $\tau$, replicate 1 | Replicate 2 | Replicate 3 | Mean $\tau$ |
|---:|---:|---:|---:|---:|
| $0.5\;\mathrm{mm}$ | $4.6\;\mathrm{s}$ | $5.1\;\mathrm{s}$ | $5.3\;\mathrm{s}$ | $5.0\;\mathrm{s}$ |
| $1.0\;\mathrm{mm}$ | $19\;\mathrm{s}$ | $20\;\mathrm{s}$ | $21\;\mathrm{s}$ | $20\;\mathrm{s}$ |
| $2.0\;\mathrm{mm}$ | $78\;\mathrm{s}$ | $80\;\mathrm{s}$ | $82\;\mathrm{s}$ | $80\;\mathrm{s}$ |

First check the scaling ratios directly. Increasing $L$ from $0.5$ to $1.0\;\mathrm{mm}$ multiplies $L$ by $2$ and the mean $\tau$ by $4$; increasing $L$ from $1.0$ to $2.0\;\mathrm{mm}$ does the same. Across the full fourfold length span:

$$
\frac{\tau_{2\,\mathrm{mm}}}{\tau_{0.5\,\mathrm{mm}}} = \frac{80\;\mathrm{s}}{5.0\;\mathrm{s}} = 16 = \left(\frac{2.0\;\mathrm{mm}}{0.5\;\mathrm{mm}}\right)^2, \qquad \alpha = \frac{\ln(80/5)}{\ln(2.0/0.5)} = \frac{\ln 16}{\ln 4} = 2.0.
$$

A single size-independent $\tau_v$ would predict a ratio near $1$, not $16$.

For $L = 1.0\;\mathrm{mm} = 1.0 \times 10^{-3}\;\mathrm{m}$ and $\tau = 20\;\mathrm{s}$, the effective diffusivity is

$$
D_{\mathrm{eff}} = \frac{L^2}{\tau} = \frac{(1.0 \times 10^{-3}\;\mathrm{m})^2}{20\;\mathrm{s}} = 5.0 \times 10^{-8}\;\mathrm{m}^2/\mathrm{s} = 0.050\;\mathrm{mm}^2/\mathrm{s}.
$$

Both $L = 0.5\;\mathrm{mm}$ and $L = 2.0\;\mathrm{mm}$ give the same effective diffusivity under this deliberately clean synthetic scaling. Predicting the relaxation time at an intermediate drainage length $L_{\mathrm{new}} = 1.5\;\mathrm{mm}$:

$$
\tau(1.5\;\mathrm{mm}) \approx \frac{(1.5\;\mathrm{mm})^2}{0.050\;\mathrm{mm}^2/\mathrm{s}} = 45\;\mathrm{s}.
$$

Always convert length units before squaring: mixing millimeters and meters in $L^2$ introduces a factor of $(10^3)^2 = 10^6$ error.

## How to make the comparison meaningful

Use one gel formulation and vary the effective drainage length $L$ in a defined geometry. Keep composition, crosslinking, temperature, imposed strain, loading rate, and the set of drained versus impermeable surfaces fixed. Record specimen dimensions and permeability-relevant preparation details. Fit the same relaxation summary at every size—for instance, a single-exponential template—while remembering that exact solutions to $\partial p/\partial t = D_{\mathrm{eff}}\,\nabla^2 p$ are infinite Fourier series of decaying spatial modes rather than one pure exponential:

$$
\sigma(t) = \sigma_\infty + (\sigma_0 - \sigma_\infty)\,e^{-t/\tau}, \qquad \frac{\sigma(t) - \sigma_\infty}{\sigma_0 - \sigma_\infty} = \sum_{n=0}^{\infty} c_n \exp\!\left[-\frac{(2n + 1)^2 \pi^2 D_{\mathrm{eff}}\,t}{4 L^2}\right].
$$

Because the $n = 0$ slowest mode dominates at moderate-to-long times with decay constant $\tau_0 = 4 L^2 / (\pi^2 D_{\mathrm{eff}})$, fitting an identical time window across sizes preserves the $L^2$ scaling test, whereas changing the fit window with specimen size biases $\alpha$.

Each independently prepared specimen is an experimental unit. Repeated time points from one relaxation curve improve the fit for that specimen; they do not create additional independent specimens. Randomize measurement order and block by preparation batch when multiple batches are required. Plot each specimen's fitted $\tau$, report uncertainty, and compare both candidate models against the observations. A point estimate of slope $\alpha$ is uninformative if the range of $L$ is narrow or specimen-to-specimen variance is large.

## Interpretation and limits

An approximately quadratic increase ($\tau \propto L^2$) supports a length-dependent fluid-transport contribution under the tested conditions; it does not prove that fluid flow is the sole mechanism. Real hydrogels and tissues often combine poroelasticity with intrinsic viscoelasticity ($\tau_{\mathrm{obs}}$ reflecting both $\tau_p$ and $\tau_v$), multiple relaxation modes, active remodeling, nonlinearity, and structural heterogeneity. Boundary conditions alter the effective drainage path and geometric prefactor, while varying specimen size can inadvertently change surface-to-volume ratio or introduce fixture friction and substrate effects. Use multiple sizes, verified geometry and material characterization, and explicit boundary conditions. If both constant-time and $L^2$ models lie within experimental uncertainty, the study has not distinguished them.

MIT OpenCourseWare's undergraduate 20.310J calendar treats single-phase viscoelasticity and poroelastic tissue behavior as separate but connected topics, then revisits visco/poroelasticity at the cell scale. This original synthetic exercise develops one bounded diagnostic from that scope; it does not reproduce MIT material or establish equivalence to the full course.

## Common mistakes

- Squaring a length before converting it to the same unit used in the diffusivity $D_{\mathrm{eff}}$.
- Calling every measured relaxation time a poroelastic diffusivity without verifying specimen geometry and drainage boundary conditions.
- Treating repeated time points from one specimen as independent replicates.
- Claiming that a quadratic $\tau \propto L^2$ trend proves fluid flow is the sole relaxation mechanism.
- Fitting different definitions or relative time windows at different specimen sizes.

## References

- [MIT OpenCourseWare 20.310J, Spring 2015 calendar](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/calendar/), especially lectures 10–14 and 16–18.
- [MIT OpenCourseWare 20.310J syllabus](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/syllabus/), for undergraduate scope across continuum, tissue and cell mechanics.
