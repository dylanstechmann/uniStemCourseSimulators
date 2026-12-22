# Combined stress: principal stresses, Mohr's circle and yield criteria

Earlier lessons found the axial stress from a force and the bending stress from a moment. At most points of a real part these act together with shear, and the question that matters is no longer how large each component is but how large the stress is in the worst direction and whether the combination makes a ductile material yield. A point in a plane stress state has a normal stress on each of two perpendicular faces and a shear stress between them; rotate the faces and all three numbers change, even though the physical state does not. Mohr's circle is a geometric way to follow that change, and yield criteria compress the whole state into one number that can be compared with a test result. This lesson works through plane stress with synthetic values.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the principal stresses, their orientation and the maximum in-plane shear stress for a plane stress state.
2. Use the stress-transformation equations to find the stress on an inclined plane.
3. Compare the von Mises and Tresca criteria for a ductile material and state what they do not cover.

## Stress on an inclined plane

A plane stress state is specified by components $\sigma_x$, $\sigma_y$, and $\tau_{xy}$ (with $\sigma_z = \tau_{xz} = \tau_{yz} = 0$). Writing force equilibrium on a differential triangular Cauchy wedge whose inclined face has unit outward normal $(\cos\theta, \sin\theta)$ rotated counter-clockwise by $\theta$ from the $x$ axis, and applying double-angle trigonometric identities, yields the 2D stress-transformation equations:

$$\sigma_\theta = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta,$$

$$\tau_\theta = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta.$$

Sign conventions for shear differ between textbooks; the principal values below do not depend on the convention. **Synthetic state:** σx = 80 MPa, σy = 20 MPa and τxy = 30 MPa. On the plane at θ = 30°, σθ = 50 + 30 cos 60° + 30 sin 60° = **90.98 MPa** and τθ = −10.98 MPa. Adding $\sigma_\theta + \sigma_{\theta + 90^\circ}$ eliminates the trigonometric terms, showing that the trace $\sigma_x + \sigma_y = 100\text{ MPa}$ is a rotational invariant of the stress tensor.

## Principal stresses and Mohr's circle

Eliminating $2\theta$ between the two transformation equations yields the equation of **Mohr's circle** in the $(\sigma, \tau)$ plane, centered at $\sigma_{\text{avg}} = (\sigma_x + \sigma_y)/2$ with radius $R$:

$$\left(\sigma_\theta - \sigma_{\text{avg}}\right)^2 + \tau_\theta^2 = R^2, \qquad \sigma_{\text{avg}} = \frac{\sigma_x + \sigma_y}{2}, \qquad R = \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}.$$

The faces on which $\tau_\theta = 0$ are the **principal planes**, and the extreme normal stresses on them are the **principal stresses** $\sigma_1 \ge \sigma_2$:

$$\sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2}, \qquad \tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}.$$

In Mohr's circle these lie at the ends of the horizontal diameter; a physical plane rotation of $\theta$ moves the stress point by $2\theta$ around the circle. For the synthetic state, the centre is 50 MPa, R = √(30² + 30²) = **42.43 MPa**, so σ1 = **92.43 MPa** and σ2 = **7.57 MPa**, on planes at θp = ½ atan(2 × 30/60) = **22.5°** from the $x$ axis. The largest in-plane shear stress is $\tau_{\max,\text{in-plane}} = R = 42.43\text{ MPa}$, occurring on planes $45^\circ$ away from the principal planes ($90^\circ$ on the circle) where $\sigma = \sigma_{\text{avg}} = 50\text{ MPa}$. Because the out-of-plane principal stress is $\sigma_3 = 0$, the absolute maximum shear stress in three dimensions is

$$\tau_{\max,3\text{D}} = \frac{1}{2}\max\left(|\sigma_1 - \sigma_2|,\; |\sigma_1|,\; |\sigma_2|\right),$$

here σ1/2 = 46.21 MPa, which exceeds the in-plane value whenever $\sigma_1$ and $\sigma_2$ share the same sign.

## Yield criteria for ductile materials

A uniaxial tensile test gives one yield stress $\sigma_y$. Comparing a multiaxial plane-stress state against $\sigma_y$ uses either the maximum-shear (**Tresca**) or distortion-energy (**von Mises**) criterion:

$$\sigma_{\text{Tresca}} = \max\left(|\sigma_1|,\; |\sigma_2|,\; |\sigma_1 - \sigma_2|\right) = \sigma_y,$$

$$\sigma_{\text{vM}} = \sqrt{\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2} = \sigma_y.$$

For the synthetic state, σ_vm = **88.88 MPa** by either expression and the Tresca value is 92.43 MPa. With $\sigma_y = 120\text{ MPa}$, the factor of safety against first yield is **1.350** by von Mises and 1.298 by Tresca. Tresca is the more conservative of the two, differing by at most $1 - \sqrt{3}/2 \approx 13.4\%$ (or $2/\sqrt{3} - 1 \approx 15.5\%$ in shear stress ratio). In pure shear ($\sigma_1 = -\sigma_2 = \tau$), Tresca gives $\sigma_y/2 = 60\text{ MPa}$ and von Mises gives σ_y/√3 = **69.28 MPa**; for ductile metals tested in torsion, the von Mises prediction is usually the closer.

## What the criteria do not cover

These criteria describe the onset of plastic yielding in isotropic, ductile materials whose yield stress is the same in tension and compression. Brittle materials such as ceramics and many glassy polymers fail by fracture, usually governed by the largest tensile principal stress, and their compressive strength is much higher than their tensile strength. Bone and other biological tissues are anisotropic and have different tensile and compressive strengths; fibre composites have strengths that depend on direction. A von Mises number for such a material is not a failure prediction. The criteria also say nothing about fatigue, stress concentrations or buckling, which have their own lessons.

## Common mistakes

- Using θ where 2θ is needed on Mohr's circle, or the reverse.
- Reporting the largest of σx and σy as the largest normal stress, when the principal stress is larger whenever τxy is not zero.
- Treating the von Mises stress as a stress that acts on a particular plane.
- Using von Mises for a brittle material.
- Dropping the third principal stress (zero in plane stress) when applying the Tresca criterion to a state in which both principal stresses have the same sign.
- Mixing sign conventions for shear within one problem.

## Worked example

**Problem.** A synthetic point has σx = 60 MPa, σy = −20 MPa and τxy = 35 MPa, in a ductile material with σ_y = 150 MPa. Find the principal stresses and angle, and the factors of safety by von Mises and Tresca.

**Step 1: circle.** Centre = (60 + (−20))/2 = 20 MPa, half-difference = 40 MPa and R = √(40² + 35²) = 53.15 MPa.

**Step 2: principal values.** σ1 = 20 + 53.15 = 73.15 MPa and σ2 = 20 − 53.15 = −33.15 MPa, at θp = ½ atan(2 × 35/80) = 20.59°.

**Step 3: von Mises.** σ_vm = √(73.15² − (73.15)(−33.15) + (−33.15)²) = 94.21 MPa, so n = 150/94.21 = 1.592.

**Step 4: Tresca.** The principal stresses have opposite signs, so σ1 − σ2 = 106.30 MPa is the largest of the three differences and n = 150/106.30 = 1.411, lower than the von Mises value as expected.

## Limits of this lesson

All numbers are synthetic. The lesson treats plane stress in a linear elastic, isotropic material and the onset of yielding only; it does not cover three-dimensional stress, anisotropic tissue, fracture, fatigue or stress concentrations, and a factor of safety against first yield is not a statement about the safety of any device or person.
