# Physical Plant Modeling, Block Diagrams, and Mason's Gain Formula

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Transfer-Function Modeling of Electromechanical and Thermal Plants

Feedback control design begins by translating physical conservation laws—Newton–Euler mechanics, Kirchhoff circuit laws, and lumped thermal energy balances—into ordinary differential equations, linearizing about equilibrium, and mapping perturbations under zero initial conditions into Laplace transfer functions $G(s) = Y(s)/U(s)$.

For an armature-controlled DC motor with rotor inertia $J$, viscous damping $b$, torque constant $K_t$, back-EMF constant $K_e$, armature resistance $R_a$, and inductance $L_a$, Kirchhoff's voltage law and rotational Newton's second law give:

$$L_a \frac{di_a}{dt} + R_a i_a(t) + K_e \omega(t) = v_a(t), \qquad J\frac{d\omega}{dt} + b\,\omega(t) = K_t i_a(t).$$

Transforming with zero initial conditions and eliminating $I_a(s)$ gives $\frac{\Omega(s)}{V_a(s)} = \frac{K_t}{(L_a s + R_a)(Js + b) + K_t K_e}$. When the electrical time constant $\tau_e = L_a/R_a$ is much faster than the mechanical time constant ($\tau_e \ll \tau_m$), setting $L_a \approx 0$ yields $i_a(t) = \bigl(v_a(t) - K_e\omega(t)\bigr)/R_a$ and collapses the motor to first-order velocity and second-order position plants ($\Theta(s) = \Omega(s)/s$):

$$\frac{\Omega(s)}{V_a(s)} = \frac{K_t / R_a}{J s + b + K_t K_e / R_a} = \frac{K_m}{\tau_m s + 1}, \qquad \frac{\Theta(s)}{V_a(s)} = \frac{K_m}{s(\tau_m s + 1)},$$

with effective electromechanical damping $b_{\text{eff}} = b + K_t K_e / R_a$, DC velocity gain $K_m = (K_t / R_a)/b_{\text{eff}}$, and mechanical time constant $\tau_m = J / b_{\text{eff}}$. Back-EMF acts as an internal negative-feedback loop adding passive damping $K_t K_e / R_a$ without an external tachometer. Similarly, a lumped thermal chamber of capacitance $C_{\text{th}}$ and resistance $R_{\text{th}}$ obeys $C_{\text{th}}\dot{T} + (T - T_{\text{amb}})/R_{\text{th}} = q_{\text{in}}(t)$, giving $G_{\text{th}}(s) = \frac{R_{\text{th}}}{\tau_{\text{th}} s + 1}$ with $\tau_{\text{th}} = R_{\text{th}} C_{\text{th}}$.

## 2. First-Principles Derivation: Jacobian Linearization, Block Reduction, and Mason's Formula

### 2.1 Jacobian Linearization Around an Equilibrium Operating Point

Real physical plants are generically nonlinear: $\dot{x} = f(x, u)$ and $y = h(x, u)$ with state vector $x \in \mathbb{R}^n$, input $u \in \mathbb{R}^m$, and output $y \in \mathbb{R}^p$. An **equilibrium (trim) point** $(x_0, u_0)$ satisfies the steady-state balance $f(x_0, u_0) = 0$, yielding nominal output $y_0 = h(x_0, u_0)$. Introducing small perturbations $\delta x(t) = x(t) - x_0$, $\delta u(t) = u(t) - u_0$, and $\delta y(t) = y(t) - y_0$, expand $f$ and $h$ in a multivariable Taylor series about $(x_0, u_0)$:

$$\dot{\delta x} = f(x_0, u_0) + \left.\frac{\partial f}{\partial x}\right|_{(x_0, u_0)} \delta x + \left.\frac{\partial f}{\partial u}\right|_{(x_0, u_0)} \delta u + \mathcal{O}\!\left(\|\delta x\|^2 + \|\delta u\|^2\right),$$

$$\delta y = \left.\frac{\partial h}{\partial x}\right|_{(x_0, u_0)} \delta x + \left.\frac{\partial h}{\partial u}\right|_{(x_0, u_0)} \delta u + \mathcal{O}\!\left(\|\delta x\|^2 + \|\delta u\|^2\right).$$

Because $f(x_0, u_0) = 0$, truncating quadratic and higher remainder terms produces the local LTI model $\dot{\delta x} = A\,\delta x + B\,\delta u$, $\delta y = C\,\delta x + D\,\delta u$, where the four **Jacobian matrices** are $A_{ij} = \partial f_i / \partial x_j$, $B_{ik} = \partial f_i / \partial u_k$, $C_{\ell j} = \partial h_\ell / \partial x_j$, and $D_{\ell k} = \partial h_\ell / \partial u_k$, all evaluated at $(x_0, u_0)$.

Consider a damped rotary arm governed by $J\ddot{\theta} + b\dot{\theta} + mg\ell\sin\theta = \tau(t)$. With state $x = (\theta, \dot{\theta})^T$ and input $u = \tau$, equilibrium at angle $\theta_0$ requires steady holding torque $\tau_0 = mg\ell\sin\theta_0$ and $\dot{\theta}_0 = 0$. Differentiating $f_2(\theta, \dot{\theta}, \tau) = \frac{1}{J}(\tau - b\dot{\theta} - mg\ell\sin\theta)$ yields:

$$A = \begin{bmatrix} 0 & 1 \\ -\frac{mg\ell\cos\theta_0}{J} & -\frac{b}{J} \end{bmatrix}, \qquad B = \begin{bmatrix} 0 \\ \frac{1}{J} \end{bmatrix}, \qquad \frac{\delta\Theta(s)}{\delta\mathrm{T}(s)} = \frac{1}{Js^2 + bs + mg\ell\cos\theta_0}.$$

Notice how the linearized stiffness $k_{\text{eff}}(\theta_0) = mg\ell\cos\theta_0$ depends explicitly on the operating point: for $|\theta_0| < 90^\circ$ ($\cos\theta_0 > 0$), the arm is locally oscillatory with small-signal natural frequency $\omega_n = \sqrt{(mg\ell\cos\theta_0)/J}$; at $\theta_0 = 90^\circ$, restoring stiffness vanishes; and near the inverted equilibrium $\theta_0 = 180^\circ$ ($\cos\theta_0 = -1$), the constant term turns negative, producing an open-loop unstable right-half-plane pole at $s > 0$.

### 2.2 Laplace Block-Diagram Reduction and Loading Boundaries

Under zero initial conditions, Laplace linearity establishes three reduction laws:
- **Buffered cascade:** $Y_2(s) = G_2(s)G_1(s)U(s)$ holds *only* when stage 2 draws negligible power ($Z_{\text{in},2} \gg Z_{\text{out},1}$). Directly cascading two passive $RC$ filters adds a loading term $R_1 C_2 s$ to the denominator: $\frac{1}{R_1 C_1 R_2 C_2 s^2 + (R_1 C_1 + R_2 C_2 + R_1 C_2)s + 1} \neq \frac{1}{(R_1 C_1 s + 1)(R_2 C_2 s + 1)}$.
- **Parallel branches:** $Y(s) = \bigl(G_1(s) \pm G_2(s)\bigr)U(s)$.
- **Feedback loop:** Eliminating $E(s) = R(s) \mp H(s)Y(s)$ from $Y(s) = G(s)E(s)$ gives $T(s) = \frac{G(s)}{1 \pm G(s)H(s)}$ (plus for negative feedback, minus for positive). Moving a summing or pickoff node past $G(s)$ preserves equivalence only when adjacent branches scale by $G(s)$ or $1/G(s)$.

### 2.3 Signal-Flow Graphs and Derivation of Mason's Gain Formula

A signal-flow graph represents $N$ linear Laplace-domain node equations $X_i = \sum_{j=1}^N a_{ij} X_j + b_i R$ in matrix form:

$$(I - A) X = b\,R,$$

where $a_{ij}(s)$ is the directed branch transmittance from node $j$ to node $i$, node $1$ is the source $R(s)$ (with $b = e_1$), and node $N$ is the output $Y(s) = X_N$. By **Cramer's rule**, the exact input-to-output transfer function is:

$$T(s) = \frac{X_N}{R} = \frac{\det M_N}{\det(I - A)},$$

where $M_N$ replaces column $N$ of $(I - A)$ with $b$. Expanding $\det(I - A)$ by the Leibniz permutation formula $\det(I - A) = \sum_{\pi \in S_N} \operatorname{sgn}(\pi) \prod_{i=1}^N (\delta_{i,\pi(i)} - a_{i,\pi(i)})$ decomposes every permutation $\pi$ into disjoint directed cycles (feedback loops $L_r$) on the graph! Each cycle of length $\ell$ carries sign $(-1)^{\ell - 1}$ from the permutation parity multiplied by $(-1)^\ell$ from the $\ell$ factors of $-a_{i,\pi(i)}$, contributing an overall factor of $-L_r$ per cycle. Because disjoint cycles in a permutation share no vertices (they are **nontouching loops**), summing over all collections of $0, 1, 2, \dots$ pairwise nontouching loops yields the exact **graph determinant**:

$$\Delta = \det(I - A) = 1 - \sum_{i} L_i + \sum_{i < j}^{\text{nontouching}} L_i L_j - \sum_{i < j < k}^{\text{nontouching}} L_i L_j L_k + \cdots.$$

Applying the same cycle decomposition to the numerator determinant $\det M_N$ fixes an open directed chain (a simple **forward path** $P_k$ from input $R$ to output $Y$ visiting no node twice), multiplied by the determinant of the remaining induced subgraph that excludes every vertex on $P_k$—precisely the **path cofactor** $\Delta_k$ formed by deleting all loops touching $P_k$. Dividing $\det M_N$ by $\det(I - A)$ establishes **Mason's Gain Formula**:

$$T(s) = \frac{Y(s)}{R(s)} = \frac{1}{\Delta} \sum_{k=1}^{M} P_k\,\Delta_k.$$

Mason's formula therefore is not a graphical heuristic; it is an exact topological restatement of Cramer's rule that avoids intermediate block-diagram rearrangements and exposes loop coupling directly in the denominator $\Delta$.

## 3. Quantitative Scaling & Regime Comparison Table

| Modeling Domain / Regime | Dimensionless / Scaling Parameter | Reduced LTI Transfer Structure | Validity Criterion | Primary Failure Mode |
| --- | --- | --- | --- | --- |
| DC motor (electrical vs. mechanical) | Time-constant ratio $\tau_e / \tau_m = \frac{L_a b_{\text{eff}}}{R_a J}$ | First-order velocity $\frac{K_m}{\tau_m s + 1}$ | $\tau_e / \tau_m \ll 0.1$ | Ignoring $L_a$ misses high-frequency $-90^\circ$ phase lag near crossover |
| Linearized nonlinear plant | Excursion ratio $\|\delta x\| / L_{\text{char}}$ (e.g., $\delta\theta$ in rad) | Local Jacobian $(A, B, C, D)$ at $(x_0, u_0)$ | Quadratic remainder $\ll$ linear term ($\|\delta\theta\| \lesssim 0.25\text{ rad}$) | Gain sign reversal or finite-escape drift across equilibrium folds |
| Lumped thermal plant | Biot number $\mathrm{Bi} = \frac{h L_c}{k_{\text{solid}}}$ | Single pole $\frac{R_{\text{th}}}{\tau_{\text{th}} s + 1}$ | $\mathrm{Bi} < 0.1$ | Internal conduction gradients add diffusive phase lag ($\propto \sqrt{s}$) |
| Cascaded passive stages | Impedance ratio $Z_{\text{in},2} / Z_{\text{out},1}$ | Product $G_2(s) G_1(s)$ | $Z_{\text{in},2} / Z_{\text{out},1} \gg 10$ | Inter-stage loading splits real poles and shifts break frequencies |
| Multi-loop signal-flow graph | Loop-touching topology ($\Delta$ vs. $\Delta_k$) | $T(s) = \frac{1}{\Delta}\sum P_k \Delta_k$ | Strictly linear time-invariant branches | Omitting pairwise nontouching $+L_i L_j$ terms corrupts DC gain and poles |

## 4. Worked Example: Synthetic Armature Servo and Coupled Signal-Flow Loop

Consider a synthetic DC servo with $J = 0.020\text{ kg}\cdot\text{m}^2$, $b = 0.040\text{ N}\cdot\text{m}\cdot\text{s/rad}$, $R_a = 2.0\text{ }\Omega$, $L_a = 2.0\text{ mH}$, and $K_t = K_e = 0.40$ (SI). First check the reduced-order separation: effective damping is $b_{\text{eff}} = 0.040 + \frac{0.40^2}{2.0} = 0.120\text{ N}\cdot\text{m}\cdot\text{s/rad}$, giving mechanical time constant $\tau_m = \frac{0.020}{0.120} = 0.1667\text{ s}$ (pole at $s = -6.00\text{ rad/s}$) and electrical time constant $\tau_e = \frac{0.0020}{2.0} = 0.0010\text{ s}$ ($\tau_e / \tau_m = 0.0060 \ll 0.1$, validating the $L_a \approx 0$ reduction below $100\text{ rad/s}$). The DC velocity gain is $K_m = \frac{0.40/2.0}{0.120} = 1.667\text{ rad/(s}\cdot\text{V)}$.

Separately, suppose a synthetic two-loop signal-flow graph has two forward paths $P_1 = G_1 G_2 G_3$ and $P_2 = G_4$ where $G_1 = 2$, $G_2 = \frac{3}{s+1}$, $G_3 = \frac{1}{s+4}$, $G_4 = 0.5$, and two negative feedback loops: $L_1 = -G_1 G_2 H_1$ with $H_1 = 1$ (touching $P_1$ only), and $L_2 = -G_3 H_2$ with $H_2 = 2$ (touching $P_1$ only). Because $L_1$ and $L_2$ share no intermediate nodes, they are nontouching, so the $+L_1 L_2$ product must be retained in $\Delta$:

$$\Delta = 1 - (L_1 + L_2) + L_1 L_2 = (1 - L_1)(1 - L_2) = \left(1 + \frac{6}{s+1}\right)\left(1 + \frac{2}{s+4}\right) = \frac{(s+7)(s+6)}{(s+1)(s+4)}.$$

Path $P_1$ touches both loops ($\Delta_1 = 1$), whereas feedforward path $P_2 = 0.5$ touches neither loop ($\Delta_2 = \Delta$). Applying Mason's formula yields $T(s) = \frac{P_1 \Delta_1 + P_2 \Delta_2}{\Delta} = \frac{P_1}{\Delta} + P_2 = \frac{6}{(s+7)(s+6)} + 0.5$. Notice that dropping the nontouching $+L_1 L_2$ term would erroneously predict a different characteristic polynomial and wrong DC gain.

## 5. Model Breakdown & Physical Confounders

1. **Stiction and gear backlash:** Discontinuous Coulomb friction near $\omega = 0$ and gear deadbands lack a smooth Jacobian at the origin and trigger limit-cycle hunting invisible to linear transfer functions.
2. **Magnetic saturation and winding heating:** High armature currents saturate iron flux (lowering $K_t, K_e$), while Ohmic heating raises $R_a(T)$ by $\sim 0.4\%/^\circ\text{C}$, weakening passive damping $K_t K_e / R_a$ and lengthening $\tau_m$.
3. **Flexible-shaft resonances:** Rigid-inertia modeling fails once bandwidth nears the first torsional mode $\omega_{\text{tors}} = \sqrt{k_{\text{shaft}}(J_m + J_L)/(J_m J_L)}$, where lightly damped pole-zero pairs invert high-frequency phase.
4. **Inter-stage loading and transport lag:** Multiplying component transfer functions without checking impedance matching or fluid/thermal transport latency shifts break frequencies and adds unmodeled phase lag.

All numerical parameters and plant models here are original synthetic instructional examples and provide no physical hardware commissioning, PLC safety certification, or clinical therapeutic dosing guidance.
