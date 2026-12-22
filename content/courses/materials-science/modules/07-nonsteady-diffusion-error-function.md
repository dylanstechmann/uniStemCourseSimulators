# Nonsteady diffusion and error-function concentration profiles

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All alloys, diffusivities, concentrations, solute fluxes and time scales are synthetic fictional models. They are not measured parameters, heat-treatment recipes, thermal cycles or material approvals.

## 1. From steady gradients to transient continuity

Steady-state diffusion (Fick's first law, $J = -D\,\partial C / \partial x$) applies only after a linear concentration profile stabilizes across a fixed slab and local concentration stops changing with time. In nearly all microstructural evolution—surface solute uptake, homogenization of compositional segregation bands, or solute redistribution ahead of a growing precipitate—concentration varies continuously with both position $x$ and elapsed time $t$.

Consider a thin differential slice of unit cross-sectional area between $x$ and $x + \Delta x$ in a one-dimensional medium with no internal chemical sources or sinks. Mass conservation requires that the net rate of solute accumulation inside the slice equal flux entering at $x$ minus flux leaving at $x + \Delta x$:

$$\Delta x\,\frac{\partial C}{\partial t} = J(x, t) - J(x + \Delta x, t) \implies \frac{\partial C}{\partial t} = -\frac{\partial J}{\partial x} = \frac{\partial}{\partial x}\!\left(D\,\frac{\partial C}{\partial x}\right)$$

When the diffusivity $D$ is treated as spatially uniform and independent of composition over the modeled interval, $D$ factors outside the derivative to produce **Fick's second law**:

$$\frac{\partial C}{\partial t} = D\,\frac{\partial^2 C}{\partial x^2}$$

This linear parabolic partial differential equation is an explicitly bounded idealization. Concentrated alloys frequently exhibit composition-dependent diffusivity $D(C)$, grain-boundary short-circuit paths, stress-assisted drift, or moving phase boundaries. All parameters below are synthetic teaching inputs with no instrument operating procedure or heat-treatment recipe implied.

## 2. First-principles derivations: Boltzmann similarity, surface uptake, and coupled paths

### A. Boltzmann–Matano ODE reduction and complementary error function

Model a semi-infinite homogeneous solid ($x \ge 0$) initially at uniform baseline concentration $C(x, 0) = C_0$. For $t > 0$, the surface $x = 0$ is maintained at constant stipulated concentration $C(0, t) = C_s$, while the deep interior remains unperturbed: $C(\infty, t) = C_0$. Because a semi-infinite domain contains no external geometric length scale, $x$ and $t$ collapse onto the single dimensionless **Boltzmann similarity variable**:

$$z \equiv \frac{x}{2\sqrt{D t}}$$

Applying the chain rule with $\frac{\partial z}{\partial t} = -\frac{x}{4 t \sqrt{D t}} = -\frac{z}{2 t}$ and $\frac{\partial z}{\partial x} = \frac{1}{2\sqrt{D t}}$ transforms Fick's second law from a PDE into a second-order linear ODE:

$$\frac{\partial C}{\partial t} = -\frac{z}{2 t}\frac{\mathrm{d}C}{\mathrm{d}z}, \qquad D\,\frac{\partial^2 C}{\partial x^2} = \frac{1}{4 t}\frac{\mathrm{d}^2 C}{\mathrm{d}z^2} \implies \frac{\mathrm{d}^2 C}{\mathrm{d}z^2} + 2 z\,\frac{\mathrm{d}C}{\mathrm{d}z} = 0$$

Let $p(z) \equiv \mathrm{d}C/\mathrm{d}z$. Separating variables gives $\frac{\mathrm{d}p}{p} = -2 z\,\mathrm{d}z$, whose first integral is $p(z) = A_1 e^{-z^2}$. Integrating a second time from $0$ to $z$ yields:

$$C(z) = A_2 + A_1 \int_0^z e^{-u^2}\,\mathrm{d}u = A_2 + \frac{A_1\sqrt{\pi}}{2}\,\operatorname{erf}(z)$$

where the Gaussian error function is defined by $\operatorname{erf}(z) \equiv \frac{2}{\sqrt{\pi}} \int_0^z e^{-u^2}\,\mathrm{d}u$, satisfying $\operatorname{erf}(0) = 0$ and $\operatorname{erf}(\infty) = 1$. Enforcing $C(0) = C_s$ fixes $A_2 = C_s$, and enforcing $C(\infty) = C_0$ fixes $A_1 \sqrt{\pi}/2 = C_0 - C_s$. Rearranging in terms of $\operatorname{erfc}(z) \equiv 1 - \operatorname{erf}(z)$ gives the exact constant-$D$ similarity profile:

$$\frac{C(x, t) - C_0}{C_s - C_0} = 1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{D t}}\right) = \operatorname{erfc}\!\left(\frac{x}{2\sqrt{D t}}\right)$$

$$C(x, t) = C_0 + (C_s - C_0)\left[1 - \operatorname{erf}\!\left(\frac{x}{2\sqrt{D t}}\right)\right]$$

Verify both boundary limits: at $x = 0$, $z = 0$, $\operatorname{erf}(0) = 0$, so $C(0, t) = C_s$; as $x \to \infty$ or $t \to 0^+$ (for $x > 0$), $z \to \infty$, $\operatorname{erf}(z) \to 1$, so $C \to C_0$. The characteristic diffusion length scale is $L_{\text{diff}} = 2\sqrt{D t}$ (at $z = 1$, $\operatorname{erf}(1) \approx 0.8427$, leaving $\approx 15.73\%$ of $(C_s - C_0)$ above baseline). Always state explicitly whether a problem defines diffusion length as $2\sqrt{D t}$ or the 1D root-mean-square walk $\sqrt{D t}$.

### B. Surface flux and cumulative solute uptake $M_{\text{in}}(t)$

Differentiating the $\operatorname{erfc}$ profile at $x = 0$ (using $\frac{\mathrm{d}}{\mathrm{d}z}\operatorname{erf}(z) = \frac{2}{\sqrt{\pi}} e^{-z^2}$) gives the instantaneous surface entry flux:

$$J(0, t) = -D\left.\frac{\partial C}{\partial x}\right|_{x=0} = D(C_s - C_0)\frac{2}{\sqrt{\pi}}\frac{1}{2\sqrt{D t}} = (C_s - C_0)\sqrt{\frac{D}{\pi t}}$$

Notice that $J(0, t)$ decays as $t^{-1/2}$ because the advancing concentration gradient flattens over time. Integrating $J(0, t')$ from $t' = 0$ to $t$ derives the exact cumulative solute uptake per unit surface area $M_{\text{in}}(t)$:

$$M_{\text{in}}(t) = \int_0^t (C_s - C_0)\sqrt{\frac{D}{\pi t'}}\,\mathrm{d}t' = 2(C_s - C_0)\sqrt{\frac{D t}{\pi}}$$

By contrast, when a fixed planar dose $M_0$ (in $\text{mol/m}^2$) is deposited at $x = 0$ and redistributes without further supply (reflecting boundary at $x = 0$ for a semi-infinite half-space), solving Fick's second law yields the **Gaussian thin-film solution** whose surface concentration decays as $t^{-1/2}$:

$$C(x, t) = \frac{M_0}{\sqrt{\pi D t}}\exp\!\left(-\frac{x^2}{4 D t}\right) \quad (x \ge 0,\text{ reflecting surface})$$

### C. Worked synthetic audit and parabolic scaling

Consider a fictional constant-diffusivity alloy with $D = 2.5 \times 10^{-11}\text{ m}^2/\text{s}$ and model duration $t = 3600\text{ s}$. Then $D t = 9.0 \times 10^{-8}\text{ m}^2$, $\sqrt{D t} = 3.0 \times 10^{-4}\text{ m} = 0.30\text{ mm}$, and characteristic depth is $L_{\text{diff}} = 2\sqrt{D t} = \mathbf{0.60\text{ mm}}$.

At depth $x = 0.30\text{ mm}$ with $C_s = 1.20\text{ at.}\%$ and $C_0 = 0.20\text{ at.}\%$, the similarity argument is $z = 0.30 / 0.60 = 0.50$. Using $\operatorname{erf}(0.50) = 0.5205$, $\operatorname{erfc}(0.50) = 0.4795$, giving:

$$C(0.30\text{ mm}, 3600\text{ s}) = 0.20 + (1.20 - 0.20)(0.4795) = \mathbf{0.6795\text{ at.}\%}$$

For a separate molar-concentration scenario with the same $D = 2.5 \times 10^{-11}\text{ m}^2/\text{s}$, $t = 3600\text{ s}$, $C_s = 120\text{ mol/m}^3$, and $C_0 = 20\text{ mol/m}^3$, cumulative solute entry across the surface is:

$$M_{\text{in}} = 2(120 - 20)\frac{3.0 \times 10^{-4}}{\sqrt{\pi}} = \frac{0.060}{\sqrt{\pi}} \approx \mathbf{0.03385\text{ mol/m}^2}$$

Because any fixed relative concentration $(C - C_0)/(C_s - C_0)$ corresponds to a fixed similarity root $z^*$, the iso-concentration depth $x^*$ obeys **parabolic time scaling**:

$$\frac{x^*}{2\sqrt{D t}} = z^* \implies \frac{(x_2^*)^2}{D_2 t_2} = \frac{(x_1^*)^2}{D_1 t_1}$$

Doubling target penetration depth ($x_2^* = 2 x_1^*$) at fixed $D$ requires quadrupling elapsed time ($t_2 = 4 t_1$): if a fictional baseline reaches a target level in $t_1 = 1800\text{ s}$, doubling depth demands $t_2 = 4 \times 1800 = \mathbf{7200\text{ s}}$. Conversely, raising temperature enough to quadruple $D(T) = D_0\exp(-Q/RT)$ achieves the same depth in one-quarter of the time, provided $C_s$ and single-phase assumptions remain intact.

### D. Multicomponent Darken interdiffusion and grain-boundary short circuits

In a binary substitutional couple where species $A$ and $B$ have unequal intrinsic diffusivities ($D_A \ne D_B$), net vacancy flux shifts lattice markers (the **Kirkendall effect**), and the chemical interdiffusivity governing profile spreading follows Darken's first equation:

$$\tilde{D} = X_B D_A + X_A D_B$$

In fine-grained polycrystals of grain size $d$ and boundary width $\delta \approx 0.5\text{ nm}$ (boundary volume fraction $f_{\text{gb}} \approx 3\delta / d$), fast grain-boundary diffusion ($D_{\text{gb}} \gg D_L$, $Q_{\text{gb}} \approx 0.5\,Q_L$) augments lattice transport according to **Hart's effective diffusivity** when lattice diffusion lengths exceed grain size ($2\sqrt{D_L t} \gg d$):

$$D_{\text{eff}} = (1 - f_{\text{gb}}) D_L + f_{\text{gb}} D_{\text{gb}}$$

## 3. Quantitative nonsteady diffusion and Harrison transport regime comparison

| Transport regime | Length-scale criterion | Governing profile / scaling | Dominant physical signature | Primary diagnostic pitfall |
| --- | --- | --- | --- | --- |
| Semi-infinite constant-$C_s$ | $L_{\text{sample}} \gg 2\sqrt{Dt}$ | $C = C_0 + (C_s - C_0)\operatorname{erfc}\!\left(\frac{x}{2\sqrt{Dt}}\right)$ | Profiles collapse vs. $x/\sqrt{t}$; $M_{\text{in}} \propto t^{1/2}$ | Confusing $\sqrt{Dt}$ with $2\sqrt{Dt}$ or using $\operatorname{erf}$ for $\operatorname{erfc}$ |
| Thin-film finite dose | Fixed surface dose $M_0$ | $C = \frac{M_0}{\sqrt{\pi Dt}}\exp\!\left(-\frac{x^2}{4Dt}\right)$ | $\ln C$ linear in $x^2$; surface $C(0,t) \propto t^{-1/2}$ | Applying $\operatorname{erfc}$ when surface supply is depleted |
| Harrison Type A (polycrystal) | $\sqrt{D_L t} \gg d$ (high $T$, long $t$) | Effective single $D_{\text{eff}}$ (Hart equation) | Single apparent $\operatorname{erfc}$ with elevated $D_{\text{eff}}$ | Misattributing $D_{\text{eff}}$ to pure lattice $D_L$ |
| Harrison Type B (polycrystal) | $\delta \ll \sqrt{D_L t} \ll d$ (intermediate $T$) | Lattice bulk + $\ln C \propto x^{6/5}$ tail | Deep non-erfc penetration tail along boundaries | Forcing a single constant-$D$ $\operatorname{erfc}$ fit onto tail |
| Harrison Type C (polycrystal) | $\sqrt{D_L t} \ll \delta$ (low $T$, short $t$) | Pure boundary transport ($D_{\text{gb}}$ only) | Negligible grain-interior solute | Extrapolating high-$T$ lattice $Q_L$ down to low $T$ |

## 4. Failure modes, competing hypotheses, and evidence limits

1. **Failure of constant-$D$ Boltzmann collapse:** If composition profiles measured at two durations fail to collapse onto a single curve when plotted against $x/\sqrt{t}$, then surface-reaction rate limitation (mass-transfer Biot lag where $C(0, t) < C_s$), finite slab impingement ($2\sqrt{Dt} \gtrsim L_{\text{sample}}/2$), or time-varying microstructure violates the semi-infinite constant-$C_s$ model.
2. **Concentration-dependent diffusivity $D(C)$:** Asymmetric diffusion profiles skew sharply away from symmetric $\operatorname{erfc}(z)$ shapes and require graphical Boltzmann–Matano integration rather than a single constant $D$.
3. **Moving phase boundaries and Kirkendall porosity:** Formation of an intermediate intermetallic layer introduces Stefan moving-boundary flux matching across discontinuous solubility jumps, while unequal intrinsic fluxes ($D_A \ne D_B$) can condense excess vacancies into Kirkendall voids near the weld plane.
4. **Non-operational evidence boundary:** Missing depth-resolved composition records, unknown grain sizes, or unmeasured thermal histories remain unresolved unknowns; missing evidence remains unknown and cannot be replaced by an idealized error-function fit. No heat-treatment recipe, furnace atmosphere, standard-specific compliance, or material approval is provided.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) provide link-only scope context for atomic transport; no source prose, dataset, or operational processing schedule is imported.
