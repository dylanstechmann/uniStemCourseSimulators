# Ligand-exchange kinetics and mechanism discrimination

A saturating rate curve can arise from more than one microscopic scheme. To distinguish candidate mechanisms, derive their observation equations, identify the approximations and choose a comparison on which their predictions differ. This reading extends [mechanism inference](10-rate-laws-and-mechanism-inference.md), [reversible/sequential kinetics](11-reversible-and-sequential-kinetics.md) and the coordination strand with two original reduced models. Species are fictional and the discussion concerns mathematical evidence, not an experimental procedure.

## A dissociation-and-capture candidate

Let complex $\mathrm{ML}$ release ligand $\mathrm{L}$ to form a reactive intermediate $\mathrm{M}$ with first-order rate constant $k_d$. The intermediate can recombine with free $\mathrm{L}$ at rate $k_r[\mathrm{M}][\mathrm{L}]$ or be captured by free entering ligand $\mathrm{Y}$ at rate $k_c[\mathrm{M}][\mathrm{Y}]$, forming $\mathrm{MY}$:

$$
\mathrm{ML} \underset{k_r}{\overset{k_d}{\rightleftharpoons}} \mathrm{M} + \mathrm{L}, \qquad
\mathrm{M} + \mathrm{Y} \overset{k_c}{\longrightarrow} \mathrm{MY}.
$$

Treat free $[\mathrm{L}]$ and $[\mathrm{Y}]$ as independently held constant over a short low-conversion observation window. Applying the steady-intermediate approximation ($\mathrm{d}[\mathrm{M}]/\mathrm{d}t \approx 0$) and taking $[\mathrm{ML}] \approx C_T$ (the unconverted metal total when $[\mathrm{M}] \ll [\mathrm{ML}]$) gives the reduced observed rate constant $k_{\mathrm{obs}}$:

$$
\begin{aligned}
\frac{\mathrm{d}[\mathrm{M}]}{\mathrm{d}t}
  &= k_d[\mathrm{ML}] - \left(k_r[\mathrm{L}] + k_c[\mathrm{Y}]\right)[\mathrm{M}] \approx 0
  \implies [\mathrm{M}] \approx \frac{k_d[\mathrm{ML}]}{k_r[\mathrm{L}] + k_c[\mathrm{Y}]}, \\[6pt]
\frac{\mathrm{d}[\mathrm{MY}]}{\mathrm{d}t}
  &= k_c[\mathrm{Y}][\mathrm{M}] \approx \frac{k_d k_c[\mathrm{Y}]}{k_r[\mathrm{L}] + k_c[\mathrm{Y}]}\,[\mathrm{ML}]
  \implies k_{\mathrm{obs}} \approx \frac{k_d k_c[\mathrm{Y}]}{k_r[\mathrm{L}] + k_c[\mathrm{Y}]}.
\end{aligned}
$$

This result follows from the selected scheme plus the reservoir, time-scale and small-intermediate assumptions. It is not a universally valid rate law for every ligand substitution. Immediately after a different initial preparation, before intermediate relaxation, the steady-state expression can fail. At substantial conversion, product reversal, ligand release and changing pools may also matter.

The relaxation time scale of the intermediate and its steady-state population ratio relative to $\mathrm{ML}$ quantify the approximation domain:

$$
\tau_{\mathrm{int}} \approx \frac{1}{k_r[\mathrm{L}] + k_c[\mathrm{Y}]}, \qquad
\frac{[\mathrm{M}]}{[\mathrm{ML}]} \approx \frac{k_d}{k_r[\mathrm{L}] + k_c[\mathrm{Y}]} \le \frac{k_d}{k_r[\mathrm{L}]}.
$$

Compare $\tau_{\mathrm{int}}$ with the slower conversion scale $1/k_{\mathrm{obs}}$ and report the ratio $[\mathrm{M}]/[\mathrm{ML}]$ before invoking the approximation. A small derivative and a small concentration are related assumptions here but are not identical mathematical statements.

## A distinct association candidate

Now let $\mathrm{ML}$ bind $\mathrm{Y}$ rapidly and reversibly to form an encounter/associative intermediate $\mathrm{I}$, followed by slow conversion of $\mathrm{I}$ to $\mathrm{MY} + \mathrm{L}$ with coefficient $k_{\mathrm{turn}}$:

$$
\mathrm{ML} + \mathrm{Y} \overset{K_A}{\rightleftharpoons} \mathrm{I} \overset{k_{\mathrm{turn}}}{\longrightarrow} \mathrm{MY} + \mathrm{L}, \qquad
K_A = \frac{[\mathrm{I}]}{[\mathrm{ML}][\mathrm{Y}]}.
$$

Here the unconverted metal pool includes both bound and unbound parent states, $C_T = [\mathrm{ML}] + [\mathrm{I}]$, not just $[\mathrm{ML}]$. Partitioning $C_T$ using $[\mathrm{I}] = K_A[\mathrm{Y}][\mathrm{ML}]$ yields the saturating rate law:

$$
\begin{aligned}
C_T &= [\mathrm{ML}] + [\mathrm{I}] = [\mathrm{ML}]\,(1 + K_A[\mathrm{Y}])
  \implies [\mathrm{I}] = C_T\,\frac{K_A[\mathrm{Y}]}{1 + K_A[\mathrm{Y}]}, \\[6pt]
\frac{\mathrm{d}[\mathrm{MY}]}{\mathrm{d}t} &= k_{\mathrm{turn}}[\mathrm{I}] = k_{\mathrm{obs}}\,C_T
  \implies k_{\mathrm{obs}} \approx k_{\mathrm{turn}}\,\frac{K_A[\mathrm{Y}]}{1 + K_A[\mathrm{Y}]}.
\end{aligned}
$$

Free $[\mathrm{Y}]$ is again held constant and the rapid pre-equilibrium needs its own time-scale justification. A substantial intermediate fraction is permitted in this derivation because $[\mathrm{I}]$ is included in $C_T$. Neglecting $[\mathrm{I}]$ while using this saturation expression would mix inconsistent assumptions. The thermodynamic binding parameter $K_A$ does not alone specify the speed of association and dissociation.

## Two schemes can give the same reduced curve

Dividing numerator and denominator of the dissociative $k_{\mathrm{obs}}$ by $k_r[\mathrm{L}]$ reveals an exact algebraic isomorphism with the associative hyperbola whenever $k_{\mathrm{turn}} = k_d$ and $K_A = k_c / (k_r[\mathrm{L}])$:

$$
\begin{aligned}
k_{\mathrm{obs}}^{(D)} &= \frac{k_d\,\dfrac{k_c}{k_r[\mathrm{L}]}[\mathrm{Y}]}{1 + \dfrac{k_c}{k_r[\mathrm{L}]}[\mathrm{Y}]}
                        = k_{\mathrm{turn}}\,\frac{K_A[\mathrm{Y}]}{1 + K_A[\mathrm{Y}]}
                        = k_{\mathrm{obs}}^{(A)}
  \quad\text{when } k_{\mathrm{turn}} = k_d,\ K_A = \frac{k_c}{k_r[\mathrm{L}]}.
\end{aligned}
$$

For a worked fictional dissociation model, stipulate $k_d = 0.0004\ \mathrm{s^{-1}}$, $k_r[\mathrm{L}] = 0.06\ \mathrm{s^{-1}}$, and $k_c = 100\ \mathrm{L\ mol^{-1}\ s^{-1}}$. Algebra gives the identical reduced hyperbola as the association model with $k_{\mathrm{turn}} = 0.0004\ \mathrm{s^{-1}}$ and $K_A = 100/0.06\ \mathrm{L/mol}$:

$$
\begin{aligned}
[\mathrm{Y}] = 0.0006\ \mathrm{mol/L}:\quad &
  k_{\mathrm{obs}} = \frac{(0.0004)(100)(0.0006)}{0.06 + (100)(0.0006)} = \frac{(0.0004)(0.06)}{0.12} = 0.0002\ \mathrm{s^{-1}}, \\[4pt]
[\mathrm{Y}] = 0.0012\ \mathrm{mol/L}:\quad &
  k_{\mathrm{obs}} = \frac{(0.0004)(0.12)}{0.06 + 0.12} \approx 0.00026667\ \mathrm{s^{-1}}, \\[4pt]
[\mathrm{Y}] \to \infty:\quad &
  k_{\mathrm{obs}} \to k_d = k_{\mathrm{turn}} = 0.0004\ \mathrm{s^{-1}}.
\end{aligned}
$$

The original [ligand-exchange-reference.csv](../assignments/ligand-exchange-reference.csv) provides four reduced-model values rounded to eight decimal places. They are analytic teaching outputs, not independent experimental replicates and not exact integration of both microscopic schemes. A perfect fit to this table therefore cannot establish a unique mechanism. In the dissociation approximation, even at $[\mathrm{Y}] = 0$ the intermediate-to-$\mathrm{ML}$ ratio is at most $0.0004/0.06 \approx 0.00667$; it is small but not identically zero. A full kinetic model can differ slightly from the reduced observation equation.

## Find a comparison that separates predictions

At fixed $[\mathrm{Y}] = 0.0006\ \mathrm{mol/L}$, double free $[\mathrm{L}]$ so that $k_r[\mathrm{L}]$ rises from $0.06$ to $0.12\ \mathrm{s^{-1}}$:

$$
\begin{aligned}
\text{Dissociation model } (k_r[\mathrm{L}] = 0.12\ \mathrm{s^{-1}}):\quad &
  k_{\mathrm{obs}}^{(D)} = \frac{0.0004 \times 0.06}{0.12 + 0.06}
                         = \frac{0.0004}{3} \approx 0.00013333\ \mathrm{s^{-1}}, \\[6pt]
\text{Association model (no } [\mathrm{L}]\text{ term)}:\quad &
  k_{\mathrm{obs}}^{(A)} = 0.0002\ \mathrm{s^{-1}} \quad (\text{unchanged}).
\end{aligned}
$$

Doubling free $[\mathrm{L}]$ suppresses the dissociative rate by a factor of $2/3$ (from $0.0002$ to $0.00013333\ \mathrm{s^{-1}}$) through enhanced back-capture of $\mathrm{M}$, whereas in the stipulated simple association candidate free $[\mathrm{L}]$ is absent from the reduced rate law, leaving $k_{\mathrm{obs}}$ unchanged. This is a discriminating prediction under the declared schemes, not proof that all real associative paths ignore leaving ligand.

A proposed study should name an endpoint, a controlled comparison and the contrasting possible results. Measuring only more points on the already shared $[\mathrm{Y}]$ hyperbola does not resolve a structural ambiguity. Effects of $\mathrm{L}$ on activity, speciation or additional reactions could invalidate the simple comparison, so a mechanistic conclusion would need independent checks on those assumptions. Distinguish identification of a reduced parameter combination from identification of each microscopic coefficient.

## Low and high concentration limits

Both reduced models share identical asymptotic limits and half-plateau location:

$$
\begin{aligned}
\text{Low } [\mathrm{Y}]:\quad &
  k_{\mathrm{obs}}^{(D)} \approx \frac{k_d k_c}{k_r[\mathrm{L}]}[\mathrm{Y}]
  \quad\left(k_c[\mathrm{Y}] \ll k_r[\mathrm{L}]\right), \qquad
  k_{\mathrm{obs}}^{(A)} \approx k_{\mathrm{turn}} K_A[\mathrm{Y}]
  \quad\left(K_A[\mathrm{Y}] \ll 1\right), \\[6pt]
\text{High } [\mathrm{Y}]:\quad &
  k_{\mathrm{obs}}^{(D)} \to k_d, \qquad k_{\mathrm{obs}}^{(A)} \to k_{\mathrm{turn}}, \\[6pt]
\text{Half-plateau}:\quad &
  [\mathrm{Y}]_{1/2} = \frac{k_r[\mathrm{L}]}{k_c} = \frac{1}{K_A} = 0.0006\ \mathrm{mol/L}.
\end{aligned}
$$

When $k_c[\mathrm{Y}] \ll k_r[\mathrm{L}]$, the dissociation model is linear in $[\mathrm{Y}]$ and inverse in $[\mathrm{L}]$; when capture dominates, $k_{\mathrm{obs}}$ approaches $k_d$. The association model is likewise linear at $K_A[\mathrm{Y}] \ll 1$ and approaches $k_{\mathrm{turn}}$ at high $[\mathrm{Y}]$. A plateau alone therefore does not reveal whether an intermediate formed by dissociation or association. The matching half-plateau concentrations $[\mathrm{Y}]_{1/2} = k_r[\mathrm{L}]/k_c = 1/K_A$ are another expression of the same reduced-curve ambiguity. Report both the algebra and the boundary conditions. A formation constant from an equilibrium measurement, a relaxation time and a conversion rate are different data types and should not be freely substituted for one another.

## Verify the reduction

For a computational extension, integrate the full intermediate equations with reservoirs held fixed, compare early transient and low-conversion windows with the reduced expression, and track metal conservation. Then relax the reservoir assumptions and state how the equations change. The [mechanism-evidence assignment](../assignments/coursework-02-mechanism-evidence.md) supplies a new parameter set and asks for this approximation/identifiability audit.

The [MIT OCW 5.111SC Fall 2014 syllabus](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/syllabus/) and [5.112 Fall 2005 calendar](https://ocw.mit.edu/courses/5-112-principles-of-chemical-science-fall-2005/pages/calendar/) are link-only scope references for kinetics, coordination and ligand substitution. The schemes, derivations, parameter sets and table are original and developed with substantial AI assistance; no source problem, prose or data was imported. Real mechanism assignment, full coordination kinetics, qualified review and measured workload remain outside this selected model. The package is partial and unreviewed.
