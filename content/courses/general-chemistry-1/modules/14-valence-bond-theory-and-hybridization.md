# Valence bond theory and hybridization

The [bonding-geometry lesson](08-bonding-geometry-and-molecular-properties.md) predicted molecular shapes by counting electron domains (VSEPR) and described diatomic bonding with molecular orbitals. Neither answers a question chemists ask constantly: which atomic orbitals make the bonds of a particular molecule, and why are some bonds free to rotate while others are not? **Valence bond theory** answers by treating each bond as the overlap of two atomic orbitals sharing an electron pair. Matching the shapes from VSEPR requires **hybrid orbitals**, mixtures of an atom's $s$ and $p$ orbitals that point in the right directions. This lesson builds $sp$, $sp^2$ and $sp^3$ hybrids, separates $\sigma$ from $\pi$ bonds, and uses a simple quantitative relation between bond angle and $s$-character. All molecules are generic or synthetic teaching examples, and the bond enthalpies are illustrative averages.

The undergraduate [MIT OCW 5.111SC Principles of Chemical Science (Fall 2014) Unit II](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-ii-chemical-bonding-structure/) ends its bonding sequence with VSEPR (Lecture 12), molecular orbital theory (Lecture 13), and valence bond theory and hybridization (Lecture 14). The repository's General Chemistry I/II scope crosswalk had recorded valence bond theory and hybridization as missing; this lesson adds them to the local bonding week. It uses 5.111SC as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Assign $sp$, $sp^2$ or $sp^3$ hybridization from a central atom's steric number, and relate the hybrid set to the bond angles VSEPR predicts.
2. Distinguish $\sigma$ from $\pi$ bonds, count them in a structure, and explain restricted rotation and the illustrative energy of a $\pi$ bond.
3. Use the angle relation $\cos\theta = -1/\lambda^2$ to estimate the $s$-character of hybrids from a bond angle, and explain where the hybrid model stops being useful.

## Bonds as overlapping orbitals

In valence bond theory, a covalent bond forms when an orbital on one atom overlaps an orbital on another, and the overlap region holds two electrons with opposite spins. Greater overlap means a stronger bond. The theory keeps the familiar picture of localized bonds and lone pairs from Lewis structures, but it gives each bond an orbital description.

A problem appears immediately. Carbon's valence orbitals are one $2s$ and three $2p$ orbitals, and the $p$ orbitals point at $90^\circ$ to one another. Yet methane ($\mathrm{CH}_4$) has four identical $\mathrm{C{-}H}$ bonds at $109.5^\circ$. Bonding with the unmixed orbitals would give one odd bond and three at right angles. Hybridization resolves this.

## Hybrid orbitals

Mixing one $s$ orbital with $n$ $p$ orbitals gives $n + 1$ equivalent **$sp^n$ hybrids**. The number of orbitals is conserved: four atomic orbitals mixed give four hybrids. Each hybrid has a large lobe pointing in one direction, which overlaps strongly with a partner orbital.

| Steric number | Hybrid set | Geometry of domains | Angle between equivalent hybrids | $s$-character |
| --- | --- | --- | --- | --- |
| 2 | $sp$ | linear | $180^\circ$ | $50\%$ |
| 3 | $sp^2$ | trigonal planar | $120^\circ$ | $33.3\%$ |
| 4 | $sp^3$ | tetrahedral | $109.47^\circ$ | $25\%$ |

The steric number counts bonded atoms plus lone pairs, the same count used in VSEPR. Lone pairs occupy hybrids too. In a molecule with four domains, two bonds and two lone pairs, all four can be described as approximately $sp^3$.

The angles in the table are not separate rules. Construct two normalized equivalent hybrids $\psi_1$ and $\psi_2$ with mixing index $\lambda$ (ratio of $p$- to $s$-weight equal to $\lambda^2$) whose directional $p$-components $\phi_{p_1}$ and $\phi_{p_2}$ enclose interhybrid angle $\theta$ ($\langle \phi_{p_1} \mid \phi_{p_2} \rangle = \cos\theta$). Requiring the two hybrids to be mutually orthogonal gives Coulson's angle relation:

$$
\psi_1 = \frac{\phi_s + \lambda\,\phi_{p_1}}{\sqrt{1 + \lambda^2}}, \qquad \psi_2 = \frac{\phi_s + \lambda\,\phi_{p_2}}{\sqrt{1 + \lambda^2}},
$$

$$
\langle \psi_1 \mid \psi_2 \rangle = \frac{1 + \lambda^2 \cos\theta}{1 + \lambda^2} = 0 \implies \cos\theta = -\frac{1}{\lambda^2}.
$$

For $sp^3$, $\lambda^2 = 3$ and $\cos\theta = -1/3$, so θ = 109.47°. For $sp^2$, $\lambda^2 = 2$ gives $\theta = 120^\circ$; for $sp$, $\lambda^2 = 1$ gives $\theta = 180^\circ$. The fractional **$s$-character** $f_s$ and **$p$-character** $f_p$ of each normalized hybrid are:

$$
f_s = \frac{1}{1 + \lambda^2} = \frac{-\cos\theta}{1 - \cos\theta}, \qquad f_p = \frac{\lambda^2}{1 + \lambda^2} = 1 - f_s.
$$

## σ and π bonds

Overlap along the line between two nuclei makes a **$\sigma$ bond**, cylindrically symmetric around the bond axis. Hybrids form $\sigma$ bonds, as do $s$ orbitals and end-on $p$ orbitals. Side-by-side overlap of parallel $p$ orbitals makes a **$\pi$ bond**, with electron density above and below the axis and a node along it.

- A single bond is one $\sigma$ bond.
- A double bond is one $\sigma$ plus one $\pi$ bond.
- A triple bond is one $\sigma$ plus two $\pi$ bonds.

In ethene ($\mathrm{C}_2\mathrm{H}_4$), each carbon is $sp^2$: three hybrids form $\sigma$ bonds to two $\mathrm{H}$ atoms and to the other carbon, all in one plane at about $120^\circ$. The remaining unhybridized $p$ orbital on each carbon lies perpendicular to that plane. The two $p$ orbitals overlap side by side to make the $\pi$ bond. In ethyne ($\mathrm{C}_2\mathrm{H}_2$), each carbon is $sp$, with two perpendicular $p$ orbitals left over to make two $\pi$ bonds, and the molecule is linear.

**Counting.** In the synthetic molecule $\mathrm{CH}_2{=}\mathrm{CH{-}C{\equiv}N}$, there are three $\mathrm{C{-}H}$ $\sigma$ bonds, the $\sigma$ parts of $\mathrm{C{=}C}$ and $\mathrm{C{\equiv}N}$, and the $\mathrm{C{-}C}$ single bond: **6 σ bonds**. The $\pi$ bonds are one in $\mathrm{C{=}C}$ and two in $\mathrm{C{\equiv}N}$: **3 π bonds**. The terminal $\mathrm{CH}_2$ and $\mathrm{CH}$ carbons are $sp^2$; the nitrile carbon is $sp$.

**Restricted rotation.** Rotating one end of a $\sigma$ bond leaves the overlap unchanged, so single bonds rotate freely at room temperature in this simple picture. Twisting a double bond by $90^\circ$ would destroy the side-by-side $p$ overlap and break the $\pi$ bond. That is why the two ends of a $\mathrm{C{=}C}$ bond cannot interconvert by rotation, and why cis and trans isomers exist as distinct compounds.

**An illustrative $\pi$-bond energy.** Using illustrative average bond enthalpies of $348\ \mathrm{kJ/mol}$ for $\mathrm{C{-}C}$, $614\ \mathrm{kJ/mol}$ for $\mathrm{C{=}C}$, and $839\ \mathrm{kJ/mol}$ for $\mathrm{C{\equiv}C}$, subtracting successive bond orders estimates each added $\pi$ contribution:

$$
D_{\pi,1} \approx D(\mathrm{C{=}C}) - D(\mathrm{C{-}C}) = 614 - 348 = 266\ \mathrm{kJ/mol}, \qquad D_{\pi,2} \approx D(\mathrm{C{\equiv}C}) - D(\mathrm{C{=}C}) = 839 - 614 = 225\ \mathrm{kJ/mol}.
$$

Thus the first added $\pi$ bond contributes about 614 − 348 = **266 kJ/mol**, less than the $\sigma$ bond, and the second $\pi$ bond adds about 225 kJ/mol. Average bond enthalpies vary between sources and molecules, so these differences are estimates, not measured $\pi$-bond energies.

## Angles that are not ideal

Real bond angles often differ from $109.5^\circ$, $120^\circ$ or $180^\circ$, especially when lone pairs are present. The angle relation turns this around: a measured angle gives an estimate of the hybrids, while unit conservation of the single valence $s$ orbital across all four hybrids ($\sum_{k=1}^{4} f_{s,k} = 1$) fixes the lone-pair $s$-character:

$$
\sum_{k=1}^{4} f_{s,k} = 1 \implies 2 f_{s,\mathrm{bond}} + 2 f_{s,\mathrm{lp}} = 1 \implies f_{s,\mathrm{lp}} = \frac{1 - 2 f_{s,\mathrm{bond}}}{2}.
$$

Take a bent $\mathrm{AX}_2$ molecule with two bonds and two lone pairs and a bond angle of $\theta = 104.5^\circ$. For the two equivalent bonding hybrids, λ² = −1/cos 104.5° = **3.99**, so each has $s$-character 1/(1 + 3.99) = **20.0%**. The central atom has one $s$ orbital in total, shared among its four hybrids. If the two lone-pair hybrids are equivalent, each holds (1 − 2 × 0.200)/2 = **30.0%** $s$-character. The lone pairs take more $s$-character than the bonds, consistent with lone pairs being held closer to the nucleus. This tendency is often called **Bent's rule**: $s$-character concentrates in orbitals directed toward lone pairs or electropositive substituents.

For a bond angle of $\theta = 100^\circ$, the same steps give λ² = 5.76 and s-character 14.8% in the bonding hybrids. Smaller angles mean more $p$-character in the bonds, approaching the $90^\circ$ of pure $p$ orbitals ($\cos 90^\circ = 0 \implies \lambda^2 \to \infty$, $f_s \to 0$).

## Where the model stops

Hybridization is a description chosen to match a known geometry, not an independent prediction of it. Its uses and limits are clear:

- It pairs naturally with VSEPR. Use VSEPR to get the geometry, then describe the bonds with the matching hybrids.
- It does not explain paramagnetism in $\mathrm{O}_2$ or delocalized bonding in benzene or the carbonate ion. Molecular orbital theory or resonance is needed there.
- Descriptions of five- and six-domain molecules with d-orbital hybrids ($sp^3 d$, $sp^3 d^2$) are now generally regarded as poor physical pictures for main-group atoms. This lesson does not use them.
- Photoelectron spectra show that the lone pairs of some molecules are not equivalent, so "two identical $sp^3$ lone pairs" is itself a simplification.

## Common mistakes

- Assigning hybridization from the number of bonded atoms alone and forgetting lone pairs.
- Counting a double bond as two $\sigma$ bonds.
- Thinking hybrids exist before bonding and cause the geometry; the model describes the geometry.
- Expecting free rotation about a double bond.
- Reading average bond-enthalpy differences as exact $\pi$-bond energies.
- Applying $sp^3 d$ or $sp^3 d^2$ hybrids as if they were established for main-group atoms.

## Worked example

**Problem.** A synthetic bent molecule $\mathrm{AX}_2$ has two bonds and two lone pairs on $\mathrm{A}$, and an $\mathrm{X{-}A{-}X}$ angle of $\theta = 104.5^\circ$. Assign an approximate hybridization, estimate the $s$-character of the bonding and lone-pair hybrids, and explain why the angle is below $109.5^\circ$.

**Step 1: steric number.** Two bonds plus two lone pairs give a steric number of $4$, so $\mathrm{A}$ is approximately $sp^3$ with tetrahedral domains.

**Step 2: bonding and lone-pair hybrids.** Applying Coulson's orthogonality relation and $s$-character conservation:

$$
\lambda^2 = -\frac{1}{\cos 104.5^\circ} \approx 3.99, \qquad f_{s,\mathrm{bond}} = \frac{1}{1 + 3.99} \approx 0.200\ (20.0\%), \qquad f_{s,\mathrm{lp}} = \frac{1 - 2(0.200)}{2} = 0.300\ (30.0\%).
$$

Each bonding hybrid has $20.0\%$ $s$-character (less than the ideal $sp^3$ value of $25\%$), and the remaining $s$-character ($1 - 0.400 = 0.600$) divides between the two lone-pair hybrids at $30.0\%$ each.

**Step 3: interpret.** The lone pairs carry more $s$-character and sit closer to $\mathrm{A}$. The bonds carry more $p$-character, and $p$ orbitals favour smaller angles. Both views explain why the angle closes below the ideal tetrahedral value. VSEPR gives the same qualitative answer from lone-pair repulsion.

## Limits of this lesson

All molecules are generic or synthetic, and bond enthalpies are illustrative averages. The angle relation assumes equivalent, orthogonal hybrids built only from $s$ and $p$ orbitals, and it treats a measured angle as if it fixed the hybrids exactly. Delocalized bonding, resonance energy, transition-metal bonding, quantitative overlap integrals and spectroscopic evidence are not developed; molecular orbital theory remains the more general model. Nothing here is a laboratory procedure or a property prediction for a real compound. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
