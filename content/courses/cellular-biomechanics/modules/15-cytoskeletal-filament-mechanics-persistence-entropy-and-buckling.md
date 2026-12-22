# Cytoskeletal filament mechanics: persistence length, entropic elasticity and buckling

The [adhesion and cytoskeleton lesson](02-adhesion-cytoskeleton-and-force-transmission.md) described actin filaments, microtubules and intermediate filaments as the cell's load-bearing structures and traced force from the matrix to the nucleus. It treated the filaments qualitatively. This lesson gives them mechanical properties. A filament's **bending stiffness** sets how far thermal motion bends it, measured by its **persistence length**. A flexible chain resists stretching mainly by losing configurational entropy rather than by straining bonds, so it behaves as an **entropic spring**. A stiff filament pushed along its length can **buckle** at a force that depends steeply on its length. All filaments and parameter values here are synthetic, labelled actin-like or microtubule-like for orientation only, and thermal energy is stipulated as $k_B T = 4.1\;\mathrm{pN}\cdot\mathrm{nm} = 4.1 \times 10^{-21}\;\mathrm{J}$.

The MIT OCW [20.310J Molecular, Cellular, and Tissue Biomechanics (Spring 2015) calendar](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/calendar/) opens with single-molecule mechanics (session 2) and returns to microstructural models of the cytoskeleton (session 19). This lesson draws on that scope within the local cytoskeleton week. It uses 20.310J as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate bending stiffness to persistence length, calculate the decay of tangent correlations, and classify a filament as flexible, semiflexible or stiff by comparing its persistence and contour lengths.
2. Calculate the mean-square end-to-end distance of a worm-like chain, the small-extension entropic spring constant, and the force needed for a given fractional extension.
3. Calculate the Euler buckling force of a filament, the length at which it buckles under a given load, and how bundling changes it, and state the assumptions behind each estimate.

## Bending stiffness and persistence length

A thin elastic rod of Young's modulus $E$ and cross-sectional second moment of area $I$ resists bending with flexural rigidity $\kappa = E I$. Describing the filament centerline by its unit tangent vector $\mathbf{t}(s)$ as a function of arc length $s \in [0, L]$, the elastic bending energy is

$$
U_{\mathrm{bend}} = \frac{\kappa}{2}\int_0^L \left|\frac{\partial \mathbf{t}}{\partial s}\right|^2 ds \approx \frac{\kappa\,\theta^2}{2s} \quad (\text{short segment of length } s \text{ bent by small angle } \theta).
$$

At temperature $T$, thermal fluctuations supply energy of order $k_B T$ per bending mode (equipartition gives $\langle \theta^2 \rangle = 2 s k_B T / \kappa$ in 3D across two orthogonal bending planes). The filament loses orientational memory over the **persistence length** $L_p$, and the tangent-vector correlation decays exponentially in 3D:

$$
L_p = \frac{\kappa}{k_B T}, \qquad \langle \mathbf{t}(s)\cdot\mathbf{t}(0) \rangle = \langle \cos\theta(s) \rangle = e^{-s/L_p}.
$$

(For a filament confined to a 2D surface—only one bending plane—the correlation decays half as fast: $\langle\cos\theta(s)\rangle_{\mathrm{2D}} = e^{-s/(2 L_p)}$.)

**Synthetic examples.** An actin-like filament with $L_p = 10\;\mu\mathrm{m}$ has bending stiffness $\kappa = (4.1 \times 10^{-21}\;\mathrm{J})(10 \times 10^{-6}\;\mathrm{m}) =$ **4.1 × 10⁻²⁶ N·m²**. Two points $s = 2\;\mu\mathrm{m}$ apart keep a tangent correlation of $s/L_p = 0.2$, giving e^(−0.2) = **0.82**: nearly straight over that span. A microtubule-like filament with $L_p = 5\;\mathrm{mm}$ has $\kappa = (4.1 \times 10^{-21}\;\mathrm{J})(5 \times 10^{-3}\;\mathrm{m}) =$ **2.05 × 10⁻²³ N·m²**, five hundred times stiffer, and is essentially straight on cellular scales.

**Classification.** Compare persistence length $L_p$ with contour length $L$:

- **Flexible** ($L \gg L_p$): the chain coils randomly like a polymer melt.
- **Semiflexible** ($L \approx L_p$): the filament bends gently under thermal noise without coiling completely.
- **Stiff** ($L \ll L_p$): thermal fluctuations cause negligible bending, so the filament acts like a rigid elastic rod.

Actin-like filaments a few micrometers long sit in the semiflexible regime ($L \sim L_p$), which is why actin networks exhibit strong nonlinear elasticity.

## The worm-like chain

The **worm-like chain (WLC)** models a filament as a continuous, inextensible elastic rod of bending stiffness $\kappa$ in a thermal bath. Integrating the 3D tangent correlation twice along the contour gives the exact mean-square end-to-end distance $\langle R^2 \rangle = \langle |\mathbf{r}(L) - \mathbf{r}(0)|^2 \rangle$:

$$
\begin{aligned}
\langle R^2 \rangle &= \int_0^L \int_0^L \langle \mathbf{t}(s)\cdot\mathbf{t}(s') \rangle\,ds\,ds' = 2 \int_0^L (L - u)\,e^{-u/L_p}\,du \\
&= 2 L_p L\left[1 - \frac{L_p}{L}\left(1 - e^{-L/L_p}\right)\right].
\end{aligned}
$$

The closed form smoothly bridges both asymptotic limits:

- **Rigid-rod limit** ($L \ll L_p$): expanding $e^{-L/L_p} = 1 - \frac{L}{L_p} + \frac{L^2}{2 L_p^2} - \cdots$ yields $\langle R^2 \rangle \approx L^2$.
- **Flexible random-coil limit** ($L \gg L_p$): $\langle R^2 \rangle \approx 2 L_p L = b_K L$, matching a freely jointed chain with **Kuhn length** $b_K = 2 L_p$.

For a semiflexible filament with $L = L_p$, $\langle R^2 \rangle = 2 L^2 e^{-1}$, so the root-mean-square end-to-end distance $\sqrt{\langle R^2 \rangle} = \sqrt{2/e}\,L$ is **0.858 L**, already noticeably shorter than the contour length.

## Entropic elasticity

Pulling the ends of a thermally fluctuating chain apart restricts the number of accessible conformations $\Omega(R)$, lowering configurational entropy $S(R) = k_B \ln \Omega(R)$ and raising free energy $F_{\mathrm{ent}}(R) = -T S(R)$ even without stretching covalent bonds. In the small-extension Gaussian regime ($R \ll L$), the quadratic free energy $F_{\mathrm{ent}}(R) = \frac{3 k_B T}{2 \langle R^2 \rangle} R^2$ yields a linear **entropic spring**:

$$
F = \frac{\partial F_{\mathrm{ent}}}{\partial R} = k_{\mathrm{ent}}\,R, \qquad k_{\mathrm{ent}} \approx \frac{3 k_B T}{\langle R^2 \rangle}.
$$

**Synthetic example.** A flexible polymer with $L_p = 50\;\mathrm{nm}$ and $L = 1.0\;\mu\mathrm{m} = 1000\;\mathrm{nm}$ has $\langle R^2 \rangle = 9.5 \times 10^4\;\mathrm{nm}^2$, so k ≈ 3 × 4.1/95 000 = **1.29 × 10⁻⁴ pN/nm**. Because $k_{\mathrm{ent}} \propto T$, an entropic spring stiffens when warmed—a thermodynamic signature distinguishing entropic elasticity from enthalpic bond stretching in a metal spring.

At larger fractional extensions $x / L$, finite extensibility causes steep nonlinear strain stiffening. The **Marko–Siggia interpolation** for the worm-like chain relates tensile force $F$ to fractional extension $x/L \in [0, 1)$:

$$
\frac{F L_p}{k_B T} = \frac{1}{4(1 - x/L)^2} - \frac{1}{4} + \frac{x}{L}.
$$

For small $x/L \ll 1$, expanding $(1 - x/L)^{-2} \approx 1 + 2(x/L)$ recovers the linear limit $F \approx \frac{3 k_B T}{2 L_p L} x$; as $x/L \to 1^-$, the force diverges as $(1 - x/L)^{-2}$ until enthalpic backbone stretching or domain unfolding takes over. For the same chain with $L_p = 50\;\mathrm{nm}$, half extension needs only **0.10 pN**, while 90% extension needs **2.10 pN**, twenty times more. This is an interpolation rather than an exact force law; its approximation error is not quantified for these synthetic examples, and stretch/unfolding requires additional model information.

## Buckling of stiff filaments

A filament compressed axially by force $F$ stays straight until $F$ reaches the critical **Euler buckling load**. Balancing internal bending moment $M(s) = \kappa\,y''(s)$ against destabilizing moment $-F y(s)$ for a slender rod pinned at both ends ($y(0) = y(L) = 0$) produces the classic Sturm–Liouville eigenvalue problem:

$$
\kappa\,\frac{d^2 y}{ds^2} + F\,y = 0, \qquad y(0) = y(L) = 0 \implies y_n(s) = A_n \sin\!\left(\frac{n\pi s}{L}\right), \qquad F_n = \frac{n^2 \pi^2 \kappa}{L^2}.
$$

The lowest unstable mode ($n = 1$) sets the critical buckling force $F_c$ and the maximum stable length $L_c$ able to support a prescribed load $F$:

$$
F_c = \frac{\pi^2 \kappa}{L^2}, \qquad L_c = \pi\sqrt{\frac{\kappa}{F}}.
$$

**Synthetic examples.** A microtubule-like filament $L = 5\;\mu\mathrm{m}$ long with $\kappa = 2.05 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2$ buckles at

$$
F_c = \frac{\pi^2 (2.05 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2)}{(5 \times 10^{-6}\;\mathrm{m})^2} = 8.1 \times 10^{-12}\;\mathrm{N},
$$

so $F_c$ = **8.1 pN**. An actin-like filament ($\kappa = 4.1 \times 10^{-26}\;\mathrm{N}\cdot\mathrm{m}^2$) only $L = 1\;\mu\mathrm{m}$ long buckles at **0.40 pN**, less than the stall force of a single motor protein. Because $F_c \propto 1/L^2$, halving filament length quadruples its buckling load.

These scaling laws explain several architectural patterns as model consequences rather than claims about any particular cell. Pushing protrusions rely on short or crosslinked bundles. Combining $n$ identical filaments into a bundle increases effective bending stiffness between two structural bounds:

$$
n\,\kappa \;\le\; \kappa_{\mathrm{bundle}} \;\le\; n^2\,\kappa,
$$

where $\kappa_{\mathrm{bundle}} = n\kappa$ applies when filaments slide freely past one another (independent neutral axes) and $\kappa_{\mathrm{bundle}} \approx n^2\kappa$ applies when tight crosslinkers prevent inter-filament shear (a unified cross-section of radius scaling as $\sqrt{n}$, so $I \propto r^4 \propto n^2$). Filaments embedded in an elastic surrounding cytoskeleton experience lateral support and buckle at shorter wavelengths and higher loads than free filaments of equal length.

## Common mistakes

- Treating persistence length $L_p$ as the physical contour length $L$ of the filament; $L_p = \kappa / (k_B T)$ is a ratio of bending rigidity to thermal energy.
- Using the 3D correlation decay $e^{-s/L_p}$ for a filament confined to a 2D surface ($e^{-s/(2 L_p)}$).
- Applying the flexible-chain limit $\langle R^2 \rangle = 2 L_p L$ to a semiflexible filament with $L \approx L_p$.
- Expecting an entropic spring ($k_{\mathrm{ent}} \propto T$) to soften when heated.
- Using a linear spring constant at large fractional extensions where Marko–Siggia stiffening dominates.
- Forgetting that Euler buckling scales as $1/L^2$ and depends on end boundary conditions.
- Mixing $\mathrm{pN}\cdot\mathrm{nm}$ with $\mathrm{J}$ or $\mathrm{N}\cdot\mathrm{m}$; $4.1\;\mathrm{pN}\cdot\mathrm{nm} = 4.1 \times 10^{-21}\;\mathrm{J}$.

## Worked example

**Problem.** A synthetic microtubule-like filament has $\kappa = 2.0 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2$. Find its persistence length, the force at which a $10\;\mu\mathrm{m}$ segment buckles with pinned ends, the longest segment that can bear $5\;\mathrm{pN}$, and the buckling force of a tightly coupled bundle of ten such $10\;\mu\mathrm{m}$ filaments.

**Step 1: persistence length.**

$$
L_p = \frac{\kappa}{k_B T} = \frac{2.0 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2}{4.1 \times 10^{-21}\;\mathrm{J}} = 4.9 \times 10^{-3}\;\mathrm{m},
$$

about 4.9 mm. The filament is stiff on any cellular scale.

**Step 2: buckling at $10\;\mu\mathrm{m}$.**

$$
F_c = \frac{\pi^2 (2.0 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2)}{(1.0 \times 10^{-5}\;\mathrm{m})^2} = 1.97 \times 10^{-12}\;\mathrm{N},
$$

giving $F_c$ = 1.97 pN.

**Step 3: longest segment for $5\;\mathrm{pN}$.**

$$
L_c = \pi\sqrt{\frac{\kappa}{F}} = \pi\sqrt{\frac{2.0 \times 10^{-23}\;\mathrm{N}\cdot\mathrm{m}^2}{5.0 \times 10^{-12}\;\mathrm{N}}} = 6.28 \times 10^{-6}\;\mathrm{m},
$$

giving $L_c$ = 6.28 μm.

**Step 4: bundle.** Tight coupling multiplies $\kappa$ by $n^2 = 10^2 = 100$, so the bundle buckles near 197 pN. Free sliding multiplies $\kappa$ only by $n = 10$, giving about $19.7\;\mathrm{pN}$; finite crosslinker compliance places real bundles between these bounds.

## Limits of this lesson

All filaments and parameter values are synthetic; actin-like and microtubule-like labels are for orientation only. The models assume homogeneous, inextensible, isotropic rods in thermal equilibrium, small deflections for the Euler load and ideal end conditions. Filament polymerization dynamics, active motor forces, network rheology, crosslinker kinetics, prestress and intermediate-filament strain stiffening are not developed. Nothing here describes a measured property of a particular cell or an experimental protocol. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
