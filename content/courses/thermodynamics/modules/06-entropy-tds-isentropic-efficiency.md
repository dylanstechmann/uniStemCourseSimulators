# Entropy Balances, T ds Relations, Isentropic Efficiencies, and Entropy Generation

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical turbomachinery, compressor, or plant operating claims.

## 1. The Increase of Entropy Principle and Entropy Balance

Applying the Clausius inequality to an internally irreversible process from state $1$ to state $2$ followed by an internally reversible return from $2$ to $1$ establishes that for any process:

$$\Delta S = S_2 - S_1 = \int_1^2 \frac{\delta Q}{T_b} + S_{\text{gen}}, \qquad S_{\text{gen}} \ge 0.$$

Here $S_{\text{gen}}$ is **entropy generation** within the chosen system boundary: $S_{\text{gen}} = 0$ for an internally reversible process, $S_{\text{gen}} > 0$ for any real irreversible process, and $S_{\text{gen}} < 0$ is physically impossible. Notice the crucial distinction: entropy of an open or non-adiabatic system *can* decrease ($\Delta S < 0$) when heat leaves the system ($Q < 0$), provided total entropy generation $S_{\text{gen}}$ (or $\Delta S_{\text{total}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}}$) remains non-negative. Only for an **adiabatic closed system** ($Q = 0$) or an **isolated system** does $\Delta S \ge 0$ hold unconditionally.

For an open **control volume**, mass streams carry entropy at rate $\dot{m} s$, yielding the general rate-form entropy balance:

$$\frac{\text{d}S_{\text{CV}}}{\text{d}t} = \sum_k \frac{\dot{Q}_k}{T_{b,k}} + \sum_{\text{in}} \dot{m}_i s_i - \sum_{\text{out}} \dot{m}_e s_e + \dot{S}_{\text{gen}}.$$

Under steady-flow operation ($\text{d}S_{\text{CV}}/\text{d}t = 0$) with a single stream and heat transfer $\dot{Q}_k$ at boundary temperatures $T_{b,k}$:

$$\dot{S}_{\text{gen}} = \dot{m}\,(s_e - s_i) - \sum_k \frac{\dot{Q}_k}{T_{b,k}} \ge 0.$$

In a steady adiabatic single-stream device ($\dot{Q}_k = 0$), $\dot{S}_{\text{gen}} = \dot{m}(s_e - s_i) \ge 0$, proving that specific entropy must satisfy $s_e \ge s_i$. An **isentropic process** ($s_e = s_i$) is simultaneously adiabatic and internally reversible.

## 2. Isentropic Device Efficiencies

Real steady-flow turbines, compressors, pumps, and nozzles experience fluid friction, boundary-layer separation, and wake mixing, generating entropy ($s_2 > s_{2s}$ at the same exit pressure $P_2$). **Isentropic efficiency** benchmarks actual work or kinetic energy against an ideal isentropic device operating between the same inlet state $(P_1, T_1)$ and actual exit pressure $P_2$:
- **Turbine:** $\eta_T = \frac{w_a}{w_s} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \le 1$ (actual work output is smaller than isentropic work).
- **Compressor or Pump:** $\eta_C = \frac{w_s}{w_a} = \frac{h_{2s} - h_1}{h_{2a} - h_1} \le 1$ (actual required work input is larger than isentropic work).
- **Nozzle:** $\eta_N = \frac{V_{2a}^2 / 2}{V_{2s}^2 / 2} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \le 1$ (neglecting inlet velocity $V_1$).

## 3. First-Principles Derivation

### A. Gibbs $T\,\text{d}s$ Identities and Path Independence

Consider an infinitesimal internally reversible change of a stationary simple compressible closed system ($m = 1\text{ kg}$). The First Law reads $\delta q_{\text{rev}} - \delta w_{\text{rev}} = \text{d}u$. Substituting the reversible heat definition $\delta q_{\text{rev}} = T\,\text{d}s$ and quasi-equilibrium boundary work $\delta w_{\text{rev}} = P\,\text{d}v$ yields the **first Gibbs ($T\,\text{d}s$) equation**:

$$T\,\text{d}s = \text{d}u + P\,\text{d}v.$$

Now differentiate the exact state definition of specific enthalpy $h \equiv u + P v$, giving $\text{d}h = \text{d}u + P\,\text{d}v + v\,\text{d}P$. Substituting $\text{d}u + P\,\text{d}v = T\,\text{d}s$ produces the **second Gibbs ($T\,\text{d}s$) equation**:

$$T\,\text{d}s = \text{d}h - v\,\text{d}P.$$

Even though reversible transfers were used during derivation, every symbol remaining in both Gibbs equations ($T, s, u, h, P, v$) is a pure thermodynamic **state property**. Consequently, both $T\,\text{d}s$ identities hold identically between *any* two neighboring equilibrium states regardless of whether the actual path connecting them is reversible or severely irreversible (such as turbulent mixing or throttling).

### B. Ideal-Gas and Incompressible Entropy Change Integrals

For an **incompressible liquid or solid** ($\text{d}v = 0$, $\text{d}u = c(T)\,\text{d}T$), the first Gibbs equation simplifies directly to $\text{d}s = c(T)\,\frac{\text{d}T}{T}$, integrating at constant $c$ to $s_2 - s_1 = c \ln(T_2 / T_1)$.

For an **ideal gas**, substituting $\text{d}u = c_v(T)\,\text{d}T$ and $P / T = R_{\text{spec}} / v$ into the first $T\,\text{d}s$ equation—and $\text{d}h = c_p(T)\,\text{d}T$ and $v / T = R_{\text{spec}} / P$ into the second—yields the two exact ideal-gas entropy integrals:

$$s_2 - s_1 = \int_{T_1}^{T_2} c_v(T)\,\frac{\text{d}T}{T} + R_{\text{spec}} \ln\!\left(\frac{v_2}{v_1}\right) = \int_{T_1}^{T_2} c_p(T)\,\frac{\text{d}T}{T} - R_{\text{spec}} \ln\!\left(\frac{P_2}{P_1}\right).$$

Under constant specific heats, setting $\Delta s = 0$ and applying Mayer's relation $R_{\text{spec}} / c_p = (k - 1)/k$ and $R_{\text{spec}} / c_v = k - 1$ immediately proves the **isentropic ideal-gas power laws**:

$$\ln\!\left(\frac{T_{2s}}{T_1}\right) = \frac{k - 1}{k}\ln\!\left(\frac{P_2}{P_1}\right) \implies \frac{T_{2s}}{T_1} = \left(\frac{P_2}{P_1}\right)^{(k - 1)/k} = \left(\frac{v_1}{v_{2s}}\right)^{k - 1}, \qquad \frac{P_2}{P_1} = \left(\frac{v_1}{v_{2s}}\right)^k.$$

Moreover, comparing an actual adiabatic compression or expansion $(P_1, T_1) \to (P_2, T_{2a})$ against its isentropic counterpart $(P_1, T_1) \to (P_2, T_{2s})$ at identical pressure ratio $r_p = P_2 / P_1$ cancels the pressure logarithm completely! Because $c_p \ln(T_{2s}/T_1) = R_{\text{spec}} \ln(P_2/P_1)$, subtracting gives a compact exact entropy-generation law for constant-$c_p$ ideal-gas turbomachines:

$$\Delta s = c_p \ln\!\left(\frac{T_{2a}}{T_1}\right) - R_{\text{spec}} \ln\!\left(\frac{P_2}{P_1}\right) = c_p \ln\!\left(\frac{T_{2a}}{T_{2s}}\right) \ge 0.$$

Since both turbines ($T_{2a} > T_{2s}$) and compressors ($T_{2a} > T_{2s}$) exit hotter than their isentropic ideals, $\ln(T_{2a}/T_{2s}) > 0$ enforces $\dot{S}_{\text{gen}} = \dot{m} c_p \ln(T_{2a}/T_{2s}) > 0$ universally. When $c_p(T)$ varies strongly, tabulated $s^\circ(T) = \int_{T_{\text{ref}}}^T \frac{c_p(T')}{T'}\,\text{d}T'$ replaces $c_p \ln(T_2/T_1)$ and relative pressure $P_r^{\circ}(T) = \exp(s^\circ(T)/R_{\text{spec}})$ governs isentropic states.

### C. Polytropic (Small-Stage) vs. Overall Isentropic Efficiency in Compressors and Turbines

Why does a multi-stage compressor suffer declining overall isentropic efficiency $\eta_C$ as pressure ratio $r_p$ grows even when every individual blade stage maintains constant aerodynamic quality? Model an infinitesimal stage across pressure rise $\text{d}P$ using constant **polytropic (small-stage) efficiency** $\eta_{p,c}$ for a compressor or $\eta_{p,t}$ for a turbine, where $\text{d}h_s = v\,\text{d}P$ (from $T\,\text{d}s = 0$):
- **Compressor stage:** $\eta_{p,c} \equiv \frac{\text{d}h_s}{\text{d}h} = \frac{v\,\text{d}P}{c_p\,\text{d}T} = \frac{R_{\text{spec}} T\,\text{d}P / P}{c_p\,\text{d}T} \implies \frac{\text{d}T}{T} = \frac{k - 1}{k\,\eta_{p,c}}\,\frac{\text{d}P}{P}$. Integrating from $P_1$ to $P_2 = r_p P_1$ gives:
  $$\frac{T_{2a}}{T_1} = r_p^{(k - 1)/(k\,\eta_{p,c})} \implies \eta_C = \frac{r_p^{(k - 1)/k} - 1}{r_p^{(k - 1)/(k\,\eta_{p,c})} - 1} < \eta_{p,c} \quad (r_p > 1).$$
  Friction heating in early stages raises gas specific volume $v = R_{\text{spec}} T / P$ entering downstream stages, forcing downstream stages to perform *extra* $\int v\,\text{d}P$ work (**preheat penalty**), making $\eta_C < \eta_{p,c}$.
- **Turbine stage:** $\eta_{p,t} \equiv \frac{\text{d}h}{\text{d}h_s} = \frac{c_p\,\text{d}T}{v\,\text{d}P} \implies \frac{\text{d}T}{T} = \eta_{p,t}\frac{k - 1}{k}\,\frac{\text{d}P}{P}$. Integrating across expansion ratio $P_1/P_2 = r_p$ gives:
  $$\frac{T_{2a}}{T_1} = r_p^{-\eta_{p,t}(k - 1)/k} \implies \eta_T = \frac{1 - r_p^{-\eta_{p,t}(k - 1)/k}}{1 - r_p^{-(k - 1)/k}} > \eta_{p,t} \quad (r_p > 1).$$
  Conversely, upstream turbine friction warms gas entering downstream stages, allowing downstream stages to partially recover that heat as extra work (**reheat recovery factor**), making $\eta_T > \eta_{p,t}$!

## Quantitative Scaling & Regime Comparison

| Process / Turbomachine Regime | Entropy Change Relation | Efficiency Scaling vs. $r_p$ | Sign of $\dot{S}_{\text{gen}}$ | Physical Effect of Diverging Isobars on $T\text{-}s$ |
| --- | --- | --- | --- | --- |
| Incompressible liquid pump | $\Delta s = c \ln(T_2/T_1)$ | $\eta_P \approx v_f \Delta P / \Delta h_a$ | $> 0$ (viscous heating) | Negligible volume expansion; tiny $\Delta T$ |
| Ideal-gas compressor ($r_p > 1$) | $\Delta s = c_p \ln(T_{2a}/T_{2s})$ | $\eta_C < \eta_{p,c}$; drops with $r_p$ | $> 0$ (adiabatic) | Diverging isobars amplify work (preheat penalty) |
| Ideal-gas turbine ($r_p > 1$) | $\Delta s = c_p \ln(T_{2a}/T_{2s})$ | $\eta_T > \eta_{p,t}$; rises with $r_p$ | $> 0$ (adiabatic) | Diverging isobars partially recover upstream loss |
| Non-adiabatic cooled compressor | $\dot{S}_{\text{gen}} = \dot{m}\Delta s - \dot{Q}_{\text{CV}}/T_b$ | $\Delta s$ can be $< 0$ if cooled strongly | $\ge 0$ always | Heat removal lowers $\int v\,\text{d}P$ work toward isothermal |
| Adiabatic nozzle ($\eta_N < 1$) | $\Delta s = c_p \ln(T_{2a}/T_{2s})$ | $V_{2a} = \sqrt{\eta_N}\,V_{2s}$ | $> 0$ (wall shear/shocks) | Stagnation pressure drops ($P_{02} < P_{01}$) |

## 4. Worked Example: Synthetic Ideal-Gas Compressor Isentropic Efficiency and Entropy Generation

A steady adiabatic compressor compresses $\dot{m} = 1.50\text{ kg/s}$ of synthetic ideal gas `SynthGas-6` ($R_{\text{spec}} = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$) from $P_1 = 100.0\text{ kPa}$, $T_1 = 300.0\text{ K}$ to $P_2 = 700.0\text{ kPa}$ with isentropic efficiency $\eta_C = 0.820$.

1. **Isentropic exit temperature:**
   $$T_{2s} = 300.0 \left(\frac{700.0}{100.0}\right)^{(1.400-1)/1.400} = 300.0\,(7.00)^{0.28571} = 523.13\text{ K}.$$
2. **Actual exit temperature and shaft power input:**
   $$\eta_C = \frac{T_{2s} - T_1}{T_{2a} - T_1} \implies T_{2a} = 300.0 + \frac{523.13 - 300.0}{0.820} = 300.0 + 272.11 = 572.11\text{ K}.$$
   $$\dot{W}_{\text{in}} = \dot{m} c_p (T_{2a} - T_1) = 1.50 (1.005)(572.11 - 300.0) = 410.21\text{ kW}.$$
3. **Specific entropy change, compact cross-check, and polytropic efficiency:**
   $$\Delta s = c_p \ln\!\left(\frac{T_{2a}}{T_1}\right) - R_{\text{spec}} \ln\!\left(\frac{P_2}{P_1}\right) = 1.005 \ln\!\left(\frac{572.11}{300.0}\right) - 0.287 \ln(7.00) = 0.64891 - 0.55848 = +0.09043\text{ kJ/(kg}\cdot\text{K)}.$$
   Cross-checking via the compact isentropic-reference identity gives $1.005 \ln(572.11 / 523.13) = +0.08995\text{ kJ/(kg}\cdot\text{K)}$ (the $0.5\%$ difference reflects $R_{\text{spec}}/c_p = 0.28557$ vs $2/7 = 0.28571$). Since the compressor is adiabatic, $\dot{S}_{\text{gen}} = \dot{m} \Delta s = 1.50 \times 0.09043 = 0.1356\text{ kW/K} > 0$. Solving $T_{2a}/T_1 = r_p^{(k-1)/(k\eta_{p,c})}$ reveals an implied small-stage polytropic efficiency $\eta_{p,c} = \frac{0.28571 \ln(7.00)}{\ln(572.11/300.0)} = 0.861 > 0.820 = \eta_C$, illustrating the preheat penalty directly.

## 5. Model Breakdown & Engineering Confounders

Entropy and isentropic-efficiency calculations misdiagnose thermal hardware under four common confounders:
1. **Using ideal-gas power laws on real vapors:** Applying $(P_2/P_1)^{(k-1)/k}$ to wet steam or dense refrigerants produces severe errors; real fluids must locate $h_{2s}$ along $s(P_2, h_{2s}) = s_1$ on property surfaces or via departure functions.
2. **Non-adiabatic bias in apparent $\eta_C$ and $\eta_T$:** Casing heat rejection cools a compressor discharge, lowering $T_{2a}$ and making adiabatic $\eta_C = (T_{2s}-T_1)/(T_{2a}-T_1)$ appear artificially inflated (even $>1$!) unless $\dot{Q}_{\text{CV}}/T_b$ is explicitly entered in both energy and entropy balances.
3. **Confusing adiabatic-isentropic vs. isothermal benchmarks:** Isentropic efficiency benchmarks against a reversible *adiabatic* path; intercooled multi-stage compressors can require *less* shaft work than a single-stage isentropic compressor, requiring an isothermal reference instead.
4. **Variable $c_p(T)$ across high pressure ratios:** Ignoring vibrational heat-capacity growth from $300\text{ K}$ to $900\text{ K}$ skews both $T_{2s}$ and $\dot{S}_{\text{gen}}$ by several percent.

All parameters above are synthetic teaching inputs with no compressor design or operational instructions.
