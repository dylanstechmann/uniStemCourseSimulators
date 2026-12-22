# Conformations, Fischer maps and stereochemical labels

## Learning objectives

1. Compare stipulated conformer populations while accounting for degeneracy.
2. Assign a specified Fischer configuration using priorities and viewing direction.
3. Distinguish spatial inversion, stereochemical descriptors, optical sign and symmetry-reduced counts.

## Motion without changing connectivity

Conformations are spatial arrangements accessible by rotations or related motions without changing the molecule's connectivity. Configuration describes a stereochemical arrangement that is not interconverted by merely rotating a single bond. A chair flip can exchange axial and equatorial positions while preserving whether a substituent lies up or down relative to the ring. Calling every new drawing a new stereoisomer loses that distinction.

For a synthetic two-state conformer model, set the higher state $\Delta G^\circ = 5.0\ \mathrm{kJ/mol}$ above the lower at $T = 300\ \mathrm{K}$ (analogous to a cyclohexane $A$-value, $A = \Delta G^\circ_{\mathrm{ax} - \mathrm{eq}} = -RT \ln K_{\mathrm{eq}}$). With $R = 8.314\ \mathrm{J/(mol\cdot K)}$, its relative Boltzmann statistical weight is

$$
w = \exp\!\left(-\frac{\Delta G^\circ}{RT}\right) = \exp\!\left(-\frac{5000}{8.314 \times 300}\right) \approx 0.13471.
$$

If each state has degeneracy $g_0 = g_1 = 1$, the partition function is $Z = 1 + w$ and the higher-state equilibrium population is $p_1 = w/(1 + w)$. A more stable state has greater equilibrium population, but this comparison supplies no barrier or interconversion speed.

If $g_1$ distinct higher arrangements each share that energy, their statistical weights add in the partition function $Z = g_0 + g_1 w$:

$$
p_{\mathrm{high}} = \frac{g_1 w}{g_0 + g_1 w} \xrightarrow{g_0 = 1,\; g_1 = 2} \frac{2w}{1 + 2w} \approx 0.21224.
$$

The total higher fraction is $2w/(1+2w)$, rather than $w/(1+w)$. Degeneracy (conformational entropy $R \ln g_1$) can therefore affect populations even when every individual higher arrangement has the same energy. The stated free-energy values and degeneracy are synthetic model inputs, not measured conformational energies of a particular molecule.

## A projection with a defined viewpoint

A Fischer projection uses horizontal bonds directed toward the viewer and vertical bonds directed away. This convention supplies three-dimensional information absent from an ordinary cross-shaped connectivity drawing. The [OpenStax Fischer-projection section](https://openstax.org/books/organic-chemistry/pages/25-2-representing-carbohydrate-stereochemistry-fischer-projections) is a link-only reference for the representation. Our following labeled arrangement is an original text diagram with a complete verbal description.

```text
        COOH
          |
    OH -- C* -- H
          |
         CH3
```

Description: COOH is above the stereocenter and CH₃ below, both directed away. OH is left and H right, both directed toward the viewer. The central carbon is attached to four different groups. Treat the displayed labels as a connectivity and projection exercise, not a chemical preparation or measured sample.

The immediate donor atoms set OH first and H fourth in the usual priority ordering. To distinguish the two carbon groups, compare the next attached atoms using the multiple-bond duplicate convention: carboxyl carbon corresponds to oxygen-rich entries, while methyl carbon is attached to hydrogens. Thus COOH is second and CH₃ third. Follow 1→2→3 as left→top→bottom. The page traversal is clockwise, but priority four points toward the viewer, so reverse the apparent sense: this arrangement is S.

## Operations and invariants

Exchanging OH and H while leaving the vertical groups fixed reverses the configuration to R. A 180° page rotation of a Fischer projection preserves the represented configuration, whereas a 90° rotation followed by interpreting the same Fischer convention reverses a single center. The convention matters because horizontal and vertical directions encode different depth relations.

A physical molecule can be rotated freely in space without changing its configuration. Mathematically, if $\mathbf{r}_1, \mathbf{r}_2, \mathbf{r}_3, \mathbf{r}_4 \in \mathbb{R}^3$ denote the 3D positions of Cahn–Ingold–Prelog priorities $1 > 2 > 3 > 4$ around the tetrahedral center, the absolute configuration is determined by the orientation determinant (signed volume):

$$
D = \det\!\begin{bmatrix} \mathbf{r}_1 - \mathbf{r}_4 \\ \mathbf{r}_2 - \mathbf{r}_4 \\ \mathbf{r}_3 - \mathbf{r}_4 \end{bmatrix}, \qquad \mathrm{sgn}(D) = \begin{cases} -1 & \text{clockwise } (1 \to 2 \to 3\text{ with } 4\text{ away}) \Rightarrow R, \\ +1 & \text{counterclockwise } \Rightarrow S. \end{cases}
$$

Swapping any two rows multiplies $D$ by $-1$ (reversing $R \leftrightarrow S$), whereas an even number of swaps—including a $180^\circ$ in-plane rotation of the Fischer cross—multiplies $D$ by $(-1)^2 = +1$ and preserves configuration. That fact does not license arbitrary operations on a projection while forgetting its encoded viewpoint. One interchange of two substituents changes permutation parity; two interchanges restore it. These bookkeeping operations provide a useful check when redrawing a projection or comparing apparently different representations.

## Descriptors are not optical signs

R and S specify arrangement under priority rules. They do not predict positive or negative optical rotation. A pure R compound can rotate in either direction depending on the particular structure and measurement conditions. Likewise, a reaction with spatial inversion does not guarantee an R-to-S descriptor change if substitution changes the priority ordering. Reassign product priorities after tracing the actual geometry.

For $n$ independent stereocenters with no internal symmetry, $2^n$ gives an upper bound on stereoisomer count. When internal reflection or inversion symmetry identifies pairs of mirror-image configurations into $N_{\mathrm{meso}}$ achiral meso forms, the count of distinct stereoisomers drops accordingly:

$$
N_{\max}(n) = 2^n, \qquad N_{\mathrm{distinct}} = 2^n - N_{\mathrm{meso}} \quad (\text{for symmetric pairs giving } N_{\mathrm{meso}} \text{ self-mirror forms}).
$$

Two independent centers without symmetry give $2^2 = 4$ configurations. In the selected symmetric two-center case with $N_{\mathrm{meso}} = 1$, there are $4 - 1 = 3$ distinct stereoisomers: an enantiomeric pair and an achiral internally compensated form. The count is not reduced merely because two labels look alike; actual molecular symmetry must establish the identification.

A racemic mixture and a meso compound can both show zero optical rotation for different reasons. A racemate contains equal amounts of distinct enantiomers, while a meso molecule is itself achiral in the stated symmetric structure. Zero rotation alone cannot distinguish either from low concentration, a measurement problem or additional optically active components that cancel.

## Worked example

Normalize conformer weights 1 and w to get the single higher-state fraction, then replace the higher weight by 2w when two equivalent arrangements are supplied. For the text Fischer map, rank OH,COOH,CH₃,H; determine the clockwise page traversal and reverse because H points toward the viewer. Swapping the horizontal groups reverses the arrangement. Separately count four configurations without symmetry and three in the stipulated meso case. Keep these spatial and statistical examples distinct.

## Common mistakes

Do not treat a chair flip as inversion at every stereocenter. Do not forget degeneracy when normalizing population weights. Do not read a Fischer map without its depth convention, or assume R means positive rotation. Configuration, conformer population, optical response and molecular symmetry answer different questions.

## Limits of this lesson

Conformer energies and counting cases are stipulated teaching models. The text map tests a specific arrangement rather than every complex stereochemical system. No actual optical property, biological potency or reaction yield is predicted. Original instruction has substantial AI assistance and no imported diagram. The course remains partial, unreviewed and formative-only.
