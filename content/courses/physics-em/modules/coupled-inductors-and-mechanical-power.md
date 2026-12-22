# Coupled inductors and mechanical power

The existing induction reading establishes a single inductor's state and energy. Mutual coupling adds a second current, a reference-dependent cross term, and a sharp test of passive energy consistency. A separate moving-rod example then connects induced emf, magnetic drag, and external mechanical work. All circuits, fields, and motions below are prescribed ideal teaching models; they are not instructions for building electrical or mechanical equipment.

## References belong in the model

Choose both reference currents $(i_1, i_2)$ to enter dotted terminals and each coil's reference voltage $(v_1, v_2)$ positive where its current enters (passive sign convention). For fixed linear geometry with flux linkages $\boldsymbol{\Lambda} = L\mathbf{i}$, differentiating yields the coupled port equations:

$$
\begin{pmatrix} v_1 \\ v_2 \end{pmatrix}
= L \begin{pmatrix} i_1' \\ i_2' \end{pmatrix},
\qquad
L = \begin{pmatrix} L_1 & M \\ M & L_2 \end{pmatrix},
\qquad
\mathbf{v} = L\mathbf{i}'.
$$

The sign of the mutual inductance $M$ reflects the declared winding and terminal-reference orientation. Reversing one coil's current and voltage convention transforms $L \mapsto D L D$ with $D = \operatorname{diag}(-1, 1)$, flipping the sign of $M$ while leaving total physical stored energy invariant. A negative $M$ is therefore not evidence of an active device or negative energy. Keep all source and terminal references fixed when comparing descriptions.

For a constant symmetric inductance matrix $L = L^T$, integrating total port power $i_1 v_1 + i_2 v_2 = \mathbf{i}^T L\mathbf{i}'$ from zero current gives the stored magnetic energy $U$ and its exact time derivative:

$$
\begin{aligned}
U(\mathbf{i}) &= \frac{1}{2} L_1 i_1^2 + M i_1 i_2 + \frac{1}{2} L_2 i_2^2 = \frac{1}{2}\,\mathbf{i}^T L\,\mathbf{i}, \\
U'(t) &= \frac{dU}{dt} = \mathbf{i}^T L\mathbf{i}' = i_1 v_1 + i_2 v_2.
\end{aligned}
$$

This derivative equals the signed sum of both port powers. Either port can return energy while the other absorbs it, and the total $i_1 v_1 + i_2 v_2$ can be negative while stored magnetic energy decreases. Summing absolute values $|i_1 v_1| + |i_2 v_2|$ destroys the energy identity.

## Passive energy constrains the coefficients

Passivity requires $U(\mathbf{i}) \ge 0$ for every possible current pair $(i_1, i_2)$. Completing the square in $i_1$ exposes the exact algebraic condition on $L_1, L_2$, and $M$:

$$
\begin{aligned}
U(i_1, i_2) &= \frac{1}{2} L_1\left(i_1 + \frac{M}{L_1}\,i_2\right)^2 + \frac{L_1 L_2 - M^2}{2 L_1}\,i_2^2 \ge 0, \\
L_1 > 0,\quad L_2 > 0,\quad \det L &= L_1 L_2 - M^2 \ge 0
\iff
k = \frac{|M|}{\sqrt{L_1 L_2}} \le 1.
\end{aligned}
$$

When the inequality is strict ($k < 1$, $\det L > 0$), $L$ is positive definite and invertible so $\mathbf{i}' = L^{-1}\mathbf{v}$ is uniquely determined. At equality ($k = 1$, $\det L = 0$), the ideal perfectly coupled pair is singular and obeys a linear flux constraint rather than admitting an arbitrary matrix inverse.

If $|M| > \sqrt{L_1 L_2}$, choosing $i_1 = -(M/L_1)i_2$ makes $U < 0$. That signals an invalid coefficient table for a passive two-inductor model, not a new free-energy source. Real core loss and nonlinear saturation require a different constitutive law rather than excusing an inconsistent linear $L$ matrix.

## Worked instantaneous ledger

Evaluate two independent parameter sets directly from the matrix equations. First, for $L_1 = 0.04\,\mathrm{H}$, $L_2 = 0.09\,\mathrm{H}$, $M = 0.03\,\mathrm{H}$ (coupling $k = 0.03/\sqrt{0.0036} = 0.50$), at currents $\mathbf{i} = (2, -1)^T\,\mathrm{A}$ and derivatives $\mathbf{i}' = (3, -2)^T\,\mathrm{A/s}$:

$$
\begin{aligned}
U &= \frac{1}{2}(0.04)(2)^2 + (0.03)(2)(-1) + \frac{1}{2}(0.09)(-1)^2 = 0.08 - 0.06 + 0.045 = 0.065\,\mathrm{J}, \\
\mathbf{v} &= \begin{pmatrix} 0.04 & 0.03 \\ 0.03 & 0.09 \end{pmatrix}\begin{pmatrix} 3 \\ -2 \end{pmatrix} = \begin{pmatrix} 0.06 \\ -0.09 \end{pmatrix}\,\mathrm{V}, \\
P &= \mathbf{i}^T \mathbf{v} = (2)(0.06) + (-1)(-0.09) = 0.21\,\mathrm{W} = U'.
\end{aligned}
$$

Second, for a distinct rehearsal with $L_1 = 0.02\,\mathrm{H}$, $L_2 = 0.08\,\mathrm{H}$, $M = 0.02\,\mathrm{H}$, $\mathbf{i} = (1, -2)^T\,\mathrm{A}$, and $\mathbf{i}' = (4, 1)^T\,\mathrm{A/s}$:

$$
\begin{aligned}
k &= \frac{0.02}{\sqrt{(0.02)(0.08)}} = 0.50, \qquad \det L = (0.02)(0.08) - (0.02)^2 = 0.0012\,\mathrm{H}^2 > 0, \\
U &= \frac{1}{2}(0.02)(1)^2 + (0.02)(1)(-2) + \frac{1}{2}(0.08)(-2)^2 = 0.01 - 0.04 + 0.16 = 0.13\,\mathrm{J}, \\
\mathbf{v} &= \begin{pmatrix} 0.02 & 0.02 \\ 0.02 & 0.08 \end{pmatrix}\begin{pmatrix} 4 \\ 1 \end{pmatrix} = \begin{pmatrix} 0.10 \\ 0.16 \end{pmatrix}\,\mathrm{V},
\qquad
P = (1)(0.10) + (-2)(0.16) = 0.10 - 0.32 = -0.22\,\mathrm{W}.
\end{aligned}
$$

The negative total port power $-0.22\,\mathrm{W}$ records magnetic energy leaving the coils through the ports at that instant, while $\det L = 0.0012\,\mathrm{H}^2 > 0$ confirms the rehearsal matrix is nonsingular and passive.

## Add resistive loss without double counting

Collecting series winding resistances into a positive diagonal matrix $R = \operatorname{diag}(R_1, R_2)$ and external source voltages into $\mathbf{u}(t)$, the coupled dynamics are $L\mathbf{i}' + R\mathbf{i} = \mathbf{u}$. Left-multiplying by $\mathbf{i}^T$ separates source power cleanly into stored-energy rate plus Joule heat:

$$
\begin{aligned}
\mathbf{u}^T \mathbf{i} &= \mathbf{i}^T L\mathbf{i}' + \mathbf{i}^T R\mathbf{i} = U'(t) + \left(R_1 i_1^2 + R_2 i_2^2\right), \\
\int_0^T \mathbf{u}^T \mathbf{i}\,dt &= \bigl[U(T) - U(0)\bigr] + \int_0^T \mathbf{i}^T R\mathbf{i}\,dt.
\end{aligned}
$$

An external source can temporarily absorb returned energy ($\mathbf{u}^T\mathbf{i} < 0$) while resistive heating $\mathbf{i}^T R\mathbf{i} \ge 0$ stays nonnegative. Retain signed source work, stored-energy change, and integrated loss as three separate ledger entries; a small differential-equation residual alone does not verify every sign.

## Motional induction and external work

For a separate conducting rod of length $\ell$ sliding at constant prescribed speed $u$ perpendicular to a uniform magnetic field $B$ and to its own length, closing a resistive loop of total resistance $R$ with negligible self-inductance yields

$$
\begin{aligned}
|\mathcal{E}| &= B\ell u, \qquad I = \frac{B\ell u}{R}, \qquad F_{\mathrm{drag}} = I B\ell = \frac{B^2 \ell^2 u}{R}, \\
P_{\mathrm{ext}} &= F_{\mathrm{drag}}\,u = I(B\ell u) = I^2 R.
\end{aligned}
$$

Evaluating both the worked rod ($B = 0.4\,\mathrm{T}$, $\ell = 0.5\,\mathrm{m}$, $u = 2\,\mathrm{m/s}$, $R = 4\,\Omega$) and the rehearsal rod ($B = 0.5\,\mathrm{T}$, $\ell = 0.2\,\mathrm{m}$, $u = 3\,\mathrm{m/s}$, $R = 2\,\Omega$):

$$
\begin{aligned}
\text{Worked} &: \quad |\mathcal{E}| = 0.4\,\mathrm{V}, \quad I = 0.1\,\mathrm{A}, \quad F_{\mathrm{drag}} = 0.02\,\mathrm{N}, \quad P_{\mathrm{ext}} = I^2 R = 0.04\,\mathrm{W}, \\
\text{Rehearsal} &: \quad |\mathcal{E}| = 0.3\,\mathrm{V}, \quad I = 0.15\,\mathrm{A}, \quad F_{\mathrm{drag}} = 0.015\,\mathrm{N}, \quad P_{\mathrm{ext}} = I^2 R = 0.045\,\mathrm{W}.
\end{aligned}
$$

Lenz's law directs $F_{\mathrm{drag}}$ strictly opposite the velocity $\mathbf{u}$. Although the microscopic magnetic force is perpendicular to each carrier's total velocity, the macroscopic mechanical constraint on the moving rod mediates work transfer from the external agent into resistive heat. If rod speed or loop inductance varies in time, kinetic and magnetic storage rates must join the power ledger rather than reusing the steady resistive identity unchanged.

## Verification and limits

Independently verify the quadratic form $\frac{1}{2}\mathbf{i}^T L\mathbf{i}$, passivity determinant $\det L > 0$, voltage matrix product $\mathbf{v} = L\mathbf{i}'$, and signed power derivative $U' = \mathbf{i}^T\mathbf{v}$. Cross-check numerical resistive ODE trajectories against source, storage, and loss quadrature. For the rod, retain orientation and external mechanical power alongside current. [MIT OCW 8.02 Spring 2007 class topics](https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/class-topics/) sessions 20–23 supply link-only induction/mutual-energy scope. All explanations and cases are original and AI-assisted. Lossy cores, nonlinear saturation, and equipment design remain deferred; the course remains partial and unreviewed.
