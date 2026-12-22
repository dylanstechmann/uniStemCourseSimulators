# Electric fields, potential, and capacitance

## Learning objectives

After this reading, you should be able to:

1. Interpret potential difference as energy per charge and calculate energy stored by an ideal capacitor.
2. Relate parallel-plate geometry and electric field to capacitance and stored energy, while checking units and assumptions.

## Electric field describes force per charge

An electric field $\mathbf{E}$ describes the electric force that would act on a small positive test charge $q$ at a point, divided by that charge:

$$
\mathbf{E} = \frac{\mathbf{F}}{q}, \qquad \mathbf{F} = q\mathbf{E}, \qquad [\mathbf{E}] = \frac{\mathrm{N}}{\mathrm{C}} = \frac{\mathrm{V}}{\mathrm{m}}.
$$

The field is a vector; its direction is the force direction for a positive test charge ($q > 0$). A negative charge ($q < 0$) feels a force in the opposite direction. The field is defined by the source charges and surrounding conditions, not by the particular test charge used to measure it.

The electric field gives a local force description. Electric potential gives a complementary energy description. For electrostatic fields ($\nabla \times \mathbf{E} = \mathbf{0}$), the line integral of the electric force depends only on the start and end points $A$ and $B$ rather than the path, so the change in electric potential energy is a state difference. Field and potential answer related but distinct questions: $\mathbf{E}$ is a vector that predicts force per charge, while $V$ is a scalar related to potential energy per charge.

## Potential, voltage, and energy per charge

Electric potential at a point is potential energy divided by charge, $V = U/q$, with a chosen reference for zero potential. The potential difference between points $A$ and $B$ is defined by the negative line integral of the electric field from $A$ to $B$, equal to the potential-energy change per unit charge:

$$
\begin{aligned}
\Delta V &= V_B - V_A = \frac{\Delta U}{q} = -\int_A^B \mathbf{E} \cdot d\boldsymbol{\ell}, \\
\Delta U &= q\,\Delta V, \qquad 1\,\mathrm{V} = 1\,\frac{\mathrm{J}}{\mathrm{C}}.
\end{aligned}
$$

Voltage is another name for potential difference; it is not a quantity of energy by itself.

For a positive charge moved toward higher potential ($\Delta V > 0$), its electric potential energy increases ($\Delta U > 0$). For a negative charge, the same potential difference produces an energy change with the opposite sign ($\Delta U < 0$). This is why the sign of $q$ matters when calculating a particle's $\Delta U$. When describing the energy stored in a capacitor, we usually use the magnitude of its plate charge $Q$ and the magnitude of the voltage $|\Delta V|$ between its plates; the stored energy is nonnegative.

In a uniform field directed along the $x$-axis, $\mathbf{E} = E_x\,\hat{\mathbf{x}}$, integrating over a displacement $\Delta x = x_B - x_A$ yields

$$
\Delta V = -\int_{x_A}^{x_B} E_x\,dx = -E_x\,\Delta x, \qquad E_x = -\frac{\Delta V}{\Delta x}.
$$

Moving in the field direction ($\Delta x > 0$ when $E_x > 0$) takes a positive test charge toward lower potential ($\Delta V < 0$). For a displacement perpendicular to the field ($\mathbf{E} \cdot d\boldsymbol{\ell} = 0$), the potential difference is zero in this ideal uniform-field model. For the present lesson, the key check is that a scalar voltage difference must be interpreted together with the direction of displacement and the sign of the charge before assigning a change in energy.

## Conductors and electrostatic equilibrium

In electrostatic equilibrium, mobile charge in an ideal conductor has settled so the field inside the conducting material is zero ($\mathbf{E}_{\text{inside}} = \mathbf{0}$) and the conductor is an equipotential surface ($V = \text{const}$). Excess charge resides on its surface, with a surface charge density $\sigma$ that depends on the conductor's shape and nearby charges. Two conducting plates separated by an insulating gap can therefore hold equal and opposite charges $+Q$ and $-Q$ and establish a potential difference. The field between broad, closely spaced parallel plates is approximately uniform away from their edges; near the edges, fringing makes the field nonuniform.

These statements describe equilibrium electrostatics. They do not apply unchanged while charge is actively moving through a circuit or while fields vary rapidly in time. Circuit transients and switching are treated in later lessons.

## Capacitance connects charge to voltage

A capacitor is a pair of conductors arranged so charge can be separated between them. For an ideal linear capacitor, capacitance $C$ is the magnitude of stored charge on either plate divided by the magnitude of the potential difference:

$$
C = \frac{Q}{|\Delta V|}, \qquad 1\,\mathrm{F} = 1\,\frac{\mathrm{C}}{\mathrm{V}}.
$$

Capacitance describes how much charge corresponds to a given voltage in that capacitor; it is not itself the charge or stored energy.

For two large parallel plates of area $A$ separated by a small distance $d$ ($\sqrt{A} \gg d$), with edge effects negligible and a uniform linear dielectric of permittivity $\varepsilon$ between the plates, the uniform gap field is $E = \sigma/\varepsilon = Q/(\varepsilon A)$. Integrating across the gap gives $|\Delta V| = Ed = Qd/(\varepsilon A)$, so the parallel-plate capacitance is

$$
\begin{aligned}
|\Delta V| &= E\,d = \frac{Q}{\varepsilon A}\,d, \\
C &= \frac{Q}{|\Delta V|} \approx \frac{\varepsilon A}{d}.
\end{aligned}
$$

For vacuum, $\varepsilon = \varepsilon_0$. Increasing plate area $A$ gives more capacitance in this model; increasing the separation $d$ gives less. The relation depends on the geometry and material, not on how much charge has already been placed on an ideal linear capacitor. The simple formula should not be applied to arbitrary shapes or when fringing and material boundaries are important.

## Energy stored in a capacitor

Separating charge requires work, and that work is stored in the electric field between the plates. During quasistatic charging, the instantaneous potential difference rises linearly with the accumulated plate charge as $|\Delta V(q')| = q'/C$, so transferring an incremental charge $dq'$ requires work $dW = |\Delta V(q')|\,dq' = (q'/C)\,dq'$. Integrating from $q' = 0$ to the final plate charge $Q$ yields the three equivalent forms of the stored electrostatic energy:

$$
\begin{aligned}
U &= \int_0^Q \frac{q'}{C}\,dq' = \frac{Q^2}{2C} \\
  &= \frac{1}{2}\,Q\,|\Delta V| = \frac{1}{2}\,C\,(\Delta V)^2.
\end{aligned}
$$

In the ideal parallel-plate geometry ($C = \varepsilon A/d$ and $|\Delta V| = Ed$), substituting into $U = \frac{1}{2}C(\Delta V)^2$ shows that the stored energy equals the uniform electric-field energy density $u_E = \frac{1}{2}\varepsilon E^2$ integrated over the gap volume $Ad$:

$$
U = \frac{1}{2}\left(\frac{\varepsilon A}{d}\right)(E d)^2 = \left(\frac{1}{2}\,\varepsilon E^2\right)(A d) = u_E\,A d.
$$

Choose the algebraic form of $U$ that matches the known quantities. When capacitance is in farads and voltage in volts, energy is in joules because

$$
1\,\mathrm{F}\cdot\mathrm{V}^2 = \left(1\,\frac{\mathrm{C}}{\mathrm{V}}\right)\mathrm{V}^2 = 1\,\mathrm{C}\cdot\mathrm{V} = 1\,\mathrm{J},
\qquad
1\,\mu\mathrm{F}\cdot\mathrm{V}^2 = 1\,\mu\mathrm{J}.
$$

Evaluating two synthetic worked examples directly from $U = \frac{1}{2}C(\Delta V)^2$:

$$
\begin{aligned}
C = 10\,\mu\mathrm{F},\; \Delta V = 3\,\mathrm{V} &\implies U = \frac{1}{2}(10\,\mu\mathrm{F})(3\,\mathrm{V})^2 = 45\,\mu\mathrm{J}, \\
C = 2.0 \times 10^{-6}\,\mathrm{F},\; \Delta V = 10\,\mathrm{V} &\implies U = \frac{1}{2}\left(2.0 \times 10^{-6}\,\mathrm{F}\right)(10\,\mathrm{V})^2 = 1.0 \times 10^{-4}\,\mathrm{J} = 100\,\mu\mathrm{J}.
\end{aligned}
$$

The squared voltage matters: at fixed capacitance, doubling $|\Delta V|$ multiplies the stored energy by four. Converting between joules and microjoules at the end provides a useful cross-check.

The stored energy belongs to the electric configuration of the capacitor. It is not the same as instantaneous power ($P = dU/dt$), which is energy transfer per unit time, or charge ($Q$), which is measured in coulombs. A real circuit may dissipate some energy in resistance or deliver it to another component; the capacitor formula alone does not describe that entire circuit history.

## A membrane analogy with limits

Biological membranes separate conductive ionic solutions with a thin, poorly conducting layer, so a membrane region can be modeled approximately as a capacitor. The separated charge and voltage are related through an effective capacitance, and stored electrical energy follows the same ideal relation when the model's assumptions hold. This analogy can organize reasoning about charge separation and field direction. Real membranes also contain channels, transporters, distributed geometry, changing conductance, and nonuniform composition; a single ideal capacitor does not describe all biological behavior or predict a particular cell's voltage by itself.

## Common checks

- Keep potential difference ($\mathrm{J/C}$), potential energy ($\mathrm{J}$), charge ($\mathrm{C}$), and capacitance ($\mathrm{F}$) distinct.
- Use the sign of charge in $\Delta U = q\,\Delta V$; for stored capacitor energy, use a nonnegative energy and the plate-voltage magnitude $|\Delta V|$.
- Use $C \approx \varepsilon A/d$ only for the declared parallel-plate approximation, and state when edge effects (fringing) or material details may matter.
- Use $U = \frac{1}{2}C(\Delta V)^2$ with consistent units: a microfarad multiplied by volts squared yields microjoules.
- Do not assume voltage is energy or that twice the voltage gives twice the stored energy.
- Treat the membrane example as a lumped model, not a complete physiological explanation.

## Further study

These link-only OpenStax University Physics Volume 2 sections give additional background: [7.2 Electric Potential and Potential Difference](https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference), [8.1 Capacitors and Capacitance](https://openstax.org/books/university-physics-volume-2/pages/8-1-capacitors-and-capacitance), and [8.3 Energy Stored in a Capacitor](https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor). This lesson uses original wording and calculations; no source prose, figures, examples, problem wording, or datasets are reproduced.
