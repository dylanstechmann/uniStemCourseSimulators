# Heterogeneous Catalytic Microkinetics: LHHW & Eley–Rideal Rate-Determining Steps

## Learning aims

Power-law rate expressions such as $(-r_A) = k C_A^\alpha C_B^\beta$ fit narrow experimental data windows conveniently, yet they fail catastrophically whenever feed composition shifts across surface-coverage regimes—for instance, when strong reactant self-adsorption turns an apparent positive reaction order into a negative order, or when accumulating product competes for active sites and slows conversion long before thermodynamic equilibrium is reached. Mechanistic heterogeneous kinetics replaces empirical power laws with elementary catalytic cycles composed of adsorption, surface reaction, and product desorption steps. This module derives **Langmuir–Hinshelwood–Hougen–Watson (LHHW)** rate laws for single-site unimolecular, dual-site bimolecular, and product-inhibited mechanisms, contrasts LHHW kinetics against **Eley–Rideal** fluid-to-surface reaction pathways, connects thermodynamic quasi-equilibrium assumptions (QEA) to microkinetic pseudo-steady-state approximations (PSSA), and derives exact formulas for apparent reaction order and apparent activation energy showing how exothermic adsorption enthalpy lowers observed activation barriers.

## Elementary catalytic cycles and kinetic approximations

Every heterogeneous catalytic turnover closes a closed sequence of elementary surface events so that active sites $*$ are regenerated identically after each cycle:
1. **Reactant adsorption:** $A + * \rightleftharpoons A^*$ (and optionally $B + * \rightleftharpoons B^*$).
2. **Surface reaction:** Either unimolecular rearrangement ($A^* \rightleftharpoons B^*$), dual-site bimolecular coupling between two adsorbed species ($A^* + B^* \rightleftharpoons C^* + *$), or Eley–Rideal impact of a fluid-phase reactant onto an adsorbed species ($A^* + B \rightleftharpoons C^*$).
3. **Product desorption:** $B^* \rightleftharpoons B + *$ (or $C^* \rightleftharpoons C + *$).

Because the surface intermediate coverages ($\theta_{A*}, \theta_{B*}, \dots$) are rarely measurable directly during steady-state flow operation, reaction engineers eliminate unobservable surface coverages in favor of measurable bulk concentrations ($C_A, C_B, C_C$) using two complementary mathematical tools:
- **Rate-Determining Step (RDS) / Quasi-Equilibrium Approximation (QEA):** One elementary step possesses a vastly higher free-energy transition barrier than all other steps in the cycle. Every non-RDS adsorption and desorption step stays nearly at thermodynamic equilibrium ($r_{\mathrm{fwd}} \approx r_{\mathrm{rev}}$, fixing $\theta_i = K_i C_i \theta_*$), while the single slow RDS governs net turnover rate.
- **Pseudo-Steady-State Approximation (PSSA):** When two steps share comparable barriers (no single RDS exists), net rates of formation of all surface intermediates are set to zero ($d\theta_i / dt = 0$) and solved simultaneously with total site conservation $\theta_* + \sum \theta_i = 1$. In modern microkinetic modeling, Campbell's **Degree of Rate Control** ($X_{\mathrm{RC},i} = \partial \ln r / \partial \ln k_i$ at fixed equilibrium constants $K_i$) quantifies continuously how strongly each step controls overall flux, collapsing to $X_{\mathrm{RC},\mathrm{RDS}} = 1$ in the strict RDS limit.

## Derivation: LHHW, dual-site, Eley–Rideal, and apparent kinetic parameters

### 1. Single-site unimolecular LHHW (surface reaction RDS)

Consider irreversible benign catalytic isomerization $A \to B$ over uniform single sites $*$:

$$
\text{(1) } A + * \rightleftharpoons A^* \ (K_A), \qquad \text{(2) } A^* \xrightarrow{k_s} B^* \ (\text{RDS}), \qquad \text{(3) } B^* \rightleftharpoons B + * \ (K_B^{-1}).
$$

Under QEA for steps (1) and (3), $\theta_A = K_A C_A \theta_*$ and $\theta_B = K_B C_B \theta_*$ (where $K_B$ is the product *adsorption* equilibrium constant $B + * \rightleftharpoons B^*$). Site conservation $\theta_* + \theta_A + \theta_B = 1$ determines the vacant fraction:

$$
\theta_* = \frac{1}{1 + K_A C_A + K_B C_B}.
$$

Evaluating the irreversible surface-reaction RDS rate $r = k_s C_t \theta_A$ and defining lumped rate constant $k_{\mathrm{rxn}} = k_s C_t$ ($\mathrm{mol/(kg_{cat}\cdot s)}$) yields the canonical **single-site LHHW rate law**:

$$
r_{\mathrm{LHHW},1} = \frac{k_{\mathrm{rxn}} K_A C_A}{1 + K_A C_A + K_B C_B}.
$$

When product $B$ binds weakly ($K_B C_B \ll 1$), this simplifies to the classical Michaelis–Menten-like single-site rational form:

$$
r = \frac{k_{\mathrm{rxn}} K_A C_A}{1 + K_A C_A}.
$$

Notice the two clean asymptotic regimes: at low reactant concentration ($K_A C_A \ll 1$), $r \approx (k_{\mathrm{rxn}} K_A) C_A$ is **first-order** in $A$; at saturating reactant concentration ($K_A C_A \gg 1$), $\theta_A \to 1$ and $r \approx k_{\mathrm{rxn}}$ becomes **zero-order** in $A$ because every active site is already occupied!

### 2. Dual-site bimolecular LHHW and volcanic rate maxima

Now consider bimolecular catalytic coupling $A + B \to C$ requiring *both* reactants to adsorb competitively on identical sites before reacting on adjacent neighbors ($A^* + B^* \xrightarrow{k_s} C^* + *$):

$$
\theta_A = K_A C_A \theta_*, \qquad \theta_B = K_B C_B \theta_*, \qquad \theta_* = \frac{1}{1 + K_A C_A + K_B C_B + K_C C_C}.
$$

Because the bimolecular surface step scales with the product of adjacent coverages $\theta_A \theta_B$, substituting $\theta_*$ squares the inhibition denominator (defining $k_2 = k_s C_t$):

$$
r_{\mathrm{LHHW},2} = k_2\,\theta_A\,\theta_B = \frac{k_2\,K_A K_B\,C_A C_B}{(1 + K_A C_A + K_B C_B + K_C C_C)^2}.
$$

Differentiating $r_{\mathrm{LHHW},2}$ with respect to $C_A$ at fixed $C_B$ and $C_C = 0$ exposes a hallmark non-monotonic **volcanic rate maximum**:

$$
\frac{\partial r_{\mathrm{LHHW},2}}{\partial C_A} = 0 \iff 1 + K_B C_B - K_A C_A = 0 \iff K_A C_A = 1 + K_B C_B.
$$

Below this peak ($K_A C_A < 1 + K_B C_B$), adding more $A$ raises $\theta_A$ faster than it displaces $B$, so the apparent order in $A$ is positive ($0 < n_A < +1$). Above the peak ($K_A C_A > 1 + K_B C_B$), excessive $A$ starves the surface of $B^*$, turning the apparent reaction order in $A$ **negative** (approaching $-1$ as $K_A C_A \to \infty$)!

### 3. Eley–Rideal pathway contrast

In an **Eley–Rideal (ER)** mechanism, only species $A$ adsorbs onto the surface ($A + * \rightleftharpoons A^*$), while fluid-phase $B$ reacts directly upon collision without occupying a surface site ($A^* + B(f) \xrightarrow{k_{\mathrm{ER}}} C^*$):

$$
r_{\mathrm{ER}} = \frac{k_{\mathrm{ER}} K_A C_A C_B}{1 + K_A C_A + K_C C_C}.
$$

Comparing $r_{\mathrm{ER}}$ against $r_{\mathrm{LHHW},2}$ provides a decisive diagnostic test: in Eley–Rideal kinetics, the reaction rate rises **strictly linearly and monotonically** with $C_B$ across all concentrations (never saturating or turning negative in $C_B$), whereas in competitive dual-site LHHW kinetics, high $C_B$ eventually crowds out $A^*$ and bends the rate downward!

### 4. Apparent reaction order and apparent activation energy

Taking logarithmic derivatives of the clean single-site LHHW rate $r = k_{\mathrm{rxn}} K_A C_A / (1 + K_A C_A)$ reveals how surface thermodynamics masquerades inside empirical measurements:

$$
n_{\mathrm{app},A} = \frac{\partial \ln r}{\partial \ln C_A} = \frac{1}{1 + K_A C_A} = 1 - \theta_A = \theta_*.
$$

Similarly, writing $k_{\mathrm{rxn}}(T) = A_s \exp(-E_s / (R_g T))$ and $K_A(T) = K_{A,0} \exp(-\Delta H_{\mathrm{ads},A} / (R_g T))$, differentiating $\ln r$ with respect to $-1/(R_g T)$ gives the **apparent activation energy** $E_{\mathrm{app}}$:

$$
E_{\mathrm{app}} = -R_g \frac{\partial \ln r}{\partial (1/T)} = E_s + (1 - \theta_A)\,\Delta H_{\mathrm{ads},A}.
$$

Because chemisorption is exothermic ($\Delta H_{\mathrm{ads},A} < 0$), $E_{\mathrm{app}}$ is **smaller** than the true surface reaction barrier $E_s$ whenever the surface is not fully saturated! In the low-coverage Henry limit ($\theta_A \to 0$), $E_{\mathrm{app}} = E_s + \Delta H_{\mathrm{ads},A}$ (which can even become slightly negative if $|\Delta H_{\mathrm{ads},A}| > E_s$—raising temperature then *slows* the reaction by desorbing reactant faster than $k_s$ accelerates!). Conversely, at high coverage ($\theta_A \to 1$), $E_{\mathrm{app}} \to E_s$ recovers the true surface barrier directly.

## Fully worked example

Evaluate synthetic catalytic rate laws for a benign porous solid catalyst operating at $T = 480\ \mathrm{K}$ with negligible external or intraparticle transport resistance.

1. **Single-site unimolecular LHHW rate:**
   Given $k_{\mathrm{rxn}} = 0.0800\ \mathrm{mol/(kg_{cat}\cdot s)}$, $K_A = 2.50\ \mathrm{m^3/mol}$, and reactant concentration $C_A = 0.800\ \mathrm{mol/m^3}$ (negligible product inhibition $K_B C_B \approx 0$):
   - Dimensionless adsorption group $K_A C_A = 2.50 \times 0.800 = 2.00$, surface coverage $\theta_A = 2.00 / 3.00 = 0.6667$, and apparent order $n_{\mathrm{app},A} = 1 - 0.6667 = 0.3333$.
   - Rate:
     $$
     r = \frac{0.0800 \times 2.50 \times 0.800}{1 + 2.50 \times 0.800} = \frac{0.1600}{3.000} = 0.05333\ \mathrm{mol/(kg_{cat}\cdot s)}.
     $$
   - Doubling reactant concentration to $C_A = 1.60\ \mathrm{mol/m^3}$ ($K_A C_A = 4.00$) lifts rate only $+20.0\%$ to $r = 0.0800(4.00)/5.00 = 0.06400\ \mathrm{mol/(kg_{cat}\cdot s)}$, reflecting partial site saturation.

2. **Product-inhibited LHHW rate drop:**
   If reactant is held at $K_A C_A = 1.00$ ($k_{\mathrm{rxn}} = 0.0800\ \mathrm{mol/(kg\cdot s)}$, initial inhibitor-free rate $r_0 = 0.0800(1.00)/2.00 = 0.04000\ \mathrm{mol/(kg\cdot s)}$) and accumulating product reaches $K_B C_B = 4.00$:
   $$
   r_{\mathrm{inh}} = \frac{0.0800 \times 1.00}{1 + 1.00 + 4.00} = \frac{0.0800}{6.00} = 0.01333\ \mathrm{mol/(kg\cdot s)},
   $$
   a $66.7\%$ rate loss caused strictly by competitive site blocking, not catalyst destruction.

3. **Dual-site bimolecular LHHW vs. Eley–Rideal rates:**
   - For competitive dual-site coupling with $k_2 = 0.400\ \mathrm{mol/(kg\cdot s)}$, $K_A C_A = 2.00$, $K_B C_B = 1.00$, and $K_C C_C = 0$:
     $$
     r_{\mathrm{LHHW},2} = \frac{0.400 \times 2.00 \times 1.00}{(1 + 2.00 + 1.00)^2} = \frac{0.800}{16.00} = 0.0500\ \mathrm{mol/(kg\cdot s)}.
     $$
     Notice $K_A C_A = 2.00 = 1 + K_B C_B$, placing this operating point right on the volcanic rate peak! Raising $K_A C_A$ further to $5.00$ would *reduce* the rate to $0.400(5.00)(1.00)/7^2 = 0.0408\ \mathrm{mol/(kg\cdot s)}$.
   - By contrast, for an Eley–Rideal mechanism with $k_{\mathrm{ER}} = 0.0500\ \mathrm{m^3/(kg\cdot s)}$, $K_A = 4.00\ \mathrm{m^3/mol}$, $C_A = 0.750\ \mathrm{mol/m^3}$, and $C_B = 1.20\ \mathrm{mol/m^3}$ ($K_A C_A = 3.00$):
     $$
     r_{\mathrm{ER}} = \frac{0.0500 \times 4.00 \times 0.750 \times 1.20}{1 + 4.00 \times 0.750} = \frac{0.1800}{4.00} = 0.0450\ \mathrm{mol/(kg\cdot s)}.
     $$

4. **Low-coverage apparent activation energy:**
   For intrinsic surface reaction barrier $E_s = 92.0\ \mathrm{kJ/mol}$ and exothermic reactant chemisorption enthalpy $\Delta H_{\mathrm{ads},A} = -38.0\ \mathrm{kJ/mol}$, the low-coverage ($\theta_A \to 0$) apparent activation energy drops to
   $$
   E_{\mathrm{app}} = 92.0 + (-38.0) = 54.0\ \mathrm{kJ/mol}.
   $$

## Regimes, assumptions, and non-operational scope boundaries

Fitting an algebraic LHHW rate law to differential conversion data is notoriously prone to **parameter non-identifiability**: multiple competing RDS assumptions (adsorption-limited, surface-reaction-limited, or desorption-limited) often yield indistinguishable residuals across narrow composition spans unless concentrations are varied independently over orders of magnitude and temperature-dependent adsorption constants obey thermodynamic consistency bounds (Boudart–Mears–Vannice entropy rules verifying $-\Delta S_{\mathrm{ads}}^\circ$ lies within physically permissible translational entropy loss). Moreover, real catalytic surfaces exhibit coverage-dependent lateral repulsions, multi-site ensembles (terrace vs. step/corner atoms), and surface reconstruction under reactive atmospheres that go beyond mean-field uniform-site LHHW models. All mechanisms and parameters in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational constructions (`unreviewed`, `formative-only`) and confer **no hazardous or regulated chemical synthesis recipe, industrial plant or pressure-vessel operating approval, PE stamp, academic credit, or HR credentialing**.
