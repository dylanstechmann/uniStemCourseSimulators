# Stereochemical Recognition, Eudismic Ratio, Atropisomerism, and Macrocyclic Preorganization

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Chiral Target Discrimination: Easson–Stedman and Eudismic Metrics

Because protein binding sites are constructed from homochiral L-amino acids, enantiomers ($R$ vs. $S$) experience diastereomeric complexes with distinct binding free energies. Under the classical **Easson–Stedman three-point attachment** model, the higher-affinity **eutomer** aligns three complementary pharmacophoric groups into three pocket subsites, whereas the lower-affinity **distomer** can engage at most two simultaneously or suffers a steric clash.

Stereoselectivity is quantified by the **Eudismic Ratio (ER)** and **Eudismic Index (EI)**:

$$\text{ER} = \frac{K_d(\text{distomer})}{K_d(\text{eutomer})} \ge 1, \qquad \text{EI} = \log_{10}\text{ER} = \frac{\Delta\Delta G^\circ_{\text{enant}}}{2.302585\,R T},$$

where $\Delta\Delta G^\circ_{\text{enant}} = \Delta G^\circ(\text{distomer}) - \Delta G^\circ(\text{eutomer}) > 0$. **Pfeiffer's rule** observes empirically across many chiral series that $\text{EI}$ tends to increase with eutomer affinity when the stereocenter sits directly at a tight pharmacophoric anchor, whereas stereocenters projecting into bulk solvent show $\text{ER} \approx 1$.

## 2. Atropisomer Interconversion Kinetics

Restricted rotation around an $sp^2$–$sp^2$ biaryl or C–N bond creates axial chirality (**atropisomerism**). Whether atropisomers behave as separable configurational stereoisomers or rapidly interconverting conformers depends on the rotational free-energy barrier $\Delta G^\ddagger$ via the Eyring transition-state equation:

$$k_{\text{rac}} = \frac{k_B T}{h}\exp\!\left(-\frac{\Delta G^\ddagger}{R T}\right), \qquad t_{1/2,\text{rac}} = \frac{\ln 2}{2\,k_{\text{rac}}},$$

where the factor of $2$ accounts for reversible $M \rightleftharpoons P$ equilibration toward a $50:50$ racemic mixture ($k_{\text{approach}} = k_{M\to P} + k_{P\to M} = 2 k_{\text{rac}}$). At $310.15\text{ K}$, barriers below $\sim 85\text{ kJ/mol}$ interconvert in seconds (Class 1), intermediate barriers of $95\text{–}110\text{ kJ/mol}$ interconvert over minutes to days (Class 2 risk), and barriers above $115\text{ kJ/mol}$ remain configurationally stable for years (Class 3).

## 3. Conformational Preorganization and Macrocyclization

Flexible ligands adopt a Boltzmann distribution over $M$ solution conformers, of which only a small fraction $f_{\text{bio}}$ matches the bound geometry. In a simplified two-state model where the bioactive state lies $\Delta E_{\text{conf}} > 0$ above the global minimum:

$$f_{\text{bio}} = \frac{1}{1 + \exp\!\left(\frac{\Delta E_{\text{conf}}}{R T}\right)}.$$

Freezing $N_{\text{rot}}$ rotatable bonds upon binding incurs roughly $2.0\text{–}3.0\text{ kJ/mol}$ of conformational entropy penalty per rotor. Macrocyclization or ortho-substituent torsional locking preorganizes the bioactive shape in solution, capturing up to $8\text{–}15\text{ kJ/mol}$ in $\Delta\Delta G^\circ$ ($30\times\text{–}400\times$ gain in $K_d$) provided the linker introduces minimal ring strain.

## 4. Worked Example: Eudismic Energy and Atropisomer Barrier

Consider a chiral biaryl kinase inhibitor at $T = 298.15\text{ K}$ with eutomer $K_d = 2.50\text{ nM}$ and distomer $K_d = 500\text{ nM}$, and rotational barrier $\Delta G^\ddagger = 102.0\text{ kJ/mol}$ at $310.15\text{ K}$:

1. **Eudismic metrics:**
   $$\text{ER} = \frac{500}{2.50} = 200, \qquad \text{EI} = \log_{10}(200) = 2.301, \qquad \Delta\Delta G^\circ_{\text{enant}} = (8.31446 \times 10^{-3})(298.15)\ln(200) = 13.13\text{ kJ/mol}.$$
2. **Atropisomer racemization half-life at $310.15\text{ K}$:**
   $$\frac{k_B T}{h} = \frac{(1.380649 \times 10^{-23})(310.15)}{6.62607015 \times 10^{-34}} = 6.46247 \times 10^{12}\text{ s}^{-1},$$
   $$k_{\text{rac}} = 6.46247 \times 10^{12}\exp\!\left(-\frac{102.0}{0.00831446 \times 310.15}\right) = 4.287 \times 10^{-5}\text{ s}^{-1}, \qquad t_{1/2,\text{rac}} = \frac{\ln 2}{2 \times 4.287 \times 10^{-5}} = 8084\text{ s} = 2.25\text{ h}.$$

## 5. Model Assumptions and Scope Boundaries

Eyring calculations assume unit transmission coefficient ($\kappa = 1$) and temperature-independent $\Delta G^\ddagger$ over narrow spans, while two-state Boltzmann fractions neglect solvation-dependent conformer degeneracy. All examples are nonclinical physical organic models excluding preparative chiral separations or clinical stereoisomer regulation.
