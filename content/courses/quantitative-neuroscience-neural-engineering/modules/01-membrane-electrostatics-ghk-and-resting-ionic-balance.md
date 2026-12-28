# Membrane Electrostatics, Goldman–Hodgkin–Katz & Resting Ionic Balance

## Learning aims

Every electrical signal in the nervous system—from graded dendritic postsynaptic potentials to fast axonal action potentials and slow extracellular local field potentials—begins with asymmetric ion distributions maintained across a five-nanometer insulating lipid bilayer. Mammalian neurons typically sustain high intracellular potassium ($[\mathrm{K}^+]_i \approx 140\ \mathrm{mM}$ vs. $[\mathrm{K}^+]_o \approx 4\ \mathrm{mM}$), low intracellular sodium ($[\mathrm{Na}^+]_i \approx 12\ \mathrm{mM}$ vs. $[\mathrm{Na}^+]_o \approx 145\ \mathrm{mM}$), low intracellular chloride ($[\mathrm{Cl}^-]_i \approx 8\ \mathrm{mM}$ vs. $[\mathrm{Cl}^-]_o \approx 115\ \mathrm{mM}$), and vanishingly tiny free cytosolic calcium ($[\mathrm{Ca}^{2+}]_i \approx 100\ \mathrm{nM}$ vs. $[\mathrm{Ca}^{2+}]_o \approx 2\ \mathrm{mM}$). Because the hydrophobic hydrocarbon core has a low dielectric constant ($\varepsilon_r \approx 2\text{–}3$), it behaves electrically as a thin parallel-plate capacitor ($C_m \approx 1.0\ \mu\mathrm{F/cm^2} = 0.010\ \mathrm{C/(V\cdot m^2)}$) pierced selectively by transmembrane ion channels and energy-consuming ion pumps.

This opening module develops the electrochemistry and circuit biophysics of the resting neuronal membrane from first principles: electrochemical potential balance and the Nernst equilibrium potential for monovalent and divalent ions, the Goldman–Hodgkin–Katz (GHK) constant-field voltage equation for multi-ion steady states, the equivalent parallel-conductance chord circuit, transmembrane capacitive charge stoichiometry (proving why macroscopic bulk electroneutrality survives rapid voltage swings), and the electrogenic stoichiometry of the $\mathrm{Na}^+/\mathrm{K}^+$-ATPase pump that stabilizes resting gradients against continuous passive leak.

Every ionic concentration, permeability ratio, and numerical benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical neurology or clinical electrophysiology protocols, zero diagnostic EEG or patient-care guidance, zero human neural-implant or surgical specifications, and zero FDA, IRB, or academic credentialing claims.

## Electrochemical equilibrium and the thin-shell capacitive picture

Consider an ion species $X$ carrying valence $z$ ($z = +1$ for $\mathrm{K}^+$ and $\mathrm{Na}^+$, $z = +2$ for $\mathrm{Ca}^{2+}$, $z = -1$ for $\mathrm{Cl}^-$) separated by a selectively permeable plasma membrane at absolute temperature $T$. Two physical forces act simultaneously on $X$: entropic thermal diffusion down its concentration gradient (chemical potential $\mu_X = \mu_X^\circ + R T \ln [X]$) and electrostatic drift driven by the transmembrane voltage $V_m = \phi_{\mathrm{in}} - \phi_{\mathrm{out}}$ (electrical energy per mole $z F \phi$, where $F = 96{,}485.3\ \mathrm{C/mol}$ is the Faraday constant and $R = 8.31446\ \mathrm{J/(mol\cdot K)}$ is the gas constant). Combining both terms yields the molar electrochemical potential:

$$
\tilde{\mu}_X = \mu_X^\circ + R T \ln [X] + z F \phi.
$$

If a membrane is permeable exclusively to $\mathrm{K}^+$, potassium ions diffuse outward from the $140\ \mathrm{mM}$ cytosol into the $4\ \mathrm{mM}$ extracellular space, leaving behind unbalanced negative intracellular protein anions and accumulating a nanometer-thin sheet of excess positive charge along the outer leaflet of the lipid bilayer. That charge separation establishes an inside-negative electric potential $V_m < 0$ that pulls $\mathrm{K}^+$ back inward. Equilibrium arrives when outward diffusive tendency balances inward electrostatic pull exactly ($\tilde{\mu}_{X,\mathrm{in}} = \tilde{\mu}_{X,\mathrm{out}}$).

A common conceptual trap is imagining that establishing $-70\ \mathrm{mV}$ or firing a $+100\ \mathrm{mV}$ action potential measurably depletes intracellular potassium or floods the cytoplasm with sodium. Because lipid bilayers are only $\sim 5\ \mathrm{nm}$ thick, specific membrane capacitance $C_m \approx 0.010\ \mathrm{C/(V\cdot m^2)}$ requires an extraordinarily tiny unbalanced ion count per unit surface area—confined strictly within the $\sim 1\ \mathrm{nm}$ Debye electrostatic screening layer hugging the membrane leaflets! Inside the bulk cytoplasm beyond a few Debye lengths, positive and negative charges remain balanced to better than one part in ten thousand.

## Derivation: Nernst, Goldman–Hodgkin–Katz, parallel conductance & capacitive stoichiometry

### 1. Single-ion Nernst equilibrium potential

Setting $\tilde{\mu}_{X,\mathrm{in}} = \tilde{\mu}_{X,\mathrm{out}}$ immediately isolates the equilibrium reversal potential $E_X = \phi_{\mathrm{in}} - \phi_{\mathrm{out}}$:

$$
R T \ln [X]_i + z F \phi_{\mathrm{in}} = R T \ln [X]_o + z F \phi_{\mathrm{out}} \implies E_X = \frac{R T}{z F} \ln\!\left(\frac{[X]_o}{[X]_i}\right).
$$

At mammalian physiological temperature $T = 310.15\ \mathrm{K}$ ($37.0^\circ\mathrm{C}$), the thermal voltage scale equals $R T / F = 26.726\ \mathrm{mV}$ (and $(R T / F)\ln 10 = 61.539\ \mathrm{mV}$ per decade of concentration ratio for a monovalent ion, or $30.769\ \mathrm{mV}$ per decade for divalent $\mathrm{Ca}^{2+}$). When $V_m = E_X$, net passive current through $X$-selective channels vanishes; when $V_m \neq E_X$, the difference $(V_m - E_X)$ sets the **electrochemical driving force**.

### 2. Multi-ion Goldman–Hodgkin–Katz (GHK) voltage equation

Real neuronal membranes conduct multiple ions simultaneously, so no single ion sits at exact equilibrium; instead, the resting cell settles at a **zero-net-current steady state** ($I_K + I_{Na} + I_{Cl} = 0$) where continuous passive inward $\mathrm{Na}^+$ leak balances continuous passive outward $\mathrm{K}^+$ leak. Solving the one-dimensional Nernst–Planck electrodiffusion equation across a homogeneous membrane thickness $d$ under the Goldman **constant-field approximation** ($d\phi/dx = V_m/d$) gives the steady current density for each monovalent species with permeability $P_X = D_X \beta_X / d$. Imposing zero total ionic current yields the **Goldman–Hodgkin–Katz (GHK) voltage equation**:

$$
V_m = \frac{R T}{F} \ln\!\left(\frac{P_K [\mathrm{K}^+]_o + P_{Na} [\mathrm{Na}^+]_o + P_{Cl} [\mathrm{Cl}^-]_i}{P_K [\mathrm{K}^+]_i + P_{Na} [\mathrm{Na}^+]_i + P_{Cl} [\mathrm{Cl}^-]_o}\right).
$$

Notice the inverted concentration placement for anionic $\mathrm{Cl}^-$ ($z = -1$): $[\mathrm{Cl}^-]_i$ enters the numerator while $[\mathrm{Cl}^-]_o$ enters the denominator! Notice also that multiplying all permeabilities by any constant leaves $V_m$ unchanged—only relative permeability ratios ($P_K : P_{Na} : P_{Cl}$) set resting voltage. In the limiting case $P_{Na} = P_{Cl} = 0$, the GHK expression collapses cleanly back to the single-ion potassium Nernst potential $E_K$.

### 3. Parallel-conductance chord circuit

When individual channel families are modeled as Ohmic chord conductances $g_K, g_{Na}, g_L$ in series with their respective Nernst batteries $E_K, E_{Na}, E_L$, Kirchhoff's current law across the parallel membrane branches states:

$$
C_m \frac{dV_m}{dt} + g_K(V_m - E_K) + g_{Na}(V_m - E_{Na}) + g_L(V_m - E_L) = I_{\mathrm{inj}}.
$$

At resting steady state ($dV_m/dt = 0$, $I_{\mathrm{inj}} = 0$), solving linearly for $V_m$ produces the conductance-weighted average of the reversal potentials:

$$
V_m = \frac{g_K E_K + g_{Na} E_{Na} + g_L E_L}{g_K + g_{Na} + g_L}.
$$

This rational formula is the foundation of equivalent-circuit electrophysiology: whenever a channel population opens (for example, $g_{Na}$ surging $500$-fold during an action potential upstroke), $V_m$ swings rapidly toward that dominant species' reversal potential!

### 4. Capacitive charge transfer & $\mathrm{Na}^+/\mathrm{K}^+$-ATPase balance

For a spherical neuronal soma of radius $r$ (surface area $A = 4\pi r^2$, cytosolic volume $\mathcal{V} = \frac{4}{3}\pi r^3$), shifting voltage by $\Delta V$ requires net transmembrane charge $Q = A C_m \Delta V$, corresponding to $\Delta n = Q / F$ moles of monovalent ions. Comparing $\Delta n$ to total intracellular potassium content $n_{K,\mathrm{tot}} = \mathcal{V}[\mathrm{K}^+]_i$ reveals the fractional bulk concentration shift:

$$
\frac{\Delta [\mathrm{K}^+]_i}{[\mathrm{K}^+]_i} = \frac{3\,C_m\,\Delta V}{r\,F\,[\mathrm{K}^+]_i}.
$$

Over many thousands of spikes—or across continuous resting leak—passive ion fluxes would gradually run down $[\mathrm{Na}^+]_i$ and $[\mathrm{K}^+]_i$ if left unopposed. The membrane-bound **$\mathrm{Na}^+/\mathrm{K}^+$-ATPase** counters leak continuously by exporting $3\ \mathrm{Na}^+$ and importing $2\ \mathrm{K}^+$ per hydrolyzed ATP molecule. Because it exports one net positive elementary charge per cycle, the pump is mildly **electrogenic**, hyperpolarizing $V_m$ by an extra $2\text{–}8\ \mathrm{mV}$ beyond the purely passive GHK steady state while preventing Gibbs–Donnan osmotic swelling caused by impermeable intracellular anionic proteins!

## Fully worked example

Evaluate five benchmark resting-electrostatics calculations at mammalian physiological temperature $T = 310.15\ \mathrm{K}$ ($R T / F = 26.7258\ \mathrm{mV}$):

1. **Potassium Nernst potential under normokalemia ($[\mathrm{K}^+]_o = 4.00\ \mathrm{mM}$) vs. hyperkalemia ($[\mathrm{K}^+]_o = 8.00\ \mathrm{mM}$) with $[\mathrm{K}^+]_i = 140.0\ \mathrm{mM}$:**
   At $4.00\ \mathrm{mM}$ extracellular potassium:
   $$
   E_K = (26.7258\ \mathrm{mV}) \ln\!\left(\frac{4.00}{140.0}\right) = (26.7258)(-3.55535) = -95.02\ \mathrm{mV}.
   $$
   Doubling extracellular potassium to $8.00\ \mathrm{mM}$ shifts $E_K$ positively by $(26.7258)\ln 2 = +18.525\ \mathrm{mV}$ to:
   $$
   E_K(8.00\ \mathrm{mM}) = (26.7258\ \mathrm{mV}) \ln\!\left(\frac{8.00}{140.0}\right) = -76.49\ \mathrm{mV},
   $$
   explaining why modest extracellular $\mathrm{K}^+$ elevation strongly depolarizes resting neurons!

2. **Divalent calcium Nernst potential ($[\mathrm{Ca}^{2+}]_o = 2.00\ \mathrm{mM}$, $[\mathrm{Ca}^{2+}]_i = 0.000100\ \mathrm{mM} = 100\ \mathrm{nM}$, $z = +2$):**
   The concentration ratio is $20{,}000$, and dividing by $z = 2$ halves the thermal voltage prefactor to $13.3629\ \mathrm{mV}$:
   $$
   E_{\mathrm{Ca}} = \frac{26.7258\ \mathrm{mV}}{2} \ln(20{,}000) = (13.3629)(9.90349) = +132.34\ \mathrm{mV}.
   $$
   Even at $+40\ \mathrm{mV}$ spike peaks, $\mathrm{Ca}^{2+}$ still feels an enormous inward electrochemical driving force!

3. **Multi-ion GHK resting voltage ($P_K : P_{Na} : P_{Cl} = 1.00 : 0.040 : 0.450$, $[\mathrm{K}^+]_o = 4.0$, $[\mathrm{K}^+]_i = 140.0$, $[\mathrm{Na}^+]_o = 145.0$, $[\mathrm{Na}^+]_i = 12.0$, $[\mathrm{Cl}^-]_o = 115.0$, $[\mathrm{Cl}^-]_i = 8.0\ \mathrm{mM}$):**
   Evaluate numerator and denominator terms carefully:
   $$
   \text{Num} = (1.00)(4.0) + (0.040)(145.0) + (0.450)(8.0) = 4.00 + 5.80 + 3.60 = 13.40\ \mathrm{mM},
   $$
   $$
   \text{Den} = (1.00)(140.0) + (0.040)(12.0) + (0.450)(115.0) = 140.00 + 0.48 + 51.75 = 192.23\ \mathrm{mM},
   $$
   $$
   V_m = (26.7258\ \mathrm{mV}) \ln\!\left(\frac{13.40}{192.23}\right) = (26.7258)(-2.66341) = -71.18\ \mathrm{mV}.
   $$
   Wait—verify that arithmetic cleanly! $13.40 / 192.23 = 0.0697082$, $\ln(0.0697082) = -2.66344$, times $26.7258 = -71.18\ \mathrm{mV}$! Notice how $P_{Na}/P_K = 0.040$ pulls $V_m$ nearly $24\ \mathrm{mV}$ positive of $E_K = -95.02\ \mathrm{mV}$.

4. **Parallel-conductance chord equilibrium ($g_K = 0.800$, $g_{Na} = 0.050$, $g_L = 0.150$; $E_K = -90.0$, $E_{Na} = +60.0$, $E_L = -60.0\ \mathrm{mV}$):**
   $$
   V_m = \frac{(0.800)(-90.0) + (0.050)(+60.0) + (0.150)(-60.0)}{0.800 + 0.050 + 0.150} = \frac{-72.0 + 3.0 - 9.0}{1.000} = -78.00\ \mathrm{mV}.
   $$

5. **Transmembrane capacitive charge stoichiometry on a $r = 10.0\ \mu\mathrm{m}$ spherical soma ($\Delta V = 100.0\ \mathrm{mV}$, $C_m = 0.0100\ \mathrm{C/(V\cdot m^2)}$):**
   Surface area $A = 4\pi (1.00 \times 10^{-5}\ \mathrm{m})^2 = 1.2566 \times 10^{-9}\ \mathrm{m}^2$, so total transferred charge is:
   $$
   Q = A\,C_m\,\Delta V = (1.2566 \times 10^{-9}\ \mathrm{m}^2)(0.0100\ \mathrm{C/(V\cdot m^2)})(0.100\ \mathrm{V}) = 1.257\ \mathrm{pC},
   $$
   corresponding to only $1.30 \times 10^{-17}\ \mathrm{mol}$ of monovalent ions—less than $0.0022\%$ of the soma's $5.86 \times 10^{-13}\ \mathrm{mol}$ cytosolic potassium pool!

## Regimes and model breakdown

Both the GHK constant-field equation and the Ohmic parallel-conductance model carry clear physical validity limits that neuroengineers must respect:

- **Fixed membrane surface charges & non-constant electric fields:** Negatively charged phospholipid headgroups (phosphatidylserine) and sialic-acid glycoproteins create a Gouy–Chapman surface potential at the bilayer leaflets, shifting local ion concentrations and altering the electric field felt by channel voltage sensors without changing bulk $V_m$—explaining why elevating extracellular $\mathrm{Ca}^{2+}$ screens surface charge and raises spike threshold.
- **Single-file pore saturation & ion-ion interactions:** Narrow selectivity filters (such as the TVGYG carbonyl cage of $\mathrm{K}^+$ channels) conduct multiple ions in single file rather than independent electrodiffusion, causing Michaelis–Menten conductance saturation and voltage-dependent inward rectification (such as $\mathrm{Mg}^{2+}$ block of Kir and NMDA channels) that break constant-field GHK linearity.
- **High surface-to-volume nanostructures:** While a $10\ \mu\mathrm{m}$ soma preserves constant bulk $[\mathrm{K}^+]_i$ across thousands of spikes, a sub-micron dendritic spine head ($r \approx 0.3\ \mu\mathrm{m}$) or thin unmyelinated terminal axon has $30\times$ higher $A/\mathcal{V}$ ratio, allowing rapid bursts to shift local $[\mathrm{Ca}^{2+}]_i$, $[\mathrm{Cl}^-]_i$, and even narrow extracellular cleft $[\mathrm{K}^+]_o$ substantially!
- **Electrogenic pump breakdown during ischemia or aging bioenergetic decline:** Whenever mitochondrial ATP synthesis falters (Module 12), $\mathrm{Na}^+/\mathrm{K}^+$-ATPase activity slows, collapsing ionic gradients and driving anoxic depolarization.

All concentrations, permeability ratios, and circuit benchmarks in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical neurology, diagnostic EEG, or implanted medical device claims.
