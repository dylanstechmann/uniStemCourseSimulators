# CNC Milling & Turning Kinematics: Feed, Speed, MRR & Spindle Power Budgets

## Learning aims

Translating a CAD part into reliable CNC toolpaths requires coupling three physical budgets simultaneously: tool-workpiece kinematics (surface speed, spindle RPM, flute chip load, and table feed rate), spindle motor power and torque limits across the speed range, and static elastic deflection of the cantilevered cutting tool. Selecting a conservative feed that looks safe on paper can actually rub the tool edge below minimum uncut chip thickness and cause rapid thermal wear, while selecting an aggressive depth of cut with a slender long-stickout end mill can stay well below spindle power limits yet bend the cutter by tens of micrometers and ruin perpendicularity. This lesson derives exact CNC milling and turning kinematics, net cutting and gross spindle power equations, radial chip thinning corrections, and cantilever end-mill deflection limits.

## Milling and turning kinematics and material removal rate

In both turning (rotating workpiece of diameter $D$) and milling (rotating cutter of diameter $D$), metallurgical thermal limits at the tool-chip interface are governed primarily by **surface cutting speed** $V_c$ (conventionally specified in $\mathrm{m/min}$). Relating circumferential speed to rotational frequency $N$ (in revolutions per minute, $\mathrm{min}^{-1}$) and angular velocity $\omega$ (in $\mathrm{rad/s}$) gives

$$
N = \frac{1000\, V_c}{\pi D}, \qquad \omega = \frac{2\pi N}{60} = \frac{2 V_c}{60\,(D/1000)},
$$

where $D$ is entered in $\mathrm{mm}$ and $V_c$ in $\mathrm{m/min}$. For a multi-flute end mill with $z$ cutting teeth and programmed **feed per tooth (chip load)** $f_z$ (in $\mathrm{mm/tooth}$), the linear **table feed rate** $v_f$ (in $\mathrm{mm/min}$) is

$$
v_f = N\, z\, f_z.
$$

When the end mill engages the workpiece with **radial width of cut** $w$ (also denoted $a_e$, in $\mathrm{mm}$) and **axial depth of cut** $d$ (also denoted $a_p$, in $\mathrm{mm}$), the **volumetric material removal rate** ($\mathrm{MRR}$) equals the swept cross-sectional area multiplied by table feed:

$$
\mathrm{MRR}_{\mathrm{mill}} = w\, d\, v_f.
$$

With $w$ and $d$ in $\mathrm{mm}$ and $v_f$ in $\mathrm{mm/min}$, the product yields $\mathrm{mm^3/min}$; dividing by $1000$ converts directly to $\mathrm{cm^3/min}$, and dividing by $60$ gives $\mathrm{mm^3/s}$. In single-point **CNC turning** at axial feed $f$ ($\mathrm{mm/rev}$) and radial depth of cut $d$ ($\mathrm{mm}$) with mean cutting diameter $D$, the linear tool feed velocity is $v_f = N f$ and the material removal rate simplifies cleanly (for $d \ll D$) to

$$
\mathrm{MRR}_{\mathrm{turn}} = \pi D N\, d\, f = 1000\, V_c\, d\, f \quad (\mathrm{mm^3/min}) = V_c\, d\, f \quad (\mathrm{cm^3/min}),
$$

where $V_c$ is in $\mathrm{m/min}$ and $d, f$ are in $\mathrm{mm}$.

## Spindle power, torque budgets, and radial chip thinning

Linking cutting kinematics back to the specific cutting energy $u_c$ introduced in Module 2 directly predicts **net cutting power** $P_c$ and **gross spindle motor power** $P_m$ (accounting for drivetrain belt, bearing, and gearbox mechanical efficiency $\eta_m \in (0, 1]$):

$$
P_c = u_c \cdot \mathrm{MRR}, \qquad P_m = \frac{P_c}{\eta_m}.
$$

Unit hygiene is critical here. Because $1\ \mathrm{MPa} = 10^6\ \mathrm{J/m^3} = 1\ \mathrm{J/cm^3}$, multiplying $u_c$ in $\mathrm{MPa}$ by $\mathrm{MRR}$ in $\mathrm{cm^3/min}$ produces $\mathrm{J/min}$; dividing by $60\ \mathrm{s/min}$ gives exact watts:

$$
P_c\,[\mathrm{W}] = \frac{u_c\,[\mathrm{MPa}] \cdot \mathrm{MRR}\,[\mathrm{cm^3/min}]}{60}.
$$

Typical handbook teaching values for sharp tooling span $u_c \approx 700\text{ to }800\ \mathrm{MPa}$ for 6061-T6 aluminum, $1600\text{ to }2200\ \mathrm{MPa}$ for low-carbon steels, and $2600\text{ to }3400\ \mathrm{MPa}$ for austenitic stainless steels and titanium alloys (increasing $25\%\text{ to }50\%$ as flank wear accumulates). Checking power alone is insufficient on high-speed desktop and benchtop CNC spindles: electric spindles are **torque-limited** below their base speed and **power-limited** above it. The average **spindle cutting torque** $T_s$ and mean **tangential cutting force** $F_t$ at the cutter periphery are

$$
T_s = \frac{P_c}{\omega} = \frac{60\, P_c}{2\pi N}, \qquad F_t = \frac{2 T_s}{D/1000} = \frac{60\, P_c}{V_c}.
$$

Notice that $F_t = 60 P_c / V_c$ holds in exact newtons whenever $P_c$ is in $\mathrm{W}$ and $V_c$ is in $\mathrm{m/min}$ (since $V_c / 60$ is in $\mathrm{m/s}$).

In peripheral milling, the instantaneous uncut chip thickness varies around the arc of cutter engagement. Whenever radial engagement falls below half the cutter diameter ($w < D/2$), the tooth exits the cut before reaching the full programmed feed per tooth $f_z$, reducing the maximum uncut chip thickness $h_{\mathrm{max}}$ according to the **radial chip thinning** relation:

$$
h_{\mathrm{max}} = 2 f_z \sqrt{\frac{w}{D}\left(1 - \frac{w}{D}\right)} \qquad (w \le D/2).
$$

For shallow high-speed adaptive toolpaths ($w = 0.10 D$), $\sqrt{0.10 \times 0.90} = 0.300$, so $h_{\mathrm{max}} = 0.60 f_z$—a $40\%$ reduction! Unless the programmer increases $f_z$ by the inverse chip-thinning factor $1 / [2\sqrt{(w/D)(1 - w/D)}]$, the edge rubs rather than shears cleanly, accelerating flank wear and work-hardening stainless steels.

## Derivation: cantilever end-mill deflection and stickout scaling

Even when spindle power and torque remain comfortably within machine ratings, cutting forces push the end mill laterally away from the machined wall, producing tapered walls, undersized slots, and oversized bosses. Model a solid carbide end mill protruding a stickout length $L_o$ from a rigid collet chuck as a circular cantilever beam loaded near its tip by the radial cutting force component $F_r$ (typically $F_r \approx 0.4 F_t\text{ to }0.6 F_t$ for sharp helical cutters; we adopt $F_r = 0.50 F_t$ as our synthetic baseline). Because helical flutes remove roughly $40\%\text{ to }50\%$ of the nominal cross-sectional area, the bending second moment of area is governed by an **effective core diameter** $D_{\mathrm{eff}} \approx 0.80 D$:

$$
I_{\mathrm{eff}} = \frac{\pi D_{\mathrm{eff}}^4}{64}.
$$

From Euler-Bernoulli cantilever beam theory with tip point load $F_r$ and tool Young's modulus $E_{\mathrm{tool}}$ (approximately $600\ \mathrm{GPa}$ for tungsten carbide versus $210\ \mathrm{GPa}$ for high-speed steel):

$$
\delta_{\mathrm{tool}} = \frac{F_r L_o^3}{3 E_{\mathrm{tool}} I_{\mathrm{eff}}} = \frac{64\, F_r L_o^3}{3 \pi E_{\mathrm{tool}} D_{\mathrm{eff}}^4}.
$$

Look closely at the geometric exponents: tool deflection scales with the **cube of stickout length** ($L_o^3$) and the **inverse fourth power of cutter diameter** ($D^{-4}$)! Switching from a $10\ \mathrm{mm}$ end mill to a $5\ \mathrm{mm}$ end mill at identical stickout and radial force multiplies bending deflection by $2^4 = 16$, and pulling the cutter out twice as far from the collet multiplies deflection by $2^3 = 8$. Substituting carbide ($600\ \mathrm{GPa}$) for high-speed steel ($210\ \mathrm{GPa}$) cuts deflection nearly by a factor of three for identical geometry—which is why precision shops clamp the shortest, largest-diameter carbide tool that clears internal corner radii.

## Fully worked example

Evaluate synthetic CNC peripheral milling run **C1** in 6061-T6 aluminum ($u_c = 720.0\ \mathrm{MPa}$) using a 3-flute solid carbide end mill ($D = 10.0\ \mathrm{mm}$, $z = 3$, stickout $L_o = 25.0\ \mathrm{mm}$, $E_{\mathrm{tool}} = 600.0\ \mathrm{GPa}$, $D_{\mathrm{eff}} = 0.80 D = 8.00\ \mathrm{mm}$) on a spindle with mechanical efficiency $\eta_m = 0.80$. Programmed cut parameters are $V_c = 220.0\ \mathrm{m/min}$, $f_z = 0.050\ \mathrm{mm/tooth}$, radial width $w = 4.00\ \mathrm{mm}$, and axial depth $d = 3.00\ \mathrm{mm}$.

1. **Spindle speed, table feed, and volumetric MRR:**
   $$
   N = \frac{1000(220.0)}{\pi(10.0)} = 7002.8\ \mathrm{min}^{-1}, \qquad v_f = 7002.8 \times 3 \times 0.050 = 1050.4\ \mathrm{mm/min}.
   $$
   $$
   \mathrm{MRR} = w\, d\, v_f = 4.00 \times 3.00 \times 1050.4 = 12{,}605\ \mathrm{mm^3/min} = 12.61\ \mathrm{cm^3/min}.
   $$

2. **Cutting power, gross spindle power, torque, and cutting forces:**
   $$
   P_c = \frac{720.0 \times 12.605}{60} = 151.3\ \mathrm{W}, \qquad P_m = \frac{151.3}{0.80} = 189.1\ \mathrm{W}.
   $$
   Spindle torque and peripheral forces are
   $$
   T_s = \frac{60(151.3)}{2\pi(7002.8)} = 0.206\ \mathrm{N\cdot m}, \qquad F_t = \frac{60(151.3)}{220.0} = 41.25\ \mathrm{N}, \qquad F_r = 0.50 F_t = 20.63\ \mathrm{N}.
   $$

3. **Radial chip thinning and static cantilever deflection:**
   Since $w / D = 4.0 / 10.0 = 0.40$, the maximum uncut chip thickness is $h_{\mathrm{max}} = 2(0.050)\sqrt{0.40(0.60)} = 0.0490\ \mathrm{mm}$ (only $2.0\%$ below nominal $f_z$). Converting $E_{\mathrm{tool}} = 600{,}000\ \mathrm{MPa}$ so lengths remain in $\mathrm{mm}$ and forces in $\mathrm{N}$:
   $$
   \delta_{\mathrm{tool}} = \frac{64(20.63)(25.0)^3}{3\pi(600{,}000)(8.00)^4} = 0.000890\ \mathrm{mm} = 0.89\ \mu\mathrm{m}.
   $$
   Now inspect stickout sensitivity: if the operator extends the exact same tool to $L_o = 50.0\ \mathrm{mm}$ to reach a deep pocket floor, deflection jumps $8\times$ to $7.11\ \mu\mathrm{m}$—still holding identical power ($189.1\ \mathrm{W}$), demonstrating why power gauges never detect elastic wall taper.

## Regimes and model breakdown

Average specific-energy power estimates smooth over periodic tooth impacts in interrupted milling. At low radial engagement ($w/D < 0.25$) with few flutes, instantaneous peak force during single-tooth entry can exceed the cycle-averaged $F_t$ by $2\times\text{ to }3\times$, driving transient deflection spikes and edge chipping. Moreover, static cantilever bending neglects **collet-holder compliance**, spindle-bearing tilting compliance, and dynamic **regenerative chatter** (analyzed in Module 12), which amplifies vibrations violently once axial depth exceeds the stability lobe limit. Finally, dry or flood-coolant evacuation limits govern deep-slot aluminum cutting: chip re-cutting inside unvented slots rapidly welds aluminum into the flutes regardless of nominal spindle horsepower. All cutting calculations here are synthetic educational models and do not authorize CNC machine operation, CAM post-processing, or production release.
