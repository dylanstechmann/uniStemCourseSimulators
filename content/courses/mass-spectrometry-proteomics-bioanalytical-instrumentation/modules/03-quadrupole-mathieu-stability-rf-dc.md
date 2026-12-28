# Quadrupole Mass Filters: Mathieu $(a, q)$ Stability Diagram, RF/DC Scan Line & Transmission Trade-Offs

## Learning aims

The linear quadrupole mass filter is the mechanical workhorse of coupled bioanalytical mass spectrometry, serving simultaneously as an RF-only broadband ion guide, a high-duty-cycle precursor isolation filter ahead of Orbitrap and TOF analyzers, and the $Q_1$/$Q_3$ mass-selective stages of triple-quadrupole targeted quantification. Unlike magnetic sectors or time-of-flight tubes that separate ions by momentum or kinetic velocity, a quadrupole selects ions purely by the boundedness of their transverse trajectories inside a time-varying two-dimensional quadrupolar electric field. In this module we derive the exact Mathieu differential equations governing radial ion stability on the synthetic quadrupole filter `SynQuad-3`, map the first $(a, q)$ stability triangle and its resolving apex ($a = 0.237$, $q = 0.706$), calculate RF amplitude $V$ and DC scan voltage $U$ across $m/z$, determine the RF-only low-mass cutoff ($q_{\max} = 0.908$), quantify axial transit RF cycles $N_{\mathrm{RF}}$, and analyze the fundamental trade-off between mass resolving power and ion transmission.

## Quadrupole electrode geometry and dynamic focusing physics

An ideal linear quadrupole consists of four parallel hyperbolic electrodes arranged symmetrically around the central $z$-axis at inscribed half-distance $r_0$. Opposite rod pairs are wired electrically together and driven by equal and opposite superimposed DC ($U$) and radio-frequency ($V \cos(\Omega t)$, where $\Omega = 2\pi f$) potentials:

$$
\begin{aligned}
\Phi_0(t) &= +(U - V \cos\Omega t) \quad \text{on the } x\text{-rod pair}, \\
-\Phi_0(t) &= -(U - V \cos\Omega t) \quad \text{on the } y\text{-rod pair}.
\end{aligned}
$$

Inside the hyperbolic aperture, solving Laplace's equation $\nabla^2 \Phi = 0$ gives the purely quadratic saddle potential $\Phi(x, y, t) = \Phi_0(t)\,(x^2 - y^2) / r_0^2$. Because the $x$ and $y$ coordinates decouple completely and $\partial \Phi / \partial z = 0$, ions coast along the longitudinal $z$-axis at constant velocity $v_z$ set by their entrance injection energy while experiencing linear restoring or defocusing forces in $x$ and $y$ independently.

Intuitively, the quadrupole functions as two crossed mass filters operating in orthogonal planes:
- In the **$x$-plane** (positive DC bias $+U$ for cations), the DC potential focuses cations toward the axis, whereas rapid RF polarity reversals destabilize light ions that follow the oscillating field too aggressively and strike the rods—forming a **high-pass mass filter** in $x$.
- In the **$y$-plane** (negative DC bias $-U$ for cations), the DC potential pulls cations outward toward the electrodes, whereas alternating RF focusing rescues light-to-medium ions via the time-averaged pseudopotential well while heavy sluggish ions fail to respond quickly enough and drift into the rods—forming a **low-pass mass filter** in $y$.

Only ions whose $m/z$ lies within the narrow overlap window simultaneously stable in both $x$ and $y$ traverse the full rod length $L$ to reach the detector!

## Derivation: Mathieu stability equations, RF/DC apex scan line, RF-only LMCO, and transit cycles

### 1. Reduction of the equations of motion to canonical Mathieu form

Applying Newton's second law $m \ddot{x} = -z e\,\partial \Phi / \partial x$ and $m \ddot{y} = -z e\,\partial \Phi / \partial y$ for an ion of mass $m$ and charge $z e$ gives:

$$
\begin{aligned}
m \frac{d^{2}x}{dt^{2}} + \frac{2 z e}{r_0^{2}}\,(U - V \cos\Omega t)\,x &= 0, \\
m \frac{d^{2}y}{dt^{2}} - \frac{2 z e}{r_0^{2}}\,(U - V \cos\Omega t)\,y &= 0.
\end{aligned}
$$

Introducing the dimensionless time variable $\xi = \Omega t / 2$ (so $d^2/dt^2 = (\Omega^2/4)\,d^2/d\xi^2$) converts both coordinates into the canonical **Mathieu equation** $d^2 u / d\xi^2 + (a_u - 2 q_u \cos 2\xi)\,u = 0$, where $a_x = -a_y = a$ and $q_x = -q_y = q$ are the dimensionless **Mathieu stability parameters**:

$$
\begin{aligned}
a &= \frac{8 z e U}{m r_0^{2} \Omega^{2}}, \qquad q = \frac{4 z e V}{m r_0^{2} \Omega^{2}}.
\end{aligned}
$$

Notice two remarkable consequences: first, stability depends strictly on $m / (z e)$ (mass-to-charge ratio) and NOT on initial radial position or velocity (in an infinite ideal field); second, the ratio $a / q = 2 U / V$ is completely independent of $m/z$! Thus, at any fixed voltage pair $(U, V)$, all ions of every mass lie along a single straight **operating scan line** through the origin of the $(a, q)$ plane with slope $a / q = 2 U / V$, with heavier ions positioned closer to the origin and lighter ions further out.

### 2. First stability apex and RF/DC mass scanning

The primary stability zone where both $x(\xi)$ and $y(\xi)$ remain bounded forms a roughly triangular region bounded below by the $q$-axis ($a = 0$) from $q = 0$ to $q_{\max} = 0.908$, rising to a sharp **apex** at:

$$
\begin{aligned}
(a_{\mathrm{apex}},\ q_{\mathrm{apex}}) &= (0.237,\ 0.706), \qquad \left(\frac{U}{V}\right)_{\mathrm{apex}} = \frac{a_{\mathrm{apex}}}{2 q_{\mathrm{apex}}} = \frac{0.237}{1.412} = 0.16785.
\end{aligned}
$$

To transmit a single target ion $m/z$ cleanly at the tip of the stability triangle, the analyzer sets the RF amplitude $V$ from $q = 0.706$ and ramps $U$ proportionally just slightly below the apex ratio $0.16785\,V$:

$$
\begin{aligned}
V &= \frac{q\,m\,r_0^{2}\,\Omega^{2}}{4 z e}, \qquad U = \frac{a}{2 q}\,V.
\end{aligned}
$$

Sweeping $U$ and $V$ linearly together at fixed ratio $U / V$ scans the transmitted $m/z$ linearly with voltage—a major engineering advantage over quadratic sector or TOF mass scales. Raising $U / V$ closer to the apex narrows the stability slice $\Delta q$ and sharpens mass resolution $R = m / \Delta m$, but simultaneously narrows the acceptance phase-space ellipse, causing **ion transmission to drop sharply** as $\Delta m \to 0$.

### 3. RF-only ion-guide mode and low-mass cutoff (LMCO)

Setting the DC voltage to zero ($U = 0 \implies a = 0$) moves the scan line directly onto the horizontal $q$-axis. Every ion with $0 < q < q_{\max} = 0.908$ remains radially confined by the RF pseudopotential, transforming the quadrupole into a high-transmission broadband **ion guide** or collision cell ($Q_2$). However, any light fragment whose $m/z$ yields $q > 0.908$ is ejected radially, establishing the **low-mass cutoff (LMCO)**:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{\mathrm{LMCO}} &= \frac{4 e V}{0.908\,u\,r_0^{2}\,\Omega^{2}} = \frac{0.706}{0.908}\,\left(\frac{m}{z}\right)_{\mathrm{apex}},
\end{aligned}
$$

where $u = 1.66053907 \times 10^{-27}\ \mathrm{kg}$ converts kilograms to unified atomic mass units.

### 4. Axial transit time and RF oscillation cycle count

Unstable ions near the boundary of the stability triangle grow exponentially in amplitude only after experiencing many RF cycles. An ion of mass $m$ and charge $z e$ entering rods of length $L$ with axial kinetic energy $E_{\mathrm{ax}}$ travels at $v_z = \sqrt{2 E_{\mathrm{ax}} / m}$ and experiences $N_{\mathrm{RF}}$ complete RF cycles:

$$
\begin{aligned}
v_z &= \sqrt{\frac{2 E_{\mathrm{ax}}}{m}}, \qquad N_{\mathrm{RF}} = f\,\frac{L}{v_z}.
\end{aligned}
$$

Empirically and from boundary characteristic-exponent analysis, attainable quadrupole resolving power scales quadratically with transit cycles ($R_{\max} \approx N_{\mathrm{RF}}^2 / h$, with geometric constant $h \approx 15$–$25$). Consequently, injecting ions with excessive axial kinetic energy shortens residence time, slashes $N_{\mathrm{RF}}$, and produces broad low-mass peak tails and degraded resolution.

## Fully worked example

Evaluate the complete RF/DC operating design of the synthetic quadrupole filter `SynQuad-3`, specified by inscribed radius $r_0 = 5.00\ \mathrm{mm} = 0.00500\ \mathrm{m}$, rod length $L = 0.150\ \mathrm{m}$, and RF drive frequency $f = 1.00\ \mathrm{MHz}$ ($\Omega = 2\pi \times 10^6\ \mathrm{rad/s}$, $\Omega^2 = 3.94784 \times 10^{13}\ \mathrm{rad}^2/\mathrm{s}^2$), with $1\ \mathrm{u} = 1.66053907 \times 10^{-27}\ \mathrm{kg}$ and $e = 1.60217663 \times 10^{-19}\ \mathrm{C}$:

1. **Peak RF amplitude $V$ at the apex ($q = 0.706$) for $m/z = 500$ and $800$:**

$$
\begin{aligned}
V(500) &= \frac{0.706 \times (500 \times 1.66053907 \times 10^{-27}) \times (0.00500)^{2} \times 3.94784 \times 10^{13}}{4 \times 1.60217663 \times 10^{-19}} \\
&= \frac{5.78527 \times 10^{-16}}{6.40871 \times 10^{-19}} = 902.72\ \mathrm{V}.
\end{aligned}
$$

   Scanning linearly upward to $m/z = 800$ increases the required peak RF amplitude proportionally by $800 / 500 = 1.60$-fold to $V(800) = 1444.35\ \mathrm{V}$.

2. **Resolving DC scan voltage $U$ at $V = 1000.0\ \mathrm{V}$:**
   Operating right at the apex slope $U / V = 0.237 / (2 \times 0.706) = 0.167847$:

$$
\begin{aligned}
U &= 1000.0 \times \frac{0.237}{2 \times 0.706} = 167.85\ \mathrm{V}.
\end{aligned}
$$

   To maintain unit mass resolution across a full spectrum, the $U / V$ power-supply ratio must remain stable to better than $1$ part in $10^4$!

3. **RF-only low-mass cutoff at $V = 902.72\ \mathrm{V}$:**
   Switching off the DC supply ($U = 0$) while holding $V = 902.72\ \mathrm{V}$ (which previously positioned $m/z = 500$ at $q = 0.706$) sets the low-mass cutoff at $q_{\max} = 0.908$:

$$
\begin{aligned}
\left(\frac{m}{z}\right)_{\mathrm{LMCO}} &= 500.0 \times \frac{0.706}{0.908} = 388.77.
\end{aligned}
$$

   All ions with $m/z > 388.8$ pass stably down the RF-only guide, whereas lighter ions below $m/z = 388.8$ are radially ejected.

4. **Axial transit RF cycle count ($m/z = 400$, $E_{\mathrm{ax}} = 5.00\ \mathrm{eV}$):**
   Converting $E_{\mathrm{ax}} = 5.00\ \mathrm{eV} = 8.01088 \times 10^{-19}\ \mathrm{J}$ for $m = 400 \times 1.66053907 \times 10^{-27} = 6.64216 \times 10^{-25}\ \mathrm{kg}$:

$$
\begin{aligned}
v_z &= \sqrt{\frac{2 \times 8.01088 \times 10^{-19}}{6.64216 \times 10^{-25}}} = 1553.10\ \mathrm{m/s}, \\
N_{\mathrm{RF}} &= \frac{1.00 \times 10^{6} \times 0.150}{1553.10} = 96.58\ \text{RF cycles}.
\end{aligned}
$$

   Nearly $97$ RF oscillations allow unit-resolution mass filtering with clean peak edges; accelerating the same ion to $80\ \mathrm{eV}$ would cut $N_{\mathrm{RF}}$ fourfold to $24$ cycles and severely blur the mass peak.

5. **Resolution versus transmission trade-off at $m/z = 500$:**
   Steepening the scan line $U/V$ toward the apex to shrink peak width from $\Delta m = 1.00\ \mathrm{Da}$ ($R = 500$) down to $\Delta m = 0.25\ \mathrm{Da}$ achieves resolving power $R = 500 / 0.25 = 2000$ at the expense of substantial transmission loss—whereas hyperbolic rods preserve a pure quadrupolar potential without the dodecapole ($r^6$) multipole aberrations introduced by lower-cost cylindrical rods ($r_{\mathrm{rod}} \approx 1.148\,r_0$).

## Regimes, model breakdown and non-clinical scope

Real quadrupole mass filters depart from the idealized infinite hyperbolic Mathieu model across four practical instrumentation regimes:
- **Entrance and exit fringe fields:** At the ends of finite rods, longitudinal electric-field gradients couple $z$-motion to radial defocusing in the $y$-plane while the ion climbs through intermediate $(a, q)$ values; commercial quadrupoles add RF-only pre-filters ("Brubaker lenses") to steer ions safely across the fringe region.
- **Cylindrical-rod multipole aberrations and machining tolerances:** Round rods approximating hyperbolas introduce $6$-th and $10$-th order spatial harmonics that shift the stability boundary slightly and create precursor peak fronting/tailing; micrometer rod-alignment errors degrade high-mass resolution rapidly.
- **Gas-collision damping vs. scattering:** While $10^{-3}$–$10^{-2}\ \mathrm{Pa}$ neutral buffer gas inside an RF-only collision cell ($Q_2$) beneficially cools transverse ion velocities toward the axis (collisional focusing), excessive background pressure inside a resolving quadrupole ($Q_1$ or $Q_3$) scatters stable ions into the rods and degrades peak shape.
- **High-$m/z$ power-supply voltage ceiling:** Because $V \propto (m/z)\,r_0^2\,\Omega^2$, extending mass range above $m/z = 2000$–$4000$ requires either larger RF voltages (risking vacuum arc breakdown) or stepping down RF frequency $f$ at the expense of lower $N_{\mathrm{RF}}$ and coarser resolution.

All operating curves and specifications in `SynQuad-3` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero high-voltage RF amplifier or vacuum-chamber fabrication instructions, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
