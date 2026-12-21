# Particle Work–Energy, Conservative Potentials, Power, and Efficiency

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Work of a Force and Energy Balance Overview

When a particle's motion is governed by position-dependent forces (gravity, elastic springs, electrostatic fields) and we seek speeds or turning distances rather than elapsed time $t$, integrating Newton's second law spatially eliminates time and converts vector differential equations into a single scalar energy balance. The mechanical work $U_{1\to 2}$ performed by a force $\mathbf{F}$ along an oriented path $\mathcal{C}$ from $\mathbf{r}_1$ to $\mathbf{r}_2$ is the line integral:

$$U_{1\to 2} = \int_{\mathcal{C}} \mathbf{F}\cdot d\mathbf{r} = \int_{s_1}^{s_2} F_t\,ds.$$

Two structural consequences appear immediately: constraint forces acting strictly perpendicular to the instantaneous path ($\mathbf{N}\cdot d\mathbf{r} = 0$, such as smooth track reactions or magnetic Lorentz forces) perform **zero work**, whereas sliding Coulomb friction ($\mathbf{F}_f = -\mu_k N\,\hat{\mathbf{e}}_t$) always opposes velocity and performs strictly negative dissipative work $U_f = -\int \mu_k N\,ds$.

## 2. First-Principles Derivation: Work–Energy Theorem, Conservative Fields, Equilibrium Stability, and Dissipation

### 2.1 Line-Integral Derivation of the Work–Energy Theorem

Start from Newton's second law for a constant-mass particle $\mathbf{F}_{\text{net}} = m\,d\mathbf{v}/dt$ in an inertial frame and take the inner product with infinitesimal displacement $d\mathbf{r} = \mathbf{v}\,dt$ along the particle's actual trajectory $\mathcal{C}$ between states $1$ and $2$:

$$\int_{\mathbf{r}_1}^{\mathbf{r}_2} \mathbf{F}_{\text{net}}\cdot d\mathbf{r} = \int_{t_1}^{t_2} m\,\frac{d\mathbf{v}}{dt}\cdot\mathbf{v}\,dt.$$

Apply the product rule to the scalar squared speed $\mathbf{v}\cdot\mathbf{v} = v^2$:

$$\frac{d}{dt}\left(\frac{1}{2}m\,\mathbf{v}\cdot\mathbf{v}\right) = \frac{1}{2}m\left(\frac{d\mathbf{v}}{dt}\cdot\mathbf{v} + \mathbf{v}\cdot\frac{d\mathbf{v}}{dt}\right) = m\,\frac{d\mathbf{v}}{dt}\cdot\mathbf{v}.$$

The time integrand is therefore an exact differential $dT$, where $T = \frac{1}{2}m v^2$ is the particle's kinetic energy. By the fundamental theorem of calculus:

$$\sum U_{1\to 2} = \int_{t_1}^{t_2} d\!\left(\frac{1}{2}m v^2\right) = \frac{1}{2}m v_2^2 - \frac{1}{2}m v_1^2 = T_2 - T_1 \implies T_1 + \sum U_{1\to 2} = T_2.$$

Notice why normal constraint forces drop out automatically: writing $\mathbf{F}_{\text{net}} = F_t\hat{\mathbf{e}}_t + F_n\hat{\mathbf{e}}_n + F_b\hat{\mathbf{e}}_b$ and $d\mathbf{r} = ds\,\hat{\mathbf{e}}_t$ isolates $\mathbf{F}_{\text{net}}\cdot d\mathbf{r} = F_t\,ds$, proving that work alters only speed $v$ while purely normal forces alter only direction.

### 2.2 Curl-Free Condition for Conservative Potentials ($\mathbf{F} = -\nabla V$)

A static force field $\mathbf{F}(\mathbf{r})$ is **conservative** if its work $U_{1\to 2}$ depends solely on endpoints $(\mathbf{r}_1, \mathbf{r}_2)$ and is independent of the connecting path $\mathcal{C}$—equivalently, the net work around every closed loop $\Gamma$ vanishes ($\oint_\Gamma \mathbf{F}\cdot d\mathbf{r} = 0$). Applying **Stokes's theorem** to any smooth oriented surface $\Sigma$ bounded by $\Gamma = \partial\Sigma$ in a simply connected domain gives:

$$\oint_{\partial\Sigma} \mathbf{F}\cdot d\mathbf{r} = \iint_\Sigma (\nabla \times \mathbf{F})\cdot d\mathbf{A}.$$

Because this vanishes for every arbitrary loop and surface patch, a continuously differentiable force field on a simply connected region is conservative **if and only if it is curl-free**:

$$\nabla \times \mathbf{F} = \mathbf{0} \iff \mathbf{F}(\mathbf{r}) = -\nabla V(\mathbf{r}),$$

where the scalar **potential energy** is defined uniquely up to an additive datum constant by $V(\mathbf{r}) = -\int_{\mathbf{r}_{\text{ref}}}^{\mathbf{r}} \mathbf{F}\cdot d\mathbf{r}'$. Consequently, conservative work collapses to endpoint potential difference $U_{1\to 2}^{\text{cons}} = -\int_1^2 \nabla V \cdot d\mathbf{r} = V_1 - V_2$. Canonical engineering potentials include uniform gravity $V_g = mgy$ ($\mathbf{F}_g = -mg\hat{\mathbf{j}}$) and ideal linear springs $V_e = \frac{1}{2}k\delta^2$ with stretch/compression $\delta = L - L_0$ (symmetric in tension and compression). Splitting total work into conservative and non-conservative parts ($U_{1\to 2}^{\text{nc}}$) gives the full mechanical energy balance:

$$T_1 + V_1 + U_{1\to 2}^{\text{nc}} = T_2 + V_2.$$

### 2.3 Equilibrium Stability and Small-Oscillation Curvature ($d^2 V/dq^2$)

For a one-degree-of-freedom conservative system described by generalized coordinate $q$ with kinetic energy $T = \frac{1}{2}m\dot{q}^2$ and potential $V(q)$, the net generalized force is $F(q) = -dV/dq$. Static equilibrium points $q^*$ satisfy zero force:

$$\left.\frac{dV}{dq}\right|_{q^*} = 0.$$

To determine dynamic stability under small perturbations $\eta(t) = q(t) - q^*$, expand $V(q)$ in a Taylor series about $q^*$:

$$V(q^* + \eta) = V(q^*) + \underbrace{V'(q^*)}_{=0}\eta + \frac{1}{2}V''(q^*)\,\eta^2 + \mathcal{O}(\eta^3).$$

Differentiating with respect to $\eta$ gives the linearized restoring force $F \approx -V''(q^*)\,\eta$, so Newton's second law becomes:

$$m\ddot{\eta} + V''(q^*)\,\eta = 0.$$

The sign of the second derivative $V''(q^*) = d^2V/dq^2|_{q^*}$ partitions equilibrium behavior rigorously:
- **Locally stable ($V''(q^*) > 0$, potential well):** Solutions oscillate boundedly as $\eta(t) = A\cos(\omega_0 t) + B\sin(\omega_0 t)$ with exact small-oscillation angular frequency $\omega_0 = \sqrt{V''(q^*)/m}$.
- **Unstable ($V''(q^*) < 0$, potential hilltop):** Setting $\lambda = \sqrt{|V''(q^*)|/m}$ yields hyperbolic growth $\eta(t) = C_1 e^{+\lambda t} + C_2 e^{-\lambda t}$, driving any generic tiny disturbance exponentially away from $q^*$.
- **Higher-order / neutral ($V''(q^*) = 0$):** Linear analysis is inconclusive; stability depends on the first nonvanishing higher derivative (odd order $\implies$ unstable inflection; even order $> 0$ $\implies$ nonlinearly stable).

### 2.4 Dissipative Work Loss and Instantaneous Power

Differentiating total mechanical energy $E = T + V$ with respect to time gives the **power balance**:

$$\frac{dE}{dt} = \frac{d(T + V)}{dt} = \mathbf{F}_{\text{nc}}\cdot\mathbf{v} = P_{\text{nc}}.$$

For passive dissipative mechanisms—sliding Coulomb friction ($\mathbf{F}_f = -\mu_k N\,\hat{\mathbf{e}}_t$, giving $\dot{E}_{\text{diss}} = -\mu_k N\,v \le 0$) or linear viscous drag ($\mathbf{F}_d = -c\mathbf{v}$, giving $\dot{E}_{\text{diss}} = -c v^2 \le 0$)—the dissipation rate is strictly non-positive, confirming irreversible conversion of mechanical energy into thermal energy along the path. Because $U_f = -\int \mu_k N\,ds$ scales with arc length rather than endpoints, the work around a closed cycle is strictly negative ($\oint \mathbf{F}_f \cdot d\mathbf{r} < 0$), proving non-conservatism.

For an active motor or hoist delivering mechanical output power $P_{\text{out}} = \mathbf{F}_{\text{load}}\cdot\mathbf{v}$ across a drivetrain of efficiency $\eta = P_{\text{out}}/P_{\text{in}} \in (0, 1]$, input power is $P_{\text{in}} = P_{\text{out}}/\eta$. Lifting mass $m$ upward at speed $v$ with acceleration $a$ requires cable tension $T = m(g + a)$, yielding $P_{\text{in}} = m(g+a)v / \eta$.

## 3. Quantitative Scaling and Regime Comparison

| Energy / Force Mechanism | Potential $V(q)$ or Work $U$ | Path Independence & Curl | Stability / Dissipation Signature | Engineering Scaling Behavior |
| --- | --- | --- | --- | --- |
| Uniform gravity | $V_g = mgy$ | Path-independent ($\nabla\times\mathbf{F}_g = \mathbf{0}$) | Constant downward force; no isolated well | $\Delta V_g \propto \Delta y$ linearly |
| Linear elastic spring | $V_e = \frac{1}{2}k\delta^2$ | Path-independent ($\nabla\times\mathbf{F}_e = \mathbf{0}$) | Globally stable well ($V'' = k > 0$) | Stored energy quadruples when $\delta$ doubles |
| Anharmonic / double well | $V(x) = a x^4 - b x^2$ ($a,b>0$) | Path-independent | Unstable at $x=0$; stable at $\pm\sqrt{b/(2a)}$ | Small-oscillation $\omega_0 = \sqrt{4b/m}$ |
| Sliding Coulomb friction | $U_f = -\int \mu_k N\,ds$ | Path-dependent ($\oint \mathbf{F}_f\cdot d\mathbf{r} < 0$) | Irreversible loss $\dot{E} = -\mu_k N v \le 0$ | Independent of speed; proportional to path length |
| Linear viscous damper | $U_d = -\int c v\,ds = -\int c v^2\,dt$ | Path- and rate-dependent | Irreversible loss $\dot{E} = -c v^2 \le 0$ | Quasi-static slow motion dissipates vanishing energy |

## 4. Worked Example: Sliding Block on a Rough Incline and Potential-Well Stability

First, consider a synthetic block of mass $m = 4.00\text{ kg}$ starting from rest at distance $d = 2.00\text{ m}$ up a $\theta = 30.0^\circ$ rough incline ($\mu_k = 0.150$, $g = 9.81\text{ m/s}^2$) that compresses a linear spring ($k = 1600\text{ N/m}$) by maximum amount $\delta$ before momentarily stopping ($T_1 = T_2 = 0$):
1. **Total travel distance:** $s_{\text{tot}} = d + \delta$, vertical drop $\Delta y = -(d+\delta)\sin\theta$, and normal force $N = mg\cos\theta$.
2. **Work–energy balance:**
   $$mg(d+\delta)\sin\theta - \mu_k mg\cos\theta\,(d+\delta) - \frac{1}{2}k\delta^2 = 0.$$
3. **Numerical substitution:** Effective net downhill force is $F_{\text{net}} = 4.00(9.81)(\sin 30^\circ - 0.150\cos 30^\circ) = 39.24(0.500 - 0.1299) = 14.523\text{ N}$. Solving $800\delta^2 - 14.523\delta - 29.045 = 0$ via the positive quadratic root yields:
   $$\delta = \frac{14.523 + \sqrt{14.523^2 + 4(800)(29.045)}}{1600} = 0.1999\text{ m}.$$

Second, consider a $2.00\text{ kg}$ particle in a symmetric double-well potential $V(x) = 2.00\,x^4 - 16.0\,x^2\text{ J}$. Setting $V'(x) = 8.00\,x^3 - 32.0\,x = 0$ gives equilibria at $x = 0$ ($V''(0) = -32.0 < 0$, unstable) and $x^* = \pm 2.00\text{ m}$ ($V''(\pm 2.00) = 24.0(4.00) - 32.0 = +64.0\text{ N/m} > 0$, stable), with small-oscillation frequency $\omega_0 = \sqrt{64.0 / 2.00} = 5.657\text{ rad/s}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Spring nonlinearity, coil bind, and hysteresis:** Real helical springs deviate from $V_e = \frac{1}{2}k\delta^2$ under large strain via progressive stiffening near coil bind, lateral buckling in compression, or viscoelastic material hysteresis (causing loading and unloading curves to enclose a dissipative area).
2. **Normal-force variation along curved rough tracks:** Writing $U_f = -\mu_k N \Delta s$ with constant $N$ fails on curved ramps because centripetal demand changes $N = mg\cos\theta \pm mv^2/\rho$ continuously with speed, coupling friction loss back into the differential equation of motion.
3. **Stick–slip and velocity-dependent friction:** Real dry interfaces exhibit higher static breakaway friction ($\mu_s > \mu_k$) and Stribeck velocity weakening at low sliding speeds, so a block stopping at maximum spring compression $\delta$ may remain stuck if $k\delta - mg\sin\theta \le \mu_s mg\cos\theta$.
4. **Speed-dependent drivetrain efficiency:** Real gearboxes and electric motors do not operate at constant $\eta$; no-load churning losses collapse $\eta \to 0$ at light torque while copper $I^2 R$ heating reduces $\eta$ near stall.

### 5.2 Scope Boundaries

Potential and work–energy relations above assume ideal point masses, Hookean elasticity without plastic yield, and constant Coulomb $\mu_k$ along planar tracks. Nonlinear viscoelastic dissipation, 3D field-line integration, actuator qualification, and industrial lift safety certification are explicitly excluded.
