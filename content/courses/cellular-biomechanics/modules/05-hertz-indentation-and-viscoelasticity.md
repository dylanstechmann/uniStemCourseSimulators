# Measuring how stiff a cell is: Hertz indentation, viscoelastic relaxation and what a single modulus hides

Cells sense and respond to mechanical cues, and their own stiffness changes with differentiation, disease and age. Measuring that stiffness is harder than it looks. A cell is soft, heterogeneous, and both elastic and viscous: it springs back like a solid on short time scales and flows like a liquid on long ones. This lesson extracts a Young's modulus from an atomic force microscope (AFM) indentation using the Hertz model, then uses simple spring-and-dashpot models to show why the number depends on how fast you push.

## Learning objectives

By the end of this lesson, you should be able to:

1. Estimate an apparent Young's modulus from an indentation force and depth with the Hertz model for a spherical tip, stating its assumptions.
2. Calculate stress relaxation and the relaxation time for a Maxwell element and the instantaneous and long-time moduli of a standard linear solid.
3. Evaluate why reported cell moduli differ between methods and loading rates, and what must be reported for a value to be comparable.

## The Hertz model for indentation

Consider a rigid spherical indenter of radius $R$ pressed by an indentation depth $\delta \ll R$ into a flat, homogeneous, linearly elastic, isotropic half-space with Young's modulus $E$ and Poisson's ratio $\nu$. In Hertzian contact mechanics, the reduced (effective) elastic modulus $E^*$ combines tip and sample compliance; because an AFM bead is orders of magnitude stiffer than a cell ($E_{\mathrm{tip}} \gg E$), the reduced modulus simplifies to

$$
\frac{1}{E^*} = \frac{1 - \nu_{\mathrm{tip}}^2}{E_{\mathrm{tip}}} + \frac{1 - \nu^2}{E} \approx \frac{1 - \nu^2}{E} \implies E^* = \frac{E}{1 - \nu^2}.
$$

With circular contact radius $a = \sqrt{R\delta}$, integrating the semi-ellipsoidal Hertz pressure profile $p(r) = p_0 \sqrt{1 - r^2/a^2}$ over the contact circle yields the force–indentation law and its inverted form for Young's modulus:

$$
F = \frac{4}{3}\,E^*\sqrt{R}\,\delta^{3/2} = \frac{4}{3}\,\frac{E}{1 - \nu^2}\,\sqrt{R}\,\delta^{3/2}, \qquad E = \frac{3 F (1 - \nu^2)}{4 \sqrt{R}\,\delta^{3/2}}.
$$

Cells are mostly water and are usually treated as nearly incompressible on fast loading scales, $\nu \approx 0.5$, for which $1 - \nu^2 = 0.75$ and $E^* = \frac{4}{3}E$.

**Synthetic AFM measurement:** a bead tip of radius $R = 2.5\;\mu\mathrm{m} = 2.5 \times 10^{-6}\;\mathrm{m}$ indents a depth $\delta = 0.5\;\mu\mathrm{m} = 5.0 \times 10^{-7}\;\mathrm{m}$ with a force $F = 0.3\;\mathrm{nN} = 3.0 \times 10^{-10}\;\mathrm{N}$. Taking $\nu = 0.5$:

$$
E = \frac{3 \times (3.0 \times 10^{-10}\;\mathrm{N}) \times (1 - 0.5^2)}{4 \sqrt{2.5 \times 10^{-6}\;\mathrm{m}}\,(5.0 \times 10^{-7}\;\mathrm{m})^{3/2}} = 302\;\mathrm{Pa},
$$

about $0.3\;\mathrm{kPa}$. Because force scales as $F \propto \delta^{3/2}$, doubling the indentation from $0.5\;\mu\mathrm{m}$ to $1.0\;\mu\mathrm{m}$ multiplies the force by $2^{3/2} \approx 2.828$:

$$
F(1.0\;\mu\mathrm{m}) = (0.3\;\mathrm{nN})\left(\frac{1.0}{0.5}\right)^{3/2} \approx 0.85\;\mathrm{nN},
$$

not twice the force. Plotting $\ln F$ against $\ln \delta$ (or $F^{2/3}$ against $\delta$) tests whether the entire curve obeys the Hertzian $3/2$ power law:

$$
\ln F = \ln\!\left(\frac{4}{3}\,E^*\sqrt{R}\right) + \frac{3}{2}\ln\delta.
$$

The assumptions matter. A cell is not an infinite half-space: if the indentation exceeds about $10\%$ of cell height ($\delta / h \gtrsim 0.10$), the rigid culture substrate beneath increases the apparent modulus. The cell is not homogeneous: the nucleus, cortex, and cytoplasm differ, so $E$ depends on indentation location. And the cell is not purely elastic.

## Viscoelasticity: springs and dashpots

An elastic spring ($\sigma = E\varepsilon$) stores mechanical energy; a viscous dashpot ($\sigma = \eta\dot{\varepsilon}$) dissipates it. Combining them gives linear viscoelastic constitutive laws with explicit relaxation moduli $E(t)$ (under step strain $\varepsilon_0$) and creep compliances $J(t)$ (under step stress $\sigma_0$).

**Maxwell element** (spring $E$ and dashpot $\eta$ in series): stresses are equal and strain rates sum, $\dot{\varepsilon} = \dot{\sigma}/E + \sigma/\eta$. Holding strain constant ($\dot{\varepsilon} = 0$) gives a first-order decay with relaxation time $\tau = \eta / E$:

$$
\sigma(t) = \sigma_0\,e^{-t/\tau}, \qquad \tau = \frac{\eta}{E}, \qquad J_M(t) = \frac{1}{E} + \frac{t}{\eta}.
$$

With synthetic $\eta = 2 \times 10^3\;\mathrm{Pa}\cdot\mathrm{s}$ and $E = 10^3\;\mathrm{Pa}$, the relaxation time is $\tau = 2.0\;\mathrm{s}$, and an initial stress of $\sigma_0 = 100\;\mathrm{Pa}$ decays after $t = 5\;\mathrm{s}$ to

$$
\sigma(5\;\mathrm{s}) = 100\,e^{-5/2.0}\;\mathrm{Pa} \approx 8.2\;\mathrm{Pa}.
$$

The Maxwell element eventually relaxes completely ($\lim_{t \to \infty} \sigma(t) = 0$), like a viscoelastic liquid. (By contrast, a **Kelvin–Voigt element**, placing spring and dashpot in parallel, obeys $\sigma = E\varepsilon + \eta\dot{\varepsilon}$ with creep compliance $J_{\mathrm{KV}}(t) = E^{-1}(1 - e^{-t/\tau})$, describing delayed solid-like recovery rather than stress relaxation.)

**Standard linear solid** (a spring $E_1$ in parallel with a Maxwell arm $E_2, \eta$): total stress is $\sigma = E_1\varepsilon + \sigma_M$, yielding the constitutive ODE and step-strain relaxation modulus

$$
\begin{aligned}
\sigma + \tau\,\dot{\sigma} &= E_1\varepsilon + \tau(E_1 + E_2)\,\dot{\varepsilon}, \qquad \tau = \frac{\eta}{E_2}, \\
E_{\mathrm{SLS}}(t) &= \frac{\sigma(t)}{\varepsilon_0} = E_1 + E_2\,e^{-t/\tau}.
\end{aligned}
$$

Suddenly strained, it first resists with the **instantaneous modulus** $E(0^+) = E_1 + E_2 = 400 + 800 = 1200\;\mathrm{Pa}$, then relaxes with $\tau = \eta / E_2 = 2\;\mathrm{s}$ toward the **long-time modulus** $E(\infty) = E_1 = 400\;\mathrm{Pa}$. Cells often behave like this over limited time windows, whereas over wider ranges their relaxation often follows a weak power law, $E(t) = E_0 (t/t_0)^{-\beta}$ ($0 < \beta < 1$), reflecting a broad spectrum of relaxation times rather than a single $\tau$.

## Why the "stiffness of a cell" is not one number

Indenting fast ($\mathrm{De} = \tau / t_{\mathrm{indent}} \gg 1$) probes the instantaneous response $E_1 + E_2$; indenting slowly ($\mathrm{De} \ll 1$) lets the Maxwell arm relax so only $E_1$ resists. A standard-linear-solid cell indented in much less than $2\;\mathrm{s}$ appears $(E_1 + E_2)/E_1 = 1200/400 = 3$ times stiffer than when indented slowly. Methods also differ in time scale and in which structure they load: AFM with a sharp tip probes the cortex locally, a large bead averages over more of the cell, and micropipette aspiration or optical stretching deforms the whole cell. Published cell moduli therefore span orders of magnitude for the same cell type. A value is comparable only if the method, tip geometry, indentation depth, loading rate, location on the cell, model used, and fitting range are reported with it.

## Common mistakes

- Fitting Hertz to indentations that are a large fraction of cell height ($\delta / h > 0.1$), which mixes in the substrate.
- Using a cone or pyramid tip with the sphere formula; each indenter geometry has its own force–depth power law.
- Comparing moduli measured at different loading rates as if they were the same quantity.
- Reporting a single mean across cells without the spread, which hides real heterogeneity between cells.

## Worked example

**Problem.** Two labs measure the same synthetic cell type. Lab A indents at a rate that completes in $t_A = 0.5\;\mathrm{s}$ and reports $1200\;\mathrm{Pa}$; Lab B holds each indentation for $t_B = 60\;\mathrm{s}$ and reports $400\;\mathrm{Pa}$. Are the results contradictory?

**Step 1: time scales.** The relaxation time is $\tau = 2\;\mathrm{s}$. Comparing observation times via the Deborah number $\mathrm{De} = \tau / t_{\mathrm{obs}}$:

$$
\mathrm{De}_A = \frac{2\;\mathrm{s}}{0.5\;\mathrm{s}} = 4 \gg 1 \;\;(\text{short-time regime}), \qquad \mathrm{De}_B = \frac{2\;\mathrm{s}}{60\;\mathrm{s}} = \frac{1}{30} \ll 1 \;\;(\text{long-time regime}).
$$

Lab A probes the near-instantaneous modulus $E_1 + E_2$; Lab B probes the equilibrium modulus $E_1$.

**Step 2: model check.** With $E_1 = 400\;\mathrm{Pa}$ and $E_2 = 800\;\mathrm{Pa}$, the standard linear solid predicts

$$
E_{\mathrm{SLS}}(0^+) = E_1 + E_2 = 1200\;\mathrm{Pa}, \qquad E_{\mathrm{SLS}}(60\;\mathrm{s}) = 400 + 800\,e^{-60/2} \approx 400\;\mathrm{Pa},
$$

matching both values.

**Step 3: conclusion.** The results are consistent; they report different regimes of one viscoelastic response. A useful comparison reports the relaxation curve or the moduli at stated time scales, not a single "stiffness".

## Limits of this lesson

All forces, depths and material constants are synthetic. The models are idealized; real cells are active, remodel during measurement, and can stiffen with strain.
