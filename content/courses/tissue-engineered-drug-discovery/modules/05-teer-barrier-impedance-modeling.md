# TEER and Barrier Impedance: Series Resistance Modeling and Paracellular Integrity

**Course:** Tissue-Engineered Systems for Drug Discovery (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, human dosing, regulatory approval, or commercialization claims.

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

## 4. First-Principles Derivation: Randles Barrier Impedance, Paracellular Conductance Geometry, and Microchannel Current-Density Distortion

### 4.1 Randles / RC Equivalent Circuit Decomposition and Nyquist Semicircle

Model the cellular barrier as an ohmic resistor $R_{\text{TEER}} = \text{TEER}_{\text{net}}/A_{\text{mem}}$ in parallel with apical-and-basolateral lipid-bilayer capacitance $C_m = c_{\text{sp}} A_{\text{mem}}/2$ (two bilayers in series, giving $c_{\text{eff}} \approx 0.5\text{–}1.5\ \mu\text{F/cm}^2$), connected in series with ohmic bath-plus-membrane resistance $R_s$. Summing admittances across the parallel cell branch gives $Y_{\text{cell}} = R_{\text{TEER}}^{-1} + j\omega C_m$, so total complex impedance with $\tau_m = R_{\text{TEER}} C_m$ rationalizes cleanly into real ($Z'$) and imaginary ($Z''$) components:

$$Z(\omega) = R_s + \frac{R_{\text{TEER}}}{1 + j\omega\tau_m} = \underbrace{\left(R_s + \frac{R_{\text{TEER}}}{1 + \omega^2\tau_m^2}\right)}_{Z'(\omega)} - j\,\underbrace{\left(\frac{\omega\tau_m R_{\text{TEER}}}{1 + \omega^2\tau_m^2}\right)}_{-Z''(\omega)}.$$

Eliminating the frequency parameter $\omega\tau_m$ reveals an exact semicircle in the Nyquist plane ($-Z''$ vs. $Z'$):

$$\left(Z' - R_s - \frac{R_{\text{TEER}}}{2}\right)^2 + \left(Z''\right)^2 = \left(\frac{R_{\text{TEER}}}{2}\right)^2.$$

The semicircle intercepts the real axis at $Z' = R_s$ ($\omega \to \infty$) and $Z' = R_s + R_{\text{TEER}}$ ($\omega \to 0$), so its diameter equals $R_{\text{TEER}}$ directly. Differentiating $-Z''(\omega)$ with respect to $\omega$ locates the imaginary-reactance apex at $\omega_c \tau_m = 1$:

$$f_c = \frac{1}{2\pi\,R_{\text{TEER}}\,C_m} = \frac{1}{2\pi\,\text{TEER}_{\text{net}}\,c_{\text{eff}}},$$

which is **independent of membrane area $A_{\text{mem}}$**! Moreover, maximizing the phase lag $-\phi(\omega) = \arctan(-Z''/Z')$ gives a higher peak-phase frequency $f_{\phi,\max} = f_c\sqrt{1 + R_{\text{TEER}}/R_s}$. Because real electrodes add a low-frequency double-layer constant-phase element $Z_{\text{CPE}} = Q_{\text{CPE}}^{-1}(j\omega)^{-\alpha}$ ($\alpha \approx 0.75\text{–}0.95$), single-frequency $12.5\text{ Hz}$ readings often sit on the rising electrode-polarization tail rather than the flat $R_s + R_{\text{TEER}}$ plateau.

### 4.2 Paracellular vs. Transcellular Parallel Conductance and Pinhole Sensitivity

From Ohm's law for a monolayer of uniform thickness, total specific conductance $G_{\text{intact}} = \text{TEER}_{\text{intact}}^{-1}$ sums transcellular ionic leakage across apical/basolateral ion channels ($G_{\text{trans}}$) and paracellular ionic flux through narrow tight-junction clefts ($G_{\text{para}}$). For a polygonal epithelial sheet with cell-boundary perimeter length per unit membrane area $L_p$ ($\text{cm}^{-1}$; for regular hexagonal cells of side $a$, $L_p = 2 / (\sqrt{3}\,a)$), effective tight-junction cleft width $w_j$, junctional depth $d_j$, and pore electrolyte conductivity $\kappa_j$, Ohm's law across the cleft area fraction $f_j = w_j L_p$ yields:

$$G_{\text{para}} = \frac{\kappa_j\,w_j\,L_p}{d_j} \implies \text{TEER}_{\text{intact}} = \left(G_{\text{trans}} + \frac{\kappa_j\,w_j\,L_p}{d_j}\right)^{-1}.$$

When an uncovered defect of area fraction $f_{\text{gap}}$ opens with local fluid-pore resistance $R_{\text{gap}} \ll \text{TEER}_{\text{intact}}$, define the contrast ratio $\Lambda = \text{TEER}_{\text{intact}} / R_{\text{gap}} \gg 1$. Rewriting the parallel shunt law gives:

$$\frac{\text{TEER}_{\text{eff}}}{\text{TEER}_{\text{intact}}} = \frac{1}{1 + f_{\text{gap}}(\Lambda - 1)} \approx \frac{1}{1 + f_{\text{gap}}\,\Lambda}.$$

Differentiating at $f_{\text{gap}} = 0$ reveals extreme initial fragility: $\left.\frac{d(\text{TEER}_{\text{eff}}/\text{TEER}_{\text{intact}})}{d f_{\text{gap}}}\right|_{0} = -(\Lambda - 1)$. Consequently, the critical defect area fraction $f_{1/2}$ that cuts measured TEER in half is simply:

$$f_{1/2} = \frac{1}{\Lambda - 1} \approx \frac{R_{\text{gap}}}{\text{TEER}_{\text{intact}}}.$$

A tighter blood–brain barrier ($\text{TEER}_{\text{intact}} = 3000\ \Omega\cdot\text{cm}^2$, $R_{\text{gap}} = 3.0\ \Omega\cdot\text{cm}^2$) has $f_{1/2} = 0.0010$ ($0.10\%$ edge gap!), making high-resistance barriers $10\times$ more fragile to microscopic edge delamination than $300\ \Omega\cdot\text{cm}^2$ intestinal epithelia.

### 4.3 Electrode-Geometry Non-Uniform Current-Density Distortion (Microchannel Cable Equation)

In wide Transwell plates with parallel planar electrodes, electric field lines cross the membrane uniformly. In long, shallow microfluidic organ chips (length $L$, width $w$, top/bottom channel heights $h_1, h_2$, media conductivity $\kappa_e$) with electrodes positioned at the inlet/outlet ports, axial ionic resistance along the narrow liquid channels competes with transmembrane resistance $R_m = \text{TEER}_{\text{net}}$, causing current to crowd near the electrode ends!

Write axial current conservation in the top ($I_1(x)$) and bottom ($I_2(x)$) channels separated by transmembrane potential difference $\Delta V(x) = V_1(x) - V_2(x)$:

$$\frac{dV_1}{dx} = -\frac{I_1}{\kappa_e w h_1}, \qquad \frac{dV_2}{dx} = -\frac{I_2}{\kappa_e w h_2}, \qquad \frac{dI_1}{dx} = -\frac{dI_2}{dx} = -\frac{w\,\Delta V}{R_m}.$$

Subtracting the voltage gradients and differentiating once yields the **microfluidic barrier cable equation**:

$$\frac{d^2(\Delta V)}{dx^2} = \frac{\Delta V}{\lambda_c^2}, \qquad \lambda_c = \sqrt{\frac{\kappa_e\,h_{\text{eff}}\,R_m}{2}}, \qquad \frac{2}{h_{\text{eff}}} = \frac{1}{h_1} + \frac{1}{h_2}.$$

For symmetric channels ($h_1 = h_2 = h$), $h_{\text{eff}} = h$ and $\lambda_c = \sqrt{\kappa_e h R_m / 2}$. Solving across a chip of length $L$ with electrodes situated at opposite ports yields a geometry-distorted apparent area-normalized resistance:

$$\frac{\text{TEER}_{\text{app}}}{\text{TEER}_{\text{true}}} = \frac{L / (2\lambda_c)}{\tanh\!\left(L / (2\lambda_c)\right)} \quad \text{(symmetric opposing ports)}.$$

When $L \ll 2\lambda_c$, $\tanh(u) \approx u$ and $\text{TEER}_{\text{app}} \approx \text{TEER}_{\text{true}}$ (uniform current density). When $L \gg 2\lambda_c$ (low $R_m$ or ultra-shallow channels), current shortcuts across only a length $\sim 2\lambda_c$ near the ends, inflating apparent unit-area TEER by factor $L / (2\lambda_c)$—an artificial $2\times\text{–}5\times$ overestimation unless full-length integrated electrodes or cable-model deconvolution are used!

## 5. Worked Example: Synthetic TEER Normalization, Pinhole Collapse, and Cable Length Audit

Consider a synthetic gut-on-a-chip barrier grown on an $A_{\text{mem}} = 0.33\text{ cm}^2$ porous membrane where cell-free blank resistance is $R_{\text{blank}} = 120\ \Omega$ and total measured resistance is $R_{\text{total}} = 1320\ \Omega$:

1. **Net unit-area TEER:** $\text{TEER}_{\text{net}} = (1320 - 120) \times 0.33 = 1200 \times 0.33 = 396.0\ \Omega\cdot\text{cm}^2$.
2. **Pinhole shunt sensitivity:** Suppose a tight synthetic BBB model has $\text{TEER}_{\text{intact}} = 1500\ \Omega\cdot\text{cm}^2$ and open-pore local resistance $R_{\text{gap}} = 3.00\ \Omega\cdot\text{cm}^2$. Its half-collapse defect fraction is $f_{1/2} = 3.00 / (1500 - 3.00) = 0.00200$ ($0.20\%$). If edge retraction exposes $f_{\text{gap}} = 0.0050$ ($0.50\%$ of area), $\frac{1}{\text{TEER}_{\text{eff}}} = \frac{0.995}{1500} + \frac{0.0050}{3.00} = 6.633 \times 10^{-4} + 1.667 \times 10^{-3} = 2.330 \times 10^{-3}\ \text{cm}^2/\Omega$, dropping $\text{TEER}_{\text{eff}}$ to $429.2\ \Omega\cdot\text{cm}^2$.
3. **Randles corner frequency:** For $R_{\text{TEER}} = 1200\ \Omega$ and $C_m = 0.50\ \mu\text{F}$, the barrier corner frequency is $f_c = \frac{1}{2\pi R_{\text{TEER}} C_m} = \frac{1}{2\pi (1200)(5.0 \times 10^{-7})} = 265.3\text{ Hz}$.
4. **Microchannel cable distortion check:** In a $L = 1.00\text{ cm}$ microfluidic channel with $h_1 = h_2 = 0.0200\text{ cm}$ ($200\ \mu\text{m}$), media conductivity $\kappa_e = 0.0150\text{ S/cm}$, and true $R_m = 100\ \Omega\cdot\text{cm}^2$, the electrical length constant is $\lambda_c = \sqrt{0.0150 \times 0.0200 \times 100 / 2} = 0.1225\text{ cm}$. With $L/(2\lambda_c) = 4.082$, opposing-port measurement inflates apparent TEER by $4.082/\tanh(4.082) = 4.085\times$!

## 6. Quantitative Scaling & Regime Comparison Table

| Electrical Measurement Regime | Controlling Parameter / Criterion | Scaling Law | Physical Interpretation & Artifact Risk |
| --- | --- | --- | --- |
| Uniform planar Transwell | $L \ll 2\lambda_c$, parallel plate electrodes | $\text{TEER}_{\text{net}} = (R_{\text{tot}} - R_{\text{blank}})A_{\text{mem}}$ | Uniform current density; intensive barrier resistance isolated cleanly |
| Low-frequency Randles plateau | $f \ll f_c = (2\pi R_{\text{TEER}} C_m)^{-1}$, above CPE tail | $|Z| \approx R_s + R_{\text{TEER}}$ | Capacitive membrane blocks current; probes tight-junction paracellular resistance |
| Mid-frequency capacitive crossover | $f \approx f_c$ | $-Z''_{\max} = R_{\text{TEER}}/2$, $Z' = R_s + R_{\text{TEER}}/2$ | Separates $R_{\text{TEER}}$ and membrane capacitance $C_m$ (microvilli folding) |
| High-frequency ohmic floor | $f \gg f_c (1 + R_{\text{TEER}}/R_s)$ | $|Z| \to R_s$ | Lipid bilayer shorted; captures bath plus porous membrane baseline directly |
| Edge-pinhole shunted monolayer | $f_{\text{gap}} \gtrsim R_{\text{gap}}/\text{TEER}_{\text{intact}}$ | $\text{TEER}_{\text{eff}} \approx R_{\text{gap}}/f_{\text{gap}}$ | Defect conductance masks intact junctions; tight barriers collapse fastest |
| Cable-limited narrow microchannel | $L / (2\lambda_c) \gtrsim 1$ | $\text{TEER}_{\text{app}}/\text{TEER}_{\text{true}} = \frac{L/(2\lambda_c)}{\tanh(L/(2\lambda_c))}$ | Non-uniform current crowding artificially inflates apparent microfluidic TEER |

## 7. Model Breakdown & Experimental Confounders

Lumped Randles and 1D cable models break down under five experimental confounders in barrier chips:

1. **Temperature drift of electrolyte conductivity:** Media ionic conductivity $\kappa_e$ rises by roughly $2\%\text{ per }^\circ\text{C}$; removing a plate from a $37\ ^\circ\text{C}$ incubator to a $22\ ^\circ\text{C}$ bench increases both $R_s$ and $R_{\text{TEER}}$ by $\sim 30\%$, producing spurious TEER gains unless measurements are thermostatted.
2. **Electrode double-layer polarization and Ag/AgCl drift:** Two-electrode measurements at $12.5\text{ Hz}$ fold electrode–electrolyte interface impedance ($Z_{\text{CPE}}$) into $R_{\text{total}}$, especially on miniaturized microelectrodes with tiny surface area; four-electrode Kelvin sensing and multi-frequency EIS sweeps are needed to reject electrode impedance.
3. **Chopstick positioning asymmetry:** Handheld STX2 chopstick electrodes inject non-uniform current density across large inserts ($> 1.1\text{ cm}^2$), making readings sensitive to tilt angle, depth, and edge proximity.
4. **Confounding of membrane capacitance with junction tightening:** Epithelial differentiation increases apical microvilli area and raises $C_m$ from $1$ to $3\text{–}5\ \mu\text{F/cm}^2$, shifting $f_c$ downward so a fixed probing frequency may cross from resistive into capacitive attenuation even when $R_{\text{TEER}}$ is unchanged.
5. **Non-operational scope boundaries:** All TEER, EIS, and cable-distortion metrics in this module are synthetic barrier-assay QC models and do not establish clinical diagnostic cutoffs, human dosing rules, or FDA/EMA regulatory permeability waivers.
