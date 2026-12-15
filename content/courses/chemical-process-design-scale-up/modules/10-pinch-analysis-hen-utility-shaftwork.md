**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Pinch analysis, HEN synthesis and utility shaft-work integration

## Learning objectives

- Formulate shifted temperature intervals and problem-table enthalpy cascades for a stated minimum approach $\Delta T_{\min}$.
- Recompute minimum hot and cold utility targets ($Q_{H,\min}, Q_{C,\min}$), pinch locations and Carnot/Rankine shaft-work coupling bounds.
- Evaluate HEN stream-count/CP rules above and below the pinch and missing fouling, control-bypass or utility-reliability evidence with HOLD.

## Shifted temperatures and the problem-table cascade

In Module 1, bounded heat recovery was evaluated using a single overall $\min(\text{hot}, \text{cold})$ accounting bound while noting that temperature feasibility remained unverified. Pinch analysis supplies the thermodynamic temperature check before any heat-exchanger network (HEN) is sketched. Given a declared minimum approach temperature $\Delta T_{\min}$ between hot and cold streams, each hot stream temperature is shifted downward by $\Delta T_{\min}/2$ ($T^* = T - \Delta T_{\min}/2$) and each cold stream temperature is shifted upward by $\Delta T_{\min}/2$ ($T^* = T + \Delta T_{\min}/2$). Within every shifted temperature interval $[T^*_{k}, T^*_{k+1}]$, hot streams can transfer heat to cold streams with at least $\Delta T_{\min}$ actual driving force.

Consider a synthetic two-stream example with $\Delta T_{\min} = 10$ K: hot stream H1 cools from $440$ K to $320$ K with heat-capacity flowrate $CP_H = 4.0$ kW/K (total hot duty $480$ kW), and cold stream C1 heats from $330$ K to $410$ K with $CP_C = 5.5$ kW/K (total cold duty $440$ kW). A naive overall balance might suggest $480 > 440$ kW means zero external heating is required. Shifting temperatures gives H1 on $[435, 315]$ K and C1 on $[335, 415]$ K, defining three intervals:

1. $[435, 415]$ K (H1 only): $\Delta H_1 = 4.0 \times 20 = +80$ kW surplus.
2. $[415, 335]$ K (H1 and C1): $\Delta H_2 = (4.0 - 5.5) \times 80 = -120$ kW deficit.
3. $[335, 315]$ K (H1 only): $\Delta H_3 = 4.0 \times 20 = +80$ kW surplus.

Cascading from zero hot utility yields cumulative residuals $0 \to +80 \to -40 \to +40$ kW. Because heat cannot flow uphill from cold intervals to hot intervals, the most negative cumulative deficit ($-40$ kW) establishes the minimum hot utility target $Q_{H,\min} = 40$ kW. Adding $40$ kW at the top shifts the cascade to $40 \to 120 \to 0 \to 80$ kW: the pinch occurs at shifted temperature $T^* = 335$ K (actual $340$ K hot / $330$ K cold), minimum cold utility is $Q_{C,\min} = 80$ kW, and maximum process-to-process heat recovery is $Q_{rec,\max} = 480 - 80 = 440 - 40 = 400$ kW. This targeting calculation is thermodynamic accounting only; it provides no exchanger surface area, pressure-drop allowance or mechanical TEMA rating.

## Pinch decomposition and stream-splitting rules

The pinch divides the heat-recovery problem into two thermodynamically independent regions: a heat-sink region above the pinch requiring external heating $Q_{H,\min}$ and a heat-source region below the pinch rejecting external cooling $Q_{C,\min}$. Three golden rules preserve minimum utility targets:

- **No heat transfer across the pinch:** transferring $Q_x$ kW from above the pinch to below the pinch increases both $Q_{H,\min}$ and $Q_{C,\min}$ by $Q_x$.
- **No external cooling above the pinch:** cooling a hot stream above the pinch wastes heat needed by the sink region.
- **No external heating below the pinch:** heating a cold stream below the pinch forces extra cold utility rejection.

At the pinch boundary itself, matching hot and cold streams requires strict feasibility checks. Above the pinch (where streams approach the pinch from higher temperature), every hot stream must have a cold match such that $N_H \le N_C$ and $CP_H \le CP_C$ for each match so the temperature difference never drops below $\Delta T_{\min}$. Below the pinch (where streams leave the pinch toward lower temperature), every cold stream must be matched with $N_C \le N_H$ and $CP_C \le CP_H$. Whenever stream counts or $CP$ ratios violate these inequalities, stream splitting is required before assigning conceptual matches.

## Utility placement and shaft-work integration

Industrial sites integrate process heating with steam headers, refrigeration cycles, heat pumps and Rankine cogeneration turbines. Placing a backpressure steam turbine across a process heat demand converts high-pressure boiler enthalpy drop into shaft or electrical power while exhausting latent heat above the pinch (where the process acts as a heat sink). By contrast, exhausting turbine steam below the pinch simply rejects heat into cooling water, yielding poor marginal fuel-to-power efficiency.

In a synthetic cogeneration accounting check, suppose $10.0$ kg/s of high-pressure generic utility steam expands from inlet enthalpy $3200$ kJ/kg to actual exhaust enthalpy $2750$ kJ/kg (versus an isentropic limit of $2600$ kJ/kg) with mechanical-electrical efficiency $\eta_m = 0.96$. Modeled shaft power is $W_{el} = \dot{m}(h_{in} - h_{out})\eta_m = 10.0(3200 - 2750)(0.96) = 4320$ kW. Using the actual enthalpy drop rather than the isentropic ideal drop prevents overstating shaft work by one third. Similarly, heat pumps and vapor recompression only save primary energy when lifted across the pinch; lifting heat entirely above or below the pinch wastes shaft work.

## Operability, fouling and HOLD boundaries

Maximum heat recovery often produces tightly coupled networks with narrow driving forces, bypass control loops and start-up sensitivity. If fouling factors, minimum turndown velocities, relief scenarios on blocked-in exchangers, or utility-header backup capacities are omitted from the evidence dossier, the HEN review remains **unresolved** and stays on **HOLD** at G1–G3. Never mistake a minimum-utility target or composite-curve diagram for a rated shell-and-tube or plate-frame exchanger specification.

Common mistakes include computing overall energy deficits instead of building the problem-table cascade, crossing the pinch with process or utility streams, neglecting $CP$ feasibility rules at the pinch, and substituting isentropic enthalpy drops for actual turbine shaft-work estimates.

## Scope and sources

Link-only references for this module are [U.S. Department of Energy — Process Heating Systems](https://www.energy.gov/eere/amo/process-heating) and [MIT OCW 10.490 Integrated Chemical Engineering I Projects](https://ocw.mit.edu/courses/10-490-integrated-chemical-engineering-i-fall-2006/pages/projects/). No third-party tool, proprietary pinch software, exchanger rating sheet or operating setpoint is imported. All streams, utilities and shaft-work numbers are synthetic teaching constructions; real HEN and utility integration requires qualified process, thermal-hydraulic, mechanical and safety reviewers against current authoritative standards.
