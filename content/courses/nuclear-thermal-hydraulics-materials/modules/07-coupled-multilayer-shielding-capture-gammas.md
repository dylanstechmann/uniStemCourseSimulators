# Coupled Multi-Layer Shielding: Removal-Diffusion Neutrons and Secondary Capture Gammas

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Multi-Layer Fast-Neutron Removal and Hydrogenous Moderation

Attenuating fission neutrons and primary gamma rays simultaneously pairs two complementary material classes. High-density metals (steel, tungsten) inelastically scatter MeV fission neutrons below $1\text{ MeV}$ and strongly absorb photons, but transfer negligible kinetic energy elastically below their inelastic threshold ($\sim 0.85\text{ MeV}$ for ${}^{56}\text{Fe}$). Hydrogenous layers (borated water, polyethylene, concrete) rapidly thermalize sub-MeV neutrons via elastic collisions on ${}^1\text{H}$ down to $0.025\text{ eV}$ where absorption is strong.

Because thermal neutron capture itself emits penetrating **secondary capture gamma rays**—notably $2.223\text{ MeV}$ photons from ${}^1\text{H}(n,\gamma){}^2\text{H}$ and cascades up to $7.6\text{ MeV}$ from ${}^{56}\text{Fe}(n,\gamma){}^{57}\text{Fe}$—neutron shielding and photon shielding are tightly coupled. Doping hydrogenous layers with ${}^{10}\text{B}$ diverts thermal captures into ${}^{10}\text{B}(n,\alpha){}^7\text{Li}$ ($\sigma_a \approx 3840\text{ b}$), which emits only a soft, easily absorbed $0.478\text{ MeV}$ photon ($94\%$ branch), sharply cutting outer-shield gamma source strength.

## 2. First-Principles Derivation

### 2.1 Two-Layer Fast-Neutron Removal Attenuation and Thermal Diffusion Coupling

Consider a collimated planar fast-neutron flux $\phi_{f,0}$ incident normally at $x = 0$ on a two-layer composite slab consisting of an inner metallic layer of thickness $t_1$ ($0 \le x \le t_1$) backed by a hydrogenous moderator of thickness $t_2$ ($t_1 \le x \le t_1 + t_2$). In the **Albert–Welton removal cross-section** model, every inelastic or large-angle elastic collision inside the metal that redirects a MeV neutron out of the penetrating forward beam counts as permanent removal provided sufficient downstream hydrogen ($\gtrsim 60\text{ g/cm}^2$ water equivalent) thermalizes and captures the scattered neutron before it can re-enter the fast beam. Writing piecewise first-order attenuation $\frac{d\phi_f}{dx} = -\Sigma_R(x)\,\phi_f(x)$ and integrating continuously across the interface $x = t_1$ gives:

$$\phi_f(t_1) = \phi_{f,0}\,e^{-\Sigma_{R,1} t_1}, \qquad \phi_f(t_1 + t_2) = \phi_{f,0}\,\exp\!\left[-\left(\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2\right)\right].$$

Here the macroscopic removal cross section $\Sigma_R$ is strictly smaller than the total fast cross section $\Sigma_t$ ($\Sigma_R \approx 0.6\text{–}0.75\,\Sigma_t$ for heavy nuclei, following empirical mass scaling $\Sigma_R / \rho \approx 0.206\,A^{-1/3} Z^{-0.29}\text{ cm}^2/\text{g}$) because small-angle forward elastic scattering leaves fast neutrons penetrating the shield.

Every fast neutron removed at depth $x$ becomes a slowing-down source feeding the thermal neutron flux $\phi_{\text{th}}(x)$. Under one-speed thermal diffusion with diffusion coefficient $D_{\text{th}}$ and macroscopic thermal absorption cross section $\Sigma_{a,\text{th}}$ (thermal diffusion length $L_{\text{th}} = \sqrt{D_{\text{th}} / \Sigma_{a,\text{th}}}$), steady-state thermal balance inside a homogeneous hydrogenous slab obeys:

$$-D_{\text{th}}\frac{d^2\phi_{\text{th}}}{dx^2} + \Sigma_{a,\text{th}}\phi_{\text{th}} = \Sigma_R \phi_{f,0}\,e^{-\Sigma_R x}.$$

Seeking a particular solution $\phi_{\text{th},p}(x) = C_p\,e^{-\Sigma_R x}$ and substituting into the ODE gives $(-D_{\text{th}}\Sigma_R^2 + \Sigma_{a,\text{th}})C_p = \Sigma_R \phi_{f,0}$. Factoring out $D_{\text{th}} = \Sigma_{a,\text{th}} L_{\text{th}}^2$ yields the complete general solution:

$$\phi_{\text{th}}(x) = \frac{\Sigma_R \phi_{f,0}}{D_{\text{th}}\left(L_{\text{th}}^{-2} - \Sigma_R^2\right)}\,e^{-\Sigma_R x} + A_1\,e^{-x/L_{\text{th}}} + A_2\,e^{+x/L_{\text{th}}}.$$

In water ($L_{\text{th}} \approx 2.8\text{ cm}$, $\Sigma_R \approx 0.10\text{ cm}^{-1} \implies L_{\text{th}}^{-1} \approx 0.36\text{ cm}^{-1} > \Sigma_R$), the homogeneous transient $A_1 e^{-x/L_{\text{th}}}$ decays far more rapidly than the fast removal tail. Deep inside a thick shield ($x \gg L_{\text{th}}$), **thermal neutron flux decays at the fast-neutron removal rate** ($\phi_{\text{th}}(x) \propto e^{-\Sigma_R x}$) rather than its own short thermal diffusion length—explaining why fast-neutron penetration governs deep-shield capture-gamma sources.

### 2.2 Volumetric Capture-Gamma Source and Analytical 1D Slab Self-Absorption Integration

Thermal captures across a shield slab $[0, t]$ generate an isotropic volumetric secondary photon source $S_\gamma(x) = \chi_\gamma \Sigma_c \phi_{\text{th}}(x)$ ($\text{photons/(cm}^3\cdot\text{s)}$), where $\Sigma_c$ is the macroscopic $(n,\gamma)$ capture cross section and $\chi_\gamma$ is the photon multiplicity per capture. Consider an exponentially distributed source $S_\gamma(x) = S_0 e^{-\kappa x}$ inside a slab of linear gamma attenuation coefficient $\mu$ ($\text{cm}^{-1}$) and effective scalar buildup factor $B_{\text{cap}}$ accounting for Compton-scattered photons reaching the exit face $x = t$.

Each differential slice $dx$ at depth $x$ emits $S_\gamma(x)\,dx$ photons per unit area that traverse remaining thickness $(t - x)$ before emerging at $x = t$ with attenuation factor $B_{\text{cap}}\,e^{-\mu(t - x)}$. Integrating across the entire slab $[0, t]$ yields the exact 1D slab self-absorption integral:

$$\phi_{\gamma,\text{cap}}(t) = \int_0^t S_0 e^{-\kappa x}\,B_{\text{cap}}\,e^{-\mu(t - x)}\,dx = B_{\text{cap}} S_0 e^{-\mu t}\int_0^t e^{(\mu - \kappa) x}\,dx = B_{\text{cap}} S_0\,\frac{e^{-\kappa t} - e^{-\mu t}}{\mu - \kappa}.$$

Checking three limiting cases confirms both dimensional and physical consistency:
1. **Uniform volumetric source ($\kappa \to 0$):** Setting $\kappa = 0$ immediately recovers the classical homogeneous-slab self-absorption formula:
   $$\phi_{\gamma,\text{cap}}(t) = \frac{S_0 B_{\text{cap}}}{\mu}\left(1 - e^{-\mu t}\right).$$
   For optically thick slabs ($\mu t \gg 1$), $\phi_{\gamma,\text{cap}} \to S_0 B_{\text{cap}} / \mu$ saturates completely because photons born deeper than $\sim 3/\mu$ from the exit face are self-absorbed before escaping.
2. **Matched attenuation ($\kappa \to \mu$):** Applying L'Hôpital's rule as $\kappa \to \mu$ gives $\phi_{\gamma,\text{cap}}(t) = B_{\text{cap}} S_0\,t\,e^{-\mu t}$, peaking at slab thickness $t = 1/\mu$.
3. **Strong neutron attenuation ($\kappa \gg \mu$):** $\phi_{\gamma,\text{cap}} \approx \frac{B_{\text{cap}} S_0}{\kappa} e^{-\mu t}$, behaving like a front-surface gamma source attenuated through the remaining slab.

### 2.3 Why Layer Ordering (High-$Z$ vs. Hydrogenous) Changes Secondary Gamma Dose

Suppose a composite shield contains a low-$Z$ hydrogenous layer ($t_L, \mu_L$) and a high-$Z$ metallic armor layer ($t_H, \mu_H$). For *uncollided* primary photons, exponential transmission $e^{-(\mu_L t_L + \mu_H t_H)}$ commutes identically regardless of order. However, total exit gamma flux and secondary dose break commutation for two coupled analytical reasons:

- **Capture-gamma birth location:** Placing hydrogenous water *outside* steel generates $2.223\text{ MeV}$ hydrogen capture photons right next to the outer exit ($t - x \to 0$) with low $\mu_L$, allowing them to escape with minimal attenuation. Placing borated hydrogenous moderator *inside* high-$Z$ outer armor attenuates both residual water capture gammas and inner-wall steel gammas by an extra factor $e^{-\mu_H t_H}$!
- **Broder/Kalos two-layer Compton buildup asymmetry:** In a low-$Z$ layer, Compton scattering dominates over photoelectric absorption, creating a soft scattered photon spectrum (high buildup $B_L$). Putting high-$Z$ armor *outside* the low-$Z$ layer photoelectrically absorbs those low-energy scattered photons ($\mu_{\text{pe}} \propto Z^{4\text{–}5}/E^3$), yielding strictly lower composite buildup $B_{\text{eff}}(L \to H) < B_{\text{eff}}(H \to L)$ (approximately $B_{\text{eff}} \approx B_H(\mu_L t_L + \mu_H t_H)$ when high-$Z$ is outermost). Conversely, placing an inner thermal-shield steel baffle ahead of the moderator still remains valuable for inelastic fast-neutron energy reduction and thermal heating protection—motivating three-layer **metal / borated-moderator / outer high-$Z$ armor** stacks.

## 3. Quantitative Scaling and Regime Comparison

| Shielding Material | Fast Removal $\Sigma_R$ ($\text{cm}^{-1}$) | Dominant Capture-$\gamma$ Energy | Photon $\mu$ at $2\text{ MeV}$ ($\text{cm}^{-1}$) | Primary Shielding Role & Placement |
| --- | --- | --- | --- | --- |
| Carbon / stainless steel | $0.15\text{–}0.17$ | $7.6\text{ MeV}$ (${}^{56}\text{Fe}$) | $\sim 0.33\text{–}0.35$ | Inner inelastic neutron degrader & structural thermal shield |
| Lead / tungsten (high-$Z$) | $0.11\text{–}0.19$ | $7.4\text{ MeV}$ (Pb), low $\sigma_c$ | $0.52\text{–}0.85$ | Outer photon armor; suppresses Compton buildup & capture $\gamma$ |
| Light water ($\text{H}_2\text{O}$) | $0.098\text{–}0.105$ | $2.223\text{ MeV}$ (${}^1\text{H}$) | $\sim 0.049$ | Rapid elastic neutron moderation; requires boron doping |
| Borated polyethylene ($5\%\text{ B}$) | $0.11\text{–}0.12$ | $0.478\text{ MeV}$ (${}^{10}\text{B}(n,\alpha)$) | $\sim 0.045$ | Compact moderator suppressing hard H capture gammas |
| High-density barite concrete | $0.09\text{–}0.11$ | Mixed ($\text{Fe}, \text{Si}, \text{H}, \text{Ba}$) | $\sim 0.14\text{–}0.18$ | Bulk biological/structural composite neutron + gamma shield |

## 4. Worked Example: Synthetic Two-Layer Removal and Capture-Gamma Slab Exit Flux

Consider an incident fast-neutron flux $\phi_{f,0} = 4.00 \times 10^{11}\text{ cm}^{-2}\cdot\text{s}^{-1}$ entering a $t_1 = 22.0\text{ cm}$ steel layer ($\Sigma_{R,1} = 0.160\text{ cm}^{-1}$) backed by $t_2 = 58.0\text{ cm}$ borated water ($\Sigma_{R,2} = 0.105\text{ cm}^{-1}$):

$$\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2 = (0.160)(22.0) + (0.105)(58.0) = 3.520 + 6.090 = 9.610,$$

$$\phi_f(t_1 + t_2) = 4.00 \times 10^{11}\,e^{-9.610} = 4.00 \times 10^{11} \times 6.7055 \times 10^{-5} = 2.682 \times 10^7\text{ cm}^{-2}\cdot\text{s}^{-1}.$$

Separately, suppose an inner structural slab ($t = 15.0\text{ cm}$, $\mu = 0.350\text{ cm}^{-1}$, $B_{\text{cap}} = 2.40$) sees uniform thermal flux $\phi_{\text{th}} = 2.00 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}$ with $\Sigma_c = 0.080\text{ cm}^{-1}$ and yield $\chi_\gamma = 1.60$ photons/capture ($S_\gamma = 2.56 \times 10^8\text{ cm}^{-3}\cdot\text{s}^{-1}$). The uniform-source ($\kappa = 0$) exit flux is:

$$\phi_{\gamma,\text{cap}} = \frac{(2.56 \times 10^8)(2.40)}{0.350}\left(1 - e^{-5.250}\right) = (1.7554 \times 10^9)(0.99475) = 1.746 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}.$$

If instead thermal flux decays exponentially across the same slab at $\kappa = 0.100\text{ cm}^{-1}$ from $S_0 = 2.56 \times 10^8\text{ cm}^{-3}\cdot\text{s}^{-1}$, the self-absorption integral yields $\phi_{\gamma,\text{cap}} = (2.40)(2.56 \times 10^8)\frac{e^{-1.50} - e^{-5.25}}{0.350 - 0.100} = 5.35 \times 10^8\text{ cm}^{-2}\cdot\text{s}^{-1}$—less than one-third of the uniform-source estimate because fewer captures occur near the outer exit face.

## 5. Model Breakdown and Engineering Confounders

- **Insufficient downstream hydrogen:** Without $\gtrsim 60\text{ g/cm}^2$ of hydrogenous moderator behind heavy metal, neutrons scattered into iron cross-section minima ("iron windows" near $24\text{ keV}$) stream through steel, causing removal theory to underpredict leakage.
- **Duct streaming and geometric penetrations:** Coolant pipes, instrumentation nozzles, and air gaps bypass bulk attenuation entirely via line-of-sight and albedo wall-reflection streaming, demanding 3D discrete-ordinates or Monte Carlo transport.
- **Deep-penetration buildup divergence:** A constant scalar buildup factor $B_{\text{cap}}$ breaks down beyond $5\text{–}10$ mean free paths, where multi-scatter buildup follows Geometric-Progression (G-P) or Taylor dual-exponential forms depending on photon energy and effective $Z$.
- **Photoneutron generation and heating limits:** High-energy capture gammas ($> 2.22\text{ MeV}$ in $\text{D}_2\text{O}$ or $> 1.67\text{ MeV}$ in Be) can eject secondary photoneutrons, while gamma energy deposition in inner steel thermal shields requires active coolant channels to prevent thermal-stress cracking.

Removal-diffusion assumes planar slabs without streaming ducts and approximates angular photon buildup by a scalar $B_{\text{cap}}$. All cross sections and yields are synthetic teaching values, and human biological dosimetry or licensing claims are excluded.
