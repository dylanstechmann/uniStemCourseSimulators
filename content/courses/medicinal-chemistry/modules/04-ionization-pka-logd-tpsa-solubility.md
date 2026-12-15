# Acid–Base Ionization ($\text{p}K_a$), $\log D_{7.4}$, $\text{TPSA}$, and pH-Dependent Aqueous Solubility

**Course:** Medicinal Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Henderson–Hasselbalch Ionization and Distribution Coefficient ($\log D_{\text{pH}}$)

Most small-molecule ligands carry Brønsted acidic or basic functional groups whose protonation state shifts with aqueous pH. For a monoprotic weak acid $\text{HA} \rightleftharpoons \text{H}^+ + \text{A}^-$ or monoprotic weak base $\text{BH}^+ \rightleftharpoons \text{H}^+ + \text{B}$, the ionized fraction $f_i$ is governed by Henderson–Hasselbalch ratios:

$$f_{\text{acid,ionized}} = \frac{1}{1 + 10^{\text{p}K_a - \text{pH}}}, \qquad f_{\text{base,ionized}} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}.$$

Whereas the partition coefficient $\log P = \log_{10}([C]_{\text{octanol}}/[C]_{\text{water}})$ refers strictly to the **neutral** microspecies, the distribution coefficient $\log D_{\text{pH}}$ measures total partitioning across all charge states. Assuming negligible ion-pair partitioning into octanol ($P_{\text{ion}} \ll P_{\text{neutral}}$), monoprotic equilibria yield:

$$\log D_{\text{pH}}(\text{acid}) = \log P - \log_{10}\!\left(1 + 10^{\text{pH} - \text{p}K_a}\right), \qquad \log D_{\text{pH}}(\text{base}) = \log P - \log_{10}\!\left(1 + 10^{\text{p}K_a - \text{pH}}\right).$$

Each unit by which pH favors the ionized species lowers $\log D_{\text{pH}}$ by approximately $1.0$ unit below $\log P$. For zwitterions carrying both an acidic $\text{p}K_{a1}$ and basic $\text{p}K_{a2}$, the neutral/zwitterionic fraction peaks near the isoelectric point $\text{pI} = \frac{1}{2}(\text{p}K_{a1} + \text{p}K_{a2})$, producing a characteristic bell-shaped $\log D(\text{pH})$ curve.

## 2. Topological Polar Surface Area (TPSA) and Aqueous Solubility

**Topological Polar Surface Area (TPSA)** sums tabulated surface contributions of polar atoms (principally $\text{O}$, $\text{N}$, and their attached hydrogens; optionally $\text{S}$ and $\text{P}$) directly from 2D molecular connectivity without requiring 3D conformer generation. Adding a primary amine ($+26.0\text{ \AA}^2$) or secondary amide ($+29.1\text{ \AA}^2$) increases desolvation penalty and reduces passive membrane permeation, whereas replacing an aromatic $\text{CH}$ with pyridine $\text{N}$ ($+12.9\text{ \AA}^2$) or introducing $\text{C–F}$ bonds modulates polarity more gently.

Aqueous solubility combines solid-state crystal-lattice energy (reflected by melting point $T_m$ in $^\circ\text{C}$) with hydrophobic solvation cost via Yalkowsky's **General Solubility Equation (GSE)**:

$$\log_{10} S_w\ [\text{M}] \approx 0.5 - 0.01(T_m - 25) - \log P.$$

For ionizable scaffolds with intrinsic neutral solubility $S_0$, equilibrium total solubility $S_{\text{tot}}(\text{pH})$ rises exponentially in the ionized regime until constrained by counterion salt solubility ($K_{\text{sp}}$):

$$S_{\text{tot}}(\text{acid}) = S_0\left(1 + 10^{\text{pH} - \text{p}K_a}\right), \qquad S_{\text{tot}}(\text{base}) = S_0\left(1 + 10^{\text{p}K_a - \text{pH}}\right).$$

## 3. Worked Example: $\log D_{7.4}$ and Solubility Scaling

Consider a synthetic basic amine ligand with $\log P = 4.10$, conjugate acid $\text{p}K_a = 8.90$, melting point $T_m = 165^\circ\text{C}$, and intrinsic solubility $S_0 = 1.50\text{ mg/L}$:

1. **Ionized fraction and $\log D_{7.4}$ at $\text{pH} = 7.40$:**
   $$10^{\text{p}K_a - \text{pH}} = 10^{1.50} = 31.623, \qquad f_{\text{ionized}} = \frac{31.623}{32.623} = 96.93\%,$$
   $$\log D_{7.4} = 4.10 - \log_{10}(32.623) = 4.10 - 1.5135 = 2.586.$$
2. **GSE intrinsic prediction:** $\log_{10} S_w = 0.5 - 0.01(165 - 25) - 4.10 = 0.5 - 1.40 - 4.10 = -5.00$ ($10\ \mu\text{M}$).
3. **Buffered solubility at $\text{pH} = 6.40$:**
   $$S_{\text{tot}}(6.40) = 1.50\left(1 + 10^{8.90 - 6.40}\right) = 1.50 \times 317.23 = 475.8\text{ mg/L}.$$

## 4. Model Assumptions and Scope Boundaries

Simple $\log D_{\text{pH}}$ equations neglect neutral-pair or lipophilic ion-pair extraction into octanol, and Henderson–Hasselbalch solubility profiles truncate at the common-ion salt solubility product $K_{\text{sp}}$. All computations represent nonclinical physicochemical modeling without formulation manufacturing or human dosing claims.
