# Pluripotency Gene-Regulatory Networks: Bistable Feedback ODEs and Waddington Landscapes

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Architecture of the Core Pluripotency Circuit

Pluripotent identity is actively stabilized by a tightly coupled transcriptional core centered on **OCT4** (*POU5F1*), **SOX2**, and **NANOG**. Rather than acting as isolated linear switches, OCT4 and SOX2 heterodimerize on composite enhancers to auto-activate their own promoters as well as *NANOG*, while NANOG feeds back positively onto the core triad and represses early lineage-specifying factors (such as *GATA6* for primitive endoderm or *CDX2* for trophectoderm). Simultaneously, differentiated lineage regulators mutually antagonize the pluripotency core.

This circuit motif—**cooperative positive auto-regulation combined with mutual cross-repression**—creates **multistability**: identical cells experiencing the same external signaling environment can occupy distinct, self-sustaining steady states separated by kinetic energy-like barriers. Mathematically, we analyze this behavior first in a reduced 1D cooperative self-activation model and then in a 2D toggle switch connecting pluripotency factor $P$ and differentiation factor $D$.

## 2. Cooperative Auto-Activation and Saddle-Node Bistability

Let $x$ denote the dimensionless concentration of a composite pluripotency module (for example, OCT4–SOX2–NANOG complex normalized to its half-maximal activation constant $K = 1$). Under Hill-type cooperative transcriptional activation with Hill coefficient $n \ge 2$, maximal synthesis rate $\alpha$, basal leakiness $\alpha_0 \ge 0$, and first-order degradation/dilution rate $\gamma$:

$$\frac{dx}{dt} = \alpha_0 + \alpha \frac{x^n}{1 + x^n} - \gamma x.$$

Dividing by $\gamma$ and introducing the dimensionless synthesis strength $a = \alpha / \gamma$ and basal term $a_0 = \alpha_0 / \gamma$ gives the equilibrium condition:

$$a_0 + a \frac{x^*{}^n}{1 + x^*{}^n} = x^*.$$

Consider the clean symmetric limit $a_0 = 0$ and Hill cooperativity $n = 2$. Setting $dx/dt = 0$ yields:

$$x^* \left(1 + x^*{}^2 - a x^*\right) = 0.$$

The trivial state $x^* = 0$ (differentiated/pluripotency-off state) is always an equilibrium. Nonzero fixed points satisfy the quadratic $x^*{}^2 - a x^* + 1 = 0$:

$$x_{\pm}^* = \frac{a \pm \sqrt{a^2 - 4}}{2}.$$

This exact algebraic solution reveals a **saddle-node bifurcation at $a_c = 2$**:
- For **$a < 2$** ($\alpha < 2\gamma$), the discriminant $a^2 - 4 < 0$: only the low state $x^* = 0$ exists, so pluripotency collapses regardless of initial condition.
- For **$a > 2$** ($\alpha > 2\gamma$), three fixed points exist: $x_0^* = 0$ (stable), $x_-^*$ (unstable **separatrix / saddle threshold**), and $x_+^*$ (stable **pluripotent attractor**). Because $f'(x) = \gamma\left[\frac{2 a x}{(1 + x^2)^2} - 1\right]$, any state initialized with $x(0) > x_-^*$ converges to $x_+^*$, whereas any perturbation pushing $x$ below $x_-^*$ falls irreversibly toward $x^* = 0$.

## 3. Mutual Cross-Repression Toggle Switch and Waddington Quasi-Potential

When pluripotency module $P$ and differentiation regulator $D$ mutually repress each other with Hill cooperativity $n$:

$$\frac{dP}{dt} = \frac{\alpha_P}{1 + (D/K_D)^n} - \gamma_P P, \qquad \frac{dD}{dt} = \frac{\alpha_D}{1 + (P/K_P)^n} - \gamma_D D.$$

In the dimensionless symmetric case ($K_P = K_D = 1$, $\gamma_P = \gamma_D = 1$, $\alpha_P = \alpha_D = \alpha$):
- The symmetric co-expression point $P^* = D^* = s$ satisfies $s(1 + s^n) = \alpha$.
- Linearizing the Jacobian $\mathbf{J}$ at $(s, s)$ yields eigenvalues $\lambda_{\pm} = -1 \pm \frac{n \alpha s^{n-1}}{(1 + s^n)^2} = -1 \pm \frac{n s^n}{1 + s^n}$.
- The symmetric state loses stability (**pitchfork bifurcation**) when $\frac{n s^n}{1 + s^n} > 1$, i.e., $s > (n - 1)^{-1/n}$. For $n = 2$, $s_c = 1$, corresponding to critical synthesis strength $\alpha_c = 1(1 + 1^2) = 2.0$. Above $\alpha_c = 2$, the cell splits into two asymmetric attractors: pluripotent-high ($P_{\text{high}}, D_{\text{low}}$) and differentiated-high ($P_{\text{low}}, D_{\text{high}}$).

To connect this ODE system to Conrad Waddington's **epigenetic landscape**, a 1D system $\frac{dx}{dt} = f(x)$ always admits an exact potential function:

$$U(x) = -\int_0^x f(u)\,du = -\int_0^x \left(\alpha_0 + \alpha\frac{u^n}{1+u^n} - \gamma u\right)du.$$

Local minima of $U(x)$ correspond to stable cell-fate attractors ($x_0^*$ and $x_+^*$), and the local maximum at $x_-^*$ defines the **barrier height** $\Delta U = U(x_-^*) - U(x_+^*)$ separating pluripotency from commitment. In higher dimensions ($P, D, \dots$), gene-regulatory vector fields are generally non-gradient ($\nabla \times \mathbf{F} \ne \mathbf{0}$), so transitions follow a **Freidlin–Wentzell quasi-potential** $U_{\text{eff}}(\mathbf{x})$ rather than a literal conservative energy, with noise-induced escape rates scaling exponentially as $k_{\text{escape}} \propto \exp(-\Delta U_{\text{eff}} / D_{\text{noise}})$.

## 4. Worked Example: Saddle-Node Thresholds and Symmetric Toggle Stability

Consider synthetic pluripotency circuit `SynthGRN-3A` modeled by the 1D cooperative auto-activation ODE with $n = 2$, $\alpha_0 = 0$, $\gamma = 0.40\text{ h}^{-1}$, and maximal synthesis rate $\alpha = 1.00\text{ h}^{-1}$:

1. **Dimensionless synthesis strength:** $a = \alpha / \gamma = 1.00 / 0.40 = 2.50 > a_c = 2.00$, confirming bistability.
2. **Fixed points:** Solving $x^2 - 2.50 x + 1 = 0$ gives:
   $$x_{\pm}^* = \frac{2.50 \pm \sqrt{6.25 - 4.00}}{2} = \frac{2.50 \pm 1.50}{2} \implies x_-^* = 0.500, \quad x_+^* = 2.000.$$
   Thus $x^* = 0$ and $x_+^* = 2.000$ are stable attractors separated by the unstable threshold $x_-^* = 0.500$.
3. **Barrier height in $U(x)/\gamma$:** Integrating $-\int_{x_-^*}^{x_+^*} \left(\frac{2.50 u^2}{1 + u^2} - u\right)du$ using $\int \frac{u^2}{1+u^2}du = u - \arctan(u)$:
   $$\frac{\Delta U}{\gamma} = \left[\frac{u^2}{2} - 2.50\big(u - \arctan(u)\big)\right]_{0.500}^{2.000} = (2.000 - 0.125) - 2.50\big[(2.000 - 1.10715) - (0.500 - 0.46365)\big]$$
   $$\frac{\Delta U}{\gamma} = 1.875 - 2.50(0.89285 - 0.03635) = 1.875 - 2.14125 = -0.26625\text{?}$$
   Wait—check the sign carefully! Since $U'(x) = -f(x) < 0$ between $x_-^* = 0.50$ and $x_+^* = 2.00$, $U(x_+^*) < U(x_-^*)$, so $\Delta U = U(x_-^*) - U(x_+^*) = +\int_{0.5}^{2.0} f(u)\,du = +0.26625\,\gamma = +0.1065\text{ h}^{-1}$! Always check sign: $U(x_-^*) > U(x_+^*)$ because $x_+^*$ sits at the bottom of the valley and $x_-^*$ sits at the ridge!

## 5. Model Assumptions and Non-Operational Boundaries

Deterministic Hill ODEs treat transcription-factor copy numbers as continuous concentrations, neglect transcriptional bursting and chromatin-remodeling delays (covered in Module 4), and replace multi-dimensional quasi-potentials with scalar projections. All parameters are synthetic mathematical models and imply no reprogramming recipe or clinical protocol.
