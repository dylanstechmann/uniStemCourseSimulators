# Magnetic forces and induction

## Learning objectives

By the end of this reading, you should be able to:

1. Calculate induced-emf magnitude from a changing magnetic flux and account for the number of coil turns.
2. Apply Faraday's and Lenz's laws to relate changing flux to induced-emf magnitude and direction.

## Magnetic force on a moving charge

A charge $q$ moving with velocity $\mathbf{v}$ through a magnetic field $\mathbf{B}$ experiences a magnetic Lorentz force perpendicular to both $\mathbf{v}$ and $\mathbf{B}$:

$$
\mathbf{F}_B = q(\mathbf{v} \times \mathbf{B}), \qquad |\mathbf{F}_B| = |q|\,v\,B\sin\theta,
$$

where $\theta$ is the angle between velocity $\mathbf{v}$ and field $\mathbf{B}$. The force vanishes when velocity is parallel or antiparallel to the field ($\theta = 0$ or $\pi$) and reaches its maximum when $\mathbf{v} \perp \mathbf{B}$ ($\theta = \pi/2$). The cross product determines direction: for a positive charge ($q > 0$), use the right-hand rule for $\mathbf{v} \times \mathbf{B}$; for a negative charge ($q < 0$), reverse that direction.

Because $\mathbf{v} \times \mathbf{B}$ is strictly orthogonal to $\mathbf{v}$, the instantaneous mechanical power delivered by the magnetic part of the Lorentz force to an isolated point charge is identically zero:

$$
P_B = \mathbf{F}_B \cdot \mathbf{v} = q(\mathbf{v} \times \mathbf{B}) \cdot \mathbf{v} = 0 \implies \frac{dK}{dt} = 0.
$$

In a magnetic-only model, $\mathbf{F}_B$ can change the direction of motion without changing speed or kinetic energy. This statement applies to the magnetic force on a point charge. It does not imply that a motor, coil, or complete circuit cannot exchange energy; those systems include currents, electric forces, power supplies, and mechanical constraints.

A current is organized charge motion, so a straight wire segment carrying steady current $I$ in a uniform field $\mathbf{B}$ also experiences a magnetic force. Summing $dq(\mathbf{v}_d \times \mathbf{B}) = I(d\boldsymbol{\ell} \times \mathbf{B})$ along a straight segment represented by vector $\mathbf{L}$ directed along conventional current gives

$$
\mathbf{F} = I(\mathbf{L} \times \mathbf{B}), \qquad |\mathbf{F}| = I L B \sin\theta.
$$

The direction depends on current orientation and field orientation. The relation describes the selected segment; to find the net force on a complete loop, account for all segments and the field over them. A later week develops signed vector components and force/work distinctions more fully.

## Magnetic flux through a loop

Magnetic flux $\Phi_B$ summarizes how much magnetic field passes through an oriented open surface $S$. For a uniform field $\mathbf{B}$ and a flat loop of area $A$ with unit normal $\hat{\mathbf{n}}$ making angle $\theta$ with $\mathbf{B}$,

$$
\Phi_B = \iint_S \mathbf{B} \cdot d\mathbf{A} = B A \cos\theta, \qquad 1\,\mathrm{Wb} = 1\,\mathrm{T}\cdot\mathrm{m}^2.
$$

Flux is largest when the field is perpendicular to the loop plane ($\theta = 0$, $\mathbf{B} \parallel \hat{\mathbf{n}}$) and zero when the field lies in its plane ($\theta = \pi/2$). The SI unit is the weber ($\mathrm{Wb}$).

Flux depends on field strength $B$, loop area $A$, and orientation $\theta$. It can change if the field's magnitude or direction changes, if the loop's area changes, or if the loop rotates relative to the field. A magnetic field can pass through a stationary loop without inducing an emf if the flux remains constant ($d\Phi_B/dt = 0$). It is the rate of change in flux that matters for Faraday's law.

## Faraday's law: changing flux induces emf

Faraday's law relates induced electromotive force (emf) around a closed contour $\partial S$ to the time rate of change of magnetic flux through the spanning surface $S$. For a tightly wound coil of $N$ turns with identical flux $\Phi_B$ through each turn, total flux linkage is $\Lambda = N\Phi_B$, and

$$
\mathcal{E} = \oint_{\partial S} \mathbf{E}_{\text{ind}} \cdot d\boldsymbol{\ell} = -N\,\frac{d\Phi_B}{dt} = -\frac{d\Lambda}{dt}.
$$

For a finite interval $\Delta t$ with an approximately uniform flux change $\Delta\Phi_B$ per turn, the average emf magnitude and SI unit check are

$$
|\mathcal{E}| = N\,\frac{|\Delta\Phi_B|}{\Delta t}, \qquad \frac{\mathrm{Wb}}{\mathrm{s}} = \frac{\mathrm{T}\cdot\mathrm{m}^2}{\mathrm{s}} = \mathrm{V}.
$$

The turn count $N$ multiplies the flux change per turn; do not multiply by $N$ again if the supplied quantity is already total flux linkage $\Lambda = N\Phi_B$.

Evaluating the two synthetic coil examples directly from $|\mathcal{E}| = N|\Delta\Phi_B|/\Delta t$:

$$
\begin{aligned}
N = 50,\; \Delta\Phi_B = 0.004\,\mathrm{Wb},\; \Delta t = 0.02\,\mathrm{s} &\implies |\mathcal{E}| = 50 \times \frac{0.004\,\mathrm{Wb}}{0.02\,\mathrm{s}} = 10\,\mathrm{V}, \\
N = 50,\; \Delta\Phi_B = 2.0 \times 10^{-3}\,\mathrm{Wb},\; \Delta t = 0.10\,\mathrm{s} &\implies |\mathcal{E}| = 50 \times \frac{2.0 \times 10^{-3}\,\mathrm{Wb}}{0.10\,\mathrm{s}} = 1.0\,\mathrm{V}.
\end{aligned}
$$

These are open-circuit voltage (emf) predictions. A sustained induced current also requires a closed conducting path and depends on the circuit's impedance.

The minus sign encodes Lenz's law. It sets a direction relative to the chosen surface normal $\hat{\mathbf{n}}$ and right-hand loop orientation:

$$
\begin{aligned}
\frac{d\Phi_B}{dt} > 0 &\implies \mathcal{E} < 0 \quad (\text{induced } \mathbf{B}_{\text{ind}} \text{ opposes } +\hat{\mathbf{n}}), \\
\frac{d\Phi_B}{dt} < 0 &\implies \mathcal{E} > 0 \quad (\text{induced } \mathbf{B}_{\text{ind}} \text{ reinforces } +\hat{\mathbf{n}}).
\end{aligned}
$$

If a magnetic flux into the page is increasing, the induced current creates a field out of the page to oppose that increase. If the into-page flux is decreasing, the induced field points into the page to oppose the decrease. Thus Lenz's law opposes the **change in flux**, not necessarily the original field.

## Direction reasoning without losing the sign

To reason about direction, first choose a unit normal $\hat{\mathbf{n}}$ for the loop and state which direction counts as positive flux (with positive contour circulation linked to $\hat{\mathbf{n}}$ by the right-hand rule). Next decide whether that signed flux $\Phi_B$ is increasing or decreasing. Lenz's law gives the direction of the induced field that resists the change. The right-hand rule then gives the current direction that would create that field, if the loop is closed. Finally, the chosen orientation determines the sign of $\mathcal{E}$ in Faraday's equation. A numerical question asking only for emf magnitude needs $|\mathcal{E}|$; dropping the minus sign is not a mistake when direction is not requested.

This sequence separates three ideas that are easy to conflate: the externally applied field $\mathbf{B}_{\text{ext}}$, the flux $\Phi_B$ through the loop, and the field $\mathbf{B}_{\text{ind}}$ created by the induced current. The induced effect does not erase the external source; it resists the change that produced it. Energy conservation is consistent with this opposition: sustaining a changing flux against an induced response requires energy transfer from the external agent or source.

## What induction does and does not tell you

A changing flux can induce a voltage even when a loop is open, but a steady current requires a closed conducting path. The Faraday calculation alone does not provide the total current, heating, or mechanical response; those require the circuit elements and boundary conditions. Likewise, force direction on a moving charge and induced-emf direction are different calculations. The first uses $q(\mathbf{v} \times \mathbf{B})$; the second uses a signed flux change $-N\,d\Phi_B/dt$ and Lenz's law.

Pickup coils, generators, and inductive sensors use these relations to convert relative motion or changing fields into voltage. Their real output depends on coil geometry, the time course of the field, winding resistance, connected loads, and measurement circuitry. This introductory model establishes the physical relation but does not predict a particular device's performance. The later induction lessons treat moving conductors, Lenz signs, inductor energy, flow measurement, and current limits in more detail.

## Common checks

- For a negative charge, reverse the positive-charge right-hand-rule force direction in $\mathbf{F}_B = q(\mathbf{v} \times \mathbf{B})$.
- Use the angle $\theta$ between $\mathbf{B}$ and the surface normal $\hat{\mathbf{n}}$ in $\Phi_B = B A \cos\theta$.
- Check whether the question gives flux per turn $\Phi_B$ or total flux linkage $N\Phi_B$ before multiplying by $N$.
- Calculate $\mathrm{Wb/s}$ to confirm the induced-emf unit is volts.
- Use an absolute value $|\mathcal{E}|$ for a requested magnitude; use the chosen orientation and Lenz's law when direction or sign is needed.
- Oppose a flux **change**, not automatically the direction of the external magnetic field.
- Do not infer a current from an induced emf without knowing whether a conducting path is closed and what impedance it contains.

## Further study

These link-only OpenStax University Physics Volume 2 sections provide more detail: [11.3 Motion of a Charged Particle in a Magnetic Field](https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field), [11.4 Magnetic Force on a Current-Carrying Conductor](https://openstax.org/books/university-physics-volume-2/pages/11-4-magnetic-force-on-a-current-carrying-conductor), and [13.1 Faraday's Law](https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law). This lesson uses original wording and calculations; no source prose, figures, examples, problem wording, or datasets are reproduced.
