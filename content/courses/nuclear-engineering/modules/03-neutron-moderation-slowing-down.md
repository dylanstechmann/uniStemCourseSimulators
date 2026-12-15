# Neutron Moderation, Elastic Scattering Kinematics, Logarithmic Energy Decrement, and Slowing-Down Density

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Elastic Scattering Kinematics in the Laboratory and Center-of-Mass Frames

Fission neutrons are born fast with an average kinetic energy near $2.0\text{ MeV}$, whereas fissile cross sections in thermal-spectrum cores peak orders of magnitude higher at energies below $0.1\text{ eV}$. Slowing neutrons down from MeV to eV scales relies primarily on elastic collisions with stationary nuclei of mass number $A$ (assuming target thermal motion is negligible while $E \gg k_B T$).

Because kinetic energy and momentum are both conserved in elastic scattering, transforming into the center-of-mass (CM) frame makes collision geometry isotropic for s-wave neutrons ($E \lesssim 100\text{ keV}$). Let $\theta_{\text{CM}}$ be the scattering angle in the CM frame and define the collision mass-ratio parameter:

$$\alpha = \left(\frac{A - 1}{A + 1}\right)^2.$$

Converting final CM velocity back to the lab frame yields the exact post-collision neutron energy $E'$ as a function of initial energy $E$ and $\theta_{\text{CM}}$:

$$\frac{E'}{E} = \frac{1 + \alpha}{2} + \frac{1 - \alpha}{2}\cos\theta_{\text{CM}}.$$

Thus, a single elastic collision scatters the neutron into the bounded energy interval $\alpha E \le E' \le E$. For hydrogen ($A = 1$), $\alpha = 0$, meaning a head-on collision ($\theta_{\text{CM}} = \pi$) can transfer $100\%$ of the neutron's kinetic energy in one collision. For carbon ($A = 12$), $\alpha = (11/13)^2 \approx 0.7160$, so at most $28.4\%$ of kinetic energy can be lost per collision; for heavy fuel nuclei ($A \approx 238$), $\alpha \approx 0.9833$, making elastic moderation off heavy nuclei extremely weak.

For isotropic scattering in the CM frame, all values of $\cos\theta_{\text{CM}} \in [-1, 1]$ are equally likely, producing a uniform probability density in post-collision energy:

$$P(E \to E') = \begin{cases} \dfrac{1}{(1 - \alpha)E}, & \alpha E \le E' \le E, \\ 0, & \text{otherwise.} \end{cases}$$

Relating the laboratory scattering angle $\theta_{\text{lab}}$ to $\theta_{\text{CM}}$ yields the average cosine of the laboratory scattering angle:

$$\bar{\mu}_0 = \langle \cos\theta_{\text{lab}} \rangle = \frac{2}{3A}.$$

Light nuclei scatter neutrons strongly forward in the lab frame ($\bar{\mu}_0 = 2/3$ for hydrogen), whereas heavy nuclei scatter nearly isotropically in the lab frame ($\bar{\mu}_0 \to 0$).

## 2. Lethargy and Average Logarithmic Energy Decrement $\xi$

Because neutron energy spans nine orders of magnitude during moderation ($10^7\text{ eV}$ down to $10^{-2}\text{ eV}$), neutron slowing-down theory introduces a logarithmic energy coordinate called lethargy $u$:

$$u = \ln\!\left(\frac{E_{\text{ref}}}{E}\right),$$

where $E_{\text{ref}}$ is an arbitrary upper reference energy (commonly $10\text{ MeV}$). As a neutron loses energy, its lethargy increases monotonically. Computing the expectation value of $\Delta u = \ln(E / E')$ over the uniform CM energy distribution defines the average logarithmic energy decrement per collision $\xi$:

$$\xi = \langle \ln(E / E') \rangle = \int_{\alpha E}^{E} \ln\!\left(\frac{E}{E'}\right) \frac{dE'}{(1 - \alpha)E} = 1 + \frac{\alpha \ln\alpha}{1 - \alpha}.$$

Remarkably, $\xi$ depends solely on target mass number $A$ and is completely independent of incident neutron energy $E$! For hydrogen ($\alpha = 0$), $\xi = 1$ exactly. For large $A \gg 1$, expanding in $1/A$ gives the useful asymptotic approximation $\xi \approx \frac{2}{A + 2/3}$. Consequently, the average number of elastic collisions required to slow a neutron from $E_0$ to $E_1$ is simply:

$$\bar{N}_{\text{coll}} = \frac{\ln(E_0 / E_1)}{\xi}.$$

To select an effective moderator, high $\xi$ alone is insufficient: the material must also scatter frequently (high $\Sigma_s$) without absorbing neutrons (low $\Sigma_a$). These trade-offs are captured by two standard figures of merit:
- **Slowing-down power (SDP):** $\text{SDP} = \xi\,\Sigma_s$ ($\text{cm}^{-1}$), measuring logarithmic energy loss per unit path length.
- **Moderating ratio (MR):** $\text{MR} = \frac{\xi\,\Sigma_s}{\Sigma_a}$ (dimensionless), measuring slowing-down efficiency per unit parasitic absorption.

For multi-nuclide homogeneous mixtures, the effective decrement weights each constituent by its scattering macroscopic cross section: $\bar{\xi} = \frac{\sum_i \xi_i \Sigma_{s,i}}{\sum_i \Sigma_{s,i}}$.

## 3. Slowing-Down Density and the $1/E$ Epithermal Spectrum

In an infinite homogeneous medium with negligible absorption ($\Sigma_a \ll \Sigma_s$) and a steady monoenergetic fast source $S_0$ ($\text{neutrons}/(\text{cm}^3\cdot\text{s})$) at energy $E_0$, neutrons cascade downward across energy thresholds at a constant rate called the slowing-down density $q(E) = S_0$. Below the source transient region ($E \ll E_0$), balancing collisions into energy interval $dE$ against scattering out gives the classical $1/E$ slowing-down flux spectrum:

$$\phi(E) = \frac{q(E)}{\bar{\xi}\,\Sigma_s(E)\,E} = \frac{S_0}{\bar{\xi}\,\Sigma_s(E)\,E}.$$

In a weakly absorbing medium ($\Sigma_a > 0$), neutrons entering a resonance region face competition between absorption ($\Sigma_a$) and scattering ($\Sigma_s$). Under the narrow-resonance/smooth-absorption approximation, the fraction of neutrons escaping capture while slowing from $E_1$ down to $E_2$ is the resonance escape probability $p$:

$$p(E_1 \to E_2) = \exp\!\left(-\int_{E_2}^{E_1} \frac{\Sigma_a(E')}{\bar{\xi}\,\Sigma_t(E')}\,\frac{dE'}{E'}\right).$$

Notice how $p$ connects directly to heterogeneous reactor lattices: lumping fuel into discrete pins surrounded by moderator physically separates fuel resonances from bulk slowing-down, raising $p$ compared to a homogeneous fuel–moderator blend.

## 4. Worked Example: Synthetic Moderator Mixture and Collision Budget

Consider a fictional non-multiplying moderator blend with mass density $\rho = 1.60\text{ g/cm}^3$ consisting of light species $L$ ($A_L = 2$, $N_L = 4.00 \times 10^{22}\text{ cm}^{-3}$, $\sigma_{s,L} = 3.40\text{ b}$, $\sigma_{a,L} = 0.00050\text{ b}$) and structural matrix $M$ ($A_M = 12$, $N_M = 2.00 \times 10^{22}\text{ cm}^{-3}$, $\sigma_{s,M} = 4.80\text{ b}$, $\sigma_{a,M} = 0.0035\text{ b}$):

1. **Collision parameters $\alpha_i$ and $\xi_i$:**
   - For $L$ ($A = 2$): $\alpha_L = (1/3)^2 = 0.1111$, so $\xi_L = 1 + \frac{0.1111 \ln(0.1111)}{0.8889} = 1 - 0.2747 = 0.7253$.
   - For $M$ ($A = 12$): $\alpha_M = (11/13)^2 = 0.7160$, so $\xi_M = 1 + \frac{0.7160 \ln(0.7160)}{0.2840} = 1 - 0.8422 = 0.1578$.
2. **Macroscopic cross sections:**
   - $\Sigma_{s,L} = 4.00 \times 10^{22} \times 3.40 \times 10^{-24} = 0.1360\text{ cm}^{-1}$; $\Sigma_{s,M} = 2.00 \times 10^{22} \times 4.80 \times 10^{-24} = 0.0960\text{ cm}^{-1}$; $\Sigma_s = 0.2320\text{ cm}^{-1}$.
   - $\Sigma_{a,L} = 4.00 \times 10^{22} \times 5.0 \times 10^{-28} = 2.00 \times 10^{-5}\text{ cm}^{-1}$; $\Sigma_{a,M} = 2.00 \times 10^{22} \times 3.5 \times 10^{-27} = 7.00 \times 10^{-5}\text{ cm}^{-1}$; $\Sigma_a = 9.00 \times 10^{-5}\text{ cm}^{-1}$.
3. **Effective $\bar{\xi}$, SDP, and MR:**
   $$\bar{\xi} = \frac{0.7253(0.1360) + 0.1578(0.0960)}{0.2320} = \frac{0.09864 + 0.01515}{0.2320} = 0.4905,$$
   $$\text{SDP} = \bar{\xi}\,\Sigma_s = 0.1138\text{ cm}^{-1}, \qquad \text{MR} = \frac{0.1138}{9.00 \times 10^{-5}} = 1264.$$
4. **Average collisions from $2.0\text{ MeV}$ to $0.0253\text{ eV}$:**
   $$\bar{N}_{\text{coll}} = \frac{\ln(2.0 \times 10^6 / 0.0253)}{0.4905} = \frac{18.185}{0.4905} = 37.1\text{ collisions}.$$

## 5. Model Assumptions and Scope Boundaries

Continuous slowing-down theory breaks down near sharp absorption resonances, at energies comparable to target thermal vibration or chemical binding energies ($E \lesssim 1\text{ eV}$, where upscattering and molecular $S(\alpha,\beta)$ kernels apply), and for hydrogen near $E_0$ where Placzek transients oscillate below the source energy. All cross sections above are synthetic teaching parameters; physical moderator purification and reactor core design require validated multi-group or Monte Carlo transport libraries outside this course.
