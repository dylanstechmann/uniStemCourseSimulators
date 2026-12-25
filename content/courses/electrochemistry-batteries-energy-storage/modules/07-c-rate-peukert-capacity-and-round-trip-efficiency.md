# C-Rate, Peukert Capacity Scaling, Ragone Trade-Offs & Round-Trip Efficiency

## Learning aims

Battery datasheets routinely advertise a single nominal capacity—such as $100\ \mathrm{A\cdot h}$—yet discharging that cell in $20\ \mathrm{minutes}$ delivers noticeably less charge, lower terminal voltage, and far more waste heat than discharging it gently over $10\ \mathrm{hours}$. Meanwhile, a stationary microgrid battery that cycles solar energy every single day loses revenue or autonomy on every kilowatt-hour burned inside its internal resistance and power inverter. This lesson formalizes C-rate scaling, derives the Peukert effective-capacity relation and its physical origins, decomposes round-trip energy efficiency into Coulombic and voltaic factors, and maps the Ragone energy-versus-power trade-off up to the impedance-limited maximum power ceiling.

## C-rate normalization and rate-dependent capacity fade

Rather than comparing cells of different sizes by raw amperes, battery engineers normalize charge or discharge current $I$ by the cell's nominal rated capacity $Q_{\mathrm{nom}}$ ($\mathrm{A\cdot h}$), defining the **C-rate** (units of $\mathrm{h}^{-1}$):

$$
C_{\mathrm{rate}} = \frac{I}{Q_{\mathrm{nom}}}, \qquad t_{\mathrm{ideal}} = \frac{Q_{\mathrm{nom}}}{I} = \frac{1}{C_{\mathrm{rate}}}.
$$

A $100\ \mathrm{A\cdot h}$ cell discharged at $1\mathrm{C}$ carries $100\ \mathrm{A}$ for an ideal duration of $1.0\ \mathrm{h}$; discharged at $0.2\mathrm{C}$ ($C/5$), it carries $20\ \mathrm{A}$ for $5.0\ \mathrm{h}$; discharged at $2\mathrm{C}$, it carries $200\ \mathrm{A}$ for $0.5\ \mathrm{h}$. In stationary facility energy storage, $4\text{-hour}$ peak-shaving systems operate near $0.25\mathrm{C}$, whereas $30\text{-minute}$ frequency-regulation banks run near $2\mathrm{C}$.

In real cells, delivered capacity shrinks as C-rate increases for two coupled physical reasons: (1) larger ohmic and kinetic overpotentials $I R_{\mathrm{int}} + \eta_{\mathrm{act}}$ drag terminal voltage down to the lower cutoff voltage $V_{\min}$ prematurely while unused lithium remains inside the electrode, and (2) solid-state diffusion inside active particles ($\tau_s = r_p^2 / D_s$) and electrolyte transport across thick porous electrodes cannot keep pace with high current, trapping steep concentration gradients inside the active mass.

## Derivation: Peukert law, round-trip energy efficiency, and Ragone maximum power

### 1. Peukert effective-capacity scaling

To capture rate-dependent capacity reduction empirically across moderate-to-high constant-current discharges, Wilhelm Peukert proposed a power-law relation between discharge duration $t$ and constant discharge current $I$:

$$
I^k t = C_p = \text{constant} \implies t(I) = t_{\mathrm{ref}}\left(\frac{I_{\mathrm{ref}}}{I}\right)^k,
$$

where $k \ge 1$ is the dimensionless **Peukert exponent** and $(I_{\mathrm{ref}}, t_{\mathrm{ref}})$ is a reference rating point (commonly the $20\text{-hour}$ rate $C/20$, where $Q_{\mathrm{ref}} = I_{\mathrm{ref}} t_{\mathrm{ref}}$). Multiplying both sides by $I$ yields the **effective deliverable capacity** $Q_{\mathrm{eff}}(I)$:

$$
Q_{\mathrm{eff}}(I) = I\,t(I) = Q_{\mathrm{ref}} \left(\frac{I_{\mathrm{ref}}}{I}\right)^{k - 1}.
$$

Check the limiting behavior immediately: an ideal rate-independent capacitor or battery has $k = 1$, giving $Q_{\mathrm{eff}} = Q_{\mathrm{ref}}$ at every current. Well-designed modern lithium-ion cells exhibit small Peukert exponents ($k \approx 1.02\text{–}1.08$), retaining $78\text{–}94\%$ of rated capacity at $1\mathrm{C}$ relative to $C/20$, whereas flooded lead-acid batteries suffer steep Peukert exponents ($k \approx 1.15\text{–}1.35$), losing $35\text{–}55\%$ of usable charge at $1\mathrm{C}$ due to sulfuric-acid depletion inside thick porous plates!

### 2. Coulombic, voltaic, and round-trip energy efficiency

Over one closed charge–discharge cycle returning to the exact same state of charge, let $Q_c = \int I_c\,\mathrm{d}t$ and $Q_d = \int I_d\,\mathrm{d}t$ denote charge input and charge delivered, and let $\bar{V}_c = E_c / Q_c$ and $\bar{V}_d = E_d / Q_d$ denote charge-averaged charge and discharge voltages. The **round-trip DC energy efficiency** $\eta_{\mathrm{RT}}$ factors cleanly into the product of **Coulombic efficiency** $\eta_C$ and **voltaic efficiency** $\eta_V$:

$$
\eta_C = \frac{Q_d}{Q_c}, \qquad \eta_V = \frac{\bar{V}_d}{\bar{V}_c}, \qquad \eta_{\mathrm{RT}} = \frac{E_d}{E_c} = \frac{Q_d \bar{V}_d}{Q_c \bar{V}_c} = \eta_C \frac{\bar{V}_d}{\bar{V}_c}.
$$

Using the linearized cell voltage model $\bar{V}_d = E_{\mathrm{oc}} - I R_{\mathrm{int}}$ and $\bar{V}_c = E_{\mathrm{oc}} + I R_{\mathrm{int}}$ at equal symmetric rate $I$, voltaic efficiency equals

$$
\eta_V(I) = \frac{E_{\mathrm{oc}} - I R_{\mathrm{int}}}{E_{\mathrm{oc}} + I R_{\mathrm{int}}}.
$$

Notice the sharp separation of physical causes: $\eta_C < 1$ measures irreversible parasitic side reactions (SEI growth, self-discharge, shunt currents in flow batteries, or gas evolution), whereas $\eta_V < 1$ measures reversible hysteresis plus ohmic/kinetic/transport polarization dissipated directly as heat! In healthy LFP cells, $\eta_C > 99.8\%$ so energy losses come almost entirely from $\eta_V$ (and external inverter conversion $\eta_{\mathrm{inv}}^2$ in AC facility installations: $\eta_{\mathrm{RT,AC}} = \eta_C (\bar{V}_d / \bar{V}_c)\,\eta_{\mathrm{inv}}^2$).

### 3. Ragone plot and impedance-limited maximum power

Plotting specific energy $e$ ($\mathrm{W\cdot h/kg}$) against specific power $p$ ($\mathrm{W/kg}$) on log–log axes generates a **Ragone plot**, where diagonal lines of slope $+1$ represent constant discharge durations $t = e / p$. For a linearized cell of open-circuit voltage $E_{\mathrm{oc}}$ and internal resistance $R_{\mathrm{int}}$ driving an external load $R_L$, delivered electrical power is

$$
P(I) = I V = I (E_{\mathrm{oc}} - I R_{\mathrm{int}}) = E_{\mathrm{oc}} I - I^2 R_{\mathrm{int}}.
$$

Setting $\mathrm{d}P / \mathrm{d}I = E_{\mathrm{oc}} - 2 I R_{\mathrm{int}} = 0$ locates the impedance-matched peak power current $I_{\mathrm{mp}} = E_{\mathrm{oc}} / (2 R_{\mathrm{int}})$ (where $V = E_{\mathrm{oc}}/2$ and $R_L = R_{\mathrm{int}}$), yielding the absolute theoretical **maximum electrical power ceiling**:

$$
P_{\max} = \frac{E_{\mathrm{oc}}^2}{4 R_{\mathrm{int}}}.
$$

Crucially, operating at $P_{\max}$ wastes half of all chemical power as internal Joule heating ($P_{\mathrm{heat}} = I_{\mathrm{mp}}^2 R_{\mathrm{int}} = P_{\max}$, instantaneous efficiency $= 50\%$) and rapidly triggers thermal cutoffs or voltage-limit trips—explaining why real Ragone curves roll over sharply to a vertical wall well below $P_{\max}$!

## Fully worked example

Evaluate a synthetic $100.0\ \mathrm{A\cdot h}$ prismatic LFP cell rated at $I_{\mathrm{ref}} = 5.00\ \mathrm{A}$ ($C/20$, $t_{\mathrm{ref}} = 20.0\ \mathrm{h}$) with Peukert exponent $k = 1.08$, open-circuit voltage $E_{\mathrm{oc}} = 3.30\ \mathrm{V}$, total internal resistance $R_{\mathrm{int}} = 0.0020\ \Omega$, cell mass $m_{\mathrm{cell}} = 1.85\ \mathrm{kg}$, Coulombic efficiency $\eta_C = 0.995$, average discharge voltage $\bar{V}_d = 3.22\ \mathrm{V}$, and average charge voltage $\bar{V}_c = 3.38\ \mathrm{V}$.

1. **Effective capacity and discharge duration at $1\mathrm{C}$ ($I = 100.0\ \mathrm{A}$):**
   $$
   Q_{\mathrm{eff}}(100\ \mathrm{A}) = 100.0 \left(\frac{5.00}{100.0}\right)^{1.08 - 1} = 100.0 \,(0.0500)^{0.08} = 100.0 \times 0.7869 = 78.69\ \mathrm{A\cdot h}.
   $$
   Actual discharge time is $t = 78.69 / 100.0 = 0.7869\ \mathrm{h} = 47.2\ \mathrm{min}$ instead of $60.0\ \mathrm{min}$. (By contrast, a synthetic lead-acid cell with $k = 1.25$ discharged at $20\times I_{\mathrm{ref}}$ would drop to $100.0 \times (0.0500)^{0.25} = 47.29\ \mathrm{A\cdot h}$, losing over half its rated capacity!)

2. **Voltaic, DC round-trip, and AC facility round-trip efficiencies:**
   $$
   \eta_V = \frac{3.22}{3.38} = 0.9527 \ (95.27\%), \qquad \eta_{\mathrm{RT,DC}} = 0.995 \times \frac{3.22}{3.38} = 0.9479 \ (94.79\%).
   $$
   If paired with a bidirectional microgrid inverter having one-way conversion efficiency $\eta_{\mathrm{inv}} = 0.94$, the AC-to-AC round-trip efficiency drops to $\eta_{\mathrm{RT,AC}} = 0.9479 \times (0.94)^2 = 0.8376$ ($83.76\%$): inverter conversion losses ($11.0$ percentage points) actually exceed the electrochemical losses of the LFP cell itself ($5.2$ percentage points)!

3. **Matched-load maximum power ceiling and Ragone specific coordinates:**
   $$
   P_{\max} = \frac{(3.30)^2}{4(0.0020)} = \frac{10.89}{0.0080} = 1361.25\ \mathrm{W} \quad \left(p_{\max} = \frac{1361.25}{1.85} = 735.8\ \mathrm{W/kg}\right).
   $$
   At the practical $1\mathrm{C}$ discharge ($I = 100\ \mathrm{A}$, $\bar{V}_d = 3.22\ \mathrm{V}$), delivered power is $322.0\ \mathrm{W}$ ($174.1\ \mathrm{W/kg}$), delivered energy is $78.69 \times 3.22 = 253.4\ \mathrm{W\cdot h}$ ($137.0\ \mathrm{W\cdot h/kg}$), and ohmic loss $I^2 R_{\mathrm{int}} = 20.0\ \mathrm{W}$ equals only $6.2\%$ of load power—far healthier than the $1361\ \mathrm{W}$ waste-heat burn at matched load!

## Regimes and model breakdown

Peukert's equation is strictly an empirical constant-current, constant-temperature correlation—never a fundamental conservation law! First, at very low currents ($I < I_{\mathrm{ref}}$), blind extrapolation predicts $Q_{\mathrm{eff}} > Q_{\mathrm{ref}}$ indefinitely, violating Faradaic active-material mass conservation and ignoring self-discharge. Second, under intermittent microgrid loads, idle rest intervals allow solid-state and electrolyte concentration gradients to relax, recovering "lost" Peukert capacity that a naive cumulative $I^k t$ counter would mistakenly declare depleted. Third, internal resistance $R_{\mathrm{int}}$ rises sharply at low temperature (Arrhenius electrolyte conductivity drop) and at extreme states of charge ($< 10\%$ or $> 90\%$ SOC), invalidating constant-$R_{\mathrm{int}}$ Ragone ceilings during cold-weather peak events. All numerical ratings and synthetic cell efficiencies in this lesson are original instructional constructs and do not certify commercial cell ratings, warranty performance, or pack safety limits.
