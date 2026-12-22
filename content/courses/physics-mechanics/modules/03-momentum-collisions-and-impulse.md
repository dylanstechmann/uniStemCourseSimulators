# Momentum, collisions, and impulse

## Learning objectives

By the end of this reading, you should be able to:

1. Apply signed momentum conservation to a one-dimensional sticking collision when external impulse is negligible.
2. Calculate impulse as signed area under a force–time curve and relate it to momentum change with units.

## Momentum keeps direction

For a body of constant mass $m$ moving with velocity $\vec{v}$ in a declared inertial frame, linear momentum is defined as

$$
\vec{p} = m\vec{v}, \qquad \frac{d\vec{p}}{dt} = m\frac{d\vec{v}}{dt} = \vec{F}_{\mathrm{net}}.
$$

Momentum is a vector. In one dimension, choose a positive axis and retain the sign of each velocity: $p_x = m v_x$. A negative velocity means momentum points opposite the positive direction. The SI unit is $\mathrm{kg\cdot m/s}$. Unlike kinetic energy, momentum is linear in velocity rather than quadratic in speed, so equal speeds in opposite directions produce equal-magnitude, opposite-sign momenta that sum to zero.

For the preserved collision item, a $m_1 = 0.10\,\mathrm{kg}$ cart moves at $v_{1i} = +5\,\mathrm{m/s}$ and sticks to a stationary $m_2 = 0.40\,\mathrm{kg}$ cart ($v_{2i} = 0$). Treat both carts together as the system during the brief collision. If net external impulse during contact is negligible, total momentum before and after contact is conserved:

$$
\begin{aligned}
P_i &= m_1 v_{1i} + m_2 v_{2i} = (0.10\,\mathrm{kg})(+5\,\mathrm{m/s}) + (0.40\,\mathrm{kg})(0) = +0.50\,\mathrm{kg\cdot m/s}, \\
P_f &= (m_1 + m_2) v_f = P_i \implies v_f = \frac{+0.50\,\mathrm{kg\cdot m/s}}{0.10\,\mathrm{kg} + 0.40\,\mathrm{kg}} = \frac{+0.50\,\mathrm{kg\cdot m/s}}{0.50\,\mathrm{kg}} = +1.0\,\mathrm{m/s}.
\end{aligned}
$$

The positive sign indicates motion in the initial cart's direction. Adding speed magnitudes instead of signed velocities would lose the directional information needed to conserve momentum.

## When is momentum conserved?

Momentum conservation is a statement about a defined system of particles, not an isolated object in every circumstance. Summing Newton's second law over all $N$ bodies in a fixed-mass system, the internal interaction forces cancel pairwise by Newton's third law ($\vec{F}_{ij} + \vec{F}_{ji} = \vec{0}$):

$$
\begin{aligned}
\frac{d\vec{P}_{\mathrm{system}}}{dt} &= \sum_{i=1}^{N} \frac{d\vec{p}_i}{dt} = \sum_{i=1}^{N} \vec{F}_{i,\mathrm{ext}} + \underbrace{\sum_{i \neq j} \vec{F}_{ij}}_{=\,\vec{0}} = \vec{F}_{\mathrm{ext}}, \\
\Delta\vec{P}_{\mathrm{system}} &= \int_{t_i}^{t_f} \vec{F}_{\mathrm{ext}}(t)\,dt = \vec{J}_{\mathrm{external}}.
\end{aligned}
$$

Forces the two carts exert on one another are internal to the combined system; their impulses cancel in the total. A net external force acting for a non-negligible time changes the system momentum by $\vec{J}_{\mathrm{external}}$. The conservation approximation ($\Delta\vec{P}_{\mathrm{system}} \approx \vec{0}$) is useful for a short collision when external effects, such as track friction or gravity along an incline, contribute negligible impulse compared with the internal interaction impulses being studied. If that comparison is not justified, keep $\vec{J}_{\mathrm{external}}$ in the balance instead of declaring momentum conserved. Later work develops system boundaries and separate force contributions in greater detail.

## Impulse is accumulated force over time

The impulse delivered to a body over an interval $[t_i, t_f]$ is the time integral of net force:

$$
\vec{J} = \int_{t_i}^{t_f} \vec{F}_{\mathrm{net}}(t)\,dt = \int_{t_i}^{t_f} \frac{d\vec{p}}{dt}\,dt = \vec{p}(t_f) - \vec{p}(t_i) = \Delta\vec{p}.
$$

This is the **impulse–momentum theorem**. It applies to a changing force as well as a constant one. On a force-versus-time graph, signed area gives impulse: area above the zero-force line contributes positive impulse for the chosen direction; area below contributes negative impulse. The net signed area determines $\Delta\vec{p}$.

For a force that remains constant over $\Delta t = t_f - t_i$, $\vec{J} = \vec{F}\Delta t$. For a varying force, a force–time integral or a geometric area is required, and the time-averaged net force is defined by

$$
\vec{F}_{\mathrm{avg}} = \frac{\vec{J}}{\Delta t} = \frac{1}{t_f - t_i} \int_{t_i}^{t_f} \vec{F}_{\mathrm{net}}(t)\,dt.
$$

Average force preserves total impulse ($\vec{F}_{\mathrm{avg}}\Delta t = \vec{J}$) but does not specify the force at each instant. This lesson introduces that distinction without using an average as a peak-load or safety estimate.

For the preserved triangular pulse, force rises linearly from $0$ to $F_{\max} = 200\,\mathrm{N}$ over $T = 0.020\,\mathrm{s}$ (so $F(t) = (F_{\max}/T)\,t$ on $0 \le t \le T$) and then returns to zero. Integrating or taking the triangle area yields

$$
\begin{aligned}
J &= \int_{0}^{0.020\,\mathrm{s}} \frac{200\,\mathrm{N}}{0.020\,\mathrm{s}}\,t\,dt = \frac{1}{2}(0.020\,\mathrm{s})(200\,\mathrm{N}) = +2.0\,\mathrm{N\cdot s}, \\
F_{\mathrm{avg}} &= \frac{J}{\Delta t} = \frac{2.0\,\mathrm{N\cdot s}}{0.020\,\mathrm{s}} = 100\,\mathrm{N}.
\end{aligned}
$$

The pulse points in the positive direction, so the impulse is $+2.0\,\mathrm{N\cdot s}$. If that is the only significant impulse on a body, momentum increases by $+2.0\,\mathrm{kg\cdot m/s}$. The average force over the 0.020 s pulse is 100 N, even though the peak force is $200\,\mathrm{N}$. Dimensional analysis checks immediately:

$$
[\mathrm{N\cdot s}] = \left(\mathrm{kg\cdot m/s^2}\right)\mathrm{s} = \mathrm{kg\cdot m/s},
$$

matching the SI unit of linear momentum.

Read the graph's axes before computing its area: force is on the vertical axis and time on the horizontal axis, so area has units $\mathrm{N\cdot s}$. A rectangular pulse of height $F_0$ and duration $T$ has area $F_0 T$; a triangular pulse with peak $F_{\max}$ over the same width has area $\frac{1}{2} F_{\max} T$. Treating a triangular peak as if it acted constantly for the whole interval doubles the impulse. If a force later points in the opposite direction, subtract that below-axis area from the earlier positive area. The final momentum is the initial momentum plus the signed net impulse.

## A change of direction can make impulse larger

Suppose a synthetic $m = 0.15\,\mathrm{kg}$ ball changes velocity from $v_i = +8\,\mathrm{m/s}$ to $v_f = -4\,\mathrm{m/s}$. Its momentum change and required net impulse are

$$
\Delta p = m(v_f - v_i) = (0.15\,\mathrm{kg})\bigl(-4\,\mathrm{m/s} - 8\,\mathrm{m/s}\bigr) = (0.15\,\mathrm{kg})(-12\,\mathrm{m/s}) = -1.8\,\mathrm{kg\cdot m/s} = -1.8\,\mathrm{N\cdot s}.
$$

The negative sign indicates an impulse opposite the positive direction. The speed changed by $|4 - 8| = 4\,\mathrm{m/s}$, but the velocity changed by $-12\,\mathrm{m/s}$ because the ball reversed direction. Subtract final and initial velocities in the order $v_f - v_i$. Using only the difference in speed would miss the reversal and give an incorrect impulse.

## Momentum and kinetic energy answer different questions

In the sticking-cart example, total momentum is conserved under the stated negligible-external-impulse approximation. Yet computing the initial and final translational kinetic energies directly gives

$$
\begin{aligned}
K_i &= \frac{1}{2} m_1 v_{1i}^2 + \frac{1}{2} m_2 v_{2i}^2 = \frac{1}{2}(0.10\,\mathrm{kg})(5\,\mathrm{m/s})^2 + 0 = 1.25\,\mathrm{J}, \\
K_f &= \frac{1}{2}(m_1 + m_2) v_f^2 = \frac{1}{2}(0.50\,\mathrm{kg})(1.0\,\mathrm{m/s})^2 = 0.25\,\mathrm{J}, \\
\Delta K &= K_f - K_i = 0.25\,\mathrm{J} - 1.25\,\mathrm{J} = -1.0\,\mathrm{J}.
\end{aligned}
$$

The translational kinetic-energy decrease is 1.0 J ($80\%$ of $K_i$ is converted out of bulk translation). Momentum conservation does not imply kinetic-energy conservation. More generally, for a one-dimensional sticking collision between mass $m_1$ moving at $v_{1i}$ and stationary mass $m_2$, the fraction of kinetic energy lost is

$$
\frac{K_i - K_f}{K_i} = 1 - \frac{m_1}{m_1 + m_2} = \frac{m_2}{m_1 + m_2} = \frac{0.40}{0.50} = 0.80.
$$

An **elastic collision** conserves both total momentum and kinetic energy for the selected system. In an **inelastic collision**, total momentum can still be conserved while some organized translational kinetic energy changes into deformation, thermal energy, sound, rotation, or other internal forms. A collision where objects remain together is **perfectly inelastic**. Total energy remains conserved when all stores and transfers are counted; the kinetic-energy change alone does not identify where energy went.

## Common checks and limits

- Choose a positive direction before adding momenta or integrating force.
- Use $v_f - v_i$, not a difference of speed magnitudes, for $\Delta p = m(v_f - v_i)$.
- Conserve the total momentum of the declared system only when external impulse $\vec{J}_{\mathrm{external}}$ is negligible for the accuracy needed.
- Treat force–time area as signed area; a force pulse below zero reduces momentum in the positive direction.
- Distinguish impulse, measured in $\mathrm{N\cdot s}$, from force, measured in $\mathrm{N}$.
- An average force and impulse do not reveal a unique peak-force history or predict tissue injury.

This reading uses one-dimensional, fixed-mass examples and stated collision boundaries. Real force histories can be irregular, and measured external forces may not be negligible. The later impact unit compares stopping-time and stopping-distance models, but neither simple average alone is a validated injury model.

## Further study

These link-only OpenStax University Physics Volume 1 sections provide more detail on [linear momentum](https://openstax.org/books/university-physics-volume-1/pages/9-1-linear-momentum), [impulse and collisions](https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions), and [conservation of linear momentum](https://openstax.org/books/university-physics-volume-1/pages/9-3-conservation-of-linear-momentum). This lesson uses original wording and calculations; no source prose, examples, problems, figures, or datasets are reproduced.
