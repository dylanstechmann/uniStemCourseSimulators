# Pericyclic Reactions I: Electrocyclic Ring Opening/Closing & Woodward–Hoffmann Rules

**Module:** 2 (`organic-chemistry-2-2`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/) and [OpenStax Organic Chemistry 30.1](https://openstax.org/books/organic-chemistry/pages/30-1-molecular-orbitals-of-conjugated-pi-systems).

## 1. Orbital Symmetry Conservation in Concerted Electrocyclizations

An **electrocyclic reaction** is a concerted, reversible intramolecular isomerization in which a conjugated polyene of $m$ $\pi$-electrons (or a cyclic system of $m - 2$ $\pi$-electrons plus one $\sigma$-bond) closes to form a ring with one new $\sigma$-bond and one fewer $\pi$-bond, or opens in the reverse direction. Unlike stepwise radical or ionic ring closures, concerted electrocyclizations pass through a single pericyclic transition state whose barrier is governed by **Woodward–Hoffmann conservation of orbital symmetry**.

To form a bonding $\sigma$ overlap between the terminal $p_z$ lobes of an open-chain polyene, the two terminal $sp^2$ carbons must rotate by $90^\circ$ in one of two stereochemically distinct modes:

- **Conrotatory motion ($C_2$-symmetric):** Both terminal carbons rotate in the **same angular direction** (both clockwise or both counterclockwise). This pathway preserves a two-fold rotational axis ($C_2$) throughout the reaction coordinate.
- **Disrotatory motion ($\sigma$-symmetric):** The two terminal carbons rotate in **opposite angular directions** (one clockwise, one counterclockwise). This pathway preserves a mirror plane ($\sigma$) bisecting the forming or breaking $\sigma$-bond.

## 2. Frontier Molecular Orbital (HOMO) Derivation of Selection Rules

The stereochemical selection rules follow directly from the nodal parity of the Highest Occupied Molecular Orbital (HOMO) of the open-chain polyene with $n_{\pi}$ conjugated $\pi$-electrons ($n_{\pi} = 4n$ or $4n+2$ for integer $n \ge 1$):

1. Recall from Module 1 that the $k$-th Hückel MO has $k - 1$ vertical nodes. Thus, if $k$ is **odd**, the terminal $p_z$ lobes have the **same phase** on the same face (symmetric with respect to $\sigma$, antisymmetric with respect to $C_2$). If $k$ is **even**, the terminal $p_z$ lobes have **opposite phases** on the same face (antisymmetric with respect to $\sigma$, symmetric with respect to $C_2$).
2. **Ground-State Thermal Reactions ($\Delta$):**
   - For a **$4n$ $\pi$-electron** polyene (e.g., 1,3-butadiene, $n_{\pi} = 4$), the thermal HOMO is $\psi_2$ ($k = 2$, even, 1 node). Its terminal lobes are out of phase on the top face. Achieving constructive in-phase $\sigma$ overlap requires **conrotatory** rotation.
   - For a **$(4n+2)$ $\pi$-electron** polyene (e.g., hexa-1,3,5-triene, $n_{\pi} = 6$), the thermal HOMO is $\psi_3$ ($k = 3$, odd, 2 nodes). Its terminal lobes are in phase on the top face. Achieving constructive $\sigma$ overlap requires **disrotatory** rotation.
3. **Photochemical Reactions ($h\nu$):**
   - Electronic excitation promotes one electron from the ground-state HOMO ($\psi_{n/2}$) to the LUMO ($\psi_{n/2+1}$), which becomes the photochemical HOMO (or SOMO controlling symmetry). Because $k$ increases by $1$, the terminal lobe parity flips.
   - Therefore, a **$4n$ $\pi$-electron** system under $h\nu$ undergoes **disrotatory** closure/opening, whereas a **$(4n+2)$ $\pi$-electron** system under $h\nu$ undergoes **conrotatory** closure/opening.

## 3. First-Principles Derivation: Symmetry Correlation, Möbius Eigenvalues & Torquoselectivity

### 3.1 Exact Symmetry Eigenvalues and State-Correlation Barrier Origin

Why does a symmetry-forbidden pathway incur a massive $45\text{–}65\text{ kJ/mol}$ barrier? Track the eigenvalues of the preserved symmetry operator $\hat{R} \in \{\hat{\sigma}, \hat{C}_2\}$ across all $n$ orbitals of the reacting system. For an open-chain linear polyene Hückel orbital $\psi_k$ with $c_{jk} = \sqrt{2/(n+1)}\sin(jk\pi/(n+1))$, reversing the chain index $j \mapsto n + 1 - j$ gives $\sin((n+1-j)k\pi/(n+1)) = (-1)^{k-1}\sin(jk\pi/(n+1))$. Because reflection across the bisecting mirror plane $\hat{\sigma}$ maps each top lobe to the opposite end's top lobe without changing sign, whereas $\hat{C}_2$ maps top lobes to bottom lobes (introducing an extra factor of $-1$ from the $p_z$ odd inversion parity):

$$\hat{\sigma}\,\psi_k = (-1)^{k-1}\,\psi_k, \qquad \hat{C}_2\,\psi_k = (-1)^{k}\,\psi_k.$$

In the closed cyclobutene product ($n_{\pi} = 4$), the four participating orbitals have fixed parities: $\sigma$ ($+1$ under both $\hat{\sigma}$ and $\hat{C}_2$), $\pi$ ($+1$ under $\hat{\sigma}$, $-1$ under $\hat{C}_2$), $\pi^*$ ($-1$ under $\hat{\sigma}$, $+1$ under $\hat{C}_2$), and $\sigma^*$ ($-1$ under both). Applying the non-crossing rule (orbitals of identical symmetry cannot cross along a symmetry-preserving path):

- **Conrotatory ($\hat{C}_2$ preserved):** Ground-state butadiene occupies $\psi_1 (-)$ and $\psi_2 (+)$, which correlate directly with cyclobutene $\pi (-)$ and $\sigma (+)$—bonding maps smoothly to bonding with **no avoided crossing**.
- **Disrotatory ($\hat{\sigma}$ preserved):** Ground-state butadiene occupies $\psi_1 (+)$ and $\psi_2 (-)$, whereas cyclobutene ground-state bonding orbitals are $\sigma (+)$ and $\pi (+)$. Consequently, $\psi_2 (-)$ is forced upward toward antibonding $\sigma^* (-)$ while $\pi (+)$ must correlate with antibonding $\psi_3 (+)$. At the midpoint where the closed-shell ground configuration $\psi_1^2 \psi_2^2$ attempts to cross the doubly excited configuration $\psi_1^2 \psi_3^2$, configuration interaction splits the two states into an **avoided crossing** of barrier height $\Delta\Delta G^\ddagger_{\text{forb-allow}} \sim 45\text{–}65\text{ kJ/mol}$.

### 3.2 Zimmerman Möbius vs. Hückel Cyclic Transition-State Derivation

Zimmerman and Dewar showed that the orbital-correlation selection rules are algebraically identical to comparing **Hückel** (zero sign inversions) versus **Möbius** (one odd sign inversion) cyclic transition-state secular matrices of $N$ participating atomic orbitals.

For a **Hückel** ring ($H_{1,N} = +\beta$, periodic boundary condition $\psi_{j+N} = +\psi_j$), Bloch's theorem gives $E_k^{\text{Hückel}} = \alpha + 2\beta\cos(2\pi k / N)$ ($k = 0, \dots, N-1$), featuring a single non-degenerate lowest orbital ($k = 0$) followed by degenerate pairs—producing closed-shell aromatic stability for **$4n+2$ electrons**.

For a **Möbius** ring (conrotatory twist producing one phase inversion, $H_{1,N} = -\beta$, antiperiodic boundary condition $\psi_{j+N} = -\psi_j$), the wavevector shifts by half an integer, $e^{i\theta N} = -1 \implies \theta_k = (2k+1)\pi / N$:

$$E_k^{\text{Möbius}} = \alpha + 2\beta\cos\!\left(\frac{(2k+1)\pi}{N}\right), \qquad k = 0, 1, \dots, N-1.$$

Notice the topological shift: **there is no non-degenerate bottom level!** Every bonding level appears as a degenerate pair from the bottom up, so closed shells occur cleanly at **$4n$ electrons**. Evaluating the 4-electron conrotatory transition state ($N = 4$) explicitly:

$$E_{0,3}^{\text{Möbius}} = \alpha + 2\beta\cos\!\left(\frac{\pi}{4}\right) = \alpha + \sqrt{2}\,\beta \approx \alpha + 1.4142\beta, \qquad E_{1,2}^{\text{Möbius}} = \alpha - \sqrt{2}\,\beta.$$

Filling four electrons into the doubly degenerate bonding pair yields $E_{\pi}^{\text{Möbius}}(4e^-) = 4\alpha + 4\sqrt{2}\,\beta = 4\alpha + 5.6569\beta$. Relative to two localized $\pi$-bonds ($4\alpha + 4\beta$), the Möbius cyclic transition state gains a large aromatic delocalization stabilization:

$$\frac{\text{DE}_{\text{Möbius}}(4e^-)}{|\beta|} = 4\sqrt{2} - 4 = 1.6569,$$

whereas the competing disrotatory Hückel cyclic array ($N = 4$) has levels $\alpha + 2\beta, \alpha, \alpha, \alpha - 2\beta$, giving $E_{\pi}^{\text{Hückel}}(4e^-) = 4\alpha + 4\beta$ and **zero** delocalization stabilization ($\text{DE}_{\text{Hückel}} = 0$, open-shell antiaromatic diradicaloid).

### 3.3 Eyring Barrier Scaling and Perturbative Torquoselectivity

Under thermal Eyring kinetics, decomposing $\Delta\Delta G^\ddagger = \Delta\Delta H^\ddagger - T\Delta\Delta S^\ddagger$ yields the allowed-to-forbidden rate-constant ratio:

$$\frac{k_{\text{allowed}}}{k_{\text{forbidden}}} = \exp\!\left(\frac{\Delta G^\ddagger_{\text{forbidden}} - \Delta G^\ddagger_{\text{allowed}}}{R T}\right), \qquad \log_{10}\!\left(\frac{k_{\text{allowed}}}{k_{\text{forbidden}}}\right) = \frac{\Delta\Delta G^\ddagger}{2.302585\, R T}.$$

When two symmetry-allowed conrotatory directions of a 3-substituted cyclobutene compete—rotating substituent $X$ **outward** to $(E)$-diene versus **inward** to $(Z)$-diene—Houk's second-order orbital perturbation model partitions the torquoselective barrier difference $\Delta\Delta G^\ddagger_{\text{in-out}} = \Delta G^\ddagger_{\text{in}} - \Delta G^\ddagger_{\text{out}}$ into two opposing terms:

- **$\pi$-Donor substituents ($-\text{OR}, -\text{NR}_2, -\text{F}, -\text{R}$):** An inward-rotating filled lone pair $n_X$ overlaps directly with the breaking $\sigma$-bond HOMO inside the ring, creating a destabilizing 4-electron Pauli repulsion $\Delta E^{(4e^-)} > 0$. Rotating outward avoids this overlap and lowers the barrier ($\Delta G^\ddagger_{\text{out}} < \Delta G^\ddagger_{\text{in}}$).
- **Strong $\pi$-acceptor substituents ($-\text{CHO}, -\text{COR}, -\text{BH}_2$):** Rotating inward aligns the vacant low-lying acceptor orbital ($\pi^*_A$ or $p_B$) with the high-lying breaking $\sigma$-bond HOMO, generating a stabilizing 2-electron donor–acceptor interaction $\Delta E^{(2e^-)} \propto -S_{\sigma,\pi^*_A}^2 / (E_{\pi^*_A} - E_{\sigma}) < 0$ strong enough to overcome steric congestion ($\Delta G^\ddagger_{\text{in}} < \Delta G^\ddagger_{\text{out}}$).

## 4. Quantitative Scaling and Regime Comparison

The table below compares cyclic transition-state topologies and Eyring allowed-vs.-forbidden discrimination across electron counts and temperatures (evaluated at a representative symmetry penalty $\Delta\Delta G^\ddagger = 52.0\text{ kJ/mol}$):

| Regime / Ring size ($N$) | Topology & allowed thermal mode | Photochemical ($h\nu$) mode | Cyclic TS $\text{DE}_{\text{allowed}} / |\beta|$ | Cyclic TS $\text{DE}_{\text{forbidden}} / |\beta|$ | Representative Eyring discrimination ($\Delta\Delta G^\ddagger = 52.0\text{ kJ/mol}$) |
| --- | --- | --- | ---: | ---: | --- |
| $4e^-$ ($N = 4$) | Möbius, conrotatory ($C_2$) | Disrotatory ($\sigma$) | $1.6569$ | $0.0000$ | $T = 298.15\text{ K}$: $\log_{10}(k_a/k_f) = 9.11$ ($1.29 \times 10^{9}$) |
| $6e^-$ ($N = 6$) | Hückel, disrotatory ($\sigma$) | Conrotatory ($C_2$) | $2.0000$ | $0.9282$ | $T = 350.0\text{ K}$: $\log_{10}(k_a/k_f) = 7.76$ ($5.76 \times 10^{7}$) |
| $8e^-$ ($N = 8$) | Möbius, conrotatory ($C_2$) | Disrotatory ($\sigma$) | $2.4525$ | $1.6569$ | $T = 400.0\text{ K}$: $\log_{10}(k_a/k_f) = 6.79$ ($6.17 \times 10^{6}$) |
| High-$T$ thermal limit | Same symmetry rules apply | — | — | — | $T = 500.0\text{ K}$: $\log_{10}(k_a/k_f) = 5.43$ ($2.71 \times 10^{5}$) |

Notice two quantitative lessons: (i) raising temperature from $298\text{ K}$ to $500\text{ K}$ compresses the symmetry-selectivity exponent by nearly four orders of magnitude, yet allowed selectivity still exceeds $10^{5}:1$ for concerted paths; and (ii) the aromatic stabilization gap between Hückel and Möbius shrinks monotonically as $N$ grows ($1.657 \to 1.072 \to 0.796\,|\beta|$).

## 5. Worked Numerical Example

Consider synthetic substituted cyclobutene **SynthCB-2** undergoing thermal $4\pi$-electron electrocyclic ring opening at $T = 360.0\text{ K}$ ($RT = 2.9932\text{ kJ/mol}$):

1. **Symmetry selection:** A cyclobutene $\to$ 1,3-butadiene ring opening involves $4$ electrons ($2$ $\pi$ + $2$ $\sigma$, i.e., $4n$ with $n = 1$). Thermal reaction proceeds strictly via **conrotatory** rotation. For *cis*-3,4-dimethylcyclobutene, conrotatory opening turns one methyl group inward and one outward, yielding exclusively $(2E,4Z)$-hexa-2,4-diene; *trans*-3,4-dimethylcyclobutene gives $(2E,4E)$-hexa-2,4-diene (major, both outward) or $(2Z,4Z)$ (sterically disfavored).
2. **Allowed vs. forbidden rate ratio:** Given a synthetic symmetry penalty $\Delta\Delta G^\ddagger_{\text{forb-allow}} = 58.0\text{ kJ/mol}$ at $360.0\text{ K}$:
   $$\frac{k_{\text{con}}}{k_{\text{dis}}} = \exp\!\left(\frac{58.0}{8.31446 \times 10^{-3} \times 360.0}\right) = \exp(19.377) = 2.60 \times 10^{8}.$$
3. **Photochemical threshold:** If an acyclic triene in the same model has $\pi \to \pi^*$ vertical excitation energy $\Delta E = 435.0\text{ kJ/mol}$, the corresponding wavelength is $\lambda = 119627 / 435.0 = 275.0\text{ nm}$.
4. **Torquoselectivity branching:** If a donor substituent favors outward conrotatory opening over inward by $\Delta\Delta G^\ddagger_{\text{in-out}} = 12.5\text{ kJ/mol}$ at $360.0\text{ K}$, then $[E\text{-out}]/[Z\text{-in}] = \exp(12.5 / 2.99321) = 65.11$, giving outward fraction $65.11 / 66.11 = 0.9849$ ($98.5\%$).

## 6. Model Breakdown and Experimental Confounders

Woodward–Hoffmann concerted electrocyclic rules fail or require modification under four physical confounders:

- **Geometric locking and diradical bypass:** When a cyclobutene is fused to a small bridged bicyclic ring (e.g., *cis*-fused bicyclo[3.2.0] or [2.2.0] frameworks), conrotatory opening would twist an impossibly strained *trans*-alkene inside a 5- or 6-membered ring. The molecule then abandons concerted orbital symmetry and undergoes homolytic $\text{C–C}$ cleavage to a stepwise **1,4-diradical** intermediate, eroding stereospecificity once temperatures exceed the radical bond-dissociation threshold.
- **Conical intersections and non-adiabatic photochemistry:** Photochemical electrocyclizations do not traverse a simple single excited-state barrier; instead, the excited $S_1$ wavepacket funnels rapidly back to the ground state $S_0$ through a **conical intersection** ($S_1/S_0$ degeneracy). Ground-state conformational populations (*NEER principle*: Non-Equilibration of Excited Rotamers) and excited-state decay branching ratios frequently govern product mixtures more strongly than ideal symmetry correlation alone.
- **Steric override of electronic torquoselectivity:** Although $-\text{CHO}$ strongly favors inward rotation electronically, placing a massive bulky substituent (such as $-t\text{Bu}$ or $-\text{SiR}_3$) adjacent to the inward trajectory introduces steric clash that can partially or completely invert inward torquoselectivity.
- **Competing secondary thermal isomerization:** If ring-opening temperatures are high enough to trigger subsequent $(E)/(Z)$ bond rotation, $[1,5]$-hydride shifts, or reverse electrocyclization, the isolated product distribution reflects thermodynamic equilibration rather than initial kinetic orbital-symmetry stereospecificity.

## 7. Assumptions and Scope Boundaries

Selection rules assume concerted, single-barrier pathways without thermal diradical stepwise cleavage. Excitation energies neglect solvent Stokes shifts and vibrational Franck–Condon broadening. All parameters are synthetic theoretical models with zero wet-lab photochemical safety recipes or reactor specifications.
