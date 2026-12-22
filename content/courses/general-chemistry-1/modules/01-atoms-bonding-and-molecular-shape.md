# Electron configuration and periodic trends

An electron configuration records how an atom's electrons occupy shells and subshells in a stated ground-state model. It connects the atomic number $Z$ to valence-electron patterns and helps explain broad periodic trends. This short foundation focuses on that link. The later bonding lesson develops Lewis structures, VSEPR, molecular polarity and molecular-orbital bond reasoning.

## Write a configuration and count valence electrons

For a neutral atom, the number of electrons equals its atomic number $Z$. For a monatomic ion of net charge $q$ (in units of the elementary charge $e$), the electron count follows directly from charge conservation while keeping proton number fixed unless a nuclear change is specified:

$$
N_e = Z - q, \qquad N_{\max}(n) = 2\sum_{\ell = 0}^{n - 1} (2\ell + 1) = 2n^2.
$$

Here $n = 1, 2, 3, \dots$ is the principal quantum number, $\ell \in \{0, 1, \dots, n - 1\}$ labels the subshell ($s, p, d, f, \dots$), each subshell holds $2(2\ell + 1)$ electrons across $2\ell + 1$ orbitals with two opposite spin states each, and the full principal shell capacity is $2n^2$. In the introductory ground-state filling model, oxygen ($Z = 8$) has configuration $1s^2\,2s^2\,2p^4$ and six valence electrons in its $n = 2$ outer shell; sodium ($Z = 11$) is $[\mathrm{Ne}]\,3s^1$ (one valence electron) and chlorine ($Z = 17$) is $[\mathrm{Ne}]\,3s^2\,3p^5$ (seven valence electrons). A configuration is an orbital-occupancy model, not a set of classical electron paths.

The configurations help distinguish the main-group valence pattern from the total electron count $N_e$. Atoms in a column often share an outer-shell pattern (for instance, Group 1 elements share an $ns^1$ outer shell), though transition elements, ions and exceptions require attention to the actual species. Do not infer a complete bonding structure from the configuration alone.

## Explain broad periodic trends

Across a period, proton number $Z$ rises while the added electrons enter the same principal shell $n$. Inner-shell and same-shell electrons partially screen the nuclear attraction, summarized in an introductory shielding model by the **effective nuclear charge**:

$$
Z_{\mathrm{eff}} = Z - \sigma,
$$

where $\sigma$ is the screening (shielding) constant for the electron of interest. Across a period, same-shell electrons shield one another imperfectly ($\Delta \sigma < \Delta Z$), so $Z_{\mathrm{eff}}$ generally grows and pulls the outer electrons closer. Down a group, an additional occupied principal shell raises $n$ and places the valence electrons farther from the nucleus with greater core shielding. In a simplified Coulomb scaling picture, the average orbital radius $\langle r \rangle$ and attractive force scale with $n$ and $Z_{\mathrm{eff}}$ as

$$
\langle r \rangle \propto \frac{n^2}{Z_{\mathrm{eff}}}\,a_0, \qquad F_{\mathrm{Coulomb}} \propto \frac{Z_{\mathrm{eff}} e^2}{4\pi\varepsilon_0 r^2},
$$

where $a_0$ is the Bohr length scale and $\varepsilon_0$ is the vacuum permittivity. Atomic radius therefore tends to decrease across a period (larger $Z_{\mathrm{eff}}$ at fixed $n$) and increase down a group (larger $n^2$ dominates the shell expansion).

The same attraction-and-distance reasoning helps compare first ionization energies. First ionization removes one electron from a neutral gas-phase atom:

$$
\mathrm{X}(g) \to \mathrm{X}^+(g) + \mathrm{e}^-, \qquad \mathrm{IE}_1 = E(\mathrm{X}^+) - E(\mathrm{X}) > 0, \qquad \mathrm{IE}_1 \propto \frac{Z_{\mathrm{eff}}^2}{n^2}.
$$

Removing an electron is generally harder when the outer electron is more strongly attracted to the nucleus (larger $Z_{\mathrm{eff}}$ and smaller $n$). But ionization energies are not a perfectly monotonic staircase. Subshell energy gaps (such as removing a higher-energy $2p$ electron instead of a filled $2s^2$ subshell) and spin-pairing repulsion within a doubly occupied $p$ orbital (such as $2p^4$ versus half-filled $2p^3$) create local exceptions; compare the specific configurations when adjacent elements do not follow the broad trend. Electron affinity and electronegativity are related to electron attraction but are distinct measured or defined properties, so do not treat their trend arrows as interchangeable.

**Worked comparison.** $\mathrm{Na}$ ($Z = 11$, $[\mathrm{Ne}]\,3s^1$) and $\mathrm{Cl}$ ($Z = 17$, $[\mathrm{Ne}]\,3s^2\,3p^5$) are in the same period ($n = 3$). Both have the same ten-electron $[\mathrm{Ne}]$ core, while chlorine adds six protons and six same-shell electrons; because $\Delta \sigma < 6$, $Z_{\mathrm{eff}}(\mathrm{Cl}) > Z_{\mathrm{eff}}(\mathrm{Na})$ at fixed $n = 3$, so $\mathrm{Cl}$ is smaller than $\mathrm{Na}$ and has a larger first ionization energy in the broad model. Comparing $\mathrm{Na}$ ($[\mathrm{Ne}]\,3s^1$, $n = 3$) with $\mathrm{K}$ ($[\mathrm{Ar}]\,4s^1$, $n = 4$) down Group 1, potassium's valence electron occupies a higher principal shell ($n^2 = 16$ versus $9$) farther from the nucleus, so $\mathrm{K}$ is larger. These are qualitative predictions, not exact radii or rules without exceptions.

## Checks and limits

Write the species and its charge $q$ before counting electrons with $N_e = Z - q$. Keep a ground-state configuration distinct from a bonding model. Use shielding ($Z_{\mathrm{eff}} = Z - \sigma$) and shell distance ($n$) to justify a trend, then check for subshell or pairing exceptions rather than relying on a memorized arrow. These introductory rules and Coulomb scalings do not calculate many-electron wavefunctions, exact ionization energies or full periodic-property tables. The examples are original instructional explanations with substantial AI assistance; no source text, figure or data is reproduced.
