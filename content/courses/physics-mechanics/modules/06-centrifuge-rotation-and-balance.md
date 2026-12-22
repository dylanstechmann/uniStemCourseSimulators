# Uniform circular motion and rigid-body rotation: an ideal centrifuge model

A centrifuge provides a concrete setting for circular-motion and rotational-dynamics calculations. This lesson uses only stipulated point-mass and rigid-body models with invented values. It predicts accelerations, energies, torques, and idealized support loads; it does not model a specimen or prescribe equipment operation.

## Learning objectives

By the end of this lesson, you should be able to:

1. Convert rotation rate to angular velocity, calculate inward radial acceleration and the conventional relative-centrifugal-force ratio, and compare two ideal circular paths.
2. Calculate a rigid body's moment of inertia, rotational kinetic energy, angular momentum, and ideal spin-up torque.
3. Estimate the rotating load associated with a point-mass imbalance and check calculations with units and limiting cases.

## Rotation rate and radial acceleration

A point moving at constant angular velocity $\omega$ on a circle of radius $r$ in the $xy$-plane has position vector $\vec{r}(t) = r\bigl(\cos(\omega t)\,\hat{\imath} + \sin(\omega t)\,\hat{\jmath}\bigr) = r\,\hat{e}_r(t)$. Differentiating twice with respect to time gives its tangential velocity and purely inward (centripetal) radial acceleration:

$$
\begin{aligned}
\vec{v}(t) &= \frac{d\vec{r}}{dt} = r\omega\bigl(-\sin(\omega t)\,\hat{\imath} + \cos(\omega t)\,\hat{\jmath}\bigr) = r\omega\,\hat{e}_\theta(t), \qquad v = \omega r, \\
\vec{a}(t) &= \frac{d\vec{v}}{dt} = -\omega^2 r\bigl(\cos(\omega t)\,\hat{\imath} + \sin(\omega t)\,\hat{\jmath}\bigr) = -\omega^2 r\,\hat{e}_r(t), \qquad a_r = \omega^2 r = \frac{v^2}{r}.
\end{aligned}
$$

A rotation rate $N_{\mathrm{rpm}}$ in revolutions per minute converts to angular velocity in radians per second via

$$
\omega = N_{\mathrm{rpm}} \cdot \frac{2\pi\,\mathrm{rad}}{60\,\mathrm{s}} = \frac{\pi}{30}\,N_{\mathrm{rpm}}\;\mathrm{rad/s}.
$$

In an inertial reference frame, Newton's second law requires a real net inward force $\vec{F}_{\mathrm{net}} = -m\omega^2 r\,\hat{e}_r$ of magnitude $m\omega^2 r$; there is no additional outward force in this inertial description.

The conventional quantity called **relative centrifugal force (RCF)** is the dimensionless acceleration ratio

$$
\mathrm{RCF} = \frac{a_r}{g} = \frac{\omega^2 r}{g} = \frac{1}{g}\left(\frac{2\pi N_{\mathrm{rpm}}}{60}\right)^2 r.
$$

Despite its name, $\mathrm{RCF}$ is a dimensionless ratio of accelerations (multiples of $g$), not a force in newtons.

**Synthetic calculation.** Taking $N_{\mathrm{rpm}} = 3{,}000\,\mathrm{rpm}$, $r = 0.10\,\mathrm{m}$, and $g = 9.81\,\mathrm{m/s^2}$:

$$
\begin{aligned}
\omega &= 3{,}000 \times \frac{2\pi}{60}\,\mathrm{rad/s} = 100\pi\,\mathrm{rad/s} \approx 314.16\,\mathrm{rad/s}, \\
a_r &= \omega^2 r = (100\pi\,\mathrm{rad/s})^2(0.10\,\mathrm{m}) \approx 9{,}870\,\mathrm{m/s^2}, \\
\mathrm{RCF} &= \frac{a_r}{g} = \frac{9{,}869.6\,\mathrm{m/s^2}}{9.81\,\mathrm{m/s^2}} \approx 1{,}006.
\end{aligned}
$$

Inverting $\mathrm{RCF} = \omega^2 r / g$ for a target ratio $\mathrm{RCF} = 500$ at the same radius $r = 0.10\,\mathrm{m}$ yields

$$
\begin{aligned}
\omega &= \sqrt{\frac{\mathrm{RCF}\cdot g}{r}} = \sqrt{\frac{500\,(9.81\,\mathrm{m/s^2})}{0.10\,\mathrm{m}}} = \sqrt{49{,}050}\,\mathrm{rad/s} \approx 221.47\,\mathrm{rad/s}, \\
N_{\mathrm{rpm}} &= \frac{60\,\omega}{2\pi} \approx 2{,}115\,\mathrm{rpm}.
\end{aligned}
$$

Because $a_r = \omega^2 r$ is quadratic in $\omega$ and linear in $r$, halving $\omega$ quarters $a_r$, whereas doubling $r$ at fixed $\omega$ doubles $a_r$.

## The same motion described in the rotating frame

The inertial description above contains only real physical interactions, whose net vector sum points inward to produce $\vec{a} = -\omega^2 r\,\hat{e}_r$. An observer riding on the rotor instead uses a non-inertial frame rotating at constant angular velocity $\vec{\omega} = \omega\,\hat{k}$. For a point mass $m$ with position $\vec{r}$ and velocity $\vec{v}_{\mathrm{rot}}$ measured in the rotating frame, Newton's second law transforms to

$$
m\,\vec{a}_{\mathrm{rot}} = \vec{F}_{\mathrm{real}} \underbrace{-\,m\,\vec{\omega} \times (\vec{\omega} \times \vec{r})}_{\text{centrifugal } +\!m\omega^2 r\,\hat{e}_r} \underbrace{-\,2m\,\vec{\omega} \times \vec{v}_{\mathrm{rot}}}_{\text{Coriolis}}.
$$

A point fixed to the rotor has $\vec{v}_{\mathrm{rot}} = \vec{0}$ and $\vec{a}_{\mathrm{rot}} = \vec{0}$, so the Coriolis term vanishes identically and the radial balance becomes

$$
\begin{aligned}
\text{Inertial frame:} &\quad -F_{\mathrm{support}} = -m\omega^2 r \implies F_{\mathrm{support}} = m\omega^2 r, \\
\text{Rotating frame:} &\quad -F_{\mathrm{support}} + m\omega^2 r = 0 \implies F_{\mathrm{support}} = m\omega^2 r.
\end{aligned}
$$

The outward **centrifugal pseudo-force** $+m\omega^2 r\,\hat{e}_r$ exactly balances the real inward wall or support force in the rotating frame; the traditional name "relative centrifugal force" comes from this rotating-frame perspective.

Both descriptions predict the exact same measurable force on the support. A synthetic $m = 1\,\mathrm{g} = 1.0 \times 10^{-3}\,\mathrm{kg}$ point mass at $r = 0.10\,\mathrm{m}$ and $3{,}000\,\mathrm{rpm}$ requires a real inward support force of $F_{\mathrm{support}} = (1.0 \times 10^{-3}\,\mathrm{kg})(9{,}869.6\,\mathrm{m/s^2}) \approx 9.87\,\mathrm{N}$, whichever frame is used. A point moving relative to the rotor ($\vec{v}_{\mathrm{rot}} \neq \vec{0}$) also acquires the Coriolis term $-2m\,\vec{\omega} \times \vec{v}_{\mathrm{rot}}$, which this lesson does not need because all points are fixed on the rotor. Never mix frames in one free-body diagram: either list real forces with inward acceleration $-\omega^2 r\,\hat{e}_r$, or list real forces plus the outward centrifugal pseudo-force with zero acceleration.

## The rotor as an ideal rotating body

Moment of inertia quantifies a rigid body's resistance to angular acceleration about a specified fixed axis: $I = \sum_i m_i r_i^2$ for discrete point masses and $I = \int r^2\,dm$ for a continuous body. For a uniform solid disk of mass $M$ and radius $R$ with constant areal mass density $\sigma = M / (\pi R^2)$, integrating over concentric rings of area $2\pi r\,dr$ gives

$$
I = \int_{0}^{R} r^2 \left(\frac{M}{\pi R^2}\cdot 2\pi r\,dr\right) = \frac{2M}{R^2}\left[\frac{r^4}{4}\right]_{0}^{R} = \frac{1}{2} M R^2.
$$

For a synthetic solid disk of mass $M = 2.0\,\mathrm{kg}$ and radius $R = 0.12\,\mathrm{m}$ spinning up from rest to $\omega = 100\pi\,\mathrm{rad/s} \approx 314.16\,\mathrm{rad/s}$ ($3{,}000\,\mathrm{rpm}$) over $\Delta t = 20\,\mathrm{s}$ at constant angular acceleration $\alpha$:

$$
\begin{aligned}
I &= \frac{1}{2} M R^2 = \frac{1}{2}(2.0\,\mathrm{kg})(0.12\,\mathrm{m})^2 = 0.0144\,\mathrm{kg\cdot m^2}, \\
K_{\mathrm{rot}} &= \frac{1}{2} I \omega^2 = \frac{1}{2}(0.0144\,\mathrm{kg\cdot m^2})(314.16\,\mathrm{rad/s})^2 \approx 711\,\mathrm{J}, \\
L &= I \omega = (0.0144\,\mathrm{kg\cdot m^2})(314.16\,\mathrm{rad/s}) \approx 4.52\,\mathrm{kg\cdot m^2/s}, \\
\alpha &= \frac{\Delta \omega}{\Delta t} = \frac{314.16\,\mathrm{rad/s}}{20\,\mathrm{s}} \approx 15.71\,\mathrm{rad/s^2}, \\
\tau &= I \alpha = (0.0144\,\mathrm{kg\cdot m^2})(15.71\,\mathrm{rad/s^2}) \approx 0.226\,\mathrm{N\cdot m}.
\end{aligned}
$$

- **Rotational kinetic energy ($K_{\mathrm{rot}} = \frac{1}{2} I \omega^2$):** about $711\,\mathrm{J}$ at $3{,}000\,\mathrm{rpm}$; scales quadratically with $\omega$.
- **Angular momentum ($L = I \omega$):** about $4.52\,\mathrm{kg\cdot m^2/s}$ at $3{,}000\,\mathrm{rpm}$; conserved when net external torque is zero ($\tau_{\mathrm{ext}} = dL/dt = 0$).
- **Ideal spin-up torque ($\tau = I \alpha$):** about $0.226\,\mathrm{N\cdot m}$, omitting bearing losses, aerodynamic drag, and motor torque–speed curves. Doubling the target speed $\omega$ in the same spin-up time $\Delta t$ doubles $\alpha$ and $\tau$, doubles $L$, and quadruples $K_{\mathrm{rot}}$.

## Point-mass imbalance model

If a rotor carries an unbalanced point mass $\Delta m$ at radius $r$, that mass requires an inward centripetal force of magnitude $F_{\mathrm{imb}} = \Delta m\,\omega^2 r$. By Newton's third law, the equal-and-opposite reaction applies a rotating radial load of magnitude

$$
F_{\mathrm{imb}} = \Delta m\,\omega^2 r
$$

onto the rotor support structure. For a synthetic imbalance $\Delta m = 1\,\mathrm{g} = 1.0 \times 10^{-3}\,\mathrm{kg}$ at $r = 0.10\,\mathrm{m}$ and $3{,}000\,\mathrm{rpm}$,

$$
F_{\mathrm{imb}} = (1.0 \times 10^{-3}\,\mathrm{kg})(100\pi\,\mathrm{rad/s})^2(0.10\,\mathrm{m}) \approx 9.87\,\mathrm{N}.
$$

Two equal point masses $\Delta m$ placed at the same radius $r$ and opposite azimuths ($\theta$ and $\theta + \pi$) exert vector reactions $+\Delta m\,\omega^2 r\,\hat{e}_r$ and $-\Delta m\,\omega^2 r\,\hat{e}_r$ that sum to zero net radial load in this planar model. Distributed rotor geometry, axial balancing couples (two masses separated along the spin axis), bearing compliance, and structural vibration dynamics are omitted.

## Worked example: comparing two circular paths

**Problem.** A point follows a circle of radius $r_1 = 0.08\,\mathrm{m}$ at $N_1 = 4{,}000\,\mathrm{rpm}$. What rotation rate $N_2$ gives the same inward acceleration on a circle of radius $r_2 = 0.10\,\mathrm{m}$?

**Step 1 (match inward acceleration).** Setting $a_{r,1} = a_{r,2}$ gives $\omega_1^2 r_1 = \omega_2^2 r_2$. Because $\omega \propto N_{\mathrm{rpm}}$, the constant factor $2\pi/60$ cancels:

$$
\omega_2 = \omega_1 \sqrt{\frac{r_1}{r_2}} \implies N_2 = N_1 \sqrt{\frac{r_1}{r_2}}.
$$

**Step 2 (evaluate the matched speed).** Substituting $N_1 = 4{,}000\,\mathrm{rpm}$, $r_1 = 0.08\,\mathrm{m}$, and $r_2 = 0.10\,\mathrm{m}$:

$$
N_2 = 4{,}000\,\mathrm{rpm} \times \sqrt{\frac{0.08\,\mathrm{m}}{0.10\,\mathrm{m}}} = 4{,}000\sqrt{0.80}\,\mathrm{rpm} \approx 3{,}578\,\mathrm{rpm}.
$$

**Step 3 (verify acceleration and compare against unadjusted speed).** With $\omega_1 = 4{,}000\,(2\pi/60) \approx 418.88\,\mathrm{rad/s}$ and $\omega_2 \approx 374.66\,\mathrm{rad/s}$,

$$
\begin{aligned}
a_{r,\text{matched}} &= \omega_1^2 r_1 = \omega_2^2 r_2 \approx 14{,}024\,\mathrm{m/s^2}, \qquad \mathrm{RCF} = \frac{14{,}024}{9.81} \approx 1{,}429, \\
a_{r,\text{unadjusted}} &= \omega_1^2 r_2 = (418.88\,\mathrm{rad/s})^2(0.10\,\mathrm{m}) \approx 17{,}552\,\mathrm{m/s^2} = 1.25\,a_{r,\text{matched}}.
\end{aligned}
$$

Keeping $4{,}000\,\mathrm{rpm}$ at the larger radius $0.10\,\mathrm{m}$ increases inward acceleration by $25\%$. This comparison is strictly a kinematics calculation; it is not a device setting or a specimen prediction.

## Checks

- **Units:** $[\omega^2 r] = \mathrm{s^{-2}\cdot m} = \mathrm{m/s^2}$; dividing by $g$ ($\mathrm{m/s^2}$) gives a dimensionless $\mathrm{RCF}$. For rotational energy, $[I\omega^2] = \mathrm{kg\cdot m^2 \cdot s^{-2}} = \mathrm{J}$.
- **Center limit ($r \to 0$ at fixed $\omega$):** $a_r = \omega^2 r \to 0$, as a point on the spin axis does not translate.
- **Scaling:** at fixed $r$, doubling $\omega$ quadruples $a_r$, $\mathrm{RCF}$, $K_{\mathrm{rot}}$, and $F_{\mathrm{imb}}$, while doubling $L$.

## Limits of this lesson

- **Sedimentation is outside this model.** The expression $\omega^2 r$ alone cannot predict a settling or pelleting time. Such a prediction needs a particle/fluid transport model and properties such as particle size, shape and density contrast, fluid viscosity, geometry, and flow conditions. Temperature can alter material properties, but this lesson provides no temperature comparison or operating recommendation.
- All numerical values are synthetic. No real rotor, specimen, safety limit, or operating protocol is represented.
