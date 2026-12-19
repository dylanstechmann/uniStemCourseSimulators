# Microgrid Dispatch, N-1 Autonomy, and Load-Shedding Ledgers

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Criticality Tiers and Islanded Power-Balance Framing

When a facility microgrid isolates from the external utility grid during a prolonged outage, local generation and energy storage must maintain instantaneous active and reactive power balance continuously without an infinite slack bus. Engineering dispatch models partition facility demand into strictly ranked criticality tiers:
- **Tier 1 (Critical, $P_{\text{crit}}$):** Life-safety ventilation, cold-chain containment, instrumentation servers, and emergency lighting.
- **Tier 2 (Essential / Deferrable, $P_{\text{def}}$):** Scheduled batch equipment, auxiliary pumps, and non-critical HVAC zones.
- **Tier 3 (Sheddable, $P_{\text{shed}}$):** Comfort loads, discretionary workshops, and non-urgent charging bays.

Surviving an islanded outage requires satisfying two distinct mathematical constraints simultaneously: **instantaneous power adequacy** ($\text{kW}$ and $\text{kVA}$) under component faults, and **integrated energy autonomy** ($\text{kWh}$) across dark or fuel-constrained intervals.

## 2. First-Principles Derivation

### 2.1 Multi-Stage Microgrid Energy-Balance Ledger and Cascaded Autonomy

Track chemical energy stored inside the battery bank $E(t)$ across discrete dispatch steps $k = 0, 1, \dots, K - 1$ of duration $\Delta t$. Define DC battery charging power entering the pack terminals as $P_{\text{chg},k} \ge 0$ and DC battery discharging power leaving the pack terminals as $P_{\text{dis},k} \ge 0$ (mutually exclusive: $P_{\text{chg},k} P_{\text{dis},k} = 0$). Because internal electrochemical losses reduce stored energy during charging by factor $\eta_{\text{chg}}$ and require extra internal chemical drawdown $P_{\text{dis},k}/\eta_{\text{dis}}$ during discharging, discrete energy conservation obeys:

$$E_{k+1} = E_k + \left(\eta_{\text{chg}} P_{\text{chg},k} - \frac{P_{\text{dis},k}}{\eta_{\text{dis}}}\right)\Delta t, \qquad E_{\min} \le E_k \le E_{\max}.$$

At the AC microgrid bus, power-electronic conversion efficiency $\eta_{\text{inv}}$ discounts DC discharge into AC bus injection $P_{\text{AC,dis},k} = \eta_{\text{inv}} P_{\text{dis},k}$, while AC-to-DC rectification efficiency $\eta_{\text{rec}}$ scales AC charging draw (for DC-coupled PV charging directly into the battery DC link, no rectifier stage intervenes so $\eta_{\text{rec}} = 1$). Enforcing AC bus balance at step $k$:

$$P_{\text{PV},k} + P_{\text{gen},k} + \eta_{\text{inv}} P_{\text{dis},k} - \frac{P_{\text{chg},k}}{\eta_{\text{rec}}} = P_{\text{served},k}.$$

Summing the battery conservation equation over an entire zero-generation outage starting at full state of charge ($E_0 = E_{\text{nom}}$) and ending at the depth-of-discharge floor ($E_{\min} = (1 - \text{DoD}_{\max})E_{\text{nom}}$) bounds total usable chemical drawdown to $\Delta E_{\text{chem}} = \text{DoD}_{\max}\, E_{\text{nom}}$. Passing $\Delta E_{\text{chem}}$ sequentially through electrochemical discharge efficiency $\eta_{\text{dis}}$ and inverter stage efficiency $\eta_{\text{inv}}$ proves the exact **usable AC storage energy** and **outage autonomy duration**:

$$E_{\text{usable}} = E_{\text{nom}} \cdot \text{DoD}_{\max} \cdot \eta_{\text{dis}} \cdot \eta_{\text{inv}}, \qquad t_{\text{aut}} = \frac{E_{\text{usable}}}{P_{\text{crit}} - P_{\text{firm}}} \quad (P_{\text{firm}} < P_{\text{crit}}).$$

Conversely, restoring the battery to its initial state of charge after serving nighttime AC energy $E_{\text{AC,served}} = P_{\text{crit}} t_{\text{night}}$ requires replacing the exact depleted chemical energy $E_{\text{chem,used}} = E_{\text{AC,served}} / (\eta_{\text{dis}}\eta_{\text{inv}})$ through charging efficiency $\eta_{\text{chg}}$:

$$E_{\text{in,req}} = \frac{E_{\text{AC,served}}}{\eta_{\text{RT}}}, \qquad \eta_{\text{RT,DC-AC}} = \eta_{\text{chg}}\,\eta_{\text{dis}}\,\eta_{\text{inv}} \quad (\text{or } \eta_{\text{rec}}\eta_{\text{chg}}\eta_{\text{dis}}\eta_{\text{inv}}\text{ if AC-coupled}).$$

Omitting cascaded losses or confusing nameplate $E_{\text{nom}}$ with usable AC energy overstates outage autonomy by $25\text{–}35\%$ and underestimates daytime PV recharge requirements by $15\text{–}25\%$.

### 2.2 $N-1$ Contingency Capacity Margin and Coupled Energy–Power Sizing

Under the deterministic **$N-1$ reliability criterion**, the microgrid must serve $100\%$ of Tier-1 critical load even after its single largest dispatchable generator, inverter, or battery block suffers a forced outage. For $M$ parallel dispatchable blocks with individual ratings $P_{\text{cap},1}, \dots, P_{\text{cap},M}$:

$$P_{\text{avail}, N-1} = \left(\sum_{k=1}^{M} P_{\text{cap},k}\right) - \max_{1 \le k \le M} P_{\text{cap},k} \ge P_{\text{crit}} + R_{\text{spin}},$$

where $R_{\text{spin}} \ge \Delta P_{\text{PV,step}}$ is spinning headroom reserved for sudden cloud-induced PV ramps. For $M$ identical units of total capacity $P_{\text{tot}}$, $N-1$ retains fraction $(M - 1)/M$: sizing $M = 2$ large blocks strands $50\%$ redundancy, whereas $M = 4$ modular blocks retains $75\%$ capacity under single-unit loss. Simultaneously, inverter apparent-power rating $S_{\text{inv,rated}}$ couples active dispatch to reactive voltage support:

$$|Q_{\text{inv}}| \le Q_{\text{inv,max}} = \sqrt{S_{\text{inv,rated}}^2 - P_{\text{inv}}^2}.$$

Finally, combining outage energy duration $t_{\text{req}}$ with maximum allowable discharge rate $C_{\max}$ proves the coupled **energy-limited versus power-limited** nameplate storage floor:

$$E_{\text{nom}} \ge \max\!\left(\frac{P_{\text{crit}}\, t_{\text{req}}}{\text{DoD}_{\max}\,\eta_{\text{dis}}\,\eta_{\text{inv}}},\;\; \frac{P_{\text{peak}}}{C_{\max}\,\eta_{\text{dis}}\,\eta_{\text{inv}}}\right).$$

### 2.3 Optimal Priority Load-Shedding Threshold

When total connected demand $P_{\text{total}} = P_1 + P_2 + P_3$ exceeds surviving $N-1$ capacity $P_{\text{avail}, N-1}$ by deficit $\Delta P_{\text{def}} = \max(0, P_{\text{total}} - P_{\text{avail}, N-1})$, choose tier curtailments $(s_1, s_2, s_3)$ minimizing priority-weighted unserved power:

$$\min_{s_1, s_2, s_3} \;\; w_1 s_1 + w_2 s_2 + w_3 s_3 \qquad \text{subject to}\quad s_1 + s_2 + s_3 \ge \Delta P_{\text{def}}, \quad 0 \le s_j \le P_j,$$

with strictly ordered criticality weights $w_1 \gg w_2 > w_3 > 0$. Forming the Lagrangian $\mathcal{L} = \sum_j (w_j - \lambda + \mu_j^+ - \mu_j^-) s_j + \lambda \Delta P_{\text{def}} - \sum_j \mu_j^+ P_j$ shows that the Karush–Kuhn–Tucker (KKT) optimality condition selects the lowest marginal shadow penalty first: any active variable with $w_j < \lambda$ must saturate at its upper bound $s_j = P_j$ before any higher-weight tier becomes nonzero. Thus the unique optimal shedding policy is the exact greedy piecewise threshold:

$$s_3^* = \min(\Delta P_{\text{def}},\, P_3), \qquad s_2^* = \min\left(\max(0,\, \Delta P_{\text{def}} - P_3),\, P_2\right), \qquad s_1^* = 0 \;\; (\text{whenever } P_{\text{avail}, N-1} \ge P_1).$$

## 3. Quantitative Scaling & Regime Comparison

| Microgrid Dispatch Regime | Limiting Constraint | Usable Energy / Power Factor | Spinning Reserve Need | Engineering Risk if Unmodeled |
| --- | --- | --- | --- | --- |
| Grid-tied normal operation | Utility tie ampacity & PF | External grid supplies slack | Utility frequency inertia | Overstating islanding capability |
| Islanded sunny midday | Inverter kVA & PV ramp | High PV surplus; battery charging | $R_{\text{spin}} \ge \Delta P_{\text{PV,step}}$ | Cloud ramp collapses bus frequency |
| Islanded dark outage ($N$) | $E_{\text{usable}} / P_{\text{crit}}$ | $\text{DoD}_{\max}\eta_{\text{dis}}\eta_{\text{inv}} \approx 0.68\text{–}0.75$ | Covers load steps | Nameplate optimism overstates $t_{\text{aut}}$ by $\sim 30\%$ |
| Islanded $N-1$ contingency | $\sum P_{\text{cap}} - \max P_{\text{cap}}$ | Modular $(M-1)/M$ power retention | Tier-3 fast shed buffer | Stranded Tier-1 load if $M$ too small |
| Hybrid CHP / firm-gen bridge | $E_{\text{usable}} / (P_{\text{crit}} - P_{\text{firm}})$ | Extends $t_{\text{aut}}$ hyperbolically | Fuel & prime-mover ramp | Fuel depletion or thermal-dump limit |

## 4. Worked Example: Autonomy and Contingency Shedding (`SynthMicro-9`)

Consider synthetic facility microgrid `SynthMicro-9` equipped with three identical $80.0\text{ kW}$ inverter-storage blocks ($240.0\text{ kW}$ total nominal capacity, $E_{\text{nom}} = 1800\text{ kWh}$ combined, $\text{DoD}_{\max} = 0.800$, $\eta_{\text{dis}} = 0.950$, $\eta_{\text{inv}} = 0.940$). Facility loads comprise Tier-1 $P_{\text{crit}} = 50.0\text{ kW}$, Tier-2 $P_{\text{def}} = 65.0\text{ kW}$, and Tier-3 $P_{\text{shed}} = 75.0\text{ kW}$ ($190.0\text{ kW}$ total).

1. **$N-1$ capacity and optimal load-shedding threshold:** Losing one $80.0\text{ kW}$ block leaves $P_{\text{avail}, N-1} = 160.0\text{ kW}$. Deficit is $\Delta P_{\text{def}} = 190.0 - 160.0 = 30.0\text{ kW}$, so the KKT greedy threshold sheds $s_3^* = 30.0\text{ kW}$ of Tier 3 and $s_2^* = 0$; dropping all $75.0\text{ kW}$ of Tier 3 lowers demand to $115.0\text{ kW}$, leaving $45.0\text{ kW}$ of spinning headroom.
2. **Post-fault usable AC energy and critical-only autonomy:** If one entire $600\text{ kWh}$ rack is lost in the $N-1$ event, remaining $E_{\text{nom}, N-1} = 1200\text{ kWh}$ yields:
   $$E_{\text{usable}} = 1200 \times 0.800 \times 0.950 \times 0.940 = 857.28\text{ kWh}, \qquad t_{\text{aut}} = \frac{857.28}{50.0} = 17.15\text{ h}.$$
3. **Recharge ledger check:** Serving $50.0\text{ kW}$ for $12.0\text{ h}$ ($600.0\text{ kWh}$ AC) with DC-coupled PV charging at $\eta_{\text{chg}} = 0.930$ requires $600.0 / (0.930 \times 0.950 \times 0.940) = 722.46\text{ kWh}$ of PV DC harvest just to restore starting SoC.

## 5. Model Breakdown & Engineering Confounders

- **Part-load inverter efficiency droop:** Treating $\eta_{\text{inv}}$ as constant breaks down below $10\text{–}15\%$ rated inverter load, where fixed standby tare power ($0.5\text{–}1.5\%$ of rated kVA) pulls conversion efficiency down sharply during low-load overnight autonomy.
- **Cold-load pickup and motor starting inrush:** Re-energizing HVAC compressors, pumps, and transformer cores after an outage draws $3\text{–}6\times$ steady current for cycles to seconds, easily tripping current-limited inverters even when steady-state kW balance looks feasible.
- **Stochastic irradiance and multi-day cloud persistence:** Single-day deterministic energy ledgers omit multi-day low-solar streaks; realistic autonomy budgeting requires joint weather persistence modeling and reserve fuel logistics.
- **Auxiliary parasitic loads (BMS & thermal HVAC):** Battery container chillers/heaters and switchgear controls consume continuous auxiliary power that reduces net usable energy during extreme ambient temperatures.

All microgrid capacities and priority tiers are synthetic teaching models; this reading provides no utility tariff optimization, commercial market advice, electrical licensing claim, or energized islanding SOP.
