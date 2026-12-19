# Steady-Flow Control-Volume First Law: Nozzles, Turbines, Compressors, Throttling, and Heat Exchangers

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical turbomachinery, valve, or process-plant operating claims.

## 1. Conservation of Mass and Energy for Open Control Volumes

Steady-operating devices—turbines, compressors, nozzles, diffusers, heat exchangers, and throttling valves—are modeled as **control volumes** crossed by continuous inlet ($i$) and exit ($e$) streams. **Mass conservation** states:

$$\frac{\text{d}m_{\text{CV}}}{\text{d}t} = \sum_{\text{in}} \dot{m}_i - \sum_{\text{out}} \dot{m}_e, \qquad \dot{m} = \rho A V = \frac{A V}{v}.$$

Under **steady flow**, $\text{d}m_{\text{CV}}/\text{d}t = 0$ and $\text{d}E_{\text{CV}}/\text{d}t = 0$. Pushing fluid across control surfaces requires **flow work** $P v$, which merges with internal energy $u$ into specific **enthalpy** $h = u + P v$, yielding the **steady-flow energy equation (SFEE)**:

$$\dot{Q}_{\text{CV}} - \dot{W}_{\text{CV}} = \sum_{\text{out}} \dot{m}_e \left(h_e + \frac{V_e^2}{2} + g z_e\right) - \sum_{\text{in}} \dot{m}_i \left(h_i + \frac{V_i^2}{2} + g z_i\right).$$

Here $\dot{Q}_{\text{CV}}$ is net heat rate into the CV and $\dot{W}_{\text{CV}}$ is net shaft/electrical power delivered by the CV. When $h$ is in $\text{kJ/kg}$, divide $\frac{1}{2}V^2$ (in $\text{m}^2/\text{s}^2 = \text{J/kg}$) by $1000$ before adding.

## 2. Canonical Steady-Flow Engineering Devices

Dominant-term scaling reduces the SFEE for four canonical classes:
1. **Nozzles and Diffusers** ($\dot{W}_{\text{CV}} = 0$, $\dot{Q} \approx 0$, $\Delta z \approx 0$): $h_i + V_i^2/2 = h_e + V_e^2/2 \implies V_e = \sqrt{V_i^2 + 2(h_i - h_e)}$. Nozzles accelerate flow ($V_e > V_i$); diffusers decelerate flow to recover pressure ($h_e > h_i$).
2. **Turbines, Compressors, and Pumps** ($\Delta ke \approx \Delta pe \approx 0$): an adiabatic turbine produces $\dot{W}_t = \dot{m}(h_1 - h_2) > 0$; a compressor or pump consumes $\dot{W}_{\text{in}} = \dot{m}(h_2 - h_1) > 0$.
3. **Throttling Valves** ($\dot{W}_{\text{CV}} = 0$, $\dot{Q} \approx 0$, $\Delta ke \approx 0$): isenthalpic expansion $h_2 = h_1$.
4. **Heat Exchangers and Mixing Chambers** ($\dot{W}_{\text{CV}} = 0$): insulated non-mixing exchangers equate $\dot{m}_{\text{hot}}(h_{h,\text{in}} - h_{h,\text{out}}) = \dot{m}_{\text{cold}}(h_{c,\text{out}} - h_{c,\text{in}})$; open mixing chambers satisfy $\dot{m}_3 = \dot{m}_1 + \dot{m}_2$ and $\dot{m}_3 h_3 = \dot{m}_1 h_1 + \dot{m}_2 h_2$.

## 3. First-Principles Derivation

### A. Reynolds Transport Theorem Specialization to the SFEE

Start from the closed-system First Law $\frac{\text{d}E_{\text{sys}}}{\text{d}t} = \dot{Q}_{\text{CV}} - \dot{W}_{\text{total}}$ and apply the **Reynolds Transport Theorem (RTT)** to total energy $E$ ($e = u + \frac{1}{2}V^2 + g z$):

$$\frac{\text{d}E_{\text{sys}}}{\text{d}t} = \frac{\text{d}}{\text{d}t} \int_{\text{CV}} \rho e\,\text{d}\mathcal{V} + \int_{\text{CS}} \rho e\,(\mathbf{V}_r \cdot \hat{\mathbf{n}})\,\text{d}A,$$

where $\mathbf{V}_r$ is fluid velocity relative to the control surface (CS) and $\hat{\mathbf{n}}$ is the outward normal. Split total boundary work rate into shaft/electrical/boundary work $\dot{W}_{\text{CV}}$ plus normal-pressure **flow work** across open ports:

$$\dot{W}_{\text{total}} = \dot{W}_{\text{CV}} + \dot{W}_{\text{flow}}, \qquad \dot{W}_{\text{flow}} = \int_{\text{CS}} P\,(\mathbf{V}_r \cdot \hat{\mathbf{n}})\,\text{d}A = \int_{\text{CS}} \rho (P v)\,(\mathbf{V}_r \cdot \hat{\mathbf{n}})\,\text{d}A.$$

Moving $\dot{W}_{\text{flow}}$ to the right-hand side merges $P v$ with $u$ inside the flux integral ($e + P v = h + \frac{1}{2}V^2 + g z$):

$$\dot{Q}_{\text{CV}} - \dot{W}_{\text{CV}} = \frac{\text{d}}{\text{d}t} \int_{\text{CV}} \rho e\,\text{d}\mathcal{V} + \int_{\text{CS}} \rho \left(h + \frac{V^2}{2} + g z\right)\,(\mathbf{V}_r \cdot \hat{\mathbf{n}})\,\text{d}A.$$

Setting the unsteady storage integral to zero and evaluating uniform 1D inlets ($\mathbf{V}_r \cdot \hat{\mathbf{n}} < 0$) and exits ($\mathbf{V}_r \cdot \hat{\mathbf{n}} > 0$) yields the SFEE directly, proving why enthalpy—rather than internal energy—governs open-flow energy transport.

### B. Isentropic Nozzle Velocity and the Choking Mach Limit

In a steady adiabatic zero-work nozzle ($\Delta z = 0$), **stagnation enthalpy** $h_0 \equiv h + \frac{1}{2}V^2$ is invariant. For a constant-$c_p$ ideal gas ($c_p = \frac{k R_{\text{spec}}}{k - 1}$, sound speed $c = \sqrt{k R_{\text{spec}} T}$, Mach number $M = V/c$):

$$c_p T_0 = c_p T + \frac{V^2}{2} \implies \frac{T_0}{T} = 1 + \frac{k - 1}{2}\,\frac{V^2}{k R_{\text{spec}} T} = 1 + \frac{k - 1}{2}\,M^2.$$

For isentropic flow, $P_0 / P = (T_0 / T)^{k/(k - 1)}$. Taking logarithmic differentials of steady continuity ($\rho A V = \text{const}$), Euler momentum ($\text{d}P = -\rho V\,\text{d}V$), and isentropic compressibility ($\text{d}P/\text{d}\rho = c^2$):

$$\frac{\text{d}\rho}{\rho} + \frac{\text{d}A}{A} + \frac{\text{d}V}{V} = 0, \qquad \frac{\text{d}\rho}{\rho} = -\frac{V\,\text{d}V}{c^2} = -M^2\,\frac{\text{d}V}{V} \implies \frac{\text{d}A}{A} = (M^2 - 1)\,\frac{\text{d}V}{V}.$$

Subsonic acceleration ($M < 1, \text{d}V > 0$) requires a converging duct ($\text{d}A < 0$), whereas supersonic acceleration ($M > 1$) requires a diverging duct ($\text{d}A > 0$) past a sonic throat ($\text{d}A = 0, M = 1$). Evaluating at the **choked throat** ($M = 1$) gives:

$$\frac{T^*}{T_0} = \frac{2}{k + 1}, \qquad \frac{P^*}{P_0} = \left(\frac{2}{k + 1}\right)^{k/(k - 1)}, \qquad V^* = \sqrt{k R_{\text{spec}} T^*} = \sqrt{\frac{2 k R_{\text{spec}} T_0}{k + 1}}.$$

For $k = 1.400$, $T^*/T_0 = 0.8333$ and $P^*/P_0 = 0.5283$: reducing back pressure below $0.5283\,P_0$ in a converging nozzle cannot increase mass flow because acoustic pressure waves cannot travel upstream through $M = 1$.

### C. Adiabatic Throttling vs. Reversible Turbine Shaft Work

Comparing two steady adiabatic expansions from the same inlet state $(P_1, h_1)$ down to exit pressure $P_2 < P_1$ with negligible $\Delta ke$ and $\Delta pe$ highlights the physical distinction between passive dissipation and shaft-work extraction:
- **Throttling valve ($\dot{W}_{\text{CV}} = 0$):** Steady-flow energy conservation forces $h_2 = h_1$ ($\Delta h = 0$). Writing Gibbs' state identity $T\,\text{d}s = \text{d}h - v\,\text{d}P$ along an isenthalpic drop ($\text{d}h = 0$) gives $\text{d}s = -(v/T)\,\text{d}P > 0$. Because $\text{d}P < 0$, entropy rises strictly across every porous plug or throttling valve: the fluid's mechanical pressure-expansion capacity dissipates completely into viscous shear and turbulent eddies without producing any useful shaft work. For an ideal gas ($h = h(T)$), $h_2 = h_1$ locks $T_2 = T_1$, whereas real liquids and dense gases flash or undergo Joule–Thomson temperature drops.
- **Reversible adiabatic turbine ($\text{d}s = 0$):** Setting $\text{d}s = 0$ in $T\,\text{d}s = \text{d}h - v\,\text{d}P$ gives $\text{d}h = v\,\text{d}P$, so shaft work per unit mass extracts the full open-flow pressure-volume integral:
  $$w_{t,\text{rev}} = h_1 - h_{2s} = -\int_{P_1}^{P_2} v\,\text{d}P > 0.$$
  Contrast this directly with closed-system moving-boundary work $w_b = \int P\,\text{d}v$: in steady open flow, reversible shaft work equals $-\int v\,\text{d}P$ (for negligible $\Delta ke, \Delta pe$). This single identity explains two foundational facts of thermal engineering: (1) pumping an incompressible liquid ($v \approx v_f$) requires orders of magnitude less power than compressing a gas ($v \gg v_f$) across the same pressure rise $\Delta P$, and (2) pre-cooling a gas before compression reduces $v = R_{\text{spec}} T / P$ and therefore cuts required compressor power proportionally.

## Quantitative Scaling & Regime Comparison

| Steady-Flow Component | Dominant SFEE Balance | $\dot{W}_{\text{CV}}$ Sign | $\Delta ke$ Role | Ideal Limit / Constraint |
| --- | --- | --- | --- | --- |
| Converging / C-D nozzle | $h_1 + V_1^2/2 = h_2 + V_2^2/2$ | $0$ | Primary output | Chokes at $M = 1$, $P^*/P_0 = [2/(k+1)]^{k/(k-1)}$ |
| Diffuser | $h_2 - h_1 = (V_1^2 - V_2^2)/2$ | $0$ | Primary input | Pressure recovery limited by stall |
| Adiabatic turbine | $w_t = h_1 - h_2$ | $> 0$ (output) | Negligible | $w_{t,\text{rev}} = -\int v\,\text{d}P$ ($s_2 = s_1$) |
| Compressor / pump | $w_{\text{in}} = h_2 - h_1$ | $< 0$ (input) | Negligible | $w_{\text{in,rev}} = \int v\,\text{d}P$; $v_f \ll v_g$ |
| Throttling valve | $h_2 = h_1$ | $0$ | Negligible net | Irreversible: $\Delta s = \int (-v/T)\,\text{d}P > 0$ |
| Open mixing chamber | $\dot{m}_3 h_3 = \dot{m}_1 h_1 + \dot{m}_2 h_2$ | $0$ | Negligible | Isobaric direct-contact mixing |

## 4. Worked Example: Coupled Synthetic Nozzle and Mixing Chamber

Synthetic vapor `SynthStream-4` enters an adiabatic nozzle at $P_1 = 800.0\text{ kPa}$, $h_1 = 3020.0\text{ kJ/kg}$, $V_1 = 40.0\text{ m/s}$, $\dot{m} = 2.50\text{ kg/s}$, and exits at $P_2 = 300.0\text{ kPa}$, $h_2 = 2780.0\text{ kJ/kg}$ ($v_2 = 0.650\text{ m}^3/\text{kg}$).

1. **Nozzle exit velocity:**
   $$\frac{V_1^2}{2000} = 0.800\text{ kJ/kg}, \qquad \frac{V_2^2}{2000} = (3020.0 - 2780.0) + 0.800 = 240.80\text{ kJ/kg} \implies V_2 = \sqrt{2000 \times 240.80} = 694.0\text{ m/s}.$$
2. **Exit cross-sectional area:**
   $$A_2 = \frac{\dot{m} v_2}{V_2} = \frac{2.50 \times 0.650}{694.0} = 2.3415 \times 10^{-3}\text{ m}^2 = 23.42\text{ cm}^2.$$
3. **Mixing chamber check:** Combining $\dot{m}_A = 1.80\text{ kg/s}$ ($h_A = 2850.0\text{ kJ/kg}$) with $\dot{m}_B = 1.20\text{ kg/s}$ ($h_B = 420.0\text{ kJ/kg}$) at $300.0\text{ kPa}$ gives $\dot{m}_C = 3.00\text{ kg/s}$ and:
   $$h_C = \frac{1.80(2850.0) + 1.20(420.0)}{3.00} = 1878.0\text{ kJ/kg}.$$

## 5. Model Breakdown & Engineering Confounders

One-dimensional SFEE balances break down under four confounders:
1. **KE unit mismatch and velocity profiles:** Omitting $1000\text{ J/kJ}$ causes $31.6$-fold velocity errors; swirling or non-uniform jets carry higher kinetic-energy flux ($\alpha_{\text{KE}} > 1$) than bulk velocity implies.
2. **Normal shocks:** Stagnation enthalpy $h_0$ is conserved across thin shocks, yet stagnation pressure drops irreversibly ($P_{02} < P_{01}$), invalidating isentropic nozzle ratios.
3. **Stray casing heat loss:** Assuming $\dot{Q}_{\text{CV}} = 0$ confounds unmeasured heat leaks with turbine/compressor blade losses.
4. **Unsteady blowdown/charging:** During startup or tank filling, $\frac{\text{d}}{\text{d}t}\int_{\text{CV}} \rho e\,\text{d}\mathcal{V} \neq 0$, requiring full transient RTT accounting.

The First Law places no directional restriction on conversion; the Second Law closes that gap. All fluids and flows are synthetic teaching inputs with no turbomachinery or plant operating instructions.
