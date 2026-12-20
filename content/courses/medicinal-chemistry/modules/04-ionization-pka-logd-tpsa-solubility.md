# Acid–Base Ionization ($\text{p}K_a$), $\log D_{7.4}$, $\text{TPSA}$, and pH-Dependent Aqueous Solubility

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Henderson–Hasselbalch Ionization, Lipophilicity, and Polar Surface Area

Most small-molecule scaffolds carry Brønsted acidic or basic groups whose ionization shifts across biological pH gradients (gastric $1.5\text{–}3.0$, intestinal $5.5\text{–}7.2$, plasma $7.40$, lysosomal $4.8$). For a monoprotic weak acid ($\text{HA} \rightleftharpoons \text{H}^+ + \text{A}^-$) or weak base ($\text{BH}^+ \rightleftharpoons \text{H}^+ + \text{B}$), the ionized fraction obeys Henderson–Hasselbalch ratios:

$$f_{\text{acid,ionized}} = \frac{1}{1 + 10^{\text{p}K_a - \text{pH}}}, \qquad f_{\text{base,ionized}} = \frac{1}{1 + 10^{\text{pH} - \text{p}K_a}}.$$

While partition coefficient $\log P = \log_{10}([C]_{\text{octanol}}/[C]_{\text{water}})$ refers strictly to the **neutral** microspecies, distribution coefficient $\log D_{\text{pH}}$ captures total partitioning across all charge states. **Topological Polar Surface Area (TPSA)** sums tabulated 2D surface contributions of polar atoms ($\text{O}$, $\text{N}$, attached $\text{H}$; optionally $\text{S}$, $\text{P}$): primary amines ($+26.0\text{ \AA}^2$) and secondary amides ($+29.1\text{ \AA}^2$) elevate desolvation cost strongly, whereas pyridine $\text{N}$ ($+12.9\text{ \AA}^2$) adjusts polarity gently. Together with crystal melting point $T_m$, $\log P$ and $\text{p}K_a$ dictate aqueous solubility.

## 2. First-Principles Derivations

### 2.1 Monoprotic and Diprotic $\log D(\text{pH})$ Derivation

For a monoprotic weak acid with neutral partition constant $P = [\text{HA}]_{\text{oct}}/[\text{HA}]_{\text{aq}}$ and ion partition $P_{\text{ion}} = [\text{A}^-]_{\text{oct}}/[\text{A}^-]_{\text{aq}}$, substituting $[\text{A}^-]_{\text{aq}}/[\text{HA}]_{\text{aq}} = 10^{\text{pH} - \text{p}K_a}$ gives:

$$D(\text{pH}) = \frac{[\text{HA}]_{\text{oct}} + [\text{A}^-]_{\text{oct}}}{[\text{HA}]_{\text{aq}} + [\text{A}^-]_{\text{aq}}} = \frac{P + P_{\text{ion}}\,10^{\text{pH} - \text{p}K_a}}{1 + 10^{\text{pH} - \text{p}K_a}}.$$

Under negligible ion-pair partitioning ($P_{\text{ion}} \ll P$), taking base-10 logarithms yields the monoprotic acid and (analogously for $[\text{BH}^+]/[\text{B}] = 10^{\text{p}K_a - \text{pH}}$) monoprotic base laws:

$$\log D_{\text{pH}}(\text{acid}) = \log P - \log_{10}\!\left(1 + 10^{\text{pH} - \text{p}K_a}\right), \qquad \log D_{\text{pH}}(\text{base}) = \log P - \log_{10}\!\left(1 + 10^{\text{p}K_a - \text{pH}}\right).$$

**Diprotic acids and ampholytes/zwitterions:** For a diprotic acid $\text{H}_2\text{A} \xrightleftharpoons{K_{a1}} \text{HA}^- \xrightleftharpoons{K_{a2}} \text{A}^{2-}$ ($\text{p}K_{a1} < \text{p}K_{a2}$), stepwise mass-action equilibria yield $[\text{HA}^-]/[\text{H}_2\text{A}] = 10^{\text{pH} - \text{p}K_{a1}}$ and $[\text{A}^{2-}]/[\text{H}_2\text{A}] = ([\text{A}^{2-}]/[\text{HA}^-])([\text{HA}^-]/[\text{H}_2\text{A}]) = 10^{2\text{pH} - \text{p}K_{a1} - \text{p}K_{a2}}$. Summing all three aqueous microspecies relative to neutral $\text{H}_2\text{A}$ produces:

$$\log D_{\text{pH}}(\text{diprotic acid}) = \log P - \log_{10}\!\left(1 + 10^{\text{pH} - \text{p}K_{a1}} + 10^{2\text{pH} - \text{p}K_{a1} - \text{p}K_{a2}}\right),$$

whose slope steepens from $0$ ($\text{pH} < \text{p}K_{a1}$) to $-1$ ($\text{p}K_{a1} < \text{pH} < \text{p}K_{a2}$) and finally to $-2$ once the dianion dominates ($\text{pH} > \text{p}K_{a2}$).

For an **ampholyte** undergoing $\text{XH}_2^+ \xrightleftharpoons{\text{p}K_{a1}} \text{XH} \xrightleftharpoons{\text{p}K_{a2}} \text{X}^-$ ($\text{p}K_{a1} < \text{p}K_{a2}$), the isoelectric pool $[\text{XH}]_{\text{iso}} = [\text{XH}^0] + [\text{XH}^\pm]$ spans neutral and zwitterionic tautomers ($K_Z = [\text{XH}^\pm]/[\text{XH}^0]$) with effective partition constant $P_{\text{iso}} = (P_0 + K_Z P_\pm)/(1 + K_Z)$. Writing $[\text{XH}_2^+]/[\text{XH}]_{\text{iso}} = 10^{\text{p}K_{a1} - \text{pH}}$ and $[\text{X}^-]/[\text{XH}]_{\text{iso}} = 10^{\text{pH} - \text{p}K_{a2}}$ yields the bell-shaped **ampholyte distribution law**:

$$\log D_{\text{pH}}(\text{ampholyte}) = \log P_{\text{iso}} - \log_{10}\!\left(1 + 10^{\text{p}K_{a1} - \text{pH}} + 10^{\text{pH} - \text{p}K_{a2}}\right).$$

Setting $\frac{d}{d\text{pH}}\left(1 + 10^{\text{p}K_{a1} - \text{pH}} + 10^{\text{pH} - \text{p}K_{a2}}\right) = \ln(10)\,\left(10^{\text{pH} - \text{p}K_{a2}} - 10^{\text{p}K_{a1} - \text{pH}}\right) = 0$ locates the unique peak at the **isoelectric point**:

$$\text{pH}_{\max} = \text{pI} = \frac{\text{p}K_{a1} + \text{p}K_{a2}}{2}, \qquad \log D(\text{pI}) = \log P_{\text{iso}} - \log_{10}\!\left(1 + 2 \times 10^{-(\text{p}K_{a2} - \text{p}K_{a1})/2}\right).$$

### 2.2 Thermodynamic Derivation of the Yalkowsky General Solubility Equation (GSE)

Dissolving a crystalline solid into water at $T = 298.15\text{ K}$ decomposes via a Hess cycle into (1) melting the crystal to a hypothetical supercooled liquid ($x_{\text{ideal}}$) and (2) mixing that liquid into water against non-ideal hydrophobic activity $\gamma_w$: $\log_{10} x_w = \log_{10} x_{\text{ideal}} - \log_{10} \gamma_w$.

Neglecting solid–liquid $\Delta C_{p,\text{fus}}$, the fusion free energy is $\Delta G_{\text{fus}}(T) = \Delta S_{\text{fus}}(T_m - T)$, giving:

$$\log_{10} x_{\text{ideal}} = -\frac{\Delta S_{\text{fus}}(T_m - T)}{2.302585\,R T}.$$

By **Walden's rule** for rigid organic crystals, $\Delta S_{\text{fus}} \approx 56.5\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$. At $T = 298.15\text{ K}$ ($2.302585\,R T = 5708\text{ J/mol}$), the fusion slope equals $56.5 / 5708 = 0.00990 \approx 0.01\,^\circ\text{C}^{-1}$, yielding $\log_{10} x_{\text{ideal}} \approx -0.01(T_m - 25)$. Converting mole fraction to molarity ($S_w\ [\text{M}] \approx 55.5\,x_w$, $\log_{10} 55.5 = 1.74$) and relating $\log_{10} \gamma_w \approx \log P + 1.24$ leaves the intercept $+0.50$, deriving Yalkowsky's **General Solubility Equation (GSE)**:

$$\log_{10} S_w\ [\text{M}] \approx 0.5 - 0.01(T_m - 25) - \log P \qquad (T_m \ge 25^\circ\text{C}).$$

Raising $T_m$ by $100^\circ\text{C}$ ("brick dust" lattice penalty) cuts aqueous solubility tenfold—identically to raising $\log P$ by $+1.0$ ("grease ball" hydration penalty).

### 2.3 TPSA Desolvation Penalty and Salt-Solubility ($K_{\text{sp}}$) Ceiling

Entering the low-dielectric lipid core ($\varepsilon_{\text{mem}} \approx 2$ vs. $\varepsilon_{\text{water}} \approx 78$) requires stripping ordered hydration shells from polar atoms, incurring an energetic barrier $\Delta G^\ddagger_{\text{desolv}} \approx \gamma_{\text{pol}}\,\text{TPSA}$ ($\gamma_{\text{pol}} \approx 0.12\text{–}0.20\text{ kJ}\cdot\text{mol}^{-1}\cdot\text{\AA}^{-2}$). Passive flux scales as $P_{\text{pass}} \propto \exp(-\Delta G^\ddagger_{\text{desolv}} / R T)$, so adding $30\text{ \AA}^2$ of unmasked polar surface cuts permeability roughly $5\text{–}10$-fold.

For an ionizable weak base with intrinsic solubility $S_0 = [\text{B}]_{\text{sat}}$, total solubility rises as $S_{\text{tot}}(\text{pH}) = S_0(1 + 10^{\text{p}K_a - \text{pH}})$ until counterion $[\text{X}^-]$ triggers salt precipitation ($[\text{BH}^+][\text{X}^-] = K_{\text{sp}}$, capping $[\text{BH}^+]_{\max} = K_{\text{sp}}/[\text{X}^-]$). Equating both regimes locates the exact **pH of maximum solubility**:

$$\text{pH}_{\max} = \text{p}K_a - \log_{10}\!\left(\frac{[\text{BH}^+]_{\max}}{S_0}\right).$$

Below $\text{pH}_{\max}$, equilibrium solid is the conjugate salt and solubility flattens at the $K_{\text{sp}}$ ceiling (suppressed further by common-ion excess $[\text{X}^-]$).

## 3. Quantitative Scaling & Regime Comparison

| Physicochemical Regime | Governing Condition | Closed-Form Scaling Law | Practical Medicinal Chemistry Consequence |
| --- | --- | --- | --- |
| Neutral monoprotic window | Acid: $\text{pH} \ll \text{p}K_a$; Base: $\text{pH} \gg \text{p}K_a$ | $\log D \approx \log P$, $S_{\text{tot}} \approx S_0$ | Maximum passive permeation; minimal pH-boosted solubility |
| Ionized monoprotic window | $|\text{pH} - \text{p}K_a| \ge 1.5$ (ionized side) | $\log D \approx \log P - |\text{pH} - \text{p}K_a|$ | Each pH unit cuts $\log D$ by $1$ and boosts $S_{\text{tot}}$ $10$-fold until $K_{\text{sp}}$ |
| Ampholyte / zwitterion peak | $\text{pH} \approx \text{pI} = (\text{p}K_{a1} + \text{p}K_{a2})/2$ | $\log D(\text{pI}) = \log P_{\text{iso}} - \log_{10}(1 + 2 \times 10^{-\Delta \text{p}K_a / 2})$ | Bell-shaped $\log D(\text{pH})$; minimum $S_{\text{tot}}$ near $\text{pI}$ |
| Brick-dust insolubility | $T_m > 220^\circ\text{C}$, moderate $\log P$ | $\Delta \log S_w = -0.01\,\Delta T_m$ | Disrupt crystal planarity ($F_{\text{sp3}} \uparrow$, ortho twist) |
| Grease-ball insolubility | $\log P > 4.5$, $T_m < 140^\circ\text{C}$ | $\Delta \log S_w = -\Delta \log P$ | Cut $\log P$ via heteroaromatic $\text{N}$ or polar bioisosteres |
| Salt-limited $K_{\text{sp}}$ plateau | Base: $\text{pH} < \text{pH}_{\max}$ | $S_{\text{tot}} \approx K_{\text{sp}} / [\text{X}^-]$ | Common-ion $\text{Cl}^-$ caps HCl-salt solubility |
| High-TPSA desolvation wall | $\text{TPSA} > 140\text{ \AA}^2$ (oral) or $> 90\text{ \AA}^2$ (CNS) | $P_{\text{pass}} \propto \exp(-\gamma_{\text{pol}}\,\text{TPSA}/R T)$ | Passive flux collapses unless shielded by IMHB |

## 4. Worked Example: $\log D_{7.4}$, Ampholyte Profiling, and Solubility Scaling

Consider a synthetic basic amine with $\log P = 4.10$, $\text{p}K_a = 8.90$, $T_m = 165^\circ\text{C}$, and $S_0 = 1.50\text{ mg/L}$:

1. **Ionized fraction and $\log D_{7.4}$ at $\text{pH} = 7.40$:**
   $$10^{\text{p}K_a - \text{pH}} = 10^{1.50} = 31.623, \qquad f_{\text{ionized}} = \frac{31.623}{32.623} = 96.93\%, \qquad \log D_{7.4} = 4.10 - \log_{10}(32.623) = 2.586.$$
2. **GSE intrinsic solubility:** $\log_{10} S_w = 0.5 - 0.01(165 - 25) - 4.10 = -5.00$ ($10.0\ \mu\text{M}$).
3. **Buffered solubility at $\text{pH} = 6.40$ and salt-ceiling $\text{pH}_{\max}$:** Below the conjugate-salt precipitation ceiling, $S_{\text{tot}}(6.40) = 1.50(1 + 10^{2.50}) = 475.8\text{ mg/L}$. If chloride counterion limits the protonated salt concentration to $[\text{BH}^+]_{\max} = 1500\text{ mg/L}$ ($1000\times S_0$), the solubility curve hits its $K_{\text{sp}}$ plateau at $\text{pH}_{\max} = 8.90 - \log_{10}(1000) = 5.90$; acidifying further below $\text{pH } 5.90$ yields no additional solubility gain and instead risks common-ion precipitation in high-chloride media.
4. **Ampholyte check ($\log P_{\text{iso}} = 2.80$, $\text{p}K_{a1} = 6.20$, $\text{p}K_{a2} = 7.80$, $\text{pH} = 7.40$):**
   The isoelectric peak sits at $\text{pI} = (6.20 + 7.80)/2 = 7.00$, where $\log D(\text{pI}) = 2.80 - \log_{10}(1 + 2 \times 10^{-0.80}) = 2.680$. At physiological $\text{pH} = 7.40$, both cationic ($10^{-1.20} = 0.0631$) and anionic ($10^{-0.40} = 0.3981$) wings remain populated:
   $$\log D_{7.4} = 2.80 - \log_{10}\!\left(1 + 10^{6.20 - 7.40} + 10^{7.40 - 7.80}\right) = 2.80 - \log_{10}(1.4612) = 2.635.$$

## 5. Model Breakdown & Experimental Confounders

- **Ion-pair octanol extraction:** At high ionic strength and $|\text{pH} - \text{p}K_a| > 3$, lipophilic ions co-partition with counterions ($\text{BH}^+\text{Cl}^-$), flattening $\log D(\text{pH})$ at $\log P_{\text{ion}}$.
- **Walden's rule breakdown for flexible chains:** Molecules with $N_{\text{rot}} > 6$ exhibit higher $\Delta S_{\text{fus}} \approx 56.5 + 10.5(N_{\text{rot}} - 5)\text{ J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$, steepening the $T_m$ penalty beyond $0.01\,^\circ\text{C}^{-1}$.
- **Kinetic vs. thermodynamic solubility:** DMSO-dilution assays measure amorphous kinetic solubility, often $5\text{–}100\times$ higher than stable crystalline equilibrium solubility; polymorph conversion can lower $S_0$ abruptly.
- **2D TPSA blindness to intramolecular H-bonds:** Five- or six-membered IMHBs mask polar atoms in apolar media, boosting permeability above 2D TPSA predictions.

All computations represent nonclinical physicochemical modeling without formulation manufacturing, preparative synthesis, regulatory filings, or human dosing claims.
