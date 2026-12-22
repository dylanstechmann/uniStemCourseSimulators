# Cardiovascular and respiratory transport

This lesson connects three transport steps: bulk flow moves blood or air through a network, diffusion moves a dissolved gas across an exchange surface, and regional matching determines whether fresh air and blood reach the same parts of that surface. Keep the driving gradients and the assumptions of each model visible; a useful analogy does not make the systems identical.

## Pressure, flow, and resistance

For steady bulk flow $Q$ through a vascular or airway segment, define the driving pressure drop in the direction of flow and the hydraulic resistance $R$ by the hydraulic analogue of Ohm's law:

$$
\Delta P = P_{\mathrm{upstream}} - P_{\mathrm{downstream}}, \qquad R = \frac{\Delta P}{Q}, \qquad Q = \frac{\Delta P}{R}.
$$

A larger pressure drop $\Delta P$ raises flow $Q$ when resistance $R$ is fixed; a larger resistance lowers $Q$ when $\Delta P$ is fixed. Pressure difference drives flow against resistance just as voltage difference drives electrical current against electrical resistance.

For a straight, rigid, cylindrical tube of length $L$ and internal radius $r$ carrying steady, fully developed, laminar flow of an incompressible Newtonian fluid with dynamic viscosity $\mu$, **Poiseuille's relation** gives

$$
R = \frac{8\mu L}{\pi r^4}, \qquad Q = \frac{\Delta P\,\pi r^4}{8\mu L}.
$$

Doubling length $L$ or viscosity $\mu$ doubles ideal resistance, whereas doubling radius $r$ divides resistance by $2^4 = 16$. At fixed $\Delta P$, flow therefore rises sixteenfold. This strong fourth-power dependence is a rigid-tube model result, not an isolated direct prediction for a living vessel: vessels branch, deform, carry pulsatile non-Newtonian blood, and change smooth-muscle tone, and in a real network pressure and resistance can change together.

**Worked example.** Suppose an idealized tube carries $Q_1 = 0.50\;\mathrm{mL/s}$ at a fixed pressure drop $\Delta P$. If its radius doubles ($r_2 = 2 r_1$) while $L$, $\mu$, and $\Delta P$ stay fixed:

$$
\begin{aligned}
\frac{R_2}{R_1} &= \left(\frac{r_1}{r_2}\right)^4 = \left(\frac{1}{2}\right)^4 = \frac{1}{16}, \\
Q_2 &= \frac{\Delta P}{R_2} = 16\,Q_1 = 16 \times 0.50\;\mathrm{mL/s} = 8.0\;\mathrm{mL/s}.
\end{aligned}
$$

The arithmetic tests the model's scaling; it does not claim that a biological vessel can undergo this isolated change.

## Combining pathways

Resistances in series share the same flow $Q$ while their pressure drops add ($\Delta P_{\mathrm{tot}} = \Delta P_1 + \Delta P_2$). Parallel branches share the same pressure drop $\Delta P$ while their flows add ($Q_{\mathrm{tot}} = \sum_k Q_k$), so hydraulic conductances ($1/R_k$) add:

$$
\begin{aligned}
\text{Series:}&\quad R_{\mathrm{eq}} = R_1 + R_2 + \cdots, \\
\text{Parallel:}&\quad \frac{1}{R_{\mathrm{eq}}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots.
\end{aligned}
$$

For two equal parallel branches each with resistance $R_1 = R_2 = 8$ pressure-units per flow-unit across a shared drop $\Delta P = 12$ units:

$$
\frac{1}{R_{\mathrm{eq}}} = \frac{1}{8} + \frac{1}{8} = \frac{1}{4} \implies R_{\mathrm{eq}} = 4, \qquad Q_1 = Q_2 = \frac{12}{8} = 1.5, \qquad Q_{\mathrm{tot}} = \frac{12}{4} = 3.0.
$$

Opening or closing a parallel branch redistributes flow even if the total driving pressure is unchanged.

Compliance describes elastic volume storage rather than steady resistive flow, and together with resistance defines a passive relaxation timescale $\tau$:

$$
C = \frac{\Delta V}{\Delta P}, \qquad \tau = R C.
$$

A compliant chamber changes volume substantially for a given pressure change. Resistance and compliance together shape transient pressure–flow responses, though these lumped definitions alone do not specify a full pulsatile or branching hemodynamic model.

## Diffusion across an exchange surface

Bulk flow delivers gas near an exchange surface; passive diffusion carries molecules across the tissue barrier down a partial-pressure gradient. A compact form of **Fick's diffusion relation** for molar transfer rate $\dot{n}$ is

$$
\dot{n} \propto \frac{D A}{T}\,\Delta P,
$$

where $D$ summarizes effective diffusivity (incorporating molecular diffusivity and gas solubility), $A$ is exchange area, $T$ is barrier thickness, and $\Delta P$ is the partial-pressure difference across the barrier. Under otherwise fixed conditions, doubling $A$ doubles modeled transfer, while doubling $T$ halves it. This relation describes transmembrane diffusion; it does not replace bulk ventilation into the lung or perfusion through capillaries.

**Synthetic calculation.** Let $D = 0.4$ in an arbitrary consistent unit system, $A = 50$, $T = 20$, and $\Delta P = 4$. Evaluating the baseline transfer index and single-factor perturbations gives

$$
\begin{aligned}
\dot{n}_{\mathrm{base}} &= \frac{0.4 \times 50 \times 4}{20} = 4, \\
\dot{n}_{2A} &= \frac{0.4 \times 100 \times 4}{20} = 8, \qquad \dot{n}_{2T} = \frac{0.4 \times 50 \times 4}{40} = 2.
\end{aligned}
$$

These invented values illustrate proportional reasoning and are not measurements or physiological reference values.

## Ventilation, perfusion, and matching

Ventilation ($\dot{V}$) is air delivered per unit time; perfusion ($\dot{Q}$) is blood delivered per unit time. Their dimensionless ratio $\dot{V}/\dot{Q}$ (evaluated with consistent volume-rate units in the same region) summarizes local matching:

$$
\frac{\dot{V}}{\dot{Q}} = \frac{0.8\;\mathrm{L/min}}{1.0\;\mathrm{L/min}} = 0.8 \quad (\text{synthetic region}), \qquad \begin{cases} \dot{V}/\dot{Q} \to \infty: & \text{dead-space-like (wasted ventilation)}, \\ \dot{V}/\dot{Q} \to 0: & \text{shunt-like (unventilated perfusion)}. \end{cases}
$$

Whole-organ totals do not reveal how air and blood are distributed among regions, so adequate total $\dot{V}$ and $\dot{Q}$ can coexist with poor regional matching. Changing either side of the ratio alters the composition of blood leaving the lung even when the other whole-organ total is unchanged.

## What limits gas uptake?

Follow capillary partial pressure $P_{\mathrm{cap}}(t)$ along the exchange surface over capillary transit time $t_{\mathrm{transit}}$ as it relaxes toward alveolar partial pressure $P_A$ on a diffusive timescale $\tau_{\mathrm{diff}}$:

$$
\begin{aligned}
\tau_{\mathrm{diff}} \ll t_{\mathrm{transit}} &\implies P_{\mathrm{cap}}(t_{\mathrm{transit}}) \approx P_A \quad (\text{perfusion-limited}), \\
\tau_{\mathrm{diff}} \gtrsim t_{\mathrm{transit}} &\implies P_{\mathrm{cap}}(t_{\mathrm{transit}}) < P_A \quad (\text{diffusion-limited}).
\end{aligned}
$$

If capillary partial pressure approaches alveolar partial pressure early in transit, diffusion across the barrier has largely equilibrated that blood. Additional uptake then depends mainly on bringing more unsaturated blood to the surface, so transfer is **perfusion-limited** in that setting. If the two partial pressures have not approached equilibrium by the end of transit, diffusion across the barrier or the available gradient remains limiting. The classification is about equilibration over the available transit time, not simply about naming a gas.

Ventilation limitation is a third possibility: fresh gas delivery to the exchange region is inadequate. A low regional ventilation-to-perfusion ratio can reduce the gas available to blood even if the barrier itself is intact. Thus, distinguish (1) airflow delivery, (2) diffusion across the barrier, and (3) blood-flow delivery. Oxygen partial pressure also does not equal total oxygen content when hemoglobin binding is present; content and delivery are developed separately in the Fick-principle lesson.

## Common mistakes

- Treating $Q = \Delta P / R$ as a claim that flow always rises when pressure rises, without checking whether resistance also changed.
- Applying the fourth-power radius result to a living network without stating the rigid-tube assumptions.
- Adding parallel resistances directly instead of adding their reciprocals.
- Calling every gas-transfer limit “diffusion,” even when ventilation or perfusion is the bottleneck.
- Inferring regional ventilation-perfusion matching from whole-lung totals alone.
- Equating gas partial pressure with total gas content.

## Check your model

Before calculating, identify the pathway or region, the driving gradient, the quantity held fixed, and whether the question concerns flow, diffusion, or matching. Then check units and boundary assumptions. In the ideal tube question, doubling radius at fixed pressure drop multiplies flow by $2^4 = 16$. In the capillary-equilibration question, early equilibration means more perfusion can carry more gas; failure to equilibrate points toward a diffusion or gradient limitation. These are formative model checks, not clinical rules.
