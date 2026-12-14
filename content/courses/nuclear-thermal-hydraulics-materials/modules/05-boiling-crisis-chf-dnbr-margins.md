# Boiling Crisis: Departure from Nucleate Boiling (DNB), Dryout, and DNBR Thermal Margins

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Physical Mechanisms of the Boiling Crisis: DNB vs. Dryout

Exceeding the **critical heat flux (CHF)** triggers an abrupt degradation in wall heat transfer coefficient as liquid loses continuous contact with the heated cladding, causing wall temperature to spike toward film-boiling or post-dryout regimes. Two fundamentally distinct physical mechanisms govern CHF across reactor flow regimes:

1. **Departure from Nucleate Boiling (DNB):** Occurs at high heat flux in subcooled or low-quality bubbly flow (typical of high-pressure pressurized water channels). Dense bubble crowding near the wall forms a vapor blanket that blocks liquid replenishment, producing rapid local cladding temperature excursions.
2. **Annular Film Dryout:** Occurs at moderate heat flux and high vapor quality ($x \gtrsim 0.30\text{–}0.60$). As liquid evaporates and entrains into the high-speed vapor core, the thin wall-wetting liquid film smoothly thins to zero, leading to a more gradual wall temperature rise downstream.

## 2. Linear-Quality CHF Scaling, MDNBR, and Axial Hot-Spot Shift

In subcooled and low-quality regimes, local CHF declines nearly linearly as equilibrium quality $x_e(z)$ rises and increases modestly with mass flux $G$. A representative synthetic parametric form capturing W-3/Bowring-style sensitivity is:

$$q''_{\text{CHF}}(z) = q''_{\text{CHF},0}\,\left(1 - c_x\,x_e(z)\right)\left(\frac{G}{G_{\text{ref}}}\right)^{0.35},$$

where local equilibrium quality integrates axial linear heat input $x_e(z) = x_{\text{in}} + \frac{1}{\dot{m} h_{fg}}\int_{-H/2}^{z} q'(z')\,dz'$. The local **Departure from Nucleate Boiling Ratio** compares predicted crisis flux against actual local heat flux, incorporating engineering hot-channel uncertainty multipliers ($F_Q^E$ on local flux and $F_{\Delta H}$ on enthalpy rise):

$$\text{DNBR}(z) = \frac{q''_{\text{CHF}}(z)}{q''(z)}, \qquad \text{MDNBR} = \min_{z \in [-H/2, H/2]} \text{DNBR}(z).$$

Notice why $\text{MDNBR}$ in a symmetric cosine-heated channel does **not** occur at core midplane $z = 0$: just above midplane ($z > 0$), $q''(z)$ decreases gently near its flat cosine peak while $x_e(z)$ continues rising monotonically, pulling $q''_{\text{CHF}}(z)$ down faster than $q''(z)$ and shifting the minimum margin downstream into the upper half of the channel.

## 3. Worked Example: Synthetic Quality-Dependent DNBR Evaluation

Consider a synthetic heated channel with $G = 2800\text{ kg/(m}^2\cdot\text{s)}$, $G_{\text{ref}} = 2800\text{ kg/(m}^2\cdot\text{s)}$, $q''_{\text{CHF},0} = 2.60\text{ MW/m}^2$, $c_x = 1.80$, $\dot{m} = 0.320\text{ kg/s}$, $h_{fg} = 1.150\text{ MJ/kg}$, and inlet equilibrium quality $x_{\text{in}} = -0.140$. At an upper-core elevation $z_1$ where integrated pin power from inlet reaches $84.0\text{ kW}$ and local heat flux is $q''(z_1) = 1.32\text{ MW/m}^2$:

1. **Local equilibrium quality:**
   $$x_e(z_1) = -0.140 + \frac{0.0840\text{ MW}}{0.320\text{ kg/s} \times 1.150\text{ MJ/kg}} = -0.140 + 0.22826 = +0.08826.$$
2. **Predicted local CHF and DNBR:**
   $$q''_{\text{CHF}}(z_1) = 2.60\,(1 - 1.80 \times 0.08826)\,(1.0)^{0.35} = 2.60\,(0.84113) = 2.1869\text{ MW/m}^2,$$
   $$\text{DNBR}(z_1) = \frac{2.1869}{1.32} = 1.6568.$$
If a screening bound requires $\text{MDNBR} \ge 1.40$, the maximum allowable local heat flux at $z_1$ is $q''_{\text{allow}} = 2.1869 / 1.40 = 1.5621\text{ MW/m}^2$.

## 4. Assumptions and Boundaries

Uniform-flux CHF correlations overpredict margin under sharp local flux spikes unless corrected by a non-uniform axial memory integral (such as Tong's $F$-factor) and spacer-grid mixing-vane enhancement terms. All screening thresholds and correlation constants here are synthetic educational models, not licensed safety-analysis limits.
