# Reversible and sequential kinetics

## Learning objectives

1. Calculate relaxation toward equilibrium in a closed reversible first-order system.
2. Resolve directional constants using relaxation and independent equilibrium composition.
3. Compare a sequential intermediate transient with a simple irreversible disappearance model.

## Disappearance need not reach zero

The irreversible first-order form $A(t) = A_0 e^{-k t}$ assumes the modeled species $\mathrm{A}$ disappears into products without a reverse contribution. A closed reversible first-order system $\mathrm{A} \underset{k_r}{\overset{k_f}{\rightleftharpoons}} \mathrm{B}$ instead couples forward and reverse fluxes under a conserved total concentration $C = A + B$. Substituting $B = C - A$ collapses the ODE into exponential relaxation toward a nonzero equilibrium plateau $A_{\mathrm{eq}}$:

$$
\begin{aligned}
\frac{\mathrm{d}A}{\mathrm{d}t} &= -k_f A + k_r B = -k_f A + k_r(C - A) = -(k_f + k_r)\left(A - \frac{k_r}{k_f + k_r}\,C\right)
                                 = -\lambda\left(A - A_{\mathrm{eq}}\right), \\[6pt]
\lambda &= k_f + k_r, \qquad A_{\mathrm{eq}} = \frac{k_r}{k_f + k_r}\,C, \\[6pt]
A(t) &= A_{\mathrm{eq}} + \left(A_0 - A_{\mathrm{eq}}\right)e^{-\lambda t}, \qquad B(t) = C - A(t).
\end{aligned}
$$

The displacement from equilibrium, $A(t) - A_{\mathrm{eq}}$, decays exponentially at rate $\lambda = k_f + k_r$ even though $A(t)$ itself approaches a nonzero amount $A_{\mathrm{eq}}$.

Stipulate $k_f = 0.048\ \mathrm{min^{-1}}$, $k_r = 0.012\ \mathrm{min^{-1}}$, and total $C = 1.0\ \mathrm{mM}$. Then $\lambda = 0.048 + 0.012 = 0.060\ \mathrm{min^{-1}}$ and $A_{\mathrm{eq}} = \frac{0.012}{0.060}(1.0\ \mathrm{mM}) = 0.20\ \mathrm{mM}$. Starting from $A_0 = 1.0\ \mathrm{mM}$ and $B_0 = 0$ (with $t$ in minutes):

$$
\begin{aligned}
A(t) &= 0.20 + 0.80\,e^{-0.060 t}\ \mathrm{mM}, \\[6pt]
A(20) &= 0.20 + 0.80\,e^{-1.20} \approx 0.440955\ \mathrm{mM}, \qquad
B(20) = 1.0 - A(20) \approx 0.559045\ \mathrm{mM}.
\end{aligned}
$$

Their sum $A(20) + B(20) = 1.0\ \mathrm{mM}$ remains the stipulated total. Repeating the same reversible model from another initial composition changes the displacement amplitude $A_0 - A_{\mathrm{eq}}$ while preserving both $A_{\mathrm{eq}}$ and $\lambda$. Starting below equilibrium ($A_0 < A_{\mathrm{eq}}$) makes $A(t)$ rise rather than fall. Thus the sign of the initial change is a useful check on the conserved-total equation, not evidence that the constants have changed.

## Which half-life?

Two distinct time scales are often confused under the casual label “half-life”: the **displacement half-life** $t_{1/2,\mathrm{disp}}$ (time for $A - A_{\mathrm{eq}}$ to halve, reaching $A = 0.60\ \mathrm{mM}$) versus the **actual half-concentration time** $t_{A=0.50}$ (time for $A$ itself to fall to $0.50\ \mathrm{mM}$):

$$
\begin{aligned}
t_{1/2,\mathrm{disp}} &= \frac{\ln 2}{\lambda} = \frac{\ln 2}{0.060\ \mathrm{min^{-1}}} \approx 11.552453\ \mathrm{min}
  \quad\left(\text{where } A = 0.20 + 0.80\times\frac{1}{2} = 0.60\ \mathrm{mM}\right), \\[6pt]
0.50 &= 0.20 + 0.80\,e^{-0.060\,t_{A=0.50}}
  \implies t_{A=0.50} = -\frac{1}{0.060\ \mathrm{min^{-1}}}\ln\!\left(\frac{0.50 - 0.20}{0.80}\right)
                      = -\frac{\ln(0.375)}{0.060} \approx 16.347154\ \mathrm{min}.
\end{aligned}
$$

These are different questions despite using the phrase half-life in casual discussion. A target below $A_{\mathrm{eq}}$ is never reached in this model from above. A target equal to $A_{\mathrm{eq}}$ is approached asymptotically rather than crossed at a finite time. Always check the target against the equilibrium plateau before taking a logarithm. An invalid or negative logarithm argument is a model-domain warning, not an instruction to ignore the plateau.

## Directional information from two observations

The time dependence determines the sum $\lambda = k_f + k_r$ if the observation and plateau are known. An independent equilibrium ratio $K_c = B_{\mathrm{eq}}/A_{\mathrm{eq}} = k_f/k_r$ determines how that sum partitions into forward and reverse rate constants:

$$
\begin{aligned}
\lambda &= k_f + k_r, \qquad K_c = \frac{B_{\mathrm{eq}}}{A_{\mathrm{eq}}} = \frac{k_f}{k_r} = 4, \\[6pt]
k_r &= \frac{\lambda}{1 + K_c} = \frac{0.060\ \mathrm{min^{-1}}}{1 + 4} = 0.012\ \mathrm{min^{-1}}, \qquad
k_f = \frac{K_c\,\lambda}{1 + K_c} = \frac{4(0.060\ \mathrm{min^{-1}})}{5} = 0.048\ \mathrm{min^{-1}}, \\[6pt]
J_{f,\mathrm{eq}} &= k_f A_{\mathrm{eq}} = (0.048)(0.20) = 0.0096\ \mathrm{mM\ min^{-1}}
                   = (0.012)(0.80) = k_r B_{\mathrm{eq}} = J_{r,\mathrm{eq}}.
\end{aligned}
$$

Forward and reverse equilibrium fluxes both equal $0.0096\ \mathrm{mM/min}$, giving zero net flux while neither microscopic direction has stopped.

The ratio equality assumes a genuinely elementary or effective first-order reversible pair with the stated concentrations and no hidden routes. An equilibrium constant alone supplies no time scale. A relaxation constant alone supplies no unique directional constants unless the equilibrium information or an equivalent constraint is available. Independent measurement matters because a fitted plateau and a signal background can otherwise trade off.

## Observation models

Suppose an instrument reports $y(t) = A(t) + b$ with a common additive background $b$. Its raw plateau is $y_\infty = A_{\mathrm{eq}} + b$. Fitting a raw single exponential to zero treats both physical residual $A_{\mathrm{eq}}$ and reporting background $b$ as disappearing reactant, generally biasing the inferred rate. A separate blank can constrain $b$, but subtracting that blank still leaves the genuine $A_{\mathrm{eq}}$ plateau:

$$
y(t) - b = A(t) \implies \ln\!\left(A(t) - A_{\mathrm{eq}}\right) = \ln\!\left(A_0 - A_{\mathrm{eq}}\right) - \lambda t.
$$

The virtual lab provides both a reference and independent equilibrium composition precisely to separate these questions. Transforming $\ln(A(t) - A_{\mathrm{eq}})$ gives a straight line with slope $-\lambda$ only when the plateau and proportional concentration observation are correctly specified. Close to equilibrium, the displacement is small, so rounding or error becomes large relative to it. A smooth transformed line in constructed data establishes consistency with the construction rather than real noise independence or a uniquely discovered mechanism.

## A sequential alternative

For a separate irreversible chain $\mathrm{A} \overset{k_1}{\longrightarrow} \mathrm{I} \overset{k_2}{\longrightarrow} \mathrm{P}$ with $k_1 = 0.10\ \mathrm{min^{-1}}$, $k_2 = 0.05\ \mathrm{min^{-1}}$, and initial amounts $A_0 = 1$, $I_0 = P_0 = 0$ in arbitrary concentration units, solving the coupled first-order ODEs ($\mathrm{d}A/\mathrm{d}t = -k_1 A$, $\mathrm{d}I/\mathrm{d}t = k_1 A - k_2 I$) yields:

$$
\begin{aligned}
A(t) &= e^{-k_1 t}, \\[4pt]
I(t) &= \frac{k_1}{k_2 - k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right) \quad (k_1 \ne k_2), \\[4pt]
P(t) &= 1 - A(t) - I(t).
\end{aligned}
$$

The sign of $I(t)$ is positive because numerator and denominator signs compensate when $k_1 > k_2$. Setting $\mathrm{d}I/\mathrm{d}t = k_1 A - k_2 I = 0$ locates the transient intermediate peak $t_{\mathrm{peak}}$:

$$
\begin{aligned}
\frac{\mathrm{d}I}{\mathrm{d}t} = 0 &\iff k_1 e^{-k_1 t_{\mathrm{peak}}} = k_2 e^{-k_2 t_{\mathrm{peak}}}
  \implies t_{\mathrm{peak}} = \frac{\ln(k_2 / k_1)}{k_2 - k_1}
                             = \frac{\ln(0.05/0.10)}{0.05 - 0.10}
                             = \frac{\ln 2}{0.05} \approx 13.862944\ \mathrm{min}, \\[6pt]
A(t_{\mathrm{peak}}) &= e^{-2\ln 2} = 0.25, \qquad
I(t_{\mathrm{peak}}) = \frac{k_1}{k_2}A(t_{\mathrm{peak}}) = 0.50, \qquad
P(t_{\mathrm{peak}}) = 1 - 0.25 - 0.50 = 0.25.
\end{aligned}
$$

This transient peak is neither an equilibrium plateau nor a reporting offset. Observing only $\mathrm{A}$ in a sequential chain does not reveal the second constant $k_2$, because $\mathrm{A}$'s own disappearance depends solely on $k_1$. Intermediate or product observations supply additional information.

When $k_1 = k_2$, the displayed difference formula has a removable singularity whose L'Hôpital limit is:

$$
\lim_{k_2 \to k_1} I(t) = k_1 t\,e^{-k_1 t}.
$$

A nearly equal pair can also suffer subtractive numerical cancellation. The model equations or an appropriate limiting expression are preferable to blindly evaluating a tiny denominator. The current worked pair is deliberately separated enough to avoid that numerical problem.

## Worked example

Add the reversible constants to obtain $\lambda = 0.060\ \mathrm{min^{-1}}$ and use the reverse fraction $k_r/\lambda$ to find $A_{\mathrm{eq}} = 0.20\ \mathrm{mM}$. Calculate $A(20) \approx 0.440955\ \mathrm{mM}$ and recover $B(20) \approx 0.559045\ \mathrm{mM}$ from the conserved total. Distinguish displacement half-life ($11.552453\ \mathrm{min}$) from time to $A = 0.50\ \mathrm{mM}$ ($16.347154\ \mathrm{min}$). In the separate sequential chain, differentiate $I(t)$ or set production equal to removal ($k_1 A = k_2 I$), find $t_{\mathrm{peak}} \approx 13.862944\ \mathrm{min}$, and check the conserved amounts $0.25 + 0.50 + 0.25 = 1$. These calculations describe two different kinetic structures.

## Common mistakes

Do not subtract the reporting background and then assume every remaining plateau is an instrument fault. Do not treat a relaxation constant $\lambda = k_f + k_r$ as the forward constant $k_f$. Check target domains and conserved totals.

## Limits of this lesson

All trajectories, species and constants here are synthetic and establish no actual reaction mechanism or storage recommendation. Original explanation has substantial AI assistance. The package remains partial, unreviewed and formative-only.
