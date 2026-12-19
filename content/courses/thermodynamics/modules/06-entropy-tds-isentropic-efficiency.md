# Entropy Balances, T ds Relations, Isentropic Efficiencies, and Entropy Generation

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical turbomachinery, compressor, or plant operating claims.

## 1. The Increase of Entropy Principle and Entropy Balance

Applying the Clausius inequality to an internally irreversible process from state $1$ to state $2$ followed by an internally reversible return from $2$ to $1$ establishes that for any process:

$$\Delta S = S_2 - S_1 = \int_1^2 \frac{\delta Q}{T_b} + S_{\text{gen}}, \qquad S_{\text{gen}} \ge 0.$$

Here $S_{\text{gen}}$ is **entropy generation** within the chosen system boundary: $S_{\text{gen}} = 0$ for an internally reversible process, $S_{\text{gen}} > 0$ for any real irreversible process, and $S_{\text{gen}} < 0$ is physically impossible. Notice the crucial distinction: entropy of an open or non-adiabatic system *can* decrease ($\Delta S < 0$) when heat leaves the system ($Q < 0$), provided total entropy generation $S_{\text{gen}}$ (or $\Delta S_{\text{total}} = \Delta S_{\text{sys}} + \Delta S_{\text{surr}}$) remains non-negative! Only for an **adiabatic closed system** ($Q = 0$) or an **isolated system** does $\Delta S \ge 0$ hold unconditionally.

For an open **control volume**, mass streams carry entropy at rate $\dot{m} s$, yielding the general rate-form entropy balance:

$$\frac{\text{d}S_{\text{CV}}}{\text{d}t} = \sum_k \frac{\dot{Q}_k}{T_{b,k}} + \sum_{\text{in}} \dot{m}_i s_i - \sum_{\text{out}} \dot{m}_e s_e + \dot{S}_{\text{gen}}.$$

Under steady-flow operation ($\text{d}S_{\text{CV}}/\text{d}t = 0$) with a single stream and heat transfer $\dot{Q}_k$ at boundary temperatures $T_{b,k}$:

$$\dot{S}_{\text{gen}} = \dot{m}(s_e - s_i) - \sum_k \frac{\dot{Q}_k}{T_{b,k}} \ge 0.$$

In a steady adiabatic single-stream device ($\dot{Q}_k = 0$), $\dot{S}_{\text{gen}} = \dot{m}(s_e - s_i) \ge 0$, proving that specific entropy must satisfy $s_e \ge s_i$. An **isentropic process** ($s_e = s_i$) is simultaneously adiabatic and internally reversible.

## 2. The Gibbs (T ds) Relations and Ideal-Gas / Incompressible Entropy Changes

Combining the First and Second Laws for an internally reversible differential change in a simple compressible substance ($\delta Q_{\text{rev}} = T\,\text{d}S$, $\delta W_{\text{rev}} = P\,\text{d}V$) gives the two **Gibbs ($T\,\text{d}s$) equations**:

$$T\,\text{d}s = \text{d}u + P\,\text{d}v, \qquad T\,\text{d}s = \text{d}h - v\,\text{d}P.$$

Because both equations link state properties solely, they hold identically between *any* two equilibrium states regardless of whether the actual path is reversible or irreversible!

From the $T\,\text{d}s$ relations, two closed-form limits follow:
1. **Incompressible liquid or solid** ($\text{d}v = 0$, $\text{d}u = c\,\text{d}T$):
   $$s_2 - s_1 = c \ln\!\left(\frac{T_2}{T_1}\right) \quad \text{(constant } c\text{)}.$$
2. **Ideal gas** ($\text{d}u = c_v(T)\,\text{d}T$, $P/T = R_{\text{spec}}/v$, $\text{d}h = c_p(T)\,\text{d}T$, $v/T = R_{\text{spec}}/P$):
   $$s_2 - s_1 = \int_{T_1}^{T_2} c_v(T)\,\frac{\text{d}T}{T} + R_{\text{spec}} \ln\!\left(\frac{v_2}{v_1}\right) = \int_{T_1}^{T_2} c_p(T)\,\frac{\text{d}T}{T} - R_{\text{spec}} \ln\!\left(\frac{P_2}{P_1}\right).$$
   Under constant specific heats, setting $\Delta s = 0$ reproduces the **isentropic ideal-gas relations**:
   $$\frac{T_{2s}}{T_1} = \left(\frac{P_2}{P_1}\right)^{(k-1)/k} = \left(\frac{v_1}{v_{2s}}\right)^{k-1}, \qquad \frac{P_2}{P_1} = \left(\frac{v_1}{v_{2s}}\right)^k, \qquad k = \frac{c_p}{c_v}.$$
   When temperature varies widely, standard ideal-gas tables define $s^\circ(T) = \int_{T_{\text{ref}}}^T \frac{c_p(T')}{T'}\,\text{d}T'$ so $\Delta s = s^\circ(T_2) - s^\circ(T_1) - R_{\text{spec}} \ln(P_2/P_1)$, and isentropic pressure ratio relations use $P_{r}(T) = \exp(s^\circ(T)/R_{\text{spec}})$.

## 3. Isentropic Device Efficiencies

Real steady-flow turbines, compressors, pumps, and nozzles experience fluid friction, boundary-layer separation, and wake mixing, generating entropy ($s_2 > s_{2s}$ at the same exit pressure $P_2$). **Isentropic efficiency** benchmarks actual work or kinetic energy against an ideal isentropic device operating between the same inlet state $(P_1, T_1)$ and actual exit pressure $P_2$:
- **Turbine:** $\eta_T = \frac{w_a}{w_s} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \le 1$ (since actual work output is smaller than isentropic work).
- **Compressor or Pump:** $\eta_C = \frac{w_s}{w_a} = \frac{h_{2s} - h_1}{h_{2a} - h_1} \le 1$ (since actual required work input is larger than isentropic work).
- **Nozzle:** $\eta_N = \frac{V_{2a}^2 / 2}{V_{2s}^2 / 2} = \frac{h_1 - h_{2a}}{h_1 - h_{2s}} \le 1$ (neglecting inlet velocity $V_1$).

## 4. Worked Example: Synthetic Ideal-Gas Compressor Isentropic Efficiency and Entropy Generation

A steady adiabatic compressor compresses $\dot{m} = 1.50\text{ kg/s}$ of synthetic ideal gas `SynthGas-6` ($R_{\text{spec}} = 0.287\text{ kJ/(kg}\cdot\text{K)}$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$) from $P_1 = 100.0\text{ kPa}$, $T_1 = 300.0\text{ K}$ to $P_2 = 700.0\text{ kPa}$ with isentropic efficiency $\eta_C = 0.820$.

1. **Isentropic exit temperature:**
   $$T_{2s} = 300.0 \left(\frac{700.0}{100.0}\right)^{(1.400-1)/1.400} = 300.0 (7.00)^{0.28571} = 523.13\text{ K}.$$
2. **Actual exit temperature and shaft power input:**
   $$\eta_C = \frac{T_{2s} - T_1}{T_{2a} - T_1} \implies T_{2a} = 300.0 + \frac{523.13 - 300.0}{0.820} = 300.0 + 272.11 = 572.11\text{ K}.$$
   $$\dot{W}_{\text{in}} = \dot{m} c_p (T_{2a} - T_1) = 1.50 (1.005)(572.11 - 300.0) = 410.21\text{ kW}.$$
3. **Specific entropy change and entropy generation rate:**
   $$\Delta s = c_p \ln\!\left(\frac{T_{2a}}{T_1}\right) - R_{\text{spec}} \ln\!\left(\frac{P_2}{P_1}\right) = 1.005 \ln\!\left(\frac{572.11}{300.0}\right) - 0.287 \ln(7.00)$$
   $$= 0.64891 - 0.55848 = +0.09043\text{ kJ/(kg}\cdot\text{K)}.$$
   Since the compressor is adiabatic ($\dot{Q} = 0$), $\dot{S}_{\text{gen}} = \dot{m} \Delta s = 1.50 \times 0.09043 = 0.1356\text{ kW/K} > 0$.

## 5. Model Boundaries and Non-Operational Scope

Constant-specific-heat isentropic relations assume ideal-gas behavior and neglect variation of $c_p(T)$ across wide compression ratios; for real steam or refrigerants, always read $s_{2s} = s_1$ and $h_{2s}$ from property surfaces instead of using $(P_2/P_1)^{(k-1)/k}$. Furthermore, $\eta_C$ compares against an *adiabatic* reversible path, whereas cooled multi-stage compression aims at an isothermal path. All parameters above are synthetic teaching inputs with no compressor design or operational instructions.
