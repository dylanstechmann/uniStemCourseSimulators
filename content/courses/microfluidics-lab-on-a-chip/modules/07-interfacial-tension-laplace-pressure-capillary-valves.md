# Interfacial Tension, Young-Laplace Pressure & Capillary Burst Valves

## Learning aims

At the micrometer scale, Bond numbers fall below $10^{-3}$ and interfacial tension turns passive channel geometry into active fluidic actuators. A sharp hydrophobic constriction or sudden geometric expansion can hold back kilopascals of liquid pressure without a single moving part—forming a **capillary burst valve** used across centrifugal lab-on-a-disc platforms and paper-based diagnostics. Conversely, unintended air bubbles pinned in corners generate kilopascal Laplace backpressures that stall syringe pumps and destroy cultured cell monolayers. This module derives Young's contact-angle balance, the Young-Laplace pressure equation for circular and rectangular channels, Washburn spontaneous wicking, and capillary burst-valve thresholds.

## Surface tension, wetting, and Young's equation

Molecules at a liquid-gas or liquid-liquid interface experience an unbalanced cohesive pull toward the bulk phase, producing an excess free energy per unit interfacial area $\gamma$ ($\mathrm{J/m^2} = \mathrm{N/m}$). For clean water in air at $20\ ^\circ\mathrm{C}$, $\gamma \approx 0.072\ \mathrm{N/m}$; adding surfactant typically drops $\gamma$ to $0.020\text{–}0.035\ \mathrm{N/m}$.

Where a liquid-vapor interface meets a flat, rigid, chemically homogeneous solid surface at equilibrium, balancing horizontal interfacial tensions at the three-phase contact line yields **Young's equation**:

$$
\gamma_{SV} - \gamma_{SL} = \gamma_{LV} \cos\theta,
$$

where $\theta$ is the static contact angle measured through the liquid phase.
- **Hydrophilic surface** ($\theta < 90^\circ$, $\cos\theta > 0$): e.g., oxygen-plasma-treated glass ($\theta \approx 10^\circ\text{–}25^\circ$) or freshly plasma-oxidized PDMS; liquid wets the wall spontaneously.
- **Hydrophobic surface** ($\theta > 90^\circ$, $\cos\theta < 0$): e.g., native cured PDMS ($\theta \approx 105^\circ\text{–}112^\circ$) or fluoropolymer-coated channels ($\theta \approx 115^\circ\text{–}120^\circ$); liquid resists entry unless forced by positive pressure.

On real microfabricated walls, surface roughness and chemical heterogeneity introduce **contact-angle hysteresis**: an advancing meniscus exhibits a larger advancing angle $\theta_a$, while a receding meniscus exhibits a smaller receding angle $\theta_r < \theta_a$.

## Derivation: Young-Laplace pressure, Washburn wicking, and capillary burst valves

### 1. Young-Laplace pressure jump across curved menisci

Consider displacing a curved fluid interface with principal radii of curvature $R_1$ and $R_2$ by an infinitesimal normal distance $\delta n$. Balancing pressure-volume work $\Delta P_L \, dA \, \delta n$ against the change in interfacial energy $\gamma \, \delta(dA) = \gamma (1/R_1 + 1/R_2) dA \, \delta n$ yields the **Young-Laplace equation**:

$$
\Delta P_L = P_{\mathrm{concave}} - P_{\mathrm{convex}} = \gamma \left(\frac{1}{R_1} + \frac{1}{R_2}\right).
$$

For a circular capillary of radius $r$ with contact angle $\theta$, both principal radii equal $R_1 = R_2 = r / \cos\theta$ (positive when meniscus is concave into the gas phase for $\theta < 90^\circ$). The capillary driving pressure pulling liquid into the channel is

$$
\Delta P_{\mathrm{cap,circ}} = \frac{2\gamma \cos\theta}{r}.
$$

For a rectangular microchannel of width $w$ and height $h$ with uniform wall contact angle $\theta$, the two orthogonal cross-sectional curvatures are $1/R_h = 2\cos\theta / h$ and $1/R_w = 2\cos\theta / w$, giving

$$
\Delta P_{\mathrm{cap,rect}} = 2\gamma \cos\theta \left(\frac{1}{h} + \frac{1}{w}\right).
$$

If the top, bottom, and side walls have distinct materials (for instance, hydrophilic glass floor $\theta_b$, hydrophobic PDMS roof $\theta_t$, and PDMS sidewalls $\theta_s$—the classic hybrid PDMS-glass chip!), the capillary pressure generalizes to

$$
\Delta P_{\mathrm{cap,hybrid}} = \gamma \left(\frac{\cos\theta_t + \cos\theta_b}{h} + \frac{2\cos\theta_s}{w}\right).
$$

### 2. Spontaneous capillary imbibition (Washburn's law)

When a hydrophilic capillary ($\theta < 90^\circ$) contacts a zero-pressure reservoir, the constant capillary driving pressure $\Delta P_{\mathrm{cap}} = 2\gamma\cos\theta / r$ balances Hagen-Poiseuille viscous resistance over the time-varying wetted length $L(t)$:

$$
Q = \pi r^2 \frac{dL}{dt} = \frac{\Delta P_{\mathrm{cap}}}{R_h(L)} = \frac{\pi r^4}{8\mu L}\left(\frac{2\gamma\cos\theta}{r}\right) \implies L\frac{dL}{dt} = \frac{\gamma r \cos\theta}{4\mu}.
$$

Integrating from $L(0) = 0$ produces the **Washburn square-root filling law**:

$$
L(t) = \sqrt{\frac{\gamma r \cos\theta}{2\mu}\,t}.
$$

Because resistance grows linearly with $L(t)$ while driving pressure stays constant, capillary filling slows continuously as $dL/dt \propto t^{-1/2}$.

### 3. Passive capillary burst valves

A hydrophobic constriction (where $\theta_a > 90^\circ$, so $\cos\theta_a < 0$) creates a negative capillary pressure that pins the advancing meniscus until the applied upstream pressure exceeds the **burst threshold**:

$$
\Delta P_{\mathrm{burst,hydrophobic}} = -2\gamma\cos\theta_a\left(\frac{1}{h} + \frac{1}{w}\right) > 0.
$$

Remarkably, even a *hydrophilic* channel ($\theta_a < 90^\circ$) acts as a capillary stop valve at a sudden geometric expansion with wall opening angle $\beta$! As the meniscus reaches the sharp corner, the contact line pins while the liquid-air interface bulges until its angle relative to the expanding wall reaches $\theta_a$, which corresponds to an effective angle $\theta_{\mathrm{eff}} = \min(\theta_a + \beta, 180^\circ)$ relative to the original channel axis. For a rectangular expansion in width by angle $\beta$ (with constant height $h$):

$$
\Delta P_{\mathrm{burst,geom}} = -2\gamma\left(\frac{\cos\theta_a}{h} + \frac{\cos(\min(\theta_a + \beta, 180^\circ))}{w}\right).
$$

If the hydrophobic term $-\cos(\theta_a + \beta)/w$ outweighs any hydrophilic pull $\cos\theta_a / h$, fluid stops passively until external pressure or centrifugal rotation exceeds $\Delta P_{\mathrm{burst}}$.

## Fully worked example

Design and evaluate two synthetic capillary elements using aqueous buffer ($\gamma = 0.072\ \mathrm{N/m}$, $\mu = 1.00 \times 10^{-3}\ \mathrm{Pa\cdot s}$):

1. **Hydrophobic PDMS capillary burst valve:** Consider a rectangular restriction of width $w = 80\ \mu\mathrm{m}$ and height $h = 40\ \mu\mathrm{m}$ with advancing contact angle $\theta_a = 110^\circ$ ($\cos 110^\circ = -0.3420$).
   $$
   \Delta P_{\mathrm{burst}} = -2(0.072)(-0.3420)\left(\frac{1}{4.0 \times 10^{-5}} + \frac{1}{8.0 \times 10^{-5}}\right)
   $$
   $$
   \Delta P_{\mathrm{burst}} = 0.04925 \times (25{,}000 + 12{,}500) = 1846.9\ \mathrm{Pa}.
   $$
   The valve holds back fluid reliably below $1.85\ \mathrm{kPa}$ ($1847\ \mathrm{Pa}$) and bursts smoothly once the upstream manifold rises above $1847\ \mathrm{Pa}$.

2. **Hydrophilic Washburn wicking in a circular glass microcapillary:** Radius $r = 25\ \mu\mathrm{m}$, $\theta = 30^\circ$ ($\cos 30^\circ = 0.8660$). The capillary driving pressure is
   $$
   \Delta P_{\mathrm{cap}} = \frac{2(0.072)(0.8660)}{2.5 \times 10^{-5}} = 4988.3\ \mathrm{Pa}.
   $$
   How long does it take to wick $L = 20\ \mathrm{mm} = 0.020\ \mathrm{m}$? Inverting Washburn's law:
   $$
   t = \frac{2\mu L^2}{\gamma r \cos\theta} = \frac{2(1.00 \times 10^{-3})(0.020)^2}{(0.072)(2.5 \times 10^{-5})(0.8660)} = \frac{8.0 \times 10^{-7}}{1.5588 \times 10^{-6}} = 0.513\ \mathrm{s}.
   $$

3. **Bubble pinning diagnostic:** An air bubble trapped across a $40\ \mu\mathrm{m} \times 80\ \mu\mathrm{m}$ channel with hysteresis $\theta_a = 105^\circ$ ($\cos\theta_a = -0.2588$) and $\theta_r = 60^\circ$ ($\cos\theta_r = +0.5000$) resists mobilization with net Laplace pinning barrier $\Delta P_{\mathrm{pin}} = 2\gamma(\cos\theta_r - \cos\theta_a)(1/h + 1/w) = 2(0.072)(0.7588)(37{,}500) = 4098\ \mathrm{Pa}$—more than twice the entire operating pressure of a typical organ-on-a-chip!

## Regimes and model breakdown

Ideal Young-Laplace and Washburn models assume quasi-static constant contact angles, atomically sharp valve corners, and negligible inertial or dynamic-wetting effects. In practice, (i) **rounded lithographic or 3D-printed corners** substantially lower geometric burst pressures below sharp-edge theory; (ii) **dynamic contact angle** increases with advancing meniscus speed according to the Hoffman-Voinov-Tanner relation as $Ca$ grows; (iii) **protein adsorption and surfactants** drift $\gamma$ and $\theta$ over time, causing plasma-treated PDMS to recover hydrophobicity within hours; and (iv) **corner-filament (Concus-Finn) wetting** allows liquid to creep ahead along sharp rectangular corners whenever $\theta < 45^\circ$, bypassing stop valves prematurely. All capillary designs here are synthetic instructional examples and not certified diagnostic device valves.
