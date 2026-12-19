# Bus Admittance and Power-Flow Analysis

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Nodal Network Formulation and Bus Classification

Steady-state power flow solves for unknown bus voltage magnitudes $|V_i|$ and phase angles $\delta_i$ across an $N$-bus AC network given specified generation and load injections. Applying Kirchhoff's current law at every node relates complex bus current injections $\mathbf{I}$ to bus voltages $\mathbf{V}$ through the symmetric $N \times N$ **bus admittance matrix** $\mathbf{Y}_{\text{bus}}$:

$$\mathbf{I} = \mathbf{Y}_{\text{bus}} \mathbf{V}, \qquad Y_{ii} = y_{i0} + \sum_{j \ne i} y_{ij}, \qquad Y_{ij} = -y_{ij} \quad (i \ne j),$$

where $y_{ij} = 1 / z_{ij} = g_{ij} + j b_{ij}$ is the primitive series admittance of branch $(i,j)$ and $y_{i0}$ sums all shunt admittances (nominal-$\Pi$ line-charging halves, shunt reactors, or shunt capacitors) tied to bus $i$. Because practical grids average only $2\text{–}4$ incident lines per node, $\mathbf{Y}_{\text{bus}}$ is strongly sparse, allowing $O(N)$ sparse LU factorization per solver iteration.

Every bus is assigned one of three boundary-condition classes so the number of real unknowns matches the number of real equations:
- **Slack (swing) bus ($1$ bus):** $|V_1|$ and $\delta_1 = 0$ specified; $P_1, Q_1$ are solved *a posteriori* to supply unknown network $I^2 R$ and $I^2 X$ losses.
- **PV (generator / voltage-controlled) bus ($N_{\text{PV}}$ buses):** $P_i$ and $|V_i|$ specified; $\delta_i$ and $Q_i$ unknown (reverting to PQ if $Q_i$ hits exciter limits $Q_{\min}, Q_{\max}$).
- **PQ (load) bus ($N_{\text{PQ}}$ buses):** $P_i$ and $Q_i$ specified; $\delta_i$ and $|V_i|$ unknown.

This leaves $N_{\text{PV}} + 2 N_{\text{PQ}}$ real unknowns $(\boldsymbol{\delta}, |\mathbf{V}|)$ matched by an identical count of active and reactive mismatch equations.

## 2. First-Principles Derivation

### 2.1 Incidence-Matrix Construction of $\mathbf{Y}_{\text{bus}}$ and Nonlinear AC Power-Flow Equations

For a network with $N$ buses and $L$ branches, define the $L \times N$ branch-bus incidence matrix $\mathbf{A}$ with $A_{k,i} = +1$ at the "from" bus of branch $k$, $A_{k,j} = -1$ at its "to" bus, and $0$ elsewhere. Branch voltage drops satisfy $\mathbf{v}_{\text{br}} = \mathbf{A}\mathbf{V}$, branch currents satisfy $\mathbf{i}_{\text{br}} = \mathbf{Y}_{\text{prim}}\mathbf{v}_{\text{br}}$ (with diagonal primitive admittance matrix $\mathbf{Y}_{\text{prim}}$), and nodal KCL reads $\mathbf{I} = \mathbf{A}^T \mathbf{i}_{\text{br}} + \mathbf{Y}_{\text{sh}}\mathbf{V}$. Combining these three relations proves:

$$\mathbf{Y}_{\text{bus}} = \mathbf{A}^T \mathbf{Y}_{\text{prim}} \mathbf{A} + \mathbf{Y}_{\text{sh}}.$$

Whenever all branches are bilateral without phase-shifting transformers, $\mathbf{Y}_{\text{prim}}$ is symmetric, guaranteeing $\mathbf{Y}_{\text{bus}}^T = \mathbf{Y}_{\text{bus}}$.

Complex power injected into the network at bus $i$ is $S_i = V_i I_i^* = V_i \sum_{j=1}^N Y_{ij}^* V_j^*$. Substituting polar voltages $V_i = |V_i|e^{j\delta_i}$, angle differences $\delta_{ij} = \delta_i - \delta_j$, and rectangular admittances $Y_{ij} = G_{ij} + j B_{ij}$ (so $Y_{ij}^* = G_{ij} - j B_{ij}$):

$$S_i = \sum_{j=1}^N |V_i||V_j|(\cos\delta_{ij} + j\sin\delta_{ij})(G_{ij} - j B_{ij}).$$

Separating real and imaginary parts produces the exact nonlinear AC power-flow equations:

$$P_i(\boldsymbol{\delta}, |\mathbf{V}|) = \sum_{j=1}^N |V_i||V_j|(G_{ij}\cos\delta_{ij} + B_{ij}\sin\delta_{ij}),$$

$$Q_i(\boldsymbol{\delta}, |\mathbf{V}|) = \sum_{j=1}^N |V_i||V_j|(G_{ij}\sin\delta_{ij} - B_{ij}\cos\delta_{ij}).$$

Notice the sign on the self-term ($j = i$, $\delta_{ii} = 0$): $P_{i,\text{self}} = |V_i|^2 G_{ii}$ and $Q_{i,\text{self}} = -|V_i|^2 B_{ii}$. For a purely inductive series tie of reactance $X > 0$, $Y_{ii} = 1/(jX) = -j/X$, so $B_{ii} = -1/X < 0$ and $-|V_i|^2 B_{ii} = +|V_i|^2 / X > 0$—confirming that raising $|V_i|$ increases reactive power *injected* into the inductive network!

### 2.2 Newton–Raphson Jacobian Submatrices ($J_1\text{–}J_4$)

Defining scheduled mismatches $\Delta P_i = P_i^{\text{sch}} - P_i(\mathbf{x})$ and $\Delta Q_i = Q_i^{\text{sch}} - Q_i(\mathbf{x})$ around iterate $\mathbf{x}^{(k)} = [\boldsymbol{\delta}^{(k)}, |\mathbf{V}|^{(k)}]^T$, first-order Taylor expansion gives the Newton–Raphson linear update:

$$\begin{bmatrix} \Delta \mathbf{P} \\ \Delta \mathbf{Q} \end{bmatrix} = \begin{bmatrix} \mathbf{J}_1 & \mathbf{J}_2 \\ \mathbf{J}_3 & \mathbf{J}_4 \end{bmatrix} \begin{bmatrix} \Delta \boldsymbol{\delta} \\ \Delta |\mathbf{V}| \end{bmatrix}.$$

Differentiating $P_i$ and $Q_i$ directly yields all four Jacobian blocks. For off-diagonal entries ($j \ne i$):

$$\frac{\partial P_i}{\partial \delta_j} = |V_i||V_j|(G_{ij}\sin\delta_{ij} - B_{ij}\cos\delta_{ij}), \qquad \frac{\partial P_i}{\partial |V_j|} = |V_i|(G_{ij}\cos\delta_{ij} + B_{ij}\sin\delta_{ij}),$$

$$\frac{\partial Q_i}{\partial \delta_j} = -|V_i||V_j|(G_{ij}\cos\delta_{ij} + B_{ij}\sin\delta_{ij}), \qquad \frac{\partial Q_i}{\partial |V_j|} = |V_i|(G_{ij}\sin\delta_{ij} - B_{ij}\cos\delta_{ij}).$$

For diagonal entries ($j = i$), differentiating the sum and recognizing the definitions of $P_i$ and $Q_i$ gives compact exact identities:

$$\frac{\partial P_i}{\partial \delta_i} = -Q_i - B_{ii}|V_i|^2, \qquad \frac{\partial P_i}{\partial |V_i|} = \frac{P_i}{|V_i|} + G_{ii}|V_i|,$$

$$\frac{\partial Q_i}{\partial \delta_i} = P_i - G_{ii}|V_i|^2, \qquad \frac{\partial Q_i}{\partial |V_i|} = \frac{Q_i}{|V_i|} - B_{ii}|V_i|.$$

Near a well-conditioned solution, Newton–Raphson exhibits quadratic convergence ($\|\mathbf{e}^{(k+1)}\| \propto \|\mathbf{e}^{(k)}\|^2$), typically reaching $10^{-6}\text{ pu}$ mismatch in $3\text{–}6$ iterations from a flat start ($|V_i| = 1.0\text{ pu}, \delta_i = 0$).

### 2.3 Two-Bus Exact Voltage-Collapse Nose Limit and Jacobian Singularity

Consider a lossless two-bus link of series reactance $X$ connecting slack Bus 1 ($|V_1|\angle 0^\circ$) to PQ load Bus 2 absorbing $P_L = -P_2 > 0$ and $Q_L = -Q_2 = P_L\tan\phi$ (constant load power factor $\cos\phi$). Substituting $G_{ij} = 0$, $B_{21} = +1/X$, and $B_{22} = -1/X$ into the AC equations with $\delta = \delta_1 - \delta_2 = -\delta_2$ gives:

$$P_L = \frac{|V_1||V_2|}{X}\sin\delta, \qquad Q_L = \frac{|V_1||V_2|\cos\delta - |V_2|^2}{X}.$$

Eliminating $\delta$ via $\sin^2\delta + \cos^2\delta = 1$ gives a biquadratic equation in $|V_2|^2$:

$$(X P_L)^2 + (X Q_L + |V_2|^2)^2 = |V_1|^2 |V_2|^2 \implies |V_2|^4 + (2 X Q_L - |V_1|^2)|V_2|^2 + X^2(P_L^2 + Q_L^2) = 0.$$

A real steady-state voltage exists if and only if the quadratic discriminant in $|V_2|^2$ is nonnegative:

$$(|V_1|^2 - 2 X Q_L)^2 - 4 X^2 (P_L^2 + Q_L^2) = |V_1|^4 - 4 X |V_1|^2 Q_L - 4 X^2 P_L^2 \ge 0.$$

Notice that the $4 X^2 Q_L^2$ terms cancel identically! Substituting $Q_L = P_L\tan\phi$ yields the quadratic boundary $4 X^2 P_L^2 + 4 X |V_1|^2 \tan\phi\, P_L - |V_1|^4 \le 0$. Solving for the positive root proves the exact static **voltage-collapse (nose-point) active power limit**:

$$P_{\max} = \frac{|V_1|^2}{2 X}\left(\sqrt{1 + \tan^2\phi} - \tan\phi\right) = \frac{|V_1|^2}{2 X}\,\frac{\cos\phi}{1 + \sin\phi}, \qquad |V_2|_{\text{crit}} = \sqrt{\frac{|V_1|^2 - 2 X Q_{L,\max}}{2}}.$$

At $P_L = P_{\max}$, the high-voltage (normal) and low-voltage (unstable) roots coalesce into a saddle-node bifurcation where $\det(\mathbf{J}) = 0$, causing standard Newton–Raphson steps to diverge. For unity power factor ($\phi = 0$), $P_{\max} = |V_1|^2/(2X)$ at $|V_2|_{\text{crit}} = |V_1|/\sqrt{2} = 0.7071\,|V_1|$ and $\delta = 45^\circ$; lagging inductive demand ($\tan\phi > 0$) shrinks $P_{\max}$ sharply.

### 2.4 Decoupled and DC Linear Power-Flow Reduction

In high-voltage transmission grids where $X_{ij} \gg R_{ij}$ ($G_{ij} \approx 0$), voltage magnitudes remain near $1.0\text{ pu}$, and branch angles are small ($\sin\delta_{ij} \approx \delta_{ij}$, $\cos\delta_{ij} \approx 1$), inspecting the Jacobian entries above shows that off-diagonal blocks $\mathbf{J}_2 \propto |V_i| B_{ij}\delta_{ij}$ and $\mathbf{J}_3 \propto -|V_i||V_j| G_{ij} - |V_i||V_j| B_{ij}\delta_{ij}$ become much smaller than $\mathbf{J}_1 \approx -\mathbf{B}$ and $\mathbf{J}_4 \approx -\mathbf{B}$. Setting $\mathbf{J}_2 = \mathbf{J}_3 = \mathbf{0}$ yields **Fast Decoupled Power Flow** ($\Delta \mathbf{P}/|\mathbf{V}| = \mathbf{B}'\Delta\boldsymbol{\delta}$ and $\Delta \mathbf{Q}/|\mathbf{V}| = \mathbf{B}''\Delta|\mathbf{V}|$). Dropping the reactive loop entirely and fixing $|V_i| \equiv 1.0\text{ pu}$ gives the non-iterative **DC linear power-flow approximation**:

$$P_{ij} \approx \frac{\delta_i - \delta_j}{X_{ij}} \quad [\text{pu}], \qquad \mathbf{P} = \mathbf{B}' \boldsymbol{\delta}.$$

## 3. Quantitative Scaling & Regime Comparison

| Power-Flow Formulation | Network Assumptions | Unknowns Solved | Convergence / Complexity | Losses & Voltage Collapse Captured? | Typical Engineering Use Case |
| --- | --- | --- | --- | --- | --- |
| Full AC Newton–Raphson | General $R, X, B_{\text{sh}}$; exact trig | $\boldsymbol{\delta}$ and $|\mathbf{V}|$ | Quadratic ($3\text{–}6$ iter); $O(N)$ sparse LU | Yes; exact losses, $\det(\mathbf{J}) \to 0$ at nose | Transmission & distribution planning, voltage security |
| Fast Decoupled (FDPF) | High $X/R > 4$; small $\delta_{ij}$ | Alternating $\Delta\boldsymbol{\delta}$, $\Delta|\mathbf{V}|$ | Linear ($5\text{–}10$ iter); constant $\mathbf{B}', \mathbf{B}''$ | Yes (exact mismatches evaluated each step) | Rapid contingency screening on HV grids |
| DC Linear Power Flow | $R = 0$, $|V_i| = 1\text{ pu}$, $\sin\delta \approx \delta$ | $\boldsymbol{\delta}$ only | Non-iterative single linear solve | No ($P_{\text{loss}} = 0$, misses $Q$ and collapse) | Optimal power flow, $N-1$ thermal screening |
| Backward–Forward Sweep | Strictly radial tree topology | Branch $\mathbf{I}$, node $\mathbf{V}$ | Contraction ($3\text{–}8$ sweeps); $O(N)$ | Yes; handles low $X/R$ cleanly | Unbalanced MV/LV distribution feeders |
| Continuation Power Flow | Parameterized load scalar $\lambda$ | $(\boldsymbol{\delta}, |\mathbf{V}|, \lambda)$ | Predictor–corrector past $\det(\mathbf{J}) = 0$ | Yes; traces full upper & lower $P\text{–}V$ nose | Static voltage-stability margin assessment |

## 4. Thermal MVA Limits and Worked 2-Bus NR Step (`SynthBus-4`)

Every line or transformer carries a steady-state thermal apparent-power rating $S_{\text{max}} = \sqrt{P_{ij}^2 + Q_{ij}^2}$ set by conductor sag and insulation temperature limits, reported via $\text{Load\%} = (S_{ij} / S_{\text{max}}) \times 100\%$.

Consider synthetic lossless 2-bus link `SynthBus-4` ($S_{\text{base}} = 100\text{ MVA}$) with Bus 1 as slack ($|V_1| = 1.00\text{ pu}, \delta_1 = 0$) connected to PQ Bus 2 via reactance $X = 0.200\text{ pu}$ ($Y_{21} = j5.00\text{ pu}$, $Y_{22} = -j5.00\text{ pu}$, so $B_{21} = +5.00$ and $B_{22} = -5.00$). Bus 2 has scheduled load injections $P_2^{\text{sch}} = -0.750\text{ pu}$ ($75.0\text{ MW}$) and $Q_2^{\text{sch}} = -0.200\text{ pu}$ ($20.0\text{ Mvar}$).

1. **Exact Bus 2 power-injection equations:** Substituting $S_2 = V_2[(V_2 - V_1)/(jX)]^*$ gives:
   $$P_2 = \frac{|V_1||V_2|}{X}\sin\delta_2 = 5.0\,|V_2|\sin\delta_2, \qquad Q_2 = \frac{|V_2|^2 - |V_1||V_2|\cos\delta_2}{X} = 5.0\left(|V_2|^2 - |V_2|\cos\delta_2\right).$$
2. **Flat start ($\delta_2^{(0)} = 0, |V_2|^{(0)} = 1.00$):** Both calculated injections are $0$, giving mismatches $\Delta P_2 = -0.750\text{ pu}$ and $\Delta Q_2 = -0.200\text{ pu}$.
3. **Jacobian at flat start:** Using the derived formulas, $\frac{\partial P_2}{\partial \delta_2} = 5.0\text{ pu/rad}$, $\frac{\partial Q_2}{\partial |V_2|} = 5.0(2|V_2| - 1) = +5.0\text{ pu/pu}$, while off-diagonals $\frac{\partial P_2}{\partial |V_2|} = 0$ and $\frac{\partial Q_2}{\partial \delta_2} = 0$.
4. **First NR update:** $\Delta \delta_2 = -0.750 / 5.0 = -0.150\text{ rad}$ ($\delta_2^{(1)} = -0.150\text{ rad}$) and $\Delta |V_2| = -0.200 / 5.0 = -0.040\text{ pu}$ ($|V_2|^{(1)} = 0.960\text{ pu}$)—confirming physically that absorbing inductive reactive power sags Bus 2 voltage.
5. **DC approximation check:** $P_{12} = 5.0(0 - \delta_2) = 0.750 \implies \delta_2 = -0.150\text{ rad}$, matching the first NR angle step identically.

## 5. Model Breakdown & Engineering Confounders

- **Low $X/R$ ratio in distribution feeders:** When $R/X \gtrsim 1$ (underground cables and LV microgrid buses), active power strongly shifts voltage magnitudes and reactive power shifts angles, invalidating both Fast Decoupled and DC power-flow approximations.
- **Generator reactive-power ($Q_{\max}$) limit hitting:** When a PV bus hits its field-current ceiling and switches to a PQ bus mid-iteration, local voltage support disappears abruptly, moving the network much closer to the $P\text{–}V$ collapse nose than unconstrained PV models predict.
- **ZIP load voltage dependence:** Treating loads as purely constant-power (PQ) is conservative near collapse; real facilities mix constant-impedance ($Z$), constant-current ($I$), and constant-power ($P$) elements whose voltage exponents alter both convergence and collapse margins.
- **Slack-bus localization artifact:** Concentrating all system losses onto one mathematical slack bus biases branch flows near the slack; multi-area studies require distributed slack participation factors matching governor droop.

All bus topologies here are synthetic teaching models without utility dispatch authority, electrical licensing scope, or energized operational claims.
