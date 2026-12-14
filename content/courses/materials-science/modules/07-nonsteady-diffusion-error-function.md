# Nonsteady diffusion and error-function concentration profiles

**Status:** Original reading in partial Materials Science 0.2.0; unreviewed and formative-only. All alloys, diffusivities, concentrations and time scales are synthetic fictional models. They are not measured parameters, heat-treatment recipes, thermal cycles or material approvals.

## From steady gradients to transient transport

Steady-state diffusion (Fick's first law, $J = -D\,\partial C/\partial x$) applies only after a linear concentration profile has stabilized across a fixed thickness and concentration does not vary with time. In most microstructural evolution—surface doping, homogenization of a compositional band, or solute redistribution around a growing boundary—concentration changes continuously with both position $x$ and elapsed time $t$. Mass conservation in one spatial dimension without internal sources or sinks requires that the rate of local accumulation equal the negative spatial divergence of flux:

$$\frac{\partial C}{\partial t} = -\frac{\partial J}{\partial x} = \frac{\partial}{\partial x}\left(D \frac{\partial C}{\partial x}\right)$$

When the diffusion coefficient $D$ is treated as spatially uniform and independent of composition over the modeled interval, the continuity equation simplifies to Fick's second law:

$$\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2}$$

This linear parabolic partial differential equation is an idealization. Real concentrated alloys often exhibit composition-dependent diffusivity $D(C)$, grain-boundary short-circuit paths, stress-assisted drift, or moving phase interfaces. Treating $D$ as a scalar constant is therefore a bounded first approximation rather than a universal physical law, and any parameter chosen here is a synthetic teaching input with no instrument operating procedure or heat-treatment recipe implied.

## Similarity variable and the complementary error function

Consider a semi-infinite solid ($x \ge 0$) initially at a uniform baseline solute concentration $C(x, 0) = C_0$. At $t = 0$, the surface boundary $x = 0$ is maintained at a constant stipulated concentration $C(0, t) = C_s$ for $t > 0$, while the far interior satisfies $C(\infty, t) = C_0$. Because no external geometric length scale exists in a semi-infinite domain, position and time collapse onto a single dimensionless Boltzmann–Matano similarity variable:

$$z = \frac{x}{2\sqrt{Dt}}$$

Substituting $C(x, t) = C(z)$ transforms the partial differential equation into an ordinary differential equation whose exact solution satisfying the boundary conditions is expressed via the Gaussian error function $\operatorname{erf}(z) = \frac{2}{\sqrt{\pi}} \int_0^z e^{-u^2}\,du$ and its complement $\operatorname{erfc}(z) = 1 - \operatorname{erf}(z)$:

$$\frac{C(x, t) - C_0}{C_s - C_0} = 1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right) = \operatorname{erfc}\!\left(\frac{x}{2\sqrt{Dt}}\right)$$

Rearranging gives the local concentration directly:

$$C(x, t) = C_0 + (C_s - C_0)\left[1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)\right]$$

Notice the symmetry and boundary checks. At $x = 0$, $z = 0$, $\operatorname{erf}(0) = 0$, and $C(0, t) = C_s$. As $x \to \infty$ (or $t \to 0^+$ for $x > 0$), $z \to \infty$, $\operatorname{erf}(z) \to 1$, and $C(x, t) \to C_0$. The characteristic diffusion length scale is $L_{\text{diff}} = 2\sqrt{Dt}$ (where $z = 1$ and $\operatorname{erf}(1) \approx 0.8427$, leaving $\approx 15.73\%$ of the surface excess $(C_s - C_0)$ above baseline). In other conventions, $\sqrt{Dt}$ is called the root-mean-square 1D walk scale; always state whether $L_{\text{diff}}$ includes the factor of $2$.

## Worked synthetic examples and parabolic time scaling

Suppose a fictional alloy model has constant effective diffusivity $D = 2.5 \times 10^{-11}\text{ m}^2/\text{s}$ over a model duration $t = 3600\text{ s}$. The product is $Dt = 2.5 \times 10^{-11} \times 3600 = 9.0 \times 10^{-8}\text{ m}^2$. Taking the square root gives $\sqrt{Dt} = 3.0 \times 10^{-4}\text{ m} = 0.30\text{ mm}$, so the characteristic diffusion length is $2\sqrt{Dt} = \mathbf{0.60\text{ mm}}$. Forgetting the factor of $2$ or omitting unit conversion from meters to millimeters introduces a factor-of-$2$ or factor-of-$1000$ error.

Next, evaluate concentration for a fictional solute profile with $C_s = 1.20\text{ at.}\%$, $C_0 = 0.20\text{ at.}\%$, at position $x = 0.30\text{ mm}$ for the same $2\sqrt{Dt} = 0.60\text{ mm}$. The similarity argument is $z = 0.30 / 0.60 = 0.50$. Using $\operatorname{erf}(0.50) = 0.5205$, the normalized excess is $1 - 0.5205 = 0.4795$, yielding:

$$C(x, t) = 0.20 + (1.20 - 0.20)(0.4795) = \mathbf{0.6795\text{ at.}\%}$$

Because any fixed concentration ratio $(C - C_0)/(C_s - C_0)$ corresponds to a fixed similarity value $z^*$, the depth $x^*$ reaching that target concentration scales parabolically with time:

$$\frac{x^*}{2\sqrt{Dt}} = z^* \implies (x^*)^2 \propto D t$$

Doubling a target penetration depth ($x_2 = 2x_1$) at constant diffusivity therefore requires quadrupling the model duration ($t_2 = 4t_1$). For instance, if a fictional baseline model reaches a stipulated iso-concentration threshold at $t_1 = 1800\text{ s}$, doubling the target depth at the same $D$ demands $t_2 = 4 \times 1800 = \mathbf{7200\text{ s}}$. Conversely, if temperature changes so that $D(T) = D_0 \exp(-Q/(RT))$ increases by a factor of $4$, the same penetration depth is reached in one-quarter of the time, provided the constant-$C_s$ and single-phase assumptions remain valid.

## Competing transport hypotheses and evidence limits

An observed concentration-depth profile alone cannot prove that bulk volume diffusion with constant $D$ governed transport. Alternative explanations include grain-boundary diffusion at lower absolute temperatures (Harrison type-B or type-C regimes), composition-dependent diffusivity that skews the profile away from a pure $\operatorname{erfc}(z)$ curve, surface-reaction rate limitation where surface concentration lags $C_s$, or formation of an intermediate compound layer with a moving phase boundary.

To distinguish these competing hypotheses in an evidence audit, a researcher must inspect whether profiles at different durations collapse onto a single curve when plotted against $x/\sqrt{t}$ (Boltzmann scaling), check grain-size dependence, and verify single-phase continuity across the depth range. Missing depth-resolved composition data or unknown temperature histories remain unresolved unknowns; missing evidence remains unknown and cannot be replaced by an idealized error-function fit.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) provide link-only scope context for atomic transport and kinetics. No source problems, figures, data or processing schedules are imported here, and this synthetic module provides no operational thermal recipe, standard-specific compliance or material approval.
