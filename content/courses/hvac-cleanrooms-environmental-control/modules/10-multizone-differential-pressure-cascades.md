# Multi-Zone Differential Pressure Cascades: Positive Cleanrooms vs. Negative Containment Boundaries

## Learning aims

Filtration alone cannot keep a cleanroom clean—or keep a chemical or biological hazard safely contained—if uncontrolled airflow leaks backward across doorways, pass-through hatches, and wall penetrations. Environmental control engineers therefore establish **differential pressure cascades** across nested rooms so air always flows in one protected direction across every crack. In a **positive-pressure cleanroom** (product protection, such as semiconductor lithography or sterile compounding), the cleanest core sits at the highest static pressure and air flows *outward* toward dirtier corridors. In a **negative-pressure containment laboratory** (personnel and environmental protection, such as synthetic BSL-style microbiology or chemical synthesis suites), the hazard zone sits at the lowest static pressure and air flows *inward* from corridors into exhaust ductwork. This module derives the orifice crack-leakage balance linking supply-exhaust airflow offset ($\Delta Q$) to room differential pressure ($\Delta P$), analyzes multi-zone pressure ladders and sink/bubble airlocks, quantifies catastrophic pressure collapse when doors open, and derives thermal-buoyancy backflow velocity across open doorways.

## Pressure cascade topologies and airlock architectures

Static pressure difference between two adjacent rooms is sustained by creating a deliberate volumetric imbalance $\Delta Q = Q_{\mathrm{sup}} - Q_{\mathrm{exh}}$ between mechanical supply airflow and mechanical exhaust/return airflow:
- **Positive cleanroom zone ($\Delta Q > 0$, $\Delta P > 0$):** Excess supply air pressurizes the room above adjacent spaces and forces clean air outward through door undercuts and wall cracks. A typical synthetic cleanroom cascade steps down $+12\text{ to }+15\ \mathrm{Pa}$ per boundary—for example, Clean Core ($+30\ \mathrm{Pa}$) $\to$ Gowning Airlock ($+15\ \mathrm{Pa}$) $\to$ General Lab Corridor ($0\ \mathrm{Pa}$).
- **Negative containment zone ($\Delta Q < 0$, $\Delta P < 0$):** Excess exhaust pulls room pressure below the corridor ($-12\text{ to }-15\ \mathrm{Pa}$), forcing corridor air inward through cracks so airborne contaminants cannot escape.

What happens when a facility needs **both** product cleanliness and hazard containment simultaneously (for instance, handling a potent pharmaceutical or bio-agent inside a clean suite)? Engineers insert a specialized pressurized **airlock** between the two zones:
- **Cascade airlock:** Steps monotonically (e.g. $+30 \to +15 \to 0\ \mathrm{Pa}$); simple, protects only one direction.
- **Bubble airlock:** Held at higher pressure ($+15\ \mathrm{Pa}$) than *both* neighboring rooms ($0\ \mathrm{Pa}$ and $0\ \mathrm{Pa}$), pushing clean air outward into both rooms and blocking cross-migration between them.
- **Sink airlock:** Held at lower pressure ($-15\ \mathrm{Pa}$) than *both* neighboring rooms ($+15\ \mathrm{Pa}$ cleanroom and $0\ \mathrm{Pa}$ corridor), capturing and exhausting air from both sides so hazards from the process room never reach the corridor while corridor dust never enters the process room!

## Derivation: orifice crack leakage, door-opening collapse, and thermal exchange backflow

### 1. Steady orifice balance for a closed pressurized room

Air escaping through narrow door undercuts, perimeter gasket gaps, and unsealed utility conduits behaves approximately like turbulent flow through sharp-edged orifices of total effective leakage area $A_{\mathrm{crack}}$ ($\mathrm{m^2}$) and discharge coefficient $C_d \approx 0.61$. Applying Bernoulli's equation with vena-contracta contraction relates net leakage flow $|\Delta Q|$ ($\mathrm{m^3/s}$) to steady differential pressure $|\Delta P|$ ($\mathrm{Pa}$):

$$
|\Delta Q| = C_d \, A_{\mathrm{crack}} \, \sqrt{\frac{2\,|\Delta P|}{\rho}}.
$$

Squaring and solving explicitly for room differential pressure yields the **quadratic pressure-offset law**:

$$
|\Delta P| = \frac{1}{2}\rho\left(\frac{\Delta Q}{C_d \, A_{\mathrm{crack}}}\right)^2.
$$

Look closely at the inverse-square sensitivity to envelope crack area ($\Delta P \propto A_{\mathrm{crack}}^{-2}$) and quadratic sensitivity to airflow offset ($\Delta P \propto \Delta Q^2$):
- **Doubling the airflow offset** quadruples $\Delta P$, which can quickly push pressure above $35\text{ to }50\ \mathrm{Pa}$ where excessive force on a $2.0\ \mathrm{m^2}$ door ($F = \Delta P \cdot A_{\mathrm{door}} = 40 \times 2.0 = 80\ \mathrm{N}$ distributed, half at the latch!) makes doors difficult to open or prevents automatic closers from latching!
- **Doubling accidental leakage area** (for example, leaving a small $10\ \mathrm{cm} \times 15\ \mathrm{cm}$ cable penetration unsealed) cuts differential pressure by a factor of **four**—collapsing a healthy $16\ \mathrm{Pa}$ cascade down to an unstable $4\ \mathrm{Pa}$!

### 2. Multi-zone parallel crack summation

When a central pressurized cleanroom at gauge pressure $P_1$ borders $k$ adjacent spaces at pressures $P_{2,j}$ through individual crack areas $A_j$, steady mass balance requires the net supply-exhaust offset to equal the signed sum of all boundary flows:

$$
\Delta Q_1 = Q_{\mathrm{sup},1} - Q_{\mathrm{exh},1} = \sum_{j=1}^{k} \mathrm{sgn}(P_1 - P_{2,j})\,C_d A_j \sqrt{\frac{2|P_1 - P_{2,j}|}{\rho}}.
$$

Tight envelope sealing around walls, ceilings, and conduits drastically shrinks the required $\Delta Q$—and because every cubic meter of positive cleanroom offset must be supplied by conditioned outdoor make-up air, **airtight partitions directly cut HVAC energy consumption!**

### 3. Door-opening pressure collapse and thermal-buoyancy exchange

What happens the instant a technician opens an un-interlocked single door ($A_{\mathrm{door}} = 1.80\ \mathrm{m^2}$) from a cleanroom whose closed crack area was $A_{\mathrm{crack}} = 0.025\ \mathrm{m^2}$ holding $\Delta P = 16.5\ \mathrm{Pa}$ at fixed offset $\Delta Q = 0.080\ \mathrm{m^3/s}$? Because area expands by $72\times$, static pressure across the open doorway collapses by $72^2 = 5184\times$ down to $\Delta P_{\mathrm{open}} = 0.0032\ \mathrm{Pa}$—virtually zero! Meanwhile, average outward velocity across the open doorway drops to only $v_{\mathrm{out}} = 0.080 / 1.80 = 0.044\ \mathrm{m/s}$.

Now compare that tiny $0.044\ \mathrm{m/s}$ outward velocity against **two-way gravitational exchange flow** driven by even a slight temperature difference $\Delta T = |T_1 - T_2|$ between the room and corridor across doorway height $H_d$. Integrating the hydrostatic density difference over the upper and lower halves of the doorway gives the classic buoyancy-exchange velocity scale:

$$
v_{\mathrm{ex}} \approx \frac{1}{3}\sqrt{g H_d \frac{|\Delta T|}{T_{\mathrm{avg}}}}.
$$

For a standard $H_d = 2.1\ \mathrm{m}$ door and just $\Delta T = 2.0\ \mathrm{K}$ at $T_{\mathrm{avg}} = 295\ \mathrm{K}$, $v_{\mathrm{ex}} = \frac{1}{3}\sqrt{9.81(2.1)(2.0/295)} = 0.125\ \mathrm{m/s}$—nearly $3\times$ faster than the cleanroom offset velocity! Warmer air rushes out the top half of the doorway while dirty corridor air pours right back in along the floor! Only **interlocked double-door airlocks** (preventing both doors from opening simultaneously) or high-speed VAV makeup tracking prevent directional reversal during personnel entry.

## Fully worked example

Design a three-zone synthetic positive cleanroom cascade ($\rho = 1.20\ \mathrm{kg/m^3}$, $C_d = 0.61$): Core Room (Zone 1, target $+30.0\ \mathrm{Pa}$) connected only to Gowning Airlock (Zone 2, target $+15.0\ \mathrm{Pa}$) through closed door crack $A_{12} = 0.020\ \mathrm{m^2}$, which in turn opens to General Corridor (Zone 3, reference $0.0\ \mathrm{Pa}$) through closed door crack $A_{23} = 0.025\ \mathrm{m^2}$ (plus Zone 1 exterior wall crack $A_{10} = 0.005\ \mathrm{m^2}$ to ambient $0.0\ \mathrm{Pa}$).

1. **Required supply-exhaust offset for Zone 1 (Core Room at $+30.0\ \mathrm{Pa}$):**
   - Crack flow from Zone 1 to Zone 2 ($\Delta P_{12} = 30.0 - 15.0 = 15.0\ \mathrm{Pa}$):
     $$
     Q_{12} = 0.61(0.020)\sqrt{\frac{2(15.0)}{1.20}} = 0.0122 \times 5.000 = 0.0610\ \mathrm{m^3/s}.
     $$
   - Exterior leakage from Zone 1 to $0\ \mathrm{Pa}$ ($\Delta P_{10} = 30.0\ \mathrm{Pa}$):
     $$
     Q_{10} = 0.61(0.005)\sqrt{\frac{2(30.0)}{1.20}} = 0.00305 \times 7.0711 = 0.02157\ \mathrm{m^3/s}.
     $$
   - Total Zone 1 offset required: $\Delta Q_1 = Q_{12} + Q_{10} = 0.0610 + 0.02157 = 0.08257\ \mathrm{m^3/s}$ ($297.2\ \mathrm{m^3/h}$).

2. **Required mechanical offset for Zone 2 (Gowning Airlock at $+15.0\ \mathrm{Pa}$):**
   - Outflow from Zone 2 to Corridor ($\Delta P_{23} = 15.0\ \mathrm{Pa}$):
     $$
     Q_{23} = 0.61(0.025)\sqrt{\frac{2(15.0)}{1.20}} = 0.01525 \times 5.000 = 0.07625\ \mathrm{m^3/s}.
     $$
   - Because Zone 2 already *receives* $Q_{12} = 0.0610\ \mathrm{m^3/s}$ from Zone 1, its mechanical HVAC net offset need only supply the difference:
     $$
     \Delta Q_2 = Q_{23} - Q_{12} = 0.07625 - 0.0610 = 0.01525\ \mathrm{m^3/s}.
     $$

3. **Sensitivity check on a single-zone negative containment lab:** A synthetic containment lab has closed crack area $A_{\mathrm{crack}} = 0.030\ \mathrm{m^2}$ and exhausts $\Delta Q = -0.100\ \mathrm{m^3/s}$ more than it supplies. Its steady negative pressure is
   $$
   \Delta P = -\frac{1}{2}(1.20)\left(\frac{0.100}{0.61 \times 0.030}\right)^2 = -0.60 \times (5.4645)^2 = -17.92\ \mathrm{Pa}.
   $$
   If a maintenance contractor leaves an unsealed $0.015\ \mathrm{m^2}$ ceiling tile gap (raising $A_{\mathrm{crack}}$ to $0.045\ \mathrm{m^2}$, a $1.5\times$ increase), negative containment pressure plunges by $1.5^2 = 2.25\times$ to only $-7.96\ \mathrm{Pa}$!

## Regimes, failure modes, and commissioning boundaries

Steady orifice cascade equations fail or mislead when: (i) **fast door swings and walking wakes** pull $0.5\text{ to }1.5\ \mathrm{m^3}$ of air across a doorway in two seconds regardless of closed-door $\Delta P$; (ii) **elevator-shaft stack effect** in tall buildings shifts corridor reference pressure seasonally by $\pm 10\text{ to }\pm 20\ \mathrm{Pa}$, inverting fragile cascades unless pressure sensors reference a stable zone; (iii) **slow VAV damper actuators** lag sudden fume-hood sash openings, creating transient pressure reversals; and (iv) **very small gaps** exhibit laminar power-law exponents ($n \approx 0.65$) rather than pure $n = 0.50$ orifice scaling. All pressure-cascade designs here are synthetic educational exercises and do not constitute BSL-2/BSL-3 biosafety commissioning, ISO 14644 qualification, or PE mechanical design authorization.
