# Ideal & Resistive MHD Stability: Energy Principle, Kruskal–Shafranov Kink Limit, Troyon β_N & Tearing Modes

## Learning aims

Finding a static solution to the Grad–Shafranov equation guarantees force balance, never survival! A pencil balanced vertically on its tip satisfies equilibrium identically yet topples under the slightest perturbation; likewise, a high-current or high-beta plasma equilibrium can release stored magnetic or thermal free energy explosively in microseconds—producing a catastrophic **major disruption** that slams mega-amperes of halo current and mega-joules of thermal energy into the vacuum vessel. Mastering magnetic confinement therefore demands mapping the operational stability envelope before choosing design field $B_0$, current $I_p$, pressure $p$, and density $n_e$. This module develops the **ideal MHD Energy Principle** ($\delta W$), distinguishes **current-driven external/internal kink modes** from **pressure-driven interchange and ballooning modes**, derives and calculates the **Kruskal–Shafranov current limit**, the **Troyon normalized beta limit** ($\beta_N$), and the empirical **Greenwald radiative density limit** ($n_G$), and analyzes how tiny finite plasma resistivity unlocks **Furth–Killeen–Rosenbluth (FKR) resistive tearing modes** and magnetic islands on rational $q = m/n$ flux surfaces.

## Classification of MHD instabilities and the operational space diagram

MHD instabilities draw energy from two distinct free-energy reservoirs inside a confined plasma and divide into fast **ideal modes** (preserving frozen-in flux, growing on Alfvén time $\tau_A \sim 0.1$–$1\ \mu\mathrm{s}$) versus slower **resistive modes** (breaking flux topology inside thin current sheets, growing on hybrid timescales $\tau_{\mathrm{tear}} \sim \tau_R^{3/5}\tau_A^{2/5} \sim 1$–$100\ \mathrm{ms}$):

| Instability class | Free-energy drive | Stabilizing mechanism | Engineering design boundary |
|---|---|---|---|
| External kink ($m/n = 2/1, 3/1$) | Edge toroidal current $J_\parallel$ | Toroidal field-line bending ($q_{95}$) | Kruskal–Shafranov: $q(a) > 2$ (practical $q_{95} \ge 3.0$) |
| Internal kink / sawtooth ($m/n = 1/1$) | Peaked core current ($q_0 < 1$) | Core magnetic shear | Core $q(0) \gtrsim 1$ (periodic benign core relaxation) |
| Ballooning / interchange (high-$n$) | Pressure gradient $\nabla p$ in bad outboard curvature | Field-line bending & magnetic shear | No-wall Troyon limit: $\beta_N = \beta_t(\%) a B_0 / I_p \le 2.8$–$3.5$ |
| Radiative collapse / MARFE | Edge impurity radiation exceeding heating | Higher current $I_p$ / edge heating | Greenwald limit: $f_G = n_{20} / [I_p / (\pi a^2)] \le 0.85$–$1.0$ |
| Resistive tearing / NTM ($m/n = 2/1, 3/2$) | Current gradient ($\Delta' > 0$) + bootstrap loss | Strong magnetic shear & ECCD drive | Slow growth $\tau_{\mathrm{tear}} \sim \tau_A S^{3/5}$; magnetic islands |

Plotting plasma pressure (or $\beta_N$) against plasma current ($1/q_{95}$) and density ($f_G$) reveals the famous **Hugill–Troyon operational stability box**: push current too high and you cross the kink cliff ($q_{95} < 3$); push pressure too high at low $I_p B_0$ and you trigger Troyon ballooning ($\beta_N > 2.8$); push density too high and you trigger a Greenwald radiative disruption ($f_G > 1$)!

## Derivation: ideal MHD energy principle, kink/Troyon/Greenwald bounds, and FKR tearing time

### 1. The ideal MHD Energy Principle ($\delta W$)

Linearize the ideal MHD equations around a static equilibrium ($\mathbf{v}_0 = \mathbf{0}$, $\nabla p_0 = \mathbf{J}_0 \times \mathbf{B}_0$) in terms of the Lagrangian fluid displacement vector $\boldsymbol{\xi}(\mathbf{r}, t) = \boldsymbol{\xi}(\mathbf{r}) e^{-i\omega t}$. Because the linearized ideal MHD force operator $\mathbf{F}(\boldsymbol{\xi})$ is **self-adjoint** ($\int \boldsymbol{\eta}\cdot\mathbf{F}(\boldsymbol{\xi})\,dV = \int \boldsymbol{\xi}\cdot\mathbf{F}(\boldsymbol{\eta})\,dV$), all eigenvalues $\omega^2$ are strictly real: perturbations either oscillate purely stably ($\omega^2 > 0$) or grow exponentially ($\omega^2 < 0$, growth rate $\gamma = \sqrt{-\omega^2}$). Forming the Rayleigh quotient defines the perturbed potential energy functional $\delta W = -\frac{1}{2}\int \boldsymbol{\xi}^*\cdot\mathbf{F}(\boldsymbol{\xi})\,dV$:

$$
\omega^2 = \frac{\delta W(\boldsymbol{\xi}^*, \boldsymbol{\xi})}{K(\boldsymbol{\xi}^*, \boldsymbol{\xi})}, \qquad K = \frac{1}{2}\int_V \rho_0\,|\boldsymbol{\xi}|^2\,dV > 0.
$$

**Bernstein–Frieman–Kruskal–Kulsrud Energy Principle:** An ideal MHD equilibrium is **unstable** if and only if there exists *any* admissible displacement $\boldsymbol{\xi}$ making $\delta W < 0$. Decomposing the fluid integral $\delta W_F$ cleanly exposes every stabilizing (strictly positive) and destabilizing (potentially negative) physical mechanism:

$$
\delta W_F = \frac{1}{2}\int_{V_p}\!\left[\underbrace{\frac{|\mathbf{Q}_\perp|^2}{\mu_0}}_{\text{line bending }(>0)} + \underbrace{\frac{B_0^2}{\mu_0}|\nabla\cdot\boldsymbol{\xi}_\perp + 2\boldsymbol{\xi}_\perp\cdot\boldsymbol{\kappa}|^2}_{\text{field compression }(>0)} + \underbrace{\gamma p_0|\nabla\cdot\boldsymbol{\xi}|^2}_{\text{acoustic }(>0)} - \underbrace{2(\boldsymbol{\xi}_\perp\cdot\nabla p_0)(\boldsymbol{\kappa}\cdot\boldsymbol{\xi}_\perp^*)}_{\text{pressure/curvature drive}} - \underbrace{J_{\parallel 0}\,(\boldsymbol{\xi}_\perp^*\times\hat{\mathbf{b}})\cdot\mathbf{Q}_\perp}_{\text{parallel current kink drive}}\right] dV,
$$

where $\mathbf{Q} = \nabla\times(\boldsymbol{\xi}\times\mathbf{B}_0)$ is the perturbed magnetic field and $\boldsymbol{\kappa} = (\hat{\mathbf{b}}\cdot\nabla)\hat{\mathbf{b}} = -\mathbf{R}_c / R_c^2$ is the magnetic curvature vector. Study the two negative-sign terms carefully!
- **Pressure-curvature (ballooning/interchange) drive:** Destabilizing whenever $\nabla p_0 \cdot \boldsymbol{\kappa} > 0$, meaning the pressure gradient and curvature vector point in the **same direction** ("bad curvature"). On the **outboard** (large-$R$) side of a tokamak, pressure decreases radially outward while field lines curve inward toward the torus center—so $\nabla p_0$ and $\boldsymbol{\kappa}$ both point inward ($\nabla p_0 \cdot \boldsymbol{\kappa} > 0$)! Perturbations therefore "balloon" selectively on the outboard side while staying small on the stabilizing inboard ("good curvature") side.
- **Parallel current (kink) drive:** Proportional to $J_{\parallel 0}$ and strongest when a helical perturbation $\exp(i m\theta - i n\phi)$ aligns its pitch with the equilibrium field line ($\mathbf{k}\cdot\mathbf{B}_0 = (m/r)B_\theta - (n/R_0)B_\phi = 0$, i.e., on a **rational flux surface** where $q(r) = m/n$!), minimizing the stabilizing line-bending penalty $|\mathbf{Q}_\perp|^2 \to 0$!

### 2. Kruskal–Shafranov kink limit, Troyon $\beta_N$, and Greenwald density ($n_G$)

To keep the most violent long-wavelength $m = 1, n = 1$ external helical kink from resonating inside a periodic cylinder of length $2\pi R_0$, the edge field line must complete less than one poloidal turn per toroidal circuit—requiring $q(a) > 1$ (and for realistic rounded current profiles against $m = 2, n = 1$ external kinks, $q(a) > 2$, with tokamak engineering designs enforcing $q_{95} \ge 3.00$ for disruption margin). Inverting the circular cylindrical formula $q(a) = 5 a^2 B_0 / (R_0 I_p)$ gives the **Kruskal–Shafranov maximum stable current**:

$$
I_{\max}\ (\mathrm{MA}) = \frac{5\,a^2\,B_0}{R_0\,q_{\min}}.
$$

For coupled external kink and high-$n$ ballooning modes across optimized tokamak pressure and current profiles, Francis Troyon and colleagues discovered a remarkably universal linear scaling for the maximum stable toroidal beta $\beta_{t,\max}$ in terms of normalized current $I_p / (a B_0)$:

$$
\beta_t\ (\%) \le \beta_{N,\max}\,\frac{I_p\ [\mathrm{MA}]}{a\,[\mathrm{m}]\,B_0\,[\mathrm{T}]}, \qquad \beta_N \equiv \beta_t\ (\%)\,\frac{a\,B_0}{I_p}.
$$

Without active conducting-wall stabilization, the no-wall Troyon ceiling sits near $\beta_{N,\max} \approx 2.80$–$3.50$ (our capstone Link 1 enforces $\beta_N \le 2.80$). Simultaneously, Martin Greenwald demonstrated empirically across decades of tokamak experiments that line-averaged electron density $n_{20}$ (in $10^{20}\ \mathrm{m^{-3}}$) faces a sharp radiative edge-collapse ceiling proportional to average plasma current density:

$$
n_G\ (10^{20}\ \mathrm{m^{-3}}) = \frac{I_p\ [\mathrm{MA}]}{\pi\,a^2\ [\mathrm{m^2}]}, \qquad f_G = \frac{n_{20}}{n_G} \le 0.85\text{ (design margin)}.
$$

### 3. Furth–Killeen–Rosenbluth (FKR) resistive tearing mode growth time

In ideal MHD, frozen-in flux forbids magnetic field lines on opposite sides of a rational $q = m/n$ surface from cutting and rejoining, stabilizing many current-driven perturbations even when magnetic energy could drop by forming a helical **magnetic island**. Adding even minuscule plasma resistivity $\eta > 0$ breaks the frozen-in constraint inside a razor-thin resistive boundary layer of width $\delta \ll a$ centered on the rational surface where $\mathbf{k}\cdot\mathbf{B}_0 = 0$. Matching the outer ideal MHD jump parameter $\Delta'$ (positive when tearing lowers magnetic energy) to resistive diffusion and inertia inside the inner layer yields the classic **FKR resistive tearing growth rate** $\gamma_{\mathrm{tear}}$ and **growth time** $\tau_{\mathrm{tear}}$ in terms of the Lundquist number $S = \tau_R / \tau_A \gg 1$:

$$
\tau_{\mathrm{tear}} \sim \tau_R^{3/5}\,\tau_A^{2/5} = \tau_A\,S^{3/5}, \qquad \delta \sim a\,S^{-2/5}.
$$

Because $3/5 + 2/5 = 1$, resistive tearing grows **orders of magnitude slower** than an ideal kink ($\tau_A$) yet **orders of magnitude faster** than global resistive decay ($\tau_R$)! Once a magnetic island of radial width $w$ opens at $q = 2/1$ or $q = 3/2$, rapid parallel electron heat conduction short-circuits temperature across the island width, flattening the pressure profile, erasing local bootstrap current (driving a self-amplifying **neoclassical tearing mode, NTM**), and degrading energy confinement time $\tau_E$—or locking to error fields and triggering a major disruption!

## Fully worked example

Audit all four stability limits across synthetic tokamak operating points (connecting directly to Link 1 of the Week 13 capstone).

1. **Kruskal–Shafranov maximum stable current ($R_0 = 3.00\ \mathrm{m}$, $a = 1.00\ \mathrm{m}$, $B_0 = 6.00\ \mathrm{T}$, circular $q_{\min} = 3.00$):**

$$
I_{\max} = \frac{5\,(1.00)^2(6.00)}{(3.00)(3.00)} = 3.333\ \mathrm{MA}.
$$

   Boosting toroidal field $50\%$ to $B_0 = 9.00\ \mathrm{T}$ raises Kruskal–Shafranov current capacity proportionally to $I_{\max} = 5.000\ \mathrm{MA}$ (and vertical elongation $\kappa = 1.80$ multiplies that further by $2.12\times$!).

2. **Troyon maximum toroidal beta and Greenwald density limit (`R_TOK_1` geometry: $a = 1.10\ \mathrm{m}$, $B_0 = 9.00\ \mathrm{T}$, $I_p = 10.0\ \mathrm{MA}$, $\beta_{N,\max} = 2.80$):**
   - No-wall Troyon ceiling:

$$
\beta_{t,\max} = 2.80\,\frac{10.0}{(1.10)(9.00)} = 2.828\%.
$$

   Since `R_TOK_1` runs at $\beta_t = 2.506\%$ ($\beta_N = 2.480 \le 2.80$), it maintains an $11.4\%$ safety margin below the Troyon ceiling.
   - Greenwald density limit:

$$
n_G = \frac{10.0}{\pi\,(1.10)^2} = \frac{10.0}{3.8013} = 2.631 \quad \left(2.631 \times 10^{20}\ \mathrm{m^{-3}}\right).
$$

   Operating at $n_{20} = 1.80$ gives $f_G = 1.80 / 2.631 = 0.684 \le 0.85$ (clean radiative margin).

3. **Troyon stability failure audit (`R_TOK_2` low-field trap: $a = 1.10\ \mathrm{m}$, $B_0 = 6.50\ \mathrm{T}$, $I_p = 10.5\ \mathrm{MA}$, $\beta_t = 4.804\%$):**

$$
\beta_N = 4.804 \times \frac{(1.10)(6.50)}{10.5} = 4.804 \times 0.68095 = 3.271 > 2.80.
$$

   Lowering $B_0$ from $9.00$ to $6.50\ \mathrm{T}$ at the same plasma kinetic pressure balloons $\beta_t$ by $(9.0/6.5)^2 = 1.92\times$ and drives $\beta_N = 3.271$ straight through the no-wall Troyon ballooning ceiling (while simultaneously crashing $q_{95} = 2.406 < 3.00$)!

4. **FKR resistive tearing growth timescale ($S = 1.00 \times 10^6$, $\tau_A = 0.200\ \mu\mathrm{s}$):**
   - Global resistive time is $\tau_R = S \tau_A = 0.200\ \mathrm{s}$.
   - Hybrid FKR tearing time:

$$
\tau_{\mathrm{tear}} = \tau_A\,S^{3/5} = (0.200 \times 10^{-6}\ \mathrm{s})\,(10^6)^{0.6} = (2.00 \times 10^{-7})(3981.07) = 7.962 \times 10^{-4}\ \mathrm{s} = 0.7962\ \mathrm{ms}.
$$

   Sub-millisecond tearing growth is slow enough for real-time magnetic feedback and localized electron-cyclotron current drive (ECCD) stabilization—unlike $0.2\ \mu\mathrm{s}$ ideal kinks!

## Regimes, assumptions, and non-operational scope boundaries

The no-wall Troyon bound ($\beta_N \approx 2.8$–$3.5$) and empirical Greenwald scaling summarize linearized ideal MHD and edge-radiation phenomenology rather than exact universal constants: close-fitting resistive walls plus active saddle-coil feedback can stabilize resistive wall modes (RWMs) above $\beta_N = 3.5$, while pellet core fueling can briefly exceed $f_G = 1$ with low edge density. Conversely, edge-localized modes (ELMs) driven by steep H-mode pedestal pressure and bootstrap currents eject periodic heat bursts onto divertor targets even when global $q_{95}$ and $\beta_N$ pass! Every MHD stability check in this personal hobby and learning open-source STEM module is a `synthetic-original` unclassified educational tool developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no nuclear or fusion reactor licensing, disruption electromagnetic load certification, ASME structural approval, PE stamp, university academic credit, or HR credentialing**.
