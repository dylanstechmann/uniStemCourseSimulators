# Work, momentum and system boundaries

## Learning objectives

1. Apply momentum and energy balances to a selected collision system.
2. Distinguish net impulse from a contact-force contribution when gravity acts.
3. Calculate work for a position-dependent force and qualify what averages establish.

## Conservation starts with a boundary

Momentum conservation applies to a defined system when its net external impulse $\vec{J}_{\mathrm{ext}} = \int_{t_i}^{t_f} \vec{F}_{\mathrm{ext}}(t)\,dt$ is negligible over the chosen interval. Internal interaction forces transfer momentum between subsystems without altering their sum, because $\vec{F}_{12} + \vec{F}_{21} = \vec{0}$ by Newton's third law. That statement does not make any individual part's momentum constant. Draw the system boundary first and classify every force as internal or external.

Consider a synthetic one-dimensional sticking collision between $m_1 = 0.20\,\mathrm{kg}$ moving at $v_{1i} = +3.0\,\mathrm{m/s}$ and $m_2 = 0.30\,\mathrm{kg}$ moving at $v_{2i} = -1.0\,\mathrm{m/s}$, with negligible external impulse during contact. Conserving total signed linear momentum of the two-body system gives

$$
\begin{aligned}
P_i &= m_1 v_{1i} + m_2 v_{2i} = (0.20\,\mathrm{kg})(+3.0\,\mathrm{m/s}) + (0.30\,\mathrm{kg})(-1.0\,\mathrm{m/s}) \\
    &= 0.60\,\mathrm{kg\cdot m/s} - 0.30\,\mathrm{kg\cdot m/s} = +0.30\,\mathrm{kg\cdot m/s}, \\
v_f &= \frac{P_i}{m_1 + m_2} = \frac{+0.30\,\mathrm{kg\cdot m/s}}{0.20\,\mathrm{kg} + 0.30\,\mathrm{kg}} = +0.60\,\mathrm{m/s}.
\end{aligned}
$$

Adding speed magnitudes instead of signed velocities would erase the opposing initial directions. Evaluating the translational kinetic energies before and after the collision separately reveals

$$
\begin{aligned}
K_i &= \frac{1}{2} m_1 v_{1i}^2 + \frac{1}{2} m_2 v_{2i}^2 = \frac{1}{2}(0.20)(3.0)^2 + \frac{1}{2}(0.30)(-1.0)^2 = 0.90\,\mathrm{J} + 0.15\,\mathrm{J} = 1.05\,\mathrm{J}, \\
K_f &= \frac{1}{2}(m_1 + m_2) v_f^2 = \frac{1}{2}(0.50)(0.60)^2 = 0.09\,\mathrm{J}, \\
\Delta K &= K_f - K_i = 0.09\,\mathrm{J} - 1.05\,\mathrm{J} = -0.96\,\mathrm{J}.
\end{aligned}
$$

The translational kinetic-energy reduction is $0.96\,\mathrm{J}$ even though momentum is conserved. Internal plastic deformation, thermal energy, sound, or other unmodeled internal stores can account for that reduction; this paper collision does not identify their individual partitions.

## A collision does not conserve every quantity

An elastic collision adds a kinetic-energy conservation constraint ($K_f = K_i$), whereas a sticking (perfectly inelastic) collision maximizes the mechanical kinetic energy converted out of bulk translation subject to $P_f = P_i$. Total energy conservation is broader than conservation of mechanical kinetic energy alone. A reported non-conservation of momentum requires checking external impulses, mass transfer across the boundary, and the inertial frame rather than treating every discrepancy as arithmetic error.

For any fixed-mass system, the center-of-mass velocity is

$$
\vec{v}_{\mathrm{cm}} = \frac{\vec{P}}{M} = \frac{m_1\vec{v}_1 + m_2\vec{v}_2}{m_1 + m_2},
$$

which equals $+0.60\,\mathrm{m/s}$ both before and after contact in this closed collision. Under $\vec{F}_{\mathrm{ext}} = \vec{0}$, $\vec{v}_{\mathrm{cm}}$ remains constant even as individual body velocities change. Shifting to a different inertial frame changes individual momenta and kinetic energies consistently, while frame-invariant properties — including the relative speed $|v_{1i} - v_{2i}| = 4.0\,\mathrm{m/s}$ and the kinetic-energy loss $|\Delta K| = \tfrac{1}{2}\mu(v_{1i} - v_{2i})^2 = 0.96\,\mathrm{J}$ — remain invariant.

## Impulse concerns the force sum

Impulse is the time integral of the **net** external force on a fixed-mass body: $\vec{J}_{\mathrm{net}} = \int_{t_i}^{t_f} \vec{F}_{\mathrm{net}}(t)\,dt = \Delta\vec{p}$. Suppose a separate synthetic $m = 2.0\,\mathrm{kg}$ mass moves downward at $5.0\,\mathrm{m/s}$ and is brought to rest over $\Delta t = 0.10\,\mathrm{s}$ by a floor contact force while gravity ($g = 9.81\,\mathrm{m/s^2}$) continues acting downward. Choose upward ($+\hat{\jmath}$) as positive, so $v_i = -5.0\,\mathrm{m/s}$ and $v_f = 0$. Because $F_{\mathrm{net},y}(t) = F_{\mathrm{contact}}(t) - mg$, integrating over $[0, \Delta t]$ separates net impulse from contact impulse:

$$
\begin{aligned}
J_{\mathrm{net}} &= \Delta p_y = m(v_f - v_i) = (2.0\,\mathrm{kg})\bigl(0 - (-5.0\,\mathrm{m/s})\bigr) = +10.0\,\mathrm{kg\cdot m/s}, \\
\bar{F}_{\mathrm{net}} &= \frac{J_{\mathrm{net}}}{\Delta t} = \frac{+10.0\,\mathrm{N\cdot s}}{0.10\,\mathrm{s}} = +100\,\mathrm{N}, \\
J_g &= -mg\,\Delta t = -(2.0\,\mathrm{kg})(9.81\,\mathrm{m/s^2})(0.10\,\mathrm{s}) = -1.962\,\mathrm{N\cdot s}, \\
J_{\mathrm{contact}} &= J_{\mathrm{net}} - J_g = +10.0\,\mathrm{N\cdot s} + 1.962\,\mathrm{N\cdot s} = +11.962\,\mathrm{N\cdot s}, \\
\bar{F}_{\mathrm{contact}} &= \frac{J_{\mathrm{contact}}}{\Delta t} = \bar{F}_{\mathrm{net}} + mg = 100\,\mathrm{N} + 19.62\,\mathrm{N} = 119.62\,\mathrm{N}.
\end{aligned}
$$

The upward contact average exceeds the net average by the body's weight $mg = 19.62\,\mathrm{N}$. These are time averages over the declared $0.10\,\mathrm{s}$ interval, not a peak force or an injury threshold; the result applies to a synthetic point mass, with no biological load recommendation.

The preserved impact lesson uses brief-stop approximations where $mg$ is small relative to $\bar{F}_{\mathrm{net}}$. Writing the exact ratio makes the approximation criterion transparent:

$$
\frac{|J_g|}{|J_{\mathrm{net}}|} = \frac{mg\,\Delta t}{m|\Delta v|} = \frac{g\,\Delta t}{|\Delta v|} = \frac{(9.81\,\mathrm{m/s^2})(0.10\,\mathrm{s})}{5.0\,\mathrm{m/s}} = 0.1962 \approx 20\%.
$$

Omitting gravitational impulse is justified only when $g\,\Delta t / |\Delta v| \ll 1$ for the required precision. A longer stopping interval makes gravity more important proportionally even while the net average force needed for the same momentum change decreases.

## Work uses displacement rather than time

For a synthetic one-dimensional horizontal force $F(x) = 4 + 2x\;\mathrm{N}$ (with $x$ in metres) acting on a particle displaced from $x_i = 0$ to $x_f = 3\,\mathrm{m}$, the work done is the spatial integral

$$
W = \int_{0}^{3} (4 + 2x)\,dx = \Bigl[4x + x^2\Bigr]_{0}^{3} = 4(3) + 3^2 = 12 + 9 = 21\,\mathrm{J}.
$$

If $F(x)$ is the net force on a synthetic $m = 2.0\,\mathrm{kg}$ particle starting from rest ($v_i = 0$), applying the work–energy theorem $W_{\mathrm{net}} = \frac{1}{2} m v_f^2$ yields

$$
\frac{1}{2}(2.0\,\mathrm{kg})\,v_f^2 = 21\,\mathrm{J} \implies v_f = \sqrt{\frac{2(21\,\mathrm{J})}{2.0\,\mathrm{kg}}} = \sqrt{21}\,\mathrm{m/s} \approx 4.582576\,\mathrm{m/s}.
$$

Because $F(x)$ grows linearly from $4\,\mathrm{N}$ to $10\,\mathrm{N}$, multiplying the initial value $4\,\mathrm{N}$ by $3\,\mathrm{m}$ gives only $12\,\mathrm{J}$ and understates the work; the spatial average is $\bar{F}_x = W/\Delta x = 21/3 = 7\,\mathrm{N}$.

This spatial work integral $W = \int F\,dx$ is fundamentally distinct from a temporal impulse $J = \int F\,dt$, with distinct units ($\mathrm{J} = \mathrm{N\cdot m}$ versus $\mathrm{N\cdot s}$). Moreover, the displacement-averaged force and time-averaged force generally differ whenever speed varies over the trajectory:

$$
\bar{F}_x = \frac{1}{\Delta x}\int_{x_i}^{x_f} F(x)\,dx = \frac{\Delta K}{\Delta x}, \qquad \bar{F}_t = \frac{1}{\Delta t}\int_{t_i}^{t_f} F(t)\,dt = \frac{\Delta p}{\Delta t}.
$$

A specified force–position curve $F(x)$ does not by itself specify elapsed time $\Delta t$ without integrating $dt = dx/v(x)$ from the dynamical equation. Using the same English word "average" does not make $\bar{F}_x$ and $\bar{F}_t$ interchangeable.

For conservative forces, work can be represented through a potential energy ($W_c = -\Delta U$) under the required path-independence conditions. A dissipative force transfers mechanical energy to internal/thermal stores, and a prescribed external driver can add mechanical energy. Decide whether each interaction counts as external work or internal potential-energy change according to the declared system boundary, and never double-count the same interaction.

## What can be inferred from averages

Equal impulse $\vec{J}$ can arise from very different force histories $F(t)$: a narrow high-amplitude spike and a broad low-amplitude plateau can share the same time integral while having very different peak forces $F_{\max}$. Likewise, equal net work $W$ can arise from distinct spatial force profiles $F(x)$. Neither integral alone establishes local contact stress, deformation distribution, or material failure.

The free-body diagram and sensor reading must also share compatible intervals and system boundaries. A force plate measures one external contact component, whereas $\Delta\vec{p}$ reflects the net sum including gravity and any other supports. A disagreement between sensor impulse and $\Delta\vec{p}$ can reveal an omitted interaction or a baseline/calibration bias; calibrating one channel does not automatically validate the entire mechanical model.

## Worked example

**Problem.** Combine the three system-boundary calculations: (a) the sticking collision ($m_1 = 0.20\,\mathrm{kg}$ at $+3.0\,\mathrm{m/s}$, $m_2 = 0.30\,\mathrm{kg}$ at $-1.0\,\mathrm{m/s}$), (b) the $2.0\,\mathrm{kg}$ vertical stop from $-5.0\,\mathrm{m/s}$ in $0.10\,\mathrm{s}$, and (c) the variable-force displacement $F(x) = 4 + 2x\;\mathrm{N}$ over $[0, 3\,\mathrm{m}]$ for a $2.0\,\mathrm{kg}$ particle initially at rest.

**Step 1 (collision balance).** Sum signed initial momenta ($P_i = +0.30\,\mathrm{kg\cdot m/s}$), divide by total mass $0.50\,\mathrm{kg}$ to find $v_f = +0.60\,\mathrm{m/s}$, and evaluate kinetic energies separately ($K_i = 1.05\,\mathrm{J}$, $K_f = 0.09\,\mathrm{J}$) to record the $0.96\,\mathrm{J}$ mechanical-energy reduction.

**Step 2 (net versus contact impulse).** Compute net impulse $J_{\mathrm{net}} = \Delta p = +10.0\,\mathrm{N\cdot s}$ ($\bar{F}_{\mathrm{net}} = +100\,\mathrm{N}$), then add back the opposing gravitational impulse magnitude $mg\Delta t = 1.962\,\mathrm{N\cdot s}$ to recover $J_{\mathrm{contact}} = +11.962\,\mathrm{N\cdot s}$ and $\bar{F}_{\mathrm{contact}} = 119.62\,\mathrm{N}$.

**Step 3 (variable-force work).** Integrate $W = \int_0^3 (4 + 2x)\,dx = 21\,\mathrm{J}$ and solve $\frac{1}{2}(2.0)v_f^2 = 21\,\mathrm{J}$ for the positive endpoint speed $v_f = \sqrt{21} \approx 4.582576\,\mathrm{m/s}$.

## Common mistakes

Do not claim kinetic-energy conservation for every collision, or equate a one-body contact force with the net force when gravity acts. Keep impulse ($\int F\,dt$) and work ($\int F\,dx$) integrals, signs, units, and weighting variables distinct. Averages over time or distance do not determine peak forces or material failure thresholds.

## Limits of this lesson

Masses, forces, collisions and stops are synthetic models. No real tissue property, protective-device rating, failure threshold or handling procedure is supplied. The selected balances assume fixed masses and stated external conditions. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
