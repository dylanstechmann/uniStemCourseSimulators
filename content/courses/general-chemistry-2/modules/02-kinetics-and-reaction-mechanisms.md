# Kinetics and reaction mechanisms

## Learning objectives

After this reading, you should be able to:

1. Infer reaction order from controlled rate data and explain why a balanced overall equation usually does not determine the rate law.
2. Relate a rate constant to temperature with the Arrhenius model, using kelvin and consistent energy units.

## What a reaction rate measures

Chemical kinetics describes how quickly composition changes and how that change depends on conditions. For a dissolved reactant $\mathrm{A}$, its concentration usually falls with time, so its disappearance rate is written with a minus sign: average rate of disappearance $= -\Delta[\mathrm{A}]/\Delta t$. A product concentration usually rises, so its formation rate is $+\Delta[\mathrm{P}]/\Delta t$. These average rates use a finite time interval; the instantaneous rate is the limiting slope at one moment on a concentration-versus-time curve. Concentration rate commonly has units $\mathrm{mol\ L^{-1}\ s^{-1}}$, although the time unit can be minutes or another stated unit.

For the overall reaction $a\,\mathrm{A} + b\,\mathrm{B} \rightarrow c\,\mathrm{C}$, the stoichiometrically normalized reaction rate connects every species' change to a single extent rate:

$$
\begin{aligned}
r_{\mathrm{avg}} &= -\frac{1}{a}\frac{\Delta[\mathrm{A}]}{\Delta t}
                  = -\frac{1}{b}\frac{\Delta[\mathrm{B}]}{\Delta t}
                  = +\frac{1}{c}\frac{\Delta[\mathrm{C}]}{\Delta t}, \\[6pt]
r &= \lim_{\Delta t \to 0} r_{\mathrm{avg}}
   = -\frac{1}{a}\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t}
   = -\frac{1}{b}\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t}
   = +\frac{1}{c}\frac{\mathrm{d}[\mathrm{C}]}{\mathrm{d}t}.
\end{aligned}
$$

The stoichiometric coefficients connect rates of change of different species. They do not, by themselves, provide the powers in the kinetic rate law. This distinction matters whenever a question gives the rate of one species but asks for the reaction rate or a different species' rate.

## The experimental rate law

At fixed temperature and other controlled conditions, many reactions can be described over a specified range by a power-law rate expression:

$$
r = k\,[\mathrm{A}]^m[\mathrm{B}]^n, \qquad \text{overall order} = m + n.
$$

The exponents $m$ and $n$ are reaction orders with respect to $\mathrm{A}$ and $\mathrm{B}$; their sum is the overall order for this rate law. The constant $k$ is the rate constant at the stated temperature and medium. The rate law is an empirical model: experiments determine whether it applies and what its exponents are. The equation is not a universal law for every concentration range or mechanism.

Initial-rate comparisons provide one way to infer orders while minimizing the complication that concentrations drift during a run. Suppose a synthetic data set gives these initial observations:

| Trial | $[\mathrm{A}]\ (\mathrm{M})$ | $[\mathrm{B}]\ (\mathrm{M})$ | Initial rate $(\mathrm{M\ s^{-1}})$ |
|---|---:|---:|---:|
| 1 | 0.10 | 0.10 | 0.0020 |
| 2 | 0.20 | 0.10 | 0.0040 |
| 3 | 0.10 | 0.20 | 0.0080 |

Forming pairwise ratios of initial rates cancels $k$ and any reactant whose concentration is held fixed:

$$
\begin{aligned}
\frac{r_2}{r_1} &= \left(\frac{[\mathrm{A}]_2}{[\mathrm{A}]_1}\right)^m \left(\frac{[\mathrm{B}]_2}{[\mathrm{B}]_1}\right)^n
                 = \left(\frac{0.20}{0.10}\right)^m (1)^n = 2^m = \frac{0.0040}{0.0020} = 2 \implies m = 1, \\[6pt]
\frac{r_3}{r_1} &= \left(\frac{[\mathrm{A}]_3}{[\mathrm{A}]_1}\right)^m \left(\frac{[\mathrm{B}]_3}{[\mathrm{B}]_1}\right)^n
                 = (1)^m \left(\frac{0.20}{0.10}\right)^n = 2^n = \frac{0.0080}{0.0020} = 4 \implies n = 2.
\end{aligned}
$$

Comparing trials $1$ and $2$ doubles $[\mathrm{A}]$ while holding $[\mathrm{B}]$ fixed and doubles the rate, so this data set is first order in $\mathrm{A}$. Comparing trials $1$ and $3$ doubles $[\mathrm{B}]$ while holding $[\mathrm{A}]$ fixed and quadruples the rate, so it is second order in $\mathrm{B}$. The resulting model is $r = k[\mathrm{A}][\mathrm{B}]^2$, third order overall. Using trial $1$ to determine $k$ and its units:

$$
k = \frac{r_1}{[\mathrm{A}]_1[\mathrm{B}]_1^2}
  = \frac{0.0020\ \mathrm{M\,s^{-1}}}{(0.10\ \mathrm{M})(0.10\ \mathrm{M})^2}
  = 2.0\ \mathrm{M^{-2}\,s^{-1}}.
$$

The units of $k$ follow from requiring the rate law to produce concentration per time: for overall order $p$, $k$ carries units $\mathrm{M}^{1-p}\,\mathrm{time}^{-1}$. A first-order rate constant has units of inverse time, while a second-order rate constant commonly has units $\mathrm{M^{-1}\,time^{-1}}$.

When more than one concentration changes between two trials, a simple rate ratio does not isolate one exponent. Choose pairs that hold all but one reactant constant, or solve the simultaneous ratio equations explicitly. Repeat measurements and uncertainty matter: small noisy differences should not be treated as exact powers. A fitted order describes the observed behavior under tested conditions; it is not necessarily a molecular count or a whole-number exponent.

## Connecting rate and temperature

For many reactions over a limited temperature interval, the Arrhenius model relates the rate constant to absolute temperature:

$$
k(T) = A \exp\!\left(-\frac{E_a}{R T}\right) \iff \ln k(T) = \ln A - \frac{E_a}{R}\,\frac{1}{T}.
$$

Here $E_a$ is an activation energy, $R$ is the gas constant, $T$ is in kelvin, and $A$ is a model parameter called the pre-exponential factor. The exponential term summarizes the strong effect of the energy barrier on the fraction of suitably energetic molecular encounters. This model is useful but approximate; its parameters or dominant pathway can change outside the studied range.

Comparing two temperatures $T_1$ and $T_2$ cancels $A$ when $A$ and $E_a$ are treated as constant over the interval:

$$
\ln\!\left(\frac{k_2}{k_1}\right) = \ln k_2 - \ln k_1 = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right).
$$

The temperatures must be in kelvin, and $E_a$ and $R$ must use matching energy units. For a synthetic reaction with $E_a = 50.0\ \mathrm{kJ\ mol^{-1}}$, compare $T_1 = 298\ \mathrm{K}$ and $T_2 = 308\ \mathrm{K}$. Convert $E_a$ to $50{,}000\ \mathrm{J\ mol^{-1}}$ to match $R = 8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}$:

$$
\begin{aligned}
\ln\!\left(\frac{k_{308}}{k_{298}}\right)
  &= \frac{50{,}000\ \mathrm{J\,mol^{-1}}}{8.314\ \mathrm{J\,mol^{-1}\,K^{-1}}}
     \left(\frac{1}{298\ \mathrm{K}} - \frac{1}{308\ \mathrm{K}}\right)
   \approx 6013.95\ \mathrm{K} \times 1.0895 \times 10^{-4}\ \mathrm{K^{-1}}
   \approx 0.655, \\[6pt]
\frac{k_{308}}{k_{298}} &\approx e^{0.655} \approx 1.93.
\end{aligned}
$$

Under this model, the rate constant at $308\ \mathrm{K}$ is about $1.93$ times the rate constant at $298\ \mathrm{K}$. This is a ratio, not an absolute rate, and an actual measured rate also depends on reactant concentrations and the applicable rate law.

The formula also predicts a larger $k$ at the higher temperature for a positive $E_a$ (since $T_2 > T_1 \implies T_1^{-1} - T_2^{-1} > 0$). A ratio below one in this comparison usually signals swapped temperatures, an incorrect sign, or a kelvin/unit error. Celsius values cannot be substituted directly into the reciprocal-temperature expression.

## Mechanisms: possible steps behind an overall equation

A reaction mechanism is a proposed sequence of elementary steps whose sum gives the observed overall reaction. A species formed in one step and consumed in another is an intermediate; it cancels when the steps are added and should not remain in the net equation. The balanced overall equation records net stoichiometry, but usually does not say which collisions occur in each elementary step or in what order.

The distinction explains an important exception about rate-law powers. For a single elementary step, its molecular event gives a rate expression in terms of the reactants in that step. For example, if the elementary event $\mathrm{A} + \mathrm{B} \rightarrow \text{products}$ is the rate-controlling event, a rate proportional to $[\mathrm{A}][\mathrm{B}]$ can be plausible for that step. But a multistep reaction’s experimentally observed rate law cannot in general be read from the coefficients of its overall equation. A slow step may be preceded by a rapid equilibrium, followed by another step, or involve an intermediate whose concentration must be related to measurable reactants. A proposed mechanism must be consistent with both the net stoichiometry and observed kinetic evidence; matching one rate law alone rarely proves a unique pathway.

The phrase rate-determining step is a useful introductory shorthand for a step that constrains the observed rate. It is not a license to ignore faster preceding equilibria or to assume every mechanism consists of one slow and several irrelevant fast steps. Mechanism analysis often requires combining stepwise kinetics with conservation, equilibrium relations, or experimental tests. The dedicated rate-law and mechanism lesson later in this course develops those derivations in more depth.

## Collision theory and catalysts

Collision theory gives a molecular picture for why a reaction has an activation barrier: reacting particles must encounter one another in a suitable arrangement and with sufficient energy to reach a reactive configuration. Raising temperature increases the fraction of encounters with enough energy for many activated processes, which helps explain the Arrhenius trend. Orientation, solvent, and other environmental details can also affect the measured rate, so collision theory is a model rather than a complete description of every solution reaction.

A catalyst provides an alternative pathway with a lower activation barrier ($E_{a,\mathrm{cat}} < E_{a,\mathrm{uncat}}$) and therefore lowers both forward and reverse barriers by the same amount $\Delta E_a$, accelerating rates in both directions of a reversible reaction while leaving the equilibrium constant unchanged:

$$
\begin{aligned}
E_{a,\mathrm{f}}^{\mathrm{cat}} - E_{a,\mathrm{r}}^{\mathrm{cat}}
  &= \Delta H^\circ_{\mathrm{rxn}}
   = E_{a,\mathrm{f}}^{\mathrm{uncat}} - E_{a,\mathrm{r}}^{\mathrm{uncat}}, \\[6pt]
K_{\mathrm{eq}} &= \frac{k_{\mathrm{f}}^{\mathrm{cat}}}{k_{\mathrm{r}}^{\mathrm{cat}}}
                 = \frac{k_{\mathrm{f}}^{\mathrm{uncat}}}{k_{\mathrm{r}}^{\mathrm{uncat}}}.
\end{aligned}
$$

It is regenerated overall and does not change the net reaction or the equilibrium constant at a given temperature. Enzymes are catalysts: in a biochemical setting, binding and local molecular interactions help organize a reaction path, but a simple classroom rate model does not capture every feature of an enzyme. Catalysis affects how quickly a system approaches equilibrium, not which equilibrium composition is favored.

## A limited first-order half-life check

For a first-order disappearance process, separating variables and integrating from $[\mathrm{A}]_0$ at $t = 0$ to $[\mathrm{A}]_t$ at time $t$ yields the exponential decay law and a concentration-independent half-life $t_{1/2}$ (defined by $[\mathrm{A}]_{t_{1/2}} = \tfrac{1}{2}[\mathrm{A}]_0$):

$$
\begin{aligned}
-\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} &= k[\mathrm{A}]
  \implies \int_{[\mathrm{A}]_0}^{[\mathrm{A}]_t} \frac{\mathrm{d}[\mathrm{A}]}{[\mathrm{A}]}
         = -\int_0^t k\,\mathrm{d}t'
  \implies \ln\!\left(\frac{[\mathrm{A}]_t}{[\mathrm{A}]_0}\right) = -kt, \\[6pt]
\ln\!\left(\frac{1}{2}\right) &= -k\,t_{1/2}
  \implies t_{1/2} = \frac{\ln 2}{k}
                   = \frac{0.693}{0.35\ \mathrm{min^{-1}}}
                   = 1.98\ \mathrm{min}.
\end{aligned}
$$

Thus the integrated relation is $\ln([\mathrm{A}]_t/[\mathrm{A}]_0) = -kt$, and the half-life is $t_{1/2} = \ln 2/k$. If $k = 0.35\ \mathrm{min^{-1}}$, then $t_{1/2} = 0.693 / (0.35\ \mathrm{min^{-1}}) = 1.98\ \mathrm{min}$. The inverse-time units cancel to leave time. This relation applies when the process is first order under the stated conditions; it is not a general half-life formula for every reaction. Week 6 compares integrated forms and their concentration-time signatures in more detail.

## Common reasoning checks

- Determine orders from controlled experimental comparisons, not by copying coefficients from the net equation.
- State what is held constant when using initial-rate ratios; use units and confirm the inferred $k$ reproduces a measured rate.
- Use kelvin in Arrhenius calculations, convert activation energy to match $R$, and check that a positive activation energy predicts a larger rate constant at higher temperature.
- Keep rate constant, rate, and reaction progress distinct. The rate constant has units and depends on temperature; the rate also depends on concentrations and the rate law.
- Treat a mechanism as a testable model. Balanced steps and agreement with a measured rate law are necessary checks, but neither alone guarantees a unique mechanism.

## Further study

These link-only textbook sections provide additional background: [Chemical Reaction Rates](https://openstax.org/books/chemistry-2e/pages/12-1-chemical-reaction-rates), [Rate Laws](https://openstax.org/books/chemistry-2e/pages/12-3-rate-laws), [Integrated Rate Laws](https://openstax.org/books/chemistry-2e/pages/12-4-integrated-rate-laws), [Collision Theory](https://openstax.org/books/chemistry-2e/pages/12-5-collision-theory), and [Reaction Mechanisms](https://openstax.org/books/chemistry-2e/pages/12-6-reaction-mechanisms). This lesson is original instruction; no source prose, figures, examples, problem wording, or datasets are reproduced.
