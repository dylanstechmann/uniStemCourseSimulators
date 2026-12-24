# Neutron Moderation, Elastic Scattering Kinematics, Logarithmic Energy Decrement, and Slowing-Down Density

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Elastic Moderation and Lethargy Coordinates

Fission neutrons are born fast with an average kinetic energy near $2.0\text{ MeV}$, whereas fissile cross sections in thermal-spectrum cores peak orders of magnitude higher below $0.1\text{ eV}$. Slowing neutrons down across nine decades of energy relies primarily on elastic collisions with light nuclei of mass number $A$ (treating targets as stationary while $E \gg k_B T$). Because energy spans $10^7\text{ eV}$ to $10^{-2}\text{ eV}$, slowing-down theory introduces the dimensionless logarithmic coordinate **lethargy** $u$:

$$u = \ln\!\left(\frac{E_{\text{ref}}}{E}\right), \qquad du = -\frac{dE}{E},$$

where $E_{\text{ref}}$ is an upper reference energy (commonly $10\text{ MeV}$). As a neutron loses energy, lethargy increases monotonically. For a multi-nuclide homogeneous moderator, two macroscopic figures of merit quantify slowing-down performance: **slowing-down power** $\text{SDP} = \bar{\xi}\,\Sigma_s$ ($\text{cm}^{-1}$) and **moderating ratio** $\text{MR} = \bar{\xi}\,\Sigma_s / \Sigma_a$, with scattering-weighted average decrement $\bar{\xi} = \left(\sum_i \xi_i \Sigma_{s,i}\right) / \left(\sum_i \Sigma_{s,i}\right)$.

## 2. First-Principles Derivations

### 2.1 Center-of-Mass Elastic Kinematics, $\alpha$, and $\bar{\mu}_0$

Consider a non-relativistic neutron of mass $m_n \approx 1\text{ u}$ and laboratory speed $v_L$ striking a stationary target nucleus of mass $M = A\,m_n$. The center-of-mass (CM) frame moves in the lab with speed $V_{\text{CM}} = \frac{1}{A + 1} v_L$. Thus, before the collision, the neutron speed in the CM frame is $v_C = v_L - V_{\text{CM}} = \frac{A}{A + 1} v_L$, and the target moves oppositely at $V_C = V_{\text{CM}}$.

In an elastic collision, conservation of CM momentum and total kinetic energy forces the post-collision CM neutron speed to remain unchanged: $v'_C = v_C = \frac{A}{A + 1} v_L$, merely rotated by CM scattering angle $\theta_{\text{CM}}$. Transforming back to the lab frame via $\mathbf{v}'_L = \mathbf{v}'_C + \mathbf{V}_{\text{CM}}$ and squaring both sides yields:

$$(v'_L)^2 = (v'_C)^2 + V_{\text{CM}}^2 + 2 v'_C V_{\text{CM}} \cos\theta_{\text{CM}} = \frac{A^2 + 1 + 2 A \cos\theta_{\text{CM}}}{(A + 1)^2}\,v_L^2.$$

Dividing by $v_L^2$ gives the exact post-collision energy ratio $E'/E = (v'_L / v_L)^2$. Defining the **maximum fractional energy retention** parameter $\alpha$:

$$\alpha = \left(\frac{A - 1}{A + 1}\right)^2, \qquad \frac{1 + \alpha}{2} = \frac{A^2 + 1}{(A + 1)^2}, \qquad \frac{1 - \alpha}{2} = \frac{2A}{(A + 1)^2},$$

rewrites the post-collision energy compactly in terms of $\theta_{\text{CM}}$:

$$\frac{E'}{E} = \frac{1 + \alpha}{2} + \frac{1 - \alpha}{2}\cos\theta_{\text{CM}}, \qquad \alpha E \le E' \le E.$$

For hydrogen ($A = 1$), $\alpha = 0$, so a head-on collision ($\theta_{\text{CM}} = \pi$) stops the neutron completely in one scatter; for carbon ($A = 12$), $\alpha = (11/13)^2 \approx 0.7160$, limiting single-collision loss to $28.4\%$.

For s-wave scattering ($E \lesssim 100\text{ keV}$), angular scattering is isotropic in the CM frame: $p(\mu_C)\,d\mu_C = \frac{1}{2}\,d\mu_C$ on $\mu_C = \cos\theta_{\text{CM}} \in [-1, 1]$. Changing variables via $dE' = \frac{1 - \alpha}{2} E\,d\mu_C$ proves that the post-collision energy probability density is strictly **uniform** over $[\alpha E, E]$:

$$P(E \to E') = \frac{1}{2}\left|\frac{d\mu_C}{dE'}\right| = \begin{cases} \dfrac{1}{(1 - \alpha)E}, & \alpha E \le E' \le E, \\ 0, & \text{otherwise.} \end{cases}$$

Projecting $\mathbf{v}'_L = \mathbf{v}'_C + \mathbf{V}_{\text{CM}}$ parallel to the incident direction yields $\cos\theta_{\text{lab}} = \frac{A\mu_C + 1}{\sqrt{A^2 + 2 A \mu_C + 1}}$. Integrating $\frac{1}{2}\int_{-1}^{1} \cos\theta_{\text{lab}}\,d\mu_C$ via substitution $s = \sqrt{A^2 + 2 A \mu_C + 1}$ (running from $A - 1$ to $A + 1$ for $A \ge 1$) produces the exact **average laboratory scattering cosine**:

$$\bar{\mu}_0 = \langle \cos\theta_{\text{lab}} \rangle = \frac{1}{2}\int_{-1}^{1} \frac{A\mu_C + 1}{\sqrt{A^2 + 2 A \mu_C + 1}}\,d\mu_C = \frac{2}{3A}.$$

Light targets scatter neutrons strongly forward in the lab ($\bar{\mu}_0 = 2/3$ for hydrogen), whereas heavy nuclei scatter nearly isotropically ($\bar{\mu}_0 \to 0$).

### 2.2 Average Logarithmic Energy Decrement $\xi$

Computing the expectation value of lethargy gain $\Delta u = \ln(E / E')$ over $P(E \to E')$ using $y = E' / E$ gives:

$$\xi = \langle \Delta u \rangle = \int_{\alpha E}^{E} \ln\!\left(\frac{E}{E'}\right)\frac{dE'}{(1 - \alpha)E} = \frac{-1}{1 - \alpha}\int_{\alpha}^{1} \ln(y)\,dy.$$

Using the elementary antiderivative $\int \ln(y)\,dy = y\ln(y) - y$ evaluated from $\alpha$ to $1$ yields:

$$\xi = \frac{-1}{1 - \alpha}\left[(0 - 1) - (\alpha\ln\alpha - \alpha)\right] = 1 + \frac{\alpha\ln\alpha}{1 - \alpha}.$$

Remarkably, $\xi$ depends only on mass number $A$ and is completely independent of $E$! Taking the limit $\alpha \to 0$ gives $\xi = 1$ for hydrogen; for $A \gg 1$, expanding $\ln\alpha = 2\ln\!\left(\frac{1 - 1/A}{1 + 1/A}\right)$ gives $\xi \approx \frac{2}{A + 2/3}$ (accurate within $0.1\%$ for $A \ge 10$). Because each collision increases lethargy by $\xi$ on average, slowing from $E_0$ to $E_1$ takes $\bar{N}_{\text{coll}} = \ln(E_0 / E_1) / \xi$ collisions on average.

### 2.3 Slowing-Down Density $q(u)$ and Asymptotic $1/E$ Epithermal Flux

In an infinite homogeneous non-absorbing medium ($\Sigma_a = 0$) with a steady monoenergetic fast source $S_0$ at lethargy $u_0 = 0$ ($E = E_0$), neutrons scatter from lethargy $u'$ into $u \in [u', u' + \epsilon]$ where $\epsilon = \ln(1/\alpha)$ is the maximum single-collision lethargy gain. Expressing the uniform energy kernel in lethargy coordinates ($E'/E = e^{-(u - u')}$) gives $P(u' \to u) = \frac{e^{-(u - u')}}{1 - \alpha}$ for $u - \epsilon \le u' \le u$.

Steady-state collision balance equates total collisions out of $du$ to downscattering into $du$ from above:

$$F(u) \equiv \Sigma_s(u)\,\phi(u) = \int_{u - \epsilon}^{u} F(u')\,\frac{e^{-(u - u')}}{1 - \alpha}\,du', \qquad (u > \epsilon).$$

Testing a constant asymptotic collision density $F(u) = F_0$ directly verifies the integral equation because $\int_{u - \epsilon}^{u} \frac{e^{-(u - u')}}{1 - \alpha}\,du' = \frac{1 - e^{-\epsilon}}{1 - \alpha} = \frac{1 - \alpha}{1 - \alpha} = 1$ identically! To connect $F_0$ to the physical source strength $S_0$, compute the **slowing-down density** $q(u)$—the rate per unit volume at which neutrons scatter from lethargies $u' < u$ across $u$ to final lethargies $u'' > u$:

$$q(u) = \int_{u - \epsilon}^{u} F(u')\left[\int_{u}^{u' + \epsilon} \frac{e^{-(u'' - u')}}{1 - \alpha}\,du''\right]du' = F_0 \int_{u - \epsilon}^{u} \frac{e^{-(u - u')} - \alpha}{1 - \alpha}\,du' = F_0\left(1 + \frac{\alpha\ln\alpha}{1 - \alpha}\right) = \xi\,F_0.$$

By neutron conservation without absorption, $q(u) = S_0$ below the source, fixing $F_0 = S_0 / \xi$ and proving the asymptotic epithermal flux spectrum in lethargy and energy ($\phi(E)\,dE = -\phi(u)\,du \implies \phi(E) = \phi(u)/E$):

$$\phi(u) = \frac{q(u)}{\bar{\xi}\,\Sigma_s(u)}, \qquad \phi(E) = \frac{q(E)}{\bar{\xi}\,\Sigma_s(E)\,E} = \frac{S_0}{\bar{\xi}\,\Sigma_s(E)\,E}.$$

When weak absorption ($\Sigma_a > 0$) is present, neutrons are removed across $du$ at rate $dq = -\Sigma_a(u)\phi(u)\,du$. Under the continuous slowing-down approximation $\phi(u) \approx q(u) / (\bar{\xi}\,\Sigma_t(u))$, integrating $dq / q = -\frac{\Sigma_a(u)}{\bar{\xi}\,\Sigma_t(u)}\,du$ yields the **resonance escape probability**:

$$p(u_1 \to u_2) = \frac{q(u_2)}{q(u_1)} = \exp\!\left(-\int_{u_1}^{u_2} \frac{\Sigma_a(u)}{\bar{\xi}\,\Sigma_t(u)}\,du\right) = \exp\!\left(-\int_{E_2}^{E_1} \frac{\Sigma_a(E')}{\bar{\xi}\,\Sigma_t(E')}\,\frac{dE'}{E'}\right).$$

## 3. Quantitative Scaling & Regime Comparison

| Moderator / Regime | Mass $A$ & $\alpha$ | $\xi$ & Collisions ($2\text{ MeV} \to 0.0253\text{ eV}$) | Typical $\bar{\mu}_0 = 2/(3A)$ | Trade-Off & Slowing-Down Validity |
| --- | --- | --- | --- | --- |
| Hydrogen (${}^1\text{H}$ in $\text{H}_2\text{O}$) | $A = 1$, $\alpha = 0$ | $\xi = 1.000$, $\bar{N} \approx 18.2$ | $0.667$ (strong forward) | Highest SDP, moderate MR due to H capture; exact $1/E$ below $E_0$ |
| Deuterium (${}^2\text{H}$ in $\text{D}_2\text{O}$) | $A = 2$, $\alpha = 0.111$ | $\xi = 0.725$, $\bar{N} \approx 25.1$ | $0.333$ (forward) | Very low $\Sigma_a$, highest MR; needs larger lattice pitch |
| Beryllium (${}^9\text{Be}$) | $A = 9$, $\alpha = 0.640$ | $\xi = 0.207$, $\bar{N} \approx 88.0$ | $0.074$ | Compact solid moderator; $(n,2n)$ threshold above $1.85\text{ MeV}$ |
| Graphite (${}^{12}\text{C}$) | $A = 12$, $\alpha = 0.716$ | $\xi = 0.158$, $\bar{N} \approx 115$ | $0.056$ (nearly isotropic) | High MR, low SDP; wide Placzek transient ($3\epsilon \approx 1.0$) |
| Heavy fuel (${}^{238}\text{U}$) | $A = 238$, $\alpha = 0.983$ | $\xi = 0.0084$, $\bar{N} \approx 2170$ | $0.0028$ (isotropic) | Negligible elastic moderation; inelastic scattering dominates $> 1\text{ MeV}$ |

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

## 5. Model Breakdown & Engineering Confounders

- **Placzek source transients ($u < 3\epsilon$):** Just below a monoenergetic source at $u = 0$, the exact collision density exhibits a step discontinuity at $u = \epsilon$ and damped oscillations (Placzek wiggles) across $0 < u < 3\epsilon$ before settling to $F_0 = S_0 / \xi$ (for hydrogen, $\epsilon = \infty$ and no discontinuity occurs).
- **Anisotropic CM scattering at MeV energies:** Above $\sim 100\text{ keV}$ in light/medium nuclei, p-wave and d-wave partial waves break CM isotropy, making $P(E \to E')$ non-uniform and shifting $\bar{\mu}_0$ away from $2/(3A)$.
- **Thermal upscattering and molecular binding ($E \lesssim 1\text{ eV}$):** Once neutron energy nears $k_B T$ or molecular vibrational quanta, neutrons gain energy as well as lose it; accurate thermalization requires the double-differential scattering law $S(\alpha_{\text{sc}}, \beta_{\text{sc}})$ rather than free stationary-target kinematics.
- **Sharp narrow vs. wide resonances:** When resonance width is narrower than $\Delta E_{\max} = (1 - \alpha)E_r$, neutrons jump over the peak (narrow-resonance approximation); for wide low-lying resonances, continuous slowing-down overestimates absorption and requires the intermediate-resonance or Wigner–Seitz cell treatment.

All cross sections above are synthetic teaching parameters; physical moderator purification and reactor core design require validated multi-group or Monte Carlo transport libraries outside this course.
