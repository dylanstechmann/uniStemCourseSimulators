# MOS Capacitor Electrostatics, Oxide Capacitance, Flatband & Threshold Voltage

## Learning aims

At the heart of every billion-transistor digital processor and every low-noise CMOS image sensor readout sits a deceptively simple two-terminal vertical sandwich: a conductive gate electrode, a nanometer-scale insulating oxide dielectric, and a single-crystal silicon substrate—the **metal-oxide-semiconductor (MOS) capacitor**. Before a single electron can flow laterally from source to drain inside a MOSFET, the gate electric field must first flatten band bending, push mobile majority carriers away from the silicon surface to form a depletion layer, and finally bend the silicon energy bands downward enough to invert the surface into a mobile sheet of minority carriers. This lesson derives oxide capacitance $C_{\mathrm{ox}}$, bulk Fermi potential $\phi_F$, flatband voltage $V_{FB}$ with metal-semiconductor work-function and fixed-oxide-charge offsets, strong-inversion threshold voltage $V_{th}$, reverse-substrate body-effect modulation $\Delta V_{th}(V_{SB})$, low- versus high-frequency MOS $C$–$V$ signatures, and the physical motivation for high-$\kappa$ gate dielectrics.

## MOS electrostatic regimes: accumulation, depletion, and strong inversion

Consider an n-channel MOS (NMOS) capacitor built on a uniformly doped p-type silicon substrate (acceptor density $N_a$) beneath a planar thermal $\mathrm{SiO_2}$ layer of thickness $t_{\mathrm{ox}}$ and relative permittivity $\varepsilon_{\mathrm{ox}} = 3.9\,\varepsilon_0 = 3.45313 \times 10^{-13}\ \mathrm{C/(V\cdot cm)}$ ($3.45313 \times 10^{-11}\ \mathrm{C/(V\cdot m)}$). Its oxide capacitance per unit area $C_{\mathrm{ox}}$ and total gate accumulation capacitance $C_G$ for gate area $A$ are:

$$
C_{\mathrm{ox}} = \frac{\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}}, \qquad C_G = A\,C_{\mathrm{ox}} = \frac{A\,\varepsilon_{\mathrm{ox}}}{t_{\mathrm{ox}}}.
$$

Sweeping gate voltage $V_G$ (referenced to the grounded p-type substrate) smoothly sweeps the silicon surface electrostatic potential $\phi_s$ through three distinct charge regimes:

1. **Accumulation ($V_G < V_{FB}$, $\phi_s < 0$):** A sufficiently negative gate voltage attracts majority holes directly to the $\mathrm{Si/SiO_2}$ interface. Because this conductive hole sheet sits right against the oxide bottom plate, small-signal capacitance equals $C_{\mathrm{ox}}$ cleanly across both low and high measurement frequencies.
2. **Depletion ($V_{FB} < V_G < V_{th}$, $0 < \phi_s < 2\phi_F$):** Increasing $V_G$ above flatband repels mobile holes downward into the substrate, exposing a layer of fixed negatively charged acceptor ions of width $W_d = \sqrt{2 \varepsilon_s \phi_s / (q N_a)}$ and sheet charge $Q_{\mathrm{dep}}' = -q N_a W_d = -\sqrt{2 \varepsilon_s q N_a \phi_s}$. Because AC voltage increments now divide across the oxide capacitor in series with the silicon depletion capacitor $C_{\mathrm{dep}} = \varepsilon_s / W_d$, total small-signal capacitance drops below $C_{\mathrm{ox}}$:
   $$
   C_{\mathrm{tot}} = \frac{C_{\mathrm{ox}}\,C_{\mathrm{dep}}}{C_{\mathrm{ox}} + C_{\mathrm{dep}}}.
   $$
3. **Strong inversion ($V_G \ge V_{th}$, $\phi_s \approx 2\phi_F$):** Once the downward surface band bending reaches $\phi_s = 2\phi_F$—where bulk Fermi potential $\phi_F = (E_i - E_F)/q = V_T \ln(N_a / n_i)$—the surface electron density $n_s = n_i \exp((\phi_s - \phi_F) / V_T)$ equals the bulk hole density $N_a$! Further tiny increases in $\phi_s$ create an exponentially growing mobile electron **inversion sheet** $Q_{\mathrm{inv}}'$ that screens the substrate, pinning depletion width near its maximum value $W_{d,\max} = \sqrt{2 \varepsilon_s (2\phi_F) / (q N_a)}$.

This pinning produces the classic **low-frequency versus high-frequency MOS $C$–$V$ split** in strong inversion. At very low AC frequencies ($< 10\ \mathrm{Hz}$, or in a MOSFET with grounded source/drain supplying instant electrons), inversion charge follows the AC gate ripple directly at the oxide boundary, so measured capacitance rebounds back up to $C_{\mathrm{ox}}$. At high AC probe frequencies ($100\ \mathrm{kHz}\text{–}1\ \mathrm{MHz}$) on an isolated two-terminal MOS capacitor, slow bulk thermal electron-hole generation cannot track fast voltage swings, so AC charge modulation occurs only at the bottom edge $W_{d,\max}$ and capacitance stays pinned flat at $C_{\min} = C_{\mathrm{ox}} C_{\mathrm{dep},\min} / (C_{\mathrm{ox}} + C_{\mathrm{dep},\min})$.

## Derivation: flatband voltage, threshold voltage, and the body effect

In an idealized MOS stack with identical gate and substrate work functions and zero oxide traps, zero applied gate voltage leaves the silicon energy bands completely flat ($\phi_s = 0$). In real silicon devices, two static offsets shift the **flatband voltage** $V_{FB}$ away from zero:

1. **Work-function difference $\phi_{ms} = \phi_m - \phi_s$:** Difference between the gate electrode work function (e.g., heavily doped $n^+$ polysilicon or metal gate) and the p-type silicon work function. For an $n^+$ polysilicon gate on moderately doped p-type silicon, $\phi_{ms}$ is typically negative ($\approx -0.80$ to $-0.95\ \mathrm{V}$).
2. **Fixed positive oxide interface charge $Q_f'$ (in $\mathrm{C/cm^2}$):** Incomplete silicon-oxygen bonds trapped within a few nanometers of the thermally grown $\mathrm{Si/SiO_2}$ interface carry net positive charge $Q_f' > 0$. By Gauss's law, balancing positive oxide charge without bending the silicon bands requires negative mirror charge on the gate electrode, shifting $V_{FB}$ **negatively**:

$$
V_{FB} = \phi_{ms} - \frac{Q_f'}{C_{\mathrm{ox}}}.
$$

Notice a vital diagnostic consequence: plotting $V_{FB}$ versus oxide thickness $t_{\mathrm{ox}}$ across multiple capacitors on a test wafer yields a straight line $V_{FB}(t_{\mathrm{ox}}) = \phi_{ms} - (Q_f' / \varepsilon_{\mathrm{ox}}) t_{\mathrm{ox}}$, separating work-function intercept $\phi_{ms}$ from fixed-charge slope—a key identifiability probe revisited in Module 17!

To reach the threshold of strong inversion ($\phi_s = 2\phi_F$), the applied gate voltage $V_{th}$ must supply three additive contributions: (1) flatband alignment $V_{FB}$, (2) electrostatic band bending $2\phi_F$ across the silicon, and (3) the oxide voltage drop $V_{\mathrm{ox}} = |Q_{\mathrm{dep},\max}'| / C_{\mathrm{ox}}$ required by Gauss's law to balance the maximum bulk depletion charge sheet $|Q_{\mathrm{dep},\max}'| = \sqrt{2 \varepsilon_s q N_a (2\phi_F)}$:

$$
V_{th} = V_{FB} + 2\phi_F + \frac{\sqrt{2 \varepsilon_s q N_a (2\phi_F)}}{C_{\mathrm{ox}}}.
$$

Above threshold ($V_G > V_{th}$), the bulk depletion charge stays essentially pinned while every additional volt of gate overdrive $(V_G - V_{th})$ induces mobile inversion-electron sheet charge directly across the oxide capacitor:

$$
Q_{\mathrm{inv}}' \approx -C_{\mathrm{ox}}\,(V_G - V_{th}) \qquad (V_G \ge V_{th}).
$$

Now connect an external reverse voltage $V_{SB} > 0$ between the n-type source terminal and the p-type substrate (body). Because the channel electrons communicate electrostatically with the source at $+V_{SB}$, achieving strong inversion relative to the source requires total surface-to-bulk potential drop $2\phi_F + V_{SB}$ across the silicon depletion layer! The widened bulk depletion layer holds extra negative acceptor charge $\sqrt{2\varepsilon_s q N_a (2\phi_F + V_{SB})} - \sqrt{2\varepsilon_s q N_a (2\phi_F)}$, raising threshold voltage via the **body effect**:

$$
V_{th}(V_{SB}) = V_{th0} + \gamma \left(\sqrt{2\phi_F + V_{SB}} - \sqrt{2\phi_F}\right), \qquad \gamma = \frac{\sqrt{2 \varepsilon_s q N_a}}{C_{\mathrm{ox}}},
$$

where $\gamma$ (in $\mathrm{V}^{1/2}$) is the body-effect coefficient. Analog circuit designers must track this positive $\Delta V_{th}$ shift closely in stacked cascode and source-follower CMOS stages where source nodes sit above substrate ground.

## Fully worked example

Analyze a synthetic planar NMOS capacitor at $T = 300\ \mathrm{K}$ ($n_i = 1.00 \times 10^{10}\ \mathrm{cm}^{-3}$, $V_T = 0.025852\ \mathrm{V}$, $\varepsilon_s = 1.03594 \times 10^{-12}\ \mathrm{C/(V\cdot cm)}$, $\varepsilon_{\mathrm{ox}} = 3.45313 \times 10^{-13}\ \mathrm{C/(V\cdot cm)}$) having gate area $A = 100\ \mu\mathrm{m} \times 100\ \mu\mathrm{m} = 1.00 \times 10^{-4}\ \mathrm{cm}^2$, thermal oxide thickness $t_{\mathrm{ox}} = 10.0\ \mathrm{nm} = 1.00 \times 10^{-6}\ \mathrm{cm}$, p-substrate doping $N_a = 1.00 \times 10^{17}\ \mathrm{cm}^{-3}$, work-function offset $\phi_{ms} = -0.850\ \mathrm{V}$, and positive fixed oxide charge $Q_f' = 1.00 \times 10^{11}\,q = 1.60218 \times 10^{-8}\ \mathrm{C/cm^2}$.

1. **Oxide capacitance:** Dividing $\varepsilon_{\mathrm{ox}}$ by $t_{\mathrm{ox}} = 1.00 \times 10^{-6}\ \mathrm{cm}$ gives:
   $$
   C_{\mathrm{ox}} = \frac{3.45313 \times 10^{-13}}{1.00 \times 10^{-6}} = 3.45313 \times 10^{-7}\ \mathrm{C/(V\cdot cm^2)}, \qquad C_G = A C_{\mathrm{ox}} = 34.53\ \mathrm{pC/V}\ (34.53\ \mathrm{pF}).
   $$
   Thinning the oxide $20\%$ to $t_{\mathrm{ox}} = 8.00\ \mathrm{nm}$ raises $C_G$ inversely to $43.16\ \mathrm{pC/V}$ ($43.16\ \mathrm{pF}$).

2. **Bulk Fermi potential:** With $N_a / n_i = 10^7$:
   $$
   \phi_F = V_T \ln(10^7) = (0.025852)(16.1181) = 0.4167\ \mathrm{V}, \qquad 2\phi_F = 0.8334\ \mathrm{V}.
   $$

3. **Flatband voltage:** The positive fixed-charge offset is $Q_f' / C_{\mathrm{ox}} = (1.60218 \times 10^{-8}) / (3.45313 \times 10^{-7}) = 0.04640\ \mathrm{V}$, shifting $V_{FB}$ negatively to:
   $$
   V_{FB} = -0.850 - 0.0464 = -0.8964\ \mathrm{V}.
   $$

4. **Threshold voltage $V_{th0}$:** Computing bulk depletion charge at $\phi_s = 2\phi_F$:
   $$
   |Q_{\mathrm{dep},\max}'| = \sqrt{2(1.03594 \times 10^{-12})(1.60218 \times 10^{-19})(1.00 \times 10^{17})(0.8334)} = 1.6631 \times 10^{-7}\ \mathrm{C/cm^2},
   $$
   $$
   V_{th0} = -0.8964 + 0.8334 + \frac{1.6631 \times 10^{-7}}{3.45313 \times 10^{-7}} = -0.8964 + 0.8334 + 0.4816 = +0.4186\ \mathrm{V}.
   $$

5. **Body-effect shift at $V_{SB} = 1.20\ \mathrm{V}$:** The body factor is $\gamma = \sqrt{2 \varepsilon_s q N_a} / C_{\mathrm{ox}} = 0.5276\ \mathrm{V}^{1/2}$, producing:
   $$
   \Delta V_{th} = 0.5276\left(\sqrt{0.8334 + 1.20} - \sqrt{0.8334}\right) = 0.5276\,(1.4260 - 0.9129) = +0.2707\ \mathrm{V},
   $$
   lifting effective threshold voltage from $0.4186\ \mathrm{V}$ to $0.6893\ \mathrm{V}$.

## Regimes and model breakdown

Four nanoscale effects depart from classical one-dimensional $\mathrm{SiO_2}$ MOS electrostatics:

- **Direct quantum tunneling and high-$\kappa$ dielectrics:** Once thermal $\mathrm{SiO_2}$ thinned below $\sim 1.5\text{–}2.0\ \mathrm{nm}$ (roughly five atomic layers), electrons tunneled directly from gate to channel with unacceptable static leakage. Replacing $\mathrm{SiO_2}$ ($\kappa = 3.9$) with high-$\kappa$ hafnium oxide ($\mathrm{HfO_2}$, $\kappa \approx 20$) keeps the same **equivalent oxide thickness** ($\mathrm{EOT} = (3.9 / \kappa) t_{\mathrm{phys}}$) and high $C_{\mathrm{ox}}$ while increasing physical barrier thickness $t_{\mathrm{phys}}$ five-fold, exponentially quenching gate tunneling.
- **Interface traps ($D_{it}$) and $C$–$V$ stretch-out:** Electrically active dangling bonds at the $\mathrm{Si/SiO_2}$ interface capture and emit carriers as $\phi_s$ moves, stretching the $C$–$V$ transition horizontally and worsening MOSFET subthreshold swing.
- **Polysilicon gate depletion and quantum confinement:** In heavily scaled gates, finite depletion inside polysilicon and quantum-mechanical displacement of the inversion electron wavepacket centroid $\sim 1\ \mathrm{nm}$ below the interface both add effective series capacitance, lowering real $C_{\mathrm{ox}}$ below $\varepsilon_{\mathrm{ox}} / t_{\mathrm{ox}}$.
- **Oxide dielectric breakdown (TDDB):** Sustained oxide electric fields above $\sim 6\text{–}10\ \mathrm{MV/cm}$ generate percolation trap chains that eventually rupture the dielectric irreversibly.

All MOS parameters and calculations here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they remain unreviewed, formative-only, and strictly non-operational, offering zero cleanroom processing authorization, foundry PDK qualification, electrical safety certification, or academic credit.
