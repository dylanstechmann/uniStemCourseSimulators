# Coupled Microgrid Sizing and Energy-Loss Trade-Off Synthesis

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Voltage-Level Scaling and Annual Feeder Loss Coupling

Architectural decisions in facility power systems rarely optimize a single equation in isolation; changing nominal distribution voltage, inverter DC-to-AC ratio, or battery energy-to-power ratio shifts coupled losses, fault levels, and outage resilience simultaneously.

Consider upgrading a facility campus backbone from voltage $V_1$ to $V_2$ while serving fixed load $(P, Q)$ over identical conductor resistance $R$. Because three-phase ohmic loss scales inversely with voltage squared ($P_{\text{loss}} = (P^2 + Q^2)R / V_{\text{LL}}^2$), the loss-scaling ratio is:

$$\frac{P_{\text{loss},2}}{P_{\text{loss},1}} = \left(\frac{V_1}{V_2}\right)^2.$$

Stepping from $4.16\text{ kV}$ to $12.47\text{ kV}$ ($3\times$ voltage) cuts $I^2 R$ distribution losses by a factor of $9$ (to $11.1\%$) and cuts percent voltage drop by the same factor—or permits smaller conductor cross-section at fixed loss. Over an $8760\text{ h}$ synthetic year with peak power loss $P_{\text{loss,peak}}$ and dimensionless **loss load factor** $\text{LLF} = \langle I^2(t) \rangle / I_{\text{peak}}^2 \in (0, 1]$, annual energy dissipated in feeder resistance is:

$$E_{\text{loss,yr}} = P_{\text{loss,peak}} \cdot \text{LLF} \cdot 8760 \quad [\text{kWh/yr}].$$

Note that $\text{LLF}$ is generally smaller than the ordinary linear load factor $\text{LF} = \langle I(t) \rangle / I_{\text{peak}}$ because squaring variable load peaks weights high-demand hours disproportionately ($\text{LF}^2 \le \text{LLF} \le \text{LF}$).

## 2. Inverter DC-to-AC Ratio and Battery E/P Decoupling

In PV-plus-storage designs, the **DC-to-AC sizing ratio** $R_{\text{DC/AC}} = P_{\text{PV,STC}} / P_{\text{inv,AC}}$ commonly sits between $1.10$ and $1.35$. Raising $R_{\text{DC/AC}}$ above $1.00$ increases morning/afternoon energy harvest and inverter utilization during partial-irradiance hours, at the cost of peak-noon clipping whenever available DC power exceeds $P_{\text{inv,AC}} / \eta_{\text{inv}}$ (unless excess DC power charges a DC-coupled battery bank directly before inversion).

Simultaneously, battery sizing separates energy capacity $E_{\text{nom}}$ (set by critical-load outage duration $t_{\text{aut}}$) from power rating $P_{\text{inv}}$ (set by peak instantaneous critical load plus motor-starting surge and $N-1$ contingency headroom). High energy-to-power ($E/P$) ratios (e.g., $8\text{–}24\text{ h}$ duration) lower operating C-rate, reducing internal $I^2 R_{\text{int}}$ heating and raising discharge efficiency $\eta_{\text{dis}}$, whereas low $E/P$ ($1\text{–}2\text{ h}$) stresses thermal and voltage margins.

## 3. Worked Example: Voltage Upgrade and Coupled Sizing (`SynthSite-14`)

Consider synthetic facility feeder `SynthSite-14` serving $P = 2.40\text{ MW}$, $Q = 0.90\text{ Mvar}$ over $R = 0.800\ \Omega$ per phase, with $\text{LLF} = 0.420$ and critical outage load $P_{\text{crit}} = 120.0\text{ kW}$ for $24.0\text{ h}$ ($\text{DoD}_{\max} = 0.80$, $\eta_{\text{dis}} = 0.95$, $\eta_{\text{inv}} = 0.95$).

1. **Line current and peak loss at $V_1 = 4.16\text{ kV}$ vs. $V_2 = 12.47\text{ kV}$:**
   Apparent power is $|S| = \sqrt{2.40^2 + 0.90^2} = 2.5632\text{ MVA}$. At $4.16\text{ kV}$, $I_{L,1} = 2563.2 / (\sqrt{3}\times 4.16) = 355.74\text{ A}$ and $P_{\text{loss},1} = (2.40^2 + 0.90^2)/4.16^2 \times 0.800 \times 1000 = 303.72\text{ kW}$. Upgrading to $12.47\text{ kV}$ scales losses by $(4.16/12.47)^2 = 0.11129$, cutting peak loss to $33.80\text{ kW}$—a peak reduction of $269.92\text{ kW}$.
2. **Annual ohmic energy saved:**
   $$\Delta E_{\text{loss,yr}} = 269.92 \times 0.420 \times 8760 / 1000 = 993.09\text{ MWh/yr}.$$
3. **Required battery nameplate energy for 24 h autonomy:**
   $$E_{\text{nom}} = \frac{120.0 \times 24.0}{0.80 \times 0.95 \times 0.95} = 3988.9\text{ kWh}.$$

## 4. Modeling Assumptions and Non-Operational Boundaries

Coupled trade-off bounds ignore conductor insulation voltage-class clearances, switchgear footprint constraints, stochastic outage durations, and capital/tariff economics. All values are synthetic teaching data with no commercial financial advice, utility planning authorization, or engineering sign-off.
