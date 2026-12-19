# Ligand Efficiency Metrics (LE, LLE, BEI) and Physicochemical Drug-Likeness Bounds

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Normalizing Affinity for Molecular Size and Lipophilicity

Optimizing potency ($K_d$ or $\text{IC}_{50}$) alone routinely produces bloated, hydrophobic molecules whose poor aqueous solubility and high nonspecific binding derail downstream properties. Efficiency metrics normalize binding energy against molecular size or lipophilicity to separate genuine local binding quality from sheer molecular bulk.

**Ligand Efficiency (LE)** measures average binding free energy per non-hydrogen (heavy) atom $N_{\text{HA}}$:

$$\text{LE} = \frac{-\Delta G^\circ_{\text{bind}}}{N_{\text{HA}}} = \frac{R T \ln(10)\,\text{p}K_d}{N_{\text{HA}}}.$$

In medicinal chemistry convention (kilocalories per mole per heavy atom at $298.15\text{ K}$), $R T \ln(10) / 4.184 = 1.36426\text{ kcal/mol}$, giving $\text{LE} \approx 1.364\,\text{p}K_d / N_{\text{HA}}$ (often approximated as $1.37\,\text{pIC}_{50}/N_{\text{HA}}$). Retaining $\text{LE} \ge 0.30\text{–}0.35\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}$ during fragment-to-lead elaboration prevents molecular weight inflation. Because $\text{LE}$ decays naturally at larger $N_{\text{HA}}$ due to surface-area limits, **Fit Quality (FQ)** scales $\text{LE}$ against an empirical size-dependent spline, while **Binding Efficiency Index (BEI)** normalizes potency by molecular weight in kilodaltons: $\text{BEI} = \text{p}K_d / (\text{MW} / 1000)$.

**Lipophilic Ligand Efficiency (LLE or LipE)** strips out nonspecific hydrophobic partitioning by subtracting $\log P$ (or $\log D_{7.4}$ for ionizable ligands) from potency:

$$\text{LLE} = \text{p}K_d - \log D_{7.4}.$$

Increasing $\text{p}K_d$ by $+1.0$ while increasing $\log D_{7.4}$ by $+1.0$ yields $\Delta\text{LLE} = 0$, signaling that affinity came purely from hydrophobic desolvation rather than specific polar or geometric complementarity. Complementary **LELP** ($\log P / \text{LE}$) penalizes excessive lipophilicity when efficiency is low.

## 2. Empirical Physicochemical Property Spaces

Empirical analyses of oral small-molecule property space highlight boundary heuristics—not rigid laws—reflecting dissolution, passive membrane permeation, and entropic flexibility:
- **Lipinski Rule of 5:** $\text{MW} \le 500\text{ Da}$, $c\log P \le 5$, hydrogen-bond donors $\text{HBD} \le 5$, and hydrogen-bond acceptors $\text{HBA} \le 10$ (more than one violation flags heightened solubility/permeability risk).
- **Veber Oral Polarity & Flexibility Bounds:** rotatable bond count $N_{\text{rot}} \le 10$ and topological polar surface area $\text{TPSA} \le 140\text{ \AA}^2$ (with tighter $\text{TPSA} \le 90\text{ \AA}^2$ typical for central nervous system penetration).

## 3. Worked Example: Comparing Two Synthetic Analogs

Compare Fragment Hit A ($\text{p}K_d = 5.60$, $N_{\text{HA}} = 16$, $\log D_{7.4} = 1.40$, $\text{MW} = 225\text{ Da}$) with Lipophilic Analog B ($\text{p}K_d = 7.40$, $N_{\text{HA}} = 34$, $\log D_{7.4} = 4.60$, $\text{MW} = 490\text{ Da}$) at $298.15\text{ K}$:

1. **Ligand Efficiency:**
   $$\text{LE}_A = \frac{1.36426 \times 5.60}{16} = 0.477\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{HA}^{-1}, \qquad \text{LE}_B = \frac{1.36426 \times 7.40}{34} = 0.297.$$
2. **Lipophilic Ligand Efficiency and BEI:**
   $$\text{LLE}_A = 5.60 - 1.40 = 4.20, \qquad \text{LLE}_B = 7.40 - 4.60 = 2.80,$$
   $$\text{BEI}_A = \frac{5.60}{0.225} = 24.9, \qquad \text{BEI}_B = \frac{7.40}{0.490} = 15.1.$$

Although Analog B is $63\times$ more potent than Fragment A, its $\text{LE}$ dropped below $0.30$ and its $\text{LLE}$ fell by $1.40$ units—meaning all potency gain was bought through excess size and grease.

## 4. Model Assumptions and Scope Boundaries

Efficiency indices treat every heavy atom equally regardless of atomic weight or buried fraction and depend on consistent assay conditions ($K_d$ vs. $\text{IC}_{50}$) and accurate $\log D_{7.4}$. Beyond-Rule-of-5 macrocycles or targeted protein degraders operate outside classical Ro5 bounds via chameleonic intramolecular hydrogen bonding. All examples are synthetic nonclinical teaching calculations excluding regulatory approval or human dosing.
