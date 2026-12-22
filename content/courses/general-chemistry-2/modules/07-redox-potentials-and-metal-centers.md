# Redox direction and metal centers: the Nernst equation, electron flow and why ligands matter

Electrons flow from one molecule to another along gradients of reduction potential, and many of the molecules that pass them along hold a metal ion in a carefully shaped pocket. This lesson puts numbers on both ideas. The Nernst equation shows how a couple's actual potential depends on the ratio of oxidized to reduced forms, which sets the direction of electron transfer. Coordination chemistry explains how the geometry and ligands around a metal tune what it does, and how a chelator can strip metal ions from a solution.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use the Nernst equation to compute the actual reduction potential of a couple from its standard potential and the ratio of oxidized to reduced forms.
2. Predict the direction of electron transfer between two couples and compute the free-energy change from their potential difference.
3. Explain coordination number, geometry and ligand effects for biological metal centers, and calculate the free metal ion left after chelation.

## Reduction potentials and the Nernst equation

A half-reaction is written as a reduction, $\mathrm{Ox} + n\mathrm{e}^- \rightarrow \mathrm{Red}$, with a transformed standard potential $E^{\circ\prime}$ (biochemical standard state, $\mathrm{pH} = 7$). The higher the potential, the stronger the tendency to accept electrons. Because the reaction quotient for the reduction half-reaction is $Q = [\mathrm{Red}]/[\mathrm{Ox}]$, flipping the logarithm sign expresses the Nernst equation directly in terms of $[\mathrm{Ox}]/[\mathrm{Red}]$:

$$
\begin{aligned}
E &= E^{\circ\prime} - \frac{R T}{n F}\ln\!\left(\frac{[\mathrm{Red}]}{[\mathrm{Ox}]}\right)
   = E^{\circ\prime} + \frac{R T}{n F}\ln\!\left(\frac{[\mathrm{Ox}]}{[\mathrm{Red}]}\right) \\[6pt]
  &= E^{\circ\prime} + \frac{2.303\,R T}{n F}\log_{10}\!\left(\frac{[\mathrm{Ox}]}{[\mathrm{Red}]}\right).
\end{aligned}
$$

At physiological temperature $T = 37\ ^\circ\mathrm{C} = 310.15\ \mathrm{K}$, the base-$10$ thermal voltage prefactor is:

$$
\frac{2.303\,R T}{F}
  = \frac{2.303\,(8.314\ \mathrm{J\ mol^{-1}\ K^{-1}})(310.15\ \mathrm{K})}{96{,}485\ \mathrm{C\ mol^{-1}}}
  \approx 0.06155\ \mathrm{V},
$$

so each tenfold change in the ratio shifts a one-electron couple ($n = 1$) by about $62\ \mathrm{mV}$ and a two-electron couple ($n = 2$) by about $31\ \mathrm{mV}$.

**Synthetic example:** for the $\mathrm{NAD^+}/\mathrm{NADH}$ couple ($E^{\circ\prime} = -0.32\ \mathrm{V}$, $n = 2$) in a compartment where $[\mathrm{NAD^+}]/[\mathrm{NADH}] = 10$:

$$
E = -0.32\ \mathrm{V} + \frac{0.06155\ \mathrm{V}}{2}\,\log_{10}(10)
  = -0.32\ \mathrm{V} + 0.03078\ \mathrm{V}
  = -0.2892\ \mathrm{V}.
$$

A more oxidized pool (higher $[\mathrm{Ox}]/[\mathrm{Red}]$ ratio) raises $E$ and makes $\mathrm{NADH}$ a weaker electron donor, which is why the redox state of a compartment matters, not only the standard potential.

## Which way do electrons go?

Electrons flow spontaneously from the couple with the lower actual potential to the couple with the higher one. The free-energy change for transferring $n$ moles of electrons from donor to acceptor is:

$$
\begin{aligned}
\Delta E &= E_{\mathrm{acceptor}} - E_{\mathrm{donor}}, \\[6pt]
\Delta G &= -n F\,\Delta E.
\end{aligned}
$$

For electrons transferred from the $\mathrm{NADH}$ pool above ($E_{\mathrm{donor}} = -0.2892\ \mathrm{V}$) to a synthetic quinone-like acceptor at $E_{\mathrm{acceptor}} = 0.045\ \mathrm{V}$ ($n = 2$):

$$
\begin{aligned}
\Delta E &= 0.045\ \mathrm{V} - (-0.2892\ \mathrm{V}) = 0.3342\ \mathrm{V}, \\[6pt]
\Delta G &= -(2)\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)(0.3342\ \mathrm{V})
          \approx -64{,}491\ \mathrm{J\ mol^{-1}} \approx -64.5\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

A negative $\Delta G$ confirms the spontaneous direction. In the respiratory chain, this is the first step of a descent through carriers of increasing potential to oxygen.

## Metal centers: coordination number, geometry and ligands

A metal ion in a protein is held by **ligands**, atoms with lone pairs that donate into the metal's empty orbitals. The **coordination number** is the number of donor atoms bound; common geometries are tetrahedral ($4$), square planar ($4$) and octahedral ($6$). Examples:

- In heme, iron sits in a porphyrin ring that supplies four nitrogen ligands in a plane. A histidine from the protein binds below, and the sixth site above binds $\mathrm{O_2}$ in hemoglobin and myoglobin: an octahedral, six-coordinate iron. Only $\mathrm{Fe^{2+}}$ binds $\mathrm{O_2}$ reversibly; oxidized $\mathrm{Fe^{3+}}$ (as in methemoglobin) does not.
- Zinc ($\mathrm{Zn^{2+}}$) in many structural motifs is tetrahedral, held by cysteine sulfurs and histidine nitrogens; it does not change oxidation state, which suits a structural role.
- Copper and iron centers that do change oxidation state carry electrons. The ligands and geometry shift their reduction potentials by hundreds of millivolts, which is how one metal serves at different steps of a chain.

Ligands also split the energies of the metal's $d$ orbitals (ligand-field splitting $\Delta$). The size of the split sets the absorbed photon energy $\Delta = hc/\lambda$ and determines which wavelengths are absorbed, which is why heme proteins change color when they bind oxygen or change oxidation state.

## Chelation

A **chelator** binds a metal through several donor atoms at once. $\mathrm{EDTA}$, a hexadentate ligand ($\kappa = 6$), wraps a metal ion with six donors and binds far more strongly than six separate monodentate ligands would (the chelate effect, driven largely by the favorable entropy gain $\Delta S^\circ > 0$ from releasing multiple bound solvent molecules). That is why $\mathrm{EDTA}$-containing solutions are used to detach adherent cells: they remove $\mathrm{Ca^{2+}}$ and $\mathrm{Mg^{2+}}$ needed by adhesion proteins.

For $1:1$ complexation $\mathrm{Ca^{2+}} + \mathrm{Y^{4-}} \rightleftharpoons \mathrm{CaY^{2-}}$ with a synthetic conditional formation constant $K_f = 10^7\ \mathrm{M^{-1}}$ at the working $\mathrm{pH}$, bound complex $[\mathrm{CaY}] = 1\ \mathrm{mM} = 1.0 \times 10^{-3}\ \mathrm{M}$, and excess free $\mathrm{EDTA}$ $[\mathrm{Y}] = 1\ \mathrm{mM} = 1.0 \times 10^{-3}\ \mathrm{M}$:

$$
\begin{aligned}
K_f &= \frac{[\mathrm{CaY}]}{[\mathrm{Ca^{2+}}][\mathrm{Y}]} \\[6pt]
\implies [\mathrm{Ca^{2+}}]
  &= \frac{[\mathrm{CaY}]}{K_f\,[\mathrm{Y}]}
   = \frac{1.0 \times 10^{-3}\ \mathrm{M}}{\left(10^7\ \mathrm{M^{-1}}\right)\left(1.0 \times 10^{-3}\ \mathrm{M}\right)}
   = 1.0 \times 10^{-7}\ \mathrm{M} = 0.1\ \mu\mathrm{M}.
\end{aligned}
$$

The free calcium is $0.1\ \mu\mathrm{M}$, roughly ten-thousandfold below the bound amount ($1\ \mathrm{mM}$).

## Common mistakes

- Writing the Nernst ratio upside down; for a reduction written $\mathrm{Ox} + n\mathrm{e}^- \rightarrow \mathrm{Red}$, a higher $[\mathrm{Ox}]/[\mathrm{Red}]$ ratio raises $E$.
- Using standard potentials $E^{\circ\prime}$ to predict direction when the actual ratios are far from $1$.
- Forgetting $n$ in both the Nernst slope ($2.303\,RT/(nF)$) and $\Delta G = -n F \Delta E$.
- Assuming all metal sites do redox chemistry; zinc sites are usually structural.

## Worked example

**Problem.** How much would the $[\mathrm{NAD^+}]/[\mathrm{NADH}]$ ratio have to rise for the couple's potential to increase by $60\ \mathrm{mV}$ at $37\ ^\circ\mathrm{C}$?

$$
\begin{aligned}
\Delta E &= \frac{0.06155\ \mathrm{V}}{2}\,\Delta\!\left(\log_{10}\frac{[\mathrm{NAD^+}]}{[\mathrm{NADH}]}\right)
          = (30.8\ \mathrm{mV})\,\Delta\!\left(\log_{10}\frac{[\mathrm{NAD^+}]}{[\mathrm{NADH}]}\right), \\[6pt]
\Delta\!\left(\log_{10}\frac{[\mathrm{NAD^+}]}{[\mathrm{NADH}]}\right)
  &= \frac{60\ \mathrm{mV}}{30.8\ \mathrm{mV}} \approx 1.95\ \text{decades}
   \implies \frac{r_{\mathrm{final}}}{r_{\mathrm{initial}}} = 10^{1.95} \approx 89.
\end{aligned}
$$

**Step 1.** For $n = 2$, each decade of ratio adds $30.8\ \mathrm{mV}$.

**Step 2.** $60\ \mathrm{mV} / 30.8\ \mathrm{mV} \approx 1.95\ \text{decades}$, a factor of $10^{1.95} \approx 89$.

**Step 3.** Large shifts in a two-electron couple's potential need large changes in the ratio, which is one reason cells can hold different compartments at substantially different redox states.

## Limits of this lesson

All concentrations and the quinone-like potential are synthetic. Conditional formation constants depend on $\mathrm{pH}$ and competing ions, and potentials of protein-bound centers depend on their environment.
