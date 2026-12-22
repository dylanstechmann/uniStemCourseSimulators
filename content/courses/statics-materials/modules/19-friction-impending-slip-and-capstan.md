# Friction: impending slip, inclined planes and the capstan effect

**Status:** original, substantially AI-assisted, ungraded and unreviewed instruction. Every body, load and coefficient below is synthetic. This partial hobby/learning lesson uses MIT 2.001 only as a scope comparator; it is not MIT-equivalent instruction, a design basis or operational guidance.

## Learning objectives

1. Construct a contact free-body diagram, choose the friction direction, and distinguish the sub-limit static inequality from equality at impending motion.
2. Solve horizontal and inclined-plane equilibrium and relate the critical angle to the static coefficient and friction angle.
3. Analyze both impending directions and verify that required friction stays within the static bound to obtain an equilibrium interval.
4. Apply and evaluate the ideal capstan relation with radians, correctly identified larger- and smaller-tension sides, and explicit model limits.

## Contact free bodies and impending slip

Isolate the body and replace the contact by a normal force $N$ perpendicular to the surface and a friction force $F$ tangent to it. Add every other applied force before writing equilibrium. Dry Coulomb static friction imposes

$$|F| \le \mu_s N,$$

where $\mu_s$ is the stipulated coefficient of static friction. Equality holds only at **impending relative slip**, not whenever a body rests on a surface. Friction opposes the relative sliding that would occur if the contact could not supply enough tangential force; it need not oppose every applied force. The normal force comes from equilibrium too and is not automatically equal to weight.

For a synthetic 80 N block on a horizontal surface with μ_s = 0.25, vertical balance gives N = 80 N, so the static bound is μ_sN = 20 N. A 12 N horizontal pull requires **12 N of friction opposite the pull**. Writing 20 N instead would violate horizontal equilibrium. At a 20 N pull, the block is at impending motion under this model; above it, the static no-slip solution no longer exists. Once sliding occurs, a different kinetic-friction model with magnitude μ_kN is often stipulated, commonly with μ_k < μ_s. This lesson makes that static/kinetic contrast only and does not analyze sliding dynamics.

## Inclined plane and friction angle

For a block on an incline at angle $\alpha$, choose $x$ uphill and $y$ normal to the plane. With no other tangential load, equilibrium requires N = W cos α and $F = W\sin\alpha$:

$$\frac{|F|}{N} = \tan\alpha \le \mu_s \implies \alpha_{\text{crit}} = \phi_s = \arctan(\mu_s).$$

Here $\phi_s$ is the **friction angle**. For $\mu_s = 1$, the critical angle is **45.0°**. Below that angle friction is sub-limit; at it, slip is impending.

Contact forces are distributed, so their normal resultant need not act at a fixed point under the block's geometric center. Its line of action can shift until both force and moment equilibrium are satisfied. This **normal-resultant shifting** explains how a contact can balance an applied couple without introducing an extra concentrated force. Here it is a free-body concept only, not a bearing-pressure or stability calculation.

## Two-sided counterweight equilibrium

A synthetic 240 N block rests on a 3-4-5 incline, so sin α = 3/5 and cos α = 4/5. An ideal cable parallel to the plane pulls uphill with tension W₀ supplied by a counterweight. Take μ_s = 1/4. Normal balance gives N = 240(4/5) = **192 N**, the downhill gravity component is 240(3/5) = **144 N**, and the static friction bound is (1/4)(192) = **48 N**.

Let signed $F$ be positive uphill. Tangential equilibrium gives $W_0 + F - 144 = 0$, hence $F = 144 - W_0$. Enforcing $|W\sin\alpha - W_0| \le \mu_s W\cos\alpha$ gives the equilibrium interval (**96.0 N ≤ W₀ ≤ 192 N**):

$$W(\sin\alpha - \mu_s\cos\alpha) \le W_0 \le W(\sin\alpha + \mu_s\cos\alpha).$$

Check direction rather than memorizing a formula. At the lower endpoint W₀ = 96.0 N, impending block motion is downhill and friction acts uphill with magnitude 48 N. At the upper endpoint W₀ = 192 N, impending motion is uphill and friction acts downhill with the same magnitude. Between the endpoints, friction takes only the value required by equilibrium. For example, W₀ = 108 N gives F = 144 − 108 = **36.0 N uphill**, safely below the 48 N bound. A proposed W₀ outside the interval would require more than 48 N and is incompatible with static equilibrium.

## Ideal capstan effect

For an ideal flexible line wrapped through total angle $\beta$ around a fixed circular contact, consider a short element subtending $d\theta$. At impending slip, tangential balance gives $dT = \mu_s\,dN$ and normal balance (discarding second-order terms) gives $dN = T\,d\theta$, so $dT/d\theta = \mu_s T$. Integrating from $T_1 = T_{\text{hold}}$ to $T_2 = T_{\text{load}}$ yields the capstan law:

$$\int_{T_1}^{T_2} \frac{dT}{T} = \int_0^{\beta} \mu_s\,d\theta \implies \frac{T_2}{T_1} = \frac{T_{\text{load}}}{T_{\text{hold}}} = e^{\mu_s\beta},$$

with **β in radians** and $T_2 > T_1$. Reversing impending motion exchanges which side needs larger tension; a full turn is $2\pi\text{ rad}$, not $360\text{ rad}$.

With μ_s = 0.25, β = π rad and T_load = 200 N, the ratio is exp(0.25π) = **2.193280…**, so T_hold = 200exp(−0.25π) = **91.1876… N**, reported as **91.2 N**. This is only the exponential relation for an idealized weightless, flexible line, a constant coefficient and impending slip on a fixed contact.

## Common misconceptions

- **“Static friction always equals μ_sN.”** That value is a bound; actual static friction is whatever equilibrium requires up to that bound.
- **“Friction always opposes the applied pull.”** It opposes impending relative slip, which must be checked at each endpoint.
- **“N always equals W.”** On the incline N = W cos α, and other applied forces can change it further.
- **“One impending direction is enough.”** A counterweight can drive either direction, so both bounds are needed.
- **“The capstan angle can be entered in degrees.”** The derived exponential uses radians, and the larger-tension side belongs in the numerator.

## Limits of this lesson

This is mathematical equilibrium practice, not design or operation. Sliding dynamics, rolling resistance, lubricant and material-coefficient selection, wedges, ladders, real member sizing, structural ratings, fabrication, rigging, rescue, lifting and docking guidance, equipment operation, and physical test protocols are excluded. The capstan result is not a working load, holding-load or safety recommendation. The normal-resultant discussion is conceptual only and supplies no pressure distribution or tipping assessment. Qualified subject review and measured instructional workload remain open.

## Sources and provenance

MIT OpenCourseWare, **2.001 Mechanics & Materials I**, Fall 2006, schedules Lecture 4, “Friction,” after equilibrium and planar trusses. The official [syllabus](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/pages/syllabus/), [readings](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/pages/readings/), [Lecture 4 resource page](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/resources/lec4/) and [Lecture 4 PDF](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/95f00a0577d6a6d1dd5c953188ae62e7_lec4.pdf) are link-only scope comparators. They support the static/kinetic distinction, impending-slip bound, incline and friction angle, two-sided equilibrium, resultant shifting and ideal capstan relation; they do not develop wedges or ladders for this lesson. All wording, derivations and synthetic values here are original, with no MIT wording, figures, examples or data copied. Original material is CC BY 4.0 with substantial AI assistance; no qualified approval or owner walkthrough is implied.
