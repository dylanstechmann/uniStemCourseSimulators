# Linear and Angular Impulse–Momentum, Central Impact, and Oblique Collisions

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Principle of Linear Impulse and Momentum

Integrating $\sum \mathbf{F} = m\,d\mathbf{v}/dt$ over a finite time interval $[t_1, t_2]$ relates force–time history directly to velocity change:

$$m\mathbf{v}_1 + \sum \int_{t_1}^{t_2} \mathbf{F}\,dt = m\mathbf{v}_2.$$

For a system of interacting particles, internal action–reaction impulses cancel pairwise by Newton's third law. Whenever the sum of external impulses along a coordinate direction is negligible (either because external forces vanish or because collision forces are impulsive over $\Delta t \to 0$ compared to finite weights/springs), total system linear momentum along that direction is conserved: $\sum m_i \mathbf{v}_{i,1} = \sum m_i \mathbf{v}_{i,2}$.

## 2. Central Impact and Coefficient of Restitution

Consider two smooth spheres $A$ and $B$ colliding along the **line of impact** ($n$-axis perpendicular to the contact tangent plane $t$). Because the collision impulse acts internally along $n$, total momentum along $n$ is conserved:

$$m_A v_{A,n} + m_B v_{B,n} = m_A v'_{A,n} + m_B v'_{B,n}.$$

Deformation and restitution phases are summarized by Newton's **coefficient of restitution** $e \in [0, 1]$, defined as the ratio of separation impulse to deformation impulse, which simplifies to the relative normal speed ratio:

$$e = \frac{v'_{B,n} - v'_{A,n}}{v_{A,n} - v_{B,n}}.$$

Two limiting cases bound impact behavior:
- **$e = 1$ (perfectly elastic impact):** Zero mechanical energy is dissipated; kinetic energy is conserved alongside momentum.
- **$e = 0$ (perfectly plastic / sticking impact):** Both bodies share a common post-impact normal velocity $v'_{A,n} = v'_{B,n}$, maximizing normal kinetic energy dissipation.

For any $0 \le e < 1$, kinetic energy loss $\Delta T_{\text{loss}} = T_1 - T_2 > 0$ is converted into internal plastic work, heat, and acoustic waves; for a central impact, $\Delta T_{\text{loss}} = \frac{1}{2}\frac{m_A m_B}{m_A + m_B}(v_{A,n} - v_{B,n})^2 (1 - e^2)$.

## 3. Oblique Smooth Impact

In an **oblique frictionless impact**, velocities have components along both the normal line of impact ($n$) and the tangent plane ($t$). Because the contact is smooth (zero tangential impulse), each particle preserves its own tangential velocity independently:

$$v'_{A,t} = v_{A,t}, \qquad v'_{B,t} = v_{B,t}.$$

Meanwhile, the normal components $(v'_{A,n}, v'_{B,n})$ obey the exact 1D momentum conservation and restitution equations above. Recombining post-impact components gives speeds $v'_A = \sqrt{(v'_{A,n})^2 + v_{A,t}^2}$ and $v'_B = \sqrt{(v'_{B,n})^2 + v_{B,t}^2}$, altering each body's rebound angle toward or away from the tangent plane depending on $e$ and the mass ratio.

## 4. Angular Impulse and Momentum of a Particle

Taking the cross product $\mathbf{r} \times \sum\mathbf{F} = \mathbf{r} \times m\mathbf{a} = \frac{d}{dt}(\mathbf{r} \times m\mathbf{v})$ about a fixed origin $O$ defines particle angular momentum $\mathbf{H}_O = \mathbf{r} \times m\mathbf{v}$ and the angular impulse–momentum equation:

$$(\mathbf{H}_O)_1 + \sum \int_{t_1}^{t_2} \mathbf{M}_O\,dt = (\mathbf{H}_O)_2.$$

Under a purely **central force** always directed toward $O$ ($\mathbf{M}_O = \mathbf{r} \times \mathbf{F} = \mathbf{0}$), angular momentum $\mathbf{H}_O$ is strictly conserved ($r v_\theta = \text{const}$). Pulling a tethered mass inward radially reduces $r$ and speeds up $v_\theta \propto 1/r$, increasing kinetic energy $T \propto 1/r^2$ via the positive work done by the inward radial cable force.

## 5. Worked Example: Oblique Smooth Impact and Tethered Spin-Up

Suppose smooth sphere $A$ ($m_A = 2.00\text{ kg}$, $v_A = 5.00\text{ m/s}$ at $36.87^\circ$ above the $n$-axis so $v_{A,n} = 4.00\text{ m/s}$, $v_{A,t} = 3.00\text{ m/s}$) strikes stationary sphere $B$ ($m_B = 3.00\text{ kg}$) with $e = 0.700$:
1. **Normal restitution and momentum:** $2.00(4.00) = 2.00 v'_{A,n} + 3.00 v'_{B,n}$ and $v'_{B,n} - v'_{A,n} = 0.700(4.00) = 2.80\text{ m/s}$. Solving simultaneously yields $v'_{B,n} = 2.720\text{ m/s}$ and $v'_{A,n} = -0.080\text{ m/s}$.
2. **Tangential preservation:** $v'_{A,t} = 3.00\text{ m/s}$ and $v'_{B,t} = 0$.
3. **Post-impact speeds:** $v'_A = \sqrt{(-0.080)^2 + 3.00^2} = 3.001\text{ m/s}$ and $v'_B = 2.720\text{ m/s}$.

## 6. Model Assumptions and Scope Boundaries

Oblique impact equations assume rigid-body point contacts with negligible collision duration, zero tangential friction, and constant scalar $e$ independent of impact speed. Variable-mass propulsion and multi-body structural crashworthiness certification are excluded from this unit.
