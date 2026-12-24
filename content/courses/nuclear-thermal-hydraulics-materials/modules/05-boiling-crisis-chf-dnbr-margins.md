# Boiling Crisis: Departure from Nucleate Boiling (DNB), Dryout, and DNBR Thermal Margins

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Physical Mechanisms of the Boiling Crisis: DNB vs. Dryout

Nucleate boiling and annular evaporation sustain heat fluxes of $1\text{–}3\text{ MW/m}^2$ at wall superheats of only a few kelvin because liquid continuously wets the cladding. Exceeding the **critical heat flux (CHF)** disrupts continuous wetting, plunging $h$ by an order of magnitude or more. Because nuclear fission is heat-flux-controlled (local $q''$ is set by fission power rather than $T_w$), a sudden collapse in $h$ forces cladding temperature to jump hundreds of kelvin into film boiling or post-dryout mist cooling. Two distinct mechanisms govern CHF:

1. **Departure from Nucleate Boiling (DNB):** Occurs at high heat flux ($q'' \gtrsim 1.5\text{–}4\text{ MW/m}^2$) in subcooled or low-quality bubbly flow ($x_e \lesssim 0.15\text{–}0.20$). Dense near-wall bubble crowding coalesces into an insulating vapor blanket, blocking liquid re-wetting and causing an abrupt wall-temperature excursion. DNB is a **local heat-flux crisis** tracked via **DNBR**.
2. **Annular Film Dryout:** Occurs at moderate flux ($q'' \lesssim 1.0\text{–}1.5\text{ MW/m}^2$) and high quality ($x_e \gtrsim 0.30\text{–}0.60$). As evaporation and shear-driven droplet entrainment ($E$) outpace core droplet deposition ($D$), the thin wall liquid film depletes smoothly to zero ($\dot{m}_{\text{film}} \to 0$), causing a more gradual temperature rise. Dryout is an **integral channel-power crisis** tracked via the **Critical Power Ratio (CPR)**.

## 2. First-Principles Derivation

### 2.1 Equilibrium Quality Axial Energy Balance and Cosine MDNBR Shift

Applying steady 1D enthalpy conservation along a channel of active height $H$ ($z \in [-H/2, +H/2]$) with mass flow rate $\dot{m}$ and linear heat rate $q'(z) = P_h q''(z)$ gives:

$$\dot{m}\frac{dh}{dz} = q'(z) \implies \frac{dx_e}{dz} = \frac{q'(z)}{\dot{m} h_{fg}} \implies x_e(z) = x_{\text{in}} + \frac{1}{\dot{m} h_{fg}}\int_{-H/2}^{z} q'(\zeta)\,d\zeta.$$

For a symmetric chopped-cosine axial power profile $q'(z) = q'_0 \cos\!\left(\frac{\pi z}{H}\right)$, integrating from $\zeta = -H/2$ yields the closed-form equilibrium quality profile:

$$x_e(z) = x_{\text{in}} + \frac{q'_0 H}{\pi \dot{m} h_{fg}}\left[1 + \sin\!\left(\frac{\pi z}{H}\right)\right] = x_{\text{in}} + \frac{\Delta x_{\text{tot}}}{2}\left[1 + \sin\!\left(\frac{\pi z}{H}\right)\right],$$

where $\Delta x_{\text{tot}} = \frac{2 q'_0 H}{\pi \dot{m} h_{fg}}$ is total channel quality rise. Inserting this into a synthetic W-3/Bowring-style linear-quality CHF scaling:

$$q''_{\text{CHF,u}}(z) = q''_{\text{CHF},0}\left[1 - c_x\,x_e(z)\right]\left(\frac{G}{G_{\text{ref}}}\right)^{0.35}, \qquad \text{DNBR}(z) = \frac{q''_{\text{CHF,u}}(z)}{q''(z)},$$

locate $\text{MDNBR} = \min_z \text{DNBR}(z)$ by setting $\frac{d}{dz}\ln \text{DNBR}(z) = 0$ at $z = z^*$:

$$\frac{-c_x\,\frac{dx_e}{dz}}{1 - c_x x_e(z^*)} + \frac{\pi}{H}\tan\!\left(\frac{\pi z^*}{H}\right) = 0.$$

Substituting $\frac{dx_e}{dz}\big|_{z^*} = \frac{\pi \Delta x_{\text{tot}}}{2 H}\cos\!\left(\frac{\pi z^*}{H}\right)$ yields the exact pinch-point condition:

$$\sin\!\left(\frac{\pi z^*}{H}\right) = \frac{c_x\,\Delta x_{\text{tot}} / 2}{1 - c_x x_e(z^*)} > 0.$$

Because the right-hand side is strictly positive whenever heating occurs, $z^* > 0$ strictly: in a symmetric cosine channel, **MDNBR always shifts downstream above midplane**. Just past $z = 0$, local flux $q''(z)$ is nearly flat ($\frac{dq''}{dz} = 0$ at the crest) while $x_e(z)$ climbs at peak slope, pulling $q''_{\text{CHF}}$ down faster than $q''$ until the upper cosine tail finally falls steeply enough for DNBR to recover. Moreover, solving the optimality condition for representative pressurized-water parameters ($x_{\text{in}} = -0.15$, $\Delta x_{\text{tot}} = 0.30$, $c_x = 1.80$) places $\sin(\pi z^*/H) \approx 0.28$, meaning $z^* \approx +0.09\,H$ (roughly $30\text{–}40\text{ cm}$ above midplane in a $3.6\text{ m}$ core), and any increase in enthalpy-rise peaking factor $F_{\Delta H}$ pushes $z^*$ even farther toward the upper exit.

To quantify fabrication tolerances, flow maldistribution, and local rod peaking in deterministic margin screening, thermal-hydraulic analyses apply two distinct **engineering hot-channel factors**: the **heat-flux hot-channel factor** $F_Q^E$ multiplies local surface heat flux $q''_{\text{hot}}(z) = F_Q^E q''_{\text{nom}}(z)$, whereas the **enthalpy-rise hot-channel factor** $F_{\Delta H}$ multiplies the integrated enthalpy gain $\Delta h_{\text{hot}}(z) = F_{\Delta H}\,\Delta h_{\text{nom}}(z)$. Both penalize DNBR simultaneously—$F_Q^E$ directly enlarges the denominator of $\text{DNBR}(z)$, while $F_{\Delta H}$ elevates $x_e(z)$ and depresses the numerator $q''_{\text{CHF}}(z)$.

### 2.2 Tong $F$-Factor Non-Uniform Axial Flux Correction

Uniform-flux CHF correlations assume the near-wall bubbly layer equilibrates instantaneously with local $q''(z)$. Under non-uniform $q''(z)$, upstream vapor convects downstream, giving the bubbly-layer enthalpy/void excess $\mathcal{E}(z)$ finite axial memory governed by mass-exchange decay constant $C_{\text{T}}$ ($\text{m}^{-1}$):

$$\frac{d\mathcal{E}}{dz} + C_{\text{T}}\,\mathcal{E}(z) = C_{\text{T}}\,q''(z), \qquad \mathcal{E}(z_{\text{OSV}}) = 0.$$

Solving over boiling length $z_b = z - z_{\text{OSV}}$ with integrating factor $e^{C_{\text{T}} z}$ defines the history-weighted effective flux $q''_{\text{eff}}(z)$ and **Tong's non-uniform axial flux factor** $F_{\text{Tong}}(z) \equiv q''_{\text{eff}}(z)/q''(z)$:

$$F_{\text{Tong}}(z) = \frac{C_{\text{T}}}{q''(z)\,(1 - e^{-C_{\text{T}} z_b})}\int_{0}^{z_b} q''(\zeta)\,e^{-C_{\text{T}}(z_b - \zeta)}\,d\zeta, \qquad q''_{\text{CHF,nu}}(z) = \frac{q''_{\text{CHF,u}}(z)}{F_{\text{Tong}}(z)}.$$

Tong empirically parameterized the inverse memory length as $C_{\text{T}} \propto \frac{[1 - x_e(z)]^{4.31}}{(G / 10^6)^{0.478}}$, immediately illuminating two limiting regimes. At high subcooling ($x_e < 0$, $C_{\text{T}}$ large, short memory length $1/C_{\text{T}}$), the exponential kernel collapses to a local delta function around $\zeta = z_b$, so $F_{\text{Tong}} \to 1$ and DNB tracks local flux alone. At higher quality ($C_{\text{T}}$ small, long memory length), upstream midplane flux spikes persist downstream into the falling upper cosine tail where $q''(z) < q''(\zeta)$, making $F_{\text{Tong}} > 1$, depressing $q''_{\text{CHF,nu}}(z)$, and pulling MDNBR further above midplane. Conversely, below midplane where local flux rises steeply above upstream values, $F_{\text{Tong}}$ can dip slightly below $1$, providing a modest local memory relief.

### 2.3 Annular Dryout Film Balance and MDNBR vs. CPR Thermal Margins

In high-quality annular flow, wall liquid-film mass flow rate $\dot{m}_{\text{film}}(z)$ obeys:

$$\frac{d\dot{m}_{\text{film}}}{dz} = -\frac{P_h\,q''(z)}{h_{fg}} - E(z) + D(z).$$

Integrating from the onset of annular flow shows that dryout ($\dot{m}_{\text{film}} = 0$) is controlled by cumulative boiling-length evaporation and net entrainment along the entire boiling length $L_B = z - z_{\text{sat}}$, captured experimentally by **boiling-length critical quality** closures $x_{\text{crit}} = \frac{a\,L_B}{b + L_B}$ (CISEC / GEXL form) rather than local heat flux alone. Consequently, thermal margin in annular boiling is defined by the integral **Critical Power Ratio (CPR)** rather than local DNBR:

$$\text{MDNBR} = \min_z \frac{q''_{\text{CHF,nu}}(z)}{q''(z)} \quad (\text{DNB}), \qquad \text{CPR} = \frac{\dot{Q}_{\text{crit}}}{\dot{Q}_{\text{actual}}} \quad (\text{dryout}),$$

where $\dot{Q}_{\text{crit}}$ is the total bundle power triggering dryout at fixed inlet subcooling, pressure, and mass flow rate. Notice the crucial geometric distinction between local flux ratio and power ratio: holding local $x_e(z)$ frozen while scaling local $q''$ evaluates vertical distance to the CHF curve (**local DNBR**), whereas scaling total bundle power moves *diagonally* along the operating line in the $(x_e, q'')$ plane—simultaneously increasing $q''(z)$ and $x_e(z)$—so integral **CPR** is always strictly tighter than an uncoupled local-flux ratio.

## 3. Quantitative Scaling and Regime Comparison

| Characteristic | DNB (Bubbly-Layer Crisis) | Annular Film Dryout |
| --- | --- | --- |
| Typical quality range | Subcooled to low quality ($-0.15 \le x_e \lesssim 0.20$) | High quality ($0.30 \lesssim x_e \lesssim 0.70$) |
| Governing mechanism | Near-wall bubble crowding & vapor blanketing | Liquid film depletion ($E + q''P_h/h_{fg} > D$) |
| Primary thermal margin metric | Local $\text{MDNBR} = \min_z [q''_{\text{CHF,nu}}/q'']$ | Integral $\text{CPR} = \dot{Q}_{\text{crit}}/\dot{Q}_{\text{actual}}$ |
| Mass-flux sensitivity | Raises $q''_{\text{CHF}}$ ($\propto G^{0.35\text{–}0.5}$) | Mixed: higher $G$ also raises entrainment $E$ |
| Axial flux non-uniformity | Strong local sensitivity + Tong $F$-factor memory | Weak local sensitivity; boiling-length $L_B$ integral |
| Post-crisis $\Delta T_w$ excursion | Severe, abrupt ($300\text{–}800+\text{ K}$) | Moderate, gradual ($50\text{–}200\text{ K}$) |

## 4. Worked Example: Synthetic Quality-Dependent DNBR and Tong Adjustment

Consider a synthetic heated channel with $G = G_{\text{ref}} = 2800\text{ kg/(m}^2\cdot\text{s)}$, $q''_{\text{CHF},0} = 2.60\text{ MW/m}^2$, $c_x = 1.80$, $\dot{m} = 0.320\text{ kg/s}$, $h_{fg} = 1.150\text{ MJ/kg}$, and $x_{\text{in}} = -0.140$. At an upper-core elevation $z_1$ where integrated pin power reaches $84.0\text{ kW}$ and local heat flux is $q''(z_1) = 1.32\text{ MW/m}^2$:

1. **Local equilibrium quality:**
   $$x_e(z_1) = -0.140 + \frac{0.0840\text{ MW}}{0.320\text{ kg/s} \times 1.150\text{ MJ/kg}} = -0.140 + 0.22826 = +0.08826.$$
2. **Uniform-flux CHF and local DNBR:**
   $$q''_{\text{CHF,u}}(z_1) = 2.60\,(1 - 1.80 \times 0.08826)\,(1.0)^{0.35} = 2.60\,(0.84113) = 2.1869\text{ MW/m}^2,$$
   $$\text{DNBR}_{\text{u}}(z_1) = \frac{2.1869}{1.32} = 1.6568.$$
   For a synthetic screening bound $\text{MDNBR} \ge 1.40$, allowable uniform-flux peak is $q''_{\text{allow}} = 2.1869 / 1.40 = 1.5621\text{ MW/m}^2$.
3. **Tong non-uniform memory check:** If upstream peaking yields $F_{\text{Tong}}(z_1) = 1.14$, non-uniform CHF drops to $q''_{\text{CHF,nu}}(z_1) = 2.1869 / 1.14 = 1.9184\text{ MW/m}^2$, compressing margin from $1.6568$ to $\text{DNBR}_{\text{nu}}(z_1) = 1.4533$—just $3.8\%$ above the $1.40$ bound.

## 5. Model Breakdown and Engineering Confounders

- **Top-peaked axial skew and hot-channel factors:** Burnup or void feedback shifting peak flux upward forces high $q''$ and high $x_e$ to coincide, compressing MDNBR sharply; engineering peaking factors ($F_Q^E$ on flux, $F_{\Delta H}$ on enthalpy rise) compound multiplicatively.
- **Cold-wall effect and mixing-vane spacers:** Unheated guide tubes collect liquid away from hot fuel surfaces (lowering CHF), whereas swirl mixing vanes strip vapor blankets and deposit droplets onto cladding (raising CHF locally).
- **Transient flow coastdown lag:** Evaluating steady CHF correlations at instantaneous $(G(t), q''(t))$ omits fluid transit times and fuel stored-heat release during rapid pump trips.
- **Pressure-window limits:** Linear-quality CHF scalings fail at low pressure (oscillation-induced premature CHF) and near critical pressure ($h_{fg} \to 0$).

All screening thresholds and correlation constants are synthetic educational models without licensed safety-analysis or regulatory status.
