# Coupled Multi-Layer Shielding: Removal-Diffusion Neutrons and Secondary Capture Gammas

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Two-Layer Fast-Neutron Removal and Hydrogenous Moderation

Effective radiation shielding around a fission source couples high-density metallic layers (such as steel or tungsten, which inelastically scatter MeV neutrons down to sub-MeV energies and attenuate primary photons) with hydrogenous layers (such as borated water or polyethylene, which rapidly thermalize moderated neutrons via elastic hydrogen collisions). Under the **Albert–Welton removal cross-section** approximation, any fast-neutron collision in a metal layer followed by sufficient hydrogenous thickness acts as an effective removal event, yielding exponential fast-flux transmission:

$$\phi_f(t_1 + t_2) = \phi_{f,0}\,\exp\!\left[-\left(\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2\right)\right].$$

Here $\Sigma_R < \Sigma_t$ because forward-peaked elastic scattering on heavy nuclei does not remove neutrons from the penetrating fast beam unless coupled with downstream hydrogen moderation. Once slowed down, thermal neutrons obey one-speed diffusion driven by the fast removal source $S_{\text{th}}(x) = \Sigma_R \phi_{f}(x)$:

$$-D_{\text{th}}\frac{d^2\phi_{\text{th}}}{dx^2} + \Sigma_{a,\text{th}}\phi_{\text{th}} = \Sigma_R \phi_{f,0}\,e^{-\Sigma_R x}.$$

## 2. Secondary Capture-Gamma Generation and Layer Ordering

Every thermal neutron captured in shield nuclei emits prompt capture photons—for example, $2.223\text{ MeV}$ gamma rays from ${}^1\text{H}(n,\gamma){}^2\text{H}$ or $\sim 7.6\text{ MeV}$ cascades from iron. Doping hydrogenous layers with ${}^{10}\text{B}$ replaces radiative $(n,\gamma)$ capture with the ${}^{10}\text{B}(n,\alpha){}^7\text{Li}$ reaction (emitting only a soft $0.478\text{ MeV}$ photon), sharply suppressing penetrating secondary gamma sources.

For a uniform volumetric capture-gamma source $S_\gamma = \chi_\gamma \Sigma_c \phi_{\text{th}}$ ($\text{photons/(cm}^3\cdot\text{s)}$) distributed across a homogeneous slab of thickness $t$, attenuation coefficient $\mu$, and effective buildup $B_{\text{cap}}$, integrating forward emission gives a representative 1D slab exit flux:

$$\phi_{\gamma,\text{cap}} = \frac{S_\gamma\,B_{\text{cap}}}{\mu}\left(1 - e^{-\mu t}\right).$$

When combining a low-$Z$ layer (thickness $t_L$, attenuation $\mu_L$) and a high-$Z$ layer (thickness $t_H$, attenuation $\mu_H$), **Broder/Kalos two-layer ordering** favors placing the high-$Z$ layer *outside* the hydrogenous moderator: uncollided transmission $e^{-(\mu_L t_L + \mu_H t_H)}$ commutes, but placing high-$Z$ outer armor absorbs soft Compton-scattered photons and inner capture gammas, lowering total effective buildup $B_{\text{eff}}$.

## 3. Worked Example: Synthetic Two-Layer Shield and Capture-Gamma Exit Flux

Consider an incident fast-neutron flux $\phi_{f,0} = 4.00 \times 10^{11}\text{ cm}^{-2}\cdot\text{s}^{-1}$ entering a $t_1 = 22.0\text{ cm}$ steel layer ($\Sigma_{R,1} = 0.160\text{ cm}^{-1}$) backed by $t_2 = 58.0\text{ cm}$ borated water ($\Sigma_{R,2} = 0.105\text{ cm}^{-1}$):

$$\Sigma_{R,1} t_1 + \Sigma_{R,2} t_2 = (0.160)(22.0) + (0.105)(58.0) = 3.520 + 6.090 = 9.610,$$
$$\phi_f(t_1 + t_2) = 4.00 \times 10^{11}\,e^{-9.610} = 4.00 \times 10^{11} \times 6.7055 \times 10^{-5} = 2.682 \times 10^7\text{ cm}^{-2}\cdot\text{s}^{-1}.$$

Separately, suppose an inner structural slab ($t = 15.0\text{ cm}$, $\mu = 0.350\text{ cm}^{-1}$, $B_{\text{cap}} = 2.40$) experiences $\phi_{\text{th}} = 2.00 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}$ with macroscopic capture cross section $\Sigma_c = 0.080\text{ cm}^{-1}$ and yield $\chi_\gamma = 1.60$ photons/capture ($S_\gamma = 2.56 \times 10^8\text{ cm}^{-3}\cdot\text{s}^{-1}$). The slab capture-gamma exit flux is:

$$\phi_{\gamma,\text{cap}} = \frac{(2.56 \times 10^8)(2.40)}{0.350}\left(1 - e^{-5.250}\right) = (1.7554 \times 10^9)(0.99475) = 1.746 \times 10^9\text{ cm}^{-2}\cdot\text{s}^{-1}.$$

## 4. Assumptions and Boundaries

Removal-diffusion assumes planar slabs without streaming ducts, penetrations, or void gaps, and approximates angular photon buildup by a scalar $B_{\text{cap}}$ factor rather than solving continuous-energy transport. All cross sections and yields are synthetic teaching values, and human biological dosimetry is excluded.
