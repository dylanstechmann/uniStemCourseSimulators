# Tensor strain, traction and constitutive evidence

An axial force divided by area supplies one stress component under a particular loading assumption. A cell-scale deformation field generally has normal, shear and rotational parts. This original foundation turns a displacement gradient into small strain, uses an explicitly anisotropic constitutive model, and checks traction and work. All coefficients and fields are invented mathematical inputs rather than measurements of a material or cell population.

## Separate deformation from rigid spin

For a planar displacement field $\mathbf{u}(x, y) = (u_x(x, y),\, u_y(x, y))^\top$, form its displacement gradient $\mathbf{B} = \nabla\mathbf{u}$ and decompose it additively into a symmetric **infinitesimal Cauchy strain tensor** $\boldsymbol{\varepsilon}$ and an antisymmetric **infinitesimal spin tensor** $\boldsymbol{\omega}$:

$$
\mathbf{B} = \begin{pmatrix} \dfrac{\partial u_x}{\partial x} & \dfrac{\partial u_x}{\partial y} \\ \dfrac{\partial u_y}{\partial x} & \dfrac{\partial u_y}{\partial y} \end{pmatrix} = \boldsymbol{\varepsilon} + \boldsymbol{\omega}, \qquad \boldsymbol{\varepsilon} = \frac{1}{2}\left(\mathbf{B} + \mathbf{B}^\top\right), \qquad \boldsymbol{\omega} = \frac{1}{2}\left(\mathbf{B} - \mathbf{B}^\top\right).
$$

Consider an infinitesimal rigid rotation field $\mathbf{u}(x, y) = (-\omega y,\, \omega x)^\top$. Its gradient is purely skew-symmetric, so its small strain vanishes identically:

$$
\mathbf{B} = \begin{pmatrix} 0 & -\omega \\ \omega & 0 \end{pmatrix} \implies \boldsymbol{\varepsilon} = \frac{1}{2}\left(\mathbf{B} + \mathbf{B}^\top\right) = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}.
$$

Measuring displacement magnitude alone therefore cannot distinguish true deformation from rigid-body spin or quantify stored elastic energy.

This linear construction applies only to small displacement gradients ($\|\mathbf{B}\| \ll 1$). A finite rigid rotation $\mathbf{R}$ has displacement gradient $\mathbf{R} - \mathbf{I}$, whose symmetric part is nonzero; objective large-deformation analysis requires a finite-strain measure such as the Green–Lagrange strain tensor $\mathbf{E} = \frac{1}{2}(\mathbf{F}^\top\mathbf{F} - \mathbf{I})$ with deformation gradient $\mathbf{F} = \mathbf{I} + \mathbf{B}$. Changing coordinate axes of an existing small-strain tensor is a separate passive orthogonal transformation that rotates stress and strain consistently.

## Declare work-conjugate components

Arrange the planar strain components into the engineering (Voigt) column vector $\mathbf{e} = (\varepsilon_{xx},\, \varepsilon_{yy},\, \gamma_{xy})^\top$ with engineering shear strain $\gamma_{xy} = 2\varepsilon_{xy} = \partial u_x / \partial y + \partial u_y / \partial x$, and arrange the symmetric Cauchy stress tensor $\boldsymbol{\sigma}$ into $\mathbf{s} = (\sigma_{xx},\, \sigma_{yy},\, \tau_{xy})^\top$. Because the symmetric off-diagonal tensor entries occur twice in the Frobenius contraction $\boldsymbol{\sigma} : \boldsymbol{\varepsilon}$, the factor of $2$ in $\gamma_{xy}$ ensures exact work conjugacy:

$$
\boldsymbol{\sigma} : \boldsymbol{\varepsilon} = \sum_{i,j} \sigma_{ij}\varepsilon_{ij} = \sigma_{xx}\varepsilon_{xx} + \sigma_{yy}\varepsilon_{yy} + 2\tau_{xy}\varepsilon_{xy} = \sigma_{xx}\varepsilon_{xx} + \sigma_{yy}\varepsilon_{yy} + \tau_{xy}\gamma_{xy} = \mathbf{s}^\top \mathbf{e}.
$$

Substituting $\varepsilon_{xy}$ in place of $\gamma_{xy}$ drops that factor of $2$ in both shear stress and strain-energy density.

Stipulate an orthotropic linear elastic model expressed in its aligned material axes:

$$
\mathbf{s} = \mathbf{C}\mathbf{e}, \qquad \mathbf{C} = \begin{pmatrix} C_{11} & C_{12} & 0 \\ C_{12} & C_{22} & 0 \\ 0 & 0 & C_{66} \end{pmatrix}, \qquad W = \frac{1}{2}\,\boldsymbol{\sigma} : \boldsymbol{\varepsilon} = \frac{1}{2}\,\mathbf{e}^\top \mathbf{C}\mathbf{e}.
$$

Symmetry of $\mathbf{C}$ guarantees existence of the quadratic elastic potential $W$. By Sylvester's criterion, strictly positive stored energy ($W > 0$) for every nonzero $\mathbf{e}$ requires

$$
C_{11} > 0, \qquad \det\begin{pmatrix} C_{11} & C_{12} \\ C_{12} & C_{22} \end{pmatrix} = C_{11}C_{22} - C_{12}^2 > 0, \qquad C_{66} > 0.
$$

These inequalities restrict mathematically admissible stiffness matrices; they do not prove that a real biological specimen is passive, elastic, homogeneous, or aligned with the assumed material axes.

## Worked displacement and boundary traction

Choose the normal stiffness block with rows $(4, 1)$ and $(1, 3)$ and shear coefficient $C_{66} = 2$ (all in $\mathrm{kPa}$), and prescribe the displacement field $\mathbf{u} = (0.02 x + 0.03 y,\, -0.01 x - 0.01 y)^\top$ in compatible length units. Computing $\mathbf{B}$, $\boldsymbol{\varepsilon}$, $\mathbf{e}$, and $\mathbf{s} = \mathbf{C}\mathbf{e}$:

$$
\mathbf{B} = \begin{pmatrix} 0.02 & 0.03 \\ -0.01 & -0.01 \end{pmatrix} \implies \boldsymbol{\varepsilon} = \begin{pmatrix} 0.02 & 0.01 \\ 0.01 & -0.01 \end{pmatrix}, \qquad \mathbf{e} = \begin{pmatrix} 0.02 \\ -0.01 \\ 0.02 \end{pmatrix}, \qquad \mathbf{s} = \begin{pmatrix} 4 & 1 & 0 \\ 1 & 3 & 0 \\ 0 & 0 & 2 \end{pmatrix}\begin{pmatrix} 0.02 \\ -0.01 \\ 0.02 \end{pmatrix} = \begin{pmatrix} 0.07 \\ -0.01 \\ 0.04 \end{pmatrix}\;\mathrm{kPa}.
$$

Here tensor shear strain is $\varepsilon_{xy} = 0.01$ while engineering shear strain is $\gamma_{xy} = 0.02$. The elastic strain-energy density is

$$
W = \frac{1}{2}\,\mathbf{s}^\top\mathbf{e} = \frac{1}{2}\bigl[0.02(0.07) + (-0.01)(-0.01) + 0.02(0.04)\bigr] = 0.00115\;\mathrm{kPa} = 1.15\;\mathrm{J/m}^3.
$$

Pressure ($1\;\mathrm{Pa} = 1\;\mathrm{N/m}^2$) and energy density ($1\;\mathrm{J/m}^3$) share dimensions, yet $W$ reports stored mechanical energy per unit volume rather than a second stress component.

Across a boundary with unit outward normal $\mathbf{n} = (0.6,\, 0.8)^\top$, assemble the symmetric Cauchy stress tensor $\boldsymbol{\sigma}$ with off-diagonal entry $\tau_{xy} = 0.04\;\mathrm{kPa}$ and apply **Cauchy's traction relation** $\mathbf{t} = \boldsymbol{\sigma}\mathbf{n}$:

$$
\mathbf{t} = \boldsymbol{\sigma}\mathbf{n} = \begin{pmatrix} 0.07 & 0.04 \\ 0.04 & -0.01 \end{pmatrix}\begin{pmatrix} 0.6 \\ 0.8 \end{pmatrix} = \begin{pmatrix} 0.074 \\ 0.016 \end{pmatrix}\;\mathrm{kPa}.
$$

Traction $\mathbf{t}$ is a force-per-area vector on the oriented plane $\mathbf{n}$, not merely a scalar normal stress. Signed normal and tangential components follow by inner-product projection onto $\mathbf{n}$ and a declared unit tangent $\mathbf{s}_{\mathrm{tan}}$: $t_n = \mathbf{n}^\top\mathbf{t}$ and $t_s = \mathbf{s}_{\mathrm{tan}}^\top\mathbf{t}$.

## Distinct rehearsal

Now take the normal stiffness block $(6, 2)$ and $(2, 5)$ with $C_{66} = 3\;\mathrm{kPa}$ and displacement $\mathbf{u} = (0.01 x + 0.04 y,\, -0.02 x + 0.02 y)^\top$. The strain vector, stress vector, strain energy, and boundary traction along $\mathbf{n} = (0.6,\, 0.8)^\top$ are

$$
\begin{aligned}
\mathbf{e} &= \begin{pmatrix} 0.01 \\ 0.02 \\ 0.02 \end{pmatrix}, & \mathbf{s} &= \begin{pmatrix} 0.10 \\ 0.12 \\ 0.06 \end{pmatrix}\;\mathrm{kPa}, \\
W &= \frac{1}{2}\,\mathbf{s}^\top\mathbf{e} = 0.0023\;\mathrm{kPa} = 2.3\;\mathrm{J/m}^3, & \mathbf{t} &= \begin{pmatrix} 0.10 & 0.06 \\ 0.06 & 0.12 \end{pmatrix}\begin{pmatrix} 0.6 \\ 0.8 \end{pmatrix} = \begin{pmatrix} 0.108 \\ 0.132 \end{pmatrix}\;\mathrm{kPa}.
\end{aligned}
$$

Check that both $\frac{1}{2}\boldsymbol{\sigma}:\boldsymbol{\varepsilon}$ and $\frac{1}{2}\mathbf{s}^\top\mathbf{e}$ yield the exact same $2.3\;\mathrm{J/m}^3$. The normal-block determinant is $6 \times 5 - 2^2 = 26\;\mathrm{kPa}^2 > 0$, and $C_{66} = 3\;\mathrm{kPa} > 0$, confirming positive definiteness. A negative computed work $W$ under these inputs signals an arithmetic, sign, or shear-convention error. Positive energy is a necessary passive consistency check, not proof that a real biological loading response is passive or free of active cellular work.

Notice also from the worked example that a negative normal stress component ($\sigma_{yy} = -0.01\;\mathrm{kPa}$) does not make elastic energy negative: its work-conjugate strain ($\varepsilon_{yy} = -0.01$) and the full coupled quadratic form $\frac{1}{2}\mathbf{e}^\top\mathbf{C}\mathbf{e}$ govern the sign of $W$. In an active cell, passive quadratic energy omits metabolic work and cytoskeletal remodeling, so it remains a bounded constitutive idealization.

## Identify what one loading condition leaves unknown

Consider a separate prescribed uniaxial strain $\mathbf{e} = (0.01,\, 0,\, 0)^\top$ with synthetic measured stress $\mathbf{s} = (0.06,\, 0.02,\, 0)^\top\;\mathrm{kPa}$. Multiplying $\mathbf{C}\mathbf{e}$ yields

$$
\begin{pmatrix} C_{11} & C_{12} & 0 \\ C_{12} & C_{22} & 0 \\ 0 & 0 & C_{66} \end{pmatrix}\begin{pmatrix} 0.01 \\ 0 \\ 0 \end{pmatrix} = \begin{pmatrix} 0.01\,C_{11} \\ 0.01\,C_{12} \\ 0 \end{pmatrix} = \begin{pmatrix} 0.06 \\ 0.02 \\ 0 \end{pmatrix}\;\mathrm{kPa}.
$$

This single test determines $C_{11} = 6\;\mathrm{kPa}$ and $C_{12} = 2\;\mathrm{kPa}$, while the parameter-sensitivity Jacobian $\partial\mathbf{s}/\partial(C_{11}, C_{12}, C_{22}, C_{66})$ has rank $2$, leaving a two-dimensional null space spanned by $C_{22}$ and $C_{66}$. Positive-definiteness inequalities ($C_{22} > C_{12}^2/C_{11} = 2/3\;\mathrm{kPa}$ and $C_{66} > 0$) bound those remaining coefficients without selecting unique values.

Discriminating all four orthotropic parameters requires at least a second normal-strain loading path (such as biaxial or $y$-axis strain) plus an independent shear test. Imposing isotropy ($C_{22} = C_{11}$, $C_{66} = (C_{11}-C_{12})/2$) reduces the unknowns, but isotropy cannot be inferred from one uniaxial measurement merely to close the system. Free transverse contraction ($\sigma_{yy} = 0$) and constrained zero transverse strain ($\varepsilon_{yy} = 0$) are likewise distinct boundary conditions.

## Verify frames, balance and scope

Under a passive orthogonal rotation $\mathbf{Q}$ ($\mathbf{Q}^\top\mathbf{Q} = \mathbf{I}$), stress, strain, and boundary normals transform covariantly, preserving scalar strain-energy density and rotating traction consistently:

$$
\boldsymbol{\sigma}' = \mathbf{Q}\boldsymbol{\sigma}\mathbf{Q}^\top, \qquad \boldsymbol{\varepsilon}' = \mathbf{Q}\boldsymbol{\varepsilon}\mathbf{Q}^\top, \qquad \boldsymbol{\sigma}' : \boldsymbol{\varepsilon}' = \boldsymbol{\sigma} : \boldsymbol{\varepsilon}, \qquad \mathbf{t}' = \boldsymbol{\sigma}'(\mathbf{Q}\mathbf{n}) = \mathbf{Q}\mathbf{t}.
$$

The constitutive tensor must transform with the frame as well; reusing aligned orthotropic entries in rotated axes drops normal–shear coupling. For spatially uniform stress fields, Cauchy equilibrium $\nabla\cdot\boldsymbol{\sigma} + \mathbf{b} = \mathbf{0}$ holds trivially with zero body force ($\mathbf{b} = \mathbf{0}$), whereas spatially varying stress fields require explicit divergence and boundary balance verification.

[MIT OCW 20.310J Spring 2015 calendar](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/calendar/) lectures 7–9 provide link-only tensor/anisotropy scope. All examples and derivations are original and AI-assisted, with no imported source problem, figure or data. Finite strain, general three-dimensional constitutive inference and qualified review remain open; the course stays partial and unreviewed.
