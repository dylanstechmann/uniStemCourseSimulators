# Frames, rotations, and homogeneous transforms

Robotics uses coordinate frames to describe where points, links, and tools are located. A point has the same physical location in every frame, but its coordinate numbers depend on the chosen origin and axes. Write the frame labels before multiplying matrices so that each transformation has a clear source frame and destination frame.

## Rotate a point in two dimensions

Using column vectors, a counterclockwise rotation by angle $\theta$ about the origin belongs to the special orthogonal group $SO(2)$ and is represented by

$$
\begin{aligned}
R(\theta) &=
\begin{bmatrix}
\cos\theta & -\sin\theta \\
\sin\theta & \cos\theta
\end{bmatrix}, \\
R(\theta)^\top R(\theta) &=
\begin{bmatrix}
\cos^2\theta + \sin^2\theta & 0 \\
0 & \sin^2\theta + \cos^2\theta
\end{bmatrix} = I_2, \\
\det R(\theta) &= \cos^2\theta + \sin^2\theta = +1.
\end{aligned}
$$

Because $R^\top R = I_2$, a valid planar rotation preserves lengths and inner products for any vector $\mathbf{v} \in \mathbb{R}^2$:

$$
\|R(\theta)\mathbf{v}\|_2^2 = \mathbf{v}^\top R(\theta)^\top R(\theta)\mathbf{v} = \mathbf{v}^\top I_2 \mathbf{v} = \|\mathbf{v}\|_2^2.
$$

At $\theta = 90^\circ = \pi/2\,\mathrm{rad}$, substituting $\cos 90^\circ = 0$ and $\sin 90^\circ = 1$ gives

$$
R(90^\circ) =
\begin{bmatrix}
0 & -1 \\
1 & 0
\end{bmatrix}, \qquad
R(90^\circ)\begin{bmatrix} 1 \\ 0 \end{bmatrix} = \begin{bmatrix} 0 \\ 1 \end{bmatrix}.
$$

Thus $(1, 0)$ maps to $(0, 1)$. The condition $\det R = +1$ distinguishes a proper rigid rotation from a reflection ($\det R = -1$), which also preserves lengths but reverses handedness and orientation.

## Add an origin shift with homogeneous coordinates

Let frame $B$ have origin $\mathbf{t}_{WB} = (2, 1)^\top\,\mathrm{m}$ in world frame $W$, and let $B$ be rotated $90^\circ$ counterclockwise relative to $W$. Combining rotation and translation yields the affine map $\mathbf{p}_W = R_{WB}\mathbf{p}_B + \mathbf{t}_{WB}$. Embedding points in homogeneous coordinates $\tilde{\mathbf{p}} = (x, y, 1)^\top$ places this rigid motion in the special Euclidean group $SE(2)$, where the homogeneous transform $T_{WB}$ maps coordinates in $B$ into coordinates in $W$:

$$
\begin{aligned}
\tilde{\mathbf{p}}_W &= T_{WB}\tilde{\mathbf{p}}_B, \\
T_{WB} &=
\begin{bmatrix}
R_{WB} & \mathbf{t}_{WB} \\
\mathbf{0}^\top & 1
\end{bmatrix}
=
\begin{bmatrix}
0 & -1 & 2 \\
1 & 0 & 1 \\
0 & 0 & 1
\end{bmatrix} \in SE(2).
\end{aligned}
$$

The final coordinate $1$ lets a single matrix multiply represent both rotation and translation, whereas a free direction vector uses final coordinate $0$ so that translation leaves it unchanged. For the point $\mathbf{p}_B = (1, 0)^\top\,\mathrm{m}$,

$$
\begin{bmatrix} x_W \\ y_W \\ 1 \end{bmatrix}
=
T_{WB}\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
=
\begin{bmatrix}
0 & -1 & 2 \\
1 & 0 & 1 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
=
\begin{bmatrix}
0(1) - 1(0) + 2(1) \\
1(1) + 0(0) + 1(1) \\
1
\end{bmatrix}
=
\begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix}.
$$

Thus its world position is $(2, 2)\,\mathrm{m}$. The last row of a planar homogeneous transform is $\begin{bmatrix} 0 & 0 & 1 \end{bmatrix}$; in three dimensions, the corresponding spatial rigid transform $T_{WB} \in SE(3)$ is a $4 \times 4$ matrix with a $3 \times 3$ proper rotation block $R_{WB} \in SO(3)$ and translation $\mathbf{t}_{WB} \in \mathbb{R}^3$:

$$
T_{WB} =
\begin{bmatrix}
R_{WB} & \mathbf{t}_{WB} \\
\mathbf{0}_{1\times 3} & 1
\end{bmatrix}
\in SE(3), \qquad
R_{WB}^\top R_{WB} = I_3, \qquad \det R_{WB} = +1.
$$

## Composition order follows the frame labels

For the column-vector convention, $T_{AB}$ maps coordinates from frame $B$ into frame $A$. Chaining two rigid transforms cancels the interior frame label:

$$
\begin{aligned}
\tilde{\mathbf{p}}_A &= T_{AB}\tilde{\mathbf{p}}_B = T_{AB}\left(T_{BC}\tilde{\mathbf{p}}_C\right) = T_{AC}\tilde{\mathbf{p}}_C, \\
T_{AC} &= T_{AB}T_{BC} =
\begin{bmatrix}
R_{AB} & \mathbf{t}_{AB} \\
\mathbf{0}^\top & 1
\end{bmatrix}
\begin{bmatrix}
R_{BC} & \mathbf{t}_{BC} \\
\mathbf{0}^\top & 1
\end{bmatrix}
=
\begin{bmatrix}
R_{AB}R_{BC} & R_{AB}\mathbf{t}_{BC} + \mathbf{t}_{AB} \\
\mathbf{0}^\top & 1
\end{bmatrix}.
\end{aligned}
$$

The adjacent frame labels cancel in the product, like units in a dimensional calculation. Matrix order is not interchangeable: the rightmost transform acts first. Comparing the stated pose $T_{WB} = \mathrm{Trans}(2, 1)\,\mathrm{Rot}(90^\circ)$ against the reversed order $\mathrm{Rot}(90^\circ)\,\mathrm{Trans}(2, 1)$ on $\tilde{\mathbf{p}}_B = (1, 0, 1)^\top$ shows the non-commutativity directly:

$$
\begin{aligned}
\mathrm{Trans}(2, 1)\,\mathrm{Rot}(90^\circ)\,\tilde{\mathbf{p}}_B &=
\begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
= \begin{bmatrix} 2 \\ 2 \\ 1 \end{bmatrix}, \\
\mathrm{Rot}(90^\circ)\,\mathrm{Trans}(2, 1)\,\tilde{\mathbf{p}}_B &=
\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & 1 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 1 \\ 0 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}
\begin{bmatrix} 3 \\ 1 \\ 1 \end{bmatrix}
= \begin{bmatrix} -1 \\ 3 \\ 1 \end{bmatrix}.
\end{aligned}
$$

In the fixed world-origin interpretation, translate-then-rotate moves the point to $(-1, 3)\,\mathrm{m}$, whereas the stated pose rotates the point in frame $B$ and expresses it at the translated world origin, giving $(2, 2)\,\mathrm{m}$. These operations describe different geometric setups; frame labels prevent confusing them.

## Invert a rigid transform using block structure

The inverse transform $T_{BW} = T_{WB}^{-1}$ recovers the original coordinates in frame $B$ from coordinates in frame $W$. Because $R_{WB}^{-1} = R_{WB}^\top$, the inverse has a closed-form block structure without general Gaussian elimination:

$$
\begin{aligned}
T_{BW} &= T_{WB}^{-1} =
\begin{bmatrix}
R_{WB}^\top & -R_{WB}^\top \mathbf{t}_{WB} \\
\mathbf{0}^\top & 1
\end{bmatrix}, \\
T_{BW}T_{WB} &=
\begin{bmatrix}
R_{WB}^\top R_{WB} & R_{WB}^\top \mathbf{t}_{WB} - R_{WB}^\top \mathbf{t}_{WB} \\
\mathbf{0}^\top & 1
\end{bmatrix}
=
\begin{bmatrix}
I_2 & \mathbf{0} \\
\mathbf{0}^\top & 1
\end{bmatrix}
= I_3.
\end{aligned}
$$

Equivalently, $\mathbf{p}_B = R_{WB}^\top(\mathbf{p}_W - \mathbf{t}_{WB})$: subtract the world-frame origin $\mathbf{t}_{WB}$ from $\mathbf{p}_W$ and apply $R_{WB}^\top$. Applying this inverse to $\mathbf{p}_W = (2, 2)^\top\,\mathrm{m}$ recovers $\mathbf{p}_B$ exactly:

$$
\mathbf{p}_B = R_{WB}^\top(\mathbf{p}_W - \mathbf{t}_{WB})
=
\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
\left(
\begin{bmatrix} 2 \\ 2 \end{bmatrix} - \begin{bmatrix} 2 \\ 1 \end{bmatrix}
\right)
=
\begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}
\begin{bmatrix} 0 \\ 1 \end{bmatrix}
=
\begin{bmatrix} 1 \\ 0 \end{bmatrix}\,\mathrm{m}.
$$

Negating the translation alone ($-\mathbf{t}_{WB}$ without premultiplying by $R_{WB}^\top$) fails whenever the frames have different orientations.

## A practical consistency check

Before using a transform, state the coordinate convention, direction of each frame mapping, angle sign, and length units. Check that the rotation block is orthogonal with determinant $+1$, that the homogeneous last row has the right form, and that composition labels connect:

$$
R^\top R = I, \qquad \det R = +1, \qquad T_{BW}T_{WB} = I, \qquad T_{BW}\tilde{\mathbf{p}}_W = \tilde{\mathbf{p}}_B.
$$

Apply the transform to a simple test point, then apply its inverse and verify that the original point returns. A frame sketch with labeled axes often reveals a reversed transform before it reaches a calculation.

These planar coordinates and dimensions are constructed examples for teaching matrix conventions. They do not describe a particular robot, calibration procedure, or safety-rated motion system.
