# Fickian Mass Transport, Limiting Current Density & Cottrell Diffusion Transients

## Learning aims

Even an infinitely fast electrocatalyst with a gigantic exchange current density cannot sustain a current faster than ions can physically arrive at the electrode surface. Once reaction demand outpaces ionic transport through the electrolyte boundary layer or inside solid active particles, reactant concentration at the interface plunges toward zero, concentration overpotential diverges, and cell voltage collapses—or worse, unwanted side reactions such as lithium plating or water splitting ignite. This lesson formulates the Nernst-Planck ionic flux balance, derives the steady-state Fickian limiting current density $i_L$ and concentration overpotential $\eta_{\mathrm{conc}}$, introduces Levich rotating-disk convection scaling, and solves the transient planar diffusion problem to obtain the Cottrell current decay and Sand transition time.

## Nernst-Planck transport and supporting electrolytes

In a dilute liquid electrolyte, the molar flux vector $\mathbf{N}_k$ ($\mathrm{mol/(m^2\cdot s)}$) of dissolved species $k$ with diffusivity $D_k$, charge number $z_k$, and concentration $C_k$ is driven by three mechanisms—molecular diffusion down concentration gradients, electromigration in the electric field $-\nabla \phi$, and bulk fluid advection at velocity $\mathbf{v}$:

$$
\mathbf{N}_k = -D_k \nabla C_k - \frac{z_k F}{R T} D_k C_k \nabla \phi + C_k \mathbf{v}.
$$

At an electrode where only one redox species reacts while an excess inert **supporting electrolyte** (for example, $1\ \mathrm{M}$ $\mathrm{KCl}$ or $\mathrm{H_2SO_4}$ supporting $10\ \mathrm{mM}$ electroactive ions) carries almost all bulk ionic conductivity, the transference number of the dilute electroactive species approaches zero. Consequently, the migration term for the reacting species becomes negligible inside the thin unstirred boundary layer adjacent to the electrode, reducing steady-state transport across a stagnant film of thickness $\delta$ to pure one-dimensional Fickian diffusion.

By contrast, in concentrated binary battery electrolytes (such as $\mathrm{LiPF_6}$ in organic carbonates without a supporting salt), the lithium cation carries a significant transference number $t_+ \approx 0.35\text{–}0.45$, so migration assists diffusion and raises the effective steady-state limiting current by the factor $1 / (1 - t_+)$. Recognizing whether a supporting electrolyte is present is therefore a critical first step before applying dilute Fickian formulas.

## Derivation: steady limiting current, concentration overpotential, Cottrell decay, and Sand time

### 1. Steady-state Nernst diffusion layer and concentration overpotential

Consider a planar cathode reducing species $\mathrm{O}$ ($n$ electrons transferred) across a linear Nernst boundary layer of effective thickness $\delta$ separating bulk concentration $C_b$ at $x = \delta$ from surface concentration $C_s$ at $x = 0$. Balancing Faradaic current density $i = n F N_{\mathrm{O}}$ against Fick's first law gives

$$
i = n F D \frac{C_b - C_s}{\delta}.
$$

Current reaches its absolute mass-transport ceiling—the **limiting current density** $i_L$—when the surface concentration is driven completely to zero ($C_s \to 0$):

$$
i_L = \frac{n F D C_b}{\delta} \implies \frac{C_s}{C_b} = 1 - \frac{i}{i_L}.
$$

Substituting the surface-to-bulk activity ratio $C_s / C_b = 1 - i / i_L$ into the Nernst equation isolates the reversible thermodynamic shift caused solely by surface depletion—the **concentration overpotential** $\eta_{\mathrm{conc}}$ (written positive for loss magnitude):

$$
|\eta_{\mathrm{conc}}| = -\frac{R T}{n F} \ln\!\left(\frac{C_s}{C_b}\right) = -\frac{R T}{n F} \ln\!\left(1 - \frac{i}{i_L}\right).
$$

Notice the sharp nonlinear cliff near $i \to i_L$: at $i = 0.50\,i_L$ ($n = 1, 298.15\ \mathrm{K}$), $|\eta_{\mathrm{conc}}| = 17.8\ \mathrm{mV}$; at $0.90\,i_L$, it jumps to $59.2\ \mathrm{mV}$; at $0.99\,i_L$, it doubles to $118.3\ \mathrm{mV}$ and diverges logarithmically to infinity at $i = i_L$. In a rotating-disk electrode (RDE) spinning at angular speed $\omega$ ($\mathrm{rad/s}$), hydrodynamic thinning shrinks the diffusion boundary layer as $\delta \propto \omega^{-1/2}$, yielding the classic Levich scaling $i_L = 0.620\,n F A^{-1} \cdot A\,D^{2/3} \nu^{-1/6} C_b \omega^{1/2} \propto \omega^{1/2}$ (so quadrupling rotation speed doubles $i_L$).

### 2. Planar potential-step transient: Cottrell equation

Now eliminate bulk convection ($\mathbf{v} = 0$) and step the electrode potential instantaneously at $t = 0$ into the mass-transport-limited regime ($C(0, t) = 0$ for $t > 0$) starting from uniform initial concentration $C(x, 0) = C_b$ in a semi-infinite domain $x \ge 0$. Concentration evolves by Fick's second law:

$$
\frac{\partial C}{\partial t} = D \frac{\partial^2 C}{\partial x^2}.
$$

Introducing the Boltzmann similarity variable $\xi = x / (2\sqrt{D t})$ collapses the PDE into an ordinary differential equation whose exact solution is the error function:

$$
C(x, t) = C_b\,\operatorname{erf}\!\left(\frac{x}{2\sqrt{D t}}\right).
$$

Evaluating the surface concentration gradient $\left(\partial C / \partial x\right)_{x = 0} = C_b / \sqrt{\pi D t}$ and multiplying by $n F D$ yields the **Cottrell equation**:

$$
i(t) = n F D \left.\frac{\partial C}{\partial x}\right|_{x=0} = \frac{n F C_b \sqrt{D}}{\sqrt{\pi t}}.
$$

The depletion layer grows diffusively as $\delta(t) = \sqrt{\pi D t}$, so current decays monotonically as $t^{-1/2}$. Plotting $i(t)$ versus $t^{-1/2}$ yields a straight line passing through the origin whose slope directly measures the product $C_b \sqrt{D}$—a workhorse chronoamperometric technique for characterizing novel redox-flow electrolytes and solid-state intercalation diffusivities.

### 3. Constant-current (galvanostatic) depletion: Sand transition time

Conversely, if an operator imposes a fixed constant current density $i$ starting from uniform concentration $C_b$, the surface concentration falls according to $C(0, t) = C_b - \frac{2 i \sqrt{t}}{n F \sqrt{\pi D}}$. Setting $C(0, \tau_{\mathrm{Sand}}) = 0$ gives the **Sand transition time** $\tau_{\mathrm{Sand}}$ at which reactant exhausts at the interface and cell voltage plunges:

$$
\tau_{\mathrm{Sand}} = \frac{\pi D}{4} \left(\frac{n F C_b}{i}\right)^2.
$$

Because $\tau_{\mathrm{Sand}} \propto i^{-2}$, doubling an aggressive fast-charge current cuts the time until electrolyte salt depletion at the separator/anode interface by a factor of four—explaining why dendrite initiation and lithium-plating onset follow Sand-time scaling in high-rate metal anodes!

## Fully worked example

Consider a synthetic aqueous one-electron redox-flow half-cell ($n = 1$) at $T = 298.15\ \mathrm{K}$ containing excess supporting electrolyte, active-species bulk concentration $C_b = 0.100\ \mathrm{M} = 100.0\ \mathrm{mol/m^3}$, and molecular diffusivity $D = 6.00 \times 10^{-10}\ \mathrm{m^2/s}$ ($6.00 \times 10^{-6}\ \mathrm{cm^2/s}$).

1. **Steady-state limiting current density across $\delta = 50.0\ \mu\mathrm{m}$ ($5.00 \times 10^{-5}\ \mathrm{m}$):**
   $$
   i_L = \frac{n F D C_b}{\delta} = \frac{1(96{,}485.33)(6.00 \times 10^{-10})(100.0)}{5.00 \times 10^{-5}} = 115.78\ \mathrm{A/m^2} = 11.58\ \mathrm{mA/cm^2}.
   $$
   If a rotating disk spins four times faster ($\omega_2 = 4\omega_1$), the boundary layer halves to $25.0\ \mu\mathrm{m}$ and $i_L$ doubles to $23.16\ \mathrm{mA/cm^2}$.

2. **Concentration overpotential at $90\%$ of limiting current ($i = 10.42\ \mathrm{mA/cm^2}$):**
   $$
   |\eta_{\mathrm{conc}}| = -\frac{R T}{n F}\ln(1 - 0.90) = -(0.025693)\ln(0.10) = 0.05916\ \mathrm{V} = 59.16\ \mathrm{mV}.
   $$
   Pushing just $9\%$ higher to $i = 0.99\,i_L$ doubles the mass-transport penalty to $118.32\ \mathrm{mV}$, underscoring why flow batteries operate well below $i_L$ using stoichiometric excess flow.

3. **Cottrell planar step current at $t = 4.00\ \mathrm{s}$ (quiescent cell):**
   $$
   i(4.00\ \mathrm{s}) = \frac{1(96{,}485.33)(100.0)\sqrt{6.00 \times 10^{-10}}}{\sqrt{\pi \times 4.00}} = \frac{236.34}{3.5449} = 66.67\ \mathrm{A/m^2} = 6.67\ \mathrm{mA/cm^2}.
   $$
   The diffusion-layer thickness at $4.00\ \mathrm{s}$ has already grown to $\delta(4.00\ \mathrm{s}) = \sqrt{\pi(6.00 \times 10^{-10})(4.00)} = 86.8\ \mu\mathrm{m}$.

4. **Sand transition time under constant current $i = 200.0\ \mathrm{A/m^2}$ ($20.0\ \mathrm{mA/cm^2}$):**
   $$
   \tau_{\mathrm{Sand}} = \frac{\pi(6.00 \times 10^{-10})}{4}\left(\frac{1 \times 96{,}485.33 \times 100.0}{200.0}\right)^2 = (4.7124 \times 10^{-10})(48{,}242.7)^2 = 1.097\ \mathrm{s}.
   $$
   Halving the applied current to $100.0\ \mathrm{A/m^2}$ quadruples $\tau_{\mathrm{Sand}}$ to $4.387\ \mathrm{s}$.

## Regimes and model breakdown

Both the Cottrell and Sand equations assume strictly one-dimensional semi-infinite planar diffusion in a completely quiescent fluid with constant diffusivity and negligible double-layer charging. At very short times ($t \lesssim 5 R_s C_{\mathrm{dl}}$, often milliseconds), capacitive charging of the electrical double layer overwhelms the Faradaic $t^{-1/2}$ spike. At long times ($t \gtrsim 10\text{–}30\ \mathrm{s}$ in bulk liquid cells), density gradients created by surface depletion trigger natural buoyancy convection, causing the current to level off at a steady convective plateau rather than decaying indefinitely to zero. Inside finite-radius spherical intercalation particles ($r_p \sim 0.1\text{–}10\ \mu\mathrm{m}$) or thin porous separators ($L_s \sim 20\ \mu\mathrm{m}$), semi-infinite diffusion breaks down once the diffusion wave hits the particle center or opposite boundary ($t \sim r_p^2 / D_s$), transitioning into bounded finite-space diffusion. Finally, in concentrated binary salts without supporting electrolyte, full concentrated-solution Newman transport theory—accounting for variable transference numbers, thermodynamic dark-activity factors, and volume-averaged convection—replaces dilute Fickian laws. All scenarios above are synthetic-original educational models and are not operational electrochemical-plant design specifications.
