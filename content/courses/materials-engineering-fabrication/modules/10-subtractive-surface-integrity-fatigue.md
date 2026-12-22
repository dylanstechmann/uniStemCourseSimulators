# Subtractive mechanics, surface-integrity geometry and fatigue-notch sensitivity

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All cutting forces, tool radii, surface geometries, notch factors, and materials are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No feeds/speeds, CNC toolpaths, coolant recipes, standard-specific compliance, or production release is supplied.

## Learning objectives

1. Derive Merchant's orthogonal cutting shear-plane force decomposition ($F_s = F_c \cos\phi - F_t \sin\phi$) and minimum-energy shear-angle relation for mechanistic review without prescribing machine parameters.
2. Derive exact circular-arc cusp height and its parabolic Taylor expansion ($h_{\text{cusp}} = s^2 / (8 R)$), contrasting geometric roughness against subsurface surface integrity.
3. Derive fatigue notch knockdown ($K_f = 1 + q(K_t - 1)$) and linearized Goodman tensile residual-stress coupling to evaluate cyclic life risk.

## 1. First-principles derivation: Merchant orthogonal cutting mechanics

In single-point and multi-tooth subtractive removal, intense plastic shear concentrates along a narrow primary shear zone inclined at shear angle $\phi$ to the cutting velocity vector. Treating the chip as a rigid-plastic free body in static equilibrium under a single resultant force $\mathbf{R}$, a two-axis dynamometer resolves $\mathbf{R}$ into the **cutting force** $F_c$ (parallel to cutting velocity) and **thrust force** $F_t$ (perpendicular to the newly generated surface).

Rotating the orthogonal coordinate basis $(F_c, F_t)$ by angle $\phi$ onto the shear plane yields the shear force $F_s$ (parallel to the shear plane) and compressive normal force $F_n$ (perpendicular to the shear plane):

$$F_s = F_c \cos\phi - F_t \sin\phi, \qquad F_n = F_c \sin\phi + F_t \cos\phi.$$

Notice the minus sign in $F_s$: thrust $F_t$ pushes *into* the upward-sloping shear plane, opposing chip shear while increasing normal compression $F_n$. Similarly, projecting $\mathbf{R}$ onto a tool rake face inclined at rake angle $\alpha$ gives rake friction force $F = F_c \sin\alpha + F_t \cos\alpha$ and normal force $N = F_c \cos\alpha - F_t \sin\alpha$, defining friction angle $\beta = \arctan(F / N)$.

For uncut chip thickness $t_0$, width of cut $b$, and flow shear stress $\tau_s$ across shear-plane area $A_s = \frac{b\,t_0}{\sin\phi}$, force balance $F_s = \tau_s A_s = R\cos(\phi + \beta - \alpha)$ combined with $F_c = R\cos(\beta - \alpha)$ yields the mechanistic cutting force and specific cutting energy $u_c = F_c / (b t_0)$:

$$F_c = \frac{\tau_s\,b\,t_0\,\cos(\beta - \alpha)}{\sin\phi\,\cos(\phi + \beta - \alpha)}, \qquad u_c = \frac{F_c}{b\,t_0}.$$

Assuming $\tau_s$, $\alpha$, and $\beta$ are locally constant, minimizing cutting energy with respect to shear angle ($\frac{\partial F_c}{\partial \phi} = 0$) sets $\cos(2\phi + \beta - \alpha) = 0$, deriving **Merchant's minimum-energy shear-angle law**:

$$\phi = \frac{\pi}{4} - \frac{\beta - \alpha}{2}.$$

In design review, high thrust $F_t$ relative to wall bending stiffness ($EI / L^3$) deflects thin ribs and causes dimensional taper or regenerative chatter, while elevated specific energy $u_c$ drives interfacial heat into the workpiece surface layer. This analysis delivers force-balance insight only; it provides no speeds, feeds, or machine instructions.

## 2. Kinematic cusp geometry versus subsurface surface integrity

When a cutter profile of nose or ball radius $R$ makes adjacent passes separated by geometric stepover spacing $s$ ($s < 2R$), consecutive circular arcs of equation $y(x) = R - \sqrt{R^2 - x^2}$ intersect halfway between centers at $x = s / 2$. The **exact geometric cusp height** is therefore:

$$h_{\text{exact}} = R - \sqrt{R^2 - \left(\frac{s}{2}\right)^2} = R\left[1 - \left(1 - \frac{s^2}{4 R^2}\right)^{1/2}\right].$$

Applying the binomial expansion $(1 - u)^{1/2} = 1 - \frac{u}{2} - \frac{u^2}{8} - \cdots$ with $u = \frac{s^2}{4 R^2} \ll 1$ gives:

$$h_{\text{exact}} = \frac{s^2}{8 R} + \frac{s^4}{128 R^3} + \cdots \approx h_{\text{cusp}} = \frac{s^2}{8 R}.$$

Retaining the second term immediately bounds the parabolic approximation error: when $s / R = 0.08$, the relative error is $\frac{s^2}{16 R^2} = 0.04\%$, whereas at aggressive stepover $s / R = 1.0$, parabolic truncation underestimates true cusp height by over $6\%$.

Crucially, $h_{\text{cusp}}$ is an **optimistic geometric lower bound**. Real topography degrades with spindle runout, chatter vibration, plowing below minimum uncut chip thickness, and built-up edge (BUE) tearing. Even more critically, profilometer roughness $R_a$ captures only surface height, never **surface integrity**—subsurface residual stress profile, thermal phase transformations (such as untempered martensitic white layers in abusive grinding or recast layers in electrical discharge machining), plastic work-hardening depth, and microcracking.

## 3. Fatigue notch sensitivity and Goodman tensile residual-stress coupling

Fillets, keyways, and machining grooves concentrate nominal stress by the elastic stress-concentration factor $K_t = \sigma_{\max} / \sigma_{\text{nom}}$. Because cyclic crack initiation requires damage across a finite microstructural process zone rather than a single mathematical point, the observed high-cycle fatigue notch knockdown $K_f \in [1, K_t]$ is parameterized via notch sensitivity $q \in [0, 1]$:

$$K_f = 1 + q\,(K_t - 1), \qquad q_{\text{Neuber}} = \frac{1}{1 + \sqrt{a_N / \rho}},$$

where $\rho$ is notch root radius and $\sqrt{a_N}$ is the Neuber material length constant (smaller in high-strength brittle steels, driving $q \to 1$ and $K_f \to K_t$). Notice the mandatory boundary condition: as $q \to 0$, $K_f \to 1$ (not $0$, which is why multiplying $q K_t$ fails).

Now couple notch knockdown to machining surface integrity. Under fully reversed cyclic loading ($\sigma_m = 0$ externally), a near-surface fabrication residual stress $\sigma_{\text{res}}$ acts algebraically as a superimposed static mean stress ($\sigma_{m,\text{eff}} = \sigma_{\text{res}}$). Substituting $\sigma_m = \sigma_{\text{res}}$ and notched endurance limit $S_{e,\text{notched}} = S_e / K_f$ into the linearized **modified Goodman criterion** ($\frac{\sigma_a}{S_e / K_f} + \frac{\sigma_m}{S_{ut}} = 1$, valid for tensile $\sigma_{\text{res}} \ge 0$ below yield) solves directly for the allowable alternating stress amplitude:

$$\sigma_{a,\text{allow}} = \frac{S_e}{K_f}\left(1 - \frac{\sigma_{\text{res}}}{S_{ut}}\right).$$

This single equation demonstrates quantitatively why two parts with identical $R_a$ and identical $K_f$ suffer drastically different fatigue lives: abusive thermal grinding leaving tensile $\sigma_{\text{res}} = +0.25\,S_{ut}$ slashes allowable cyclic stress amplitude by $25\%$, whereas controlled mechanical finishing leaving compressive residual stress resists crack opening (bounded in practice by cyclic plastic relaxation).

## 4. Quantitative subtractive and surface-integrity regime comparison

| Surface Generation Regime | Topography ($R_a$ / Cusp) | Subsurface Residual Stress | Microstructural Integrity | Cyclic Fatigue Impact |
| --- | --- | --- | --- | --- |
| Ideal kinematic envelope | $h_{\text{cusp}} = s^2/(8R)$ | Assumed zero ($\sigma_{\text{res}} = 0$) | Unaltered bulk alloy | Baseline $S_e / K_f$ only |
| Controlled shear finishing | Near-kinematic, low $R_a$ | Mildly compressive or near-zero | Minimal plastic layer | Preserves nominal $S_e / K_f$ |
| Chatter / built-up edge | Exceeds $s^2/(8R)$, torn | Heterogeneous tensile pockets | Smeared micro-notches | Premature crack initiation |
| Abusive thermal grind / EDM | Low $R_a$ (looks smooth!) | High tensile ($\sigma_{\text{res}} > 0$) | White/recast layer, microcracks | Severe drop via $(1 - \sigma_{\text{res}}/S_{ut})$ |
| Controlled shot-peened layer | Moderate dimpled $R_a$ | Deep compressive ($\sigma_{\text{res}} < 0$) | Cold-worked barrier layer | Retards crack propagation if stable |

## 5. Worked synthetic examples

1. **Merchant shear force, cusp height, and notch factor:** With $F_c = 800\text{ N}$, $F_t = 300\text{ N}$, $\cos\phi = 0.8$, and $\sin\phi = 0.6$, $F_s = 800(0.8) - 300(0.6) = 640 - 180 = 460\text{ N}$ (adding $F_t \sin\phi$ wrongly gives $820\text{ N}$). For $R = 5.0\text{ mm}$ and $s = 0.40\text{ mm}$, $h_{\text{cusp}} = 0.40^2 / (8 \times 5.0) = 0.004\text{ mm} = 4.0\ \mu\text{m}$ (exact circular height is $4.0008\ \mu\text{m}$). For $K_t = 2.6$ and $q = 0.75$, $K_f = 1 + 0.75(2.6 - 1) = 2.2$ (computing $0.75 \times 2.6 = 1.95$ violates $q = 0 \implies K_f = 1$).
2. **Goodman tensile residual-stress knockdown:** A fictional machined alloy has smooth endurance limit $S_e = 300\text{ MPa}$, $S_{ut} = 600\text{ MPa}$, $K_f = 2.0$, and tensile machining residual stress $\sigma_{\text{res}} = +120\text{ MPa}$:
   $$\sigma_{a,\text{allow}} = \frac{300}{2.0}\left(1 - \frac{120}{600}\right) = 150 \times 0.80 = 120.0\text{ MPa}.$$
   Ignoring $\sigma_{\text{res}}$ overestimates allowable cyclic amplitude at $150.0\text{ MPa}$ despite zero change in nominal $R_a$.

## 6. Fabrication failure modes and model-boundary limits

1. **Cosmetic smooth burns:** Polished or finely ground parts can meet strict $R_a$ print callouts while harboring hidden tensile thermal-damage layers and microcracks invisible to tactile profilometry; nital etch, Barkhausen noise, or X-ray diffraction audits are required for critical fatigue parts.
2. **High-strength notch embrittlement:** Raising alloy $S_{ut}$ lowers the Neuber length scale $\sqrt{a_N}$, pushing $q \to 1$ and erasing expected fatigue gains near sharp tool corners.
3. **Cyclic relaxation of compressive stress:** High local overload strains yield the surface layer and relax protective compressive residual stresses during service.
4. **Non-operational boundary:** No spindle speeds, feeds, toolpath coordinates, coolant chemistries, or named authorized human release are supplied.

## 7. Scope and sources

Comparator context is linked from [MIT OCW 2.002 Mechanics and Materials II](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/) and [MIT OCW 3.11 Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/) without importing lectures, labs, or machine-control instructions. This package remains partial, unreviewed, and formative-only.
