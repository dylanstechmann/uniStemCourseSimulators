# Free-body diagrams, contact and friction

## Learning objectives

1. Identify forces on one selected body with explicit axes and interactions.
2. Test static contact feasibility before using a kinetic-friction model.
3. Distinguish contact forces, net forces and frame-dependent interpretations.

## Select one body before drawing arrows

A free-body diagram isolates one declared body and displays only external forces exerted **on** that body, not every interaction in the surrounding scene. For a synthetic block resting on a horizontal support, choose $+\hat{\imath}$ horizontally right and $+\hat{\jmath}$ vertically upward. Gravity acts downward ($-mg\,\hat{\jmath}$), the support supplies an upward normal force ($+N\,\hat{\jmath}$), an applied horizontal push acts right ($+F\,\hat{\imath}$), and friction acts left ($-f\,\hat{\imath}$) when opposing rightward relative sliding or its tendency. The following original text diagram summarizes that selected case.

```text
             N
             ^
             |
      f <-- [block] --> F
             |
             v
             mg
```

Description: four arrows act on the block. $N$ points vertically upward, $mg$ vertically downward, $F$ horizontally right and $f$ horizontally left. Their displayed lengths are schematic rather than a force scale. The direction assigned to friction follows the selected relative-motion tendency and must be reconsidered if the interactions change.

Writing the component balances directly from the diagram yields

$$
\sum F_x = F - f = m a_x, \qquad \sum F_y = N - mg = m a_y.
$$

The support's contact force on the block and the block's contact force on the support are a Newton third-law pair acting on **different** bodies; they never cancel within this one-body diagram. Weight $\vec{W} = -mg\,\hat{\jmath}$ and normal force $\vec{N} = +N\,\hat{\jmath}$ also are not a third-law pair even when $N = mg$. That equality follows strictly from the particular vertical equilibrium balance $a_y = 0$ with no other vertical forces, not from a universal rule that every normal force equals $mg$.

## Contact conditions first

Take synthetic mass $m = 2.0\,\mathrm{kg}$ and $g = 9.81\,\mathrm{m/s^2}$ on a horizontal support with $a_y = 0$ and no other vertical forces. Then

$$
N = mg = (2.0\,\mathrm{kg})(9.81\,\mathrm{m/s^2}) = 19.62\,\mathrm{N}.
$$

If an applied force $\vec{F}$ has a vertical component $F_y$, or the support accelerates vertically at $a_y$, the normal force must be recalculated from $N + F_y - mg = m a_y$, giving $N = m(g + a_y) - F_y$. An ordinary nonadhesive (unilateral) support can push but cannot pull on the block, imposing the contact-feasibility condition

$$
N \ge 0.
$$

If a proposed equilibrium calculation yields $N < 0$ (for example, an upward pull of $25\,\mathrm{N}$ on the $2.0\,\mathrm{kg}$ block gives $N = 19.62 - 25 = -5.38\,\mathrm{N} < 0$), contact is lost and the assumed surface constraint does not hold.

The [OpenStax friction section](https://openstax.org/books/university-physics-volume-1/pages/6-2-friction) is a link-only reference for the Coulomb static/kinetic distinction. Here we stipulate synthetic dry-friction coefficients $\mu_s = 0.40$ and $\mu_k = 0.20$. They are model inputs rather than measured properties of a real material pair. Under the Coulomb model,

$$
\begin{cases}
|f_s| \le f_{s,\max} = \mu_s N & \text{(static regime: zero relative slip)}, \\
f_k = \mu_k N \;\text{ opposing relative slip velocity} & \text{(kinetic regime: nonzero relative slip)}.
\end{cases}
$$

Static friction is bounded by $\mu_s N$; it adjusts to maintain equilibrium up to that bound and does not automatically equal $\mu_s N$.

## Static feasibility is an inequality

For the horizontal $2.0\,\mathrm{kg}$ block ($N = 19.62\,\mathrm{N}$), the static-friction upper bound is

$$
f_{s,\max} = \mu_s N = (0.40)(19.62\,\mathrm{N}) = 7.848\,\mathrm{N}.
$$

Test equilibrium before assuming sliding:

1. **Rightward push $F = 6.0\,\mathrm{N}$ from rest.** Setting $a_x = 0$ requires leftward static friction $f_s = F = 6.0\,\mathrm{N}$. Because $6.0\,\mathrm{N} \le 7.848\,\mathrm{N}$, static equilibrium is feasible in the stipulated model, and $f_s = 6.0\,\mathrm{N}$ (not $7.848\,\mathrm{N}$). Assigning the full $7.848\,\mathrm{N}$ would predict a spurious leftward acceleration against the push, violating the static constraint.
2. **Rightward push $F = 8.0\,\mathrm{N}$ from rest.** Static equilibrium would demand $f_s = 8.0\,\mathrm{N} > 7.848\,\mathrm{N}$, which is infeasible. Once the block slides rightward, the kinetic-friction law applies:

$$
\begin{aligned}
f_k &= \mu_k N = (0.20)(19.62\,\mathrm{N}) = 3.924\,\mathrm{N}, \\
F_{\mathrm{net},x} &= F - f_k = 8.0\,\mathrm{N} - 3.924\,\mathrm{N} = 4.076\,\mathrm{N}, \\
a_x &= \frac{F_{\mathrm{net},x}}{m} = \frac{4.076\,\mathrm{N}}{2.0\,\mathrm{kg}} = 2.038\,\mathrm{m/s^2}.
\end{aligned}
$$

The abrupt switch from $\mu_s$ to $\mu_k$ is a declared idealization; it does not resolve micro-slip transitions or velocity-dependent Stribeck behavior. At $F = f_{s,\max}$ exactly, the inequality permits a limiting static state without determining how a real perturbation breaks stasis. Kinetic friction also requires the sliding direction so its sign is specified: friction opposes relative slip at the interface, not necessarily the center-of-mass velocity in every mechanism.

## Inclined axes reduce confusion

Consider a separate synthetic $m = 2.0\,\mathrm{kg}$ block placed on a plane inclined at $\theta = 30^\circ$ with the same stipulated coefficients $\mu_s = 0.40$ and $\mu_k = 0.20$. Choose $+\hat{x}$ down the slope and $+\hat{y}$ outward normal to the slope. With $a_y = 0$, the normal force, downhill weight component, and maximum static friction are

$$
\begin{aligned}
N &= mg\cos\theta = (2.0\,\mathrm{kg})(9.81\,\mathrm{m/s^2})\cos 30^\circ \approx 16.991418\,\mathrm{N}, \\
W_x &= mg\sin\theta = (2.0\,\mathrm{kg})(9.81\,\mathrm{m/s^2})\sin 30^\circ = 9.81\,\mathrm{N}, \\
f_{s,\max} &= \mu_s N = (0.40)(16.991418\,\mathrm{N}) \approx 6.796567\,\mathrm{N}.
\end{aligned}
$$

Static equilibrium requires uphill friction $f_s = W_x = 9.81\,\mathrm{N}$, which violates $f_s \le f_{s,\max}$ (equivalently, $\tan 30^\circ \approx 0.5774 > \mu_s = 0.40$). The block therefore slides downhill under kinetic friction $f_k = \mu_k N = \mu_k mg\cos\theta$, giving

$$
\begin{aligned}
m a_x &= mg\sin\theta - \mu_k mg\cos\theta, \\
a_x &= g(\sin\theta - \mu_k\cos\theta) = (9.81\,\mathrm{m/s^2})\bigl(\sin 30^\circ - 0.20\cos 30^\circ\bigr) \approx 3.205858\,\mathrm{m/s^2}.
\end{aligned}
$$

Replacing $N$ with $mg$ would overstate friction on the incline. Furthermore, $mg\sin\theta$ and $mg\cos\theta$ are projections of the single weight vector $m\vec{g}$, not two additional physical forces drawn alongside $m\vec{g}$.

## Net force and one interaction differ

In a separate vertical example, a synthetic $m = 2.0\,\mathrm{kg}$ suspended point mass accelerates upward at $a_y = +1.0\,\mathrm{m/s^2}$. Taking upward as positive,

$$
\begin{aligned}
\sum F_y &= T - mg = m a_y = (2.0\,\mathrm{kg})(1.0\,\mathrm{m/s^2}) = 2.0\,\mathrm{N}, \\
T &= m(g + a_y) = (2.0\,\mathrm{kg})(9.81 + 1.0)\,\mathrm{m/s^2} = 21.62\,\mathrm{N}.
\end{aligned}
$$

The rope tension ($21.62\,\mathrm{N}$) and the net upward force ($2.0\,\mathrm{N}$) are distinct quantities; a load cell in the rope reads $T$, not $F_{\mathrm{net}}$. Likewise, stopping a falling body by floor contact while gravity acts requires including both the upward contact force and downward gravity in the momentum balance.

Newton's inertial-frame relation applies strictly to the vector sum $\sum \vec{F}$. Zero acceleration can coexist with several large balancing forces, and constant-velocity motion does not imply the absence of interactions. An accelerating camera or support complicates visually inferred acceleration; explicitly declare the inertial frame before concluding that a free-body diagram contradicts observed motion.

## Worked example

**Problem.** Walk through the contact-feasibility and force-balance workflow for (a) the level $2.0\,\mathrm{kg}$ block pushed by $6.0\,\mathrm{N}$ and by $8.0\,\mathrm{N}$, (b) the $2.0\,\mathrm{kg}$ block on a $30^\circ$ incline ($\mu_s = 0.40$, $\mu_k = 0.20$), and (c) the vertically accelerating $2.0\,\mathrm{kg}$ suspended mass ($a_y = +1.0\,\mathrm{m/s^2}$).

**Step 1 (level block).** Compute $N = 19.62\,\mathrm{N}$ and $f_{s,\max} = 7.848\,\mathrm{N}$. For the $6.0\,\mathrm{N}$ push, $6.0 \le 7.848$, so the block remains at rest with $f_s = 6.0\,\mathrm{N}$. For the $8.0\,\mathrm{N}$ push, static equilibrium fails; under rightward sliding, $f_k = 3.924\,\mathrm{N}$, $F_{\mathrm{net},x} = 4.076\,\mathrm{N}$, and $a_x = 2.038\,\mathrm{m/s^2}$.

**Step 2 (inclined block).** Project weight onto slope-aligned axes ($N \approx 16.991418\,\mathrm{N}$, $W_x = 9.81\,\mathrm{N}$), test $9.81 > f_{s,\max} \approx 6.796567\,\mathrm{N}$ to rule out stasis, and evaluate $a_x = g(\sin 30^\circ - 0.20\cos 30^\circ) \approx 3.205858\,\mathrm{m/s^2}$.

**Step 3 (suspended mass).** Distinguish the rope tension $T = m(g + a_y) = 21.62\,\mathrm{N}$ from the net upward force $F_{\mathrm{net},y} = ma_y = 2.0\,\mathrm{N}$.

## Common mistakes

Do not place action–reaction third-law partners on the same one-body diagram or set static friction to $\mu_s N$ by default without checking the inequality $|f_s| \le \mu_s N$. Verify unilateral contact feasibility ($N \ge 0$), relative sliding direction, and all normal components. Do not confuse projections of one force with separate forces, or mistake a contact/tension reading for the net force.

## Limits of this lesson

Masses, coefficients and imposed motions are synthetic. Contact and Coulomb friction are restricted introductory models, with no actual material pairing, device setting or biological load recommendation. The text diagram is original and fully described but has no assistive-technology review. Original instruction has substantial AI assistance. The course remains partial, unreviewed and formative-only.
