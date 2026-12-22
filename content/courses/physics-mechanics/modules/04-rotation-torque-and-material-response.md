# Rotation, torque, and material response

## Learning objectives

1. Calculate the magnitude and sign of torque about a stated axis using the force direction and perpendicular moment arm.
2. Calculate engineering stress, strain, and a declared small-strain elastic modulus, then check units and the model's limits.

## Start by naming the axis

A force can tend to turn an object, but the torque it produces is always defined about a selected point or axis $O$. In a planar drawing, choose the hinge or origin first, state which direction counts as positive rotation, and measure the force's position vector $\vec{r}$ from that origin. Changing the reference point from $O$ to $O'$ shifts the position vector by $\vec{r}' = \vec{r} - \vec{r}_{O'}$ and therefore shifts the torque by $-\vec{r}_{O'} \times \vec{F}$ even when the force itself is unchanged. A force whose line of action passes through the chosen axis has zero moment arm and produces zero torque about that axis.

In vector form, torque about $O$ is the cross product of $\vec{r}$ and $\vec{F}$:

$$
\begin{aligned}
\vec{\tau} &= \vec{r} \times \vec{F}, \\
\|\vec{\tau}\| &= r F \sin\theta = r_\perp F = r F_\perp, \qquad r_\perp = r\sin\theta, \quad F_\perp = F\sin\theta,
\end{aligned}
$$

where $\vec{r}$ points from the chosen origin to the force's point of application, $\vec{F}$ is the force vector, and $\theta \in [0, \pi]$ is the angle between them. Equivalently, $r_\perp = r\sin\theta$ is the shortest, perpendicular distance from the axis to the force's line of action — the **moment arm** — and $F_\perp = F\sin\theta$ is the tangential component of force perpendicular to $\vec{r}$. The [OpenStax torque section](https://openstax.org/books/university-physics-volume-1/pages/10-6-torque) is a link-only reference for this relation and the right-hand-rule sign convention.

The angle and the moment arm matter. Consider a synthetic force $F = 30\,\mathrm{N}$ applied at distance $r = 0.20\,\mathrm{m}$ from a hinge across three orientations:

$$
\begin{aligned}
\theta &= 90^\circ: \quad r_\perp = 0.20\,\mathrm{m}, &\quad \|\vec{\tau}\| &= (0.20\,\mathrm{m})(30\,\mathrm{N})\sin 90^\circ = 6\,\mathrm{N\cdot m}, \\
\theta &= 30^\circ: \quad r_\perp = (0.20\,\mathrm{m})\sin 30^\circ = 0.10\,\mathrm{m}, &\quad \|\vec{\tau}\| &= (0.10\,\mathrm{m})(30\,\mathrm{N}) = 3\,\mathrm{N\cdot m}, \\
\theta &= 0^\circ: \quad r_\perp = 0\,\mathrm{m}, &\quad \|\vec{\tau}\| &= 0\,\mathrm{N\cdot m}.
\end{aligned}
$$

Multiplying force by the full distance $r$ when $\theta \neq 90^\circ$ overstates the turning effect.

For a two-dimensional calculation in the $xy$-plane with the origin at the reference axis and counterclockwise rotation along $+\hat{k}$ taken as positive, expanding the determinant of $\vec{r} \times \vec{F}$ gives the out-of-plane component:

$$
\vec{\tau} = \begin{vmatrix} \hat{\imath} & \hat{\jmath} & \hat{k} \\ r_x & r_y & 0 \\ F_x & F_y & 0 \end{vmatrix} = (r_x F_y - r_y F_x)\,\hat{k}, \qquad \tau_z = r_x F_y - r_y F_x.
$$

With counterclockwise positive, a $30\,\mathrm{N}$ downward force $\vec{F} = (0, -30\,\mathrm{N}, 0)$ at position $\vec{r} = (0.20\,\mathrm{m}, 0, 0)$ yields

$$
\tau_z = (0.20\,\mathrm{m})(-30\,\mathrm{N}) - (0)(0) = -6\,\mathrm{N\cdot m},
$$

indicating a clockwise turning tendency. The magnitude remains $6\,\mathrm{N\cdot m}$; the negative sign records direction under the chosen convention. Reversing the force makes $\tau_z = +6\,\mathrm{N\cdot m}$. In three dimensions, the cross product gives a torque vector perpendicular to the plane spanned by $\vec{r}$ and $\vec{F}$. For this week's scalar practice, keep the stated planar axis and sign convention explicit rather than trying to reconstruct an unspecified three-dimensional geometry.

## Combine moments about the same axis

When several forces act on the same rigid-body model, calculate each signed torque about the same origin and add the signed values:

$$
\tau_{\mathrm{net},z} = \sum_{i} \tau_{i,z} = \sum_{i} (r_{i,x} F_{i,y} - r_{i,y} F_{i,x}).
$$

For example, a $+6\,\mathrm{N\cdot m}$ counterclockwise moment and a $-2\,\mathrm{N\cdot m}$ clockwise moment give a net torque of

$$
\tau_{\mathrm{net},z} = (+6\,\mathrm{N\cdot m}) + (-2\,\mathrm{N\cdot m}) = +4\,\mathrm{N\cdot m}
$$

about the stated axis. Do not add magnitudes and then attach a direction afterward; opposite directions can partly cancel. A force balance ($\sum \vec{F} = \vec{0}$) and a torque balance ($\sum \vec{\tau} = \vec{0}$) answer different questions: zero net force means no translational acceleration of the center of mass in the chosen inertial model, while zero net torque means no angular acceleration in the corresponding rigid-body model. A body can satisfy one balance and fail the other (for instance, a pure force couple produces zero net force yet nonzero net torque).

Torque has SI units of newton-metres ($\mathrm{N\cdot m}$). Work also has units that can be written $\mathrm{N\cdot m}$, but torque is a moment ($\vec{r} \times \vec{F}$) while work is scalar energy transferred through displacement ($\int \vec{F}\cdot d\vec{r}$). The shared unit expression does not make these quantities interchangeable, which is why work and energy are conventionally reported in joules ($\mathrm{J}$) whereas torque is kept in $\mathrm{N\cdot m}$. Check both the physical question and the calculation: lever arm times force has units $\mathrm{m\cdot N} = \mathrm{N\cdot m}$, and a zero moment arm must give zero torque. The $6\,\mathrm{N\cdot m}$ hinge example is a magnitude; its signed value depends on the selected positive direction.

This lesson computes a moment about a known axis. It does not yet determine angular acceleration from a moment of inertia, calculate rotational kinetic energy or angular momentum, or impose rolling constraints. Those questions require additional rotational-state information and appear in the later rotation lesson. In particular, do not infer a spin-up rate from a torque alone: the mass distribution $I$ and the net moments are also needed for the fixed-axis dynamical law

$$
\sum \tau_z = I \alpha_z.
$$

## Use force and extension to describe a specimen

For a uniform bar or specimen of initial cross-sectional area $A_0$ and initial gauge length $L_0$ under uniaxial loading by axial force $F$ producing elongation $\Delta L = L - L_0$, **engineering tensile stress** and **engineering strain** are defined by

$$
\sigma = \frac{F}{A_0}, \qquad \varepsilon = \frac{\Delta L}{L_0}.
$$

Both definitions require the measured force direction and the stated specimen geometry. Stress has pressure units, such as pascals ($1\,\mathrm{Pa} = 1\,\mathrm{N/m^2}$, $1\,\mathrm{MPa} = 10^6\,\mathrm{Pa}$, $1\,\mathrm{GPa} = 10^9\,\mathrm{Pa}$); strain is a ratio of lengths and is dimensionless. A strain of $\varepsilon = 0.0025$ is the same as $0.25\%$, not $0.0025\%$.

In a declared linear elastic, uniaxial, small-deformation interval, Hooke's law defines **Young's modulus** $E$ as the proportionality constant between engineering stress and engineering strain:

$$
\sigma = E\varepsilon, \qquad E = \frac{\sigma}{\varepsilon} \quad (\varepsilon \neq 0).
$$

The OpenStax [stress, strain, and elastic modulus section](https://openstax.org/books/university-physics-volume-1/pages/12-3-stress-strain-and-elastic-modulus) is a link-only reference for the conventional definitions. Because $E$ is stress divided by dimensionless strain, its SI units are also pascals ($\mathrm{Pa}$). Keep stress and modulus in compatible units before taking their ratio.

Consider a synthetic model rod carrying axial stress $\sigma = 5.0 \times 10^6\,\mathrm{Pa}$ in a specified linear elastic material with modulus $E = 2.0 \times 10^9\,\mathrm{Pa}$. Then

$$
\varepsilon = \frac{\sigma}{E} = \frac{5.0 \times 10^6\,\mathrm{Pa}}{2.0 \times 10^9\,\mathrm{Pa}} = 2.5 \times 10^{-3} = 0.0025 \quad (0.25\%).
$$

The pressure units cancel cleanly. If the initial gauge length were $L_0 = 0.20\,\mathrm{m}$ and the linear small-strain model remained valid, the corresponding elongation would be

$$
\Delta L = \varepsilon L_0 = (2.5 \times 10^{-3})(0.20\,\mathrm{m}) = 5.0 \times 10^{-4}\,\mathrm{m} = 0.00050\,\mathrm{m} = 0.50\,\mathrm{mm}.
$$

The strain question supplied in practice asks only for the dimensionless ratio $\varepsilon$; it does not provide geometry needed to calculate a specimen's actual extension.

An elastic modulus is a property of a defined material model and test interpretation, not simply the force required to stretch an object. Substituting $\sigma = F/A_0$ and $\varepsilon = \Delta L/L_0$ into $\sigma = E\varepsilon$ relates the geometric axial **stiffness** $k = F/\Delta L$ to Young's modulus $E$:

$$
k = \frac{F}{\Delta L} = \frac{E A_0}{L_0} \iff E = \frac{k L_0}{A_0}.
$$

Thus two bars made from the same ideal material can have different force–extension stiffnesses $k$ because their cross-sectional areas $A_0$ or gauge lengths $L_0$ differ. Dividing force directly by extension yields stiffness ($\mathrm{N/m}$), not modulus ($\mathrm{Pa}$); the geometry factor $L_0/A_0$ is essential.

## State what the scalar model leaves out

The ratio $E = \sigma/\varepsilon$ is meaningful only for the specified stress and strain measures and the regime in which the linear relation is an acceptable description. A curved stress–strain response $\sigma(\varepsilon)$ does not have one slope that describes every load: a **secant modulus** $E_{\mathrm{sec}} = \sigma(\varepsilon)/\varepsilon$ from a chosen origin and a **tangent modulus** $E_{\mathrm{tan}} = d\sigma/d\varepsilon$ at a point are different quantities, and neither should be called a universal constant without identifying the interval and method. Near damage, yielding, large deformation, or changing specimen geometry ($A \neq A_0$), this simple engineering ratio may cease to summarize the response well.

Biological tissues and engineered biomaterials can also depend on orientation, loading rate, hydration, history and specimen preparation. A scalar modulus from one direction and one test interval does not establish isotropy, predict creep, or identify a microscopic mechanism. Stress concentrations, nonuniform geometry, shear, bending and boundary compliance may also matter in a real measurement. Treat this lesson's numbers as model calculations, not measurements of tendon, bone or a manufactured device. The later materials and calibration lessons address orientation, time dependence, machine compliance and inference boundaries in more detail.

## A short model check

Before reporting a result, name the reference axis for torque or the initial geometry ($A_0, L_0$) for stress and strain. Confirm the angle $\theta$ or signed component $\tau_z$, keep units through substitution, and distinguish a magnitude $\|\vec{\tau}\|$ from a signed moment. For a material calculation, verify that stress and modulus use the same pressure unit, that strain is dimensionless, and that the linear small-strain assumption was actually supplied. These checks connect the arithmetic to its physical meaning without turning a model prediction into evidence about a real specimen.
