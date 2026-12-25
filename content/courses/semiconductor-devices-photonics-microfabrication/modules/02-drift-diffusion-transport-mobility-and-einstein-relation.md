# Drift-Diffusion Carrier Transport, Mobility, Sheet Resistance & the Einstein Relation

## Learning aims

Knowing how many electrons and holes inhabit a silicon wafer in thermal equilibrium tells us nothing about signal speed, resistor values, photodiode response time, or transistor drive current until we model how those carriers move. Inside semiconductor devices, mobile charge flows by two simultaneous mechanisms: **drift**, driven by macroscopic electric fields $\mathcal{E}$, and **diffusion**, driven by spatial gradients in carrier concentration $\nabla n$ and $\nabla p$. Remarkably, because both drift resistance and random-walk diffusion stem from the exact same microscopic scattering events against lattice phonons and ionized dopant atoms, their transport coefficients are locked together by the **Einstein relation** $D / \mu = k_B T / q$. This module develops the drift-diffusion equations, connects doping and temperature to mobility via Matthiessen's rule, derives bulk resistivity and planar sheet resistance $R_s$, establishes the zero-current equilibrium balance in graded dopants, and identifies high-field velocity saturation where linear Ohm's law breaks down.

## Microscopic scattering, mobility, and bulk resistivity

Between collisions with vibrating lattice atoms (acoustic and optical phonons) or charged impurity centers, conduction electrons and valence holes accelerate under an applied electric field $\mathcal{E}$ with effective masses $m_c^*$ and $m_v^*$. Averaging velocity over a mean free time $\tau_c$ between momentum-randomizing collisions yields a steady net **drift velocity** proportional to low electric fields:

$$
\mathbf{v}_{dn} = -\mu_n \boldsymbol{\mathcal{E}}, \qquad \mathbf{v}_{dp} = +\mu_p \boldsymbol{\mathcal{E}}, \qquad \mu_n = \frac{q \tau_{cn}}{m_{cn}^*}, \qquad \mu_p = \frac{q \tau_{cp}}{m_{cp}^*}.
$$

Electrons drift opposite to $\boldsymbol{\mathcal{E}}$ because of their negative charge, whereas holes drift parallel to $\boldsymbol{\mathcal{E}}$, yet both produce conventional drift current in the **same** direction as $\boldsymbol{\mathcal{E}}$. In lightly doped $300\ \mathrm{K}$ crystalline silicon, electron mobility ($\mu_n \approx 1350\text{–}1400\ \mathrm{cm^2/(V\cdot s)}$) is nearly three times higher than hole mobility ($\mu_p \approx 450\text{–}480\ \mathrm{cm^2/(V\cdot s)}$), which directly explains why PMOS transistors must be drawn roughly $2\text{–}3\times$ wider than NMOS transistors to match symmetric CMOS switching drive.

When multiple independent scattering mechanisms operate simultaneously, total scattering probability per unit time equals the sum of individual rates ($1 / \tau_{\mathrm{tot}} = \sum_i 1 / \tau_i$), giving **Matthiessen's rule** for combined mobility:

$$
\frac{1}{\mu_{\mathrm{tot}}} = \frac{1}{\mu_{\mathrm{lattice}}(T)} + \frac{1}{\mu_{\mathrm{impurity}}(N_I, T)},
$$

where $N_I = N_d^+ + N_a^-$ is the **total** ionized impurity concentration (notice that compensating donors with acceptors increases $N_I$ even while reducing net carrier density $|N_d - N_a|$). Phonon scattering intensifies with temperature roughly as $\mu_{\mathrm{lattice}} \propto T^{-3/2}$ to $T^{-2.4}$ in silicon, so hot silicon transistors slow down. Ionized-impurity Coulomb deflection strengthens with higher $N_I$ (pulling silicon electron mobility down from $\sim 1350\ \mathrm{cm^2/(V\cdot s)}$ at $10^{14}\ \mathrm{cm}^{-3}$ to $\sim 1250\ \mathrm{cm^2/(V\cdot s)}$ near $10^{16}\ \mathrm{cm}^{-3}$ and below $200\ \mathrm{cm^2/(V\cdot s)}$ at $10^{19}\ \mathrm{cm}^{-3}$) and weakens slightly at higher thermal speeds ($\mu_{\mathrm{impurity}} \propto T^{3/2} / N_I$).

Multiplying electron and hole charges by their densities and drift velocities yields the total low-field drift current density $\mathbf{J}_{\mathrm{drift}}$, electrical conductivity $\sigma$, and bulk resistivity $\rho$:

$$
\mathbf{J}_{\mathrm{drift}} = q\,(n \mu_n + p \mu_p)\,\boldsymbol{\mathcal{E}} = \sigma \boldsymbol{\mathcal{E}}, \qquad \rho = \frac{1}{\sigma} = \frac{1}{q\,(n \mu_n + p \mu_p)}.
$$

In extrinsic n-type silicon ($n \approx N_d \gg p$), minority holes contribute negligibly and $\rho \approx 1 / (q \mu_n N_d)$.

In planar microfabrication, resistors, diffused wells, and polysilicon interconnects are formed as thin uniform (or effectively uniform) layers of junction depth $x_j$ over an insulating oxide or reverse-biased substrate. For a rectangular strip of length $L$, width $W$, and thickness $x_j$, total end-to-end resistance factors cleanly into a process-defined material property—**sheet resistance** $R_s$—multiplied by the dimensionless geometric aspect ratio (number of squares $L / W$):

$$
R = \rho\,\frac{L}{W x_j} = \left(\frac{\rho}{x_j}\right)\frac{L}{W} = R_s\,\frac{L}{W}, \qquad R_s = \frac{\rho}{x_j}.
$$

Although $R_s$ carries physical units of $\Omega$, engineers write $\Omega/\square$ ("ohms per square") to emphasize that any square pattern—whether $1\ \mu\mathrm{m} \times 1\ \mu\mathrm{m}$ or $1\ \mathrm{mm} \times 1\ \mathrm{mm}$—exhibits the exact same side-to-side resistance $R_s$.

## Derivation: total drift-diffusion currents and the Einstein relation

Even in zero electric field, thermal random walks cause carriers to migrate net from high-concentration regions toward low-concentration regions according to Fick's first law. Particle flux is $\mathbf{F}_n = -D_n \nabla n$ for electrons and $\mathbf{F}_p = -D_p \nabla p$ for holes, where $D_n$ and $D_p$ are carrier diffusion coefficients (in $\mathrm{cm^2/s}$). Multiplying particle flux by carrier charge ($-q$ for electrons, $+q$ for holes) introduces a crucial sign difference between electron and hole diffusion currents:

$$
\mathbf{J}_{n,\mathrm{diff}} = (-q)(-D_n \nabla n) = +q D_n \nabla n, \qquad \mathbf{J}_{p,\mathrm{diff}} = (+q)(-D_p \nabla p) = -q D_p \nabla p.
$$

Look carefully at that plus sign for electrons! If electron concentration decreases in the $+x$ direction ($\mathrm{d}n/\mathrm{d}x < 0$), electrons diffuse physically in $+x$, which means negative charge flows in $+x$—so conventional electrical current $J_{n,\mathrm{diff}}$ points in the **$-x$ direction**, opposite to the electron particle flux. Combining drift and diffusion gives the one-dimensional semiconductor transport equations:

$$
J_n(x) = q \mu_n n(x) \mathcal{E}(x) + q D_n \frac{\mathrm{d}n}{\mathrm{d}x}, \qquad J_p(x) = q \mu_p p(x) \mathcal{E}(x) - q D_p \frac{\mathrm{d}p}{\mathrm{d}x}.
$$

Now derive the **Einstein relation** by placing a non-uniformly doped non-degenerate semiconductor in thermal equilibrium with zero external bias. In thermal equilibrium, the Fermi level $E_F$ must be spatially constant everywhere ($\mathrm{d}E_F / \mathrm{d}x = 0$), and detailed balance requires zero net current for each carrier species individually ($J_n(x) = 0$ and $J_p(x) = 0$ point by point). Because electrostatic potential $\psi(x)$ shifts the intrinsic band level as $E_i(x) = E_{i0} - q \psi(x)$ while $\mathcal{E}(x) = -\mathrm{d}\psi / \mathrm{d}x = (1/q)\,\mathrm{d}E_i / \mathrm{d}x$, differentiate the equilibrium Boltzmann density $n_0(x) = n_i \exp((E_F - E_i(x)) / (k_B T))$:

$$
\frac{\mathrm{d}n_0}{\mathrm{d}x} = n_0(x)\left(-\frac{1}{k_B T}\frac{\mathrm{d}E_i}{\mathrm{d}x}\right) = -\frac{q}{k_B T}\,n_0(x)\,\mathcal{E}(x).
$$

Substitute this gradient directly into $J_n(x) = 0$:

$$
0 = q \mu_n n_0(x) \mathcal{E}(x) + q D_n \left(-\frac{q}{k_B T}\,n_0(x)\,\mathcal{E}(x)\right) = q n_0(x)\mathcal{E}(x)\left(\mu_n - \frac{q D_n}{k_B T}\right).
$$

Because $n_0(x) > 0$ and the built-in field $\mathcal{E}(x) \ne 0$ across any dopant gradient, the parenthesis must vanish identically—and repeating the exact same steps for holes yields the universal non-degenerate Einstein relations:

$$
\frac{D_n}{\mu_n} = \frac{D_p}{\mu_p} = \frac{k_B T}{q} = V_T.
$$

At $T = 300\ \mathrm{K}$, thermal voltage is $V_T = 0.025852\ \mathrm{V}$ ($25.85\ \mathrm{mV}$). Even though the Einstein relation was derived from zero-current equilibrium, it remains accurately valid under moderate non-equilibrium bias as long as the carrier energy distribution stays near thermal equilibrium (non-degenerate, low-field transport).

## Fully worked example

Evaluate five coupled transport quantities on synthetic $300\ \mathrm{K}$ crystalline silicon ($V_T = 0.025852\ \mathrm{V}$, $q = 1.60218 \times 10^{-19}\ \mathrm{C}$):

1. **Einstein diffusivity from mobility:** A lightly doped silicon region exhibits electron mobility $\mu_n = 1350\ \mathrm{cm^2/(V\cdot s)}$ and hole mobility $\mu_p = 480\ \mathrm{cm^2/(V\cdot s)}$. Their diffusivities are:
   $$
   D_n = \mu_n V_T = (1350)(0.025852) = 34.90\ \mathrm{cm^2/s}, \qquad D_p = \mu_p V_T = (480)(0.025852) = 12.41\ \mathrm{cm^2/s}.
   $$

2. **Bulk n-type resistivity:** For a uniformly doped wafer with $N_d = 1.00 \times 10^{16}\ \mathrm{cm}^{-3}$ and $\mu_n = 1250\ \mathrm{cm^2/(V\cdot s)}$, neglecting negligible minority holes ($p_0 = 10^4\ \mathrm{cm}^{-3}$):
   $$
   \sigma = q \mu_n N_d = (1.60218 \times 10^{-19})(1250)(1.00 \times 10^{16}) = 2.0027\ \mathrm{S/cm}, \qquad \rho = \frac{1}{\sigma} = 0.4993\ \Omega\cdot\mathrm{cm}.
   $$

3. **Sheet resistance and planar resistor sizing:** A heavily doped diffused resistor layer has $\rho = 0.0200\ \Omega\cdot\mathrm{cm}$ and thickness $x_j = 2.00\ \mu\mathrm{m} = 2.00 \times 10^{-4}\ \mathrm{cm}$. Its sheet resistance is:
   $$
   R_s = \frac{0.0200\ \Omega\cdot\mathrm{cm}}{2.00 \times 10^{-4}\ \mathrm{cm}} = 100.0\ \Omega/\square.
   $$
   Patterning a strip of length $L = 250\ \mu\mathrm{m}$ and width $W = 50\ \mu\mathrm{m}$ spans $L / W = 5$ squares in series, yielding end-to-end resistance $R = 5 \times 100.0 = 500.0\ \Omega$ (excluding metal contact resistance).

4. **Uniform low-field drift current:** Applying $\mathcal{E} = 15.0\ \mathrm{V/cm}$ across silicon of $\rho = 0.500\ \Omega\cdot\mathrm{cm}$ drives drift current density:
   $$
   J_{\mathrm{drift}} = \frac{\mathcal{E}}{\rho} = \frac{15.0\ \mathrm{V/cm}}{0.500\ \Omega\cdot\mathrm{cm}} = 30.0\ \mathrm{A/cm^2}.
   $$

5. **Steady electron diffusion current across a narrow base:** Across a $W_B = 4.00\ \mu\mathrm{m} = 4.00 \times 10^{-4}\ \mathrm{cm}$ quasi-neutral region with $D_n = 25.0\ \mathrm{cm^2/s}$, injected electron concentration drops linearly from $2.00 \times 10^{16}\ \mathrm{cm}^{-3}$ at $x = 0$ to $0$ at $x = 4.00\ \mu\mathrm{m}$ ($\mathrm{d}n/\mathrm{d}x = -5.00 \times 10^{19}\ \mathrm{cm}^{-4}$):
   $$
   J_{n,\mathrm{diff}} = q D_n \frac{\mathrm{d}n}{\mathrm{d}x} = (1.60218 \times 10^{-19})(25.0)(-5.00 \times 10^{19}) = -200.27\ \mathrm{A/cm^2}.
   $$
   The magnitude is $200.27\ \mathrm{A/cm^2}$, directed in $-x$ opposite to the $+x$ physical flow of electrons.

## Regimes and model breakdown

Linear drift-diffusion transport fails in four important regimes encountered in real microdevices:

- **High-field velocity saturation ($\mathcal{E} \gtrsim 10^4\ \mathrm{V/cm}$ in Si):** When carriers gain kinetic energy faster than acoustic phonons can dissipate it, energetic electrons emit high-energy optical phonons, clamping drift velocity near $v_{\mathrm{sat}} \approx 1.0 \times 10^7\ \mathrm{cm/s}$ ($1.0 \times 10^5\ \mathrm{m/s}$). A widely used empirical bridge is $v_d(\mathcal{E}) = \mu_0 \mathcal{E} / (1 + \mathcal{E} / \mathcal{E}_{\mathrm{crit}})$, which controls short-channel MOSFET saturation in Module 8.
- **Surface roughness and vertical-field degradation:** Inside MOSFET inversion channels, electrons press tightly against the $\mathrm{Si/SiO_2}$ interface, suffering atomic-scale interface-roughness scattering that reduces effective channel mobility well below bulk values as gate overdrive climbs.
- **Degenerate and hot-carrier transport:** In heavily doped emitters ($> 10^{19}\ \mathrm{cm}^{-3}$) or sub-50 nm channels where channel length approaches the carrier mean free path, carrier energies depart from a $300\ \mathrm{K}$ Maxwellian distribution, invalidating the simple Einstein ratio $D / \mu = k_B T / q$ and requiring ballistic or Boltzmann-transport modeling.
- **Contact and probe-spread parasitics:** Real four-point probe and planar resistor measurements require careful contact-resistance separation (via transmission-line-model TLM structures, Module 17) rather than assuming ideal zero-resistance ohmic leads.

All parameters and numerical scenarios in this reading are `synthetic-original` teaching models from an AI-assisted personal hobby and learning project; they are unreviewed, formative-only, and strictly non-operational, conferring zero cleanroom safety authorization, foundry tape-out sign-off, electrical/laser safety certification, or academic credit.
