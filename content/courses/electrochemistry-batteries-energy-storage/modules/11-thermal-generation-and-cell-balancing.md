# Coupled Ohmic & Entropic Thermal Generation, Adiabatic Rise & Pack Cell Balancing

## Learning aims

Every polarization millivolt lost across an internal resistance or activation barrier turns directly into thermal energy inside the cell jellyroll—and even a thermodynamically reversible reaction releases or absorbs entropic heat proportional to $T(\partial E_{\mathrm{oc}}/\partial T)$. Unchecked temperature rise accelerates Arrhenius SEI degradation (Module 8), creates cell-to-cell aging gradients across multi-cell packs, and in extreme abuse scenarios can push cells toward exothermic decomposition. Simultaneously, tiny manufacturing variations in capacity or self-discharge cause series-connected cells to drift out of state-of-charge alignment, starving the entire string unless balanced. This lesson derives Bernardi's lumped electrochemical heat-generation equation, solves the transient and steady-state thermal balance, evaluates series-string weakest-cell capacity derating, and quantifies passive bleed versus active cell-balancing energy losses.

## Irreversible polarization heat and reversible entropic heat

When a battery discharges at current $I > 0$ (sign convention: $I > 0$ on discharge, $I < 0$ on charge) at terminal voltage $V$ below open-circuit potential $E_{\mathrm{oc}}$, the total chemical enthalpy released per second is $I E_{\mathrm{th}} = I [E_{\mathrm{oc}} - T (\partial E_{\mathrm{oc}} / \partial T)]$ (recall Module 1!), while the electrical power exported to the external load is $I V$. Subtracting exported electrical power from chemical enthalpy release gives the **Bernardi simplified cell heat-generation rate** (neglecting enthalpy of mixing and phase-change latent transients):

$$
\dot{Q}_{\mathrm{gen}} = I(E_{\mathrm{oc}} - V) - I T \left(\frac{\partial E_{\mathrm{oc}}}{\partial T}\right)_P.
$$

Substituting the linearized overpotential $E_{\mathrm{oc}} - V = I R_{\mathrm{int}}$ separates heat generation cleanly into two physically distinct terms:

$$
\dot{Q}_{\mathrm{gen}} = \underbrace{I^2 R_{\mathrm{int}}}_{\text{irreversible polarization heat } \ge\, 0} \;-\; \underbrace{I T \left(\frac{\partial E_{\mathrm{oc}}}{\partial T}\right)_P}_{\text{reversible entropic heat}}.
$$

Study the sign asymmetry carefully! The **irreversible Joule and polarization term** $I^2 R_{\mathrm{int}}$ is strictly positive during both discharge and charge, scaling quadratically with current ($2\times$ current means $4\times$ ohmic heat!). The **reversible entropic term** $-I T (\partial E_{\mathrm{oc}}/\partial T)$, however, scales linearly with $I$ and **flips sign** between discharge and charge! For a cell state where $\partial E_{\mathrm{oc}}/\partial T < 0$, discharging ($I > 0$) adds exothermic entropic heat on top of $I^2 R_{\mathrm{int}}$, whereas charging ($I < 0$) produces endothermic cooling that partially cancels $I^2 R_{\mathrm{int}}$—at low C-rates, a charging cell can actually cool slightly below room temperature! At high C-rates ($> 1\mathrm{C}$), the quadratic $I^2 R_{\mathrm{int}}$ term eventually swamps the linear entropic term.

## Derivation: lumped thermal transient, time constant, and series-pack balancing

### 1. Lumped thermal balance and transient response

When the cell Biot number $Bi = h L_c / k_{\mathrm{eff}} \lesssim 0.1$ (moderate air or plate cooling on a compact cell), internal temperature gradients are modest and the cell can be modeled as a single thermal capacitance $C_{\mathrm{th}} = m c_p$ ($\mathrm{J/K}$) rejecting heat to ambient temperature $T_{\mathrm{amb}}$ through overall thermal conductance $G_{\mathrm{th}} = h A_s$ ($\mathrm{W/K}$):

$$
m c_p \frac{\mathrm{d}T}{\mathrm{d}t} = \dot{Q}_{\mathrm{gen}} - G_{\mathrm{th}}(T - T_{\mathrm{amb}}).
$$

Three essential engineering metrics follow directly from this first-order linear ODE:
1. **Adiabatic temperature rise rate** ($G_{\mathrm{th}} \to 0$, worst-case insulated core or rapid short pulse):
   $$
   \left(\frac{\mathrm{d}T}{\mathrm{d}t}\right)_{\mathrm{ad}} = \frac{\dot{Q}_{\mathrm{gen}}}{m c_p}.
   $$
2. **Lumped thermal time constant** $\tau_{\mathrm{th}}$:
   $$
   \tau_{\mathrm{th}} = \frac{m c_p}{G_{\mathrm{th}}}.
   $$
3. **Steady-state temperature rise** $\Delta T_{\mathrm{ss}}$ ($t \gg \tau_{\mathrm{th}}$) and exact step trajectory from $T(0) = T_{\mathrm{amb}}$:
   $$
   \Delta T_{\mathrm{ss}} = \frac{\dot{Q}_{\mathrm{gen}}}{G_{\mathrm{th}}}, \qquad T(t) - T_{\mathrm{amb}} = \Delta T_{\mathrm{ss}} \left[1 - \exp\!\left(-\frac{t}{\tau_{\mathrm{th}}}\right)\right].
   $$

Notice that a cell takes $3\tau_{\mathrm{th}}$ to reach $95\%$ of its steady-state temperature rise. During a brief $10\text{-minute}$ peak discharge on a heavy stationary bank whose $\tau_{\mathrm{th}} = 45\ \mathrm{min}$, thermal mass absorbs most of the pulse energy so actual peak temperature remains well below $\Delta T_{\mathrm{ss}}$—making $\Delta T_{\mathrm{ss}}$ a conservative continuous-duty screen in our capstone audit.

### 2. Series-string weakest-cell derating and passive vs. active balancing

Stationary facility banks connect dozens or hundreds of cells in series ($N_s$) to achieve high DC bus voltages ($400\text{–}1000\ \mathrm{V}$) with manageable conductor currents. Because Kirchhoff's current law forces identical current through every series cell, the entire string must halt charging the instant the **highest-SOC cell** hits $V_{\max}$ and halt discharging the instant the **lowest-SOC cell** hits $V_{\min}$!

Suppose a string contains cells with initial charge offsets or unequal capacities $Q_i$. Without balancing, usable string capacity is trapped at the overlap window:

$$
Q_{\mathrm{string,unbal}} = \min_i\left(Q_i \cdot \mathrm{SOC}_i\right) \quad (\text{discharge}) \quad \text{and} \quad Q_{\mathrm{string}} \le \min_i Q_i.
$$

Two hardware balancing strategies manage SOC divergence:
- **Passive (dissipative) bleed balancing:** A switchable bleed resistor $R_{\mathrm{bleed}}$ connected across each high-SOC cell shunts small current $I_{\mathrm{bleed}} = V_{\mathrm{cell}} / R_{\mathrm{bleed}}$ (typically $50\text{–}200\ \mathrm{mA}$) near top of charge, burning excess charge $\Delta Q_{\mathrm{excess}}$ directly as resistor heat:
  $$
  E_{\mathrm{bleed}} = \Delta Q_{\mathrm{excess}} \, V_{\mathrm{cell}}, \qquad t_{\mathrm{bleed}} = \frac{\Delta Q_{\mathrm{excess}}}{I_{\mathrm{bleed}}}.
  $$
  Passive balancing is simple and inexpensive, restoring uniform top-of-charge alignment, yet it **cannot** rescue lost capacity when cells have different true capacities $Q_i$ (the smallest cell still dictates string discharge cutoff!).
- **Active (non-dissipative) charge shuttling:** DC–DC flyback converters, switched capacitors, or inductive transformers transfer charge from high-SOC cells to low-SOC cells with transfer efficiency $\eta_{\mathrm{bal}} \approx 0.85\text{–}0.92$, recovering a portion of capacity mismatch during discharge at higher circuit cost and complexity.

## Conceptual thermal-runaway boundaries (non-operational overview)

In lithium-ion chemistries, raising internal temperature far beyond normal operation ($\gtrsim 353\text{–}393\ \mathrm{K}$, $80\text{–}120\ ^\circ\mathrm{C}$) initiates exothermic SEI decomposition, followed at higher temperatures by anode-electrolyte reaction, separator meltdown, and cathode oxygen release (much slower and higher-onset in olivine LFP's strong $\mathrm{P\text{–}O}$ covalent bond than in layered high-nickel NMC). Once Arrhenius self-heating $\dot{Q}_{\mathrm{chem}}(T) \propto \exp(-E_a / (R T))$ exceeds cooling $G_{\mathrm{th}}(T - T_{\mathrm{amb}})$ (the Semenov thermal-explosion tangency condition), temperature accelerates uncontrollably. Evaluating actual propagation barriers, venting, and gas toxicity requires accredited physical testing (UL 9540A, UL 1973, NFPA 855)—never lumped algebraic spreadsheets.

## Fully worked example

Evaluate the thermal response and passive balancing budget of a synthetic $100.0\ \mathrm{A\cdot h}$ prismatic LFP cell ($m = 1.85\ \mathrm{kg}$, specific heat $c_p = 1000\ \mathrm{J/(kg\cdot K)}$, internal resistance $R_{\mathrm{int}} = 0.0020\ \Omega$, entropic coefficient $\partial E_{\mathrm{oc}}/\partial T = -0.00020\ \mathrm{V/K}$, thermal conductance $G_{\mathrm{th}} = 1.50\ \mathrm{W/K}$, ambient $T_{\mathrm{amb}} = 298.15\ \mathrm{K}$).

1. **Bernardi heat generation during $1\mathrm{C}$ discharge ($I = +100.0\ \mathrm{A}$) versus $1\mathrm{C}$ charge ($I = -100.0\ \mathrm{A}$):**
   - Irreversible ohmic heat: $\dot{Q}_{\mathrm{ohm}} = (100.0)^2 (0.0020) = 20.00\ \mathrm{W}$ (same for charge and discharge).
   - Reversible entropic heat on discharge: $\dot{Q}_{\mathrm{rev,dis}} = -(100.0)(298.15)(-0.00020) = +5.963\ \mathrm{W}$.
   - Total discharge heat: $\dot{Q}_{\mathrm{dis}} = 20.00 + 5.963 = 25.963\ \mathrm{W}$ (entropic heat is $23.0\%$ of the total!).
   - Total charge heat ($I = -100.0\ \mathrm{A}$): $\dot{Q}_{\mathrm{chg}} = 20.00 - 5.963 = 14.037\ \mathrm{W}$—a striking $45.9\%$ drop compared with discharge at the identical current magnitude!

2. **Adiabatic rise rate, thermal time constant, and steady-state temperature rise on discharge:** Thermal capacitance is $m c_p = 1850\ \mathrm{J/K}$.
   $$
   \left(\frac{\mathrm{d}T}{\mathrm{d}t}\right)_{\mathrm{ad}} = \frac{25.963}{1850} = 0.01403\ \mathrm{K/s} = 0.842\ \mathrm{K/min},
   $$
   $$
   \tau_{\mathrm{th}} = \frac{1850}{1.50} = 1233.3\ \mathrm{s} = 20.56\ \mathrm{min}, \qquad \Delta T_{\mathrm{ss}} = \frac{25.963}{1.50} = 17.31\ \mathrm{K}.
   $$
   After $t = 20.56\ \mathrm{min}$ ($t = \tau_{\mathrm{th}}$) of continuous $1\mathrm{C}$ discharge, the cell reaches $17.31(1 - e^{-1}) = 10.94\ \mathrm{K}$ above ambient ($309.09\ \mathrm{K}$).

3. **Passive bleed balancing energy and duration:** Suppose one cell in a $16\mathrm{S}$ pack sits $4.00\ \mathrm{A\cdot h}$ ahead of its siblings at $V_{\mathrm{cell}} = 3.30\ \mathrm{V}$ and bleeds through a $R_{\mathrm{bleed}} = 33.0\ \Omega$ resistor ($I_{\mathrm{bleed}} = 3.30 / 33.0 = 0.100\ \mathrm{A}$):
   $$
   E_{\mathrm{bleed}} = 4.00\ \mathrm{A\cdot h} \times 3.30\ \mathrm{V} = 13.20\ \mathrm{W\cdot h}, \qquad t_{\mathrm{bleed}} = \frac{4.00}{0.100} = 40.0\ \mathrm{h}.
   $$
   Correcting even a $4\%$ SOC imbalance on a $100\ \mathrm{A\cdot h}$ cell with a $100\ \mathrm{mA}$ bleed resistor takes nearly two full days of top-of-charge balancing!

## Regimes and model breakdown

Large prismatic and cylindrical cells exhibit anisotropic internal thermal conductivity: heat conducts $10\text{–}30\times$ faster along aluminum/copper foils than perpendicular through polymer separator layers ($k_\perp \approx 0.3\text{–}1.0\ \mathrm{W/(m\cdot K)}$). Consequently, under high-C-rate liquid bottom-plate cooling, the internal core can sit $5\text{–}15\ \mathrm{K}$ hotter than a surface thermocouple—violating the lumped-capacitance ($Bi \ll 0.1$) assumption and accelerating hidden core SEI aging. Moreover, $\partial E_{\mathrm{oc}}/\partial T$ is not constant: it changes magnitude and even sign across graphite staging transitions as SOC varies. All thermal and balancing figures in this module are strictly non-operational synthetic teaching calculations and do not provide battery-pack thermal qualification, fire-safety clearance, or UL/NFPA compliance.
