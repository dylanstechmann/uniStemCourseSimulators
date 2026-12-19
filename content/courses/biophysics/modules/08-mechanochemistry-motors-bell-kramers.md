# Mechanochemistry & Molecular Motors: Kramers Escape, Bell Unbinding & Brownian Ratchets

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. First-Principles Derivation: Kramers Escape, Bell Tilting & Evans–Ritchie Force Spectroscopy

### 1.1 Overdamped 1D Kramers Diffusive Barrier-Crossing Rate
Macromolecular bond rupture and protein unfolding proceed as overdamped Brownian diffusion along a reaction coordinate $x$ over a 1D potential of mean force $U(x)$ separating a bound well at $x_0$ from a barrier peak at $x_b$ ($\Delta G^\ddagger = U(x_b) - U(x_0) \gg k_B T$). With solvent drag $\gamma$ and Einstein diffusivity $D = k_B T / \gamma$, the probability density $P(x, t)$ obeys the 1D Smoluchowski continuity equation $\partial_t P = -\partial_x J$, where the probability flux is:

$$J = -D\left(\frac{\partial P}{\partial x} + \frac{U'(x)}{k_B T} P\right) = -D e^{-\beta U(x)} \frac{\partial}{\partial x}\!\left(P(x) e^{\beta U(x)}\right), \qquad \beta = \frac{1}{k_B T}.$$

In quasi-steady escape ($J = \text{const}$ across the barrier) with an absorbing sink past $x_b$ ($P(x_{\text{sink}}) = 0$), multiply by $e^{\beta U(x)}/D$ and integrate from the well bottom $x_0$ to $x_{\text{sink}}$:

$$\frac{J}{D} \int_{x_0}^{x_{\text{sink}}} e^{\beta U(x)}\,dx = P(x_0) e^{\beta U(x_0)}.$$

Because the barrier is high ($\beta \Delta G^\ddagger \gg 1$), the bound well remains in local Boltzmann equilibrium $P(x) \approx P(x_0) e^{-\beta(U(x) - U(x_0))}$, giving total bound population $p_{\text{bound}} = \int_{\text{well}} P(x)\,dx \approx P(x_0) e^{\beta U(x_0)} \int_{\text{well}} e^{-\beta U(x)}\,dx$. Taking the ratio $k_0 = J / p_{\text{bound}}$ yields the exact integral form of Kramers' escape rate:

$$k_0 = \frac{D}{\left(\int_{\text{well}} e^{-\beta U(x)}\,dx\right)\left(\int_{\text{barrier}} e^{+\beta U(x)}\,dx\right)}.$$

Expanding harmonically around the well ($U(x) \approx U(x_0) + \frac{1}{2}\kappa_0(x - x_0)^2$) and inverted barrier ($U(x) \approx U(x_b) - \frac{1}{2}\kappa_b(x - x_b)^2$), the two Gaussian Laplace integrals evaluate to $\sqrt{2\pi / (\beta \kappa_0)}\,e^{-\beta U(x_0)}$ and $\sqrt{2\pi / (\beta \kappa_b)}\,e^{\beta U(x_b)}$, yielding the **overdamped Kramers escape rate**:

$$k_0 = \frac{\sqrt{\kappa_0 \kappa_b}}{2\pi \gamma} \exp\!\left(-\frac{\Delta G^\ddagger}{k_B T}\right).$$

Unlike gas-phase transition-state theory ($k_B T / h$), the Kramers prefactor scales inversely with solvent viscosity ($\gamma^{-1} \propto \eta^{-1}$), reflecting diffusive recrossings at the barrier crest.

### 1.2 Bell Tilted-Landscape Off-Rate
Applying a constant pulling force $F$ along $x$ tilts the free-energy profile to $U_F(x) = U(x) - F x$. For a sharp, brittle barrier whose transition-state distance $x^\ddagger = x_b - x_0$ does not shift under load, mechanical work lowers the barrier linearly ($\Delta G^\ddagger(F) = \Delta G^\ddagger(0) - F x^\ddagger$), yielding **Bell's slip-bond law** (1978):

$$k_{\text{off}}(F) = k_0 \exp\!\left(\frac{F x^\ddagger}{k_B T}\right) = k_0 \exp\!\left(\frac{F}{F_b}\right), \qquad F_b \equiv \frac{k_B T}{x^\ddagger}, \qquad \tau(F) = \frac{1}{k_{\text{off}}(F)}.$$

Pulling at $F = F_b \ln 2 \approx 0.693\,F_b$ halves the bond lifetime; $F = F_b$ accelerates rupture by $e \approx 2.718$.

### 1.3 Evans–Ritchie Dynamic Force Spectroscopy Survival Integration
In atomic force microscopy or optical-trap pulling ramps, force increases linearly with time at constant loading rate $\dot{F} = dF/dt$, so $F(t) = \dot{F} t$. The survival probability $S(t)$ of an intact bond obeys the first-order hazard ODE $\frac{dS}{dt} = -k_{\text{off}}(F(t)) S(t)$. Changing variables from $t$ to $F$ ($dt = dF / \dot{F}$):

$$\frac{dS}{dF} = -\frac{k_0}{\dot{F}} \exp\!\left(\frac{F x^\ddagger}{k_B T}\right) S(F).$$

Separating variables and integrating from $F = 0$ ($S(0) = 1$) to $F$ gives the closed-form survival probability and rupture-force distribution $p(F) = -dS/dF$:

$$S(F) = \exp\!\left[-\frac{k_0 k_B T}{\dot{F} x^\ddagger}\left(e^{F x^\ddagger / (k_B T)} - 1\right)\right], \qquad p(F) = \frac{k_0}{\dot{F}} e^{F x^\ddagger / (k_B T)} S(F).$$

To locate the **most-probable rupture force** $F^*(\dot{F})$ (mode of $p(F)$), set $\frac{d\ln p(F)}{dF}\big|_{F^*} = 0$:

$$\frac{x^\ddagger}{k_B T} - \frac{k_0}{\dot{F}} \exp\!\left(\frac{F^* x^\ddagger}{k_B T}\right) = 0 \implies F^*(\dot{F}) = \frac{k_B T}{x^\ddagger} \ln\!\left(\frac{\dot{F} x^\ddagger}{k_0 k_B T}\right) = F_b \ln\!\left(\frac{\dot{F}}{k_0 F_b}\right),$$

valid whenever $\dot{F} > k_0 F_b$ (so $F^* > 0$). Thus, pulling tenfold faster raises the most-probable rupture force linearly on a semi-log plot by $F_b \ln(10) \approx 2.303\,F_b$: the slope of $F^*$ vs. $\ln \dot{F}$ directly measures $k_B T / x^\ddagger$, while the $\dot{F}$-intercept determines $k_0$.

## 2. Molecular Motors, Stall Force, and Thermodynamic Efficiency

Cytoskeletal motors (kinesin, myosin, dynein) convert chemical free energy $\Delta \mu_{\text{ATP}} \approx 80\text{–}100\text{ pN}\cdot\text{nm}$ ($20\text{–}24\,k_B T$) into mechanical work $F_{\text{load}}\delta$ per discrete step $\delta$ at $Re \ll 1$ by rectifying unbiased thermal diffusion (**Brownian ratchet** / power-stroke cycles) rather than coasting on inertia. For a tightly coupled 1-to-1 motor, the second law bounds stall force by $F_{\text{stall}} \le \Delta\mu_{\text{ATP}} / \delta$ (e.g., $\le 12.5\text{ pN}$ for $\delta = 8\text{ nm}$ at $100\text{ pN}\cdot\text{nm}$), defining mechanochemical efficiency $\eta = F_{\text{load}}\delta / \Delta\mu_{\text{ATP}}$.

In a reversible two-state stepping cycle with load-splitting distances $\delta_+ + \delta_- = \delta$, opposing load tilts the forward and backward barriers asymmetrically via $k_+(F) = k_+^0 e^{-F \delta_+ / (k_B T)}$ and $k_-(F) = k_-^0 e^{+F \delta_- / (k_B T)}$. The load-distribution factor $\theta \equiv \delta_+ / \delta \in [0, 1]$ controls the shape of the force–velocity curve $v(F) = \delta[k_+(F) - k_-(F)]$ (convex when $\theta$ is small, concave when $\theta \to 1$), yet cancels completely at stall ($k_+(F_{\text{stall}}) = k_-(F_{\text{stall}})$):

$$F_{\text{stall}} = \frac{k_B T}{\delta}\ln\!\left(\frac{k_+^0}{k_-^0}\right), \qquad v(F) = \delta\left[k_+(F) - k_-(F)\right].$$

Thus stall force is purely thermodynamic (governed by $\ln(k_+^0/k_-^0) = \Delta\mu_{\text{eff}} / k_B T$), whereas unloaded velocity $v(0) = \delta(k_+^0 - k_-^0)$ and force–velocity curvature are kinetic.

## 3. Quantitative Scaling & Regime Comparison

| Mechanochemical Regime | Governing Condition | Rate / Force Law | Physical / Biophysical Signature |
| --- | --- | --- | --- |
| Zero-force Kramers escape | $F = 0,\; \Delta G^\ddagger \gg k_B T$ | $k_0 = \frac{\sqrt{\kappa_0 \kappa_b}}{2\pi\gamma} e^{-\Delta G^\ddagger/(k_B T)}$ | Rate scales as $\eta^{-1}$ (overdamped solvent drag) |
| Constant-force Bell slip bond | $F \ll \Delta G^\ddagger / x^\ddagger$ | $k_{\text{off}}(F) = k_0 e^{F x^\ddagger / (k_B T)}$ | Lifetime halves every $\Delta F = F_b \ln 2$ |
| Dynamic force ramp (Evans–Ritchie) | $\dot{F} > k_0 k_B T / x^\ddagger$ | $F^* = \frac{k_B T}{x^\ddagger}\ln\!\left(\frac{\dot{F} x^\ddagger}{k_0 k_B T}\right)$ | Linear $F^*$ vs. $\ln\dot{F}$ slope $= F_b$ |
| Catch-bond regime | Two-pathway / allosteric barrier | $dk_{\text{off}}/dF < 0$ at low $F$, then slip | Selectin / integrin adhesion strengthened by shear |
| High-force barrier softening | $F \to F_c$ (cusp/cubic DHS) | $x^\ddagger(F)$ shrinks; curvature shifts $\Delta G^\ddagger(F)$ | Upward curvature of $F^*$ vs. $\ln\dot{F}$ |
| Tight-coupled motor stall | $k_+(F_{\text{stall}}) = k_-(F_{\text{stall}})$ | $F_{\text{stall}} = \frac{k_B T}{\delta}\ln(k_+^0/k_-^0) \le \frac{\Delta\mu_{\text{ATP}}}{\delta}$ | Kinesin $\delta = 8\text{ nm}$, $F_{\text{stall}} \approx 6\text{–}7\text{ pN}$ ($\eta \approx 50\%$) |

## 4. Worked Example: Synthetic Bell Rupture, Evans–Ritchie Ramp & Motor Stall

Suppose a synthetic tether bond `SynthBond-8` obeys Bell's law with $k_0 = 0.040\text{ s}^{-1}$ and $x^\ddagger = 0.70\text{ nm}$ at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$).

1. **Thermal force scale:** $F_b = \frac{4.114}{0.70} = 5.877\text{ pN}$.
2. **Constant-force off-rate at $F = 11.754\text{ pN}$ ($F/F_b = 2.00$):**
   $$k_{\text{off}} = 0.040\, e^{2.00} = 0.2956\text{ s}^{-1}, \qquad \tau = \frac{1}{0.2956} = 3.383\text{ s}.$$
3. **Dynamic force ramp at $\dot{F} = 50.0\text{ pN/s}$:**
   $$F^* = 5.877 \ln\!\left(\frac{50.0}{0.040 \times 5.877}\right) = 5.877 \ln(212.7) = 31.50\text{ pN}.$$
4. **Synthetic motor stall:** `SynthMotor-8` ($\delta = 8.0\text{ nm}$, $\Delta\mu_{\text{ATP}} = 88.0\text{ pN}\cdot\text{nm}$, $k_+^0 / k_-^0 = 5.0 \times 10^4$) has $k_B T / \delta = 0.51425\text{ pN}$, yielding $F_{\text{stall}} = 0.51425\ln(5.0 \times 10^4) = 5.564\text{ pN}$ and $\eta_{\text{stall}} = (5.564 \times 8.0)/88.0 = 50.6\%$.

## 5. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **Compliant barriers (Dudko–Hummer–Szabo curvature):** On smooth potentials (cubic or cusp barriers), high load moves the well minimum and transition state closer together, shrinking $x^\ddagger(F)$ and producing concave-up $F^*$ vs. $\ln\dot{F}$ curves that Bell's linear fit misinterprets as multiple barriers.
- **Tether and linker compliance altering effective loading rate:** A soft WLC polymer linker or optical trap lowers instantaneous loading rate $\dot{F}_{\text{eff}} = k_{\text{eff}}(F) v_{\text{pull}}$ at low force, violating constant-$\dot{F}$ Evans–Ritchie assumptions unless force-dependent stiffness is deconvolved.
- **Rebinding and multi-bond parallel loading:** At slow loading rates ($\dot{F} \lesssim k_0 F_b$), near-equilibrium rebinding flattens $F^*(\dot{F})$, while accidental attachment of two parallel tethers doubles apparent rupture force and biases inferred $x^\ddagger$ downward by half.
- **Loose mechanochemical coupling and futile hydrolysis:** Motors exhibiting back-slippage or load-induced premature detachment decouple ATP consumption from stepping, depressing observed $F_{\text{stall}}$ below the tight-coupling $\Delta\mu_{\text{ATP}}/\delta$ ceiling.

All parameters are synthetic teaching models with no clinical or wet-lab protocol claims.
