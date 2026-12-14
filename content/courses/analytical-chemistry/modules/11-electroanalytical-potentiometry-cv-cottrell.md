# Electroanalytical Chemistry: Potentiometry, Cyclic Voltammetry, and Cottrell Chronoamperometry

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Potentiometry and the Nicolsky–Eisenman Selectivity Equation

Potentiometry measures zero-current equilibrium cell voltage $E_{\text{cell}} = E_{\text{ind}} - E_{\text{ref}} + E_j$ between an indicator electrode (often an ion-selective electrode, ISE) and a stable reference electrode, where $E_j$ is the liquid-junction potential. For an ideal ISE responding exclusively to primary ion $A$ of valence $z_A$ and activity $a_A$, the Nernst equation at $T = 298.15\text{ K}$ gives a logarithmic slope of $\frac{RT \ln 10}{z_A F} = \frac{59.16\text{ mV}}{z_A}$ per decade of activity.

Real ISE membranes experience partial response to interfering ions $B$ of valence $z_B$. The semi-empirical **Nicolsky–Eisenman equation** quantifies this cross-sensitivity through the **potentiometric selectivity coefficient** $K_{A,B}^{\text{pot}}$:

$$E_{\text{ISE}} = E^\circ + \frac{59.16\text{ mV}}{z_A}\log_{10}\!\left(a_A + K_{A,B}^{\text{pot}}\,a_B^{z_A / z_B}\right) \quad (\text{at } 298.15\text{ K}).$$

Because the interference term scales inside the logarithm, an electrode with $K_{A,B}^{\text{pot}} = 1.0 \times 10^{-3}$ measuring $a_A = 1.0 \times 10^{-4}$ in the presence of $a_B = 1.0 \times 10^{-2}$ (for $z_A = z_B = 1$) suffers an apparent activity error of $K_{A,B}^{\text{pot}} a_B / a_A = 10\%$! Furthermore, because ISEs sense **activity** $a_A = \gamma_A c_A$ rather than molarity, adding a high-ionic-strength **total ionic strength adjustment buffer (TISAB)** locks $\gamma_A$ constant across standards and samples so logarithmic calibration yields concentration directly. Notice also that a $1\text{ mV}$ drift in $E_{\text{cell}}$ for a divalent ion ($29.58\text{ mV/decade}$) induces a $\sim 8\%$ relative error in $a_A$ ($\Delta a / a \approx \frac{z F}{RT}\Delta E$).

## 2. Cottrell Chronoamperometry: Planar Semi-Infinite Diffusion

When a planar working electrode of area $A$ (in $\text{cm}^2$) is stepped instantaneously from a non-faradaic potential into a mass-transport-limited potential where surface reactant concentration drops to $C(0, t) = 0$, semi-infinite 1D Fickian diffusion ($\partial C / \partial t = D\,\partial^2 C / \partial x^2$) produces a decaying faradaic current governed by the **Cottrell equation**:

$$i(t) = \frac{n F A D^{1/2} C^*}{\sqrt{\pi\,t}},$$

where $n$ is electrons transferred per molecule, $F = 96{,}485.3\text{ C/mol}$, $D$ is diffusivity ($\text{cm}^2/\text{s}$), and $C^*$ is bulk concentration ($\text{mol/cm}^3$—remember $1\text{ mM} = 10^{-6}\text{ mol/cm}^3$!). Plotting $i(t) t^{1/2}$ versus $t$ produces a horizontal plateau for clean planar diffusion; deviations at very short times reflect double-layer capacitive charging ($i_c \propto e^{-t/(R_u C_{dl})}$), whereas upward deviations at long times signal natural convection or radial edge diffusion at microelectrodes.

## 3. Cyclic Voltammetry and the Randles–Sevcik Equation

In **cyclic voltammetry (CV)**, the working electrode potential sweeps linearly with scan rate $\nu = dE/dt$ ($\text{V/s}$) past the formal reduction potential $E^{\circ\prime}$ and reverses. For a **reversible (Nernstian), diffusion-controlled** redox couple at $T = 298.15\text{ K}$:
1. The cathodic and anodic peak potentials $E_{pc}$ and $E_{pa}$ straddle $E^{\circ\prime} \approx (E_{pc} + E_{pa})/2$ with peak-to-peak separation:
   $$\Delta E_p = |E_{pa} - E_{pc}| \approx \frac{59.16\text{ mV}}{n} \quad (\text{at } 298.15\text{ K, for reversible } n\text{-electron transfer}),$$
   independent of scan rate $\nu$, and peak current ratio $|i_{pa} / i_{pc}| = 1.00$.
2. Peak current $i_p$ (amperes) scales linearly with bulk concentration $C^*$ ($\text{mol/cm}^3$) and with the **square root of scan rate** $\nu^{1/2}$ via the **Randles–Sevcik equation** (at $298.15\text{ K}$):
   $$i_p = (2.686 \times 10^5)\,n^{3/2} A\,D^{1/2} C^* \nu^{1/2}.$$

Two critical diagnostic tests distinguish diffusion-controlled Nernstian waves from competing mechanisms:
- **Surface-adsorbed species** show $i_p \propto \nu^{1}$ (linear in $\nu$, not $\nu^{1/2}$) and near-zero $\Delta E_p$.
- **Quasi-reversible / slow electron transfer** ($k^0$ comparable to $\sqrt{D f \nu}$) causes $\Delta E_p$ to widen continuously as $\nu$ increases; uncompensated solution resistance $i R_u$ mimics quasi-reversibility by adding ohmic drop $\Delta E_{iR} = 2 i_p R_u$ to $\Delta E_p$.

## 4. Worked Example: Nicolsky–Eisenman Interference, Cottrell, and Randles–Sevcik

1. **ISE selectivity bias:** A synthetic $\text{Ca}^{2+}$-selective electrode ($z_A = +2$) has $K_{\text{Ca},\text{Mg}}^{\text{pot}} = 2.00 \times 10^{-3}$. In a sample with $a_{\text{Ca}^{2+}} = 1.00 \times 10^{-4}$ and interfering $\text{Mg}^{2+}$ ($z_B = +2$) at $a_{\text{Mg}^{2+}} = 5.00 \times 10^{-3}$:
   $$a_{\text{Ca,app}} = 1.00 \times 10^{-4} + (2.00 \times 10^{-3})(5.00 \times 10^{-3})^{2/2} = 1.10 \times 10^{-4},$$
   corresponding to a $+10.0\%$ positive bias in apparent calcium activity and a potential shift of $\frac{59.16}{2}\log_{10}(1.10) = +1.224\text{ mV}$.
2. **Randles–Sevcik and Cottrell current:** For a synthetic $1$-electron reversible couple ($n = 1$, $C^* = 2.00\text{ mM} = 2.00 \times 10^{-6}\text{ mol/cm}^3$, $D = 6.40 \times 10^{-6}\text{ cm}^2/\text{s}$, $A = 0.0500\text{ cm}^2$) at $298.15\text{ K}$:
   - At CV scan rate $\nu = 0.100\text{ V/s}$ ($D^{1/2} = 2.530 \times 10^{-3}$, $\nu^{1/2} = 0.3162$):
     $$i_p = (2.686 \times 10^5)(1)(0.0500)(2.530 \times 10^{-3})(2.00 \times 10^{-6})(0.3162) = 21.49\ \mu\text{A}.$$
   - In a Cottrell step at $t = 2.00\text{ s}$:
     $$i(2.00\text{ s}) = \frac{1 \times 96{,}485.3 \times 0.0500 \times (2.530 \times 10^{-3})(2.00 \times 10^{-6})}{\sqrt{\pi \times 2.00}} = 9.738\ \mu\text{A}.$$

## 5. Model Boundaries and Non-Operational Scope

Randles–Sevcik and Cottrell equations assume planar semi-infinite diffusion (no spherical/ultramicroelectrode convergence), zero migration (excess supporting electrolyte), and negligible uncompensated ohmic resistance $R_u$. No potentiostat wiring, reference-electrode filling procedures, or clinical electrolyte diagnostics are provided.
