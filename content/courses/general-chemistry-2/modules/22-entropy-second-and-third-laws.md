# Entropy, the second and third laws, and spontaneous change

## Learning objectives

1. Calculate entropy changes for reversible heat transfer, phase changes, microstate ratios and standard reactions with consistent signs, units and temperature scales.
2. Apply the second law to a system plus its surroundings and distinguish a favorable system entropy change from a favorable universe change.
3. Use the third law and absolute standard entropies to predict signs of entropy change while stating the ideal and model limits.

## Entropy is a state function

Energy conservation does not by itself decide which direction a process takes. A reaction can conserve energy and still be overwhelmingly favored in one direction. Entropy is the state function that supplies the missing direction rule in classical thermodynamics. Its change depends on the initial and final states, not on the particular path used to connect them.

The scope was compared with [MIT OpenCourseWare 5.111SC Lecture 16](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-iii-thermodynamics-chemical-equilibrium/lecture-16/), [UC Irvine Chem 1B Lectures 7–9](https://ocw.uci.edu/courses/chem_1b_general_chemistry.html), and OpenStax Chemistry 2e sections [16.2](https://openstax.org/books/chemistry-2e/pages/16-2-entropy) and [16.3](https://openstax.org/books/chemistry-2e/pages/16-3-the-second-and-third-laws-of-thermodynamics). Those pages are link-only references. The prose, examples, parameters and problems below are original.

For a reversible transfer of heat at a constant absolute temperature, the entropy change is

`ΔS = q_rev / T`.

Here `T` is in kelvin, and `q_rev` is positive when heat enters the system. The equation defines a state-function difference through a reversible path; a real irreversible path between the same two states has the same `ΔS` even though its actual heat transfer may differ. Entropy therefore has units of energy per kelvin, such as `J/K` or `J/(mol·K)`.

A synthetic closed system absorbs `900 J` reversibly at `300 K`. Its entropy change is `900/300 = 3.00 J/K`. If the same system instead returned `900 J` reversibly at the same temperature, its entropy change would be `−3.00 J/K`. The sign follows the heat direction; the magnitude is not obtained by inserting degrees Celsius.

## Microstates and Boltzmann's relation

At the molecular scale, entropy measures how many distinct microscopic arrangements are consistent with a specified macroscopic state. Boltzmann's relation is

`S = k_B ln W`,

where `k_B = 1.380649 × 10^-23 J/K` and `W` is the number of accessible microstates. A change between two states is `ΔS = k_B ln(W_f/W_i)`. More accessible arrangements mean greater entropy.

Consider four distinguishable particles placed independently in two labeled boxes. Each particle has two choices, so the model has `2^4 = 16` microstates. Six of them have two particles in each box, four have one particle in one box and three in the other, and two have all four particles in a single box. The uniform arrangement therefore has probability `6/16 = 0.375`, while the probability that all four particles occupy one specified box is only `1/16 = 0.0625`. The uniform arrangement is not enforced by a force; it is simply the largest collection of microstates.

This counting explains common entropy trends without treating "disorder" as a substitute for a calculation. Entropy generally increases when a solid becomes a liquid or a liquid becomes a gas, when temperature rises at fixed phase, when a gas expands into a larger volume, when more independent particles or molecular motions become available, and when different substances mix. The word "generally" matters: strong interactions, ordering or a change in the number of particles can alter the outcome.

## The second law: the universe, not only the system

The second law compares the system with its surroundings:

`ΔS_univ = ΔS_sys + ΔS_surr`.

For an isolated universe, a spontaneous change has `ΔS_univ > 0`, a nonspontaneous change in the stated direction has `ΔS_univ < 0`, and reversible equilibrium has `ΔS_univ = 0`. A process can be spontaneous even when the system's entropy decreases, provided the surroundings gain more entropy. This is why judging spontaneity from `ΔS_sys` alone is invalid.

At constant temperature, the surroundings exchange heat with the system at temperature `T`, so

`ΔS_surr = q_surr / T = −q_sys / T`.

If `q_sys` is negative, heat leaves the system and `ΔS_surr` is positive. For example, a synthetic process with `ΔS_sys = −9.0 J/K` and `ΔS_surr = +14.0 J/K` has `ΔS_univ = +5.0 J/K`. The system became more ordered, but the universe became more disordered overall.

At constant temperature and pressure, with only pressure–volume work, the surroundings term can be written `ΔS_surr = −ΔH_sys/T`. Substitution gives

`ΔS_univ = ΔS_sys − ΔH_sys/T = −ΔG_sys/T`.

Thus a negative reaction Gibbs energy and a positive universe entropy are two ways of expressing the same constant-temperature, constant-pressure comparison. The next lesson uses this connection to calculate equilibrium constants and current reaction direction. It does not make `ΔG` a universal substitute for the second law: the equivalence depends on the stated boundary conditions.

## The third law and absolute standard entropies

The third law states that a pure, perfect crystalline substance at `0 K` has `S = 0` in the ideal limit. Perfect order at absolute zero corresponds to a single microstate, `W = 1`, so `k_B ln 1 = 0`. Real glasses, defective crystals and some disordered solids can retain residual entropy, so the statement is an idealization rather than a claim about every cold material.

The third law makes absolute standard molar entropies meaningful. At a specified standard state and temperature, tabulated `S°` values are not changes from an arbitrary reference; they are based on the zero-entropy limit. This differs from standard enthalpies of formation, where an element in its reference form is assigned zero by convention.

For a reaction, standard entropy is

`ΔS° = Σ ν S°(products) − Σ ν S°(reactants)`,

with stoichiometric coefficients from the balanced equation. Consider a synthetic gas-phase reaction `X(g) → Y(g) + Z(g)` with stipulated standard molar entropies `S°(X) = 210.0`, `S°(Y) = 188.0` and `S°(Z) = 130.0 J/(mol·K)`. Then

`ΔS° = (188.0 + 130.0) − 210.0 = +108.0 J/(mol·K)`.

The positive sign is plausible because one gas molecule becomes two, but the calculation, not the gas-count shortcut, supplies the key. A gas-count shortcut is only a heuristic; temperature, phase, molecular complexity and mixing also matter.

## Worked comparisons

A hypothetical solid melts at `240 K` with `ΔH_fus = 7.20 kJ/mol`. At the transition temperature, reversible heat equals the enthalpy of fusion, so

`ΔS_fus = 7200 J/mol / 240 K = +30.0 J/(mol·K)`.

A surroundings reservoir receives `4.00 kJ` at `320 K`. Its entropy change is `4000/320 = +12.5 J/K`. If the system's entropy change were `−8.0 J/K`, the universe change would be `−8.0 + 12.5 = +4.5 J/K`, so the process would be spontaneous under the stated comparison.

At constant temperature and pressure, a synthetic reaction with `ΔG = −6.00 kJ` at `300 K` corresponds to `ΔS_univ = −(−6000 J)/300 K = +20.0 J/K`. The sign conversion is a common place to lose a factor of 1000 or reverse the direction.

## Common mistakes and limits

Do not use Celsius in `q_rev/T`; entropy transfer depends on absolute temperature. Do not equate a negative `ΔS_sys` with a nonspontaneous process, because the surroundings may dominate. Do not treat the standard molar entropy of an element at `298 K` as zero; only the third-law limit for a perfect crystal at `0 K` supplies the zero reference. Do not call a process reversible merely because its initial and final states can be connected by a reversible path.

This lesson uses ideal microstate models, stipulated heat and enthalpy values, and standard-state tabulations. It does not measure a calorimetric entropy, fit a real heat capacity, establish a reaction mechanism, predict a rate, or supply a materials or biological recommendation. The gas-count and phase-change rules are qualitative guides with exceptions. All numerical examples are synthetic teaching values. The treatment remains introductory and does not replace a full thermodynamic or statistical-mechanical development.
