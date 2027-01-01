
# Binary Phase Diagrams, the Lever Rule & the Gibbs Phase Rule

## Learning aims

A phase diagram is a map of equilibrium. Given a composition, a temperature and a pressure, it tells you which
phases exist and, through the tie line, how much of each is present. This module develops that reading skill for
isomorphous, eutectic and partial-solubility systems, derives the lever rule from a simple mass balance, and applies
the Gibbs phase rule to count the independent variables a system may vary before a phase disappears.

Phase diagrams are equilibrium constructions. Real castings cool too fast to reach equilibrium, and the microstructures
you observe in a foundry or a weld differ from the diagram in ways that later modules make quantitative. The values
used in the worked examples are synthetic so that every fraction can be checked by hand; the package remains
unreviewed, formative-only and non-operational.

## Reading a binary diagram

Three features carry most of the information. The liquidus is the boundary above which only liquid is stable. The
solidus is the boundary below which only solid is stable. Between them lies a two-phase field in which liquid and
solid coexist with compositions given by the ends of the tie line at the chosen temperature. A eutectic system adds
an invariant reaction: cooling liquid of the eutectic composition through the eutectic temperature produces two
solid phases simultaneously at a single temperature.

Consider a synthetic A-B system with a eutectic at 61.9 wt% B and 550 degrees Celsius, alpha solid
solubility of 17 wt% B at the eutectic temperature falling to 1.5 wt% at room temperature, and
negligible solubility of A in beta. An alloy of 45 wt% B is hypoeutectic: on cooling it crosses the liquidus,
precipitates primary alpha, and enriches the remaining liquid in B until that liquid reaches the eutectic
composition.

## Derivation: the lever rule and the phase rule

### 1. Mass balance across a tie line

Take one mole of alloy of overall composition C_0 in a two-phase field bounded by phase compositions C_alpha and
C_beta, with phase fractions f_alpha and f_beta that sum to one. The total solute content must be conserved:

$$
C_0 = f_\alpha C_\alpha + f_\beta C_\beta .
$$

Substituting f_beta = 1 - f_alpha and rearranging gives the lever rule for the alpha fraction:

$$
f_\alpha = \frac{C_\beta - C_0}{C_\beta - C_\alpha}, \qquad
f_\beta = \frac{C_0 - C_\alpha}{C_\beta - C_\alpha}.
$$

The numerator of each fraction is the length of the lever arm opposite the phase of interest, and the denominator
is the full tie-line length. This is why the two fractions always sum to one and why an alloy near the beta end of
the tie line contains mostly beta.

The same algebra inverts cleanly. If a target alpha fraction is specified, the required alloy composition is

$$
C_0 = C_\alpha + f_\alpha \left(C_\beta - C_\alpha\right).
$$

### 2. The Gibbs phase rule

For a system of C components and P phases at constant pressure the number of independently variable intensive
properties is

$$
F = C - P + 1 .
$$

At the eutectic point of a binary system three phases coexist, so F equals zero: the eutectic temperature and both
eutectic compositions are fixed. In a single-phase field of the same binary system F equals two, so both temperature
and composition may be varied without leaving the field. A two-phase field gives F equal to one, which is why the
compositions of the two phases are linked along the tie line.

### 3. What the lever rule does not say

The lever rule is a mass balance, not an energy balance and not a kinetic prediction. It says nothing about how fast
the phases form, whether the interface can keep up with cooling, or how the microstructure is arranged in space. Two
alloys of identical composition and identical phase fractions can have completely different properties if one is
coarse and equilibrium-like and the other is fine dendritic with coring. Later modules on solidification and
diffusion supply the missing kinetics.

## Fully worked example

Take a synthetic alloy of 45 wt% B in equilibrium at a temperature where the alpha phase contains 8 wt% B
and the liquid contains 55 wt% B. The alpha mass fraction is

$$
f_\alpha = \frac{55 - 45}{55 - 8} = \frac{10}{47} = 0.2128,
$$

which is 21.28 percent. The corresponding liquid fraction is 78.72 percent, and the two add to
one hundred, as they must.

Now cool the same alloy to just above the eutectic temperature. The alpha composition has moved to 17 wt% B and
the liquid has reached the eutectic composition of 61.9 wt% B. The liquid fraction is now

$$
f_L = \frac{45 - 17}{61.9 - 17} = 0.6236,
$$

so 62.36 percent of the alloy is still liquid at the moment before the eutectic reaction. On crossing the
eutectic temperature that liquid transforms isothermally into the alpha plus beta eutectic mixture, and the final
room-temperature microstructure therefore consists of primary alpha surrounded by eutectic.

As a design exercise, suppose a specification asks for exactly 40 percent primary alpha with alpha at 5 wt% B
and liquid at 80 wt% B. Inverting the lever rule gives

$$
C_0 = 5 + 0.40\left(80 - 5\right) = 35\ \mathrm{wt\%\ B},
$$

which is the composition a melter would target before any alloying loss corrections.

## Equilibrium versus observed microstructure

Two practical cautions follow from the definition of the diagram. First, rapid cooling suppresses solid-state
diffusion, so a cored dendrite retains a composition gradient that the diagram says should have homogenised; the
lever rule then overestimates the amount of equilibrium second phase. Second, ternary and higher-order systems add
dimensions that cannot be read from a binary section alone, and commercial alloys are almost always at least ternary.
Both cautions are why the casting module treats segregation and cooling rate quantitatively rather than assuming
equilibrium.

## Practice connections and scope

The practice set applies the lever rule in both directions, counts degrees of freedom with the condensed phase rule,
audits a cooling-curve phase-fraction calculation, and asks you to separate equilibrium predictions from observed
microstructures. The values in every worked example are synthetic teaching numbers for a hobby and learning project
developed with substantial AI assistance; the reading is unreviewed, formative-only, and should not be used to
certify an alloy composition or a casting practice.
