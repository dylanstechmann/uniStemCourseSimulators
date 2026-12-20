# Ligand Efficiency Metrics (LE, LLE, BEI) and Physicochemical Drug-Likeness Bounds

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Normalizing Affinity for Molecular Size and Lipophilicity

Optimizing potency ($K_d$ or $\text{IC}_{50}$) alone routinely yields oversized, hydrophobic scaffolds whose poor solubility and rapid metabolic clearance derail optimization. Efficiency metrics normalize binding free energy against heavy-atom count, molecular weight, polar surface area, or lipophilicity to distinguish genuine pocket complementarity from lipophilic bulk.

**Ligand Efficiency (LE)** measures average binding free energy per non-hydrogen (heavy) atom $N_{\text{HA}}$:

$$\text{LE} = \frac{-\Delta G^\circ_{\text{bind}}}{N_{\text{HA}}} = \frac{R T \ln(10)\,\text{p}K_d}{N_{\text{HA}}}.$$

In medicinal chemistry convention ($\text{kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}$ at $298.15\text{ K}$), $R T \ln(10)/4.184 = 1.36426\text{ kcal/mol}$, giving $\text{LE} = 1.36426\,\text{p}K_d / N_{\text{HA}}$. Sustaining $\text{LE} \ge 0.30\text{–}0.35$ during fragment-to-lead elaboration prevents molecular-weight creep. **Lipophilic Ligand Efficiency (LLE or LipE)** subtracts $\log P$ (or $\log D_{7.4}$) from potency:

$$\text{LLE} = \text{p}K_d - \log D_{7.4} \qquad (\text{or } \text{p}K_i - \log P).$$

Complementary descriptors include **LELP** ($\log P / \text{LE}$), **Binding Efficiency Index (BEI)** ($\text{p}K_d / (\text{MW}/1000)$), and **Surface Efficiency Index (SEI)** ($\text{p}K_d / (\text{TPSA}/100)$). Empirical oral property-space heuristics complement efficiency tracking: **Lipinski's Rule of 5** ($\text{MW} \le 500\text{ Da}$, $c\log P \le 5$, $\text{HBD} \le 5$, $\text{HBA} \le 10$) and **Veber's bounds** ($N_{\text{rot}} \le 10$, $\text{TPSA} \le 140\text{ \AA}^2$, or $\le 90\text{ \AA}^2$ for CNS entry).

## 2. First-Principles Derivations

### 2.1 Heavy-Atom Ligand Efficiency, Incremental Group Efficiency, and Standard-State Dependence

Dividing $-\Delta G^\circ_{\text{bind}} = -R T \ln(K_d / c^\circ)$ ($c^\circ = 1\text{ M}$) by $N_{\text{HA}}$ yields $\text{LE} = R T \ln(10)\,\text{p}K_d / N_{\text{HA}}$. When elaborating a core ($N_{\text{HA}}$, $\text{LE}_1$) by adding $\Delta N_{\text{HA}}$ heavy atoms that shift binding energy by $\Delta\Delta G^\circ < 0$, the **incremental Group Efficiency (GE)** is:

$$\text{GE} = \frac{-\Delta\Delta G^\circ}{\Delta N_{\text{HA}}} = \frac{R T \ln(10)\,\Delta\text{p}K_d}{\Delta N_{\text{HA}}}.$$

The elaborated analog's efficiency $\text{LE}_2$ is an exact atom-weighted average of core and substituent efficiencies:

$$\text{LE}_2 = \frac{N_{\text{HA}}\,\text{LE}_1 + \Delta N_{\text{HA}}\,\text{GE}}{N_{\text{HA}} + \Delta N_{\text{HA}}} = \text{LE}_1 + \frac{\Delta N_{\text{HA}}}{N_{\text{HA}} + \Delta N_{\text{HA}}}\left(\text{GE} - \text{LE}_1\right) \implies \frac{d\,\text{LE}}{d N_{\text{HA}}} = \frac{\text{GE} - \text{LE}}{N_{\text{HA}}}.$$

Elaboration therefore improves $\text{LE}$ if and only if marginal $\text{GE}$ exceeds current average $\text{LE}$. Crucially, absolute $\text{LE}$ is **standard-state dependent**: replacing $c^\circ = 1\text{ M}$ with $c'^\circ$ shifts $\text{LE}$ by $-\frac{R T \ln(c'^\circ / 1\text{ M})}{N_{\text{HA}}}$, which varies with $N_{\text{HA}}$ and distorts cross-size comparisons. Incremental $\text{GE}$ cancels $c^\circ$ identically and gives a thermodynamically invariant measure of substituent quality.

### 2.2 Lipophilic Ligand Efficiency as a Solvation-Corrected Free-Energy Difference

Because $P = [L]_{\text{oct}}/[L]_{\text{aq}}$ is the octanol–water equilibrium constant, transferring neutral ligand from water to $n$-octanol carries free energy $\Delta G^\circ_{\text{oct}\leftarrow\text{aq}} = -R T \ln(10)\,\log P$. Subtracting this nonspecific hydrophobic transfer term from aqueous binding free energy $\Delta G^\circ_{\text{bind}} = -R T \ln(10)\,\text{p}K_i$ isolates the free energy of transferring the ligand **from an octanol-like hydrophobic phase into the target binding site**:

$$\Delta G^\circ_{\text{bind}\leftarrow\text{oct}} = \Delta G^\circ_{\text{bind}} - \Delta G^\circ_{\text{oct}\leftarrow\text{aq}} = -R T \ln(10)\left(\text{p}K_i - \log P\right) = -R T \ln(10)\,\text{LLE}.$$

Across an analog edit $1 \to 2$, standard-state dependence cancels completely:

$$\Delta\Delta G^\circ_{\text{spec}} = \Delta\Delta G^\circ_{\text{bind}} - \Delta\Delta G^\circ_{\text{oct}\leftarrow\text{aq}} = -R T \ln(10)\,\Delta\text{LLE}.$$

At $298.15\text{ K}$, each $+1.0$ jump in $\text{LLE}$ captures $-5.708\text{ kJ/mol}$ ($-1.364\text{ kcal/mol}$) of specific polar, electrostatic, or shape-complementary binding beyond generic hydrophobic desolvation. If adding lipophilic groups yields $\Delta\text{p}K_i = \Delta\log P$, then $\Delta\text{LLE} = 0$ and specific recognition has stalled.

### 2.3 BEI, SEI, and Thermodynamic Size-Scaling Penalties During Molecular-Weight Growth

Letting $\bar{m} = \text{MW} / N_{\text{HA}}$ be mean heavy-atom mass ($\sim 13.5\text{ Da/HA}$ for C/N/O scaffolds, rising to $16\text{–}20\text{ Da/HA}$ with Br/I halogens), **BEI** and **SEI** relate directly to $\text{LE}$ and polarity density:

$$\text{BEI} = \frac{\text{p}K_i}{\text{MW}/1000} = \frac{1000}{R T \ln(10)\,\bar{m}}\,\text{LE} \approx \frac{733.0}{\bar{m}}\,\text{LE}, \qquad \text{SEI} = \frac{\text{p}K_i}{\text{TPSA}/100}, \qquad \frac{\text{BEI}}{\text{SEI}} = \frac{10\,\text{TPSA}}{\text{MW}}.$$

As molecules grow from fragments ($N_{\text{HA}} \approx 14$) into leads ($N_{\text{HA}} \approx 34$), raw $\text{LE}$ decays systematically for two physical reasons:
1. **Surface-to-volume geometry:** Ligand volume scales as $V \propto N_{\text{HA}}$, so maximum contact surface area scales only as $A_{\text{contact}} \propto N_{\text{HA}}^{2/3}$, forcing maximal energy per heavy atom to decline as $\text{LE}_{\text{max}} \propto N_{\text{HA}}^{-1/3}$.
2. **Rigid-body entropy and pocket saturation:** Complexation pays a nearly constant translational/rotational entropy cost ($\sim 15\text{–}25\text{ kJ/mol}$) plus $\sim 2\text{–}3\text{ kJ/mol}$ per frozen rotatable bond, while finite pocket volume caps noncovalent affinity near $-\Delta G^\circ \approx 60\text{–}65\text{ kJ/mol}$ (Kuntz ceiling).

To remove geometric size bias, **Fit Quality (FQ)** normalizes observed $\text{LE}$ against Reynolds' size-dependent empirical spline:

$$\text{LE}_{\text{scale}}(N_{\text{HA}}) = 0.0715 + \frac{7.5328}{N_{\text{HA}}} + \frac{25.7079}{N_{\text{HA}}^2} - \frac{361.4722}{N_{\text{HA}}^3}, \qquad \text{FQ} = \frac{\text{LE}}{\text{LE}_{\text{scale}}(N_{\text{HA}})}.$$

Maintaining $\text{FQ} \ge 0.80$ tracks near-optimal binding quality even as raw $\text{LE}$ declines naturally at higher $N_{\text{HA}}$. Notice that at $N_{\text{HA}} = 16$, Reynolds' spline gives $\text{LE}_{\text{scale}}(16) = 0.0715 + 0.4708 + 0.1004 - 0.0883 = 0.554\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}$, whereas by $N_{\text{HA}} = 34$, the geometric ceiling falls nearly in half to $\text{LE}_{\text{scale}}(34) = 0.0715 + 0.2216 + 0.0222 - 0.0092 = 0.306\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}$. Without this size normalization, mature oral-sized leads would be unfairly penalized against tiny fragments that only occupy a single binding-site hot spot.

## 3. Quantitative Scaling & Regime Comparison

| Efficiency Metric / Regime | Governing Formula | Size / Lipophilicity Scaling | Diagnostic Target & Breakdown Signal |
| --- | --- | --- | --- |
| Ligand Efficiency ($\text{LE}$) | $\dfrac{1.36426\,\text{p}K_d}{N_{\text{HA}}}$ ($298.15\text{ K}$) | Decays as $\sim N_{\text{HA}}^{-1/3}$ above $N_{\text{HA}} > 25$ | $\ge 0.30\text{–}0.35\text{ kcal/(mol}\cdot\text{HA)}$; $c^\circ$-dependent |
| Group Efficiency ($\text{GE}$) | $\dfrac{1.36426\,\Delta\text{p}K_d}{\Delta N_{\text{HA}}}$ | $c^\circ$-invariant; raises $\text{LE}$ iff $\text{GE} > \text{LE}$ | $\text{GE} \ge 0.30$ justifies motif; $< 0.15$ flags dead bulk |
| Lipophilic LE ($\text{LLE}$) | $\text{p}K_d - \log D_{7.4}$ | Isolates $-\Delta G^\circ_{\text{bind}\leftarrow\text{oct}}$ | $\ge 5.0$ target for leads; $\Delta\text{LLE} \le 0$ flags grease inflation |
| $\text{LELP}$ | $\log P / \text{LE}$ | Joint lipophilicity and atom penalty | $-10 < \text{LELP} < 10$ oral window; diverges as $\text{LE} \to 0$ |
| $\text{BEI}$ & $\text{SEI}$ | $\dfrac{\text{p}K_d}{\text{MW}/1000}$, $\dfrac{\text{p}K_d}{\text{TPSA}/100}$ | $\text{BEI}$ catches heavy halogens (Br, I) | $\text{BEI} \ge 16\text{–}20$; $\text{BEI}/\text{SEI} = 10\,\text{TPSA}/\text{MW}$ |
| Fit Quality ($\text{FQ}$) | $\text{LE} / \text{LE}_{\text{scale}}(N_{\text{HA}})$ | Corrects geometric surface-area decay | $\text{FQ} \approx 0.8\text{–}1.0$ across all molecular sizes |
| Ro5 & Veber space | $\text{MW} \le 500$, $c\log P \le 5$, $\text{TPSA} \le 140\text{ \AA}^2$ | Empirical oral dissolution/flux bounds | $> 1$ Ro5 violation raises ADME risk; bRo5 macrocycles exempt |

## 4. Worked Example: Comparing Two Synthetic Analogs and Group Efficiency

Compare Fragment Hit A ($\text{p}K_d = 5.60$, $N_{\text{HA}} = 16$, $\log D_{7.4} = 1.40$, $\text{MW} = 225\text{ Da}$, $\text{TPSA} = 52.0\text{ \AA}^2$) against Lipophilic Analog B ($\text{p}K_d = 7.40$, $N_{\text{HA}} = 34$, $\log D_{7.4} = 4.60$, $\text{MW} = 490\text{ Da}$, $\text{TPSA} = 68.0\text{ \AA}^2$) at $298.15\text{ K}$:

1. **Ligand Efficiency and Group Efficiency:**
   $$\text{LE}_A = \frac{1.36426 \times 5.60}{16} = 0.477, \qquad \text{LE}_B = \frac{1.36426 \times 7.40}{34} = 0.297, \qquad \text{GE}_{A\to B} = \frac{1.36426 \times (7.40 - 5.60)}{34 - 16} = 0.136.$$
   Since $\text{GE}_{A\to B} = 0.136 \ll \text{LE}_A$, the 18-atom elaboration diluted efficiency sharply.
2. **LLE, BEI, SEI, Fit Quality, and LELP:**
   $$\text{LLE}_A = 5.60 - 1.40 = 4.20, \qquad \text{LLE}_B = 7.40 - 4.60 = 2.80 \quad (\Delta\text{LLE} = -1.40),$$
   $$\text{BEI}_A = \frac{5.60}{0.225} = 24.9, \qquad \text{BEI}_B = \frac{7.40}{0.490} = 15.1, \qquad \text{SEI}_A = \frac{5.60}{0.520} = 10.8, \qquad \text{SEI}_B = \frac{7.40}{0.680} = 10.9,$$
   $$\text{FQ}_A = \frac{0.477}{0.554} = 0.861, \qquad \text{FQ}_B = \frac{0.297}{0.306} = 0.971, \qquad \text{LELP}_A = 2.93, \qquad \text{LELP}_B = 15.49.$$

Notice the crucial diagnostic contrast: Fit Quality $\text{FQ}_B = 0.971$ appears superficially strong because $\text{FQ}$ adjusts only for heavy-atom count $N_{\text{HA}}$ and ignores lipophilicity completely. Only when paired with $\text{LLE}$ (which plunged by $-1.40$ units, representing $+7.99\text{ kJ/mol}$ worse specific recognition relative to octanol partitioning) and $\text{LELP}$ (which jumped past $15$) does the audit expose Analog B's potency gain as nonspecific hydrophobic inflation rather than productive polar complementarity.

## 5. Model Breakdown & Experimental Confounders

- **Heavy-atom halogen bias:** $\text{LE}$ weights carbon ($12\text{ Da}$) identically to bromine ($80\text{ Da}$) or iodine ($127\text{ Da}$); pairing $\text{LE}$ with $\text{BEI}$ exposes halogen-driven mass creep.
- **Assay mismatch and $c\log P$ drift:** Mixing substrate-dependent $\text{IC}_{50}$ with $K_d$ or relying on uncalibrated $c\log P$ predictors (errors of $\pm 0.5\text{–}1.5$ log units on heterocycles) corrupts $\text{LE}$ and $\text{LLE}$ rankings; ionizable series require experimental $\log D_{7.4}$.
- **Beyond-Rule-of-5 (bRo5) chameleonic scaffolds:** Macrocycles and targeted degraders use solvent-exposed linkers or dynamic intramolecular hydrogen bonds to permeate membranes outside classical Ro5/Veber cutoffs.
- **Negative-$\log D_{7.4}$ LLE inflation:** Very polar molecules ($\log D_{7.4} < 0$) can show $\text{LLE} > 7$ despite collapsed passive membrane permeability, requiring joint permeability verification.

All examples are synthetic nonclinical teaching calculations excluding regulatory approval, preparative synthesis, or human dosing.
