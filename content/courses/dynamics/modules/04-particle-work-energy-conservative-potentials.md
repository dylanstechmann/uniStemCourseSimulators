# Particle Work–Energy, Conservative Potentials, Power, and Efficiency

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Work of a Force and the Principle of Work and Kinetic Energy

Integrating Newton's second law along a spatial path from position $\mathbf{r}_1$ to $\mathbf{r}_2$ eliminates time and yields an algebraic scalar relation between speed and displacement. The mechanical work $U_{1\to 2}$ done by a force $\mathbf{F}$ along curve $\mathcal{C}$ is the line integral:

$$U_{1\to 2} = \int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}\cdot d\mathbf{r} = \int_{s_1}^{s_2} F_t\,ds.$$

Note two immediate consequences: forces always perpendicular to the path ($\mathbf{N}\cdot d\mathbf{r} = 0$, such as normal reactions on fixed smooth tracks or magnetic Lorentz forces) perform **zero work**, and sliding Coulomb friction ($\mathbf{F}_f = -\mu_k N \hat{e}_t$) performs strictly negative work $U_f = -\mu_k N \Delta s$ along the slip distance $\Delta s$. Summing over all forces acting on a particle of mass $m$ yields the **Work–Energy Principle**:

$$T_1 + \sum U_{1\to 2} = T_2, \qquad T = \frac{1}{2}m v^2.$$

## 2. Conservative Forces, Potential Energy, and Mechanical Conservation

A force is **conservative** if its work between two points depends solely on the endpoints and is independent of the path connecting them, allowing representation as the negative gradient of a scalar potential energy $V(\mathbf{r})$:

$$U_{1\to 2}^{\text{cons}} = V_1 - V_2.$$

Two canonical engineering potentials are:
- **Uniform gravity ($y$ upward):** $V_g = m g y$.
- **Linear elastic spring (stiffness $k$, unstretched length $L_0$, deformed length $L$):** $V_e = \frac{1}{2}k\delta^2$ where $\delta = L - L_0$ (valid symmetrically in tension and compression for ideal linear springs).

Separating total work into conservative potentials and non-conservative work $U_{1\to 2}^{\text{nc}}$ (such as kinetic friction or external actuator thrust) yields:

$$T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2.$$

For 1D conservative motion, equilibrium points satisfy $dV/dx = 0$; equilibria are locally **stable** when $d^2V/dx^2 > 0$ (local potential well) and **unstable** when $d^2V/dx^2 < 0$.

## 3. Instantaneous Power and Mechanical Efficiency

Power is the rate of work transfer per unit time:

$$P = \frac{dU}{dt} = \mathbf{F}\cdot\mathbf{v} \quad [\text{W} = \text{N}\cdot\text{m/s}].$$

When a motor or hydraulic drive supplies input power $P_{\text{in}}$ to overcome dissipative gear/bearing losses while delivering useful mechanical power $P_{\text{out}} = F_{\text{load}}\,v$, overall drivetrain efficiency is $\eta = P_{\text{out}}/P_{\text{in}} \in (0, 1]$. For an accelerating hoist lifting mass $m$ upward at speed $v$ and acceleration $a$, cable tension is $T = m(g + a)$, so $P_{\text{out}} = m(g+a)v$ and $P_{\text{in}} = m(g+a)v/\eta$.

## 4. Worked Example: Sliding Block Impacting a Spring on a Rough Incline

A synthetic block of mass $m = 4.00\text{ kg}$ starts from rest at distance $d = 2.00\text{ m}$ up a $\theta = 30.0^\circ$ rough incline ($\mu_k = 0.150$, $g = 9.81\text{ m/s}^2$) and compresses a linear spring ($k = 1600\text{ N/m}$) by maximum amount $\delta$ before momentarily stopping ($T_1 = T_2 = 0$):
1. **Total travel distance:** $s_{\text{tot}} = d + \delta$, vertical drop $\Delta y = -(d+\delta)\sin\theta$, and normal force $N = mg\cos\theta$.
2. **Work–energy balance:**
   $$mg(d+\delta)\sin\theta - \mu_k mg\cos\theta\,(d+\delta) - \frac{1}{2}k\delta^2 = 0.$$
3. **Numerical substitution:** Effective net downhill force is $F_{\text{net}} = 4.00(9.81)(\sin 30^\circ - 0.150\cos 30^\circ) = 39.24(0.500 - 0.1299) = 14.523\text{ N}$. Solving $800\delta^2 - 14.523\delta - 29.045 = 0$ via the positive quadratic root yields:
   $$\delta = \frac{14.523 + \sqrt{14.523^2 + 4(800)(29.045)}}{1600} = 0.1999\text{ m}.$$

## 5. Model Assumptions and Scope Boundaries

Spring potential formulas assume linear Hookean behavior without buckling, coil bind, or hysteresis; friction work assumes constant Coulomb $\mu_k$ along the contact surface without plastic deformation. All parameters are synthetic teaching data with no actuator qualification or industrial lift safety claims.
