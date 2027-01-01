# p–n junction electrostatics and idealized diode–transistor device physics

**Status:** Original reading in partial Materials Science 0.6.0; unreviewed and formative-only. All dopant densities, permittivities, built-in potentials, saturation currents and transistor currents are synthetic fictional models. This reading explicitly excludes foundry process recipes, reliability qualification, fabrication instructions and operational or device-design claims.

## 1. Equilibrium junction and built-in potential

A **p–n junction** joins a p-type region with ionized acceptor density $N_a$ to an n-type region with ionized donor density $N_d$. In the absence of bias, mobile holes diffuse from the p side into the n side and mobile electrons diffuse from the n side into the p side, leaving behind an uncompensated **depletion region** of negatively charged acceptors on the p side and positively charged donors on the n side. The resulting internal electric field opposes further diffusion and establishes a **built-in potential** $V_{\text{bi}}$ across the junction.

Under the non-degenerate, full-ionization assumptions of this synthetic model, the equilibrium carrier products are $p_p \approx N_a$, $n_n \approx N_d$ and $p_n n_n = n_i^2$. The built-in potential is therefore

$$V_{\text{bi}} = \frac{k_B T}{q}\ln\!\left(\frac{N_a N_d}{n_i^2}\right)$$

For a fictional symmetric junction with $N_a = N_d = 1.0 \times 10^{22}\text{ m}^{-3}$, $n_i = 1.0 \times 10^{16}\text{ m}^{-3}$ and thermal voltage $k_B T/q = 0.025\text{ V}$, the product ratio is $10^{44}/10^{32} = 10^{12}$, so

$$V_{\text{bi}} = 0.025\ln(10^{12}) = 0.025 \times 27.6310\dots = \mathbf{0.6907755\dots\text{ V}}$$

Heavy doping or degeneracy invalidates the Boltzmann approximation and the simple logarithmic formula. The built-in potential is an equilibrium electrostatic barrier, not a measured terminal voltage or an external power source.

## 2. Depletion approximation and the symmetric Poisson solution

The **depletion approximation** assumes that the depletion region is fully depleted of mobile carriers with abrupt boundaries, that the charge density inside is fixed by fully ionized dopants, and that the electric field vanishes outside the depletion edges $-x_p$ and $x_n$. Charge neutrality requires equal uncovered charge per unit area on both sides, so $N_a x_p = N_d x_n$. In one dimension Poisson's equation is

$$\frac{\mathrm{d}^2\phi}{\mathrm{d}x^2} = -\frac{\rho(x)}{\varepsilon_s}, \qquad \rho(x) = \begin{cases} -qN_a, & -x_p < x < 0 \\ +qN_d, & 0 < x < x_n \\ 0, & \text{outside} \end{cases}$$

Integrating once yields a triangular electric-field profile that rises linearly from zero at each edge to its maximum at the metallurgical junction $x = 0$:

$$E_{\max} = \frac{qN_a x_p}{\varepsilon_s} = \frac{qN_d x_n}{\varepsilon_s}$$

Integrating the field once more gives parabolic potential profiles and the total electro-statically supported potential:

$$V_{\text{bi}} = \frac{q}{2\varepsilon_s}\left(N_a x_p^2 + N_d x_n^2\right)$$

For a **symmetric step junction** with $N_a = N_d = N$, the widths are equal, $x_p = x_n = W/2$, where the total depletion width $W$ and its reciprocal relation to peak field are

$$W = 2\sqrt{\frac{\varepsilon_s V_{\text{bi}}}{qN}}, \qquad E_{\max} = \frac{2V_{\text{bi}}}{W}$$

With fictional parameters $\varepsilon_s = 1.0 \times 10^{-10}\text{ F/m}$, $V_{\text{bi}} = 0.80\text{ V}$, $N = 1.0 \times 10^{22}\text{ m}^{-3}$ and $q = 1.602 \times 10^{-19}\text{ C}$, the depletion width is

$$W = 2\sqrt{\frac{1.0 \times 10^{-10} \times 0.80}{1.602 \times 10^{-19} \times 1.0 \times 10^{22}}} = 2\sqrt{4.9938 \times 10^{-14}} = 4.4693 \times 10^{-7}\text{ m} = \mathbf{446.9\text{ nm}}$$

and the peak field is $E_{\max} = 2(0.80)/(4.4693 \times 10^{-7}) \approx 3.58 \times 10^{6}\text{ V/m}$. The small-signal **depletion capacitance per unit area** is the derivative of uncovered charge with respect to voltage, which under the abrupt depletion model reduces to a parallel-plate expression with the depletion width as the plate separation:

$$C' = \frac{\varepsilon_s}{W} = \frac{1}{2}\sqrt{\frac{q\varepsilon_s N}{V_{\text{bi}}}}$$

For the same synthetic junction, $C' = (1.0 \times 10^{-10})/(4.4693 \times 10^{-7}) = \mathbf{2.2375 \times 10^{-4}\text{ F/m}^2}$. Increasing reverse bias widens the depletion region and lowers $C'$; increasing doping narrows $W$ and raises $C'$. The model fails under strong forward injection, graded doping profiles, narrow-junction quantum effects or field-assisted breakdown, all of which lie outside this exercise.

## 3. Ideal diode current–voltage relation and carrier injection

When a forward bias $V$ lowers the electrostatic barrier, minority electrons are injected from the n side into the p side and minority holes from the p side into the n side. In the idealized Shockley diffusion model, the excess minority densities at the depletion edges vary exponentially with $V$, and diffusion to the contacts produces the **ideal diode equation**

$$I(V) = I_0\left[\exp\!\left(\frac{qV}{n k_B T}\right) - 1\right]$$

where $I_0$ is a synthetic reverse saturation current and the ideality factor is $n = 1$ for purely diffusion-dominated ideal recombination. At sufficiently large reverse bias ($qV \ll -k_B T$) the exponential term vanishes and the current saturates near $-I_0$; near zero bias the response is approximately linear; in significant forward bias the current grows exponentially. For a fictional diode with $I_0 = 2.0 \times 10^{-12}\text{ A}$, $n = 1$, $k_B T/q = 0.025\text{ V}$ and $V = 0.50\text{ V}$, the exponent is $0.50/0.025 = 20$, so

$$I = 2.0 \times 10^{-12}\left(e^{20} - 1\right) \approx 2.0 \times 10^{-12} \times 4.85165 \times 10^{8} = \mathbf{9.7033 \times 10^{-4}\text{ A}}$$

At a reverse bias of $-0.20\text{ V}$, the same relation gives $I = 2.0 \times 10^{-12}(e^{-8} - 1) \approx -1.9993 \times 10^{-12}\text{ A}$, essentially the saturation value. Real diodes depart from this idealized curve because of series resistance, generation and recombination in the depletion region, high-level injection, surface leakage, temperature shifts and reverse breakdown. None of those effects, nor any real reliability qualification, is modeled here.

Carrier **injection and recombination** provide the physical picture behind the diode current. Forward bias splits the equilibrium Fermi level into quasi-Fermi levels and injects excess carriers; those carriers diffuse over a characteristic length $L = \sqrt{D\tau}$ and recombine either in the neutral regions or through deep traps inside the depletion region. Recombination inside the depletion region contributes an additional current component whose ideality factor is often near $n = 2$ at low forward bias, so a plot of $\ln I$ versus $V$ can bend below the ideal $n = 1$ line. Diffusion length, lifetime, surface recombination and trap density are separate measurement channels; without them, a single synthetic current value cannot establish carrier lifetimes or device efficiency.

## 4. Transistor current-gain concept

A bipolar junction transistor extends the junction picture to three regions. In the idealized forward-active concept, the emitter injects carriers across a forward-biased junction, a thin base region allows most injected carriers to diffuse to the collector with limited recombination, and the reverse-biased collector collects them. Terminal currents satisfy Kirchhoff's current law,

$$I_E = I_C + I_B$$

where $I_E$, $I_C$ and $I_B$ are emitter, collector and base currents. Two dimensionless gain definitions connect the same physics. The **common-base current gain** is $\alpha = I_C/I_E$, close to but below one when base recombination is small. The **common-emitter current gain** is

$$\beta = \frac{I_C}{I_B} = \frac{\alpha}{1-\alpha}$$

For a fictional transistor with $I_C = 6.0\text{ mA}$ and $I_B = 50\,\mu\text{A} = 0.050\text{ mA}$, the current gain is $\beta = 6.0/0.050 = \mathbf{120}$, the common-base gain is $\alpha = \beta/(1+\beta) = 120/121 = 0.9917$, and $I_E = 6.05\text{ mA}$. A small base current therefore controls a much larger collector current, which is the conceptual basis for amplification and switching. Gain is not a fixed material constant: base width, doping ratios, recombination, temperature, current level and breakdown limits all matter, and no transistor layout, process recipe or reliability qualification is supplied here.

## 5. Quantitative model and boundary comparison

| Quantity | Synthetic relation | Core assumption | Failure or excluded boundary |
| --- | --- | --- | --- |
| Built-in potential | $V_{\text{bi}} = (k_B T/q)\ln(N_a N_d/n_i^2)$ | Non-degenerate, fully ionized abrupt junction | Degenerate doping and bandgap narrowing break the formula |
| Symmetric depletion width | $W = 2\sqrt{\varepsilon_s V_{\text{bi}}/(qN)}$ | Symmetric abrupt step, depletion approximation | Graded junctions, high injection and quantum narrow junctions are omitted |
| Peak junction field | $E_{\max} = 2V_{\text{bi}}/W$ | Triangular field from fixed ionized charge | Impact ionization and breakdown are not predicted |
| Depletion capacitance | $C' = \varepsilon_s/W$ | Small-signal reverse-biased depletion region | Forward injection and series resistance alter the measured capacitance |
| Ideal diode | $I = I_0[\exp(qV/(n k_B T))-1]$, $n=1$ | Diffusion-dominated ideal junction | Series resistance, depletion recombination, breakdown and leakage are omitted |
| Transistor gain | $\beta = I_C/I_B = \alpha/(1-\alpha)$ | Forward-active idealized carrier transport | No layout, process recipe, breakdown, reliability or operational design claim |

## 6. Failure modes, confounders and non-operational boundaries

1. **Confusing built-in potential with terminal voltage:** $V_{\text{bi}}$ is an internal equilibrium barrier; it cannot be read as an external battery voltage, and its synthetic value does not identify a real material system.
2. **Over-applying the depletion approximation:** The abrupt depletion model assumes fixed ionized charge and zero mobile carriers inside the region. Under strong forward bias, high injection or heavy degenerate doping, mobile charge and field-dependent effects invalidate the derived width and capacitance.
3. **Treating the ideal diode as a reliability model:** The ideal exponential omits series resistance, generation–recombination current, high-level injection, temperature coefficients, leakage and breakdown. A synthetic current calculation supplies no reliability qualification, lifetime prediction or safe-operating-area guarantee.
4. **Treating transistor gain as a design recipe:** $\beta = I_C/I_B$ is a bounded current-ratio concept for a stipulated operating point. It supplies no foundry process recipe, doping profile, fabrication instruction, circuit design release or operational device-design claim.
5. **Missing evidence remains unknown:** Dopant profiles, permittivity spectra, carrier lifetimes, recombination centers, breakdown voltages, temperature behavior and reliability data are absent from the synthetic inputs and cannot be inferred from a single junction or gain calculation.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) serve as link-only scope comparators; foundry process recipes, reliability qualification, fabrication instructions, photonic waveguiding and operational device design remain deferred.
