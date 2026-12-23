# Frames, calibration and position uncertainty

**Status:** original formative instruction with substantial AI assistance. Every dimension, reference and error below is synthetic. This lesson extends the compact frame reading with an explicit convention that can be checked through a chain of transformations. It supplies no procedure for operating a physical robot.

## Learning objectives

1. Transform a point between labeled planar frames and invert the transformation.
2. Separate geometric calibration errors from encoder resolution and repeatability.
3. Propagate small translation and orientation uncertainties under explicit assumptions.

## A coordinate pair needs a frame

A target at $(0.04, 0.02)\,\mathrm{m}$ has no operational meaning until its frame is named. It might be measured from a plate corner, a camera origin, or the robot base. Use $\mathbf{p}_P$ for coordinates in plate frame $P$ and $\mathbf{p}_B$ for coordinates in base frame $B$. The rigid transform $T_{BP} \in SE(2)$ maps coordinates from $P$ into $B$:

$$
\begin{aligned}
\mathbf{p}_B &= R_{BP}\mathbf{p}_P + \mathbf{t}_{BP}, \\
R_{BP}(\phi) &=
\begin{bmatrix}
\cos\phi & -\sin\phi \\
\sin\phi & \cos\phi
\end{bmatrix}, \qquad
R_{BP}^\top R_{BP} = I_2, \qquad \det R_{BP} = +1,
\end{aligned}
$$

where $\mathbf{t}_{BP}$ is the plate origin expressed in $B$ and the columns of $R_{BP}$ express the unit axes of $P$ in $B$. A matrix with orthogonal columns and $\det R = -1$ describes a reflection rather than a proper rigid rotation. Checking orthogonality and $\det R = +1$ catches a mirrored calibration or mixed axis convention, although those algebraic checks alone cannot verify physical frame placement.

In homogeneous coordinates, a position point appends $1$ while a free direction vector appends $0$, so translation acts on points but leaves directions invariant:

$$
\begin{bmatrix} \mathbf{p}_B \\ 1 \end{bmatrix}
=
\begin{bmatrix} R_{BP} & \mathbf{t}_{BP} \\ \mathbf{0}^\top & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{p}_P \\ 1 \end{bmatrix}
=
\begin{bmatrix} R_{BP}\mathbf{p}_P + \mathbf{t}_{BP} \\ 1 \end{bmatrix},
\qquad
\begin{bmatrix} \mathbf{v}_B \\ 0 \end{bmatrix}
=
\begin{bmatrix} R_{BP} & \mathbf{t}_{BP} \\ \mathbf{0}^\top & 1 \end{bmatrix}
\begin{bmatrix} \mathbf{v}_P \\ 0 \end{bmatrix}
=
\begin{bmatrix} R_{BP}\mathbf{v}_P \\ 0 \end{bmatrix}.
$$

This distinction matters when transforming a velocity direction instead of a target position. Applying a point transform indiscriminately to a direction adds a false translational offset.

## Compose by matching the frame labels

If a camera $C$ reports a plate point and transforms $T_{BC}$ and $T_{CP}$ are known, then chaining adjacent labels yields $T_{BP} = T_{BC}T_{CP}$, acting right-to-left on column vectors. Inverting the chain reverses its order:

$$
\begin{aligned}
T_{BP} &= T_{BC}T_{CP}
=
\begin{bmatrix}
R_{BC}R_{CP} & R_{BC}\mathbf{t}_{CP} + \mathbf{t}_{BC} \\
\mathbf{0}^\top & 1
\end{bmatrix}, \\
T_{PB} &= T_{BP}^{-1} = T_{PC}T_{CB}
=
\begin{bmatrix}
R_{BP}^\top & -R_{BP}^\top \mathbf{t}_{BP} \\
\mathbf{0}^\top & 1
\end{bmatrix}.
\end{aligned}
$$

Matrix multiplication is associative ($T_{AD} = (T_{AB}T_{BC})T_{CD} = T_{AB}(T_{BC}T_{CD})$) but generally non-commutative ($T_{AB}T_{BC} \neq T_{BC}T_{AB}$). A program that stores unlabeled matrices can multiply valid arrays in the wrong order while still producing plausible numbers.

For a single mapping, solving $\mathbf{p}_B = R_{BP}\mathbf{p}_P + \mathbf{t}_{BP}$ for $\mathbf{p}_P$ gives

$$
\mathbf{p}_P = R_{BP}^\top(\mathbf{p}_B - \mathbf{t}_{BP}) = R_{BP}^\top\mathbf{p}_B - R_{BP}^\top\mathbf{t}_{BP}.
$$

The inverse translation is $-R_{BP}^\top\mathbf{t}_{BP}$, not merely $-\mathbf{t}_{BP}$, because both the rotation and the expressed frame of the translation must change. A round-trip test maps a known plate point into $B$ and back to confirm $T_{PB}T_{BP}\tilde{\mathbf{p}}_P = \tilde{\mathbf{p}}_P$. It verifies algebraic consistency, not whether the measured calibration matches the physical plate placement.

An original text map makes the convention explicit:

```text
plate coordinates p_P --T_CP--> camera coordinates p_C --T_BC--> base coordinates p_B
```

Read the map from left to right for a point's journey. The corresponding matrix product acts right to left on the column vector. The arrows describe coordinate mappings, not a physical motion of the plate. This verbal description is intended to accompany the text map; assistive-technology review remains outstanding.

## Calibration and repetition answer different questions

Repeatedly reaching the same wrong point demonstrates repeatability without accuracy. Encoder counts can be finely resolved while a plate origin is displaced by several millimeters. A fixed tool offset $\mathbf{p}_{\mathrm{tip},W}$ in wrist frame $W$ also rotates with the wrist:

$$
\mathbf{p}_{\mathrm{tip},B} = \mathbf{t}_{BW} + R_{BW}(\theta)\,\mathbf{p}_{\mathrm{tip},W}.
$$

The wrist origin and the tip are distinct; rotating a fixed tool offset alters its base-frame contribution.

Calibration needs independently supplied references that constrain the intended unknowns. A single planar point correspondence provides two scalar equations for three planar pose unknowns $(t_x, t_y, \phi)$ and therefore cannot separate arbitrary rotation from translation. Two distinct point correspondences with baseline $b = \|\mathbf{p}_{P,2} - \mathbf{p}_{P,1}\|_2 > 0$ constrain a proper planar rigid mapping in an ideal noiseless setting, but nearly coincident references give weak orientation leverage because angular sensitivity scales inversely with baseline ($\delta\phi \sim \delta p / b$). Real fitting requires overdetermined reference correspondences, residual checks, and an explicit error model.

## Small orientation error grows with lever arm

Consider a point $\mathbf{p}_P$ at distance $r = \|\mathbf{p}_P\|_2$ from the plate origin. Perturbing the pose by small translation error $\delta\mathbf{t}$ and small orientation error $\delta\phi$ (in radians) yields the first-order base-frame displacement

$$
\begin{aligned}
\delta\mathbf{p}_B &= \delta\mathbf{t} + \frac{d R_{BP}}{d\phi}\Big|_{\phi}\,\mathbf{p}_P\,\delta\phi + \mathcal{O}\!\left((\delta\phi)^2\right), \\
\left\|\frac{d R_{BP}}{d\phi}\,\mathbf{p}_P\,\delta\phi\right\|_2 &= r\,|\delta\phi|,
\end{aligned}
$$

directed perpendicular to $R_{BP}\mathbf{p}_P$. An orientation error that looks negligible near the plate origin grows linearly with lever arm $r$ toward the far corner, and its direction varies with position across the plate.

When a single coordinate component combines a translation standard uncertainty $u_t$ and an orientation-induced standard uncertainty $u_r = r\,u_\phi$ with correlation coefficient $\rho \in [-1, 1]$, the combined variance versus independent root-sum-of-squares (RSS) and deterministic worst-case bound are:

$$
\begin{aligned}
\text{Correlated standard uncertainty:} &\quad u = \sqrt{u_t^2 + u_r^2 + 2\rho\,u_t u_r}, \\
\text{Independent standard uncertainty } (\rho = 0): &\quad u_{\mathrm{RSS}} = \sqrt{u_t^2 + u_r^2}, \\
\text{Deterministic worst-case bound:} &\quad \Delta_{\max} = \Delta_t + \Delta_r.
\end{aligned}
$$

Notice that $u_{\mathrm{RSS}}$ is a standard uncertainty, not a hard worst-case bound. More repeated measurements reduce random scatter but never eliminate a shared calibration bias.

## Worked example

A synthetic plate is rotated $\phi = 90^\circ$ counterclockwise relative to $B$, with origin $\mathbf{t}_{BP} = (0.30, 0.10)^\top\,\mathrm{m}$. Mapping $\mathbf{p}_P = (0.04, 0.02)^\top\,\mathrm{m}$ into $B$ and verifying the inverse round-trip:

$$
\begin{aligned}
\mathbf{p}_B &= R_{BP}(90^\circ)\,\mathbf{p}_P + \mathbf{t}_{BP}
= \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix} \begin{bmatrix} 0.04 \\ 0.02 \end{bmatrix} + \begin{bmatrix} 0.30 \\ 0.10 \end{bmatrix}
= \begin{bmatrix} -0.02 \\ 0.04 \end{bmatrix} + \begin{bmatrix} 0.30 \\ 0.10 \end{bmatrix}
= \begin{bmatrix} 0.28 \\ 0.14 \end{bmatrix}\,\mathrm{m}, \\
\mathbf{p}_P &= R_{BP}^\top(\mathbf{p}_B - \mathbf{t}_{BP})
= \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \begin{bmatrix} 0.28 - 0.30 \\ 0.14 - 0.10 \end{bmatrix}
= \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix} \begin{bmatrix} -0.02 \\ 0.04 \end{bmatrix}
= \begin{bmatrix} 0.04 \\ 0.02 \end{bmatrix}\,\mathrm{m}.
\end{aligned}
$$

Translating before rotating as though $\mathbf{t}_{BP}$ were expressed in $P$ would yield a different coordinate pair and violate the stated convention.

At lever arm $r = 0.10\,\mathrm{m}$, an orientation standard uncertainty $u_\phi = 0.002\,\mathrm{rad}$ contributes a tangential component $u_r = 0.2\,\mathrm{mm}$. Combining with an independent translation standard uncertainty $u_t = 0.3\,\mathrm{mm}$ contrasts RSS uncertainty against a strict deterministic bound:

$$
\begin{aligned}
u_r &= r\,u_\phi = (0.10\,\mathrm{m})(0.002\,\mathrm{rad}) = 0.0002\,\mathrm{m} = 0.2\,\mathrm{mm}, \\
u_{\mathrm{RSS}} &= \sqrt{u_t^2 + u_r^2} = \sqrt{0.3^2 + 0.2^2}\,\mathrm{mm} = \sqrt{0.13}\,\mathrm{mm} \approx 0.360555\,\mathrm{mm}, \\
\Delta_{\max} &= \Delta_t + \Delta_r = 0.3 + 0.2 = 0.5\,\mathrm{mm}.
\end{aligned}
$$

Neither value measures actual hardware accuracy; both are conditional calculations from supplied synthetic assumptions.

## Extension: a survey replay with an aggregate-only receipt

Download the synthetic fix list [survey-replay.csv](/api/v1/courses/robotics/resources/labs/survey-replay.csv). Every coordinate is invented for this exercise; no row is a measured flight, survey or navigation record. The reference SHA-256 of the distributed CSV is `10a82ade8668a7ea20255b95b36038b3bed27004e33e17bd1ef610f028cc7279`. It refers to the file as distributed, including its line endings. Work from a copy when making changes.

Eight position fixes $\{(t_i, x_i, y_i)\}_{i=0}^{7}$ trace a synthetic corridor. Most fixes are $10\,\mathrm{s}$ apart; the step from the fourth to the fifth fix is $25\,\mathrm{s}$. One fix (`fix-04`) carries `low-confidence`, which describes that fix's evidence status rather than a coordinate value.

Replay the fixes and keep four distinct kinematic summary quantities apart:

$$
\begin{aligned}
d_{\mathrm{disp}} &= \sqrt{(x_7 - x_0)^2 + (y_7 - y_0)^2} = \sqrt{(10.5 - 0.0)^2 + (0.9 - 0.0)^2} = \sqrt{111.06} \approx 10.5385\,\mathrm{m}, \\
L_{\mathrm{path}} &= \sum_{i=0}^{6} \sqrt{(x_{i+1} - x_i)^2 + (y_{i+1} - y_i)^2} \\
                  &= 1.4318 + 1.5033 + 1.2649 + 2.9017 + 1.2369 + 1.1180 + 1.2369 \approx 10.6936\,\mathrm{m}, \\
L_{\mathrm{path}} - d_{\mathrm{disp}} &\approx 10.6936 - 10.5385 = 0.1551\,\mathrm{m}, \\
\Delta t_{\mathrm{elapsed}} &= \sum_{i=0}^{6}(t_{i+1} - t_i) = t_7 - t_0 = 85 - 0 = 85\,\mathrm{s}, \\
\Delta t_{\mathrm{nominal}} &= 7 \times 10\,\mathrm{s} = 70\,\mathrm{s} = \Delta t_{\mathrm{elapsed}} - 15\,\mathrm{s}.
\end{aligned}
$$

1. **Displacement** joins the first fix to the last: from $(0.0, 0.0)\,\mathrm{m}$ to $(10.5, 0.9)\,\mathrm{m}$ gives $\sqrt{10.5^2 + 0.9^2} \approx$ **10.5385 m**.
2. **Path length** sums the seven segment lengths to give $\approx$ **10.6936 m**. The path exceeds the displacement by $\approx$ 0.1551 m because the corridor turns.
3. **Duration between fixes** telescopes: $t_{\mathrm{last}} - t_{\mathrm{first}} = 85 - 0 =$ **85 s**, identical to the sum of the seven between-fix intervals ($10 + 10 + 10 + 25 + 10 + 10 + 10\,\mathrm{s}$).
4. **Accumulated nominal intervals** are what a uniform-spacing assumption would report: $7 \times 10\,\mathrm{s} =$ **70 s**, understating elapsed time by $15\,\mathrm{s}$ — the $25\,\mathrm{s}$ gap minus one nominal $10\,\mathrm{s}$ step.

Mean speeds inherit this distinction:

$$
\bar{v}_{\mathrm{path}} = \frac{L_{\mathrm{path}}}{\Delta t_{\mathrm{elapsed}}} = \frac{10.6936\,\mathrm{m}}{85\,\mathrm{s}} \approx 0.126\,\mathrm{m/s}, \qquad
\bar{v}_{\mathrm{disp}} = \frac{d_{\mathrm{disp}}}{\Delta t_{\mathrm{elapsed}}} = \frac{10.5385\,\mathrm{m}}{85\,\mathrm{s}} \approx 0.124\,\mathrm{m/s}.
$$

Path length over elapsed time gives $\approx$ 0.126 m/s, while displacement over the same $85\,\mathrm{s}$ gives $\approx$ 0.124 m/s. Neither is an instantaneous velocity of anything; they are distinct summary statistics over the same invented fixes.

### Aggregate-only receipt

Write the replay receipt with counts, totals and timestamps only: eight fixes, one low-confidence fix, first fix at $t = 0\,\mathrm{s}$, last at $t = 85\,\mathrm{s}$, elapsed $85\,\mathrm{s}$, path $\approx 10.6936\,\mathrm{m}$, displacement $\approx 10.5385\,\mathrm{m}$. The low-confidence fix stays in every aggregate — flagging evidence status never removes or re-weights a row — and the receipt republishes no per-fix coordinates and no corridor geometry beyond the fixture itself. A per-fix coordinate table inside a receipt would turn an aggregate summary into a redistribution of raw data.

### Self-check

| Quantity | Value |
| --- | ---: |
| Fixes / low-confidence | 8 / 1 |
| First / last timestamp | 0 s / 85 s |
| Between-fix interval sum / elapsed | 85 s / 85 s |
| Nominal uniform-duration total | 70 s |
| Path length / displacement | 10.6936 m / 10.5385 m |
| Path − displacement | ≈ 0.1551 m |
| Mean path speed / displacement rate | ≈ 0.126 m/s / ≈ 0.124 m/s |

This replay is bookkeeping over invented fixes. It establishes no navigation performance, safety envelope, localization accuracy or field-robot claim. The [replay contract exercise](../../programming/modules/08-contracts-parsing-and-pure-functions.md) distinguishes duration between fixes from accumulated sampled intervals ([programming-8](#/course/programming/lesson/programming-8)), and the [paired evidence exercise](../../statistics/modules/09-variability-technical-error-and-pseudoreplication.md) keeps units and coverage explicit before any mean is reported ([statistics-9](#/course/statistics/lesson/statistics-9)). These are separate synthetic exercises and no data crosses between them.

## Common mistakes

Omitting frame labels, negating translation without rotating it by $R^\top$, treating free directions as affine points, and confusing repeatability with calibration accuracy all change the interpretation. Using degrees directly in $r\,\delta\phi$ exaggerates the error by $180/\pi$. A perfectly invertible matrix can still describe an incorrect physical calibration, so round-trip algebra is necessary consistency evidence with limited scope.

## Limits of this lesson

The construction is planar and locally linear for uncertainty propagation. Camera projection, three-dimensional hand-eye calibration, full covariance estimation, and physical reference metrology need further work. Choices and numbers assess selected calculations, not a calibration implementation or physical accuracy. The [Modern Robotics transformation supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/3-3-1-homogeneous-transformation-matrices/) is link-only. Original explanation, map, and parameters are CC BY 4.0; no diagram or teaching asset was imported. Qualified review and workload measurement remain absent.
