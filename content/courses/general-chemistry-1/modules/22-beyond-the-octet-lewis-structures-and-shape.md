# Beyond the octet: incomplete, odd-electron and expanded Lewis structures

The [bonding-geometry lesson](08-bonding-geometry-and-molecular-properties.md) built Lewis structures from a valence-electron count, assigned formal charges and used the octet as a check. Many common species fail that check. Boron trifluoride ($\mathrm{BF}_3$) has six electrons around boron, nitrogen dioxide ($\mathrm{NO}_2$) has an odd number of electrons, and sulfur hexafluoride ($\mathrm{SF}_6$) has twelve around sulfur. This lesson keeps the same counting recipe, shows where each family of exceptions appears in it, and carries the structures through to shape and polarity with the electron-domain method. It supplies bookkeeping and shape predictions, not an account of why the bonds form.

The undergraduate [MIT OCW 5.111SC Principles of Chemical Science (Fall 2014) Unit II](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-ii-chemical-bonding-structure/) introduces Lewis structures in Lecture 10, and its [Lecture 11](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-ii-chemical-bonding-structure/lecture-11/) is titled for the breakdown of the octet rule, with radicals and expanded octets in its description. The published topic index of [UC Irvine Chem 1A General Chemistry](https://ocw.uci.edu/courses/chem_1a_general_chemistry.html) lists "Breaking the Octet Rule" examples in Lectures 8 and 9, among them $\mathrm{SF}_6$, $\mathrm{XeF}_4$, $\mathrm{BH}_3$, $\mathrm{POCl}_3$ and $\mathrm{ClF}_4^-$. The repository's General Chemistry I/II scope crosswalk had recorded only octet-obeying structures, and this lesson adds the exceptions. Both courses are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Count valence electrons and build Lewis structures for species with an incomplete octet, an odd number of electrons, or more than eight electrons around a central atom.
2. Choose between competing structures with formal charge, and state what a structure does and does not claim.
3. Predict the electron-domain geometry, molecular shape and polarity of species with steric numbers from 3 to 6, including lone pairs on the central atom.

## The counting recipe still works

For a mononuclear species $\mathrm{AX}_b^{q}$ where $b$ terminal atoms each complete an octet (two bonding electrons plus six lone-pair electrons, $8$ electrons per terminal atom), the five-step recipe translates directly into exact bookkeeping formulas:

$$
N_{\mathrm{val}} = V_{\mathrm{A}} + \sum_{k=1}^{b} V_{\mathrm{X}_k} - q, \qquad N_{\mathrm{rem}} = N_{\mathrm{val}} - 8b, \qquad \ell = \frac{N_{\mathrm{rem}}}{2},
$$

$$
\mathrm{FC}_a = V_a - N_{\mathrm{nb},a} - \frac{1}{2} N_{\mathrm{b},a}, \qquad \sum_{a} \mathrm{FC}_a = q.
$$

1. Add the valence electrons $V_a$ of every atom, subtract the charge of a cation ($q > 0$) and add it for an anion ($q < 0$).
2. Join the atoms with $b$ single bonds, two electrons each ($2b$ electrons).
3. Give each terminal atom lone pairs until it has eight electrons ($6b$ lone-pair electrons, $8b$ total across bonds and terminal lone pairs).
4. Place any electrons left over ($N_{\mathrm{rem}}$) on the central atom as $\ell$ lone pairs.
5. Compute formal charges $\mathrm{FC}_a$: valence electrons minus nonbonding electrons minus half the bonding electrons. They must sum to the net charge $q$.

Octet-obeying molecules finish at step 4 with eight electrons around the central atom ($2b + N_{\mathrm{rem}} = 8$). The three families of exceptions differ in what step 4 leaves behind.

## Incomplete octets

Boron has three valence electrons ($V_{\mathrm{B}} = 3$). In BF₃ the count is 3 + 3 × 7 = 24: three $\mathrm{B{-}F}$ bonds use $6$, and the three fluorines take $18$ as lone pairs, so nothing is left for boron ($N_{\mathrm{rem}} = 24 - 8(3) = 0$), which has only six electrons. Its formal charge is 3 − 0 − 6/2 = 0. Comparing the six-electron single-bonded structure with a forced double-bonded contributor:

$$
\begin{aligned}
\text{Three } \mathrm{B{-}F}\text{ single bonds}&:\ \mathrm{FC}_{\mathrm{B}} = 3 - 0 - \frac{6}{2} = 0, \quad \mathrm{FC}_{\mathrm{F}} = 7 - 6 - \frac{2}{2} = 0, \\
\text{One } \mathrm{B{=}F}\text{ double bond}&:\ \mathrm{FC}_{\mathrm{B}} = 3 - 0 - \frac{8}{2} = -1, \quad \mathrm{FC}_{\mathrm{F(=)}} = 7 - 4 - \frac{4}{2} = +1.
\end{aligned}
$$

A drawing with one $\mathrm{B{=}F}$ double bond would give boron eight electrons, but it puts $-1$ on boron and $+1$ on fluorine, the most electronegative atom, so the six-electron structure is preferred. The electron-poor boron explains the chemistry: $\mathrm{BF}_3$ accepts a lone pair from ammonia to form $\mathrm{H}_3\mathrm{N{-}BF}_3$, completing boron's octet. A molecule that accepts an electron pair in this way is a Lewis acid.

## Odd-electron species

Whenever the total valence count is odd, parity guarantees at least one unpaired electron:

$$
N_{\mathrm{val}} \equiv 1 \pmod{2} \implies N_{\mathrm{unpaired}} \ge 1.
$$

$\mathrm{NO}_2$ has 5 + 2 × 6 = 17 valence electrons, an odd number, so the electrons cannot all be paired. A conventional structure places the single unpaired electron on nitrogen (counted as $N_{\mathrm{nb},\mathrm{N}} = 1$ with one $\mathrm{N{=}O}$ double bond and one $\mathrm{N{-}O}$ single bond, giving $\mathrm{FC}_{\mathrm{N}} = 5 - 1 - 6/2 = +1$, $\mathrm{FC}_{\mathrm{O(=)}} = 6 - 4 - 4/2 = 0$, and $\mathrm{FC}_{\mathrm{O(-)}} = 6 - 6 - 2/2 = -1$), with formal charges of +1 on nitrogen and −1 on the singly bonded oxygen. Such a species is a **radical**. Radicals are paramagnetic and often reactive: $\mathrm{NO}_2$ pairs its unpaired electrons by joining another $\mathrm{NO}_2$ to form $\mathrm{N}_2\mathrm{O}_4$. Any species with an odd electron count must have at least one unpaired electron, and no arrangement of full octets can describe it.

## Expanded valence shells

Central atoms from the third period down can be drawn with more than eight electrons, while carbon, nitrogen, oxygen and fluorine are not. Step 4 of the recipe then puts the leftover electrons ($N_{\mathrm{rem}} = N_{\mathrm{val}} - 8b$) on the central atom whatever their number. The results below follow from the count alone.

| Species | Valence electrons | Bonds | Lone pairs on centre | Electrons around centre | Steric number | Shape |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| SF₆ | 48 | 6 | 0 | 12 | 6 | octahedral, nonpolar |
| PCl₅ | 40 | 5 | 0 | 10 | 5 | trigonal bipyramidal, nonpolar |
| SF₄ | 34 | 4 | 1 | 10 | 5 | see-saw, polar |
| ClF₃ | 28 | 3 | 2 | 10 | 5 | T-shaped, polar |
| XeF₂ | 22 | 2 | 3 | 10 | 5 | linear, nonpolar |
| BrF₅ | 42 | 5 | 1 | 12 | 6 | square pyramidal, polar |
| XeF₄ | 36 | 4 | 2 | 12 | 6 | square planar, nonpolar |
| ICl₄⁻ | 36 | 4 | 2 | 12 | 6 | square planar, symmetric ion |

The **steric number** $\mathrm{SN}$, central electron count $N_{\mathrm{center}}$, and net molecular dipole vector sum $\vec{\mu}_{\mathrm{net}}$ connect counting directly to 3D geometry and polarity:

$$
\mathrm{SN} = b + \ell, \qquad N_{\mathrm{center}} = 2b + 2\ell = 2\,\mathrm{SN}, \qquad \vec{\mu}_{\mathrm{net}} = \sum_{k=1}^{b} \vec{\mu}_k.
$$

A multiple bond counts once in $b$. Steric number $\mathrm{SN} = 5$ gives a trigonal bipyramid with ideal angles of $90^\circ$, $120^\circ$ and $180^\circ$. An equatorial position has two neighbours at $90^\circ$ and an axial position has three, so lone pairs, which repel more strongly, take equatorial positions. That is why $\mathrm{SF}_4$ is see-saw ($\vec{\mu}_{\mathrm{net}} \ne \vec{0}$), $\mathrm{ClF}_3$ is T-shaped ($\vec{\mu}_{\mathrm{net}} \ne \vec{0}$), and $\mathrm{XeF}_2$ is linear ($\vec{\mu}_{\mathrm{net}} = \vec{0}$). Steric number $\mathrm{SN} = 6$ gives an octahedron with ideal angles of $90^\circ$ and $180^\circ$, and two lone pairs sit opposite each other at $180^\circ$, which makes $\mathrm{XeF}_4$ and $\mathrm{ICl}_4^-$ square planar with complete vector cancellation ($\vec{\mu}_{\mathrm{net}} = \vec{0}$).

## Choosing between structures

The sulfate ion ($\mathrm{SO}_4^{2-}$) has 6 + 4 × 6 + 2 = 32 valence electrons. Comparing the all-single-bond octet structure with the two-double-bond expanded-shell structure shows that both conserve total charge ($\sum \mathrm{FC}_a = -2$):

$$
\begin{aligned}
\text{Four } \mathrm{S{-}O}\text{ single bonds}&:\ \mathrm{FC}_{\mathrm{S}} = 6 - 0 - \frac{8}{2} = +2, \quad 4\times\mathrm{FC}_{\mathrm{O}} = 4(-1), \quad \sum \mathrm{FC}_a = +2 - 4 = -2, \\
\text{Two } \mathrm{S{=}O},\text{ two } \mathrm{S{-}O}&:\ \mathrm{FC}_{\mathrm{S}} = 6 - 0 - \frac{12}{2} = 0, \quad 2(0) + 2(-1) = -2, \quad \sum \mathrm{FC}_a = -2.
\end{aligned}
$$

Drawn with four $\mathrm{S{-}O}$ single bonds and an octet on every atom, sulfur has formal charge 6 − 0 − 8/2 = +2 and each oxygen $-1$. Drawn with two $\mathrm{S{=}O}$ double bonds, sulfur has twelve electrons and formal charge 0, two oxygens are neutral and two are $-1$. Both sum to $-2$ and both give a tetrahedron ($\mathrm{SN} = 4$). The second minimizes the formal charges, the first keeps every octet. Formal charge is a bookkeeping assignment, so neither drawing measures the real charge on sulfur, and the choice does not change the bond count or shape you predict.

This course counts electrons around heavier central atoms without attributing the bonding to d-orbital hybrids. The counts, the steric numbers and the shapes are what the model supports.

## Worked example

**Problem.** Draw $\mathrm{XeF}_4$ and $\mathrm{ClF}_3$, and give each one's steric number, shape, polarity and formal charges.

**Step 1: $\mathrm{XeF}_4$.** Xenon contributes $8$ and four fluorines $28$, so there are 36 electrons. Four $\mathrm{Xe{-}F}$ bonds use $8$, and the fluorines take $24$ as lone pairs. The remaining 36 − 32 = 4 electrons are two lone pairs ($\ell = 2$) on xenon, which therefore has $N_{\mathrm{center}} = 8 + 4 = 12$ electrons.

**Step 2: formal charges.** Xenon: 8 − 4 − 8/2 = 0. Each fluorine: 7 − 6 − 2/2 = 0.

**Step 3: shape.** The steric number is $\mathrm{SN} = 4 + 2 = 6$, an octahedral arrangement of domains. The lone pairs go opposite each other, leaving the four fluorines in a plane: square planar, with $\mathrm{F{-}Xe{-}F}$ angles of $90^\circ$ and $180^\circ$. The bond dipoles cancel ($\vec{\mu}_{\mathrm{net}} = \vec{0}$), so $\mathrm{XeF}_4$ is nonpolar.

**Step 4: $\mathrm{ClF}_3$.** Chlorine contributes $7$ and three fluorines $21$, giving 28 electrons. Three bonds use $6$ and the fluorines take $18$, leaving $N_{\mathrm{rem}} = 28 - 24 = 4$ electrons, two lone pairs ($\ell = 2$) on chlorine. The steric number is $\mathrm{SN} = 3 + 2 = 5$, a trigonal bipyramid with both lone pairs equatorial. The molecule is T-shaped, with the $\mathrm{F{-}Cl{-}F}$ angle just under $90^\circ$, and the dipoles do not cancel ($\vec{\mu}_{\mathrm{net}} \ne \vec{0}$), so it is polar.

## Common mistakes and checks

- Forgetting to add or subtract electrons for a charge $q$ in $N_{\mathrm{val}} = \sum V_a - q$.
- Putting more than eight electrons on carbon, nitrogen, oxygen or fluorine.
- Leaving the lone pairs $\ell$ on the central atom out of the steric number $\mathrm{SN} = b + \ell$.
- Placing lone pairs in axial positions of a trigonal bipyramid.
- Calling every molecule with polar bonds polar, when symmetric arrangements cancel ($\sum \vec{\mu}_k = \vec{0}$).
- Insisting on eight electrons around boron, or on full octets in an odd-electron species.
- Treating formal charge as the actual charge on an atom.

A check: the electrons placed must equal $N_{\mathrm{val}}$, the formal charges must sum to the net charge ($\sum \mathrm{FC}_a = q$), and an odd total must leave an unpaired electron.

## Limits of this lesson

All species are used as textbook examples of electron counting; no preparation, handling or reactivity advice is given, and several of these fluorides are hazardous. The counting treats lone pairs and bonds as localized pairs and ignores resonance beyond the sulfate comparison. VSEPR angles are ideal values, and real lone-pair repulsion compresses them. Molecular-orbital descriptions of electron-rich and electron-poor bonding are not developed. Original instruction has substantial AI assistance and uses link-only references without copied source text. The course remains partial, unreviewed and formative-only.
