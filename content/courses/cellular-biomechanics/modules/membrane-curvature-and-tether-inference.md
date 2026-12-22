# Membrane curvature and tether inference

The aspiration lesson uses a liquid-drop cortical-tension model. A membrane sheet with bending energy answers a different mechanical question. This original foundation minimizes the effective energy of a long cylindrical tube under stipulated tension, then asks which parameters force and radius can identify. All values are invented teaching inputs; no measured membrane, cortex or cell type is represented.

## Specify the selected sheet model

Adopt a Helfrich-type bending energy density $\frac{\kappa}{2}(2H)^2$ with positive bending rigidity $\kappa > 0$ and zero spontaneous curvature ($c_0 = 0$), augmented by a constant positive surface-tension reservoir energy $\sigma > 0$ per unit area:

$$
E = \iint_A \left[\frac{\kappa}{2}(2H)^2 + \sigma\right] dA, \qquad 2H = c_1 + c_2.
$$

This selected model omits in-plane static shear elasticity, explicit actomyosin cortex coupling, transmembrane pressure work, membrane viscosity, active stress, end-cap curvature, and finite-reservoir area constraints.

For a long cylindrical membrane tether of uniform radius $r > 0$ and length $L$, the principal curvatures are $c_1 = 1/r$ (circumferential) and $c_2 = 0$ (axial), so $2H = 1/r$ and the lateral surface area is $A = 2\pi r L$. Integrating over the cylinder yields the total energy $E(r, L)$ and effective energy per unit length $\mathcal{E}(r)$:

$$
E(r, L) = \left(\frac{\kappa}{2 r^2} + \sigma\right)(2\pi r L) \implies \mathcal{E}(r) = \frac{E}{L} = \frac{\pi\kappa}{r} + 2\pi\sigma r.
$$

Take $\kappa$ in $\mathrm{pN}\cdot\mathrm{nm}$, $\sigma$ in $\mathrm{pN/nm}$, and $r$ in $\mathrm{nm}$. Both terms in $\mathcal{E}(r) = E/L$ have units of force ($\mathrm{pN}$): bending rigidity $\kappa$ has dimensions of energy, whereas tension $\sigma$ has dimensions of force per length (energy per area). A bulk elastic modulus or cortical-tension estimate cannot be substituted for either coefficient without an explicit physical model linking them.

## Minimize at the stated reservoir condition

At fixed positive $\kappa$, $\sigma$, and tube length $L$, minimize $\mathcal{E}(r)$ with respect to radius $r > 0$. Setting the first derivative to zero gives the stationary radius $r_*$:

$$
\frac{d\mathcal{E}}{dr} = -\frac{\pi\kappa}{r^2} + 2\pi\sigma = 0 \implies r_* = \sqrt{\frac{\kappa}{2\sigma}}.
$$

Checking the second derivative confirms strict convexity everywhere on $(0, \infty)$:

$$
\frac{d^2\mathcal{E}}{dr^2} = \frac{2\pi\kappa}{r^3} > 0.
$$

Because $\mathcal{E}(r) \to +\infty$ both as $r \to 0^+$ (bending dominates) and as $r \to +\infty$ (tension dominates), $r_*$ is the unique global minimum of the positive-radius problem. If $\sigma \to 0^+$, the finite optimum disappears ($r_* \to \infty$); a closed vesicle with fixed total area or volume would instead require explicit global constraints and admissibility conditions.

With $r$ equilibrated at $r_*$ and coefficients $(\kappa, \sigma)$ held fixed by the reservoir, the quasi-static axial extension force $F$ equals the derivative of total energy with respect to length:

$$
F = \left.\frac{\partial E}{\partial L}\right|_{r = r_*} = \mathcal{E}(r_*) = \frac{\pi\kappa}{r_*} + 2\pi\sigma r_* = 2\pi\sqrt{2\kappa\sigma} = 4\pi\sigma r_*.
$$

Notice exact **energy equipartition** at the equilibrium radius: the bending and tension contributions to energy per length are equal,

$$
\mathcal{E}_{\mathrm{bend}}(r_*) = \frac{\pi\kappa}{r_*} = \pi\sqrt{2\kappa\sigma} = 2\pi\sigma r_* = \mathcal{E}_{\mathrm{tens}}(r_*) = \frac{F}{2}.
$$

This result is an equilibrium derivative of the declared effective energy, not a dynamic prediction for rapid tether pulling against membrane viscosity, cytoskeleton detachment, or a finite closed cell reservoir.

## Worked radius and force

**Worked example.** Choose $\kappa = 80\;\mathrm{pN}\cdot\mathrm{nm}$ and $\sigma = 0.01\;\mathrm{pN/nm}$:

$$
r_* = \sqrt{\frac{80}{2(0.01)}} = \sqrt{4000} \approx 63.245553\;\mathrm{nm}, \qquad F = 2\pi\sqrt{2(80)(0.01)} = 2\pi\sqrt{1.6} \approx 7.9476706\;\mathrm{pN}.
$$

Doubling tether length $L$ under this fixed-reservoir model doubles total energy $E = F L$ while leaving the equilibrium holding force $F$ constant; a depleted or finite membrane reservoir would violate that premise.

**Distinct rehearsal.** Choose $\kappa = 72\;\mathrm{pN}\cdot\mathrm{nm}$ and $\sigma = 0.02\;\mathrm{pN/nm}$:

$$
r_* = \sqrt{\frac{72}{2(0.02)}} = \sqrt{1800} \approx 42.426407\;\mathrm{nm}, \qquad F = 2\pi\sqrt{2(72)(0.02)} = 2\pi\sqrt{2.88} \approx 10.662919\;\mathrm{pN}.
$$

Retain full intermediate precision in square roots before rounding final responses to three significant figures.

## Joint observations identify more than one force

Measuring extension force $F$ alone identifies only the product $\kappa\sigma$:

$$
\kappa\sigma = \frac{F^2}{8\pi^2}.
$$

Infinitely many positive pairs $(\kappa, \sigma)$ lie along the hyperbola $\kappa\sigma = \mathrm{const}$ and produce the exact same holding force $F$ while predicting different tube radii $r_*$. Supplying an independent equilibrium radius $r = r_*$ resolves the degeneracy and yields exact closed-form inverse relations:

$$
\sigma = \frac{F}{4\pi r}, \qquad \kappa = \frac{F r}{2\pi}.
$$

For a separate synthetic observation $F = 12\pi\;\mathrm{pN}$ and $r = 30\;\mathrm{nm}$:

$$
\sigma = \frac{12\pi\;\mathrm{pN}}{4\pi (30\;\mathrm{nm})} = 0.1\;\mathrm{pN/nm}, \qquad \kappa = \frac{(12\pi\;\mathrm{pN})(30\;\mathrm{nm})}{2\pi} = 180\;\mathrm{pN}\cdot\mathrm{nm}.
$$

With a stipulated thermal energy scale of $k_B T = 4\;\mathrm{pN}\cdot\mathrm{nm}$, the inferred bending rigidity is $\kappa / (k_B T) = 180 / 4 = 45$ thermal-energy units. Checking equipartition at this optimum, both bending and tension contributions equal $6\pi\;\mathrm{pN}$ ($\pi\kappa/r = 6\pi\;\mathrm{pN}$ and $2\pi\sigma r = 6\pi\;\mathrm{pN}$), summing to the supplied force $12\pi\;\mathrm{pN}$.

Inspecting parameter scaling at fixed $\kappa$, quadrupling tension ($\sigma \mapsto 4\sigma$) halves the equilibrium radius and doubles the holding force:

$$
\frac{r_*(4\sigma)}{r_*(\sigma)} = \frac{1}{\sqrt{4}} = \frac{1}{2}, \qquad \frac{F(4\sigma)}{F(\sigma)} = \sqrt{4} = 2.
$$

That scaling checks the formulas independently, but it does not prove that a real biochemical perturbation changes only $\sigma$; shifts in bending rigidity $\kappa$, cortex–membrane attachment, or reservoir access can equally alter $(F, r_*)$.

## Evidence and classical credit

Retain the selected energy, boundary and reservoir conditions, units, minimization, force derivative, and inverse residuals. Verify any inferred pair $(\kappa, \sigma)$ by forward-predicting both $F$ and $r_*$ again. A precise force without an independent radius measurement cannot uniquely identify two parameters, and a clean inversion establishes conditional mathematical consistency rather than membrane identity or empirical model validity.

[MIT OCW 20.310J Spring 2015 calendar](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/calendar/) lecture 20 supplies link-only membrane stretch/bending/tension scope. Classical bibliographic credit: W. Helfrich, *Elastic properties of lipid bilayers: theory and possible experiments* (1973), [PMID 4273690](https://pubmed.ncbi.nlm.nih.gov/4273690/), DOI 10.1515/znc-1973-11-1209. The bibliographic record was verified; full paper text was not examined. The selected energy and original calculations above are stated self-contained, with no imported source text, figure, problem or dataset. Full membrane/cortex theory, experimental validity, workload and qualified review remain open; the course stays partial and unreviewed.
