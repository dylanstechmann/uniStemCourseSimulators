# Entropy, the second and third laws, and spontaneous change

## Learning objectives

1. Calculate entropy changes for reversible heat transfer, phase changes, microstate ratios and standard reactions with consistent signs, units and temperature scales.
2. Apply the second law to a system plus its surroundings and distinguish a favorable system entropy change from a favorable universe change.
3. Use the third law and absolute standard entropies to predict signs of entropy change while stating the ideal and model limits.

## Entropy is a state function

Energy conservation does not by itself decide which direction a process takes. A reaction can conserve energy and still be overwhelmingly favored in one direction. Entropy is the state function that supplies the missing direction rule in classical thermodynamics. Its change depends on the initial and final states, not on the particular path used to connect them.

The scope was compared with [MIT OpenCourseWare 5.111SC Lecture 16](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-iii-thermodynamics-chemical-equilibrium/lecture-16/), [UC Irvine Chem 1B Lectures 7–9](https://ocw.uci.edu/courses/chem_1b_general_chemistry.html), and OpenStax Chemistry 2e sections [16.2](https://openstax.org/books/chemistry-2e/pages/16-2-entropy) and [16.3](https://openstax.org/books/chemistry-2e/pages/16-3-the-second-and-third-laws-of-thermodynamics). Those pages are link-only references. The prose, examples, parameters and problems below are original.

For a reversible transfer of heat at a constant absolute temperature $T$ (in kelvin), the entropy change is:

$$
\Delta S = \frac{q_{\mathrm{rev}}}{T} \qquad \left(\text{general reversible path: }\Delta S = \int_{1}^{2} \frac{\delta q_{\mathrm{rev}}}{T}\right).
$$

Here $T$ is in kelvin, and $q_{\mathrm{rev}}$ is positive when heat enters the system. The equation defines a state-function difference through a reversible path; a real irreversible path between the same two states has the same $\Delta S$ even though its actual heat transfer may differ. Entropy therefore has units of energy per kelvin, such as $\mathrm{J/K}$ or $\mathrm{J/(mol\cdot K)}$.

A synthetic closed system absorbs 900 J reversibly at $300\ \mathrm{K}$:

$$
\Delta S = \frac{+900\ \mathrm{J}}{300\ \mathrm{K}} = +3.00\ \mathrm{J/K}.
$$

Its entropy change is 3.00 J/K. If the same system instead returned 900 J reversibly at the same temperature, its entropy change would be $-3.00\ \mathrm{J/K}$. The sign follows the heat direction; the magnitude is not obtained by inserting degrees Celsius.

## Microstates and Boltzmann's relation

At the molecular scale, entropy measures how many distinct microscopic arrangements are consistent with a specified macroscopic state. Boltzmann's relation links absolute entropy $S$ to the number of accessible microstates $W$:

$$
\begin{aligned}
S &= k_{\mathrm{B}} \ln W, \qquad k_{\mathrm{B}} = 1.380649 \times 10^{-23}\ \mathrm{J/K}, \\[6pt]
\Delta S &= S_f - S_i = k_{\mathrm{B}} \ln\!\left(\frac{W_f}{W_i}\right).
\end{aligned}
$$

More accessible arrangements mean greater entropy.

Consider four distinguishable particles placed independently in two labeled boxes. Each particle has two choices, so the model has $W_{\mathrm{total}} = 2^4 = 16$ microstates partitioned by occupancy $(n_1, n_2)$:

$$
\begin{aligned}
W(2,2) &= \binom{4}{2} = 6 \implies P(2,2) = \frac{6}{16} = 0.375, \\[4pt]
W(3,1) + W(1,3) &= \binom{4}{3} + \binom{4}{1} = 4 + 4 = 8 \implies P(\text{3--1 split}) = \frac{8}{16} = 0.500, \\[4pt]
W(4,0) &= \binom{4}{4} = 1 \implies P(4,0) = \frac{1}{16} = 0.0625.
\end{aligned}
$$

Six microstates have two particles in each box, four have one particle in one box and three in the other (eight across both orientations), and two have all four particles in a single box. The uniform arrangement therefore has probability $6/16 = 0.375$, while the probability that all four particles occupy one specified box is only $1/16 = 0.0625$. The uniform arrangement is not enforced by a force; it is simply the largest collection of microstates.

This counting explains common entropy trends without treating "disorder" as a substitute for a calculation. Entropy generally increases when a solid becomes a liquid or a liquid becomes a gas, when temperature rises at fixed phase, when a gas expands into a larger volume, when more independent particles or molecular motions become available, and when different substances mix. The word "generally" matters: strong interactions, ordering or a change in the number of particles can alter the outcome.

## The second law: the universe, not only the system

The second law compares the system with its surroundings:

$$
\begin{aligned}
\Delta S_{\mathrm{univ}} &= \Delta S_{\mathrm{sys}} + \Delta S_{\mathrm{surr}}, \\[6pt]
\Delta S_{\mathrm{univ}} &\begin{cases}
> 0 & \text{spontaneous in the written direction}, \\
= 0 & \text{reversible equilibrium}, \\
< 0 & \text{nonspontaneous in the written direction}.
\end{cases}
\end{aligned}
$$

For an isolated universe, a spontaneous change has $\Delta S_{\mathrm{univ}} > 0$, a nonspontaneous change in the stated direction has $\Delta S_{\mathrm{univ}} < 0$, and reversible equilibrium has $\Delta S_{\mathrm{univ}} = 0$. A process can be spontaneous even when the system's entropy decreases, provided the surroundings gain more entropy. This is why judging spontaneity from $\Delta S_{\mathrm{sys}}$ alone is invalid.

At constant temperature $T$, the surroundings act as a thermal reservoir exchanging heat $q_{\mathrm{surr}} = -q_{\mathrm{sys}}$:

$$
\Delta S_{\mathrm{surr}} = \frac{q_{\mathrm{surr}}}{T} = -\frac{q_{\mathrm{sys}}}{T}.
$$

If $q_{\mathrm{sys}}$ is negative, heat leaves the system and $\Delta S_{\mathrm{surr}}$ is positive. For example, a synthetic process with $\Delta S_{\mathrm{sys}} = -9.0\ \mathrm{J/K}$ and $\Delta S_{\mathrm{surr}} = +14.0\ \mathrm{J/K}$ has $\Delta S_{\mathrm{univ}} = -9.0 + 14.0 = +5.0\ \mathrm{J/K}$. The system became more ordered, but the universe gained entropy overall.

At constant temperature and pressure, with only pressure–volume work, $q_{\mathrm{sys}} = \Delta H_{\mathrm{sys}}$, so $\Delta S_{\mathrm{surr}} = -\Delta H_{\mathrm{sys}}/T$. Substituting into $\Delta S_{\mathrm{univ}}$ and factoring out $-1/T$ introduces the Gibbs free-energy change $\Delta G_{\mathrm{sys}} = \Delta H_{\mathrm{sys}} - T\Delta S_{\mathrm{sys}}$:

$$
\Delta S_{\mathrm{univ}}
  = \Delta S_{\mathrm{sys}} - \frac{\Delta H_{\mathrm{sys}}}{T}
  = -\frac{\Delta H_{\mathrm{sys}} - T\Delta S_{\mathrm{sys}}}{T}
  = -\frac{\Delta G_{\mathrm{sys}}}{T}.
$$

Thus a negative reaction Gibbs energy ($\Delta G_{\mathrm{sys}} < 0$) and a positive universe entropy ($\Delta S_{\mathrm{univ}} > 0$) are two ways of expressing the same constant temperature and pressure comparison. The next lesson uses this connection to calculate equilibrium constants and current reaction direction. It does not make $\Delta G$ a universal substitute for the second law: the equivalence depends on the stated boundary conditions.

## The third law and absolute standard entropies

The third law states that a pure, perfect crystalline substance at $0\ \mathrm{K}$ has $S = 0$ in the ideal limit:

$$
\lim_{T \to 0\ \mathrm{K}} S_{\text{perfect crystal}}(T) = k_{\mathrm{B}} \ln(1) = 0.
$$

Perfect order at absolute zero corresponds to a single microstate, $W = 1$, so $k_{\mathrm{B}} \ln 1 = 0$. Real glasses, defective crystals and some disordered solids can retain residual entropy ($W > 1 \implies S_0 > 0$), so the statement is an idealization rather than a claim about every cold material.

The third law makes absolute standard molar entropies meaningful. At a specified standard state and temperature, tabulated $S^\circ$ values are not changes from an arbitrary reference; they are based on the zero-entropy limit. This differs from standard enthalpies of formation, where an element in its reference form is assigned zero by convention.

For a balanced reaction with stoichiometric coefficients $\nu_i$ (products) and $\nu_j$ (reactants), the standard reaction entropy is:

$$
\Delta S^\circ = \sum_i \nu_i S^\circ(\text{products}) - \sum_j \nu_j S^\circ(\text{reactants}).
$$

Consider a synthetic gas-phase reaction $\mathrm{X(g)} \rightarrow \mathrm{Y(g)} + \mathrm{Z(g)}$ with stipulated standard molar entropies $S^\circ(\mathrm{X}) = 210.0$, $S^\circ(\mathrm{Y}) = 188.0$, and $S^\circ(\mathrm{Z}) = 130.0\ \mathrm{J/(mol\cdot K)}$:

$$
\Delta S^\circ = \left(188.0 + 130.0\right) - 210.0 = +108.0\ \mathrm{J/(mol\cdot K)}.
$$

The calculated value is +108.0 J/(mol·K). The positive sign is plausible because one gas molecule becomes two, but the calculation, not the gas-count shortcut, supplies the key. A gas-count shortcut is only a heuristic; temperature, phase, molecular complexity and mixing also matter.

## Worked comparisons

A hypothetical solid melts at $T_{\mathrm{fus}} = 240\ \mathrm{K}$ with $\Delta H_{\mathrm{fus}} = 7.20\ \mathrm{kJ/mol}$ (7.20 kJ/mol). At the transition temperature, reversible heat equals the enthalpy of fusion:

$$
\begin{aligned}
\Delta S_{\mathrm{fus}} &= \frac{\Delta H_{\mathrm{fus}}}{T_{\mathrm{fus}}}
                         = \frac{7200\ \mathrm{J/mol}}{240\ \mathrm{K}}
                         = +30.0\ \mathrm{J/(mol\cdot K)}, \\[6pt]
\Delta S_{\mathrm{surr}} &= \frac{4000\ \mathrm{J}}{320\ \mathrm{K}} = +12.5\ \mathrm{J/K}
  \implies \Delta S_{\mathrm{univ}} = -8.0 + 12.5 = +4.5\ \mathrm{J/K}, \\[6pt]
\Delta S_{\mathrm{univ}} &= -\frac{\Delta G_{\mathrm{sys}}}{T}
                          = -\frac{-6000\ \mathrm{J}}{300\ \mathrm{K}}
                          = +20.0\ \mathrm{J/K}.
\end{aligned}
$$

Thus melting gives 30.0 J/(mol·K). Separately, a surroundings reservoir receiving $4.00\ \mathrm{kJ}$ at $320\ \mathrm{K}$ gains $+12.5\ \mathrm{J/K}$; paired with $\Delta S_{\mathrm{sys}} = -8.0\ \mathrm{J/K}$, the universe change is $+4.5\ \mathrm{J/K}$, so the process is spontaneous under the stated comparison. Finally, at constant temperature and pressure, a synthetic reaction with $\Delta G_{\mathrm{sys}} = -6.00\ \mathrm{kJ}$ at $300\ \mathrm{K}$ corresponds to $\Delta S_{\mathrm{univ}} =$ +20.0 J/K. The sign and kilojoule-to-joule conversion are common places to lose a factor of $1000$ or reverse the direction.

## Common mistakes and limits

Do not use Celsius in $q_{\mathrm{rev}}/T$; entropy transfer depends on absolute temperature. Do not equate a negative $\Delta S_{\mathrm{sys}}$ with a nonspontaneous process, because the surroundings may dominate. Do not treat the standard molar entropy of an element at $298\ \mathrm{K}$ as zero; only the third-law limit for a perfect crystal at $0\ \mathrm{K}$ supplies the zero reference. Do not call a process reversible merely because its initial and final states can be connected by a reversible path.

This lesson uses ideal microstate models, stipulated heat and enthalpy values, and standard-state tabulations. It does not measure a calorimetric entropy, fit a real heat capacity, establish a reaction mechanism, predict a rate, or supply a materials or biological recommendation. The gas-count and phase-change rules are qualitative guides with exceptions. All numerical examples are synthetic teaching values. The treatment remains introductory and does not replace a full thermodynamic or statistical-mechanical development.
