# Gas Power Cycles: Otto, Diesel, and Brayton with Regeneration, Intercooling, and Reheat

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no engine calibration, combustor tuning, or gas-turbine operation claims.

## 1. Air-Standard Assumptions for Gas Power Cycles

Internal-combustion reciprocating engines and gas turbines operate as open systems that induct air, burn fuel, and exhaust combustion gases. To isolate cycle thermodynamics analytically, **air-standard assumptions** replace open combustion with a closed cycle of a fixed mass of ideal air undergoing **internally reversible** processes where combustion is modeled as external heat addition and exhaust is modeled as heat rejection to ambient:
- **Cold-air-standard assumptions** further assume constant specific heats evaluated at ambient $300\text{ K}$ ($c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $c_v = 0.718\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$).

Two key performance metrics characterize gas cycles alongside thermal efficiency $\eta_{\text{th}}$: **mean effective pressure** $\text{MEP} = w_{\text{net}} / (v_{\max} - v_{\min})$ (for reciprocating cycles) and **back-work ratio** $\text{BWR} = w_{\text{comp}} / w_{\text{turb}}$ (for Brayton cycles, typically $40\text{–}60\%$ because compressing a gas requires far more work than pumping an incompressible liquid).

## 2. Ideal Otto and Diesel Cycles

The **ideal Otto cycle** models spark-ignition reciprocating cycles via four closed internally reversible steps: (1→2) isentropic compression through **compression ratio** $r = V_1/V_2$, (2→3) constant-volume heat addition $q_{\text{in}} = c_v(T_3 - T_2)$, (3→4) isentropic expansion, and (4→1) constant-volume heat rejection $q_{\text{out}} = c_v(T_4 - T_1)$. Under cold-air-standard assumptions:

$$\eta_{\text{th,Otto}} = 1 - \frac{1}{r^{k-1}}.$$

Thermal efficiency rises monotonically with compression ratio $r$ and specific heat ratio $k$, bounded in real spark-ignition engines by autoignition (knock) limits on $T_2$.

The **ideal Diesel cycle** models compression-ignition engines by replacing constant-volume combustion with **constant-pressure** heat addition (2→3), parameterized by the **cutoff ratio** $r_c = V_3 / V_2 = T_3 / T_2$:

$$\eta_{\text{th,Diesel}} = 1 - \frac{1}{r^{k-1}} \left[\frac{r_c^k - 1}{k(r_c - 1)}\right].$$

Observe the bracketed factor carefully: for every $r_c > 1$, $\frac{r_c^k - 1}{k(r_c - 1)} > 1$, so at the *same* compression ratio $r$, $\eta_{\text{th,Otto}} > \eta_{\text{th,Diesel}}$. Why do compression-ignition engines still achieve higher practical efficiency? Because compressing air alone without premixed fuel avoids knock and allows much higher $r$ ($14\text{–}22$ vs. $8\text{–}11$). As $r_c \to 1$, the Diesel expression recovers the Otto efficiency.

## 3. Ideal and Modified Brayton Gas-Turbine Cycles

The **ideal Brayton cycle** executes four steady-flow steps across pressure ratio $r_p = P_2 / P_1$: (1→2) isentropic compressor, (2→3) isobaric heat addition ($q_{\text{in}} = c_p(T_3 - T_2)$), (3→4) isentropic turbine, and (4→1) isobaric heat rejection. Under cold-air-standard assumptions:

$$\eta_{\text{th,Brayton}} = 1 - \frac{1}{r_p^{(k-1)/k}}.$$

Notice two critical limits:
1. At fixed turbine inlet temperature $T_3$ and compressor inlet $T_1$, **maximum net specific work** $w_{\text{net}}$ occurs at the intermediate pressure ratio where $T_2 = T_4$, namely $r_{p,\text{opt}} = (T_3 / T_1)^{k/[2(k-1)]}$, whereas $\eta_{\text{th}}$ keeps rising with $r_p$ until $T_2 \to T_3$ (where $w_{\text{net}} \to 0$).
2. **Actual Brayton irreversibilities** ($\eta_C < 1, \eta_T < 1$) sharply penalize $w_{\text{net}}$ because of the high back-work ratio; below a minimum turbine/compressor efficiency threshold, net cycle work drops to zero!

Three modifications improve Brayton efficiency and specific work:
- **Regeneration (recuperation):** When turbine exhaust $T_4$ exceeds compressor exit $T_2$ ($T_4 > T_2$, typically at low-to-moderate $r_p$), a counterflow regenerator with effectiveness $\epsilon = \frac{h_5 - h_2}{h_4 - h_2}$ preheats compressed air before the combustor, lowering $q_{\text{in}} = c_p(T_3 - T_5)$. If $T_2 > T_4$ (very high $r_p$), a regenerator actually cools the compressor discharge and *hurts* efficiency!
- **Multi-stage compression with intercooling:** Splitting compression across $\sqrt{r_p}$ stages and cooling back to $T_1$ between stages reduces total compressor work (because $v\,\text{d}P$ work scales with temperature), raising $w_{\text{net}}$ while *lowering* $T_2$ (which lowers $\eta_{\text{th}}$ unless paired with regeneration!).
- **Multi-stage expansion with reheat:** Splitting turbine expansion and reheating back to $T_3$ boosts turbine work and exhaust temperature $T_4$, likewise pairing synergistically with regeneration.

## 4. Worked Example: Actual Regenerative Brayton Cycle (`SynthBrayton-9`)

A cold-air-standard gas turbine ($c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$) operates between $T_1 = 300.0\text{ K}$ ($P_1 = 100.0\text{ kPa}$) and $T_3 = 1350.0\text{ K}$ with pressure ratio $r_p = 8.00$. Component isentropic efficiencies are $\eta_C = 0.850$ and $\eta_T = 0.880$, and a regenerator has effectiveness $\epsilon = 0.780$.

1. **Compressor exit ($T_{2a}$):**
   $$T_{2s} = 300.0 (8.00)^{0.28571} = 543.43\text{ K}, \qquad T_{2a} = 300.0 + \frac{543.43 - 300.0}{0.850} = 586.39\text{ K}.$$
2. **Turbine exit ($T_{4a}$):**
   $$T_{4s} = 1350.0 (8.00)^{-0.28571} = 745.26\text{ K}, \qquad T_{4a} = 1350.0 - 0.880(1350.0 - 745.26) = 817.83\text{ K}.$$
   Since $T_{4a} = 817.83\text{ K} > 586.39\text{ K} = T_{2a}$, regeneration is thermodynamically valid!
3. **Regenerator air exit ($T_5$):**
   $$T_5 = T_{2a} + \epsilon (T_{4a} - T_{2a}) = 586.39 + 0.780(817.83 - 586.39) = 766.91\text{ K}.$$
4. **Work, back-work ratio, heat input, and thermal efficiency:**
   $$w_c = 1.005(586.39 - 300.0) = 287.82\text{ kJ/kg}, \qquad w_t = 1.005(1350.0 - 817.83) = 534.83\text{ kJ/kg}.$$
   $$w_{\text{net}} = 534.83 - 287.82 = 247.01\text{ kJ/kg}, \qquad \text{BWR} = \frac{287.82}{534.83} = 0.5382 \text{ (53.82\%)}.$$
   $$q_{\text{in}} = 1.005(1350.0 - 766.91) = 586.01\text{ kJ/kg}, \qquad \eta_{\text{th}} = \frac{247.01}{586.01} = 0.4215 \text{ (42.15\%)}.$$
   (Without regeneration, $q_{\text{in}} = 1.005(1350.0 - 586.39) = 767.43\text{ kJ/kg}$ and $\eta_{\text{th}} = 32.19\%$.)

## 5. Model Boundaries and Non-Operational Scope

Air-standard cycles neglect fuel mass addition, variable combustion-product specific heats, combustor pressure drops, and turbine-blade cooling bleed flows. Real gas turbines also face surge/choke aerodynamic limits not captured by 0D cycle points. All parameters above are synthetic teaching inputs; no engine timing, fuel injection, or turbomachinery operating procedure is provided.
