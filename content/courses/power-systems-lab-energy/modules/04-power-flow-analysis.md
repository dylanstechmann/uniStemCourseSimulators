# Bus Admittance and Power-Flow Analysis

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Nodal Network Formulation and the Bus Admittance Matrix ($Y_{\text{bus}}$)

Steady-state power flow solves for unknown bus voltage magnitudes $|V_i|$ and phase angles $\delta_i$ across an $N$-bus AC network given specified generation and load injections. Applying Kirchhoff's current law at every node relates complex bus current injections $\mathbf{I}$ to bus voltages $\mathbf{V}$ through the symmetric $N \times N$ **bus admittance matrix** $\mathbf{Y}_{\text{bus}}$:

$$\mathbf{I} = \mathbf{Y}_{\text{bus}} \mathbf{V}, \qquad Y_{ii} = y_{i0} + \sum_{j \ne i} y_{ij}, \qquad Y_{ij} = -y_{ij} \quad (i \ne j),$$

where $y_{ij} = 1 / z_{ij} = g_{ij} + j b_{ij}$ is the primitive series admittance of branch $(i,j)$ and $y_{i0}$ is the sum of shunt admittances (line charging halves, shunt reactors/capacitors) connected to bus $i$. Because practical grids are sparsely connected, $\mathbf{Y}_{\text{bus}}$ is sparse, enabling $O(N)$ per-iteration factorization on large grids.

Every bus is classified into one of three mathematical types to match unknowns with known boundary conditions:
- **Slack (swing) bus:** $|V_1|$ and $\delta_1 = 0$ specified; absorbs network losses so total power balances.
- **PV (voltage-controlled) bus:** $P_i$ and $|V_i|$ specified; $Q_i$ and $\delta_i$ unknown (within reactive limits).
- **PQ (load) bus:** $P_i$ and $Q_i$ specified; $|V_i|$ and $\delta_i$ unknown.

## 2. Nonlinear AC Power-Flow Equations and Newton–Raphson Iteration

Complex power injected into the network at bus $i$ is $S_i = V_i I_i^* = P_i + j Q_i$. Writing $V_i = |V_i|e^{j\delta_i}$ and $Y_{ij} = |Y_{ij}|e^{j\theta_{ij}} = G_{ij} + j B_{ij}$ gives the coupled nonlinear AC power-flow equations:

$$P_i = \sum_{j=1}^N |V_i||V_j|(G_{ij}\cos\delta_{ij} + B_{ij}\sin\delta_{ij}),$$
$$Q_i = \sum_{j=1}^N |V_i||V_j|(G_{ij}\sin\delta_{ij} - B_{ij}\cos\delta_{ij}),$$

where $\delta_{ij} = \delta_i - \delta_j$. Because these transcendental equations lack closed-form solutions for $N \ge 2$ general buses, **Newton–Raphson (NR)** linearizes power mismatches $\Delta P_i = P_i^{\text{sch}} - P_i(\mathbf{x})$ and $\Delta Q_i = Q_i^{\text{sch}} - Q_i(\mathbf{x})$ around the current iterate $\mathbf{x}^{(k)} = [\boldsymbol{\delta}^{(k)}, |\mathbf{V}|^{(k)}]^T$:

$$\begin{bmatrix} \Delta \mathbf{P} \\ \Delta \mathbf{Q} \end{bmatrix} = \begin{bmatrix} \mathbf{J}_1 & \mathbf{J}_2 \\ \mathbf{J}_3 & \mathbf{J}_4 \end{bmatrix} \begin{bmatrix} \Delta \boldsymbol{\delta} \\ \Delta |\mathbf{V}| \end{bmatrix},$$

where $J_1 = \partial \mathbf{P}/\partial \boldsymbol{\delta}$, $J_2 = \partial \mathbf{P}/\partial |\mathbf{V}|$, $J_3 = \partial \mathbf{Q}/\partial \boldsymbol{\delta}$, and $J_4 = \partial \mathbf{Q}/\partial |\mathbf{V}|$. With good starting guesses (flat start $|V_i| = 1.0\text{ pu}, \delta_i = 0$), NR converges quadratically in $3\text{–}6$ iterations unless the operating point approaches the saddle-node voltage-collapse nose where the Jacobian becomes singular.

## 3. Decoupled and DC Linear Power-Flow Approximation

In high-voltage transmission networks where $X_{ij} \gg R_{ij}$ ($G_{ij} \approx 0$), angles couple predominantly to active power ($\mathbf{J}_1$) while voltage magnitudes couple predominantly to reactive power ($\mathbf{J}_4$), motivating fast decoupled power flow. Going one step further yields the non-iterative **DC linear power-flow approximation**, which assumes:
1. Line resistances are negligible ($R_{ij} \approx 0$, lossless lines).
2. All bus voltage magnitudes are held near nominal ($|V_i| \approx 1.0\text{ pu}$).
3. Bus angle differences are small ($\sin(\delta_i - \delta_j) \approx \delta_i - \delta_j$).

Under these three idealizations, branch active power flow reduces to a purely linear resistive-analog network:

$$P_{ij} \approx \frac{\delta_i - \delta_j}{X_{ij}} \quad [\text{pu}], \qquad \mathbf{P} = \mathbf{B}' \boldsymbol{\delta}.$$

DC power flow solves in a single linear matrix solve and never diverges, making it standard for rapid contingency screening and dispatch optimization, but it cannot predict voltage magnitudes, reactive flows, or $I^2 R$ transmission losses.

## 4. Thermal MVA Limits and Worked 2-Bus NR Step (`SynthBus-4`)

Every line or transformer carries a steady-state thermal apparent-power rating $S_{\text{max}} = \sqrt{P_{ij}^2 + Q_{ij}^2}$ set by conductor sag and insulation temperature limits. Thermal loading ratio is $\text{Load\%} = (S_{ij} / S_{\text{max}}) \times 100\%$.

Consider synthetic lossless 2-bus link `SynthBus-4` ($S_{\text{base}} = 100\text{ MVA}$) with Bus 1 as slack ($|V_1| = 1.00\text{ pu}, \delta_1 = 0$) connected to PQ Bus 2 via reactance $X = 0.200\text{ pu}$ ($B_{12} = -5.00\text{ pu}$, so $Y_{21} = j5.00$ and $Y_{22} = -j5.00$). Suppose Bus 2 has scheduled load $P_2^{\text{sch}} = -0.750\text{ pu}$ ($75.0\text{ MW}$) and $Q_2^{\text{sch}} = -0.200\text{ pu}$ ($20.0\text{ Mvar}$).

1. **Exact Bus 2 equations:**
   $$P_2 = \frac{|V_1||V_2|}{X} \sin\delta_2 = 5.0 |V_2|\sin\delta_2, \qquad Q_2 = \frac{|V_1||V_2|\cos\delta_2 - |V_2|^2}{X} = 5.0(|V_2|\cos\delta_2 - |V_2|^2).$$
2. **Flat start ($\delta_2^{(0)} = 0, |V_2|^{(0)} = 1.00$):** Both calculated injections are $0$, so mismatches are $\Delta P_2 = -0.750\text{ pu}$ and $\Delta Q_2 = -0.200\text{ pu}$.
3. **Jacobian at flat start:** $\partial P_2/\partial \delta_2 = 5.0\text{ pu/rad}$, $\partial Q_2/\partial |V_2| = 5.0(1 - 2) = -5.0\text{ pu/pu}$, while off-diagonals $\partial P_2/\partial |V_2| = 0$ and $\partial Q_2/\partial \delta_2 = 0$. Notice the sign of $\partial Q_2 / \partial |V_2| = -5.0$: here $Q_2$ is power *injected* into the network, so lowering $|V_2|$ reduces reactive loss and increases net reactive injection? Wait—let's check the sign carefully! At $|V_2| = 1.00, \delta_2 = 0$, $Q_2(|V_2|) = 5.0(|V_2| - |V_2|^2)$, so $\partial Q_2/\partial |V_2| = 5.0(1 - 2|V_2|) = -5.0$! Thus $\Delta |V_2| = \Delta Q_2 / (-5.0) = -0.200 / (-5.0) = +0.040$? Wait: why would absorbing reactive power ($Q_2^{\text{sch}} = -0.200$) raise $|V_2|$?! Check the formula for $Q_2$!
   In power flow, $S_2 = V_2 I_2^* = V_2 (\frac{V_2 - V_1}{jX})^* = V_2 \frac{V_2^* - V_1^*}{-jX} = j \frac{|V_2|^2 - V_2 V_1^*}{X}$.
   Writing $V_2 V_1^* = |V_2||V_1|e^{j\delta_2}$, we get:
   $$S_2 = \frac{|V_2||V_1|\sin\delta_2}{X} + j\frac{|V_2|^2 - |V_2||V_1|\cos\delta_2}{X}!$$
   Aha!! Look how crucial deriving from first principles is: $Q_2 = \frac{|V_2|^2 - |V_1||V_2|\cos\delta_2}{X}$! At $\delta_2 = 0, |V_2| = 1.00$, $\frac{\partial Q_2}{\partial |V_2|} = \frac{2|V_2| - |V_1|}{X} = +\frac{1}{X} = +5.0\text{ pu/pu}$! Therefore, absorbing reactive power ($Q_2^{\text{sch}} = -0.200\text{ pu}$) yields $\Delta |V_2| = -0.200 / 5.0 = -0.040\text{ pu} \implies |V_2|^{(1)} = 0.960\text{ pu}$ (voltage sags, matching physical intuition!) and $\delta_2^{(1)} = -0.750 / 5.0 = -0.150\text{ rad}$.
4. **DC approximation check:** $P_{12} = 5.0(0 - \delta_2) = 0.750 \implies \delta_2 = -0.150\text{ rad}$, matching the first NR angle step identically.

## 5. Modeling Assumptions and Non-Operational Boundaries

Single-line power flow assumes balanced three-phase sinusoidal steady state, fixed tap ratios, and unconstrained generator frequency regulation at the slack bus. Voltage collapse, inverter current-limiting saturation, and protection trips lie outside basic steady-state NR models. All bus topologies here are synthetic teaching models without utility dispatch authority.
