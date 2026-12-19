# Electronic band structure and semiconductor carrier statistics

**Status:** Original reading in partial Materials Science 0.2.0; unreviewed and formative-only. All bandgaps, mobilities, doping levels and carrier concentrations are synthetic fictional models. They are not semiconductor foundry recipes, device specifications or material approvals.

## Energy bands and bandgap classification

When isolated atoms assemble into a periodic crystal, discrete atomic orbitals overlap and split into continuous allowed energy bands separated by forbidden energy gaps. At $T = 0\text{ K}$, the highest occupied band in a non-metal is the **valence band** (top edge $E_v$), and the next higher empty band is the **conduction band** (bottom edge $E_c$), separated by the bandgap $E_g = E_c - E_v$.

Band topology cleanly separates idealized electrical classes at low temperature. Metals exhibit either a partially filled band or overlapping valence and conduction bands, providing abundant unoccupied states infinitesimally close to occupied states. Insulators possess a completely filled valence band separated from an empty conduction band by a wide bandgap (typically $E_g \gtrsim 4\text{ eV}$), leaving negligible thermal excitation at room temperature. Semiconductors possess an intermediate bandgap (roughly $0.1\text{–}3.5\text{ eV}$), allowing thermally or optically excited carriers and intentional impurity doping to modulate electrical conductivity across many orders of magnitude. Bandgap alone, however, never determines whether a solid can be fabricated into a reliable device; defects, grain boundaries, contact resistance and thermal stability remain separate evidence channels.

## Fermi–Dirac occupancy and intrinsic carriers

Electrons obey Fermi–Dirac statistics. In thermal equilibrium at absolute temperature $T$, the probability that an allowed quantum state at energy $E$ is occupied by an electron is:

$$f(E) = \frac{1}{1 + \exp\!\left(\frac{E - E_F}{k_B T}\right)}$$

where $E_F$ is the Fermi level (electrochemical potential of electrons) and $k_B = 8.6173 \times 10^{-5}\text{ eV/K}$ is Boltzmann's constant (so $k_B T \approx 0.02585\text{ eV}$ near $300\text{ K}$). At $E = E_F$, $f(E_F) = 0.50$. When $E - E_F \gg k_B T$, $f(E)$ decays exponentially toward the Maxwell–Boltzmann tail $\exp(-(E - E_F)/(k_B T))$. For a fictional state at $E - E_F = 0.10\text{ eV}$ when $k_B T = 0.025\text{ eV}$, the exponent is $0.10 / 0.025 = 4.0$, giving exact Fermi–Dirac occupancy:

$$f(E) = \frac{1}{1 + e^4} = \frac{1}{1 + 54.59815\dots} = \mathbf{0.0179862\dots}$$

Using the Boltzmann approximation $e^{-4} = 0.018316$ overestimates the Fermi–Dirac occupancy by nearly $2\%$, and the discrepancy grows sharply as $E$ approaches $E_F$.

In an undoped (**intrinsic**) non-degenerate semiconductor, every electron excited to the conduction band leaves behind one positively charged hole in the valence band, so $n = p = n_i$. Integrating the effective density of states $N_c$ and $N_v$ with the Fermi–Dirac tail yields the intrinsic carrier concentration and the law of mass action:

$$n_i = \sqrt{N_c N_v}\,\exp\!\left(-\frac{E_g}{2 k_B T}\right), \qquad n p = n_i^2$$

Notice the factor of $2$ in the denominator of the exponent: raising an electron across $E_g$ creates two mobile carriers ($n$ and $p$), so $E_F$ sits near mid-gap and the thermal activation scale per carrier is $E_g / 2$.

## Extrinsic doping and drift conductivity

Adding controlled substitutional impurities (**donors** $N_d$ in an n-type semiconductor or **acceptors** $N_a$ in a p-type semiconductor) decouples carrier density from intrinsic thermal generation across an intermediate extrinsic plateau. When donors are fully ionized and $N_d \gg n_i$ (with negligible compensating acceptors $N_a = 0$), charge neutrality $n + N_a^- = p + N_d^+$ reduces to $n \approx N_d$. By the mass-action law $np = n_i^2$, the minority hole concentration is suppressed inversely with $N_d$:

$$p = \frac{n_i^2}{N_d}$$

Consider a fictional n-type semiconductor with $n_i = 1.5 \times 10^{16}\text{ m}^{-3}$ and fully ionized donor density $N_d = 3.0 \times 10^{22}\text{ m}^{-3}$. Since $N_d \gg n_i$, majority electron concentration is $n \approx 3.0 \times 10^{22}\text{ m}^{-3}$ and minority hole concentration is:

$$p = \frac{(1.5 \times 10^{16})^2}{3.0 \times 10^{22}} = \frac{2.25 \times 10^{32}}{3.0 \times 10^{22}} = \mathbf{7.5 \times 10^{9}\text{ m}^{-3}}$$

Under a weak uniform electric field, carriers drift at average velocities proportional to field via their mobilities $\mu_n$ and $\mu_p$. Total electrical conductivity $\sigma$ sums both carrier channels weighted by elementary charge $q = 1.602 \times 10^{-19}\text{ C}$:

$$\sigma = q(n\mu_n + p\mu_p), \qquad \rho = \frac{1}{\sigma}$$

For a fictional doped specimen with $n = 2.0 \times 10^{22}\text{ m}^{-3}$, $\mu_n = 0.12\text{ m}^2/(\text{V}\cdot\text{s})$, $p = 5.0 \times 10^{9}\text{ m}^{-3}$ and $\mu_p = 0.04\text{ m}^2/(\text{V}\cdot\text{s})$, the electron term is $2.0 \times 10^{22} \times 0.12 = 2.4 \times 10^{21}\text{ (V}\cdot\text{m}\cdot\text{s})^{-1}$, while the minority hole contribution ($2.0 \times 10^8$) is twelve orders of magnitude smaller, giving $\sigma = 1.602 \times 10^{-19} \times 2.4 \times 10^{21} = \mathbf{384.48\text{ S/m}}$.

## Temperature regimes and competing limits

Extrinsic conductivity does not rise monotonically with temperature. At very low temperatures (**freeze-out**), thermal energy $k_B T$ is too small to ionize donors or acceptors, so $n$ drops precipitously. Across the **extrinsic saturation** window, $n \approx N_d$ stays nearly flat while phonon scattering lowers mobility $\mu_n(T)$, causing $\sigma(T)$ to decrease slightly with increasing temperature—an opposite sign to the intrinsic regime! Only at high temperatures does $n_i(T)$ overtake $N_d$, driving exponential conductivity growth and destroying extrinsic doping control.

Measured bulk conductivity alone cannot separate carrier density from mobility or distinguish intentional dopants from electrically active defects. Independent Hall-effect measurements, temperature-dependent sweeps, and defect-characterization records are required; missing carrier-mobility or ionization evidence remains unknown.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) serve as link-only scope comparators for electronic band structure and carrier transport. No source content, semiconductor fabrication recipe, instrument setting or device qualification is included.
