# TEER and Barrier Impedance: Series Resistance Modeling and Paracellular Integrity

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

## 1. Unit-Area TEER Normalization and Blank Subtraction

Transepithelial and transendothelial electrical resistance (TEER) quantifies ionic tight-junction integrity across cultured intestinal, blood–brain barrier, or renal epithelial monolayers grown on porous inserts or microfluidic membranes. Raw ohmic resistance $R_{\text{total}}$ ($\Omega$) includes contributions from bulk culture medium, electrode interface impedance, and the cell-free porous membrane ($R_{\text{blank}}$). Subtracting the cell-free insert baseline and multiplying by effective membrane culture area $A_{\text{mem}}$ ($\text{cm}^2$) yields the area-normalized net barrier metric:

$$\text{TEER}_{\text{net}} = \left(R_{\text{total}} - R_{\text{blank}}\right)\,A_{\text{mem}} \quad [\Omega\cdot\text{cm}^2].$$

Because ion current crosses larger membranes through more parallel conductive pathways, resistance scales inversely with $A_{\text{mem}}$; multiplying by $A_{\text{mem}}$ ensures $\text{TEER}_{\text{net}}$ is an intensive property of the cell barrier rather than an artifact of well diameter.

## 2. Parallel Paracellular Conductance and Pinhole Defect Sensitivity

An intact barrier conducts electrical current across two parallel pathways: the high-resistance transcellular pathway ($R_{\text{trans}}$) and the tight-junction paracellular cleft pathway ($R_{\text{para}}$). Conductances add in parallel:

$$\frac{1}{\text{TEER}_{\text{intact}}} = \frac{1}{\text{TEER}_{\text{trans}}} + \frac{1}{\text{TEER}_{\text{para}}}.$$

Crucially, small monolayer tears, incomplete confluence, or unsealed membrane edges act as low-resistance shunts in parallel with the intact barrier. If an area fraction $f_{\text{gap}}$ is uncovered and behaves with local resistance $R_{\text{gap}}$ ($\Omega\cdot\text{cm}^2$, representing medium-filled pores without cells), the effective measured unit-area TEER drops catastrophically:

$$\frac{1}{\text{TEER}_{\text{eff}}} = \frac{1 - f_{\text{gap}}}{\text{TEER}_{\text{intact}}} + \frac{f_{\text{gap}}}{R_{\text{gap}}}.$$

Even a $1\%$ uncovered edge defect ($f_{\text{gap}} = 0.010$, $R_{\text{gap}} = 2.0\ \Omega\cdot\text{cm}^2$) on an otherwise tight monolayer ($\text{TEER}_{\text{intact}} = 1000\ \Omega\cdot\text{cm}^2$) collapses $\text{TEER}_{\text{eff}}$ to $167\ \Omega\cdot\text{cm}^2$, masking true cellular tight-junction expression.

## 3. Simplified Randles Impedance Spectrum for Cell Barriers

Single-frequency chopstick measurements at $12.5\text{ Hz}$ can be distorted by electrode double-layer polarization, especially in narrow microfluidic channels where current lines are non-uniform. Electrochemical impedance spectroscopy (EIS) models the cell layer as a tight-junction resistor $R_{\text{TEER}}$ in parallel with cell-membrane capacitance $C_m$, placed in series with solution/membrane resistance $R_s$:

$$Z(\omega) = R_s + \frac{R_{\text{TEER}}}{1 + j\,\omega\,R_{\text{TEER}}\,C_m}, \qquad |Z(\omega)| = \sqrt{\left(R_s + \frac{R_{\text{TEER}}}{1 + (\omega R_{\text{TEER}} C_m)^2}\right)^2 + \left(\frac{\omega R_{\text{TEER}}^2 C_m}{1 + (\omega R_{\text{TEER}} C_m)^2}\right)^2}.$$

At low frequencies ($\omega \ll (R_{\text{TEER}} C_m)^{-1}$), $|Z| \approx R_s + R_{\text{TEER}}$; at high frequencies ($\omega \gg (R_s C_m)^{-1}$), membrane capacitance shorts out the barrier and $|Z| \to R_s$, allowing direct separation of $R_s$ and $R_{\text{TEER}}$ in a single frequency sweep.

## 4. Worked Example: Synthetic TEER Normalization and Pinhole Defect Collapse

Consider a synthetic gut-on-a-chip barrier grown on an $A_{\text{mem}} = 0.33\text{ cm}^2$ porous membrane where cell-free blank resistance is $R_{\text{blank}} = 120\ \Omega$ and total measured resistance is $R_{\text{total}} = 1320\ \Omega$:

1. **Net unit-area TEER:** $\text{TEER}_{\text{net}} = (1320 - 120) \times 0.33 = 1200 \times 0.33 = 396.0\ \Omega\cdot\text{cm}^2$.
2. **Pinhole shunt sensitivity:** Suppose a tight synthetic BBB model has $\text{TEER}_{\text{intact}} = 1500\ \Omega\cdot\text{cm}^2$ and open-pore local resistance $R_{\text{gap}} = 3.00\ \Omega\cdot\text{cm}^2$. If edge retraction exposes $f_{\text{gap}} = 0.0050$ ($0.50\%$ of area), $\frac{1}{\text{TEER}_{\text{eff}}} = \frac{0.995}{1500} + \frac{0.0050}{3.00} = 6.633 \times 10^{-4} + 1.667 \times 10^{-3} = 2.330 \times 10^{-3}\ \text{cm}^2/\Omega$, dropping $\text{TEER}_{\text{eff}}$ to $429.2\ \Omega\cdot\text{cm}^2$.
3. **Randles corner frequency:** For $R_{\text{TEER}} = 1200\ \Omega$ and $C_m = 0.50\ \mu\text{F}$, the barrier corner frequency is $f_c = \frac{1}{2\pi R_{\text{TEER}} C_m} = \frac{1}{2\pi (1200)(5.0 \times 10^{-7})} = 265.3\text{ Hz}$.

## 5. Model Assumptions and Scope Boundaries

The lumped Randles and parallel-conductance equations assume spatially uniform current density across $A_{\text{mem}}$, negligible Warburg diffusion impedance, and temperature-stabilized media conductivity. TEER benchmarks here represent synthetic barrier-assay QC metrics and do not establish clinical diagnostic cutoffs or regulatory permeability waivers.
