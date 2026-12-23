# Shear, eddies and cells: the Kolmogorov scale and when stirring becomes damage

Stirring a culture is a trade: enough to mix, suspend and supply oxygen, but not so much that it damages the cells. Animal cells have no cell wall, and the question "how much shear can they take?" has no single answer, because the stress that matters depends on the size of the cell or aggregate compared with the smallest eddies in the flow. This lesson introduces the eddy picture of turbulence, computes the smallest eddy size (the Kolmogorov scale) and the stress at that scale from the power per volume, compares it with the size of a cell and of a microcarrier, and explains why a stirrer's tip speed is a poor proxy for hydrodynamic stress on small particles. All values are synthetic and the thresholds are empirical in real systems.

## Learning objectives

By the end of this lesson, you should be able to:

1. Convert power per volume into an energy dissipation rate, a Kolmogorov scale and a stress at that scale.
2. Compare the eddy scale with the size of a cell or microcarrier and compute a stirring level that keeps eddies above a chosen size.
3. Evaluate why average power per volume, tip speed and local dissipation give different pictures of shear.

## Dissipation and the smallest eddies

The mechanical power input of a stirrer is injected into large eddies of impeller scale, cascades down to smaller eddies, and is finally dissipated as heat by viscosity in the smallest turbulent structures. The vessel-average specific energy dissipation rate $\bar{\varepsilon}$ ($\mathrm{W/kg} = \mathrm{m^2\,s^{-3}}$) and the Kolmogorov microscales—length $\eta_K$, time $\tau_K$, velocity $u_K$, and characteristic viscous shear stress $\tau$—follow uniquely from dimensional analysis on $\varepsilon$ and the kinematic viscosity $\nu = \mu/\rho$:

$$
\begin{aligned}
\bar{\varepsilon} &= \frac{P/V}{\rho}, &
\nu &= \frac{\mu}{\rho}, \\[6pt]
\eta_K &= \left(\frac{\nu^3}{\varepsilon}\right)^{1/4}, &
\tau_K &= \left(\frac{\nu}{\varepsilon}\right)^{1/2}, &
u_K &= (\nu \varepsilon)^{1/4}, \\[6pt]
\tau &= \mu\,\frac{u_K}{\eta_K}
      = \mu \left(\frac{\varepsilon}{\nu}\right)^{1/2}
      = (\rho\,\mu\,\varepsilon)^{1/2}.
\end{aligned}
$$

For the lab vessel of the lesson on scale-up ($P/V = 21.6\ \mathrm{W/m^3}$, $\rho = 1000\ \mathrm{kg/m^3}$, $\mu = 0.70 \times 10^{-3}\ \mathrm{Pa\cdot s}$, $\nu = 0.70 \times 10^{-6}\ \mathrm{m^2/s}$):

$$
\begin{aligned}
\bar{\varepsilon} &= \frac{21.6\ \mathrm{W/m^3}}{1000\ \mathrm{kg/m^3}}
                   = 0.0216\ \mathrm{W/kg}, \\[4pt]
\eta_K &= \left(\frac{(0.70 \times 10^{-6}\ \mathrm{m^2/s})^3}{0.0216\ \mathrm{m^2/s^3}}\right)^{1/4}
        = 6.31 \times 10^{-5}\ \mathrm{m}
        = 63.1\ \mu\mathrm{m}, \\[4pt]
\tau &= (0.70 \times 10^{-3}\ \mathrm{Pa\cdot s})\left(\frac{0.0216}{0.70 \times 10^{-6}}\right)^{1/2}
      \approx 0.123\ \mathrm{Pa}.
\end{aligned}
$$

A suspended cell of $10$ to $20\ \mu\mathrm{m}$ is much smaller than these $63.1\ \mu\mathrm{m}$ eddies and experiences mainly smooth local viscous shear ($\tau \approx 0.123\ \mathrm{Pa}$). By contrast, a microcarrier or cell aggregate of diameter $d = 150\ \mu\mathrm{m}$ is larger than $\eta_K$, so eddies of its own size interact across its surface and exert much more severe disruptive forces; the empirical rule of thumb in the microcarrier literature compares $\eta_K$ with $d$, with damage becoming likely when $\eta_K$ falls below $d$ or a fraction of it, though the exact threshold depends on cell line, carrier, and medium.

## Average and local dissipation

The vessel-average $\bar{\varepsilon}$ understates what cells near the impeller experience. Dissipation is concentrated in the impeller discharge zone, where local dissipation exceeds the bulk average by a geometry-dependent factor $\phi = \varepsilon_{\mathrm{local}} / \bar{\varepsilon}$:

$$
\varepsilon_{\mathrm{local}} = \phi\,\bar{\varepsilon}
  \implies \eta_{K,\mathrm{local}} = \phi^{-1/4}\,\eta_K, \qquad
           \tau_{\mathrm{local}} = \phi^{1/2}\,\tau.
$$

With an illustrative factor $\phi = 100$ ($\phi^{1/4} \approx 3.16$, $\phi^{1/2} = 10$):

$$
\begin{aligned}
\varepsilon_{\mathrm{local}} &= 100 \times 0.0216 = 2.16\ \mathrm{W/kg}, \\[4pt]
\eta_{K,\mathrm{local}} &= \frac{63.1\ \mu\mathrm{m}}{100^{1/4}} = 20.0\ \mu\mathrm{m}, \qquad
\tau_{\mathrm{local}} = 10 \times 0.123 = 1.23\ \mathrm{Pa}, \\[4pt]
\frac{\eta_K}{d}\ (d = 150\ \mu\mathrm{m}) &: \quad
  \frac{63.1}{150} \approx 0.42\ \text{(average)}
  \longrightarrow \frac{20.0}{150} \approx 0.13\ \text{(local)}.
\end{aligned}
$$

A cell passing through the impeller zone sees this elevated local stress briefly and then returns to the bulk, so cumulative damage depends on both peak stress and how long and how frequently the cell traverses the high-dissipation zone.

Inverting the Kolmogorov formula determines the maximum allowable stirring power needed to keep local eddies above a target floor $\eta_{\min}$—for instance, one-third of a $150\ \mu\mathrm{m}$ carrier diameter ($\eta_{\min} = 50\ \mu\mathrm{m} = 5.0 \times 10^{-5}\ \mathrm{m}$):

$$
\begin{aligned}
\eta_{K,\mathrm{local}} \ge \eta_{\min}
  &\iff \varepsilon_{\mathrm{local}} \le \frac{\nu^3}{\eta_{\min}^4}
   = \frac{(0.70 \times 10^{-6})^3}{(5.0 \times 10^{-5})^4}
   \approx 0.0549\ \mathrm{W/kg}, \\[6pt]
\left(\frac{P}{V}\right)_{\max}
  &= \frac{\rho\,\varepsilon_{\mathrm{local,max}}}{\phi}
   = \frac{1000 \times 0.0549}{100}
   \approx 0.55\ \mathrm{W/m^3}.
\end{aligned}
$$

That ceiling of $0.55\ \mathrm{W/m^3}$ is nearly forty times lower than the lab vessel's $21.6\ \mathrm{W/m^3}$. This is why microcarrier cultures are stirred gently and why direct sparging is often avoided or separated from the cells.

## Tip speed is a poor proxy

In geometrically similar vessels, maximum local dissipation near the impeller scales with the impeller-swept power density, which relates tip speed $u_{\mathrm{tip}} = \pi N D$ and diameter $D$ directly back to $P/V$:

$$
\varepsilon_{\max}
  \propto \frac{u_{\mathrm{tip}}^3}{D}
  = \frac{(\pi N D)^3}{D}
  = \pi^3 N^3 D^2
  \propto \frac{P}{V}.
$$

Consequently, on a $\lambda = 10$ scale-up at constant $P/V$, tip speed rises by $\lambda^{1/3} = 2.15$ (as shown in the scale-up lesson) while both $\varepsilon_{\max}$ and the impeller-zone Kolmogorov scale $\eta_{K,\mathrm{local}}$ stay constant. Tip speed measures a large-scale velocity difference, whereas small particles feel the rate of local energy dissipation. Scale-up can still alter biological outcomes because cells circulate through the impeller zone less often in a larger vessel. Rising bubbles are a separate source of damage: bubbles bursting at the free surface generate intense localized energy dissipation that kills cells in the draining film, and surfactants such as Pluronic F-68 are commonly added to reduce cell-to-bubble attachment—an additional reason oxygen transfer and shear must be evaluated together.

## Common mistakes

- Using the tip speed as a measure of the stress on a cell.
- Applying the average dissipation $\bar{\varepsilon}$ where the local value near the impeller $\varepsilon_{\mathrm{local}}$ matters.
- Quoting a damage threshold from one system as a property of cells in general.
- Comparing the Kolmogorov scale with the size of a single cell when cells are on microcarriers or in aggregates.
- Forgetting that bubble bursting damages cells independently of stirring.
- Ignoring the exposure time and frequency, and looking only at the peak stress.

## Worked example

**Problem.** A synthetic vessel has $P/V = 50\ \mathrm{W/m^3}$ and microcarriers of $d = 100\ \mu\mathrm{m}$. Taking a local factor $\phi = 50$ (with $\rho = 1000\ \mathrm{kg/m^3}$ and $\nu = 0.70 \times 10^{-6}\ \mathrm{m^2/s}$), find the average and local Kolmogorov scales and the local stress, and judge them against the carrier size.

$$
\begin{aligned}
\text{Step 1 (average dissipation):}\quad
  \bar{\varepsilon} &= \frac{50}{1000} = 0.050\ \mathrm{W/kg}, \qquad
  \eta_K = \left(\frac{(0.70 \times 10^{-6})^3}{0.050}\right)^{1/4} \approx 51.2\ \mu\mathrm{m}, \\[6pt]
\text{Step 2 (local dissipation):}\quad
  \varepsilon_{\mathrm{local}} &= 50 \times 0.050 = 2.50\ \mathrm{W/kg}, \\[4pt]
  \eta_{K,\mathrm{local}} &= \left(\frac{(0.70 \times 10^{-6})^3}{2.50}\right)^{1/4} \approx 19.2\ \mu\mathrm{m}, \qquad
  \tau_{\mathrm{local}} = (0.70 \times 10^{-3})\left(\frac{2.50}{0.70 \times 10^{-6}}\right)^{1/2} \approx 1.32\ \mathrm{Pa}, \\[6pt]
\text{Step 3 (size ratios):}\quad
  \left(\frac{\eta_K}{d}\right)_{\mathrm{avg}} &= \frac{51.2}{100} \approx 0.51, \qquad
  \left(\frac{\eta_K}{d}\right)_{\mathrm{local}} = \frac{19.2}{100} \approx 0.19.
\end{aligned}
$$

**Step 4 (reading the result):** Eddies near the impeller ($19.2\ \mu\mathrm{m}$) are well below the $100\ \mu\mathrm{m}$ carrier size. Whether this damages the culture cannot be computed from hydrodynamics alone; it points to the impeller region as the place to inspect and to a lower $P/V$ as the first variable to test.

## Limits of this lesson

All numbers are synthetic. The Kolmogorov scale and the stress formula assume homogeneous, isotropic turbulence, which is not true near an impeller; the local factor is an illustrative number, damage thresholds are empirical and specific to the system, and bubbles, sparging and cell sensitivity are not modeled. Nothing here is a design or a statement about any real cell line.
