# Short-Channel Velocity Saturation, Channel-Length Modulation & CMOS Switching Power

## Learning aims

For three decades, Moore's Law shrank MOSFET gate lengths by roughly $0.7\times$ every two years, carrying transistors from multi-micron planar switches down to sub-20 nm three-dimensional FinFET and gate-all-around channels. Yet as channel length $L$ drops below $\sim 1\ \mu\mathrm{m}$, the ideal long-channel square law of Module 7 breaks down dramatically: lateral electric fields exceed silicon's velocity-saturation ceiling, drain depletion regions shorten effective channel length and lower the source injection barrier (DIBL), and static subthreshold leakage collides head-on with dynamic switching power—ending classical constant-field Dennard scaling. This lesson derives **channel-length modulation** ($r_o \approx 1 / (\lambda_c I_{D0})$), **velocity-saturated linear overdrive scaling**, **DIBL and short-channel threshold roll-off**, and the complete **CMOS dynamic-plus-static power budget** $P_{\mathrm{tot}} = \alpha C_{\mathrm{tot}} V_{DD}^2 f + V_{DD} I_{\mathrm{leak}}$.

## Channel-length modulation, velocity saturation, and short-channel electrostatics

In Module 7, we assumed the pinch-off point stays fixed at $x = L$ for all $V_{DS} \ge V_{GS} - V_{th}$. In reality, excess drain voltage $(V_{DS} - V_{DS,\mathrm{sat}})$ widens the reverse-biased drain depletion region by $\Delta L(V_{DS})$ back toward the source, reducing the intact conducting channel to $L_{\mathrm{eff}} = L - \Delta L$. Because long-channel current scales inversely with effective length ($I_D \propto 1 / (L - \Delta L) \approx (1 / L)(1 + \Delta L / L)$), drain current rises gently with $V_{DS}$ in saturation—**channel-length modulation (CLM)**:

$$
I_D \approx \frac{1}{2}\,k_n\,(V_{GS} - V_{th})^2\,(1 + \lambda_c\,V_{DS}) = I_{D0}\,(1 + \lambda_c\,V_{DS}), \qquad \lambda_c \propto \frac{1}{L}.
$$

Differentiating with respect to $V_{DS}$ defines the small-signal **output conductance** $g_{ds}$ and finite **output resistance** $r_o$ that caps single-transistor analog voltage gain $A_{v0} = -g_m r_o$:

$$
g_{ds} = \frac{\partial I_D}{\partial V_{DS}} = \lambda_c I_{D0}, \qquad r_o = \frac{1}{g_{ds}} \approx \frac{1}{\lambda_c I_{D0}}.
$$

Halving gate length $L$ roughly doubles $\lambda_c$, cutting $r_o$ in half and degrading analog gain unless designers increase $L$ above minimum digital feature size or add cascode shielding.

When lateral electric fields along the channel approach and exceed silicon's critical field $\mathcal{E}_{\mathrm{crit}} = 2 v_{\mathrm{sat}} / \mu_n \approx 1\text{–}3 \times 10^4\ \mathrm{V/cm}$ (which happens easily at $1\ \mathrm{V}$ across a $100\ \mathrm{nm}$ channel: $10^5\ \mathrm{V/cm}$!), carrier drift velocity no longer tracks $\mu_n \mathcal{E}$ linearly and instead saturates at $v_{\mathrm{sat}} \approx 1.0 \times 10^5\ \mathrm{m/s}$ ($1.0 \times 10^7\ \mathrm{cm/s}$). Saturation now occurs early—as soon as electrons near the drain reach $v_{\mathrm{sat}}$, at $V_{DS,\mathrm{sat}} < V_{GS} - V_{th}$—rather than waiting for geometric channel pinch-off!

Simultaneously, two-dimensional electrostatics undermine gate control in short channels:
- **Threshold-voltage roll-off:** Source and drain depletion zones support a growing fraction of the bulk depletion charge beneath the gate, lowering $V_{th}$ as $L$ decreases.
- **Drain-induced barrier lowering (DIBL):** Raising $V_{DS}$ pulls down the source-channel electrostatic energy barrier directly through 2D field coupling ($\Delta V_{th} \approx -\eta_{\mathrm{DIBL}} V_{DS}$, typically $30\text{–}100\ \mathrm{mV/V}$), increasing subthreshold leakage exponentially when a transistor sits off with high $V_{DS}$. Multi-gate FinFET and gate-all-around nanosheet geometries wrap the gate around three or four sides of a thin silicon body solely to restore 1D electrostatic shielding and suppress DIBL.

## Derivation: velocity-saturated current and CMOS dynamic + static switching power

In the strong velocity-saturation limit, mobile electrons at the drain end of a channel of width $W$ travel at fixed speed $v_{\mathrm{sat}}$ with available inversion charge magnitude scaling approximately as $C_{\mathrm{ox}}(V_{GS} - V_{th})$ (in the idealized extreme short-channel bound where $V_{DS,\mathrm{sat}} \ll V_{GS} - V_{th}$):

$$
I_{D,\mathrm{vsat}} \approx W\,C_{\mathrm{ox}}\,v_{\mathrm{sat}}\,(V_{GS} - V_{th}).
$$

Compare this equation carefully against Module 7's long-channel square law $I_D = \frac{1}{2}\mu_n C_{\mathrm{ox}}(W/L)(V_{GS} - V_{th})^2$:
1. Drain current shifts from **quadratic** in $(V_{GS} - V_{th})$ to **linear** in $(V_{GS} - V_{th})$, so transconductance $g_m \approx W C_{\mathrm{ox}} v_{\mathrm{sat}}$ flattens out instead of climbing linearly with overdrive!
2. Explicit $1 / L$ dependence vanishes (meaning shrinking $L$ further helps mainly by shrinking gate capacitance $C_G = W L C_{\mathrm{ox}}$, not by boosting current per unit width indefinitely).

Now derive the energy dissipated by an ideal rail-to-rail CMOS inverter driving a total load capacitance $C_L$ between $0$ and supply voltage $V_{DD}$. During a low-to-high ($0 \to V_{DD}$) output transition, the PMOS pull-up transistor charges $C_L$ from the supply rail, passing total charge $Q = C_L V_{DD}$ through the supply at fixed potential $V_{DD}$:

$$
E_{\mathrm{supply}} = \int_0^\infty V_{DD}\,I_{\mathrm{PMOS}}(t)\,\mathrm{d}t = V_{DD} \int_0^{V_{DD}} C_L\,\mathrm{d}V_{\mathrm{out}} = C_L V_{DD}^2.
$$

Half of this energy, $E_C = \frac{1}{2} C_L V_{DD}^2$, is stored electrostatically on $C_L$; by energy conservation, the remaining half ($\frac{1}{2} C_L V_{DD}^2$) dissipates strictly as Joule heat inside the PMOS channel **completely independent of the PMOS on-resistance**! During the subsequent high-to-low ($V_{DD} \to 0$) transition, the NMOS pull-down discharges $C_L$ to ground, dissipating the stored $\frac{1}{2} C_L V_{DD}^2$ as heat inside the NMOS channel. Thus one complete $0 \to 1 \to 0$ switching cycle dissipates exactly $C_L V_{DD}^2$ joules.

Summing across a chip of total switched capacitance $C_{\mathrm{tot}}$ clocked at frequency $f$ with average per-cycle switching activity factor $\alpha$ (typically $0.05\text{–}0.30$ because only a fraction of logic gates toggle every clock edge) yields **dynamic switching power** $P_{\mathrm{dyn}}$:

$$
P_{\mathrm{dyn}} = \alpha\,C_{\mathrm{tot}}\,V_{DD}^2\,f.
$$

Adding standby **static leakage power** $P_{\mathrm{stat}} = V_{DD} I_{\mathrm{leak}}$ (summed across billions of off-state subthreshold, gate-tunneling, and junction-leakage paths, neglecting small short-circuit crowbar currents during sharp input edges) gives the total CMOS chip power budget:

$$
P_{\mathrm{tot}} = \alpha\,C_{\mathrm{tot}}\,V_{DD}^2\,f + V_{DD}\,I_{\mathrm{leak}}.
$$

This single equation explains the defining architecture shift of 21st-century computing: the **end of Dennard scaling**. Under ideal constant-field Dennard scaling (1974), shrinking dimensions and $V_{DD}$ together by factor $\kappa$ kept power density $P / A$ constant even while clock frequencies soared. Once $V_{DD}$ approached $\sim 1.0\ \mathrm{V}$, Boltzmann's $60\ \mathrm{mV/dec}$ subthreshold ceiling (Module 7) prevented shrinking $V_{th}$ further without triggering catastrophic exponential growth in $I_{\mathrm{leak}}$. Unable to reduce $V_{DD}$ proportionally, power density hit a thermal wall ($\sim 100\ \mathrm{W/cm^2}$), forcing processors to plateau clock speeds and pivot toward multicore parallelism, power gating, and dynamic voltage-frequency scaling (DVFS).

## Fully worked example

Analyze four short-channel and CMOS power metrics on a synthetic $300\ \mathrm{K}$ CMOS technology:

1. **Channel-length modulation output resistance:** A synthetic NMOS amplifier transistor has $I_{D0} = 1.00\ \mathrm{mA} = 1.00 \times 10^{-3}\ \mathrm{A}$ and $\lambda_c = 0.050\ \mathrm{V}^{-1}$. Its small-signal output resistance is:
   $$
   r_o \approx \frac{1}{\lambda_c I_{D0}} = \frac{1}{(0.050)(1.00 \times 10^{-3})} = 20{,}000\ \Omega\ (20.0\ \mathrm{k\Omega}).
   $$
   At higher bias $I_{D0} = 2.00\ \mathrm{mA}$ and shorter gate length with $\lambda_c = 0.080\ \mathrm{V}^{-1}$, $r_o$ falls to $1 / (0.080 \times 0.00200) = 6250\ \Omega$.

2. **Velocity-saturated drain current:** A short-channel NMOS device with width $W = 10.0\ \mu\mathrm{m} = 1.00 \times 10^{-5}\ \mathrm{m}$, oxide capacitance $C_{\mathrm{ox}} = 0.0100\ \mathrm{C/(V\cdot m^2)}$ ($t_{\mathrm{ox}} \approx 3.45\ \mathrm{nm}$), saturation speed $v_{\mathrm{sat}} = 1.00 \times 10^5\ \mathrm{m/s}$, and overdrive $V_{GS} - V_{th} = 0.80\ \mathrm{V}$ delivers idealized velocity-saturated current:
   $$
   I_{D,\mathrm{vsat}} = W C_{\mathrm{ox}} v_{\mathrm{sat}} (V_{GS} - V_{th}) = (1.00 \times 10^{-5})(0.0100)(1.00 \times 10^5)(0.80) = 0.00800\ \mathrm{A} = 8.00\ \mathrm{mA}.
   $$

3. **Dynamic CMOS switching power and voltage scaling:** A synthetic digital processor die has total switched capacitance $C_{\mathrm{tot}} = 50.0\ \mathrm{nF} = 5.00 \times 10^{-8}\ \mathrm{C/V}$, activity factor $\alpha = 0.20$, supply $V_{DD} = 1.20\ \mathrm{V}$, and clock frequency $f = 500\ \mathrm{MHz} = 5.00 \times 10^8\ \mathrm{Hz}$:
   $$
   P_{\mathrm{dyn}}(1.20\ \mathrm{V}) = (0.20)(5.00 \times 10^{-8})(1.20)^2(5.00 \times 10^8) = 7.20\ \mathrm{W}.
   $$
   Lowering supply voltage $25\%$ to $V_{DD} = 0.90\ \mathrm{V}$ at fixed frequency cuts dynamic power by $43.75\%$:
   $$
   P_{\mathrm{dyn}}(0.90\ \mathrm{V}) = 7.20 \left(\frac{0.90}{1.20}\right)^2 = 7.20\,(0.5625) = 4.05\ \mathrm{W}.
   $$

4. **Combined dynamic plus static leakage power:** At $V_{DD} = 1.20\ \mathrm{V}$, total chip standby leakage current is $I_{\mathrm{leak}} = 1.50\ \mathrm{A}$, adding $P_{\mathrm{stat}} = (1.20)(1.50) = 1.80\ \mathrm{W}$ ($20\%$ of total power):
   $$
   P_{\mathrm{tot}} = 7.20 + 1.80 = 9.00\ \mathrm{W}.
   $$

## Regimes and model breakdown

Four phenomena complicate nanoscale CMOS modeling beyond these first-order expressions:

- **Short-circuit (crowbar) switching power:** When slow input transition edges hold both NMOS and PMOS simultaneously above threshold, transient direct rail-to-ground current adds roughly $5\text{–}15\%$ overhead on top of $\alpha C_{\mathrm{tot}} V_{DD}^2 f$.
- **Interconnect RC delay and wire capacitance:** In sub-65 nm nodes, copper wire fringe capacitance and narrow-wire resistivity often dominate both $C_{\mathrm{tot}}$ and signal delay over intrinsic transistor capacitance.
- **Velocity overshoot and quasi-ballistic transport:** At gate lengths under $\sim 20\ \mathrm{nm}$ (comparable to the electron scattering mean free path), electrons can traverse the channel without equilibrating with phonons, briefly exceeding bulk $v_{\mathrm{sat}}$ (governed instead by source thermal injection velocity).
- **Thermal-leakage positive feedback:** Because subthreshold leakage rises exponentially with temperature, inadequate heat sinking can trigger coupled electro-thermal power creep where rising $P_{\mathrm{stat}}$ heats the die further.

All device parameters and CMOS power budgets in this reading are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they remain unreviewed, formative-only, and strictly non-operational, providing zero foundry tape-out sign-off, thermal-packaging qualification, electrical safety certification, or academic credit.
