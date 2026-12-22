# Stress, strain, and constitutive behavior

Mechanical measurements begin with a load and a change in shape, but force and displacement alone do not describe a material response. Stress and strain normalize those observations by geometry. A constitutive law then relates stress to strain, and in a time-dependent material it relates stress to the history of deformation. The model is useful only for the direction, deformation range, time scale, and preparation conditions it represents.

## From force and displacement to stress and strain

For a simple tensile specimen with initial cross-sectional area $A_0$, initial length $L_0$, applied axial force $F$, and length change $\Delta L$, **engineering stress** (also called nominal stress) and **engineering strain** are

$$
\sigma_{\mathrm{eng}} = \frac{F}{A_0}, \qquad \varepsilon_{\mathrm{eng}} = \frac{\Delta L}{L_0}.
$$

Stress has units of pressure, such as pascals ($\mathrm{Pa} = \mathrm{N/m^2}$); strain is a dimensionless ratio. Displacement $\Delta L$ is an absolute length, whereas strain describes the fractional change relative to a stated reference length $L_0$. For small uniaxial elastic deformation, Hooke's law connects the two through Young's modulus $E$, which separates intrinsic material response from specimen axial **stiffness** $k$:

$$
\sigma_{\mathrm{eng}} = E\,\varepsilon_{\mathrm{eng}} \implies F = \left(\frac{E A_0}{L_0}\right)\Delta L = k\,\Delta L, \qquad k = \frac{F}{\Delta L} = \frac{E A_0}{L_0}.
$$

In a general three-dimensional loading state, internal forces and deformations are second-order tensors rather than scalars. The **Cauchy stress tensor** $\sigma_{ij}$ has normal components ($\sigma_{11}, \sigma_{22}, \sigma_{33}$) perpendicular to coordinate faces and shear components ($\sigma_{ij}$ for $i \neq j$) parallel to those faces, with angular momentum balance enforcing symmetry ($\sigma_{ij} = \sigma_{ji}$). For a small displacement field $\mathbf{u}(\mathbf{x})$, the infinitesimal strain tensor $\varepsilon_{ij}$ and isotropic linear Hooke's law are

$$
\begin{aligned}
\varepsilon_{ij} &= \frac{1}{2}\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right), \\
\sigma_{ij} &= \lambda\,\varepsilon_{kk}\,\delta_{ij} + 2G\,\varepsilon_{ij},
\end{aligned}
$$

where $\varepsilon_{kk} = \varepsilon_{11} + \varepsilon_{22} + \varepsilon_{33}$ is the volumetric strain, $\delta_{ij}$ is the Kronecker delta, and the shear modulus $G$ and first Lamé parameter $\lambda$ relate to Young's modulus $E$ and Poisson's ratio $\nu$ by

$$
G = \frac{E}{2(1 + \nu)}, \qquad \lambda = \frac{E\nu}{(1 + \nu)(1 - 2\nu)}.
$$

The one-dimensional axial expressions above apply only to a simple uniaxial test in which transverse stresses vanish; shear stress is force parallel to a surface divided by area, not the same component as axial normal stress.

**Worked example.** A synthetic specimen with $A_0 = 1000\;\mu\mathrm{m}^2$ and $L_0 = 20\;\mu\mathrm{m}$ is loaded by $F = 10\;\mu\mathrm{N}$ and extends by $\Delta L = 0.4\;\mu\mathrm{m}$. Converting to SI units ($A_0 = 1000 \times 10^{-12}\;\mathrm{m}^2 = 1.0 \times 10^{-9}\;\mathrm{m}^2$, $F = 10 \times 10^{-6}\;\mathrm{N}$, $\Delta L = 0.4 \times 10^{-6}\;\mathrm{m}$):

$$
\begin{aligned}
\sigma_{\mathrm{eng}} &= \frac{10 \times 10^{-6}\;\mathrm{N}}{1.0 \times 10^{-9}\;\mathrm{m}^2} = 10\;\mathrm{kPa}, \qquad \varepsilon_{\mathrm{eng}} = \frac{0.4\;\mu\mathrm{m}}{20\;\mu\mathrm{m}} = 0.020 \; (2\%), \\
E &= \frac{\sigma_{\mathrm{eng}}}{\varepsilon_{\mathrm{eng}}} = \frac{10\;\mathrm{kPa}}{0.020} = 0.50\;\mathrm{MPa}, \qquad k = \frac{F}{\Delta L} = \frac{10 \times 10^{-6}\;\mathrm{N}}{0.4 \times 10^{-6}\;\mathrm{m}} = 25\;\mathrm{N/m}.
\end{aligned}
$$

Modulus $E$ normalizes a material response; stiffness $k$ also depends on specimen geometry ($A_0 / L_0$).

Even in a uniaxial test, the linear slope $E$ is not automatically a universal constant: a nonlinear tissue may show different tangent moduli $d\sigma/d\varepsilon$ across strain ranges, and an anisotropic sample responds differently along different axes. At larger deformations, engineering measures no longer track the deformed configuration. With stretch ratio $\lambda = L / L_0 = 1 + \varepsilon_{\mathrm{eng}}$, the **logarithmic (true) strain** and (for an incompressible bar, $A L = A_0 L_0$) the **true (Cauchy) stress** are

$$
\varepsilon_{\mathrm{true}} = \int_{L_0}^{L} \frac{d\ell}{\ell} = \ln\lambda = \ln(1 + \varepsilon_{\mathrm{eng}}), \qquad \sigma_{\mathrm{true}} = \frac{F}{A} = \sigma_{\mathrm{eng}}\,\lambda.
$$

The choice of measure and reference configuration should match the deformation range and model assumptions.

## The loading protocol determines the observation

In a **stress-relaxation** test, the specimen is brought to a specified strain $\varepsilon_0$ and that deformation is held while stress $\sigma(t)$ is recorded over time, defining the relaxation modulus $E(t) = \sigma(t)/\varepsilon_0$ (or $G(t)$ in shear). In a **creep** test, a specified stress $\sigma_0$ is held while strain $\varepsilon(t)$ is recorded, defining the creep compliance $J(t) = \varepsilon(t)/\sigma_0$. The held variable distinguishes the tests: declining force during a fixed-deformation hold is relaxation, whereas growing deformation under fixed force is creep. A rate-dependent material can yield different apparent moduli at different loading rates even when the specimen is unchanged.

Three canonical linear viscoelastic models combine an elastic spring ($\sigma = E\varepsilon$) and a viscous dashpot ($\sigma = \eta\dot{\varepsilon}$):

1. **Maxwell element** (spring $E$ and dashpot $\eta$ in series): stresses are equal and strain rates add, $\dot{\varepsilon} = \dot{\sigma}/E + \sigma/\eta$. Under a step strain $\varepsilon(t) = \varepsilon_0 H(t)$ with relaxation time $\tau = \eta / E$, or a step stress $\sigma(t) = \sigma_0 H(t)$:

$$
\sigma(t) = \sigma_0 e^{-t/\tau}, \qquad E_M(t) = E\,e^{-t/\tau}, \qquad J_M(t) = \frac{1}{E} + \frac{t}{\eta}, \qquad \tau = \frac{\eta}{E}.
$$

In this idealization, stress relaxes completely to zero at long times, while creep strain grows linearly without bound (viscoelastic fluid).

2. **Kelvin–Voigt element** (spring $E$ and dashpot $\eta$ in parallel): strains are equal and stresses add, $\sigma = E\varepsilon + \eta\dot{\varepsilon}$. Under a step stress $\sigma_0$, strain creeps smoothly toward equilibrium with retardation time $\tau_{\mathrm{KV}} = \eta / E$:

$$
J_{\mathrm{KV}}(t) = \frac{\varepsilon(t)}{\sigma_0} = \frac{1}{E}\left(1 - e^{-t/\tau_{\mathrm{KV}}}\right).
$$

3. **Standard linear solid** (SLS: an equilibrium spring $E_1$ in parallel with a Maxwell arm $E_2, \eta$): stress is the sum of the two parallel branches, $\sigma = E_1\varepsilon + \sigma_M$, giving the constitutive ODE and step-strain relaxation modulus

$$
\begin{aligned}
\sigma + \tau\,\dot{\sigma} &= E_1\varepsilon + \tau(E_1 + E_2)\,\dot{\varepsilon}, \qquad \tau = \frac{\eta}{E_2}, \\
E_{\mathrm{SLS}}(t) &= \frac{\sigma(t)}{\varepsilon_0} = E_1 + E_2\,e^{-t/\tau}, \qquad E_{\mathrm{SLS}}(0^+) = E_1 + E_2, \qquad E_{\mathrm{SLS}}(\infty) = E_1.
\end{aligned}
$$

The standard linear solid relaxes partially from an instantaneous modulus $E_1 + E_2$ toward a nonzero long-time modulus $E_1$. These spring-and-dashpot idealizations are simplified phenomenological descriptions, not complete representations of active cells or tissues.

**Model comparison.** For a synthetic Maxwell element with $E = 1\;\mathrm{kPa}$ and $\eta = 2\;\mathrm{kPa}\cdot\mathrm{s}$, the relaxation time is $\tau = \eta / E = 2\;\mathrm{s}$. Five seconds after an ideal step strain, the remaining stress fraction is

$$
\frac{\sigma(5\;\mathrm{s})}{\sigma_0} = e^{-5/2} \approx 0.0821,
$$

approaching zero at long time. By contrast, a synthetic standard linear solid with $E_1 = 400\;\mathrm{Pa}$, $E_2 = 800\;\mathrm{Pa}$, and $\tau = 2\;\mathrm{s}$ relaxes after $5\;\mathrm{s}$ to

$$
E_{\mathrm{SLS}}(5\;\mathrm{s}) = 400 + 800\,e^{-5/2} \approx 465.7\;\mathrm{Pa},
$$

approaching its nonzero equilibrium contribution $E_1 = 400\;\mathrm{Pa}$ as $t \gg \tau$. The distinction matters when interpreting a long hold: a material that retains stress at long time needs a model with a nonzero equilibrium response over that observation window. A purely elastic model predicts constant stress at fixed strain ($\dot{\sigma} = 0$) and cannot describe the observed relaxation.

## Choose a model for the regime and the question

The **Deborah number** compares the material's characteristic relaxation time $\tau$ to the experimental **observation-time window** $t_{\mathrm{obs}}$:

$$
\mathrm{De} = \frac{\tau}{t_{\mathrm{obs}}}.
$$

When $\mathrm{De} \gg 1$ ($t_{\mathrm{obs}} \ll \tau$), a viscoelastic material has little time to relax and behaves nearly elastically at its instantaneous modulus. When $\mathrm{De} \sim 1$ ($t_{\mathrm{obs}} \approx \tau$), relaxation or creep dominates the measurement. When $\mathrm{De} \ll 1$ ($t_{\mathrm{obs}} \gg \tau$), the material approaches its long-time equilibrium solid modulus or steady viscous flow. Model selection should therefore follow the loading protocol and observation-time window rather than the name of a material alone. Force relaxation during a fixed indentation requires time dependence during that hold, but it does not by itself identify the microscopic mechanism.

Biological specimens add further qualifications. They can be anisotropic, nonlinear, hydrated, porous, preconditioned, and actively remodeled. Geometry and boundary conditions determine the calculated stress and strain, while temperature, hydration, loading direction, loading rate, and prior cycles can change the measured response. Indentation also creates a nonuniform three-dimensional stress field and requires an appropriate contact model; it cannot be treated as a uniform axial test merely by dividing force by an arbitrary area. Report the specimen geometry, loading mode, reference configuration, rate, hold duration, and preparation when comparing results.

## Common mistakes

- Calling displacement “strain” without dividing by a stated reference length.
- Treating force per specimen as stress without accounting for the loaded area and direction.
- Calling specimen stiffness and material modulus interchangeable; specimen stiffness changes with geometry ($k = E A_0 / L_0$).
- Confusing creep with stress relaxation by overlooking which variable is held fixed.
- Selecting an elastic or viscoelastic model without specifying the strain range and observation-time window.
