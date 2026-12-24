# Modular Low-Cost Lab Clean-Enclosures, Fan-Filter Units & Dehumidification Energy Budgets

## Learning aims

Full-scale architectural cleanrooms with raised perforated floors, dedicated air-handling chases, and $40\text{ to }60\ \mathrm{h^{-1}}$ whole-room HEPA circulation require massive capital outlay and continuous megawatt-scale electricity. Yet in academic research labs, prototyping makerspaces, and small-batch optics or microfluidic assembly benches, only a few cubic meters surrounding the workbench truly require ultra-clean, low-humidity air. Separating clean **mini-environments** (modular softwall or acrylic clean enclosures powered by ceiling **Fan-Filter Units, FFUs**) from a moderately conditioned surrounding laboratory achieves dramatic reductions in airflow, fan heat, dehumidification load, and operating cost. This module derives mini-environment volume scaling, FFU sizing and motor heat gain balances, enclosure moisture ingress and **Specific Moisture Extraction Rate (SMER)** dehumidification power budgets, and synthetic unitless-currency ($\mathrm{CU}$) break-even economic audits.

## Mini-environment isolation and FFU heat-gain physics

Recall from Module 9 that reaching a target particle recovery half-time $t_{1/2} = (\ln 2) / (\mathrm{ACH}\,\eta)$ requires total HEPA supply airflow proportional directly to controlled enclosure volume $V$:

$$
Q_{\mathrm{req}} = \frac{\mathrm{ACH} \cdot V}{3600}.
$$

Shrinking the ultra-clean controlled volume from an entire $V_{\mathrm{room}} = 120\ \mathrm{m^3}$ laboratory ($40\ \mathrm{m^2}$ floor $\times 3.0\ \mathrm{m}$ ceiling) down to a $V_{\mathrm{mod}} = 12\ \mathrm{m^3}$ modular clean enclosure ($2.5\ \mathrm{m} \times 2.0\ \mathrm{m} \times 2.4\ \mathrm{m}$) cuts the required HEPA airflow at identical $\mathrm{ACH}$ by a factor of **$10\times$**! Even better, because the operator stands outside a clean bench or spends far less time shedding particles inside a compact hood, internal generation rate $G$ drops simultaneously while local velocity rises.

Modular clean enclosures typically mount self-contained **Fan-Filter Units (FFUs)**—each pairing an electronically commutated (EC) brushless motor, backward-curved impeller, and H14 HEPA filter in a standardized $0.6\ \mathrm{m} \times 1.2\ \mathrm{m}$ ceiling cassette delivering nominal flow $Q_{\mathrm{unit}}$ (e.g., $0.20\text{ to }0.30\ \mathrm{m^3/s}$) at electrical draw $P_{\mathrm{unit}}$ (e.g., $80\text{ to }150\ \mathrm{W}$). The integer count of FFUs needed to meet target supply flow $Q_{\mathrm{req}}$ is

$$
N_{\mathrm{FFU}} = \left\lceil \frac{Q_{\mathrm{req}}}{Q_{\mathrm{unit}}} \right\rceil.
$$

Because every watt of FFU motor electricity dissipates inside the clean enclosure airstream, the steady sensible heat load entering the enclosure equals the sum of FFU motor heat and internal bench equipment heat $\dot{Q}_{\mathrm{equip}}$:

$$
\dot{Q}_{\mathrm{sens,enc}} = N_{\mathrm{FFU}}\,P_{\mathrm{unit}} + \dot{Q}_{\mathrm{equip}}.
$$

If the modular enclosure draws conditioned air from the surrounding host lab at temperature $T_{\mathrm{lab}}$ and exhausts warm air out under the perimeter softwall curtain at airflow $Q_{\mathrm{cool}} = N_{\mathrm{FFU}} Q_{\mathrm{unit}}$ (single-pass open-bottom hood), the steady air temperature rise across the enclosure is

$$
\Delta T_{\mathrm{enc}} = \frac{N_{\mathrm{FFU}}\,P_{\mathrm{unit}} + \dot{Q}_{\mathrm{equip}}}{\rho \, c_{p,a} \, Q_{\mathrm{cool}}}.
$$

In a closed recirculating modular cleanroom, however, $\dot{Q}_{\mathrm{sens,enc}}$ accumulates inside the loop unless removed by a dedicated sensible cooling coil or chilled-water heat exchanger—an easily overlooked thermal runaway trap when students seal softwall curtains tightly without accounting for FFU motor heat!

## Derivation: enclosure moisture mass balance, dehumidifier SMER, and synthetic payback

### 1. Steady enclosure moisture ingress budget

Humidity-sensitive workflows (such as lithium-salt assembly, hygroscopic optics, or dry-powder weighing) require maintaining a low indoor humidity ratio $W_{\mathrm{enc}}$ below surrounding host-lab humidity $W_{\mathrm{lab}}$. Total moisture mass ingress $\dot{m}_{w,\mathrm{tot}}$ ($\mathrm{kg/h}$) sums three distinct pathways:
1. **Make-up / infiltration air ingress:** $\dot{m}_{w,\mathrm{inf}} = 3600\,\rho\,Q_{\mathrm{inf}}\,(W_{\mathrm{lab}} - W_{\mathrm{enc}})$ (with $W$ in $\mathrm{kg/kg}$);
2. **Occupant perspiration/respiration:** $\dot{m}_{w,\mathrm{occ}} = N_{\mathrm{occ}}\,\dot{m}_{w,\mathrm{person}}$ (typically $0.05\text{ to }0.10\ \mathrm{kg/h}$ per lightly active gowned worker);
3. **Envelope vapor permeation through panels or seams:** $\dot{m}_{w,\mathrm{perm}} = 3600\,M_p\,A_{\mathrm{surf}}\,\Delta p_v$, where $M_p$ is permeance ($\mathrm{kg/(m^2\cdot s\cdot Pa)}$).

Thus total required dehumidification capacity is

$$
\dot{m}_{w,\mathrm{tot}} = \dot{m}_{w,\mathrm{inf}} + \dot{m}_{w,\mathrm{occ}} + \dot{m}_{w,\mathrm{perm}}.
$$

### 2. Specific Moisture Extraction Rate (SMER) and dehumidification power

Dehumidifiers are benchmarked by their **Specific Moisture Extraction Rate** ($\mathrm{SMER}$, in $\mathrm{kg_w/(kW\cdot h)}$), defined as kilograms of water vapor removed per kilowatt-hour of electrical input energy:

$$
\mathrm{SMER} = \frac{\dot{m}_{w,\mathrm{tot}}}{P_{\mathrm{dehum,kW}}} \implies P_{\mathrm{dehum,kW}} = \frac{\dot{m}_{w,\mathrm{tot}}}{\mathrm{SMER}}.
$$

Compare the two primary dehumidification technologies:
- **Vapor-compression refrigerant dehumidifier:** High efficiency ($\mathrm{SMER} \approx 1.5\text{ to }2.5\ \mathrm{kg/(kW\cdot h)}$) at moderate room dew points ($T_{\mathrm{dp}} \ge 10\ ^\circ\mathrm{C}$), but loses efficiency sharply below $T_{\mathrm{dp}} \approx 5\ ^\circ\mathrm{C}$ as evaporator coils frost over! Note also that a standalone portable dehumidifier inside the enclosure rejects *both* its electrical input power and the latent heat of condensation ($\dot{m}_{w,\mathrm{tot}} h_{fg}$) right back into the room as sensible heat!
- **Desiccant rotor dehumidifier:** Uses a silica-gel or molecular-sieve wheel regenerated by thermal heat ($80\text{ to }140\ ^\circ\mathrm{C}$); operates smoothly down to ultra-low dew points ($T_{\mathrm{dp}} = -40\ ^\circ\mathrm{C}$) without frosting, at lower effective $\mathrm{SMER} \approx 0.5\text{ to }0.9\ \mathrm{kg/(kW\cdot h)}$.

### 3. Annualized synthetic operating cost and simple break-even payback

Using synthetic unitless currency ($\mathrm{CU}$) at synthetic electricity price $p_e$ ($\mathrm{CU/(kW\cdot h)}$) over $\tau_{\mathrm{yr}}$ annual operating hours, total annual electrical operating cost is $C_{\mathrm{op}} = p_e \, P_{\mathrm{tot,kW}} \, \tau_{\mathrm{yr}}$. Comparing a modular clean enclosure (capital $K_{\mathrm{mod}}$, annual operating cost $C_{\mathrm{op,mod}}$) against a full-room cleanroom retrofit (capital $K_{\mathrm{full}}$, annual operating cost $C_{\mathrm{op,full}}$), or evaluating an energy-saving upgrade of incremental capital $\Delta K$ saving $\Delta C_{\mathrm{op}}$ per year, defines simple payback period (years):

$$
t_{\mathrm{pb}} = \frac{\Delta K}{\Delta C_{\mathrm{op}}}.
$$

## Fully worked example

Compare a synthetic full-room cleanroom ($V_{\mathrm{full}} = 120\ \mathrm{m^3}$) against a modular clean enclosure ($V_{\mathrm{mod}} = 15.0\ \mathrm{m^3}$, $2.5\ \mathrm{m} \times 2.5\ \mathrm{m} \times 2.4\ \mathrm{m}$), both targeting $\mathrm{ACH} = 48.0\ \mathrm{h^{-1}}$ using modular EC FFUs ($Q_{\mathrm{unit}} = 0.20\ \mathrm{m^3/s}$, $P_{\mathrm{unit}} = 110\ \mathrm{W}$ each), running $\tau_{\mathrm{yr}} = 8000\ \mathrm{h/yr}$ at synthetic electricity price $p_e = 0.15\ \mathrm{CU/(kW\cdot h)}$. Inside the modular enclosure, bench instruments dissipate $\dot{Q}_{\mathrm{equip}} = 450\ \mathrm{W}$, host lab air enters at $T_{\mathrm{lab}} = 22.0\ ^\circ\mathrm{C}$, $W_{\mathrm{lab}} = 10.0\ \mathrm{g/kg}$, enclosure target humidity is $W_{\mathrm{enc}} = 6.0\ \mathrm{g/kg}$, make-up/infiltration flow is $Q_{\mathrm{inf}} = 0.040\ \mathrm{m^3/s}$ ($\rho = 1.20\ \mathrm{kg/m^3}$), one gowned operator adds $0.070\ \mathrm{kg/h}$, permeation adds $0.020\ \mathrm{kg/h}$, and a refrigerant dehumidifier operates at $\mathrm{SMER} = 1.80\ \mathrm{kg/(kW\cdot h)}$.

1. **FFU count and fan power scaling (modular vs. full room):**
   - Modular enclosure required airflow: $Q_{\mathrm{mod}} = 48.0 \times 15.0 / 3600 = 0.200\ \mathrm{m^3/s} \implies N_{\mathrm{FFU,mod}} = \lceil 0.200 / 0.20 \rceil = 1\ \text{unit}$, drawing $P_{\mathrm{FFU,mod}} = 110\ \mathrm{W}$ ($0.110\ \mathrm{kW}$).
   - Full $120\ \mathrm{m^3}$ room required airflow: $Q_{\mathrm{full}} = 48.0 \times 120.0 / 3600 = 1.600\ \mathrm{m^3/s} \implies N_{\mathrm{FFU,full}} = 8\ \text{units}$, drawing $P_{\mathrm{FFU,full}} = 880\ \mathrm{W}$ ($0.880\ \mathrm{kW}$) — an **$8.0\times$ reduction** in FFU electricity (plus $8\times$ lower HEPA filter replacement cost!).

2. **Open-bottom enclosure sensible temperature rise:**
   $$
   \Delta T_{\mathrm{enc}} = \frac{110 + 450}{1.20 \times 1006 \times 0.200} = \frac{560}{241.44} = 2.32\ \mathrm{K} \implies T_{\mathrm{enc}} = 24.32\ ^\circ\mathrm{C}.
   $$
   Adding a second FFU ($Q = 0.400\ \mathrm{m^3/s}$, $P_{\mathrm{FFU}} = 220\ \mathrm{W}$) doubles clean ACH to $96\ \mathrm{h^{-1}}$ while cutting temperature rise to $670 / 482.88 = 1.39\ \mathrm{K}$.

3. **Moisture balance and dehumidifier electrical draw:**
   - Infiltration moisture load: $\dot{m}_{w,\mathrm{inf}} = 3600(1.20)(0.040)(0.010 - 0.006) = 0.6912\ \mathrm{kg/h}$.
   - Total moisture load: $\dot{m}_{w,\mathrm{tot}} = 0.6912 + 0.070 + 0.020 = 0.7812\ \mathrm{kg/h}$.
   - Dehumidifier electrical power:
     $$
     P_{\mathrm{dehum}} = \frac{0.7812}{1.80} = 0.4340\ \mathrm{kW} = 434.0\ \mathrm{W}.
     $$
   Notice that even in a compact $15\ \mathrm{m^3}$ enclosure, dehumidification consumes nearly $4\times$ more electricity than the HEPA FFU—and $88.5\%$ of the moisture load comes from make-up air infiltration ($0.6912\ \mathrm{kg/h}$), proving that tightening enclosure seams delivers immediate dehumidification savings!

4. **Annual synthetic FFU energy cost savings and upgrade payback:**
   - Annual FFU cost savings (modular vs. full room): $(0.880 - 0.110) \times 8000 \times 0.15 = 924.0\ \mathrm{CU/yr}$.
   - If tightening enclosure seams costs $\Delta K = 360\ \mathrm{CU}$ and halves dehumidifier power (saving $0.217\ \mathrm{kW} \times 8000 \times 0.15 = 260.4\ \mathrm{CU/yr}$), simple payback is $t_{\mathrm{pb}} = 360 / 260.4 = 1.38\ \mathrm{yr}$.

## Regimes, pitfalls, and scope boundaries

Modular clean enclosures have clear engineering limits: (i) **softwall curtain gap fluttering** disrupts positive pressurization whenever host-lab doors slam; (ii) **closed-loop heat buildup** rapidly overheats sealed enclosures if standalone dehumidifiers dump latent heat of condensation plus compressor watts directly into the workspace; (iii) **electromagnetic and acoustic noise** from inexpensive AC-motor FFUs can disrupt sensitive microscopes or balances unless EC motors and vibration isolators are used; and (iv) **hazardous aerosols or flammable vapors** must NEVER be placed inside positive-pressure clean benches that blow air outward toward the operator's face! All cost units ($\mathrm{CU}$) and sizing numbers here are synthetic educational models and do not constitute vendor quotes, cleanroom ISO certification, or laboratory safety approvals.
