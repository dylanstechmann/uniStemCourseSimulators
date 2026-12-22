# Indeterminate beams: compatibility, energy and support contact

**Status:** original ungraded instruction with substantial AI assistance. Beams, loads and stiffnesses are synthetic. This reading extends the existing elastic axial-compatibility and beam-deflection lessons to a redundant beam reaction. It is not a structural design, rating or operating instruction.

## Equilibrium is necessary but does not close every structure

A cantilever fixed at A and supported vertically at its far end B has a vertical reaction at A, a fixing couple at A and a vertical reaction at B. With only a vertical distributed load, force and moment equilibrium give two independent equations for those three quantities. Geometry and material response supply the missing relation: the end deflection must match the support displacement while contact is maintained.

Use an ideal straight beam of length $L$ with constant flexural rigidity $EI$, small Euler–Bernoulli deflection, and a uniform downward load $w$ per length. Let $R_B$ be positive upward and end deflection downward positive. Removing the prop at $B$ leaves a cantilever with downward tip deflection $\delta_w = wL^4/(8EI)$, while an upward force $R_B$ produces upward deflection $R_B L^3/(3EI)$. For a level rigid support ($\delta_B = 0$), compatibility and equilibrium give

$$\delta_w - \frac{R_B L^3}{3 E I} = \frac{w L^4}{8 E I} - \frac{R_B L^3}{3 E I} = 0 \implies R_B = \frac{3}{8}w L, \qquad R_A = \frac{5}{8}w L.$$

Equilibrium alone did not determine this sharing; it also used the selected stiffness model and displacement condition.

## Separate external reaction couple from internal bending sign

Take counterclockwise external moment positive. Whole-beam equilibrium about $A$ gives $M_A + R_B L - wL^2/2 = 0$, so the external fixing couple is $+wL^2/8$. Under the common sagging-positive internal bending convention, the internal moment immediately to the right of $A$ is $-wL^2/8$. These have opposite signs because they describe different actions on different free bodies.

For a cut at distance $x$ from $A$, the internal shear and bending-moment polynomials satisfy $dV/dx = -w$ and $dM/dx = V$:

$$V(x) = \frac{5}{8}w L - w x, \qquad M(x) = -\frac{1}{8}w L^2 + \frac{5}{8}w L x - \frac{1}{2}w x^2.$$

At $x = L$, $M(L) = 0$; the left-limit shear is $-3wL/8$ and the upward support reaction jumps it back to zero. The non-end zero (contraflexure point) of $M$ occurs at $x = L/4$. Maximum positive bending occurs where $V = 0$ at $x = 5L/8$, with $M_{\max}^+ = 9wL^2/128$, smaller in magnitude than the fixed-end hogging moment $wL^2/8$.

A correct reaction calculation does not automatically yield a correct moment diagram. Verify endpoints, jumps, derivative relations and units before using M in a stress formula. A sign error in the external fixing couple can produce an apparently plausible diagram that fails the far-end moment condition.

## Recover compatibility through strain energy

The bending strain energy of a linear-elastic beam is $U = \int_0^L \frac{M(x)^2}{2EI}\,dx$. By Castigliano's second theorem (or virtual work with unit downward endpoint load producing $m(x) = -(L - x)$ alongside the cantilever uniform-load moment $M_w(x) = -\frac{1}{2}w(L - x)^2$), the released deflection and endpoint flexibility are

$$\delta_w = \int_0^L \frac{M_w(x)\,m(x)}{E I}\,dx = \frac{w L^4}{8 E I}, \qquad f_{BB} = \int_0^L \frac{m(x)^2}{E I}\,dx = \frac{L^3}{3 E I}, \qquad R_B = \frac{\delta_w}{f_{BB}}.$$

This derivation can extend to a supplied varying $EI(x)$ by retaining it inside both integrals. Substituting one average $EI$ without justification may change reaction sharing. The method still assumes a valid beam kinematics/material model; it does not automatically include shear deformation, large rotation, plasticity or connection compliance.

## A worked synthetic beam

Use L=2 m, w=400 N/m and EI=20000 N m². The released end deflection is 400×2⁴/(8×20000)=0.040 m. Endpoint flexibility is 2³/(3×20000)=1/7500 m/N. The level-prop reaction is 300 N, with R_A=500 N and external fixing couple 200 N m. The fixed-end internal bending moment is −200 N m.

The positive moment maximum is 9×400×2²/128=112.5 N m at x=1.25 m, and the contraflexure point is x=0.5 m. These values close the force, moment and displacement ledgers under the stated ideal assumptions. They say nothing about the suitability of a real beam or support.

## Settlement requires a contact model

If support $B$ settles downward by $\Delta$ while maintaining contact, compatibility $\delta_w - R_B f_{BB} = \Delta$ modifies the prop reaction, subject to the Signorini unilateral contact complementarity conditions (with gap $g = \Delta - \delta_B$):

$$R_B = \frac{3}{8}w L - \frac{3 E I \Delta}{L^3} \quad (\text{while in contact}), \qquad R_B \ge 0, \qquad g = \Delta - \delta_B \ge 0, \qquad R_B\,g = 0.$$

For the worked beam at $\Delta = 0.010\text{ m}$, $R_B = 225\text{ N}$. The other reactions must be recomputed from equilibrium; the original level-prop reactions no longer apply.

A simple prop can push upward but cannot pull the beam downward. If the contact formula predicts $R_B < 0$ for a sufficiently large positive settlement, enforcing that negative force would introduce a tie-down absent from the model. Instead contact is lost: $R_B = 0$ and the beam is the released cantilever, provided its deflection leaves a nonnegative gap $g > 0$. For $\Delta = 0.050\text{ m}$ in the worked case, the free cantilever deflects $0.040\text{ m}$, leaving a $0.010\text{ m}$ gap. The negative algebraic contact reaction is not a physically admissible prop force.

## Rehearsal and report

Use a separate beam L=1.5 m, w=600 N/m and EI=30000 N m². Derive its level reactions, external fixing couple, contraflexure point and positive-moment maximum. Compute released end deflection and then test settlements of 0.005 m and 0.020 m. Decide contact before reporting the final reactions.

Include labeled free bodies, both moment sign conventions, compatibility/energy derivation, unit checks, support assumptions and equilibrium substitutions. Distinguish a structural-model prediction from material or connection validation. An acceptable algebraic residual does not establish a missing contact constraint or a real component's capacity.

The [MIT OCW 2.001 Fall 2006 syllabus](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/pages/syllabus/) and [readings](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/pages/readings/) supply a link-only indeterminacy/deflection/energy-method scope comparator. This original selected example does not deliver the full truss/frame sequence. No source problem, diagram or data was imported. Original material is CC BY 4.0 with AI assistance; qualified review and measured workload remain open.
