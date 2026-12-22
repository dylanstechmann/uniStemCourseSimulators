# Buckling of slender struts: Euler's critical load, effective length and slenderness

A short, thick block of material loaded in compression fails when the stress reaches the strength of the material. A long, thin strut can fail much earlier, by bowing sideways at a load that its material could carry many times over. The strut has not been crushed; it has become unstable, and the sideways deflection grows suddenly once a critical load is reached. Slender members are common in the systems this course models: the struts of a lattice scaffold, the columns of a printed frame, an array of thin pillars, and the trabecular struts of bone. This lesson gives Euler's formula for the critical load, shows how the end conditions and the slenderness ratio change it, and states when the formula applies at all. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the second moment of area, radius of gyration and slenderness ratio of a solid circular strut.
2. Use Euler's formula with an effective-length factor to find the critical load and critical stress, and see how they scale with length and diameter.
3. Decide whether elastic buckling or yielding governs a given strut, and size a strut for a design load.

## Buckling is a stability limit

Consider an ideal straight strut, loaded exactly along its axis. Below a critical load, if you push it sideways a little it springs back. Above the critical load, the straight shape is no longer stable and a small disturbance grows into a large bow. The critical load depends on the **stiffness** of the strut, through the elastic modulus E and the second moment of area I, and on its length. It does not depend on the yield strength. Two steel struts of the same dimensions buckle at the same load even if one is made of a much stronger steel, because their modulus is the same. This is the main difference between buckling and the strength limits of earlier lessons, and it explains why making a strut stronger without making it stiffer does not help.

## Euler's critical load

Consider an ideal, straight, linearly elastic strut of length $L$ and flexural rigidity $EI$ carrying an axial compressive load $P$. Under a small lateral deflection $v(x)$, the internal bending moment in the deformed configuration is $M(x) = -P\,v(x)$. Substituting into the Euler–Bernoulli beam equation $EI\,v''(x) = M(x)$ yields the harmonic eigenvalue problem with $k^2 = P/(EI)$:

$$EI\,\frac{d^2 v}{dx^2} + P\,v = 0 \implies v(x) = C_1 \sin(kx) + C_2 \cos(kx), \qquad k = \sqrt{\frac{P}{EI}}.$$

For pinned–pinned ends, $v(0) = 0$ forces $C_2 = 0$, and $v(L) = 0$ permits a nontrivial buckled mode ($C_1 \neq 0$) only when $\sin(kL) = 0$, so the lowest eigenvalue is $kL = \pi$. Generalizing to other end constraints via the effective length $KL$ gives Euler's critical buckling load:

$$P_{\text{cr}} = \frac{\pi^2 E I}{(K L)^2},$$

where $K = 1$ for pinned–pinned, $K = 0.5$ for fixed–fixed, $K \approx 0.7$ for fixed–pinned, and $K = 2$ for fixed–free (cantilever) ends. The more the ends are restrained, the higher the critical load. For a solid circular strut of diameter $d$, the section properties and radius of gyration $r$ are

$$I = \frac{\pi d^4}{64}, \qquad A = \frac{\pi d^2}{4}, \qquad r = \sqrt{\frac{I}{A}} = \frac{d}{4}.$$

**Synthetic strut:** diameter d = 0.5 mm, length L = 5 mm, E = 2 GPa and pinned ends ($K = 1$). Then I = π × 0.5⁴/64 = **3.068 × 10⁻¹⁵ m⁴** (0.003068 mm⁴), A = 0.19635 mm² and r = 0.125 mm. The critical load is P_cr = π² × 2000 N/mm² × 0.003068 mm⁴ / (5 mm)² = **2.422 N**. Doubling the length to 10 mm gives 0.6056 N, one quarter, because the length is squared. Fixing both ends (K = 0.5) gives 9.689 N, four times the pinned value. Because $I \propto d^4$, doubling the diameter at the same length multiplies the critical load by 16.

## Slenderness ratio and critical stress

Dividing the critical load by cross-sectional area $A$ and writing $I = A r^2$ expresses the critical buckling stress in terms of the dimensionless **slenderness ratio** $\lambda = KL/r$:

$$\sigma_{\text{cr}} = \frac{P_{\text{cr}}}{A} = \frac{\pi^2 E}{\lambda^2}, \qquad \lambda = \frac{K L}{r}.$$

For the strut above, λ = 5/0.125 = **40** and σ_cr = π² × 2000 MPa/40² = **12.34 MPa**. The critical stress depends only on the material modulus and on the slenderness; it falls with the square of $\lambda$. A strut made more slender by lengthening it or thinning it has a rapidly falling buckling stress, while the material's yield stress is unchanged.

## When Euler's formula applies

Euler's formula assumes that the strut stays elastic. If $\sigma_{\text{cr}}$ exceeds the yield stress $\sigma_y$, the strut yields or crushes before it can buckle elastically, and Euler's formula overestimates capacity. Equating $\sigma_{\text{cr}} = \sigma_y$ defines the **transition slenderness** $\lambda^*$:

$$\frac{\pi^2 E}{(\lambda^*)^2} = \sigma_y \implies \lambda^* = \pi\sqrt{\frac{E}{\sigma_y}}.$$

With σ_y = 40 MPa and E = 2000 MPa, λ* = **22.21**. Struts with $\lambda \gg \lambda^*$ fail by elastic buckling (the strut above, with $\lambda = 40$, is one); struts with $\lambda \ll \lambda^*$ fail by yielding at load $\sigma_y A$; between them lies an inelastic transition in which neither simple formula is accurate.

## From analysis to design

To size a solid circular strut for a target critical load $P_{\text{design}}$, substitute $I = \pi d^4/64$ into Euler's formula and invert for diameter $d$:

$$d = \left(\frac{64\,P_{\text{design}}\,(K L)^2}{\pi^3 E}\right)^{1/4}.$$

For P_design = 5 N, L = 5 mm, $K = 1$, and E = 2000 MPa this gives **d = 0.599 mm**, with a slenderness of 33.4, which is above $\lambda^*$, so the elastic formula is self-consistent. The fourth-power dependence means a small error in diameter produces a large error in capacity, and any working load must sit below $P_{\text{cr}}$ by an appropriate safety factor because the ideal Euler load is an upper bound for real members.

## Imperfections

Real struts are not perfectly straight, not perfectly centred and not perfectly uniform. An initial bow or an off-axis load turns the sudden buckling of the ideal strut into a gradual increase of deflection and a maximum load that is below the Euler value, and the shortfall is largest for struts near the transition slenderness. Residual stresses, creep of polymers under sustained load, and temperature also reduce capacity. A lattice with many struts has a further complication: buckling of a single strut may be followed by redistribution of load to its neighbours.

## Common mistakes

- Using the crushing load σ_y A for a slender strut, or Euler's formula for a stocky one.
- Using the wrong effective-length factor for the actual end conditions.
- Forgetting that I contains d⁴, so that the critical load is very sensitive to diameter.
- Expecting a stronger material with the same modulus to raise the elastic critical load.
- Treating the Euler load as a safe working load without a factor of safety.
- Mixing units: E in MPa with I in mm⁴ and L in mm gives a load in N, but E in Pa with I in mm⁴ does not.

## Worked example

**Problem.** A synthetic strut has d = 0.8 mm, L = 6 mm, E = 1500 MPa, σ_y = 30 MPa, and one end fixed and the other pinned (K = 0.7). Find the Euler critical load, the slenderness ratio, the transition slenderness, and decide which mode governs.

**Step 1: section properties.** I = π × 0.8⁴/64 = 0.02011 mm⁴, A = 0.5027 mm² and r = d/4 = 0.20 mm.

**Step 2: Euler load.** P_cr = π² × 1500 × 0.02011/(0.7 × 6)² = 16.87 N, which corresponds to σ_cr = 33.57 MPa.

**Step 3: slenderness.** λ = 0.7 × 6/0.20 = 21. The transition slenderness is λ* = π √(1500/30) = 22.21.

**Step 4: which governs.** Since λ = 21 is below λ* = 22.21, the Euler stress (33.57 MPa) exceeds the yield stress (30 MPa) and the strut yields first. The yield load is σ_y A = 30 × 0.5027 = 15.08 N, below the Euler value of 16.87 N, so the Euler formula would have overestimated the capacity by 12%. Because λ is close to λ*, the strut is in the transition range, and its real capacity would be a little below both numbers.

## Limits of this lesson

All numbers are synthetic. The lesson treats ideal, straight, solid circular struts of linear elastic material, with the textbook effective-length factors and no allowance for imperfections, creep or load redistribution. Real lattices and bones are not made of ideal pinned struts, and the inelastic range between the Euler and yield limits needs more than the two simple formulas given here. Nothing in this lesson is a design check for any device or structure.
