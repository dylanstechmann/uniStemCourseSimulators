# Amines, Diazonium Chemistry & Heterocyclic Reactivity

**Module:** 11 (`organic-chemistry-2-11`) | **Scope:** Theoretical & synthetic acid–base and heteroaromatic reactivity models (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/), [UCI Chem 51C](https://open.uci.edu/courses/chem_51c_organic_chemistry.html), and [OpenStax 24.1](https://openstax.org/books/organic-chemistry/pages/24-1-naming-amines).

## 1. Hybridization, Resonance & Conjugate-Acid $\text{p}K_{aH}$ of Amines and Heterocycles

Amine basicity is quantified by the $\text{p}K_{aH}$ of its **conjugate ammonium ion** ($\text{R}_3\text{NH}^+ \rightleftharpoons \text{R}_3\text{N} + \text{H}^+$): higher $\text{p}K_{aH}$ denotes a stronger base. Three structural factors shift $\text{p}K_{aH}$ across over $14$ orders of magnitude:

| Nitrogen species | Hybridization & lone-pair role | Representative $\text{p}K_{aH}$ | Protonation site / aromaticity impact |
| --- | --- | --- | --- |
| Triethylamine ($\text{Et}_3\text{N}$) | $sp^3$ localized lone pair | $10.75$ | Localized ammonium; no aromatic loss |
| Imidazole (N3) | $sp^2$ in-plane lone pair (N1 lone pair is $6\pi$) | $6.99$ | Protonation at N3 **preserves** $6\pi$ aromaticity + symmetric amidinium resonance |
| Pyridine | $sp^2$ in-plane lone pair (orthogonal to $6\pi$ ring) | $5.23$ | Protonation **preserves** $6\pi$ aromaticity |
| Aniline ($\text{PhNH}_2$) | Delocalized into benzene $\pi$-system | $4.63$ | Protonation sacrifices $n_N \to \pi^*$ conjugation |
| Pyrrole | Lone pair **required** for $6\pi$ aromatic sextet | $-3.8$ | Protonation (at C2) **destroys** aromaticity |

Using the Henderson–Hasselbalch relation at buffered $\text{pH}$, the fraction of amine in its protonated conjugate-acid form is:

$$f_{\text{BH}^+} = \frac{[\text{BH}^+]}{[\text{B}] + [\text{BH}^+]} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_{aH}}}, \qquad f_{\text{B}} = 1 - f_{\text{BH}^+}.$$

Notice the sharp mechanistic contrast between **pyridine** and **pyrrole**: pyridine's lone pair sits in an $sp^2$ orbital in the ring plane perpendicular to the six $p_z$ orbitals, so pyridine is moderately basic ($\text{p}K_{aH} = 5.23$). Pyrrole's lone pair occupies a $p_z$ orbital and contributes $2$ of the $6\pi$ electrons; protonating pyrrole destroys its aromatic stabilization ($\sim 90\text{ kJ/mol}$), explaining why pyrrole is $10^{9}$ times less basic than pyridine!

## 2. Aryldiazonium Ions: Sandmeyer & Azo-Coupling Reactivity

Primary arylamines ($\text{ArNH}_2$) undergo nitrosation to form **aryldiazonium salts** ($\text{Ar–N}\equiv\text{N}^+$). Because $\text{N}_2$ is an extraordinarily stable neutral leaving group ($\text{N}\equiv\text{N}$ bond energy $945\text{ kJ/mol}$), aryldiazonium ions enable two orthogonal transformations:
1. **Dediazoniative Substitution (Sandmeyer & Balz–Schiemann):** Single-electron transfer from $\text{Cu(I)}$ salts ($\text{CuCl}, \text{CuBr}, \text{CuCN}$) or fluoroborate thermolysis replaces $-\text{N}_2^+$ with $-\text{Cl}, -\text{Br}, -\text{CN}, -\text{F}, -\text{OH}$, or $-\text{H}$ ($\text{H}_3\text{PO}_2$), installing substituents at positions inaccessible via direct EAS.
2. **Electrophilic Azo Coupling:** Without losing $\text{N}_2$, the terminal nitrogen of $\text{Ar–N}_2^+$ acts as a weak electrophile that couples exclusively with strongly activated $\pi$-rich arenes (phenoxide anions $\text{ArO}^-$ or dialkylanilines $\text{ArNR}_2$) to yield conjugated **azo compounds** ($\text{Ar–N=N–Ar}'$).

## 3. $\pi$-Excessive vs. $\pi$-Deficient Heteroaromatic EAS & NAS Regioselectivity

Heterocycles divide cleanly by ring $\pi$-electron density relative to benzene ($6\pi$ over $6$ atoms $= 1.00\ e^-/\text{atom}$):

- **$\pi$-Excessive 5-Membered Rings (Pyrrole, Furan, Thiophene; $6\pi / 5\text{ atoms} = 1.20\ e^-/\text{atom}$):** Far more reactive toward EAS than benzene (reactivity order: pyrrole $>$ furan $>$ thiophene $\gg$ benzene). Electrophilic attack occurs preferentially at **C2 ($\alpha$)** rather than **C3 ($\beta$)** because the C2 Wheland $\sigma$-complex has **three** major resonance contributors (delocalizing positive charge over C3, C5, and the heteroatom), whereas the C3 $\sigma$-complex has only **two**.
- **Indole (Benzo-fused Pyrrole, $10\pi$):** To preserve the intact $6\pi$ benzene ring in the $\sigma$-complex, EAS occurs selectively on the pyrrole ring at **C3 ($\beta$)**! At C3, positive charge delocalizes onto N1 without disrupting the fused benzene sextet, whereas C2 attack requires breaking benzene aromaticity to involve N1.
- **$\pi$-Deficient 6-Membered Pyridine ($6\pi / 6\text{ atoms}$, electronegative N):** Strongly deactivated toward EAS (and in acidic media protonated to pyridinium, $\text{pyH}^+$, even less reactive). When EAS does occur, it targets **C3 ($\beta$)** because C2/C4 attack places a high-energy sextet positive charge directly on electronegative nitrogen! Conversely, **nucleophilic aromatic substitution ($\text{S}_\text{N}\text{Ar}$ / Chichibabin)** occurs selectively at **C2 and C4**, where the anionic Meisenheimer intermediate places negative charge directly onto the electronegative ring nitrogen.

## 4. Worked Numerical Example

Analyze synthetic heterocycle acid–base and coupling system **SynthHet-11** at $298.15\text{ K}$:

1. **Protonation State at Buffered pH:** Compare pyridine ($\text{p}K_{aH} = 5.23$) and imidazole ($\text{p}K_{aH} = 6.99$) at $\text{pH} = 6.00$:
   - Pyridine: $f_{\text{BH}^+} = \frac{1}{1 + 10^{6.00 - 5.23}} = \frac{1}{1 + 5.8884} = 0.1452$ ($14.5\%$ protonated, $85.5\%$ neutral nucleophile).
   - Imidazole: $f_{\text{BH}^+} = \frac{1}{1 + 10^{6.00 - 6.99}} = \frac{1}{1 + 0.10233} = 0.9072$ ($90.7\%$ protonated).
2. **Proton-Transfer Equilibrium:** For proton transfer from pyridinium ($\text{p}K_{aH} = 5.23$) to imidazole ($\text{p}K_{aH} = 6.99$):
   $$K_{\text{PT}} = 10^{\text{p}K_{aH,\text{Im}} - \text{p}K_{aH,\text{py}}} = 10^{6.99 - 5.23} = 10^{1.76} = 57.54,$$
   corresponding to $\Delta G^\circ_{\text{PT}} = -2.47896 \ln(57.54) = -10.05\text{ kJ/mol}$.
3. **EAS C2 vs. C3 Ratio in Pyrrole:** If C2 attack on a substituted pyrrole has $\Delta G^\ddagger_{C3} - \Delta G^\ddagger_{C2} = 6.50\text{ kJ/mol}$ at $298.15\text{ K}$, then $[C2]/[C3] = \exp(6.50 / 2.47896) = 13.76$ ($93.2\%$ C2 regioisomer).

## 5. Assumptions and Scope Boundaries

Henderson–Hasselbalch fractions assume dilute aqueous reference states with unit activity coefficients. Heterocyclic regioselectivity models neglect extreme steric bulk at C2 (which can redirect EAS toward C3 in 2,5-disubstituted or $N$-TIPS pyrroles). All examples are synthetic structural models with zero diazonium detonation/thermal safety procedures or clinical pharmacology claims.
