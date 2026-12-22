# Atoms, amount and photon accounting

## Learning objectives

1. Relate proton, neutron and electron counts to isotope and ion notation.
2. Convert between specified entities, amount and a synthetic isotope average.
3. Calculate photon energies while distinguishing exact constants from uncertain inputs.

## Identity, isotope and charge

The atomic number $Z$ counts protons and identifies an element. The mass number $A$ counts protons plus neutrons in one isotope, so the neutron count $N_n$ and electron count $N_e$ of a species ${}^{A}_{Z}\mathrm{X}^{q}$ with ionic charge $q$ are fixed by integer bookkeeping:

$$
N_n = A - Z, \qquad N_e = Z - q.
$$

Electron count changes with ionic charge $q$: a positive ion ($q > 0$) has lost electrons, and a negative ion ($q < 0$) has gained them. Changing electron count does not change the nucleus into a different element. A nucleus with $Z = 12$ and $A = 24$ has $N_n = 24 - 12 = 12$ neutrons; its ion with charge $q = +2$ has $N_e = 12 - 2 = 10$ electrons.

Mass number $A$ is an integer count, not the measured atomic mass in unified atomic mass units ($\mathrm{u}$). Nuclear binding and electron masses prevent treating every isotope's mass as exactly its mass number. In a natural sample, isotope abundances also matter. Specify whether a number is an isotope count, an isotope mass, a relative atomic mass or a molar mass before using it in a conversion.

For a multi-isotope sample with isotope masses $m_i$ and amount (mole) fractions $x_i$ summing to unity, the weighted mean atomic mass is:

$$
\bar{m} = \sum_{i} x_i m_i \qquad \text{subject to} \qquad \sum_{i} x_i = 1,\quad x_i \ge 0.
$$

For a constructed element $\mathrm{X}$, suppose isotope masses are exactly stipulated as $35.0$ and $37.0$ in the exercise scale, with amount fractions $x_1 = 0.75$ and $x_2 = 0.25$. The weighted mean is $\bar{m} = (0.75)(35.0) + (0.25)(37.0) = 35.5$. This is a synthetic distribution, not a tabulated atomic weight of chlorine. Fractions must sum to one; using mass fractions as though they were amount fractions would answer a different question.

## What a mole counts

Amount $n$ (in $\mathrm{mol}$), entity count $N$, and sample mass $m$ are linked through the exact Avogadro constant $N_A$ and the substance's molar mass $M$:

$$
N = n N_A, \qquad m = n M, \qquad N_A = 6.02214076 \times 10^{23}\ \mathrm{mol}^{-1}.
$$

The [NIST SI definitions](https://www.nist.gov/pml/special-publication-330/sp-330-section-2) fix $N_A$ exactly at $6.02214076 \times 10^{23}\ \mathrm{mol}^{-1}$. A mole counts specified entities, which might be atoms, molecules or ions. It is not a fixed mass for every substance. A constructed $n = 0.025\ \mathrm{mol}$ sample contains

$$
N = (0.025\ \mathrm{mol})\!\left(6.02214076 \times 10^{23}\ \mathrm{mol}^{-1}\right) = 1.50553519 \times 10^{22}
$$

of the specified entities. An answer in “particles” should identify what particle is being counted.

For a molecular compound, count atoms from its formula after counting molecules. One mole of molecules containing two hydrogen atoms each contains two moles of those hydrogen atoms. That does not imply the sample contains one mole of free hydrogen gas. Formula accounting describes composition and must be separated from chemical state.

Molar mass converts $n$ to mass by $m = n M$. The SI amount-count relation is exact, while a measured mass, composition or molar mass generally carries uncertainty. Keeping many calculator digits does not make those measurements exact. Unit cancellation is a stronger first check than the appearance of a plausible decimal: $(\mathrm{mol})(\mathrm{g/mol}) = \mathrm{g}$, while dividing by the wrong conversion can leave incompatible dimensions.

## Electron occupancy as a model

An orbital is a quantum-state description, not a small planet-like trajectory. Each orbital accommodates at most two electrons with opposite spin within the usual independent-electron occupancy model. Counting all allowed subshells $\ell = 0, 1, \dots, n - 1$ within principal shell $n$ gives the orbital count and maximum electron capacity:

$$
N_{\mathrm{orb}}(n) = \sum_{\ell = 0}^{n - 1} (2\ell + 1) = n^2, \qquad N_{e,\max}(n) = 2n^2.
$$

For $n = 2$, $N_{\mathrm{orb}}(2) = 1 + 3 = 4$ orbitals ($2s$ and three $2p$ orbitals) and the shell capacity is $2(2)^2 = 8$. This capacity does not mean that every atom fills shells in a simple sequence without subshell energy considerations.

For the familiar main-group configuration of a neutral $Z = 12$ atom, the occupied sequence is $1s^2\,2s^2\,2p^6\,3s^2$. Removing two outer $3s$ electrons gives the ten-electron closed-shell ion ($1s^2\,2s^2\,2p^6$). The lesson uses this simple case rather than proposing a universal transition-metal filling rule. Electron configuration helps interpret periodic structure, but it does not by itself supply every bonding property or a measured ionization energy.

## Photon energy and scale

A photon in vacuum with wavelength $\lambda$ has frequency $\nu = c/\lambda$, single-photon energy $E = h\nu = hc/\lambda$, and energy per mole of photons $E_{\mathrm{mol}} = N_A E$:

$$
\nu = \frac{c}{\lambda}, \qquad E = h\nu = \frac{hc}{\lambda}, \qquad E_{\mathrm{mol}} = N_A E = \frac{N_A h c}{\lambda}.
$$

Use wavelength in metres with SI constants. The [NIST reference](https://www.nist.gov/pml/special-publication-330/sp-330-section-2) gives exact defining values $h = 6.62607015 \times 10^{-34}\ \mathrm{J\cdot s}$ and $c = 299{,}792{,}458\ \mathrm{m/s}$. For a synthetic wavelength of $\lambda = 500\ \mathrm{nm} = 5.00 \times 10^{-7}\ \mathrm{m}$:

$$
E = \frac{(6.62607015 \times 10^{-34}\ \mathrm{J\cdot s})(299{,}792{,}458\ \mathrm{m/s})}{5.00 \times 10^{-7}\ \mathrm{m}} \approx 3.972892 \times 10^{-19}\ \mathrm{J},
$$

$$
E_{\mathrm{mol}} = N_A E \approx \left(6.02214076 \times 10^{23}\ \mathrm{mol}^{-1}\right)\!\left(3.972892 \times 10^{-19}\ \mathrm{J}\right) \approx 239.253\ \mathrm{kJ/mol}.
$$

The chosen wavelength still determines the physical precision of this example, even though $h$, $c$, and $N_A$ are exact.

A shorter wavelength has higher energy ($E \propto 1/\lambda$). If the wavelength doubles while the same model applies, energy halves. This inverse relation concerns each photon, not the total energy of a beam, which also depends on photon count ($E_{\mathrm{beam}} = N_{\mathrm{photons}} E$). Absorption can require matching allowed energy differences, and the simple energy calculation alone does not predict a complete spectrum of a multielectron molecule.

## Worked example

Take the synthetic $500\ \mathrm{nm}$ photon. Convert nanometres to metres ($\lambda = 5.00 \times 10^{-7}\ \mathrm{m}$) before forming $hc/\lambda$, producing approximately $3.972892 \times 10^{-19}\ \mathrm{J}$. Then multiply by the exact amount-count constant $N_A$ and convert $\mathrm{J}$ to $\mathrm{kJ}$ to obtain $239.253\ \mathrm{kJ}$ per mole of photons. Separately, a $0.025\ \mathrm{mol}$ entity sample has $N = 0.025 N_A = 1.50553519 \times 10^{22}$ entities. These two conversions use the same amount-count relation but concern different specified objects. Neither number establishes an absorption probability, measured spectral line or actual sample composition.

## Common mistakes and checks

Do not use mass number $A$ as an exact isotope mass. Do not change proton count $Z$ when merely forming an ion. Do not substitute $500$ directly into $hc/\lambda$ expecting metres. Keep $\mathrm{kJ}$ per mole of photons distinct from $\mathrm{J}$ per photon. An exact conversion constant ($h$, $c$, $N_A$) does not remove uncertainty in a wavelength or sample amount. For an isotope average, verify positive fractions summing to one ($\sum x_i = 1$) and a result between the two stipulated masses ($35.0 < 35.5 < 37.0$).

## Limits of this lesson

Sample amounts, isotope distributions and wavelength examples are synthetic. Atomic occupancy is a limited introductory model, not a full quantum calculation or spectroscopy analysis. No measurement procedure or material recommendation is supplied. Original explanation has substantial AI assistance and uses link-only references without copied source text. The course remains partial, unreviewed and formative-only.
