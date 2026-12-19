# Microgrid Dispatch, N-1 Autonomy, and Load-Shedding Ledgers

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Criticality Tiers and Islanded Power-Balance Constraints

When a facility microgrid disconnects from the utility grid during an external outage, local generation and energy storage must satisfy instantaneous active and reactive power balances continuously without relying on an external slack bus. Loads are partitioned into ranked priority tiers:
- **Tier 1 (Critical):** Life-safety ventilation, cold-chain containment, instrumentation servers, and emergency lighting ($P_{\text{crit}}$).
- **Tier 2 (Essential/Deferrable):** Scheduled batch equipment, auxiliary pumps, and non-critical HVAC zones ($P_{\text{def}}$).
- **Tier 3 (Sheddable):** Comfort loads, charging bays, and discretionary workshops ($P_{\text{shed}}$).

Under **$N-1$ contingency adequacy**, the microgrid must serve $100\%$ of Tier-1 critical load even after the single largest dispatchable generator, inverter, or battery bank experiences a forced outage:

$$P_{\text{avail}, N-1} = \left(\sum_{k=1}^{M} P_{\text{cap},k}\right) - \max_k P_{\text{cap},k} \ge P_{\text{crit}}.$$

If total connected demand $P_{\text{total}} = P_{\text{crit}} + P_{\text{def}} + P_{\text{shed}}$ exceeds $P_{\text{avail}, N-1}$, an automated or scripted load-shedding ledger drops Tier 3 first and Tier 2 second so minimum shed power is $\Delta P_{\text{shed}} = \max(0, P_{\text{total}} - P_{\text{avail}, N-1})$.

## 2. Usable Energy Storage and Outage Autonomy Budgeting

Power capacity ($\text{kW}$) ensures instantaneous equilibrium, whereas energy capacity ($\text{kWh}$) governs how long the islanded facility survives a dark or fuel-constrained outage. Starting from nameplate battery bank energy $E_{\text{nom}}$, usable AC energy delivered at the microgrid bus is discounted sequentially by allowable depth of discharge ($\text{DoD}_{\max}$), electrochemical discharge efficiency ($\eta_{\text{dis}}$), and inverter stage efficiency ($\eta_{\text{inv}}$):

$$E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}} \cdot \eta_{\text{inv}} \quad [\text{kWh}].$$

When zero firm renewable or fuel generation is available (e.g., worst-case nighttime outage with zero PV output), islanded critical-load autonomy duration is:

$$t_{\text{aut}} = \frac{E_{\text{usable}}}{P_{\text{crit}}} \quad [\text{h}].$$

If a firm continuous generator supplies $P_{\text{firm}} < P_{\text{crit}}$, storage bridges the net deficit $P_{\text{crit}} - P_{\text{firm}}$, extending autonomy to $E_{\text{usable}} / (P_{\text{crit}} - P_{\text{firm}})$. Notice the danger of double-counting or omitting conversion losses: treating nameplate $E_{\text{nom}}$ as $100\%$ usable AC energy overstates outage survival time by $25\text{–}35\%$.

## 3. Multi-Period Dispatch Ledger and Spinning Reserve

Over discrete time steps $\Delta t$ (e.g., $1\text{ h}$ intervals), microgrid state-of-charge evolves conservatively as:

$$E(t + \Delta t) = E(t) + \left(\eta_{\text{chg}} P_{\text{chg}}(t) - \frac{P_{\text{dis}}(t)}{\eta_{\text{dis}}}\right)\Delta t,$$

subject to $E_{\min} \le E(t) \le E_{\max}$ and inverter apparent-power headroom $\sqrt{P_{\text{inv}}^2 + Q_{\text{inv}}^2} \le S_{\text{inv,rated}}$. Because PV output fluctuates over sub-minute cloud ramps, dispatchable units must retain **spinning reserve** $R_{\text{spin}} \ge \Delta P_{\text{PV,step}}$ so sudden irradiance drops do not collapse bus frequency before Tier-3 loads shed.

## 4. Worked Example: Autonomy and Contingency Shedding (`SynthMicro-9`)

Consider synthetic facility microgrid `SynthMicro-9` equipped with three identical $80.0\text{ kW}$ inverter-storage blocks ($240.0\text{ kW}$ total nominal capacity, $E_{\text{nom}} = 1800\text{ kWh}$ combined, $\text{DoD}_{\max} = 0.800$, $\eta_{\text{dis}} = 0.950$, $\eta_{\text{inv}} = 0.940$). Facility loads comprise Tier-1 $P_{\text{crit}} = 50.0\text{ kW}$, Tier-2 $P_{\text{def}} = 65.0\text{ kW}$, and Tier-3 $P_{\text{shed}} = 75.0\text{ kW}$ ($190.0\text{ kW}$ total).

1. **$N-1$ capacity and load-shedding requirement:** Losing one $80.0\text{ kW}$ block leaves $P_{\text{avail}, N-1} = 160.0\text{ kW}$. Since $160.0\text{ kW} < 190.0\text{ kW}$, at least $30.0\text{ kW}$ of Tier-3 load must be shed immediately; shedding all $75.0\text{ kW}$ of Tier 3 lowers demand to $115.0\text{ kW}$, leaving $45.0\text{ kW}$ of spinning headroom.
2. **Usable AC energy and critical-only autonomy (assuming all 3 battery racks remain electrically bused or $1200\text{ kWh}$ remains under single-block loss):**
   If one entire $600\text{ kWh}$ rack is lost in the $N-1$ event, remaining $E_{\text{nom}, N-1} = 1200\text{ kWh}$ yields:
   $$E_{\text{usable}} = 1200 \times 0.800 \times 0.950 \times 0.940 = 857.28\text{ kWh}, \qquad t_{\text{aut}} = \frac{857.28}{50.0} = 17.15\text{ h}.$$

## 5. Modeling Assumptions and Non-Operational Boundaries

Energy-ledger dispatch treats efficiency parameters as load-independent constants, omits transformer magnetizing inrush during black-start restoration, and excludes cold-load pickup multipliers. All microgrid capacities and priority tiers are synthetic teaching models; this reading provides no utility tariff optimization, commercial market advice, or energized islanding SOP.
