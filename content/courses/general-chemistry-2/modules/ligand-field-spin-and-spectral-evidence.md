# Ligand-field occupations, spin and spectral evidence

A donor count, formal oxidation state, spin-only moment and absorption energy are different pieces of evidence. The existing [coordination reading](04-coordination-chemistry-and-biologically-relevant-metals.md) separates these concepts, and the [ligand-balance reading](13-ligand-balance-and-coordination-models.md) works a stipulated $d^6$ energy comparison. This reading extends the occupation bookkeeping across several electron counts and shows how an explicitly assigned photon energy can enter the limited model. All complexes and energy parameters are fictional; no observed material is identified by these calculations.

## Count electrons before assigning a spin label

For a selected transition-metal bookkeeping example, subtract the formal oxidation state $q_{\mathrm{ox}}$ from the group number $G$ to obtain the nominal $d$-electron count:

$$
n_d = G - q_{\mathrm{ox}} \qquad \left(\text{for example, Group } 8,\ q_{\mathrm{ox}} = +3 \implies n_d = 8 - 3 = 5,\text{ formally } d^5\right).
$$

This is an electron-counting convention, not a measurement of charge localized at the nucleus. Coordination number counts donor atoms and does not determine $n_d$ or the number of unpaired electrons.

Adopt the elementary octahedral splitting: three lower $t_{2g}$ orbitals at $-0.4\,\Delta$ and two upper $e_g$ orbitals at $+0.6\,\Delta$. Fill them with the Pauli restriction of at most two opposite-spin electrons per orbital and Hund filling within a degenerate set. Letting $n_{\mathrm{pairs}}$ denote the number of doubly occupied orbitals and $P$ the simplified pairing cost per pair, the model occupation energy is:

$$
E_{\mathrm{occ}} = \left(-0.4\,n_{t_{2g}} + 0.6\,n_{e_g}\right)\Delta + n_{\mathrm{pairs}}\,P.
$$

Compare the high-spin and low-spin occupations as alternative model states; $P$ is a simplified pairing parameter, not a complete electron-correlation calculation.

## Derive occupations rather than memorize a label

Evaluating $E_{\mathrm{occ}}$ for each $d^4\text{--}d^7$ configuration produces the low-minus-high energy difference $\Delta E_{\mathrm{LS - HS}} = E_{\mathrm{LS}} - E_{\mathrm{HS}}$ explicitly from orbital counts and electron pairs:

$$
\begin{aligned}
d^4:\quad & \text{HS } \left(t_{2g}^3 e_g^1,\ 4\text{ unp.},\ 0\text{ pairs}\right) = -0.6\,\Delta,
  && \text{LS } \left(t_{2g}^4 e_g^0,\ 2\text{ unp.},\ 1\text{ pair}\right) = -1.6\,\Delta + P
  && \implies \Delta E_{\mathrm{LS-HS}} = -\Delta + P, \\[6pt]
d^5:\quad & \text{HS } \left(t_{2g}^3 e_g^2,\ 5\text{ unp.},\ 0\text{ pairs}\right) = 0,
  && \text{LS } \left(t_{2g}^5 e_g^0,\ 1\text{ unp.},\ 2\text{ pairs}\right) = -2.0\,\Delta + 2P
  && \implies \Delta E_{\mathrm{LS-HS}} = -2\Delta + 2P, \\[6pt]
d^6:\quad & \text{HS } \left(t_{2g}^4 e_g^2,\ 4\text{ unp.},\ 1\text{ pair}\right) = -0.4\,\Delta + P,
  && \text{LS } \left(t_{2g}^6 e_g^0,\ 0\text{ unp.},\ 3\text{ pairs}\right) = -2.4\,\Delta + 3P
  && \implies \Delta E_{\mathrm{LS-HS}} = -2\Delta + 2P, \\[6pt]
d^7:\quad & \text{HS } \left(t_{2g}^5 e_g^2,\ 3\text{ unp.},\ 2\text{ pairs}\right) = -0.8\,\Delta + 2P,
  && \text{LS } \left(t_{2g}^6 e_g^1,\ 1\text{ unp.},\ 3\text{ pairs}\right) = -1.8\,\Delta + 3P
  && \implies \Delta E_{\mathrm{LS-HS}} = -\Delta + P.
\end{aligned}
$$

Notice that $d^5$ and $d^6$ have different absolute occupations yet share the same difference $-2\Delta + 2P$ under this simple pairing rule, while $d^4$ and $d^7$ share $-\Delta + P$. Check total electrons ($n_{t_{2g}} + n_{e_g} = n_d$), paired electrons ($2 n_{\mathrm{pairs}}$), and unpaired electrons ($n$) in every row; a plausible energy number can conceal an impossible occupation.

These comparisons identify which of two stipulated occupations has lower model energy. They omit entropy, covalency, geometric distortions and other interactions. At equality of the simplified energies ($\Delta = P$) the model does not choose a unique real spin state. It supplies no measured transition temperature or universal ordering of actual complexes.

## Spin-only moments are a restricted model

With $n$ unpaired electrons, maximal total spin $S = n/2$, Landé factor $g \approx 2$, and orbital angular momentum contributions neglected, the spin-only magnetic moment $\mu_{\mathrm{so}}$ in Bohr magnetons ($\mu_{\mathrm{B}}$) is:

$$
\begin{aligned}
\mu_{\mathrm{so}} &= g\sqrt{S(S + 1)}\,\mu_{\mathrm{B}}
                   \approx 2\sqrt{\frac{n}{2}\left(\frac{n}{2} + 1\right)}\,\mu_{\mathrm{B}}
                   = \sqrt{n(n + 2)}\,\mu_{\mathrm{B}}, \\[6pt]
d^5\ \text{HS } (n = 5):\quad & \mu_{\mathrm{so}} = \sqrt{5 \times 7}\,\mu_{\mathrm{B}} = \sqrt{35}\,\mu_{\mathrm{B}} \approx 5.92\,\mu_{\mathrm{B}}, \\[4pt]
d^5\ \text{LS } (n = 1):\quad & \mu_{\mathrm{so}} = \sqrt{1 \times 3}\,\mu_{\mathrm{B}} = \sqrt{3}\,\mu_{\mathrm{B}} \approx 1.73\,\mu_{\mathrm{B}}.
\end{aligned}
$$

These moments are not counts of electrons or direct oxidation-state measurements. Real moments can include orbital and interaction effects, and mixtures or temperature dependence complicate interpretation. A measured magnetic response alone need not identify a unique geometry, ligand set and oxidation state. Combine a model prediction with independent structural and spectroscopic evidence. Do not treat the spin-only formula as a universal inversion from one number to a full chemical identity.

## Convert an assigned transition energy carefully

For an idealized transition explicitly assigned energy $\Delta$, a photon of wavelength $\lambda$ has energy $h c / \lambda$, and the corresponding molar splitting energy scales by Avogadro's constant $N_{\mathrm{A}}$:

$$
\begin{aligned}
E_{\mathrm{photon}} &= \frac{h c}{\lambda}, \qquad
\Delta = \frac{N_{\mathrm{A}} h c}{\lambda}, \\[6pt]
h &= 6.62607015 \times 10^{-34}\ \mathrm{J\ s}, \quad
c = 299{,}792{,}458\ \mathrm{m\ s^{-1}}, \quad
N_{\mathrm{A}} = 6.02214076 \times 10^{23}\ \mathrm{mol^{-1}}.
\end{aligned}
$$

Converting nanometers to meters ($1\ \mathrm{nm} = 10^{-9}\ \mathrm{m}$) and joules to kilojoules ($1\ \mathrm{kJ} = 10^3\ \mathrm{J}$) is part of the calculation, not an optional display choice.

At an assigned wavelength $\lambda = 500\ \mathrm{nm} = 5.00 \times 10^{-7}\ \mathrm{m}$ paired with a $d^4$ model having $P = 200\ \mathrm{kJ/mol}$:

$$
\begin{aligned}
\Delta(500\ \mathrm{nm})
  &= \frac{\left(6.02214076 \times 10^{23}\ \mathrm{mol^{-1}}\right)\left(6.62607015 \times 10^{-34}\ \mathrm{J\ s}\right)\left(299{,}792{,}458\ \mathrm{m\ s^{-1}}\right)}{\left(500 \times 10^{-9}\ \mathrm{m}\right)\left(10^3\ \mathrm{J\ kJ^{-1}}\right)} \\[4pt]
  &\approx 239.253\ \mathrm{kJ\ mol^{-1}}, \\[6pt]
\Delta E_{\mathrm{LS - HS}} &= -\Delta + P \approx -239.253 + 200 = -39.253\ \mathrm{kJ\ mol^{-1}} < 0, \\[4pt]
\mu_{\mathrm{so}}(n = 2) &= \sqrt{2(2 + 2)}\,\mu_{\mathrm{B}} = \sqrt{8}\,\mu_{\mathrm{B}} \approx 2.83\,\mu_{\mathrm{B}}.
\end{aligned}
$$

The negative energy difference ($-39.253\ \mathrm{kJ/mol}$) favors the low-spin $d^4$ candidate within this energy model, which has $n = 2$ unpaired electrons and spin-only moment $\sqrt{8}\,\mu_{\mathrm{B}}$. This inference depends on the stated assignment of the absorption to $\Delta$. Real spectra can contain other transitions and selection-rule/intensity effects; a visible color name does not uniquely determine $\Delta$.

For rehearsal, use a $600\ \mathrm{nm}$ assigned transition and $P = 210\ \mathrm{kJ/mol}$ in the same $d^4$ model. Compute $\Delta$, the energy difference $\Delta E_{\mathrm{LS - HS}}$, the favored occupation, and its spin-only moment. Separately compare a $d^5$ model with $\Delta = 150\ \mathrm{kJ/mol}$ and $P = 180\ \mathrm{kJ/mol}$. Keep those two input sets separate; a spin conclusion cannot be transferred between them simply because both are octahedral.

## Evidence and coursework

The [coordination/redox assignment](../assignments/coursework-03-coordination-and-redox.md) connects electronic bookkeeping with a distinct ligand-dependent potential model while keeping their assumptions separate. [MIT OCW 5.111SC Fall 2014](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/syllabus/), the coordination strand in [5.112 Fall 2005 calendar](https://ocw.mit.edu/courses/5-112-principles-of-chemical-science-fall-2005/pages/calendar/) and [OpenStax Chemistry 2e 19.3](https://openstax.org/books/chemistry-2e/pages/19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds) are link-only scope/concept references. Occupation derivations, wording and all input sets here are original and developed with substantial AI assistance; no source diagram, exercise or data was imported. The package remains partial and unreviewed, with qualified review and workload unmeasured.
