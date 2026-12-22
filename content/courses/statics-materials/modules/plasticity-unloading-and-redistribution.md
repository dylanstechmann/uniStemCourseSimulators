# Material response beyond an elastic limit: unloading and load redistribution

**Status:** original ungraded instruction developed with substantial AI assistance. Every material law, geometry and load is an invented teaching model. This reading extends the course's yield/failure distinctions into a specific elastic–perfectly plastic constitutive calculation. It is not a characterization, design criterion or prediction for a real material.

## A yield number does not define the whole stress–strain curve

An elastic model gives σ=Eε and returns to zero strain after unloading. A stated yield strength marks a convention or model transition; it does not specify subsequent hardening, fracture strain, cyclic response or unloading without more information. Choose the material law before calculating permanent set.

For a one-dimensional elastic–perfectly plastic tension model, stress grows linearly up to the yield strain $\varepsilon_y = \sigma_y / E$ and plateaus at $\sigma_y$ during continued monotonic straining, with additive strain decomposition $\varepsilon = \varepsilon_e + \varepsilon_p$ and elastic unloading slope $E$:

$$\sigma(\varepsilon) = \begin{cases} E\varepsilon & \text{for } 0 \le \varepsilon \le \varepsilon_y = \sigma_y / E, \\ \sigma_y & \text{for } \varepsilon > \varepsilon_y \text{ (monotonic loading)}, \end{cases} \qquad \varepsilon = \varepsilon_e + \varepsilon_p, \qquad \varepsilon_e = \frac{\sigma}{E}.$$

This is a deliberately simple constitutive model. Real materials can harden, soften, depend on rate/temperature, develop damage or exhibit different reverse-yield behavior. A perfectly plastic plateau does not mean unlimited deformation is admissible; the exercise simply omits fracture and instability rather than validating them away.

## A single-bar energy and residual-strain ledger

Take $E = 100\text{ GPa}$, $\sigma_y = 200\text{ MPa}$, initial length $L = 0.10\text{ m}$, and area $A = 0.0001\text{ m}^2$. Under imposed maximum strain $\varepsilon_{\max} = 0.004$, yield occurs at $\varepsilon_y = 0.002$. The maximum model stress is $200\text{ MPa}$ and force is $20{,}000\text{ N}$. Plastic strain at that point is $\varepsilon_p = 0.004 - 0.002 = 0.002$.

If the bar is then freely unloaded to zero force without reverse yielding, the elastic strain $0.002$ is recovered and the remaining permanent extension is $L\varepsilon_p = 0.0002\text{ m} = 0.2\text{ mm}$. Integrating $\int_0^{\varepsilon_{\max}} \sigma\,d\varepsilon$ partitions total mechanical work density $w_{\text{in}}$ into recoverable elastic energy density $w_e$ and dissipated plastic work density $w_p$:

$$w_{\text{in}} = \underbrace{\frac{\sigma_y^2}{2 E}}_{w_e} + \underbrace{\sigma_y\left(\varepsilon_{\max} - \varepsilon_y\right)}_{w_p}, \qquad W = A L\,w.$$

Evaluating gives $w_{\text{in}} = 600{,}000\text{ J/m}^3$, $w_e = 200{,}000\text{ J/m}^3$, and $w_p = 400{,}000\text{ J/m}^3$. It should not be relabeled as fully recoverable strain energy. For the original volume $AL = 10^{-5}\text{ m}^3$, these energies are $6\text{ J}$ input, $2\text{ J}$ recoverable, and $4\text{ J}$ plastic work.

Do not equate plastic work with a measured temperature rise without specifying heat conversion, heat capacity and exchange conditions. A mechanical energy partition is not a calorimetry experiment.

## Two parallel bars add compatibility to constitutive behavior

Now use two bars of equal length and equal area A=0.0001 m² between rigid parallel end plates. They share axial strain; assume both can carry tension or compression without buckling in this model. Bar 1 has E_1=100 GPa and σ_y1=100 MPa. Bar 2 has E_2=200 GPa and σ_y2=300 MPa. Both begin unstressed with zero plastic strain.

During common imposed tensile strain, bar 1 yields first at 0.001; bar 2 would yield at 0.0015. At ε_max=0.0012, bar 1 is plastic at 100 MPa, while bar 2 remains elastic at 240 MPa. Their forces are 10000 and 24000 N, so total applied force is 34000 N.

Equilibrium alone cannot divide this total force. Compatibility and the two different material laws determine the sharing. After bar 1 yields, an incremental imposed extension increases its plastic strain while the incremental elastic load is carried by bar 2 under the perfect-plasticity assumption. The tangent stiffness of the assembly changes from A(E_1+E_2)/L to AE_2/L over that regime.

## Remove the external force and solve for the residual state

At the maximum, bar 1 has plastic strain $\varepsilon_{p1} = 0.0012 - 100\text{ MPa}/(100\text{ GPa}) = 0.0002$; bar 2 remains elastic ($\varepsilon_{p2} = 0$). During elastic unloading to zero external resultant ($\sigma_1 + \sigma_2 = 0$ for equal areas), compatibility requires a single common residual strain $\varepsilon_f$, giving self-equilibrated residual stresses:

$$E_1(\varepsilon_f - \varepsilon_{p1}) + E_2\varepsilon_f = 0 \implies \varepsilon_f = \frac{E_1}{E_1 + E_2}\,\varepsilon_{p1}, \qquad \sigma_{1,\text{res}} = -\sigma_{2,\text{res}} = -\frac{E_1 E_2}{E_1 + E_2}\,\varepsilon_{p1}.$$

Evaluating gives $\varepsilon_f = 0.00006667$ and residual stresses $-13.333333\text{ MPa}$ in bar 1 and $+13.333333\text{ MPa}$ in bar 2, which cancel externally while remaining internally self-equilibrated. At $L = 0.10\text{ m}$, residual extension is approximately $6.6666667\;\mu\text{m}$.

Check the assumed elastic-unloading regime: $|\sigma_{1,\text{res}}| < \sigma_{y1} = 100\text{ MPa}$ and $|\sigma_{2,\text{res}}| < \sigma_{y2} = 300\text{ MPa}$. If an assumed elastic-unloading solution crossed a yield boundary, the material history would need another branch. Do not accept a convenient elastic formula outside its own constitutive regime.

The assembly's final strain differs from either a freely unloaded isolated plastic bar or an assembly forced back to zero displacement. “Unloaded” must specify whether external force or end displacement is prescribed. Residual stress is compatible with zero external resultant, and residual strain depends on the compatibility constraints.

## Verification and limits

For an all-elastic loading path below the first yield strain, unloading should return both stresses and common strain to zero. Use that limiting case as a test. For identical bars with identical plastic histories, residual stress vanishes at zero external force, although permanent extension can remain. These checks isolate constitutive, equilibrium and compatibility errors.

An actual parallel tie system may not sustain compression; contact/slack or buckling would change the residual problem. The bars here are explicitly bilateral axial members. Similarly, a test-machine crosshead displacement can include fixture compliance; it need not equal specimen strain times gauge length. Those are additional models, not corrections supplied by the toy law.

## Rehearsal and reporting

For a separate free bar, use E=80 GPa, σ_y=160 MPa, ε_max=0.005 and L=0.20 m. Calculate yield strain, permanent strain/extension and input/recoverable/plastic-work densities. Then compare a loading path that reaches only ε=0.001: explain why it leaves no permanent set under the declared law.

For the parallel bars above, recompute stresses and total force at ε_max=0.0011, followed by zero external force. Track plastic strain in each member, solve the common residual strain and verify force cancellation and absence of reverse yield. Show the loading/unloading paths with a text description of the same quantities.

The [MIT OCW 2.001 Fall 2006 syllabus/readings](https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/pages/syllabus/) frame force–deformation, compatibility and material/failure behavior. The local perfect-plasticity example is a selected extension, not a claim of full plasticity-course depth. No source exercise, text, figure or dataset was copied. Original material is CC BY 4.0 with disclosed AI assistance; qualified review and measured workload remain open.
