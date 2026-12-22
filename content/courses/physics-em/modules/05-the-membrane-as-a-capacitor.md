# The cell membrane as a capacitor: charge, ions, fields and the membrane time constant

A lipid bilayer is a thin insulator separating two salt solutions, which is the definition of a capacitor. That single observation explains several facts that otherwise seem surprising: why so few ions need to move to change a cell's voltage, why the electric field across a membrane is enormous, and why membranes respond to current with a characteristic delay. This lesson applies capacitor physics to an idealized spherical cell.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate a cell's membrane capacitance from specific capacitance and area, and relate it to the dielectric constant and thickness with $C = \varepsilon A/d$.
2. Compute the charge and number of ions needed to change membrane potential and compare it with the ions present in the cell.
3. Calculate the electric field across the membrane and the membrane RC time constant, and interpret both.

## Capacitance of a membrane

For a parallel-plate capacitor of area $A$, plate separation $d$, and insulator relative permittivity $\varepsilon_r$, capacitance is $C = \varepsilon_0 \varepsilon_r A / d$. Because a cell membrane is orders of magnitude thinner than the cell radius ($d \ll r$), local curvature is negligible and the membrane is characterized by its capacitance per unit area—the **specific capacitance** $C_m$:

$$
\begin{aligned}
C &= \frac{\varepsilon_0 \varepsilon_r A}{d} = C_m A, \qquad C_m = \frac{\varepsilon_0 \varepsilon_r}{d}, \\
\varepsilon_r &= \frac{C_m d}{\varepsilon_0} = \frac{\left(0.01\,\mathrm{F/m}^2\right)\left(5 \times 10^{-9}\,\mathrm{m}\right)}{8.854 \times 10^{-12}\,\mathrm{F/m}} \approx 5.6.
\end{aligned}
$$

Across many cell types, $C_m$ is close to $1\,\mu\mathrm{F/cm}^2 = 0.01\,\mathrm{F/m}^2$. With a bilayer thickness $d = 5\,\mathrm{nm}$, inverting the relation gives $\varepsilon_r \approx 5.6$, a plausible effective value for a hydrocarbon core bordered by polar head groups.

**Synthetic cell:** For an idealized spherical cell of radius $r = 10\,\mu\mathrm{m} = 1.0 \times 10^{-5}\,\mathrm{m}$, surface area and total membrane capacitance are

$$
\begin{aligned}
A &= 4\pi r^2 = 4\pi\left(1.0 \times 10^{-5}\,\mathrm{m}\right)^2 = 1.257 \times 10^{-9}\,\mathrm{m}^2, \\
C &= C_m A = \left(0.01\,\mathrm{F/m}^2\right)\left(1.257 \times 10^{-9}\,\mathrm{m}^2\right) = 1.257 \times 10^{-11}\,\mathrm{F} \approx 12.6\,\mathrm{pF}.
\end{aligned}
$$

## How many ions change the voltage?

Separated charge on a capacitor obeys $Q = C\,\Delta V$. To swing the membrane potential by $\Delta V = 100\,\mathrm{mV} = 0.10\,\mathrm{V}$ (roughly the amplitude of an action potential), the transferred charge and corresponding number of monovalent ions ($e = 1.602 \times 10^{-19}\,\mathrm{C}$) are

$$
\begin{aligned}
Q &= C\,\Delta V = \left(1.257 \times 10^{-11}\,\mathrm{F}\right)(0.10\,\mathrm{V}) = 1.257 \times 10^{-12}\,\mathrm{C}, \\
N_{\mathrm{ions}} &= \frac{Q}{e} = \frac{1.257 \times 10^{-12}\,\mathrm{C}}{1.602 \times 10^{-19}\,\mathrm{C}} \approx 7.84 \times 10^6\,\text{monovalent ions}.
\end{aligned}
$$

Compare that count with the intracellular potassium inventory. At concentration $[\mathrm{K}^+] = 140\,\mathrm{mM} = 0.140\,\mathrm{mol/L}$ inside a spherical cell of volume $\mathcal{V} = \frac{4}{3}\pi r^3$,

$$
\begin{aligned}
\mathcal{V} &= \frac{4}{3}\pi\left(1.0 \times 10^{-5}\,\mathrm{m}\right)^3 = 4.189 \times 10^{-15}\,\mathrm{m}^3 = 4.189 \times 10^{-12}\,\mathrm{L}, \\
N_{\mathrm{K}^+} &= [\mathrm{K}^+]\,\mathcal{V}\,N_A = (0.140\,\mathrm{mol/L})\left(4.189 \times 10^{-12}\,\mathrm{L}\right)\left(6.022 \times 10^{23}\,\mathrm{mol}^{-1}\right) \approx 3.53 \times 10^{11}\,\text{ions}, \\
\frac{N_{\mathrm{ions}}}{N_{\mathrm{K}^+}} &= \frac{7.84 \times 10^6}{3.53 \times 10^{11}} \approx 2.2 \times 10^{-5}.
\end{aligned}
$$

The ions that cross to produce the full $100\,\mathrm{mV}$ swing represent only about $2.2 \times 10^{-5}$ of the internal potassium—roughly two thousandths of one percent. This is why a single action potential barely changes intracellular concentrations, and why ion pumps can restore gradients over much longer times. It is also why the bulk solutions on either side remain electrically neutral to an excellent approximation; the net excess charge sits in a thin Debye layer right against the membrane.

## The field across the membrane

Because the resting potential drop sits across a nanometer-scale thickness, the transmembrane electric field magnitude is enormous:

$$
E = \frac{|\Delta V|}{d} = \frac{0.070\,\mathrm{V}}{5 \times 10^{-9}\,\mathrm{m}} = 1.4 \times 10^7\,\mathrm{V/m} = 14\,\mathrm{MV/m}.
$$

This is comparable to the dielectric breakdown field of many laboratory insulators. Voltage-gated ion channels contain charged transmembrane segments that experience substantial electrostatic work in this field, which is how a shift of tens of millivolts can gate them open or closed. Applying external fields large enough to raise this voltage by several hundred millivolts can transiently permeabilize the lipid bilayer, the physical principle behind electroporation.

## The membrane time constant

Ion channels make the membrane a leaky capacitor: a total membrane resistance $R = R_m / A$ in parallel with total capacitance $C = C_m A$, where $R_m$ is the specific membrane resistance (in $\Omega\cdot\mathrm{m}^2$). Applying Kirchhoff's current law to an injected current step $I_{\mathrm{inj}}$ gives the parallel RC differential equation and its time constant $\tau$:

$$
\begin{aligned}
C\,\frac{dV}{dt} + \frac{V}{R} &= I_{\mathrm{inj}}, \\
\tau &= R C = \left(\frac{R_m}{A}\right)(C_m A) = R_m C_m.
\end{aligned}
$$

The cell surface area $A$ cancels identically, so $\tau$ is an intensive property of the membrane patch and does not depend on the spherical cell's size. With a synthetic $R_m = 10\,\mathrm{k}\Omega\cdot\mathrm{cm}^2 = 1\,\Omega\cdot\mathrm{m}^2$ and $C_m = 0.01\,\mathrm{F/m}^2$,

$$
\tau = R_m C_m = \left(1\,\Omega\cdot\mathrm{m}^2\right)\left(0.01\,\mathrm{F/m}^2\right) = 0.010\,\mathrm{s} = 10\,\mathrm{ms},
\qquad
V(t) = I_{\mathrm{inj}} R\left(1 - e^{-t/\tau}\right).
$$

Starting from zero shift, the voltage reaches $1 - e^{-1} \approx 63\%$ of its steady value $I_{\mathrm{inj}}R$ after one time constant $\tau$. Opening more ion channels lowers $R_m$ and shortens $\tau$, so the cell responds faster but integrates synaptic inputs over a shorter temporal window.

## Common mistakes

- Confusing specific capacitance $C_m$ (per area, $\mathrm{F/m}^2$) with total capacitance $C = C_m A$ ($\mathrm{F}$).
- Forgetting the $10^4$ conversion factor between $\mathrm{cm}^2$ and $\mathrm{m}^2$ ($1\,\mathrm{m}^2 = 10^4\,\mathrm{cm}^2$), or the $10^3$ factor between $\mathrm{L}$ and $\mathrm{m}^3$ ($1\,\mathrm{m}^3 = 10^3\,\mathrm{L}$).
- Concluding that an action potential appreciably depletes intracellular potassium.
- Using the cell diameter $2r$ in place of the radius $r$ when computing area $4\pi r^2$ or volume $\frac{4}{3}\pi r^3$.

## Worked example

**Problem.** A synthetic neuron's soma is a sphere of radius $r_2 = 20\,\mu\mathrm{m}$ (twice the $r_1 = 10\,\mu\mathrm{m}$ cell above). How do its capacitance, the ions needed for a $100\,\mathrm{mV}$ swing, the fraction of intracellular potassium involved, and its time constant change relative to the $10\,\mu\mathrm{m}$ cell?

**Step 1: capacitance.** Surface area scales as $r^2$, so doubling $r$ quadruples $A$ and $C$:

$$
\frac{C_2}{C_1} = \left(\frac{r_2}{r_1}\right)^2 = 2^2 = 4 \implies C_2 = 4(12.57\,\mathrm{pF}) = 50.3\,\mathrm{pF}.
$$

**Step 2: ions and fractional inventory.** Charge $Q = C\,\Delta V$ scales with $r^2$ ($4\times$ larger), whereas internal volume $\mathcal{V} = \frac{4}{3}\pi r^3$ scales with $r^3$ ($8\times$ larger), so the fractional ion shift scales inversely with radius ($r^{-1}$):

$$
\begin{aligned}
N_{\mathrm{ions},2} &= 4\left(7.84 \times 10^6\right) = 3.14 \times 10^7\,\text{ions}, \\
\frac{N_{\mathrm{ions},2}}{N_{\mathrm{K}^+,2}} &= \frac{r_2^2 / r_1^2}{r_2^3 / r_1^3}\left(\frac{N_{\mathrm{ions},1}}{N_{\mathrm{K}^+,1}}\right) = \frac{1}{2}\left(2.2 \times 10^{-5}\right) = 1.1 \times 10^{-5}.
\end{aligned}
$$

**Step 3: time constant.** Because $R = R_m/A \propto r^{-2}$ and $C = C_m A \propto r^2$ scale in opposite directions, $\tau = R_m C_m$ stays unchanged at $10\,\mathrm{ms}$. Cell size changes how much total current is needed to produce a given voltage shift, not how fast the uniform passive membrane responds.

## Limits of this lesson

All values are synthetic and round. Real cells have complex shapes, dendrites, and membrane regions with different channel densities and electrical properties; the uniform-sphere passive model ignores them.
