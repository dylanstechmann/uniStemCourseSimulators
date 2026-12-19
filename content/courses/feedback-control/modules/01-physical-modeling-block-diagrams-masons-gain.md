# Physical Plant Modeling, Block Diagrams, and Mason's Gain Formula

**Course:** Feedback Control Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical dosing, or regulatory safety claims.

## 1. Transfer-Function Modeling of Electromechanical and Thermal Plants

Feedback control design begins by expressing physical conservation laws—Newton-Euler mechanics, Kirchhoff circuit laws, and lumped thermal capacitance balances—as linear time-invariant (LTI) ordinary differential equations around an operating point, then transforming with zero initial conditions into Laplace-domain transfer functions $G(s) = Y(s)/U(s)$. For an armature-controlled DC motor driving an inertial-viscous load with rotor inertia $J$, viscous damping $b$, torque constant $K_t$, back-EMF constant $K_e$, armature resistance $R_a$, and negligible armature inductance ($L_a \approx 0$), electrical and mechanical torque balances give:

$$i_a(t) = \frac{v_a(t) - K_e \omega(t)}{R_a}, \qquad J\dot{\omega}(t) + b\,\omega(t) = K_t i_a(t).$$

Taking the Laplace transform yields the first-order angular-velocity transfer function and second-order angular-position transfer function ($\Theta(s) = \Omega(s)/s$):

$$\frac{\Omega(s)}{V_a(s)} = \frac{K_t / R_a}{J s + b + K_t K_e / R_a} = \frac{K_m}{\tau_m s + 1}, \qquad \frac{\Theta(s)}{V_a(s)} = \frac{K_m}{s(\tau_m s + 1)},$$

where the effective electromechanical damping is $b_{\text{eff}} = b + K_t K_e / R_a$, the DC velocity gain is $K_m = \frac{K_t / R_a}{b_{\text{eff}}}$, and the mechanical time constant is $\tau_m = J / b_{\text{eff}}$. Notice how electrical back-EMF adds passive damping proportional to $K_t K_e / R_a$ without any external sensor.

Similarly, a single-tank fluid-level system or lumped thermal chamber of capacitance $C_{\text{th}}$ and thermal resistance $R_{\text{th}}$ obeys $C_{\text{th}}\dot{T} + (T - T_{\text{amb}})/R_{\text{th}} = q_{\text{in}}(t)$, giving a first-order plant $G_{\text{th}}(s) = \frac{R_{\text{th}}}{R_{\text{th}} C_{\text{th}} s + 1}$ with time constant $\tau_{\text{th}} = R_{\text{th}} C_{\text{th}}$.

## 2. Block-Diagram Algebra and Multi-Loop Reduction

Complex feedback systems interconnect forward plants, sensor dynamics, inner velocity loops, and outer position loops. Three elementary algebraic identities preserve linearity under zero initial conditions:
- **Cascade blocks:** $G_2(s) G_1(s)$ when loading effects are negligible (buffered stages).
- **Parallel branches:** $G_1(s) \pm G_2(s)$.
- **Negative feedback loop:** A forward block $G(s)$ with feedback path $H(s)$ reduces to $T(s) = \frac{G(s)}{1 + G(s)H(s)}$ (or $\frac{G(s)}{1 - G(s)H(s)}$ for positive feedback).

Moving a summing junction or pickoff point across a block preserves signal equivalence only if the adjacent branch gain is scaled by $G(s)$ or $1/G(s)$ consistently.

## 3. Signal-Flow Graphs and Mason's Gain Formula

When multiple cross-coupled feedback loops overlap, sequential block reduction can become error-prone. A signal-flow graph represents signals as nodes and directed branch gains as weighted edges, allowing direct evaluation of any input-to-output transfer function via **Mason's Gain Formula**:

$$T(s) = \frac{Y(s)}{R(s)} = \frac{1}{\Delta} \sum_{k=1}^{M} P_k\,\Delta_k,$$

where:
- $P_k$ is the gain product of the $k$-th **forward path** from input node $R(s)$ to output node $Y(s)$ without repeating any node.
- $\Delta = 1 - \sum L_i + \sum L_i L_j - \sum L_i L_j L_k + \cdots$ is the **graph determinant**, where $\sum L_i$ sums all individual loop gains, $\sum L_i L_j$ sums products of all pairs of **nontouching** loops (loops sharing no nodes), $\sum L_i L_j L_k$ sums triples of mutually nontouching loops, and signs alternate.
- $\Delta_k$ is the **cofactor** of forward path $k$, computed identically to $\Delta$ after deleting all loops that touch any node on path $P_k$.

## 4. Worked Example: Synthetic Armature Servo and Coupled Signal-Flow Loop

Consider a synthetic DC servo with $J = 0.020\text{ kg}\cdot\text{m}^2$, $b = 0.040\text{ N}\cdot\text{m}\cdot\text{s/rad}$, $R_a = 2.0\text{ }\Omega$, and $K_t = K_e = 0.40$ (in consistent SI units). Effective damping is $b_{\text{eff}} = 0.040 + \frac{0.40^2}{2.0} = 0.120\text{ N}\cdot\text{m}\cdot\text{s/rad}$, yielding DC velocity gain $K_m = \frac{0.40/2.0}{0.120} = 1.667\text{ rad/(s}\cdot\text{V)}$ and mechanical time constant $\tau_m = \frac{0.020}{0.120} = 0.1667\text{ s}$ (pole at $s = -6.00\text{ rad/s}$).

Separately, suppose a synthetic two-loop signal-flow graph has two forward paths $P_1 = G_1 G_2 G_3$ and $P_2 = G_4$ where $G_1 = 2$, $G_2 = \frac{3}{s+1}$, $G_3 = \frac{1}{s+4}$, $G_4 = 0.5$, and two negative feedback loops: $L_1 = -G_1 G_2 H_1$ with $H_1 = 1$ (touching $P_1$ only), and $L_2 = -G_3 H_2$ with $H_2 = 2$ (touching $P_1$ only). Because $L_1$ and $L_2$ share no intermediate nodes, they are nontouching! Thus:

$$\Delta = 1 - (L_1 + L_2) + L_1 L_2 = (1 - L_1)(1 - L_2) = \left(1 + \frac{6}{s+1}\right)\left(1 + \frac{2}{s+4}\right) = \frac{(s+7)(s+6)}{(s+1)(s+4)}.$$

Path $P_1$ touches both loops ($\Delta_1 = 1$), whereas feedforward path $P_2 = 0.5$ bypasses both loops ($\Delta_2 = \Delta$). Hence $T(s) = \frac{P_1}{\Delta} + P_2 = \frac{6}{(s+7)(s+6)} + 0.5$.

## 5. Model Assumptions and Scope Boundaries

Linear transfer functions assume small perturbations around trim, uncoupled magnetic/thermal linearity, and non-loading sensor stages. Nonlinear actuator saturation, stiction, gear backlash, and unmodeled structural resonances violate LTI superposition and must be verified separately. All numerical parameters here are synthetic instructional examples providing no hardware commissioning or safety qualification.
