# Lumped-Circuit Abstraction, Reference Directions, KCL, KVL, and Power Conservation

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. The Lumped-Matter Discipline and Electromagnetic Bounds

Classical circuit theory is a specialized asymptotic limit of Maxwell's equations. Rather than solving coupled partial differential equations for three-dimensional vector electric fields $\mathbf{E}(\mathbf{r}, t)$ and magnetic flux densities $\mathbf{B}(\mathbf{r}, t)$ across arbitrary conductor geometries, the **lumped-matter discipline** isolates physical electromagnetic phenomena into idealized two-terminal or multi-terminal elements—resistors (Joule dissipation), capacitors (electric-field energy storage), inductors (magnetic-field energy storage), and sources (energy conversion)—interconnected by perfectly conducting wires of zero resistance, zero inductance, and zero net charge accumulation.

Under the lumped abstraction, every branch $b$ carries a well-defined scalar current $i_b(t)$ that is spatially uniform from one terminal to the other at every instant, and every node $k$ possesses a unique scalar electrostatic potential $e_k(t)$ relative to a chosen reference datum ($e_0 \equiv 0$). This simplification holds quantitatively whenever the maximum physical spatial extent $\ell$ (often written $d_{\text{max}}$) of the network remains much smaller than the shortest electromagnetic wavelength $\lambda = v_p / f$ associated with the fastest signal variation, i.e., $\ell \ll \lambda$ (conventionally $\ell \le \lambda / 10$), and whenever time-varying magnetic flux is strictly confined inside discrete inductive elements rather than threading external interconnect loops.

## 2. Passive Sign Convention, KCL, and KVL

To eliminate ambiguity in algebraic signs across passive elements, storage elements, and active sources, circuit analysis enforces the **passive sign convention (PSC)**: for any two-terminal branch $b$, the reference arrow for current $i_b$ enters the terminal marked with the $+$ reference polarity of branch voltage $v_b$. Under PSC, instantaneous electrical power absorbed by branch $b$ is

$$p_b(t) = v_b(t)\,i_b(t).$$

If $p_b(t) > 0$, the element absorbs net energy from the rest of the network (for example, a resistor dissipating heat or a charging capacitor accumulating electrostatic energy). If $p_b(t) < 0$, the element delivers net energy to the network, acting instantaneously as an active source. Reversing either reference arrow alone flips the sign of the product without altering physical energy flow.

Two purely topological conservation laws govern all lumped networks irrespective of whether branch constitutive relations ($v$–$i$ laws) are linear, nonlinear, time-invariant, or time-varying:

1. **Kirchhoff's Current Law (KCL):** Because net charge cannot accumulate inside a lumped node or wire junction, the algebraic sum of branch currents leaving (or entering) any closed Gaussian surface enclosing a single node or a multi-node cutset equals zero at every instant:
   $$\sum_{k \in \text{cutset}} i_k(t) = 0.$$
2. **Kirchhoff's Voltage Law (KVL):** Because the lumped electric field outside discrete inductors is curl-free ($\oint \mathbf{E}\cdot d\mathbf{l} = 0$), the algebraic sum of branch voltage drops around any closed loop equals zero at every instant:
   $$\sum_{k \in \text{loop}} v_k(t) = 0.$$

In any connected circuit graph with $N$ nodes and $B$ branches, exactly $N - 1$ KCL equations and $B - (N - 1)$ KVL equations are linearly independent, providing $B$ topological constraints that pair with $B$ branch constitutive relations to determine all $2B$ branch variables $(v_1, \dots, v_B, i_1, \dots, i_B)$.

## 3. First-Principles Derivation: Maxwell-to-Lumped Asymptotics, Graph Incidence Orthogonality, and Tellegen's Theorem

### 3.1 Asymptotic Reduction of Maxwell's Equations to KVL and KCL

Start from Faraday's law of induction and the charge-continuity equation (which follows directly from taking the divergence of the Ampère–Maxwell law and substituting Gauss's law $\nabla \cdot \mathbf{D} = \rho$):

$$\nabla \times \mathbf{E} = -\frac{\partial \mathbf{B}}{\partial t}, \qquad \nabla \cdot \mathbf{J} + \frac{\partial \rho}{\partial t} = 0.$$

Applying Stokes's theorem to Faraday's law over an open surface $S$ bounded by a closed wire contour $C = \partial S$ passing through $M$ lumped elements yields

$$\oint_C \mathbf{E}\cdot d\mathbf{l} = -\frac{d}{dt}\iint_S \mathbf{B}\cdot d\mathbf{A} = -\frac{d\Phi_{B,\text{ext}}}{dt}.$$

Breaking the contour integral into segments across each element terminal pair ($v_k = \int_{+_k}^{-_k} \mathbf{E}\cdot d\mathbf{l}$) plus perfectly conducting wire segments ($\mathbf{E} = \mathbf{0}$ inside ideal conductors) gives $\sum_{k=1}^{M} v_k(t) = -d\Phi_{B,\text{ext}}/dt$. Enforcing the lumped magnetic-confinement postulate—$\partial \mathbf{B}/\partial t = \mathbf{0}$ everywhere outside the interior of discrete inductive elements—sets $d\Phi_{B,\text{ext}}/dt = 0$ identically, recovering KVL:

$$\sum_{k=1}^{M} v_k(t) = 0.$$

Dually, integrating the continuity equation over a closed Gaussian volume $\Omega$ enclosing a node or subnetwork bounded by surface $\partial \Omega$ and invoking the divergence theorem yields

$$\iint_{\partial \Omega} \mathbf{J}\cdot d\mathbf{A} = -\frac{d}{dt}\iiint_\Omega \rho\,dV = -\frac{dQ_{\text{enc}}}{dt}.$$

Each wire piercing $\partial \Omega$ contributes an outward scalar current $i_k = \iint_{A_k} \mathbf{J}\cdot d\mathbf{A}$. Enforcing the lumped charge-confinement postulate—zero net charge storage on nodes and interconnects ($dQ_{\text{enc}}/dt = 0$)—recovers KCL:

$$\sum_{k \in \partial \Omega} i_k(t) = 0.$$

When does spatial retardation invalidate these quasi-static identities? Consider a sinusoidal wave of frequency $f$ traveling along an interconnect of physical length $\ell$ embedded in a dielectric medium with effective relative permittivity $\varepsilon_{\text{eff}}$. Its phase velocity is $v_p = c / \sqrt{\varepsilon_{\text{eff}}}$ and its guided wavelength is $\lambda = v_p / f$. The one-way propagation delay is $\tau_{\text{prop}} = \ell / v_p$, producing a phase lag between the two ends of the wire equal to

$$\Delta \phi = \frac{2\pi \ell}{\lambda} = \frac{2\pi f \ell \sqrt{\varepsilon_{\text{eff}}}}{c}.$$

If the current at one end of the wire is $I_0 \cos(\omega t)$ and at the far end is $I_0 \cos(\omega t - \Delta\phi)$, the fractional instantaneous current mismatch across a single "lumped" wire scales as $2\sin(\Delta\phi/2) \approx \Delta\phi$. Requiring $\ell \le \lambda / 10$ bounds the phase lag to $\Delta\phi \le \pi/5\text{ rad}$ ($36^\circ$), defining the practical upper lumped-frequency ceiling:

$$f_{\max} = \frac{v_p}{10\,\ell} = \frac{c}{10\,\ell\,\sqrt{\varepsilon_{\text{eff}}}}.$$

For digital pulses characterized by $10\%\text{–}90\%$ rise time $t_r$, the equivalent upper spectral knee is $f_{\text{knee}} \approx 0.35 / t_r$, so lumped modeling requires $\tau_{\text{prop}} \ll t_r$ (typically $\ell \le v_p t_r / 6$).

### 3.2 Graph-Theoretic Incidence Matrices and Rank-Nullity Proof

Represent any connected lumped circuit as a directed graph $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ with $|\mathcal{V}| = N$ nodes and $|\mathcal{E}| = B$ oriented branches (each branch direction aligned with its PSC current arrow $i_b$). Define the full node-branch incidence matrix $\mathbf{A}_a \in \{-1, 0, +1\}^{N \times B}$ by setting entry $(k, b)$ to $+1$ if branch $b$ leaves node $k$, $-1$ if branch $b$ enters node $k$, and $0$ otherwise. Because every column contains exactly one $+1$ and one $-1$, the sum of all $N$ rows vanishes identically ($\mathbf{1}^T \mathbf{A}_a = \mathbf{0}^T$), proving that one KCL equation is always linearly redundant.

Deleting row $0$ (the reference datum node, $e_0 \equiv 0$) produces the **reduced incidence matrix** $\mathbf{A} \in \mathbb{R}^{(N-1)\times B}$. Choosing any spanning tree $\mathcal{T}$ of the connected graph (which contains exactly $N - 1$ tree branches and $L = B - (N - 1)$ remaining links or chords) partitions $\mathbf{A} = [\,\mathbf{A}_t \;\; \mathbf{A}_\ell\,]$, where $\mathbf{A}_t \in \mathbb{R}^{(N-1)\times(N-1)}$ is invertible (triangularizable by peeling leaves of $\mathcal{T}$). Therefore $\operatorname{rank}(\mathbf{A}) = N - 1$, and by the rank-nullity theorem:

$$\dim\!\left(\ker(\mathbf{A})\right) = B - \operatorname{rank}(\mathbf{A}) = B - (N - 1), \qquad \dim\!\left(\operatorname{im}(\mathbf{A}^T)\right) = \operatorname{rank}(\mathbf{A}^T) = N - 1.$$

Every admissible branch-current vector $\mathbf{i} \in \mathbb{R}^B$ satisfies KCL $\mathbf{A}\mathbf{i} = \mathbf{0}$, so $\mathbf{i} \in \ker(\mathbf{A})$. Every admissible branch-voltage vector $\mathbf{v} \in \mathbb{R}^B$ is uniquely generated from node potentials $\mathbf{e} \in \mathbb{R}^{N-1}$ by $\mathbf{v} = \mathbf{A}^T \mathbf{e}$, so $\mathbf{v} \in \operatorname{im}(\mathbf{A}^T)$. Equivalently, defining the fundamental loop matrix $\mathbf{B}_f = [\,-\mathbf{A}_\ell^T (\mathbf{A}_t^T)^{-1} \;\; \mathbf{I}_L\,] \in \mathbb{R}^{L \times B}$ yields the exact topological orthogonality identity:

$$\mathbf{A}\,\mathbf{B}_f^T = -\mathbf{A}_t \mathbf{A}_t^{-1} \mathbf{A}_\ell + \mathbf{A}_\ell = \mathbf{0}, \qquad \mathbf{B}_f \mathbf{v} = \mathbf{B}_f \mathbf{A}^T \mathbf{e} = \mathbf{0}.$$

### 3.3 Generalized Tellegen's Theorem and Instantaneous Power Conservation

Because $\ker(\mathbf{A})$ and $\operatorname{im}(\mathbf{A}^T)$ are orthogonal complements in $\mathbb{R}^B$, *any* voltage vector $\mathbf{v}^{(1)} = \mathbf{A}^T \mathbf{e}^{(1)}$ satisfying KVL and *any* current vector $\mathbf{i}^{(2)}$ satisfying KCL ($\mathbf{A}\mathbf{i}^{(2)} = \mathbf{0}$) on the same directed graph $\mathcal{G}$ satisfy **Tellegen's generalized theorem**:

$$\left(\mathbf{v}^{(1)}\right)^T \mathbf{i}^{(2)} = \left(\mathbf{A}^T \mathbf{e}^{(1)}\right)^T \mathbf{i}^{(2)} = \left(\mathbf{e}^{(1)}\right)^T \left(\mathbf{A}\mathbf{i}^{(2)}\right) = \left(\mathbf{e}^{(1)}\right)^T \mathbf{0} = 0.$$

Remarkably, $\mathbf{v}^{(1)}$ and $\mathbf{i}^{(2)}$ need not occur at the same instant ($t_1 \neq t_2$) and need not even belong to the same circuit elements—only identical graph connectivity and consistent PSC reference orientations are required! Setting $\mathbf{v}^{(1)} = \mathbf{v}(t)$ and $\mathbf{i}^{(2)} = \mathbf{i}(t)$ for a single network at instant $t$ immediately proves exact instantaneous power conservation:

$$\sum_{b=1}^{B} p_b(t) = \sum_{b=1}^{B} v_b(t)\,i_b(t) = \mathbf{v}(t)^T \mathbf{i}(t) = 0.$$

Because the proof invokes *zero* constitutive equations, Tellegen's identity holds universally for resistors, capacitors, inductors, linear dependent sources, nonlinear diodes, and time-varying switches alike—making $\sum p_b = 0$ an airtight topological audit for any circuit solution.

## 4. Quantitative Scaling and Regime Comparison

| Electrical Regime | Dimensionless Criterion ($\ell / \lambda$) | Phase Lag $\Delta\phi$ Across Trace | Dominant Physical Model | Lumped KCL / KVL Validity & Failure Mode |
| --- | --- | --- | --- | --- |
| DC / low-frequency bench | $\ell / \lambda < 10^{-3}$ | $< 0.36^\circ$ | Pure lumped algebraic / ODE | Exact to $< 0.1\%$; errors come from contact $R$ or thermal drift |
| Quasi-static lumped core | $10^{-3} \le \ell / \lambda \le 0.05$ | $0.36^\circ\text{–}18^\circ$ | Lumped $R, L, C$ + minor parasitics | Accurate within $\sim 1\text{–}5\%$; watch external $d\Phi_B/dt$ loops |
| Lumped boundary transition | $0.05 < \ell / \lambda \le 0.10$ | $18^\circ\text{–}36^\circ$ | Lumped with multi-section $LC$ ladder | Phase skew degrades timing; $f_{\max} = v_p / (10\,\ell)$ ceiling reached |
| Distributed transmission line | $0.10 < \ell / \lambda < 0.50$ | $36^\circ\text{–}180^\circ$ | 1D Telegrapher PDE ($Z_0$, reflections) | Lumped KCL/KVL fail; voltage & current vary spatially along wire |
| Radiating electromagnetic structure | $\ell / \lambda \ge 0.50$ | $\ge 180^\circ$ | Full-wave 3D Maxwell / antenna equations | Wire radiates power; displacement current and retardation dominate |

## 5. Worked Example: Single-Loop Conservation Audit and Lumped Bandwidth Check

Consider a synthetic single-loop DC circuit with four series elements traversed clockwise: an independent voltage source $V_s = 24.0\text{ V}$ (polarity $+$ at top), resistor $R_1 = 4.00\ \Omega$, resistor $R_2 = 6.00\ \Omega$, and a dependent voltage source $V_d = 2.00\,i_x$ opposing clockwise current $i_x$ (so $v_d = +2.00\,i_x$ under PSC for clockwise current).

1. **Apply KVL clockwise** (graph has $N = 4$ nodes, $B = 4$ branches, so $N - 1 = 3$ KCL constraints force identical current $i_x$ in every branch and $B - (N - 1) = 1$ loop KVL equation):
   $$-24.0 + 4.00\,i_x + 6.00\,i_x + 2.00\,i_x = 0 \implies 12.0\,i_x = 24.0 \implies i_x = 2.00\text{ A}.$$
2. **Evaluate branch voltages and PSC powers:**
   - Independent source (clockwise $i_x$ enters $-$ terminal, so $i_{\text{PSC}} = -2.00\text{ A}$): $p_s = (24.0)(-2.00) = -48.0\text{ W}$ (delivers $48.0\text{ W}$).
   - Resistor $R_1$: $v_1 = (4.00)(2.00) = 8.00\text{ V}$, $p_1 = (8.00)(2.00) = +16.0\text{ W}$.
   - Resistor $R_2$: $v_2 = (6.00)(2.00) = 12.0\text{ V}$, $p_2 = (12.0)(2.00) = +24.0\text{ W}$.
   - Dependent source: $v_d = 2.00(2.00) = 4.00\text{ V}$, $p_d = +(4.00)(2.00) = +8.00\text{ W}$ (absorbs $8.00\text{ W}$).
3. **Tellegen power check:** $\sum_{b=1}^{4} p_b = -48.0 + 16.0 + 24.0 + 8.00 = 0.00\text{ W}$, confirming exact topological energy conservation.
4. **Lumped-frequency ceiling check:** If this synthetic loop is laid out on a substrate of effective permittivity $\varepsilon_{\text{eff}} = 4.00$ ($v_p = 1.50 \times 10^8\text{ m/s}$) with perimeter extent $\ell = 0.100\text{ m}$, the $\ell \le \lambda / 10$ criterion limits strictly lumped modeling to $f_{\max} = (1.50 \times 10^8) / (10 \times 0.100) = 150\text{ MHz}$.

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Unshielded magnetic flux pickup ($d\Phi_B/dt \neq 0$):** A benchtop loop of area $A_{\text{loop}} = 20\text{ cm}^2$ threaded by a stray magnetic field slewing at $dB/dt = 50\text{ T/s}$ develops an induced emf $|\mathcal{E}| = A_{\text{loop}}|dB/dt| = 0.10\text{ V}$ directly inside the measurement loop, violating lumped KVL around the probe leads even at kilohertz frequencies.
2. **Dielectric wavelength compression:** Interconnects routed inside fiberglass substrates ($\varepsilon_{\text{eff}} \approx 3.6\text{–}4.4$) propagate waves at roughly half the vacuum speed of light ($v_p \approx c/2$), cutting the valid lumped ceiling $f_{\max}$ in half relative to free-space estimates.
3. **Ground-lead inductance and skin effect:** Real bench wires possess roughly $1\text{ nH/mm}$ of self-inductance and frequency-dependent skin depth $\delta = \sqrt{2 / (\omega \mu \sigma)}$ ($\approx 66\ \mu\text{m}$ in copper at $1\text{ MHz}$). Rapid switching edges ($di/dt \sim 10^8\text{ A/s}$) generate $L\,di/dt$ ground-bounce offsets between nodes assumed to share an ideal $0\text{ V}$ datum.
4. **Measurement-instrument perturbation:** Ideal KCL/KVL assume zero-loading instruments, whereas real multimeters inject finite shunt conductance ($10\text{ M}\Omega$) and real ammeters insert finite burden voltage drop, altering node currents in extreme-impedance circuits.

### 6.2 Scope Boundaries

All elements and numerical parameters above are idealized synthetic teaching models at fixed ambient temperature. Distributed transmission-line wave design, electromagnetic compatibility (EMC) certification, live AC mains wiring, UL/IEC regulatory compliance, clinical bioinstrumentation, and hardware prototyping authorization are explicitly excluded.
