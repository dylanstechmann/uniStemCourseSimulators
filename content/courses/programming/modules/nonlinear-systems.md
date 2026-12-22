# Nonlinear systems: linearize, solve, check and globalize

**Status:** original ungraded instruction with substantial AI assistance. All equations are synthetic. This reading joins the scalar root lesson in week 8 and requires the linear-solver foundations. It explains what a nonlinear solver does and what its stopping message can establish.

## A vector root is not several unrelated scalar roots

For a vector-valued map $\mathbf{F} : \mathbb{R}^n \to \mathbb{R}^n$, the target is a vector $\mathbf{x}^* \in \mathbb{R}^n$ satisfying every component of $\mathbf{F}(\mathbf{x}^*) = \mathbf{0}$ simultaneously. If equations share unknowns, solving one and then freezing its answer while solving another usually changes the problem. State the unknown vector, domain, equations and units before selecting an algorithm.

Consider the coupled synthetic system intersecting a circle and a line:

$$
\mathbf{F}(x, y) = \begin{bmatrix} F_1(x, y) \\ F_2(x, y) \end{bmatrix} = \begin{bmatrix} x^2 + y^2 - 5 \\ x - y - 1 \end{bmatrix} = \begin{bmatrix} 0 \\ 0 \end{bmatrix}.
$$

Substituting $x = y + 1$ from $F_2 = 0$ into $F_1 = 0$ gives $2y^2 + 2y - 4 = 0$, i.e., $(y - 1)(y + 2) = 0$, so the two exact roots are $(2, 1)$ and $(-1, -2)$. This exact geometric reduction provides a reference for testing an iterative method; the method's output alone should not be used as its own reference truth.

The equations are dimensionless teaching expressions. In a physical system, equations can have different units, and an unscaled sum of squared residuals $\|\mathbf{F}\|_2^2$ can add incompatible quantities. Choose declared characteristic scales before using a norm to compare residual components.

## Derive Newton's correction

First-order multivariate Taylor linearization around $\mathbf{x}$ gives $\mathbf{F}(\mathbf{x} + \boldsymbol{\Delta}) = \mathbf{F}(\mathbf{x}) + \mathbf{J}(\mathbf{x})\boldsymbol{\Delta} + O(\|\boldsymbol{\Delta}\|^2)$, where the **Jacobian matrix** has entries $J_{ij}(\mathbf{x}) = \frac{\partial F_i}{\partial x_j}(\mathbf{x})$. Setting the affine model to zero yields the coupled **Newton linear system** and damped update:

$$
\mathbf{J}(\mathbf{x}^{(k)})\,\boldsymbol{\Delta}^{(k)} = -\mathbf{F}(\mathbf{x}^{(k)}), \qquad \mathbf{x}^{(k+1)} = \mathbf{x}^{(k)} + \alpha_k\,\boldsymbol{\Delta}^{(k)}, \qquad \alpha_k \in (0, 1],
$$

where full Newton uses $\alpha_k = 1$. The Jacobian is not an inverse, and elementwise division by its entries is not a linear solve; solve the linear system with a matrix factorization (such as LU with partial pivoting).

For the circle/line system, the analytic Jacobian is

$$
\mathbf{J}(x, y) = \begin{bmatrix} 2x & 2y \\ 1 & -1 \end{bmatrix}.
$$

At $\mathbf{x}^{(0)} = (2, 0)$, $\mathbf{F}(2, 0) = [-1, 1]^\top$ and $\mathbf{J}(2, 0) = \begin{bmatrix} 4 & 0 \\ 1 & -1 \end{bmatrix}$. Solving $4\Delta x = 1$ and $\Delta x - \Delta y = -1$ gives $\boldsymbol{\Delta} = [0.25, 1.25]^\top$. The full step ($\alpha = 1$) reaches $(2.25, 1.25)$, where $\mathbf{F} = [1.625, 0]^\top$. Although the linear equation residual is eliminated, $\|\mathbf{F}\|_\infty$ grew from $1$ to $1.625$. A correct Newton step need not decrease a residual norm far from a root.

At half that correction ($\alpha = 0.5$), $(2.125, 0.625)$ gives $\mathbf{F} = [-0.09375, 0.5]^\top$ and $\|\mathbf{F}\|_\infty = 0.5 < 1$. This smaller damped step strictly improves the chosen norm. A damping or backtracking line-search rule compares trial steps against a declared merit function (such as $\phi(\mathbf{x}) = \frac{1}{2}\|\mathbf{F}(\mathbf{x})\|_2^2$ or $\|\mathbf{F}(\mathbf{x})\|_\infty$), acceptance rule and failure status. Calling every reduced step “Newton convergence” hides these choices.

## Local speed requires hypotheses

Near a simple root $\mathbf{x}^*$ where $\mathbf{J}(\mathbf{x}^*)$ is nonsingular and $\mathbf{J}$ is Lipschitz continuous in a neighborhood of $\mathbf{x}^*$, full Newton ($\alpha_k = 1$) starting sufficiently close to $\mathbf{x}^*$ exhibits **local quadratic convergence**:

$$
\|\mathbf{e}^{(k+1)}\| \le C\,\|\mathbf{e}^{(k)}\|^2, \qquad \mathbf{e}^{(k)} = \mathbf{x}^{(k)} - \mathbf{x}^*.
$$

This is strictly a local statement. Singular derivatives, poor initial guesses, constraints, discontinuities or inaccurate inner linear solves can destroy quadratic convergence or cause divergence.

For this example, $\det\mathbf{J}(x, y) = -2(x + y)$. At $(0.5, -0.5)$, $\det\mathbf{J} = 0$, so the Jacobian is singular. The point still lies on the line $x - y = 1$, but linearization loses the ability to distinguish the relevant circle direction there. A solver should report a failed or singular correction rather than silently returning that point as a solution.

A local solver can return either root $(2, 1)$ or $(-1, -2)$ depending on the initial guess. Its success does not prove uniqueness or locate every root. The exact line/circle analysis above establishes multiplicity for this particular problem; general systems need additional reasoning or a deliberately broader search.

## Check a Jacobian independently

Analytic derivatives can contain indexing and sign errors. Compare each Jacobian column $\mathbf{J}(\mathbf{x})\mathbf{e}_j$ with a central finite difference $\bigl[\mathbf{F}(\mathbf{x} + h\mathbf{e}_j) - \mathbf{F}(\mathbf{x} - h\mathbf{e}_j)\bigr]/(2h)$, using a step sweep and the differentiation lesson's truncation/roundoff trade-off. For quadratic terms like $x^2 + y^2$, the central first difference is exact in real arithmetic, making it a useful initial test but an incomplete general accuracy study.

A **directional derivative test** checks cross-coupling and signs along an arbitrary nonzero probe vector $\mathbf{v}$ without constructing an inverse:

$$
\mathbf{J}(\mathbf{x})\mathbf{v} = \frac{\mathbf{F}(\mathbf{x} + h\mathbf{v}) - \mathbf{F}(\mathbf{x} - h\mathbf{v})}{2h} + O(h^2).
$$

At $(2, 1)$ and $\mathbf{v} = [1, -2]^\top$, $\mathbf{J}(2, 1)\mathbf{v} = \begin{bmatrix} 4 & 2 \\ 1 & -1 \end{bmatrix}\begin{bmatrix} 1 \\ -2 \end{bmatrix} = [0, 3]^\top$. The direction $\mathbf{v}$ is tangent to the circle to first order, so its first component vanishes, while the line component changes at rate $3$.

Finite differences evaluate the function at perturbed points $\mathbf{x} \pm h\mathbf{v}$. A domain-restricted model may be undefined there. Complex-step or automatic differentiation have their own applicability assumptions; they do not remove the need to test that the residual function matches the model.

## Scaling changes the numerical decision

Let residual scales $s_i > 0$ carry the units of $F_i$ and variable scales $w_j > 0$ carry the units of $x_j$. Define dimensionless scaled residual and step criteria:

$$
r_i(\mathbf{x}) = \frac{F_i(\mathbf{x})}{s_i}, \qquad \|\mathbf{r}(\mathbf{x})\|_\infty = \max_i \left|\frac{F_i(\mathbf{x})}{s_i}\right| \le \tau_F, \qquad \max_j \left|\frac{\Delta_j}{w_j}\right| \le \tau_x.
$$

A tolerance on $\|\mathbf{r}\|_\infty$ then has a coherent dimensionless meaning. Record both scale vectors $\mathbf{s}$ and $\mathbf{w}$ so another implementation can reproduce stopping decisions.

Multiplying an equation by a constant does not change its exact roots, but it changes an unscaled norm and can change the path or termination of a practical algorithm. If two implementations disagree after one equation is written in millimeters rather than meters, inspect scaling before declaring a scientific contradiction.

For a proposed result, report both the original residual values with units and the scaled norm. Do not use solver success as a synonym for acceptable residuals. Conversely, a solver might flag stagnation after reaching a residual acceptable for a particular application; the interpretation needs the stated contract rather than blind trust in a flag.

## Three separate termination questions

First, is the residual $\|\mathbf{r}\|_\infty$ acceptably small on its declared scale? Second, is the update $\max_j |\Delta_j / w_j|$ small relative to variable scales? Third, was the computation stopped by an iteration/evaluation limit, invalid domain, singular Jacobian or line-search failure? A small step alone can result from a nearly singular system or roundoff stagnation while residuals remain large.

Retain iteration count, function-evaluation count, final residual, scaled step and termination reason. Check feasibility and conservation constraints independently. A root outside a physically admissible domain is still unacceptable for that model even when its algebraic residual is tiny.

A constrained minimizer of $\|\mathbf{F}\|_2^2$ need not be a root: it may stop at a nonzero local minimum where $\mathbf{J}^\top \mathbf{F} = \mathbf{0}$ even though $\mathbf{F} \ne \mathbf{0}$. Likewise, a least-squares fitting problem intentionally has residuals when observations are inconsistent. Distinguish equation solving from fitting before interpreting solver output.

## Rehearsal and implementation task

For a separate rehearsal, use $G_1(x, y) = x^2 + y^2 - 10$ and $G_2(x, y) = x - y - 2$, starting at $(3, 0)$. Derive the Jacobian, solve the first correction and compute the new residual. Find all exact roots by substitution and compare them with the iterative result. At $(3, 1)$, test the Jacobian in direction $[1, -1]^\top$ by both multiplication and symmetric differences.

Implement a local driver that accepts a residual function and a correction solver. Keep the merit function and damping rule explicit. Write tests for a known root, the first hand-calculated step, a singular Jacobian, an out-of-domain trial and iteration-limit reporting. A trace showing a decreasing residual is evidence about the selected numerical run, not proof that all initial guesses converge.

## Scope and provenance

The [MIT OCW 2.086 Fall 2014 calendar](https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/pages/calendar/) includes nonlinear systems in its final unit. This original lesson develops Newton linearization, damping, scaling and validation on a two-equation system. Trust-region algorithms, continuation, general constrained optimization and exhaustive root finding remain further topics. No MIT code, exercise or prose was copied. Original instruction is CC BY 4.0 with disclosed AI assistance; qualified review and measured workload remain open.
