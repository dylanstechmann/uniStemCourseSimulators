# Turing Reaction–Diffusion Patterning, Activator–Inhibitor Instabilities, and Pattern Wavelength

**Course:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, or wet-lab claims.

## 1. Homogeneous Stability vs. Diffusion-Driven Symmetry Breaking

Periodic anatomical arrays—such as avian feather placodes, mammalian hair follicles, zebrafish pigment stripes, and palatal rugae—frequently emerge from initially uniform tissues without an external pre-pattern. Alan Turing (1952) and Alfred Gierer & Hans Meinhardt (1972) showed that coupling two diffusing species ($u$ and $v$) with local reaction kinetics $f(u,v)$ and $g(u,v)$ can make a uniform steady state $(u^*, v^*)$ stable to homogeneous perturbations yet **unstable to finite-wavelength spatial perturbations**:

$$\frac{\partial u}{\partial t} = f(u,v) + D_u \frac{\partial^2 u}{\partial x^2}, \qquad \frac{\partial v}{\partial t} = g(u,v) + D_v \frac{\partial^2 v}{\partial x^2}.$$

Let the local reaction Jacobian evaluated at $(u^*, v^*)$ be $\mathbf{J} = \begin{pmatrix} f_u & f_v \\ g_u & g_v \end{pmatrix}$. Stability of the well-mixed system ($k = 0$ spatial mode) requires:

$$\text{tr}(\mathbf{J}) = f_u + g_v < 0, \qquad \det(\mathbf{J}) = f_u g_v - f_v g_u > 0.$$

## 2. Dispersion Relation, Critical Diffusivity Ratio, and Turing Wavelength

Testing a spatial Fourier mode $\delta\mathbf{w}(x,t) \propto e^{\sigma t + i q x}$ with wavenumber $q$ transforms the linearized system into $\mathbf{J}_q = \mathbf{J} - q^2\text{diag}(D_u, D_v)$. Its trace $\text{tr}(\mathbf{J}_q) = f_u + g_v - q^2(D_u + D_v)$ remains strictly negative for all $q > 0$, so instability can arise **only** if $\det(\mathbf{J}_q) < 0$ for some band of nonzero wavenumbers $q$:

$$h(q^2) = \det(\mathbf{J}_q) = D_u D_v q^4 - (D_v f_u + D_u g_v) q^2 + (f_u g_v - f_v g_u) < 0.$$

Because $D_u, D_v, \det(\mathbf{J}) > 0$, $h(q^2)$ achieves a negative minimum only when two conditions hold simultaneously:
1. **Cross-sign kinetics:** $D_v f_u + D_u g_v > 0$, requiring one species (activator $u$, $f_u > 0$) to self-activate while the other (inhibitor $v$, $g_v < 0$) decays faster than it activates.
2. **Supercritical diffusivity separation:** Setting the minimum of $h(q^2)$ at $q_c^2 = \frac{D_v f_u + D_u g_v}{2 D_u D_v}$ below zero requires:
   $$D_v f_u + D_u g_v > 2\sqrt{D_u D_v\,(f_u g_v - f_v g_u)}.$$

In dimensionless form with diffusivity ratio $d = D_v / D_u$, this quadratic inequality yields the **minimum critical diffusivity ratio** $d_c$ needed for Turing stripes or spots. Right at the critical bifurcation threshold ($D_v f_u + D_u g_v = 2\sqrt{D_u D_v \det(\mathbf{J})}$), the fastest-growing unstable wavenumber $q_c$ and **critical Turing wavelength** $\Lambda_c$ satisfy:

$$q_c^2 = \sqrt{\frac{\det(\mathbf{J})}{D_u D_v}}, \qquad \Lambda_c = \frac{2\pi}{q_c} = 2\pi\left(\frac{D_u D_v}{f_u g_v - f_v g_u}\right)^{1/4}.$$

## 3. Schnakenberg Kinetics and Developmental Pattern Scaling

In the canonical **Schnakenberg activator–inhibitor** model with dimensionless production $(a, b)$:

$$f(u,v) = a - u + u^2 v, \qquad g(u,v) = b - u^2 v,$$

the unique steady state is $u^* = a + b$ and $v^* = \frac{b}{(a+b)^2}$, giving Jacobian entries $f_u = \frac{b - a}{a + b}$, $f_v = (a+b)^2$, $g_u = -\frac{2b}{a+b}$, and $g_v = -(a+b)^2$. Notice that $f_u > 0$ (self-activation) requires $b > a$, while $\det(\mathbf{J}) = (a+b)^2 > 0$. On an embryonic skin patch of length $L$, discrete integer/half-integer modes $q_m = m\pi / L$ compete: changing $L$ or $D_v/D_u$ can switch spot rows into stripes or alter placode count without changing transcription-factor identities.

## 4. Worked Example: Synthetic Feather-Placode Dispersion Check

Consider synthetic dermal patterning system `SynthPlacode-3A` with linearized Jacobian entries $f_u = +0.400\text{ h}^{-1}$, $f_v = -0.900\text{ h}^{-1}$, $g_u = +0.800\text{ h}^{-1}$, $g_v = -0.600\text{ h}^{-1}$, activator diffusivity $D_u = 5.00\ \mu\text{m}^2/\text{h}$, and inhibitor diffusivity $D_v = 80.0\ \mu\text{m}^2/\text{h}$:

1. **Homogeneous stability:**
   $$\text{tr}(\mathbf{J}) = 0.400 - 0.600 = -0.200\text{ h}^{-1} < 0,$$
   $$\det(\mathbf{J}) = (0.400)(-0.600) - (-0.900)(0.800) = -0.240 + 0.720 = 0.480\text{ h}^{-2} > 0.$$
   Both eigenvalues of $\mathbf{J}$ have negative real parts, so the uniform state is stable without diffusion.
2. **Turing instability inequality:**
   $$D_v f_u + D_u g_v = (80.0)(0.400) + (5.00)(-0.600) = 32.0 - 3.0 = 29.0\ \mu\text{m}^2/\text{h}^2,$$
   $$2\sqrt{D_u D_v \det(\mathbf{J})} = 2\sqrt{5.00 \times 80.0 \times 0.480} = 2\sqrt{192.0} = 27.713\ \mu\text{m}^2/\text{h}^2.$$
   Since $29.0 > 27.713$, diffusion destabilizes the homogeneous state!
3. **Peak unstable wavenumber and wavelength:**
   $$q_{\text{peak}}^2 = \frac{D_v f_u + D_u g_v}{2 D_u D_v} = \frac{29.0}{800.0} = 0.03625\ \mu\text{m}^{-2} \implies q_{\text{peak}} = 0.1904\ \mu\text{m}^{-1},$$
   $$\Lambda_{\text{peak}} = \frac{2\pi}{0.1904} = 33.00\ \mu\text{m}.$$

## 5. Model Assumptions and Scope Boundaries

Linear Turing analysis predicts only the initial wavelength selection near onset; nonlinear saturation, cell migration/chemotaxis, and receptor-mediated internalization (which can emulate large effective $D_v/D_u$ even when protein sizes are similar) shape final placode spacing. All parameters are synthetic pedagogical models with no experimental or clinical claims.
