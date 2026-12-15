# Particle Equilibrium in 2D & 3D, Cables, Linear Springs, and Free-Body Diagrams

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Free-Body Diagrams and Concurrent Equilibrium Equations

A body modeled as a particle has negligible spatial extent compared with the geometry of the system, so all applied forces act concurrently through a single point. Because concurrent forces generate zero net moment about that point, rotational balance is identically satisfied and static equilibrium reduces to vanishing resultant force:

$$\sum \mathbf{F} = \mathbf{0} \implies \sum F_x = 0, \quad \sum F_y = 0 \quad (\text{2D}), \qquad \sum F_x = 0, \quad \sum F_y = 0, \quad \sum F_z = 0 \quad (\text{3D}).$$

Every reliable statics solution begins by drawing an explicit **free-body diagram (FBD)** of the isolated particle. Cutting every supporting cable, link, or spring removes the physical surroundings and replaces each severed connection with its force vector acting on the particle. Flexible cables can carry only axial tension ($T \ge 0$) directed away from the particle; if solving equilibrium produces a negative cable tension, the assumed geometry cannot sustain that load without going slack.

## 2. Smooth Pulleys and Linear Elastic Springs

An ideal frictionless pulley redirects a continuous light rope without changing its tensile magnitude. Summing moments about the pulley's frictionless axle shows that tension $T$ on the incoming span equals tension $T$ on the outgoing span, even across angled redirects.

Linear elastic springs couple force magnitude to geometry through Hooke's law:

$$F_s = k\,\Delta L = k\,(L - L_0),$$

where $k$ is the spring stiffness ($\text{N/m}$), $L_0$ is the unstretched free length, and $L$ is the deformed length under load. When a particle moves significantly under load, equilibrium equations must be evaluated in the **deformed** geometric configuration rather than the initial unstretched state.

## 3. Three-Dimensional Concurrent Systems

In 3D particle systems—such as an aerial sensor pod suspended by three cables—three scalar equations ($\sum F_x = 0, \sum F_y = 0, \sum F_z = 0$) allow solving at most three unknown scalar magnitudes. Symmetry simplifies coupled algebra whenever anchor coordinates share equal elevation angles and regular azimuthal spacing around the load axis.

## 4. Worked Example: Synthetic Ring, Cable, and Spring Balance

Suppose a $1000\text{ N}$ synthetic instrument package hangs vertically from a small ring $A$ restrained by a horizontal linear spring ($k = 2000\text{ N/m}$, unstretched length $L_0 = 0.50\text{ m}$) pulling left and an anchored cable rising to the right along a $3$-horizontal to $4$-vertical slope ($\sin\theta = 4/5$, $\cos\theta = 3/5$):

1. **Isolate ring $A$:** Draw $W = 1000\text{ N}$ downward, spring force $F_s$ pulling left ($-x$), and cable tension $T$ pulling up-right along $(3/5\,\hat{\mathbf{i}} + 4/5\,\hat{\mathbf{j}})$.
2. **Vertical force balance:** $\sum F_y = T\,(4/5) - 1000 = 0 \implies T = 1250\text{ N} > 0$ (valid tension).
3. **Horizontal force balance and spring stretch:** $\sum F_x = T\,(3/5) - F_s = 0 \implies F_s = 1250(0.60) = 750\text{ N}$. Applying Hooke's law gives $\Delta L = F_s / k = 750 / 2000 = 0.375\text{ m}$, so the stretched spring length is $0.875\text{ m}$.

## 5. Model Assumptions and Scope Boundaries

Particle equilibrium neglects member bending stiffness, cable self-weight catenary sag, pulley bearing friction, and dynamic oscillation. All numerical examples are synthetic teaching models and provide no rigging certification, equipment load-chart approval, or PE structural sign-off.
