# Power Semiconductors (Si MOSFET, SiC, GaN): Conduction $R_{DS(\text{on})}(T_J)$, Overlap Switching Loss & Gate Charge

## Learning aims

Every watt lost inside a switched-mode power converter or robotic motor inverter generates heat that must fight its way through silicon die attach, solder, package tab, thermal interface pad, and aluminum heatsink. Unlike ideal zero-resistance switches assumed in introductory topologies, physical power semiconductors—vertical **silicon MOSFETs**, wide-bandgap **silicon carbide (SiC) MOSFETs**, and lateral **gallium nitride (GaN) HEMTs**—dissipate power through four distinct mechanisms: temperature-dependent ohmic conduction $I_{\mathrm{rms}}^2 R_{DS(\text{on})}(T_J)$, finite-time hard-switched $V$–$I$ overlap $P_{\mathrm{sw}}$, capacitive/reverse-recovery commutation loss ($E_{\mathrm{oss}}$ and $Q_{rr} V_{\mathrm{bus}} f_{\mathrm{sw}}$), and repetitive gate-charging power $Q_g V_{gs} f_{\mathrm{sw}}$.

Selecting the optimal switch for a $48\ \mathrm{V}$ robotic actuator drive versus a $400\ \mathrm{V}$ PFC/LLC bus requires balancing these competing loss components quantitatively across device area, temperature, and switching frequency. This module derives the electro-thermal conduction model $R_{DS(\text{on})}(T_J)$, the triangular hard-switching overlap loss equation, the area-invariant $R_{DS(\text{on})} \times Q_g$ figure of merit, body-diode reverse-recovery loss $P_{rr}$, and the physical material differences separating Si, SiC, and lateral GaN power switches.

## Physical trade-offs across Si MOSFET, SiC MOSFET, and lateral GaN HEMT

A power switch must block high voltage $BV_{DSS}$ in the off-state while presenting tiny on-resistance $R_{DS(\text{on})}$ in the on-state. In a vertical drift-region unipolar switch (Si or SiC MOSFET), blocking voltage $BV$ requires a lightly doped epitaxial drift layer thick enough that peak field stays below the semiconductor's critical avalanche breakdown field $\mathcal{E}_{\mathrm{crit}}$. Solving Poisson's equation across a non-punch-through drift layer yields the fundamental **Baliga unipolar specific on-resistance limit**:

$$
R_{\mathrm{on,sp}} \equiv R_{DS(\text{on})}\,A_{\mathrm{die}} = \frac{4\,BV^2}{\varepsilon_s\,\mu\,\mathcal{E}_{\mathrm{crit}}^3}.
$$

Look closely at the **cubic** dependence on critical breakdown field $\mathcal{E}_{\mathrm{crit}}^3$! Wide-bandgap **silicon carbide** ($E_g = 3.26\ \mathrm{eV}$, $\mathcal{E}_{\mathrm{crit}} \approx 3.0\ \mathrm{MV/cm}$, roughly $10\times$ higher than silicon's $0.3\ \mathrm{MV/cm}$) supports the same $650\text{–}1700\ \mathrm{V}$ blocking rating with a drift layer roughly $10\times$ thinner and $100\times$ more heavily doped than silicon—slashing specific on-resistance and parasitic output/gate charges dramatically while conducting heat through SiC's superior thermal conductivity ($\sim 3\times$ silicon)!

**Gallium nitride (GaN) HEMTs** take an even more radical structural step. Instead of a vertical PN-junction MOSFET, an enhancement-mode GaN-on-Si HEMT forms a high-mobility **two-dimensional electron gas (2DEG)** laterally at an $\mathrm{AlGaN/GaN}$ heterojunction. Because the 2DEG conducts exclusively via majority electrons and has **no vertical PN body diode**, a GaN HEMT exhibits essentially **zero minority-carrier reverse-recovery charge ($Q_{rr} \approx 0$)**—making hard-switched high-frequency half-bridges far cleaner and more efficient than silicon MOSFET bridges. Two important GaN practicalities accompany this advantage:
1. **Tight gate voltage ceiling:** Enhancement-mode GaN gates typically drive at $+5\text{–}6\ \mathrm{V}$ with an absolute maximum near $6\text{–}7\ \mathrm{V}$ (unlike Si MOSFETs at $10\text{–}15\ \mathrm{V}$ or SiC MOSFETs at $+15\text{–}18\ \mathrm{V}$ / $-3\text{–}5\ \mathrm{V}$), demanding precision low-inductance gate drivers.
2. **Self-commutated reverse conduction:** With no PN body diode, how does an off-state GaN HEMT ($V_{GS} \le 0\ \mathrm{V}$) carry freewheeling inductive current during half-bridge dead time? Because the lateral channel is symmetric between drain and source, as soon as the drain node swings negative below gate potential by $V_{th}$ ($V_{GD} = V_{GS} - V_{DS} \ge V_{th}$), the 2DEG channel automatically turns on in reverse with source-to-drain voltage drop $V_{SD} \approx V_{th} + |V_{GS,\mathrm{off}}| + I_D R_{DS(\text{on})}$—often $1.5\text{–}3.0\ \mathrm{V}$ if negative turn-off bias is applied, explaining why dead times in GaN stages must be kept ultra-short!

## Derivation: thermal conduction loss, overlap switching loss, $Q_g$, $Q_{rr}$, and stage efficiency

### 1. Temperature-dependent ohmic conduction loss $P_{\mathrm{cond}}$

In a fully enhanced MOSFET channel and drift region, lattice phonon scattering increases with junction temperature $T_J$, lowering electron mobility and giving $R_{DS(\text{on})}(T_J)$ a **positive temperature coefficient**. Modeling $R_{DS(\text{on})}$ linearly around reference $T_0 = 298.15\ \mathrm{K}$ ($25\ ^\circ\mathrm{C}$) with thermal coefficient $\alpha_R$ (typically $0.004\text{–}0.008\ \mathrm{K}^{-1}$ in Si, slightly gentler in SiC):

$$
R_{DS(\text{on})}(T_J) = R_{\mathrm{on},25}\bigl[1 + \alpha_R (T_J - 298.15)\bigr], \qquad P_{\mathrm{cond}} = I_{\mathrm{rms}}^2\,R_{DS(\text{on})}(T_J).
$$

Note the two-edged consequence of $\alpha_R > 0$: in parallel MOSFET arrays sharing a heatsink, if one die runs hotter, its higher $R_{DS(\text{on})}$ nudges current away toward cooler neighbors (aiding static current sharing); yet in a single thermally stressed switch, rising $T_J$ raises $P_{\mathrm{cond}}$, which raises $T_J$ further—a positive electro-thermal feedback loop that causes thermal runaway whenever $\alpha_R I_{\mathrm{rms}}^2 R_{\mathrm{on},25} R_{\theta JA} \ge 1$!

### 2. Hard-switched triangular $V$–$I$ overlap loss and combined symbolic model

During hard-switched inductive commutation (such as the high-side switch in a CCM buck converter), the freewheeling diode or low-side body diode clamps the switch node to ground until switch current $i_D(t)$ rises fully to $I_{\mathrm{sw}}$ over rise interval $t_{ri}$, after which drain voltage $v_{DS}(t)$ falls from $V_{\mathrm{bus}}$ to zero over voltage-fall interval $t_{fv}$. Integrating the triangular instantaneous power pulse $v_{DS}(t)\,i_D(t)$ over turn-on ($t_{\mathrm{on}} = t_{ri} + t_{fv}$) and symmetrically over turn-off ($t_{\mathrm{off}} = t_{rv} + t_{fi}$) with combined overlap time $t_{\mathrm{sw}} = t_{\mathrm{on}} + t_{\mathrm{off}}$ yields:

$$
P_{\mathrm{sw}} = \frac{1}{2}\,V_{\mathrm{bus}}\,I_{\mathrm{sw}}\,(t_{\mathrm{on}} + t_{\mathrm{off}})\,f_{\mathrm{sw}} = \frac{1}{2}\,V_{\mathrm{bus}}\,I_{\mathrm{sw}}\,t_{\mathrm{sw}}\,f_{\mathrm{sw}}.
$$

Combining ohmic conduction loss and triangular overlap loss yields the core semiconductor dissipation law:

$$
P_{\mathrm{tot}} = I_{\mathrm{rms}}^2\,R_{\mathrm{on}} + \frac{1}{2}\,V_{\mathrm{bus}}\,I_{\mathrm{sw}}\,t_{\mathrm{sw}}\,f_{\mathrm{sw}}.
$$

### 3. Gate-drive charge power, reverse-recovery loss, and $R_{\mathrm{on}} \times Q_g$ FOM

Every cycle, the gate driver pulls total gate charge $Q_g$ from its supply rail $V_{gs}$ to charge the input and Miller capacitances (delivering energy $Q_g V_{gs}$ from the rail, half stored briefly on gate capacitance and half burned in $R_g$, with the stored half also burned in $R_{g,\mathrm{off}}$ during turn-off!), dissipating total gate-loop power:

$$
P_{\mathrm{gate}} = Q_g\,V_{gs}\,f_{\mathrm{sw}}.
$$

Notice that enlarging die area $A_{\mathrm{die}}$ by factor $2$ halves $R_{DS(\text{on})}$ while doubling $Q_g$ and $C_{\mathrm{oss}}$. Multiplying them cancels die area completely, giving the **switching figure of merit** $\mathrm{FOM} = R_{DS(\text{on})} \times Q_g$: a smaller FOM means intrinsically faster switching at the same conduction loss!

In hard-switched silicon half-bridges, turning on the upper MOSFET while the lower MOSFET's PN body diode is conducting forces stored minority-carrier charge $Q_{rr}$ to sweep out of the diode directly across the full bus voltage $V_{\mathrm{bus}}$, adding reverse-recovery loss:

$$
P_{rr} = Q_{rr}\,V_{\mathrm{bus}}\,f_{\mathrm{sw}}.
$$

Finally, summing semiconductor conduction, switching, gate, and magnetic core losses into $P_{\mathrm{loss}}$ defines overall power-stage conversion efficiency:

$$
\eta = 100 \times \frac{P_{\mathrm{out}}}{P_{\mathrm{out}} + P_{\mathrm{loss}}}.
$$

## Fully worked example

Quantify all four semiconductor loss components and overall stage efficiency across five worked checks:

1. **Hot MOSFET conduction loss ($R_{\mathrm{on},25} = 0.0200\ \Omega$, $\alpha_R = 0.0060\ \mathrm{K}^{-1}$, $I_{\mathrm{rms}} = 10.0\ \mathrm{A}$):**
   At $T_J = 398.15\ \mathrm{K}$ ($\Delta T = 100.0\ \mathrm{K}$ above $298.15\ \mathrm{K}$):
   $$
   R_{DS(\text{on})}(398.15\ \mathrm{K}) = 0.0200\bigl[1 + 0.0060(100.0)\bigr] = 0.0320\ \Omega \implies P_{\mathrm{cond}} = (10.0)^2(0.0320) = 3.20\ \mathrm{W}.
   $$
   At a cooler $T_J = 348.15\ \mathrm{K}$ ($\Delta T = 50.0\ \mathrm{K}$), $R_{DS(\text{on})} = 0.0260\ \Omega$ and $P_{\mathrm{cond}} = 2.60\ \mathrm{W}$.

2. **Hard-switched SiC overlap loss ($V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $I_{\mathrm{sw}} = 8.00\ \mathrm{A}$, $t_{\mathrm{sw}} = 0.050\ \mu\mathrm{s}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$):**
   $$
   P_{\mathrm{sw}} = \frac{1}{2}(400.0)(8.00)(0.050 \times 10^{-6})(100{,}000) = 8.00\ \mathrm{W}.
   $$

3. **Gate-drive charge power ($Q_g = 120\ \mathrm{nC}$, $V_{gs} = 12.0\ \mathrm{V}$, $f_{\mathrm{sw}} = 250.0\ \mathrm{kHz}$):**
   $$
   P_{\mathrm{gate}} = (120 \times 10^{-9})(12.0)(250{,}000) = 0.360\ \mathrm{W}.
   $$

4. **Silicon body-diode reverse-recovery loss ($Q_{rr} = 200\ \mathrm{nC}$, $V_{\mathrm{bus}} = 400.0\ \mathrm{V}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$):**
   $$
   P_{rr} = (200 \times 10^{-9})(400.0)(100{,}000) = 8.00\ \mathrm{W},
   $$
   doubling total switching heat compared with a zero-$Q_{rr}$ GaN HEMT at the exact same operating point!

5. **Near-unity GaN synchronous stage efficiency ($P_{\mathrm{out}} = 240.0\ \mathrm{W}$, $P_{\mathrm{cond}} = 1.80\ \mathrm{W}$, $P_{\mathrm{sw}} = 1.20\ \mathrm{W}$, $P_{\mathrm{gate}} = 0.15\ \mathrm{W}$, $P_{\mathrm{core}} = 1.65\ \mathrm{W}$):**
   Total loss is $P_{\mathrm{loss}} = 4.80\ \mathrm{W}$, giving:
   $$
   \eta = 100 \times \frac{240.0}{240.0 + 4.80} = 100 \times \frac{240.0}{244.80} = 98.04\%.
   $$

## Regimes and model breakdown

Three practical nuances separate datasheet estimates from double-pulse test waveforms:
- **Nonlinear $C_{\mathrm{oss}}$ loss ($E_{\mathrm{oss}}$) and capacitive charge sharing:** In hard-switched converters, energy stored in the turning-on MOSFET's own output capacitance ($E_{\mathrm{oss}} = \int_0^{V_{\mathrm{bus}}} v\,C_{\mathrm{oss}}(v)\,dv$) dissipates internally inside its channel at every turn-on, even at zero load current! Because $C_{\mathrm{oss}}(v)$ drops steeply with $V_{DS}$, you must integrate the nonlinear datasheet $E_{\mathrm{oss}}(V_{DS})$ curve rather than using $\frac{1}{2} C_{\mathrm{oss}}(V_{\mathrm{bus}}) V_{\mathrm{bus}}^2$.
- **Dynamic $R_{DS(\text{on})}$ charge trapping in GaN:** Under high-voltage off-state stress, electrons can trap temporarily in GaN buffer layers, briefly elevating on-resistance immediately after turn-on ("dynamic $R_{DS(\text{on})}$"); modern device datasheets specify pulsed hot $R_{DS(\text{on})}$ under switching stress.
- **Parasitic ringing energy:** Layout loop inductance $L_{\mathrm{loop}}$ stores $\frac{1}{2} L_{\mathrm{loop}} I_{\mathrm{sw}}^2$ every turn-off, dumping extra heat into MOSFET avalanche or snubbers and elevating EMI (Lessons 7 and 17).

All semiconductor loss models and worked examples here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
