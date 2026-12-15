# Cladding Corrosion, Oxidation Kinetics, and Hydrogen Pickup Embrittlement

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Zirconium Oxidation Kinetics: Pre-Transition Cubic vs. High-Temperature Parabolic Growth

Zirconium-alloy fuel cladding reacts with water or steam via $\text{Zr} + 2\text{H}_2\text{O} \to \text{ZrO}_2 + 2\text{H}_2 + \Delta H_{\text{rxn}}$, forming a dense monoclinic/tetragonal zirconia scale. Because monoclinic $\text{ZrO}_2$ occupies $56\%$ more volume than the consumed zirconium metal (**Pilling–Bedworth ratio** $R_{\text{PB}} = 1.56$), the growing oxide develops compressive hoop stress that keeps the initial scale protective. Under normal coolant temperatures, oxide thickness $\delta_{\text{ox}}$ grows slowly with **pre-transition cubic kinetics** ($\delta_{\text{ox}}^3 = k_c t$) until reaching a transition thickness $\delta_{\text{tr}} \approx 2\text{–}3\,\mu\text{m}$, where internal stresses crack the outer barrier and repeat cyclic **post-transition linear growth**.

At elevated steam temperatures, oxygen-ion diffusion through the oxide scale becomes diffusion-controlled and follows **parabolic Arrhenius kinetics** (representative of Baker–Just or Cathcart–Pawel formulations):

$$\delta_{\text{ox}}^2 = K_{\delta,0}\,\exp\!\left(-\frac{Q_{\text{ox}}}{R T}\right)\,t, \qquad \delta_{\text{metal,cons}} = \frac{\delta_{\text{ox}}}{R_{\text{PB}}}.$$

In single-sided oxidation of cladding wall thickness $t_{\text{clad}}$, the **Equivalent Cladding Reacted (ECR)** fraction measures the remaining load-bearing metal fraction lost to oxide:

$$\text{ECR}(\%) = \frac{\delta_{\text{metal,cons}}}{t_{\text{clad}}} \times 100\% = \frac{\delta_{\text{ox}}}{R_{\text{PB}}\,t_{\text{clad}}} \times 100\%.$$

## 2. Hydrogen Pickup, Terminal Solid Solubility, and Hydride Reorientation

A fraction $f_H$ of corrosion-generated hydrogen enters the zirconium metal rather than escaping into coolant. Hydrogen remains dissolved in solid solution up to the **Terminal Solid Solubility (TSS)** limit:

$$C_{\text{TSS}}(T) = C_0\,\exp\!\left(-\frac{Q_H}{R T}\right) \quad [\text{wppm}].$$

Whenever total hydrogen content $C_H$ exceeds $C_{\text{TSS}}(T)$, excess hydrogen ($C_H - C_{\text{TSS}}$) precipitates as brittle $\delta$-hydride platelets ($\text{ZrH}_{1.66}$). During normal fabrication, elongated grains favor **circumferential hydrides** aligned parallel to hoop stresses, preserving reasonable hoop ductility. However, if cladding cools slowly under high hoop tensile stress (from internal fission-gas pressure), dissolving hydrides reprecipitate as **radial hydrides** perpendicular to hoop tension, providing low-energy cleavage paths that severely embrittle the wall.

## 3. Worked Example: Synthetic Parabolic Oxide, ECR, and Hydride Excess

Suppose a synthetic zirconium cladding wall of thickness $t_{\text{clad}} = 570\,\mu\text{m}$ undergoes isothermal high-temperature steam exposure at $T = 1273.0\text{ K}$ for $t = 600.0\text{ s}$ with $K_{\delta,0} = 1.60 \times 10^7\,\mu\text{m}^2/\text{s}$ and $Q_{\text{ox}} = 1.45 \times 10^5\text{ J/mol}$ ($R = 8.31446\text{ J/(mol}\cdot\text{K)}$):

1. **Parabolic oxide thickness and single-sided ECR ($R_{\text{PB}} = 1.56$):**
   $$\delta_{\text{ox}}^2 = (1.60 \times 10^7)\,\exp\!\left(-\frac{1.45 \times 10^5}{8.31446 \times 1273.0}\right)(600.0) = (1.60 \times 10^7)(1.1235 \times 10^{-6})(600.0) = 1.0786 \times 10^4\,\mu\text{m}^2,$$
   $$\delta_{\text{ox}} = 103.85\,\mu\text{m}, \qquad \delta_{\text{metal,cons}} = \frac{103.85}{1.56} = 66.57\,\mu\text{m}, \qquad \text{ECR} = \frac{66.57}{570} \times 100\% = 11.68\%.$$
2. **Hydride precipitation at $T = 573.0\text{ K}$:** With $C_0 = 1.20 \times 10^5\text{ wppm}$, $Q_H = 3.50 \times 10^4\text{ J/mol}$, and total $C_H = 260.0\text{ wppm}$:
   $$C_{\text{TSS}}(573.0\text{ K}) = (1.20 \times 10^5)\,\exp\!\left(-\frac{3.50 \times 10^4}{8.31446 \times 573.0}\right) = 77.26\text{ wppm},$$
   leaving $260.0 - 77.26 = 182.74\text{ wppm}$ precipitated as zirconium hydrides.

## 4. Assumptions and Boundaries

Single-sided parabolic scaling omits oxygen diffusion into the underlying $\alpha$-Zr layer, exothermic self-heating coupling, and clad ballooning rupture. All parameters are synthetic teaching numbers unrelated to NRC ECCS acceptance criteria or fuel qualification.
