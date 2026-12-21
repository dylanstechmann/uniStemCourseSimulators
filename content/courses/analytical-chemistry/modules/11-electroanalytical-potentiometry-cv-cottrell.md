# Electroanalytical Chemistry: Potentiometry, Cyclic Voltammetry, and Cottrell Chronoamperometry

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Potentiometry and the Nicolsky–Eisenman Selectivity Equation

Potentiometry measures zero-current equilibrium cell voltage $E_{\text{cell}} = E_{\text{ind}} - E_{\text{ref}} + E_j$ between an indicator electrode (often an ion-selective electrode, ISE) and a stable reference electrode, where $E_j$ is the liquid-junction potential. For an ideal ISE responding exclusively to primary ion $A$ of valence $z_A$ and activity $a_A$, the Nernst equation at $T = 298.15\text{ K}$ gives a logarithmic slope of $\frac{RT\ln 10}{z_A F} = \frac{59.16\text{ mV}}{z_A}$ per decade of activity.

Real ISE membranes exhibit partial cross-sensitivity to interfering ions $B$ of valence $z_B$, quantified by the semi-empirical **Nicolsky–Eisenman equation** via the **potentiometric selectivity coefficient** $K_{A,B}^{\text{pot}}$:

$$E_{\text{ISE}} = E^\circ + \frac{59.16\text{ mV}}{z_A}\log_{10}\!\left(a_A + K_{A,B}^{\text{pot}}\,a_B^{z_A / z_B}\right) \quad (\text{at } 298.15\text{ K}).$$

Because ISEs respond to **activity** $a_A = \gamma_A c_A$ rather than molarity, adding a high-ionic-strength **total ionic strength adjustment buffer (TISAB)** locks ionic strength and $\gamma_A$ constant across standards and samples so logarithmic calibration yields concentration directly.

## 2. Cottrell Chronoamperometry and Randles–Sevcik Cyclic Voltammetry

When a planar working electrode of area $A$ ($\text{cm}^2$) is stepped instantaneously from a non-faradaic potential to a mass-transport-limited potential ($C(0, t) = 0$), semi-infinite 1D Fickian diffusion produces a decaying faradaic current governed by the **Cottrell equation**:

$$i(t) = \frac{n F A D^{1/2} C^*}{\sqrt{\pi\,t}},$$

where $n$ is electrons transferred per molecule, $F = 96{,}485.3\text{ C/mol}$, $D$ is diffusivity ($\text{cm}^2/\text{s}$), and $C^*$ is bulk concentration ($\text{mol/cm}^3$—remember $1\text{ mM} = 10^{-6}\text{ mol/cm}^3$!).

In **cyclic voltammetry (CV)**, the working electrode potential sweeps linearly with scan rate $\nu = dE/dt$ ($\text{V/s}$) past the formal reduction potential $E^{\circ\prime}$ and reverses. For a **reversible (Nernstian), diffusion-controlled** couple at $T = 298.15\text{ K}$:
1. Cathodic and anodic peaks straddle $E^{\circ\prime} \approx (E_{pc} + E_{pa})/2$ with peak-to-peak separation $\Delta E_p = |E_{pa} - E_{pc}| \approx \frac{59.16\text{ mV}}{n}$ (independent of $\nu$) and $|i_{pa}/i_{pc}| = 1.00$.
2. Peak current $i_p$ (amperes) scales linearly with $C^*$ ($\text{mol/cm}^3$) and with $\nu^{1/2}$ via the **Randles–Sevcik equation** (at $298.15\text{ K}$):
   $$i_p = (2.686 \times 10^5)\,n^{3/2} A\,D^{1/2} C^* \nu^{1/2}.$$

## 3. First-Principles Derivation: Nernst Drift Amplification, Laplace-Transform Cottrell Solution, and CV Scaling vs. $i R_u$

### 3.1 Exact Potentiometric Voltage-Drift Error and Selectivity Detection Floor

Start from the Nernst relation $E = E^\circ + \frac{RT}{z_A F}\ln a_A = E^\circ + \frac{59.16\text{ mV}}{z_A}\log_{10} a_A$ (at $298.15\text{ K}$, where $RT/F = 25.693\text{ mV}$). Suppose an uncompensated liquid-junction shift or reference drift perturbs the cell reading by $\Delta E$, producing apparent activity $a_{\text{app}}$:

$$\Delta E = \frac{59.16\text{ mV}}{z_A}\log_{10}\!\left(\frac{a_{\text{app}}}{a_{\text{true}}}\right) \implies \frac{a_{\text{app}}}{a_{\text{true}}} = 10^{\frac{z_A\,\Delta E}{59.16\text{ mV}}} = \exp\!\left(\frac{z_A F}{RT}\,\Delta E\right).$$

Expanding the exponential for small $|\Delta E| \ll RT/(z_A F)$ gives the linear sensitivity law:

$$\frac{a_{\text{app}} - a_{\text{true}}}{a_{\text{true}}} \approx \frac{z_A F}{RT}\,\Delta E \approx 3.89\% \times z_A\text{ per mV}.$$

A seemingly tiny $1.0\text{ mV}$ drift causes $\approx 3.9\%$ error for a monovalent ion ($z_A = 1$) and $\approx 7.8\%$ error for a divalent ion ($z_A = 2$)! Moreover, in the Nicolsky–Eisenman equation, once primary ion activity drops below $a_{A,\text{floor}} = K_{A,B}^{\text{pot}}\,a_B^{z_A/z_B}$, the interference term dominates the logarithm and the ISE calibration curve flattens horizontally into a **selectivity-limited detection floor** where Nernstian slope collapses to zero.

### 3.2 Exact Laplace-Transform Derivation of the Cottrell Equation and Anson Chronocoulometry

Consider a planar electrode at $x = 0$ immersed in quiescent solution of uniform initial concentration $C(x, 0) = C^*$ (for $x > 0$). At $t = 0^+$, the potential steps to the diffusion-limited plateau, fixing $C(0, t) = 0$ while bulk remains $C(\infty, t) = C^*$. Take the Laplace transform $\bar{C}(x, s) = \int_0^\infty e^{-st} C(x, t)\,dt$ of Fick's second law $\frac{\partial C}{\partial t} = D\frac{\partial^2 C}{\partial x^2}$:

$$s\,\bar{C}(x, s) - C^* = D\,\frac{d^2\bar{C}}{dx^2} \implies \frac{d^2\bar{C}}{dx^2} - \frac{s}{D}\,\bar{C} = -\frac{C^*}{D}.$$

The general bounded solution as $x \to \infty$ is $\bar{C}(x, s) = \frac{C^*}{s} + B(s)\exp\!\left(-x\sqrt{s/D}\right)$. Applying the boundary condition $\bar{C}(0, s) = 0$ fixes $B(s) = -C^*/s$:

$$\bar{C}(x, s) = \frac{C^*}{s}\left(1 - e^{-x\sqrt{s/D}}\right).$$

Inverting the transform yields the exact diffusion-layer profile $C(x, t) = C^*\,\text{erf}\!\left(\frac{x}{2\sqrt{Dt}}\right)$, whose depletion thickness grows as $\delta_{\text{diff}}(t) = \sqrt{\pi D t}$. Differentiating $\bar{C}(x, s)$ at $x = 0$ gives the Laplace-domain surface flux $\bar{J}(0, s) = D\left.\frac{d\bar{C}}{dx}\right|_{x=0} = \frac{D^{1/2} C^*}{\sqrt{s}}$. Applying the standard inverse transform $\mathcal{L}^{-1}\{s^{-1/2}\} = (\pi t)^{-1/2}$ proves the **Cottrell equation**:

$$i(t) = n F A\,J(0, t) = \frac{n F A D^{1/2} C^*}{\sqrt{\pi\,t}}.$$

Integrating $i(t)$ over $[0, t]$ yields the **Anson chronocoulometry equation** $Q(t) = \frac{2 n F A D^{1/2} C^*}{\sqrt{\pi}}\,t^{1/2} + Q_{dl} + n F A \Gamma^*$, where plotting $Q(t)$ versus $t^{1/2}$ separates diffusive slope cleanly from the intercept sum of double-layer charge $Q_{dl}$ and surface-adsorbed excess $\Gamma^*$!

### 3.3 Randles–Sevcik Dimensionless Scaling, Surface Adsorption, and Ohmic $i R_u$ Peak Widening

In linear-sweep / cyclic voltammetry, $E(t) = E_i - \nu t$ imposes a time-varying Nernst boundary condition $C_O(0, t)/C_R(0, t) = \exp\!\left(\frac{nF}{RT}(E(t) - E^{\circ\prime})\right)$. Non-dimensionalizing the coupled Fick diffusion equations introduces the characteristic scan rate parameter $\sigma = \frac{n F \nu}{RT}$ ($\text{s}^{-1}$) and yields the Nicholson–Shain dimensionless current function $\chi(\sigma t)$, whose universal maximum is $\chi_{\max} = 0.4463$ at $E_{pc} = E_{1/2} - 1.109\,\frac{RT}{nF}$ ($-28.5\text{ mV}/n$ at $298.15\text{ K}$):

$$i_p = 0.4463\,n F A C^*\sqrt{D\,\sigma} = 0.4463\,\frac{(nF)^{3/2}}{(RT)^{1/2}}\,A\,D^{1/2} C^* \nu^{1/2}.$$

Evaluating $0.4463\,F^{3/2}/(RT)^{1/2}$ at $T = 298.15\text{ K}$ produces the exact prefactor $2.686 \times 10^5\text{ C}\cdot\text{mol}^{-1}\cdot\text{V}^{-1/2}$! In the theoretical limit of a very distant switching potential, $\Delta E_p = 2.218\,RT/(nF) = 57.0\text{ mV}/n$ (widening slightly to $\approx 59.16\text{ mV}/n$ at typical practical switching potentials $\approx 100\text{ mV}$ past $E_{pc}$).

Contrast three diagnostic mechanisms using $\nu$ dependence:
1. **Diffusion-controlled reversible wave:** $i_p \propto \nu^{1/2}$, $\Delta E_p \approx 59.16\text{ mV}/n$ constant with $\nu$.
2. **Surface-adsorbed redox monolayer (coverage $\Gamma^*$):** Integrating total surface charge $Q = n F A \Gamma^*$ across a Nernstian isotherm gives a symmetric bell wave with $\Delta E_p = 0$ and peak current strictly **linear** in scan rate:
   $$i_{p,\text{ads}} = \frac{n^2 F^2}{4 RT}\,A\,\Gamma^*\,\nu \propto \nu^{1}.$$
3. **Uncompensated solution resistance ($R_u$) vs. slow kinetics ($k^0$):** The true interfacial potential is shifted by ohmic drop $E_{\text{int}} = E_{\text{app}} - i R_u$, so cathodic ($i < 0$) and anodic ($i > 0$) peaks shift in **opposite** directions, widening apparent peak separation by:
   $$\Delta E_{p,\text{obs}} \approx \Delta E_{p,\text{rev}} + (|i_{pc}| + |i_{pa}|)\,R_u \approx \frac{59.16\text{ mV}}{n} + 2 i_p R_u.$$
   Because $i_p \propto \nu^{1/2}$, ohmic drop makes $\Delta E_{p,\text{obs}}$ grow with $\nu^{1/2}$—closely mimicking slow quasi-reversible electron transfer unless positive feedback $i R_u$ compensation or lower $C^*$ tests are applied!

## 4. Quantitative Scaling and Regime Comparison

| Electroanalytical Regime | Governing Equation | Key Scaling Law | Diagnostic Invariant | Primary Confounder |
| --- | --- | --- | --- | --- |
| Ideal Nernstian ISE | $E = E^\circ + \frac{59.16\text{ mV}}{z_A}\log_{10} a_A$ | $\frac{\Delta a}{a} \approx 3.89\%\,z_A/\text{mV}$ | Constant $59.16/z_A\text{ mV/dec}$ | Liquid-junction drift $E_j$; $\gamma_A$ shifts |
| Interfered ISE (Nicolsky) | $a_{\text{app}} = a_A + K_{A,B}^{\text{pot}} a_B^{z_A/z_B}$ | Flat floor below $K_{A,B}^{\text{pot}} a_B^{z_A/z_B}$ | Sub-Nernstian slope at low $a_A$ | High interferent $a_B$; valence mismatch |
| Cottrell chronoamperometry | $i(t) = n F A D^{1/2} C^* / \sqrt{\pi t}$ | $i(t) \propto t^{-1/2}$ | Constant $i(t)\,t^{1/2}$ plateau | Short-$t$ $R_u C_{dl}$ charging; long-$t$ convection |
| Reversible diffusion CV | $i_p = (2.686 \times 10^5) n^{3/2} A D^{1/2} C^* \nu^{1/2}$ | $i_p \propto \nu^{1/2}$ | $\Delta E_p \approx 59.16\text{ mV}/n$, $|i_{pa}/i_{pc}| = 1$ | Capacitive $i_c = C_{dl}\nu$ at high $\nu$ |
| Surface-adsorbed CV | $i_p = \frac{n^2 F^2}{4 RT} A \Gamma^* \nu$ | $i_p \propto \nu^{1}$ | $\Delta E_p \approx 0$, symmetric peaks | Mixed diffusion + adsorption waves |
| Quasi-reversible / $i R_u$ CV | $\Delta E_{p,\text{obs}} \approx \frac{59.16}{n} + 2 i_p R_u$ | $\Delta E_p$ widens with $\nu$ | $\Delta E_p$ shrinks when $C^*$ is diluted (if $i R_u$) | Confounding $R_u$ with low $k^0$ |

## 5. Worked Example: Nicolsky–Eisenman Interference, Drift Error, Cottrell, and Randles–Sevcik

1. **ISE selectivity bias and voltage drift:** A synthetic $\text{Ca}^{2+}$-selective electrode ($z_A = +2$) has $K_{\text{Ca},\text{Mg}}^{\text{pot}} = 2.00 \times 10^{-3}$. In a sample with $a_{\text{Ca}^{2+}} = 1.00 \times 10^{-4}$ and interfering $\text{Mg}^{2+}$ ($z_B = +2$) at $a_{\text{Mg}^{2+}} = 5.00 \times 10^{-3}$:
   $$a_{\text{Ca,app}} = 1.00 \times 10^{-4} + (2.00 \times 10^{-3})(5.00 \times 10^{-3})^{2/2} = 1.10 \times 10^{-4},$$
   corresponding to a $+10.0\%$ positive bias in apparent calcium activity and a potential shift of $\frac{59.16}{2}\log_{10}(1.10) = +1.224\text{ mV}$. Separately, an uncalibrated liquid-junction drift of $\Delta E = +1.50\text{ mV}$ alone induces $a_{\text{app}}/a_{\text{true}} = 10^{2(1.50)/59.16} = 1.124$ ($+12.4\%$ bias)!
2. **Randles–Sevcik, $i R_u$ shift, and Cottrell current:** For a synthetic $1$-electron reversible couple ($n = 1$, $C^* = 2.00\text{ mM} = 2.00 \times 10^{-6}\text{ mol/cm}^3$, $D = 6.40 \times 10^{-6}\text{ cm}^2/\text{s}$, $A = 0.0500\text{ cm}^2$) at $298.15\text{ K}$:
   - At CV scan rate $\nu = 0.100\text{ V/s}$ ($D^{1/2} = 2.530 \times 10^{-3}$, $\nu^{1/2} = 0.3162$):
     $$i_p = (2.686 \times 10^5)(1)(0.0500)(2.530 \times 10^{-3})(2.00 \times 10^{-6})(0.3162) = 21.49\ \mu\text{A}.$$
     If uncompensated solution resistance is $R_u = 500\ \Omega$, ohmic drop widens $\Delta E_p$ by $2(21.49 \times 10^{-6})(500) = 21.5\text{ mV}$ (from $59.2\text{ mV}$ to $80.7\text{ mV}$), mimicking sluggish electron transfer!
   - In a Cottrell step at $t = 2.00\text{ s}$:
     $$i(2.00\text{ s}) = \frac{1 \times 96{,}485.3 \times 0.0500 \times (2.530 \times 10^{-3})(2.00 \times 10^{-6})}{\sqrt{\pi \times 2.00}} = 9.738\ \mu\text{A}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Capacitive background swamping faradaic CV at high scan rates:** Double-layer charging current scales linearly with scan rate ($i_c = C_{dl} A \nu$), whereas diffusion-controlled faradaic peak current scales only as $\nu^{1/2}$. Raising $\nu$ degrades faradaic-to-charging signal ratio as $i_p / i_c \propto \nu^{-1/2}$, motivating pulsed techniques (DPV, SWV) that sample after capacitive decay $\tau_{RC} = R_u C_{dl}$.
2. **Radial convergent diffusion at ultramicroelectrodes:** Whenever electrode radius $r_0 \lesssim \sqrt{D t}$, planar semi-infinite Cottrell decay breaks down and radial diffusion delivers a time-independent steady-state sigmoidal current ($i_{\text{ss}} = 4 n F D C^* r_0$ for a disk) even without stirring.
3. **Migration bias and insufficient supporting electrolyte:** Both Cottrell and Randles–Sevcik neglect electrical migration of charged analytes; unless inert supporting electrolyte concentration exceeds analyte concentration by $\gtrsim 100\times$, migration alters limiting currents and raises $R_u$.
4. **ISE liquid-junction drift and membrane leaching:** Samples with extreme pH (high-mobility $\text{H}^+$ or $\text{OH}^-$) or mismatched ionic strength alter $E_j$ by several millivolts; additionally, slow leaching of primary ions out of the sensing membrane into trace samples caps ISE detection limits near $10^{-6}\text{ M}$ unless zero-flux inner filling designs are used.

### 6.2 Scope Boundaries

All potentiometric, Cottrell, and voltammetric derivations above assume planar semi-infinite diffusion at $298.15\text{ K}$, excess supporting electrolyte, and idealized electrode surfaces. No potentiostat wiring instructions, reference-electrode filling procedures, or clinical electrolyte diagnostics are provided.
