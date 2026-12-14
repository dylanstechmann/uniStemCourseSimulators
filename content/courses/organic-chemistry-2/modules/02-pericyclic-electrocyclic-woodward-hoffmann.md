# Pericyclic Reactions I: Electrocyclic Ring Opening/Closing & Woodward–Hoffmann Rules

**Module:** 2 (`organic-chemistry-2-2`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/) and [OpenStax Organic Chemistry 30.1](https://openstax.org/books/organic-chemistry/pages/30-1-molecular-orbitals-of-conjugated-pi-systems).

## 1. Orbital Symmetry Conservation in Concerted Electrocyclizations

An **electrocyclic reaction** is a concerted, reversible intramolecular isomerization in which a conjugated polyene of $m$ $\pi$-electrons (or a cyclic system of $m - 2$ $\pi$-electrons plus one $\sigma$-bond) closes to form a ring with one new $\sigma$-bond and one fewer $\pi$-bond, or opens in the reverse direction. Unlike stepwise radical or ionic ring closures, concerted electrocyclizations pass through a single pericyclic transition state whose barrier is governed by **Woodward–Hoffmann conservation of orbital symmetry**.

To form a bonding $\sigma$ overlap between the terminal $p_z$ lobes of an open-chain polyene, the two terminal $\text{sp}^2$ carbons must rotate by $90^\circ$ in one of two stereochemically distinct modes:

- **Conrotatory motion ($C_2$-symmetric):** Both terminal carbons rotate in the **same angular direction** (both clockwise or both counterclockwise). This pathway preserves a two-fold rotational axis ($C_2$) throughout the reaction coordinate.
- **Disrotatory motion ($\sigma$-symmetric):** The two terminal carbons rotate in **opposite angular directions** (one clockwise, one counterclockwise). This pathway preserves a mirror plane ($\sigma$) bisecting the forming or breaking $\sigma$-bond.

## 2. Frontier Molecular Orbital (HOMO) Derivation of Selection Rules

The stereochemical selection rules follow directly from the nodal parity of the Highest Occupied Molecular Orbital (HOMO) of the open-chain polyene with $n_{\pi}$ conjugated $\pi$-electrons ($n_{\pi} = 4n$ or $4n+2$ for integer $n \ge 1$):

1. Recall from Module 1 that the $k$-th Hückel MO has $k - 1$ vertical nodes. Thus, if $k$ is **odd**, the terminal $p_z$ lobes have the **same phase** on the same face (symmetric with respect to $\sigma$, antisymmetric with respect to $C_2$). If $k$ is **even**, the terminal $p_z$ lobes have **opposite phases** on the same face (antisymmetric with respect to $\sigma$, symmetric with respect to $C_2$).
2. **Ground-State Thermal Reactions ($\Delta$):**
   - For a **$4n$ $\pi$-electron** polyene (e.g., 1,3-butadiene, $n_{\pi} = 4$), the thermal HOMO is $\psi_2$ ($k = 2$, even, 1 node). Its terminal lobes are out of phase on the top face. Achieving constructive in-phase $\sigma$ overlap requires **conrotatory** rotation.
   - For a **$(4n+2)$ $\pi$-electron** polyene (e.g., hexa-1,3,5-triene, $n_{\pi} = 6$), the thermal HOMO is $\psi_3$ ($k = 3$, odd, 2 nodes). Its terminal lobes are in phase on the top face. Achieving constructive $\sigma$ overlap requires **disrotatory** rotation.
3. **Photochemical Reactions ($h\nu$):**
   - Electronic excitation promotes one electron from the ground-state HOMO ($\psi_{n/2}$) to the LUMO ($\psi_{n/2+1}$), which becomes the photochemical HOMO (or SOMO controlling symmetry). Because $k$ increases by $1$, the terminal lobe parity flips!
   - Therefore, a **$4n$ $\pi$-electron** system under $h\nu$ undergoes **disrotatory** closure/opening, whereas a **$(4n+2)$ $\pi$-electron** system under $h\nu$ undergoes **conrotatory** closure/opening.

| $\pi$-Electron count ($n_{\pi}$) | Thermal ($\Delta$) allowed mode | Photochemical ($h\nu$) allowed mode | Transition-state aromaticity (Zimmerman) |
| --- | --- | --- | --- |
| $4n$ ($4, 8, \dots$) | Conrotatory ($C_2$) | Disrotatory ($\sigma$) | Möbius (1 phase inversion, $4n$) |
| $4n+2$ ($2, 6, 10, \dots$) | Disrotatory ($\sigma$) | Conrotatory ($C_2$) | Hückel (0 phase inversions, $4n+2$) |

Zimmerman's aromatic-transition-state formulation provides an equivalent topological check: a conrotatory ring closure enforces one sign inversion (a **Möbius** orbital array), which is aromatic for $4n$ electrons, whereas a disrotatory ring closure has zero sign inversions (a **Hückel** orbital array), which is aromatic for $4n+2$ electrons.

## 3. Quantitative Barrier Separation, Stereochemical Mapping & Torquoselectivity

The forbidden pathway is not impossible in principle; rather, it encounters a symmetry-imposed correlation barrier $\Delta\Delta G^\ddagger = \Delta G^\ddagger_{\text{forbidden}} - \Delta G^\ddagger_{\text{allowed}}$ typically exceeding $45\text{–}65\text{ kJ/mol}$ due to an avoided crossing with a doubly excited electronic configuration. Under thermal Eyring scaling at temperature $T$:

$$\frac{k_{\text{allowed}}}{k_{\text{forbidden}}} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{forbidden}} - \Delta G^\ddagger_{\text{allowed}}}{R T}\right).$$

Even a conservative orbital-symmetry penalty of $50\text{ kJ/mol}$ at $350\text{ K}$ ($RT = 2.910\text{ kJ/mol}$) gives $k_{\text{allowed}}/k_{\text{forbidden}} = \exp(50/2.910) \approx 2.9 \times 10^{7}$, guaranteeing virtually complete stereospecificity for concerted pathways unless severe geometric strain locks the ring against the allowed rotation.

When an allowed conrotatory opening of a 3-substituted cyclobutene can rotate the substituent either **outward** (forming the $(E)$-diene) or **inward** (forming the $(Z)$-diene), electronic donor/acceptor effects break the degeneracy between the two conrotatory directions—a phenomenon termed **torquoselectivity**:

- **$\pi$-Donor substituents** (such as $-\text{OR}$, $-\text{NR}_2$, or alkyl groups) destabilize the breaking $\sigma$-bond less when rotating **outward**, because an inward-rotating donor lone pair experiences destabilizing filled-filled repulsion with the breaking $\sigma$ orbital ($\Delta G^\ddagger_{\text{out}} < \Delta G^\ddagger_{\text{in}}$).
- **Strong $\pi$-acceptor substituents** (such as $-\text{CHO}$, $-\text{COR}$, or $-\text{BH}_2$) possess low-lying vacant $p$ or $\pi^*$ orbitals that engage in stabilizing donor–acceptor interaction with the breaking $\sigma$-bond when rotating **inward**, favoring inward rotation ($\Delta G^\ddagger_{\text{in}} < \Delta G^\ddagger_{\text{out}}$) even against mild steric hindrance!

## 4. Worked Numerical Example

Consider synthetic substituted cyclobutene **SynthCB-2** undergoing thermal $4\pi$-electron electrocyclic ring opening at $T = 360.0\text{ K}$ ($RT = 2.9932\text{ kJ/mol}$):

1. **Symmetry selection:** A cyclobutene $\to$ 1,3-butadiene ring opening involves $4$ electrons ($2$ $\pi$ + $2$ $\sigma$, i.e., $4n$ with $n = 1$). Thermal reaction proceeds strictly via **conrotatory** rotation. For *cis*-3,4-dimethylcyclobutene, conrotatory opening turns one methyl group inward and one outward, yielding exclusively $(2E,4Z)$-hexa-2,4-diene; *trans*-3,4-dimethylcyclobutene gives $(2E,4E)$-hexa-2,4-diene (major, both outward) or $(2Z,4Z)$ (sterically disfavored).
2. **Allowed vs. forbidden rate ratio:** Given a synthetic symmetry penalty $\Delta\Delta G^\ddagger_{\text{forb-allow}} = 58.0\text{ kJ/mol}$ at $360.0\text{ K}$:
   $$\frac{k_{\text{con}}}{k_{\text{dis}}} = \exp\!\left(\frac{58.0}{8.31446 \times 10^{-3} \times 360.0}\right) = \exp(19.377) = 2.60 \times 10^{8}.$$
3. **Photochemical threshold:** If an acyclic triene in the same model has $\pi \to \pi^*$ vertical excitation energy $\Delta E = 435.0\text{ kJ/mol}$, the corresponding wavelength is $\lambda = 119627 / 435.0 = 275.0\text{ nm}$.
4. **Torquoselectivity branching:** If a donor substituent favors outward conrotatory opening over inward by $\Delta\Delta G^\ddagger_{\text{in-out}} = 12.5\text{ kJ/mol}$ at $360.0\text{ K}$, then $[E\text{-out}]/[Z\text{-in}] = \exp(12.5/2.9932) = 65.10$, giving outward fraction $65.10 / 66.10 = 0.9849$ ($98.5\%$).

## 5. Assumptions and Scope Boundaries

Selection rules assume concerted, single-barrier pathways without thermal diradical stepwise cleavage (which can intervene at extreme temperatures or when bridged bicyclic strain blocks conrotation). Excitation energies neglect solvent Stokes shifts and vibrational Franck–Condon broadening. All parameters are synthetic theoretical models with zero wet-lab photochemical safety recipes or reactor specifications.
