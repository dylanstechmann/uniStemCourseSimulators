# PN Junction Built-In Potential, Depletion Width, Peak Field & Junction Capacitance

## Learning aims

Joining a p-type semiconductor region seamlessly to an n-type semiconductor region inside a single crystal forms the PN junction—the foundational building block of rectifiers, solar photovoltaic cells, photodiodes, bipolar transistors, varactor tuners, and the source/drain isolation diodes surrounding every MOSFET on a CMOS chip. Even with zero applied external voltage, steep majority-carrier gradients drive electrons and holes to diffuse across the metallurgical boundary until exposed fixed donor and acceptor ions create a self-limiting **space-charge (depletion) region** whose internal electric field exactly opposes further net diffusion. This lesson solves Poisson's equation under the full-depletion approximation to derive built-in potential $V_{bi}$, reverse-bias depletion width $W$, asymmetric one-sided penetration depths $x_p$ and $x_n$, peak electric field $|\mathcal{E}_{\max}|$, small-signal depletion capacitance $C_j(V_R)$, Mott-Schottky $1/C_j^2$ dopant profiling, and Zener versus avalanche reverse breakdown mechanisms.

## Equilibrium band alignment and built-in potential

Before contact, p-type silicon ($N_a$ acceptors) has its Fermi level near the valence band while n-type silicon ($N_d$ donors) has its Fermi level near the conduction band. Once united inside one crystal at thermal equilibrium, a single spatially flat Fermi level $E_F$ must prevail throughout both regions and across the transition layer. Aligning $E_F$ bends the conduction and valence bands upward on the p-side relative to the n-side by an electrostatic barrier energy $q V_{bi}$, where $V_{bi}$ is the **built-in potential**:

$$
q V_{bi} = (E_{F,n} - E_i) + (E_i - E_{F,p}) = k_B T \ln\!\left(\frac{N_d}{n_i}\right) + k_B T \ln\!\left(\frac{N_a}{n_i}\right) = k_B T \ln\!\left(\frac{N_a N_d}{n_i^2}\right).
$$

Dividing through by elementary charge $q$ gives the standard abrupt-junction built-in potential:

$$
V_{bi} = V_T \ln\!\left(\frac{N_a N_d}{n_i^2}\right).
$$

A crucial conceptual checkpoint protects learners from a famous thermodynamic paradox: connecting an ideal voltmeter across the two metallic ohmic contacts of an unbiased PN junction in thermal equilibrium reads **strictly $0.000\ \mathrm{V}$**, never $+V_{bi}$. Why? Because the metal-to-p-silicon and metal-to-n-silicon contact potentials sum to $-V_{bi}$ around the closed loop—otherwise a passive chunk of doped silicon sitting in the dark would power an external resistor indefinitely in violation of the second law of thermodynamics!

## Derivation: depletion electrostatics, electric field, and junction capacitance

Assume an abrupt metallurgical junction at $x = 0$ with uniform acceptor doping $N_a$ for $x < 0$ and uniform donor doping $N_d$ for $x > 0$. Under the **full-depletion approximation**, mobile carriers are assumed completely swept out of the interval $-x_p < x < x_n$ (leaving pure fixed ionic charge density $\rho(x) = -q N_a$ for $-x_p < x < 0$ and $\rho(x) = +q N_d$ for $0 < x < x_n$) while both outer quasi-neutral regions ($x < -x_p$ and $x > x_n$) remain strictly charge-neutral with zero electric field.

Applying one-dimensional Poisson's equation $\mathrm{d}\mathcal{E} / \mathrm{d}x = \rho(x) / \varepsilon_s$ (with silicon permittivity $\varepsilon_s = 11.7\,\varepsilon_0 = 1.03594 \times 10^{-12}\ \mathrm{C/(V\cdot cm)}$) and enforcing boundary conditions $\mathcal{E}(-x_p) = 0$ and $\mathcal{E}(x_n) = 0$ gives a linear, triangular electric field pointing in the $-x$ direction (from positive donor ions on the n-side toward negative acceptor ions on the p-side):

$$
\mathcal{E}(x) = -\frac{q N_a}{\varepsilon_s}(x + x_p) \quad (-x_p \le x \le 0), \qquad \mathcal{E}(x) = -\frac{q N_d}{\varepsilon_s}(x_n - x) \quad (0 \le x \le x_n).
$$

Continuity of the electric field across $x = 0$ immediately enforces **space-charge neutrality** between depleted negative acceptor sheet charge and depleted positive donor sheet charge, while yielding the peak field magnitude $|\mathcal{E}_{\max}|$:

$$
q N_a x_p = q N_d x_n \implies \frac{x_n}{x_p} = \frac{N_a}{N_d}, \qquad |\mathcal{E}_{\max}| = \frac{q N_a x_p}{\varepsilon_s} = \frac{q N_d x_n}{\varepsilon_s}.
$$

Notice the physical asymmetry embedded in $N_a x_p = N_d x_n$: the depletion zone penetrates deeply into the **lightly doped** side and barely into the **heavily doped** side. In a one-sided $p^+ n$ junction ($N_a \gg N_d$), almost the entire depletion width sits inside the n-region ($x_n \approx W$).

Now integrate $-\mathcal{E}(x)$ across the total depletion width $W = x_p + x_n$ to match the total electrostatic potential drop $V_{\mathrm{tot}} = V_{bi} + V_R$ (where $V_R > 0$ denotes reverse bias, pulling the n-side more positive than the p-side and enlarging the barrier; forward bias corresponds to $V_R = -V_F < 0$). Because the electric field profile is a triangle of base $W$ and height $|\mathcal{E}_{\max}|$, its area gives an instant geometric identity:

$$
V_{bi} + V_R = \frac{1}{2}\,|\mathcal{E}_{\max}|\,W \implies |\mathcal{E}_{\max}| = \frac{2\,(V_{bi} + V_R)}{W}.
$$

Substituting $x_p = W N_d / (N_a + N_d)$ and $x_n = W N_a / (N_a + N_d)$ into $|\mathcal{E}_{\max}| = q N_a x_p / \varepsilon_s$ solves directly for total depletion width $W$:

$$
W(V_R) = \sqrt{\frac{2 \varepsilon_s}{q}\left(\frac{1}{N_a} + \frac{1}{N_d}\right)(V_{bi} + V_R)}.
$$

To find the small-signal **depletion (junction) capacitance** $C_j$, increment reverse bias by $\mathrm{d}V_R$. Adding $\mathrm{d}V_R$ uncovers equal and opposite thin sheets of fixed ionic charge $\mathrm{d}Q = q A N_d\,\mathrm{d}x_n = q A N_a\,\mathrm{d}x_p$ separated by the full depletion span $W$, exactly mimicking a parallel-plate capacitor of plate spacing $W(V_R)$:

$$
C_j(V_R) = \left|\frac{\mathrm{d}Q}{\mathrm{d}V_R}\right| = \frac{A \varepsilon_s}{W(V_R)} = A\sqrt{\frac{q \varepsilon_s}{2(V_{bi} + V_R)}\left(\frac{N_a N_d}{N_a + N_d}\right)}.
$$

Inverting and squaring $C_j(V_R)$ yields the classic **Mott-Schottky $C$–$V$ profiling relation**:

$$
\frac{1}{C_j^2} = \frac{2}{q \varepsilon_s A^2}\left(\frac{1}{N_a} + \frac{1}{N_d}\right)(V_{bi} + V_R).
$$

For a one-sided $p^+ n$ diode ($N_a \gg N_d$), plotting $1 / C_j^2$ against applied reverse bias $V_R$ produces a straight line whose slope directly extracts the unknown lightly doped substrate concentration $N_d$ and whose horizontal intercept gives $-V_{bi}$ without cutting open the wafer!

## Fully worked example

Analyze a synthetic abrupt $300\ \mathrm{K}$ silicon PN junction ($n_i = 1.00 \times 10^{10}\ \mathrm{cm}^{-3}$, $V_T = 0.025852\ \mathrm{V}$, $\varepsilon_s = 1.03594 \times 10^{-12}\ \mathrm{C/(V\cdot cm)}$) with $N_a = 1.00 \times 10^{17}\ \mathrm{cm}^{-3}$, $N_d = 1.00 \times 10^{16}\ \mathrm{cm}^{-3}$, and cross-sectional area $A = 0.0100\ \mathrm{cm}^2$ ($1.00\ \mathrm{mm}^2$) operating under reverse bias $V_R = 4.00\ \mathrm{V}$.

1. **Built-in potential:** Forming the doping product $N_a N_d / n_i^2 = (10^{17})(10^{16}) / 10^{20} = 10^{13}$ gives:
   $$
   V_{bi} = 0.025852 \ln(10^{13}) = (0.025852)(29.9336) = 0.7738\ \mathrm{V}.
   $$
   Raising acceptor doping ten-fold to $1.00 \times 10^{18}\ \mathrm{cm}^{-3}$ adds exactly one thermal decade ($59.53\ \mathrm{mV}$), shifting $V_{bi}$ to $0.8334\ \mathrm{V}$.

2. **Total depletion width and asymmetric penetration:** Using $1/N_a + 1/N_d = 1.00 \times 10^{-17} + 1.00 \times 10^{-16} = 1.10 \times 10^{-16}\ \mathrm{cm}^3$ and total barrier $V_{bi} + V_R = 4.7738\ \mathrm{V}$:
   $$
   W = \sqrt{\frac{2(1.03594 \times 10^{-12})}{1.60218 \times 10^{-19}}\,(1.10 \times 10^{-16})\,(4.7738)} = \sqrt{6.7985 \times 10^{-9}} = 8.245 \times 10^{-5}\ \mathrm{cm} = 0.8245\ \mu\mathrm{m}.
   $$
   Partitioning by space-charge neutrality assigns $90.9\%$ of the depletion span to the lightly doped n-side and only $9.1\%$ to the heavily doped p-side:
   $$
   x_n = W\,\frac{N_a}{N_a + N_d} = 0.8245\left(\frac{10}{11}\right) = 0.7495\ \mu\mathrm{m}, \qquad x_p = 0.8245\left(\frac{1}{11}\right) = 0.0750\ \mu\mathrm{m}.
   $$

3. **Peak junction electric field:** Using the triangular field integral identity with $W = 0.8245 \times 10^{-6}\ \mathrm{m}$:
   $$
   |\mathcal{E}_{\max}| = \frac{2(4.7738\ \mathrm{V})}{0.8245 \times 10^{-6}\ \mathrm{m}} = 1.158 \times 10^7\ \mathrm{V/m} = 11.58\ \mathrm{MV/m}.
   $$
   Since $11.58\ \mathrm{MV/m}$ sits well below silicon's typical avalanche critical field ($\sim 30\text{–}40\ \mathrm{MV/m}$ at $10^{16}\ \mathrm{cm}^{-3}$), this junction remains safely away from reverse breakdown at $V_R = 4.00\ \mathrm{V}$.

4. **Small-signal depletion capacitance:** Converting directly in CGS/cm units:
   $$
   C_j = \frac{A \varepsilon_s}{W} = \frac{(0.0100\ \mathrm{cm}^2)(1.03594 \times 10^{-12}\ \mathrm{C/(V\cdot cm)})}{8.245 \times 10^{-5}\ \mathrm{cm}} = 1.2564 \times 10^{-10}\ \mathrm{C/V} = 125.6\ \mathrm{pC/V}\ (125.6\ \mathrm{pF}).
   $$

## Regimes and model breakdown

Four physical limits bound the abrupt full-depletion model derived here:

- **Debye screening tails:** Real carrier concentrations transition smoothly over a few extrinsic **Debye lengths** $L_D = \sqrt{\varepsilon_s V_T / (q N)}$ rather than as a razor-sharp boxcar step. At $N = 10^{16}\ \mathrm{cm}^{-3}$, $L_D \approx 41\ \mathrm{nm}$ (about $5\%$ of $W$ above), introducing a small $2 V_T$ correction to $1/C_j^2$ intercepts.
- **Graded vs. abrupt junctions:** Deeply diffused junctions behave closer to linearly graded profiles ($N_d - N_a = a x$), where $W \propto (V_{bi} + V_R)^{1/3}$ and $1/C_j^3$ rather than $1/C_j^2$ becomes linear in $V_R$.
- **Forward-bias diffusion capacitance:** Under substantial forward bias, injected minority carriers stored in the quasi-neutral regions create a large **diffusion capacitance** $C_{\mathrm{diff}} = \tau_F I_D / V_T$ that dwarfs depletion capacitance $C_j$.
- **Reverse breakdown (Zener vs. avalanche):** When reverse voltage raises $|\mathcal{E}_{\max}|$ past silicon's critical breakdown field, current surges abruptly. In heavily doped junctions ($N_a, N_d > 10^{18}\ \mathrm{cm}^{-3}$) where $W < 15\ \mathrm{nm}$ and $V_{BR} \lesssim 4\text{–}5\ \mathrm{V}$, electrons tunnel quantum-mechanically directly from the valence band into the conduction band (**Zener breakdown**, negative temperature coefficient). In moderately or lightly doped junctions with wider depletion zones ($V_{BR} \gtrsim 6\ \mathrm{V}$), energetic carriers accelerate over multiple mean free paths and knock free secondary electron-hole pairs by impact ionization (**avalanche breakdown**, positive temperature coefficient because hot phonons shorten mean free paths).

All device parameters and calculations here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning project; they are unreviewed, formative-only, and strictly non-operational, offering zero cleanroom safety authorization, foundry tape-out sign-off, high-voltage electrical safety certification, or academic credit.
