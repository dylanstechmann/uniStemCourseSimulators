# Stereochemical Recognition, Eudismic Ratio, Atropisomerism, and Macrocyclic Preorganization

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Chiral Target Discrimination, Axial Chirality, and Conformational Freezing

Because protein binding pockets are built from homochiral L-amino acids, enantiomers ($R$ vs. $S$, or axial $M$ vs. $P$) form diastereomeric complexes with distinct binding free energies. Under the classical **Easson–Stedman three-point attachment** model, the higher-affinity **eutomer** engages three complementary subsites simultaneously, whereas the **distomer** engages at most two without steric clash or torsional distortion. Stereoselectivity is measured by the **Eudismic Ratio (ER)** and **Eudismic Index (EI)**:

$$\text{ER} = \frac{K_d(\text{distomer})}{K_d(\text{eutomer})} \ge 1, \qquad \text{EI} = \log_{10}\text{ER} = \text{p}K_d(\text{eutomer}) - \text{p}K_d(\text{distomer}) = \frac{\Delta\Delta G^\circ_{\text{enant}}}{2.302585\,R T}.$$

Restricted rotation around hindered $sp^2\text{–}sp^2$ biaryl or $\text{C–N}$ bonds produces axial chirality (**atropisomerism**), whose configurational stability obeys Eyring transition-state theory. Complementarily, **macrocyclization** preorganizes flexible ligands into their bioactive geometry, trading conformational entropy gains against induced linker ring strain.

## 2. First-Principles Derivations

### 2.1 Eudismic Thermodynamics and Pfeiffer's Rule Affinity Scaling

In achiral aqueous buffer, mirror-image symmetry guarantees identical free-ligand standard chemical potentials ($\mu^\circ(L_{\text{eu}}) = \mu^\circ(L_{\text{dis}})$). Subtracting standard binding free energies cancels unbound solvation identically and isolates the diastereomeric complex free-energy difference:

$$\Delta\Delta G^\circ_{\text{enant}} = \Delta G^\circ(\text{distomer}) - \Delta G^\circ(\text{eutomer}) = \mu^\circ(P\cdot L_{\text{dis}}) - \mu^\circ(P\cdot L_{\text{eu}}) = R T \ln(\text{ER}).$$

Converting to base-10 logarithms yields $\text{EI} = \Delta\Delta G^\circ_{\text{enant}} / [R T \ln(10)]$ ($5.708\text{ kJ/mol}$ per EI unit at $298.15\text{ K}$).

To explain **Pfeiffer's rule** (stereoselectivity rises with eutomer potency), partition each enantiomer's affinity into a non-chiral baseline $\text{p}K_0$, a stereocenter-anchored contribution $\text{p}K_{\text{anchor}}$, and a chiral steric-coupling fraction $\alpha \in [0, 1]$:

$$\text{p}K_d(\text{eu}) = \text{p}K_0 + \text{p}K_{\text{anchor}}, \qquad \text{p}K_d(\text{dis}) = \text{p}K_0 + (1 - \alpha)\,\text{p}K_{\text{anchor}} - \Delta_{\text{clash}}.$$

Eliminating $\text{p}K_{\text{anchor}}$ across a congeneric series yields **Lehmann's linear eudismic relation**:

$$\text{EI} = \text{EAQ}\,\text{p}K_d(\text{eu}) + b, \qquad \text{EAQ} = \frac{d\,\text{EI}}{d\,\text{p}K_d(\text{eu})}.$$

Here the **Eudismic Affinity Quotient (EAQ)** diagnoses stereocenter anchoring: $\text{EAQ} \approx 0.5\text{–}1.0$ signals tight pharmacophoric engagement (Pfeiffer's rule holds), $\text{EAQ} \approx 0$ signals a solvent-exposed stereocenter ($\text{ER} \approx 1$, Pfeiffer exception), and $\text{EAQ} < 0$ indicates a binding-mode shift that selectively improves distomer accommodation.

### 2.2 Reversible Eyring Racemization Kinetics and the Factor of Two

For axial atropisomers interconverting symmetrically as $M \underset{k_{\text{rac}}}{\overset{k_{\text{rac}}}{\rightleftharpoons}} P$ with conserved total concentration $c_0 = c_M + c_P$ and enantiomeric excess $ee(t) = (c_M - c_P)/c_0$, subtracting the symmetric rate equations $dc_M/dt = -k_{\text{rac}} c_M + k_{\text{rac}} c_P$ and $dc_P/dt = +k_{\text{rac}} c_M - k_{\text{rac}} c_P$ gives:

$$\frac{d(c_M - c_P)}{dt} = -2\,k_{\text{rac}}\,(c_M - c_P) \implies ee(t) = ee(0)\,e^{-2 k_{\text{rac}} t}.$$

Because equilibration approaches the $50:50$ racemate from both sides simultaneously, $k_{\text{approach}} = 2\,k_{\text{rac}}$, proving the exact **factor-of-two racemization half-life** coupled to the Eyring barrier $\Delta G^\ddagger$ ($\kappa = 1$):

$$k_{\text{rac}} = \frac{k_B T}{h}\exp\!\left(-\frac{\Delta G^\ddagger}{R T}\right), \qquad t_{1/2,\text{rac}} = \frac{\ln 2}{2\,k_{\text{rac}}}.$$

At $310.15\text{ K}$ ($k_B T / h = 6.462 \times 10^{12}\text{ s}^{-1}$, $R T = 2.5787\text{ kJ/mol}$), every $+5.94\text{ kJ/mol}$ added to $\Delta G^\ddagger$ slows racemization tenfold, separating Class 1 ($\Delta G^\ddagger < 85\text{ kJ/mol}$, $t_{1/2} < \text{seconds}$), Class 2 ($\Delta G^\ddagger \approx 95\text{–}110\text{ kJ/mol}$, $t_{1/2} \sim \text{min–days}$ drift risk), and Class 3 ($\Delta G^\ddagger > 115\text{ kJ/mol}$, $t_{1/2} > \text{years}$).

### 2.3 Conformational Preorganization Entropy Gain and Macrocyclic Torsional Strain Balance

A flexible ligand samples solution conformers $\{i\}$ with internal energies $E_i \ge 0$ and partition function $Z_{\text{free}} = \sum_i e^{-E_i / R T}$. The equilibrium population of the bioactive state (energy $E_{\text{bio}}$, degeneracy $\Omega_{\text{bound}}$) is $f_{\text{bio}} = \Omega_{\text{bound}} e^{-E_{\text{bio}}/R T} / Z_{\text{free}}$. Selecting only the bioactive pose incurs a conformational free-energy penalty $\Delta G^\circ_{\text{conf}} = -R T \ln f_{\text{bio}}$. In a simplified two-state model (global minimum at $E_0 = 0$ and single bioactive state at $\Delta E_{\text{conf}} > 0$), $Z_{\text{free}} = 1 + e^{-\Delta E_{\text{conf}}/R T}$ yields:

$$f_{\text{bio}} = \frac{1}{1 + \exp\!\left(\dfrac{\Delta E_{\text{conf}}}{R T}\right)}, \qquad \Delta G^\circ_{\text{conf}} = R T \ln\!\left(1 + \exp\!\left(\frac{\Delta E_{\text{conf}}}{R T}\right)\right).$$

When $\Delta E_{\text{conf}} = 0$ (two isoenergetic states), $\Delta G^\circ_{\text{conf}} = R T \ln 2 = 1.72\text{ kJ/mol}$ at $298.15\text{ K}$; when $\Delta E_{\text{conf}} \gg R T$, $\Delta G^\circ_{\text{conf}} \approx \Delta E_{\text{conf}}$ plus an exponential suppression of $f_{\text{bio}}$. More generally, for $\Omega_{\text{free}}$ isoenergetic solution conformers collapsing onto $\Omega_{\text{bound}}$ bound states, the pure **conformational entropy penalty** is:

$$-T\Delta S^\circ_{\text{conf}} = +R T \ln\!\left(\frac{\Omega_{\text{free}}}{\Omega_{\text{bound}}}\right).$$

Cyclizing an acyclic scaffold ($\Omega_{\text{free}}$) into a macrocycle ($\Omega_{\text{macro}} < \Omega_{\text{free}}$, same bound contacts) captures preorganization entropy $-R T \ln(\Omega_{\text{free}}/\Omega_{\text{macro}}) < 0$, while introducing linker **torsional/angle strain** $\Delta E_{\text{strain}} = E_{\text{bio,macro}} - E_{\text{bio,acyclic}}$:

$$\Delta\Delta G^\circ_{\text{macro}} = \Delta G^\circ_{\text{bind,macro}} - \Delta G^\circ_{\text{bind,acyclic}} = \Delta E_{\text{strain}} - R T \ln\!\left(\frac{\Omega_{\text{free}}}{\Omega_{\text{macro}}}\right).$$

Net affinity improves ($\Delta\Delta G^\circ_{\text{macro}} < 0$) if and only if induced torsional strain remains strictly below the preorganization ceiling:

$$\Delta E_{\text{strain}} < R T \ln\!\left(\frac{\Omega_{\text{free}}}{\Omega_{\text{macro}}}\right).$$

An overly short or misaligned linker violates this inequality, locking the ligand into an inactive pose and degrading $K_d$.

## 3. Quantitative Scaling & Regime Comparison

| Stereochemical / Conformational Regime | Dimensionless / Energetic Criterion | Governing Closed-Form Law | Design Implication & Stability Window |
| --- | --- | --- | --- |
| High-EAQ chiral anchor | $\text{EAQ} \approx 0.6\text{–}1.0$, $\Delta\Delta G^\circ_{\text{enant}} > 10\text{ kJ/mol}$ | $\text{ER} = \exp(\Delta\Delta G^\circ_{\text{enant}}/R T)$ | Stereocenter anchors binding; single eutomer essential |
| Solvent-exposed stereocenter | $\text{EAQ} \approx 0$, $\Delta\Delta G^\circ_{\text{enant}} \approx 0$ | $\text{ER} \approx 1$, $\text{EI} \approx 0$ | Pfeiffer exception; evaluate achiral replacement |
| Class 1 atropisomers | $\Delta G^\ddagger < 85\text{ kJ/mol}$ at $310.15\text{ K}$ | $t_{1/2,\text{rac}} < 10\text{ s}$ | Rapid axial rotation; behaves as flexible achiral lead |
| Class 2 atropisomers (drift zone) | $\Delta G^\ddagger \approx 95\text{–}110\text{ kJ/mol}$ | $t_{1/2,\text{rac}} \sim \text{min to days}$ | Racemizes during assay; add ortho bulk or symmetrize |
| Class 3 atropisomers | $\Delta G^\ddagger > 115\text{ kJ/mol}$ | $t_{1/2,\text{rac}} > 1\text{ yr}$ | Configurationally stable single axial stereoisomer |
| Strain-free macrocycle | $\Delta E_{\text{strain}} \ll R T \ln(\Omega_{\text{free}}/\Omega_{\text{macro}})$ | $\Delta\Delta G^\circ \approx -R T \ln(\Omega_{\text{free}}/\Omega_{\text{macro}})$ | Captures $6\text{–}15\text{ kJ/mol}$ ($10\times\text{–}400\times$ gain in $K_d$) |
| Over-constrained macrocycle | $\Delta E_{\text{strain}} > R T \ln(\Omega_{\text{free}}/\Omega_{\text{macro}})$ | $\Delta\Delta G^\circ > 0$ | Linker locks wrong dihedral; potency drops |

## 4. Worked Example: Eudismic Energy, Atropisomer Barrier, and Macrocyclic Strain Balance

Consider a chiral biaryl inhibitor ($T = 298.15\text{ K}$) with eutomer $K_d = 2.50\text{ nM}$, distomer $K_d = 500\text{ nM}$, rotational barrier $\Delta G^\ddagger = 102.0\text{ kJ/mol}$ at $310.15\text{ K}$, and a macrocycle reducing isoenergetic conformers from $\Omega_{\text{free}} = 24$ to $\Omega_{\text{macro}} = 2$ with strain $\Delta E_{\text{strain}} = +2.40\text{ kJ/mol}$ at $298.15\text{ K}$:

1. **Eudismic metrics:**
   $$\text{ER} = \frac{500}{2.50} = 200, \qquad \text{EI} = \log_{10}(200) = 2.301, \qquad \Delta\Delta G^\circ_{\text{enant}} = (8.31446 \times 10^{-3})(298.15)\ln(200) = 13.13\text{ kJ/mol}.$$
2. **Atropisomer racemization half-life at $310.15\text{ K}$:**
   $$\frac{k_B T}{h} = \frac{(1.380649 \times 10^{-23})(310.15)}{6.62607015 \times 10^{-34}} = 6.46247 \times 10^{12}\text{ s}^{-1},$$
   $$k_{\text{rac}} = 6.46247 \times 10^{12}\exp\!\left(-\frac{102.0}{0.00831446 \times 310.15}\right) = 4.287 \times 10^{-5}\text{ s}^{-1}, \qquad t_{1/2,\text{rac}} = \frac{\ln 2}{2 \times 4.287 \times 10^{-5}} = 8084\text{ s} = 2.25\text{ h}.$$
   A $2.25\text{ h}$ half-life falls squarely in the Class 2 stereochemical-drift liability zone; introducing an *ortho* chlorine substituent that raises $\Delta G^\ddagger$ by $+16.0\text{ kJ/mol}$ to $118.0\text{ kJ/mol}$ suppresses $k_{\text{rac}}$ by $\exp(16.0 / 2.5787) = 495$-fold, extending $t_{1/2,\text{rac}}$ to $1114\text{ h}$ ($46.4\text{ days}$).
3. **Macrocyclization free-energy balance at $298.15\text{ K}$:**
   $$\Delta\Delta G^\circ_{\text{macro}} = +2.40 - (2.47896)\ln\!\left(\frac{24}{2}\right) = +2.40 - 6.16 = -3.76\text{ kJ/mol} \implies \frac{K_{d,\text{acyclic}}}{K_{d,\text{macro}}} = \exp\!\left(\frac{3.76}{2.47896}\right) = 4.56\times.$$
   Because $+2.40\text{ kJ/mol}$ of linker strain lies well below the $6.16\text{ kJ/mol}$ preorganization ceiling, cyclization achieves a $4.56$-fold potency gain; if a tighter linker raised $\Delta E_{\text{strain}}$ to $+7.50\text{ kJ/mol}$, net $\Delta\Delta G^\circ_{\text{macro}}$ would turn unfavorable ($+1.34\text{ kJ/mol}$), weakening $K_d$ by $1.72\times$.

## 5. Model Breakdown & Experimental Confounders

- **Eutomer impurity masking distomer affinity:** When true $\text{ER} = 1000$, just $0.5\%$ eutomer contamination inside a distomer stock ($99.0\%$ $ee$) caps observed $\text{ER}_{\text{obs}} \le 200$, severely understating true chiral discrimination.
- **Enthalpy–entropy redistribution upon cyclization:** Rigidifying a ligand alters unbound hydration shells, frequently converting expected $-T\Delta S_{\text{preorg}}$ gains into $\Delta\Delta H^\circ$ shifts in ITC even while net $\Delta\Delta G^\circ$ tracks statistical predictions.
- **Catalyzed epimerization and Kramers friction:** Enolizable $\alpha$-stereocenters invert via acid/base or enzymatic pathways vastly faster than uncatalyzed Eyring barriers, and viscous solvents reduce transmission coefficient $\kappa < 1$.
- **Divergent off-target stereoselectivity:** Chiral CYP450 enzymes, P-gp, and hERG channels can recognize the distomer preferentially even when primary-target $\text{ER} \approx 1$.

All examples are nonclinical physical-organic models excluding preparative chiral separations, synthesis protocols, clinical stereoisomer regulation, or human dosing.
