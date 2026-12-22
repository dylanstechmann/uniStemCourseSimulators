# Ligand balance and coordination models

## Learning objectives

1. Distinguish free ligand concentration, analytical total and coordination number.
2. Solve a stipulated one-to-one complexation balance without assuming all ligand is free.
3. Compare limited octahedral electron-count and energy models without asserting an actual material property.

## Donor atoms are the coordination count

A metal's coordination number ($\mathrm{CN}$) counts directly attached donor atoms, not necessarily separate ligand molecules. Three bidentate ligands ($\kappa = 2$) supply $3 \times 2 = 6$ donor atoms, while six monodentate ligands ($\kappa = 1$) do the same. Denticity describes how many donor atoms one ligand contributes in a specified binding mode. It is not the same as ionic charge, formal metal oxidation state or number of unpaired electrons.

For a constructed complex $[\mathrm{M X_2 L_2}]$ with metal ion $\mathrm{M}^{2+}$, two singly charged monodentate $\mathrm{X}^-$ ligands, and two neutral monodentate $\mathrm{L}$ ligands:

$$
\begin{aligned}
\mathrm{CN} &= \sum_i n_i \kappa_i = 2(1) + 2(1) = 4, \\[4pt]
q_{\mathrm{complex}} &= (+2) + 2(-1) + 2(0) = 0.
\end{aligned}
$$

Four donor atoms alone do not uniquely establish tetrahedral versus square-planar geometry. Electron configuration, ligand behavior and structural evidence matter beyond counting.

An oxidation-state assignment is electron bookkeeping under a convention, not a direct map of actual electron density. Likewise, a coordination diagram does not by itself establish exchange kinetics or binding affinity. Keep the structural, electronic, equilibrium and kinetic questions separate, even when one notation is used to describe the same complex.

## Free ligand versus total ligand

In a stipulated $1:1$ equilibrium $\mathrm{M} + \mathrm{L} \rightleftharpoons \mathrm{ML}$, define the conditional concentration-form formation constant $K_f$ together with the metal and ligand mass balances, setting $x = [\mathrm{ML}]$:

$$
\begin{aligned}
K_f &= \frac{[\mathrm{ML}]}{[\mathrm{M}][\mathrm{L}]}, \qquad
M_T = [\mathrm{M}] + [\mathrm{ML}], \qquad
L_T = [\mathrm{L}] + [\mathrm{ML}], \\[6pt]
x &= K_f(M_T - x)(L_T - x)
  \iff K_f x^2 - \left(K_f(M_T + L_T) + 1\right)x + K_f M_T L_T = 0, \\[6pt]
0 &\le x \le \min(M_T, L_T).
\end{aligned}
$$

A physically admissible root must obey $0 \le x \le \min(M_T, L_T)$. The algebraic second root of the quadratic exceeds $\min(M_T, L_T)$ and violates those amount bounds.

Use synthetic $K_f = 10^4\ \mathrm{L/mol}$, $M_T = 0.0010\ \mathrm{mol/L}$, and $L_T = 0.0015\ \mathrm{mol/L}$. Solving the quadratic and choosing the admissible minus-sign branch gives:

$$
\begin{aligned}
x &= \frac{\left(M_T + L_T + K_f^{-1}\right) - \sqrt{\left(M_T + L_T + K_f^{-1}\right)^2 - 4 M_T L_T}}{2}
   \approx 8.64110 \times 10^{-4}\ \mathrm{mol/L}, \\[6pt]
[\mathrm{M}] &= M_T - x \approx 1.35890 \times 10^{-4}\ \mathrm{mol/L}, \qquad
[\mathrm{L}] = L_T - x \approx 6.35890 \times 10^{-4}\ \mathrm{mol/L}, \\[6pt]
f_{\mathrm{bound}} &= \frac{x}{M_T} \approx 0.864110.
\end{aligned}
$$

Inserting the analytical $L_T$ directly into a free-ligand binding formula would overstate the ligand available after binding.

When free ligand concentration $l \equiv [\mathrm{L}]$ is independently held fixed (a reservoir boundary condition rather than a closed analytical total), the same binding model yields a hyperbolic saturation fraction:

$$
f_{\mathrm{bound}} = \frac{[\mathrm{ML}]}{[\mathrm{M}] + [\mathrm{ML}]}
                   = \frac{K_f l}{1 + K_f l}
                   = \frac{\left(10^4\ \mathrm{L/mol}\right)(0.0001\ \mathrm{mol/L})}{1 + \left(10^4\ \mathrm{L/mol}\right)(0.0001\ \mathrm{mol/L})}
                   = \frac{1}{2} = 0.5.
$$

At $l = 0.0001\ \mathrm{mol/L}$ and $K_f = 10^4\ \mathrm{L/mol}$, that fraction is $0.5$. This is a different boundary condition from the closed analytical-total example. A large ligand excess ($L_T \gg M_T$) can justify approximating free ligand by total, but the depletion should be checked rather than assumed.

## Conditional constants and missing species

A conditional constant can incorporate a declared $\mathrm{pH}$, ligand protonation fraction, or other fixed convention. It is not automatically transferable to different $\mathrm{pH}$ or additional competing ions. If the unprotonated binding form accounts for fraction $\alpha_{\mathrm{L}}$ of unbound ligand, a simple stipulated conditional relation is:

$$
K'_f = \alpha_{\mathrm{L}}\,K_f
$$

when the remaining assumptions apply. An actual coupled solution needs proton and ligand balances as well as metal balance.

Several complexes, hydrolysis, precipitation or multiple ligand protonation states can invalidate the one-complex equation. A real chelator may also form species with different stoichiometry. The positive quadratic root is an exact solution of this selected ideal model, not evidence that a real sample contains only $\mathrm{M}$, $\mathrm{L}$, and $\mathrm{ML}$. Disagreement would motivate broader speciation rather than arbitrary changes to a single constant.

## A limited octahedral model

In the elementary octahedral crystal-field picture, three lower $t_{2g}$ orbitals lie at $-0.4\,\Delta_{\mathrm{o}}$ and two upper $e_g$ orbitals lie at $+0.6\,\Delta_{\mathrm{o}}$ relative to the barycenter. The [OpenStax coordination-property section](https://openstax.org/books/chemistry-2e/pages/19-3-spectroscopic-and-magnetic-properties-of-coordination-compounds) is a link-only reference for splitting and spin distinctions. Our energy parameters are synthetic, and no measured complex is assigned a splitting from these calculations.

For a $d^6$ configuration, compare the high-spin occupation ($t_{2g}^4 e_g^2$: $4$ unpaired electrons, $1$ electron pair) with the low-spin occupation ($t_{2g}^6 e_g^0$: $0$ unpaired electrons, $3$ electron pairs) using stipulated splitting $\Delta_{\mathrm{o}} = 200\ \mathrm{kJ/mol}$ and pairing cost $P = 150\ \mathrm{kJ/mol}$ per pair:

$$
\begin{aligned}
E_{\mathrm{HS}}\!\left(t_{2g}^4 e_g^2\right)
  &= 4(-0.4\,\Delta_{\mathrm{o}}) + 2(+0.6\,\Delta_{\mathrm{o}}) + 1\,P
   = -0.4\,\Delta_{\mathrm{o}} + P
   = -80 + 150 = +70\ \mathrm{kJ/mol}, \\[6pt]
E_{\mathrm{LS}}\!\left(t_{2g}^6 e_g^0\right)
  &= 6(-0.4\,\Delta_{\mathrm{o}}) + 0(+0.6\,\Delta_{\mathrm{o}}) + 3\,P
   = -2.4\,\Delta_{\mathrm{o}} + 3\,P
   = -480 + 450 = -30\ \mathrm{kJ/mol}, \\[6pt]
\Delta E_{\mathrm{LS - HS}}
  &= E_{\mathrm{LS}} - E_{\mathrm{HS}}
   = -2\,\Delta_{\mathrm{o}} + 2\,P
   = -2(200) + 2(150) = -100\ \mathrm{kJ/mol}.
\end{aligned}
$$

Electron counts sum to six in both, but pairing differs. Coordination number six alone does not tell us which electronic state applies. Here $\Delta E_{\mathrm{LS - HS}} = -100\ \mathrm{kJ/mol} < 0$, so the model favors low spin. These energies omit bonding, covalency, entropy and other effects; the result is a limited bookkeeping comparison rather than a universal spin-transition prediction.

## Evidence and interpretation

Magnetic or spectroscopic observations can constrain electronic models, but one signal does not automatically reveal every ligand, geometry and oxidation state. Geometry can also change with ligand exchange or environment. A formation constant measures an equilibrium relationship rather than the speed at which the complex rearranges. Strong binding and slow exchange are distinct properties.

The combination of balances and model labels helps avoid overinterpretation. A donor count can delimit candidate structures; amount conservation can reject impossible complex concentrations; the simple energy calculation can compare two stipulated occupations. Each conclusion has its own assumptions and would need different evidence before being applied to an actual material.

## Worked example

Set complex concentration $x = [\mathrm{ML}]$ and subtract it from both analytical totals. Solve $x = 10^4(0.0010 - x)(0.0015 - x)$, retain the bounded root $x \approx 8.64110 \times 10^{-4}\ \mathrm{mol/L}$, and reconstruct both free species ($[\mathrm{M}] \approx 1.35890 \times 10^{-4}$, $[\mathrm{L}] \approx 6.35890 \times 10^{-4}\ \mathrm{mol/L}$). Check $K_f = x / ([\mathrm{M}][\mathrm{L}]) = 10^4\ \mathrm{L/mol}$ and both totals. Separately count six donors from three bidentate ligands. For the distinct $d^6$ model, compare lower/upper occupations and add the pairing-cost difference to obtain $-100\ \mathrm{kJ/mol}$. These examples do not identify one real complex.

## Common mistakes

Do not substitute total ligand $L_T$ for free ligand $[\mathrm{L}]$ without checking depletion. Do not confuse denticity, charge, oxidation state and spin. Reject inadmissible roots and unsupported geometric assignments.

## Limits of this lesson

All constants and energy parameters are synthetic; no chelation treatment, material recommendation or handling procedure is supplied. Original instruction has substantial AI assistance. The course remains partial, unreviewed and formative-only.
