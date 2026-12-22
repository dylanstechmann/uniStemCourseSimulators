# Force and moment equilibrium in the body: free-body diagrams of a forearm holding a load

Muscles attach close to joints and act through short lever arms, so holding even a modest weight requires a muscle force many times larger, and the joint carries a large reaction force. Statics makes this precise. This lesson draws a free-body diagram of a forearm holding a load, uses moment equilibrium to find the muscle force and force equilibrium to find the joint reaction, then examines how the muscle's angle and the lever arms change the answer.

## Learning objectives

By the end of this lesson, you should be able to:

1. Draw a free-body diagram for a body segment and apply force and moment equilibrium to find unknown muscle and joint forces.
2. Resolve an angled muscle force into components and compute the resulting joint compression.
3. Interpret mechanical advantage and evaluate how changes in geometry and load affect muscle and joint forces.

## The free-body diagram

Isolate the forearm and hand as one rigid body, held horizontal with the elbow as the pivot. **Synthetic geometry and loads:**

- muscle (biceps-like) pulls upward at 4 cm from the elbow;
- the forearm's weight, 15 N, acts at its center of mass 15 cm from the elbow;
- a load of 50 N is held in the hand 35 cm from the elbow;
- the elbow joint exerts an unknown reaction force R on the forearm.

At rest, the vector sums of forces and moments about any point vanish:

$$\sum \mathbf{F} = \mathbf{0}, \qquad \sum \mathbf{M}_{\text{elbow}} = \mathbf{0}.$$

Choosing the elbow as the moment center removes the joint reaction $\mathbf{R}$ from the moment equation, because its lever arm is zero. That is the trick that makes these problems tractable: take moments about the point where the most unknowns act.

## Moment equilibrium: the muscle force

Counterclockwise moments from the perpendicular muscle force balance clockwise moments from the segment weight $W_{\text{arm}}$ and held load $W_{\text{load}}$:

$$F_m d_m = W_{\text{arm}} d_{\text{arm}} + W_{\text{load}} d_{\text{load}} \implies F_m = \frac{15(0.15) + 50(0.35)}{0.04} = \frac{19.75\;\mathrm{N\cdot m}}{0.04\;\mathrm{m}} = 493.8\;\mathrm{N},$$

nearly ten times the load in the hand. The **mechanical advantage** of this class-3 lever is

$$\mathrm{MA} = \frac{d_{\text{muscle}}}{d_{\text{load}}} = \frac{0.04\text{ m}}{0.35\text{ m}} = 0.114:$$

the arrangement trades force for speed and range, since a small muscle shortening moves the hand a large distance.

## Force equilibrium: the joint reaction

Summing vertical forces ($\sum F_y = 0$) gives the vertical elbow reaction on the forearm:

$$F_m - W_{\text{arm}} - W_{\text{load}} + R_y = 0 \implies R_y = 15 + 50 - 493.8 = -428.8\text{ N}.$$

The minus sign means the joint pushes **down** on the forearm with $428.8\text{ N}$. The joint surface carries a force larger than the load and the arm's weight combined, because it must also resist the muscle's pull.

## An angled muscle

Muscles rarely pull exactly perpendicular to the bone. If the muscle's line of action makes angle $\theta$ with the forearm, resolving $\mathbf{F}_m$ into perpendicular ($F_m\sin\theta$) and axial ($F_m\cos\theta$) components updates the equilibrium equations to

$$F_m = \frac{W_{\text{arm}} d_{\text{arm}} + W_{\text{load}} d_{\text{load}}}{d_m \sin\theta}, \qquad R_x = -F_m \cos\theta, \qquad R_y = W_{\text{arm}} + W_{\text{load}} - F_m \sin\theta.$$

At $\theta = 80^\circ$, supplying the same $493.8\text{ N}$ perpendicular force requires $F_m = 493.8 / \sin 80^\circ = 501.4\text{ N}$. The parallel component $F_m \cos 80^\circ = 87.1\text{ N}$ presses the forearm into the elbow along its length, adding joint compression that a perpendicular-only analysis misses, and yielding resultant joint reaction magnitude $|\mathbf{R}| = \sqrt{R_x^2 + R_y^2} = 437.5\text{ N}$. As the elbow angle changes, so do both the lever arm and the muscle's angle, which is one reason strength varies through a joint's range of motion.

## How large is that muscle stress?

Dividing the perpendicular muscle force by a synthetic physiological cross-sectional area $A_m = 20\text{ cm}^2 = 2.0 \times 10^{-3}\text{ m}^2$ gives a tensile stress of

$$\sigma_m = \frac{F_m}{A_m} = \frac{493.8\text{ N}}{2.0 \times 10^{-3}\text{ m}^2} = 247\text{ kPa}.$$

Skeletal muscle can generate stresses of a few hundred kilopascals at full activation, so this static hold uses a substantial fraction of the capacity of a muscle that size; the comparison shows how quickly lever geometry consumes muscle capacity.

## Common mistakes

- Taking moments about a point other than the joint without including the joint reaction's moment.
- Using full muscle force in the moment equation when only its perpendicular component creates a moment.
- Forgetting the segment's own weight.
- Assigning the joint reaction a direction in advance and then misreading a negative result; a negative value simply means the opposite direction.

## Worked example

**Problem.** The load moves closer to the elbow, to 25 cm. What are the new muscle force and joint reaction (perpendicular muscle)?

**Step 1.** F_m × 0.04 = 15 × 0.15 + 50 × 0.25 = 14.75 N·m, so F_m = 368.8 N.

**Step 2.** R = F_m − 15 − 50 = 303.8 N, again directed down on the forearm.

**Step 3.** Bringing the load 10 cm closer cuts the muscle force by 25%. Load position, not just load weight, sets the internal forces, a point that applies equally to the design of handheld instruments.

## Limits of this lesson

All dimensions and forces are synthetic. The model is a single rigid segment with one muscle; real joints have several muscles sharing load, antagonist co-contraction and changing geometry, so it is not an estimate of loading in any person.
