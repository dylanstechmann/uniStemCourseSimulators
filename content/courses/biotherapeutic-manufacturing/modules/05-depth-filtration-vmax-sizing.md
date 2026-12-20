# Primary Harvest II: Depth Filtration, Cake Resistance, and $V_{\max}$ Capacity Sizing

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational GMP procedure claims.

## 1. Darcy Cake Filtration vs. Gradual Pore Blocking

Depth filters polish centrate (or clarify low-solids harvests directly) through tortuous cellulose/diatomaceous-earth matrices with cationic charge aids that capture sub-micron debris, DNA, and colloidal particulates. Two classical constant-pressure ($\Delta P = \text{const}$) filtration mechanisms govern flux decay $J(t) = \frac{1}{A}\frac{dV}{dt}$:

1. **Incompressible Cake Filtration (Ruth Equation):** Solids deposit on the surface, adding cake resistance $\alpha c_s (V/A)$ in series with clean medium resistance $R_m$:
   $$\frac{t}{V/A} = \frac{\mu\,R_m}{\Delta P} + \frac{\mu\,\alpha\,c_s}{2\,\Delta P}\,\left(\frac{V}{A}\right).$$
   Plotting $t/V$ versus cumulative volume $V$ yields a straight line with slope proportional to specific cake resistance $\alpha$ [$\text{m/kg}$].
2. **Gradual Pore Blocking ($V_{\max}$ Model):** Fine particles constrict internal pore throats progressively. Integrating standard blocking kinetics at constant $\Delta P$ yields a linear relation between $t/V$ and **elapsed time** $t$:
   $$\frac{t}{V} = \frac{1}{Q_0} + \frac{t}{V_{\max}} \iff V(t) = \frac{Q_0\,t}{1 + Q_0\,t/V_{\max}},$$
   where $Q_0 = J_0 A$ is initial clean flow rate and $V_{\max}$ is the asymptotic throughput capacity as $t \to \infty$. Normalizing by bench test area $A_{\text{test}}$ defines specific volumetric capacity $v_{\max} = V_{\max}/A_{\text{test}}$ [$\text{L/m}^2$].

## 2. Finite-Time Area Sizing with $V_{\max}$ and Safety Margin

When sizing a plant depth-filter bank of area $A$ to process batch volume $V_{\text{batch}}$ within a maximum allowable filtration duration $t_b$ at fixed $\Delta P$, substituting $Q_0 = J_0 A$ and $V_{\max} = v_{\max} A$ into the $V_{\max}$ equation gives:

$$\frac{t_b}{V_{\text{batch}}} = \frac{1}{J_0\,A} + \frac{t_b}{v_{\max}\,A} \implies A_{\min} = \frac{V_{\text{batch}}}{v_{\max}} + \frac{V_{\text{batch}}}{J_0\,t_b}.$$

The first term $V_{\text{batch}}/v_{\max}$ represents the thermodynamic capacity floor (even with infinite time), while the second term $V_{\text{batch}}/(J_0 t_b)$ accounts for finite batch-time hydraulic resistance. Multiplying $A_{\min}$ by an engineering safety factor $SF$ (commonly $1.20\text{–}1.50$) absorbs feed turbidity variability.

## 3. First-Principles Derivation: Hermia Blocking Laws, Standard-Blocking $V_{\max}$ Linearization, and Safety-Factor Sizing

### 3.1 Unified Constant-Pressure Hermia Blocking Framework

At constant transmembrane pressure drop $\Delta P$, instantaneous volumetric flow rate $Q(t) = dV/dt$ obeys Darcy's law $Q(t) = \Delta P / [\mu R_{\text{tot}}(t)]$. Hermia demonstrated that all four canonical dead-end fouling mechanisms obey a single second-order ordinary differential equation relating reciprocal flow rate $dt/dV = 1/Q$ to cumulative filtrate volume $V$:

$$\frac{d^2 t}{dV^2} = k_H \left(\frac{dt}{dV}\right)^n,$$

where the blocking index $n \in \{2, 3/2, 1, 0\}$ identifies the physical deposition geometry:
1. **Complete pore blocking ($n = 2$):** Each arriving particle larger than a pore completely seals one open pore without overlap, so open pore count decays linearly with filtrate volume ($Q = Q_0 - k_b V$). Integrating $dV/dt = Q_0 - k_b V$ gives exponential flux decay $Q(t) = Q_0 e^{-k_b t}$ and bounded volume $V(t) = \frac{Q_0}{k_b}(1 - e^{-k_b t})$.
2. **Standard pore constriction ($n = 3/2$):** Sub-pore colloids adsorb along internal pore walls, narrowing every pore uniformly ($V_{\max}$ model, derived in Section 3.2).
3. **Intermediate blocking ($n = 1$):** Particles may either seal open pores or deposit atop previously blocked sites with equal probability, yielding $dQ/dV = -k_i Q$, hence $1/Q(t) = 1/Q_0 + k_i t$ and logarithmic throughput $V(t) = \frac{1}{k_i}\ln(1 + k_i Q_0 t)$.
4. **Cake filtration ($n = 0$):** Particles form a growing porous surface cake of mass $c_s V$ and specific resistance $\alpha$ in series with clean medium resistance $R_m$:
   $$\frac{dt}{dV} = \frac{\mu R_m}{\Delta P\,A} + \frac{\mu\,\alpha\,c_s}{\Delta P\,A^2}\,V.$$
   Integrating from $V = 0$ to $V$ and dividing by $V$ recovers the linear Ruth diagnostic plot $t/V = \frac{\mu R_m}{\Delta P\,A} + \frac{\mu \alpha c_s}{2\Delta P\,A^2}\,V$, whose slope is linear in filtrate volume $V$ rather than elapsed time $t$.

### 3.2 Exact Poiseuille Derivation of the $V_{\max}$ Standard-Blocking Law

Model a porous depth-filter sheet of area $A$ and pore path length $L_m$ as a parallel bundle of $N_p$ uniform cylindrical pores of initial radius $r_0$ at $t = 0$. Under laminar Hagen–Poiseuille flow at constant $\Delta P$, volumetric flow scales with the fourth power of instantaneous pore radius $r(t)$:

$$Q(t) = \frac{dV}{dt} = N_p \frac{\pi\,\Delta P}{8\,\mu\,L_m}\,r(t)^4 \implies \frac{Q(t)}{Q_0} = \left(\frac{r(t)}{r_0}\right)^4.$$

Now assume suspended colloids of volumetric solid fraction $c_v$ [$\text{m}^3$ deposited solid per $\text{m}^3$ filtrate] deposit uniformly along the cylindrical internal walls of all $N_p$ pores. Conserving open pore volume $V_{\text{pore}}(t) = N_p \pi r(t)^2 L_m$ as differential filtrate $dV$ passes through gives:

$$-\frac{d}{dV}\left(N_p\,\pi\,r^2\,L_m\right) = c_v \implies N_p\,\pi\,L_m\left(r_0^2 - r^2\right) = c_v\,V.$$

Defining the asymptotic capacity at complete internal pore occlusion ($r \to 0$) as $V_{\max} \equiv N_p \pi r_0^2 L_m / c_v$ yields the exact squared-radius decay identity:

$$\left(\frac{r(t)}{r_0}\right)^2 = 1 - \frac{V(t)}{V_{\max}} \implies \frac{dV}{dt} = Q_0 \left(1 - \frac{V}{V_{\max}}\right)^2.$$

Notice immediately that differentiating $\frac{dt}{dV} = \frac{1}{Q_0}(1 - V/V_{\max})^{-2}$ with respect to $V$ confirms $\frac{d^2 t}{dV^2} = \frac{2}{V_{\max}\sqrt{Q_0}}\left(\frac{dt}{dV}\right)^{3/2}$—exact Hermia $n = 3/2$ blocking! Separating variables and integrating from $(t=0, V=0)$ to $(t, V)$:

$$\int_0^V \frac{dV'}{\left(1 - V'/V_{\max}\right)^2} = Q_0 \int_0^t dt' \implies V_{\max}\left(\frac{1}{1 - V/V_{\max}} - 1\right) = Q_0\,t.$$

Simplifying the left-hand side to $\frac{V}{1 - V/V_{\max}} = Q_0 t$ and rearranging produces both the explicit cumulative throughput curve and the exact $V_{\max}$ linearization:

$$V(t) = \frac{Q_0\,t}{1 + Q_0\,t / V_{\max}} \iff \frac{t}{V} = \frac{t}{V_{\max}} + \frac{1}{Q_0}.$$

Differentiating $V(t)$ with respect to time yields the exact instantaneous flux-decay law in area-normalized form ($v_{\max} = V_{\max}/A$, $J_0 = Q_0/A$):

$$J(t) = \frac{1}{A}\frac{dV}{dt} = \frac{J_0}{\left(1 + J_0\,t / v_{\max}\right)^2}.$$

Thus, when a filter reaches half of its asymptotic capacity ($v = 0.5\,v_{\max}$, which occurs at $t = v_{\max}/J_0$), pore cross-sectional area has halved, pore radius has contracted to $r_0/\sqrt{2}$, and instantaneous permeate flux has plunged to **one-quarter** ($J_0/4$) of its initial clean value.

### 3.3 Area Sizing Decomposition and Compressible-Cake Coupling

Inverting $V_{\text{batch}} = \frac{J_0 A t_b}{1 + J_0 t_b / v_{\max}}$ for filter area $A$ gives exact additive decomposition into capacity-limited and hydraulics-limited terms, multiplied by safety factor $SF$:

$$A_{\text{design}} = SF \cdot V_{\text{batch}}\left(\frac{1}{v_{\max}} + \frac{1}{J_0\,t_b}\right) = SF \cdot \frac{V_{\text{batch}}}{v_{\max}}\left(1 + \frac{\tau_c}{t_b}\right),$$

where $\tau_c \equiv v_{\max}/J_0$ is the characteristic fouling timescale at which $V(t)$ reaches $50\%$ of $V_{\max}$. When batch time $t_b \gg \tau_c$, area approaches the irreducible loading floor $SF \cdot V_{\text{batch}}/v_{\max}$; when $t_b \ll \tau_c$, area is flux-limited and scales inversely with $J_0 t_b$. In biological cakes that deform under pressure, specific cake resistance follows the power law $\alpha(\Delta P) = \alpha_0 (\Delta P)^s$ with compressibility index $s \in [0.5, 0.95]$; because flux scales as $\Delta P^{1 - s}$, pushing $\Delta P$ higher yields rapidly diminishing flux gains and can collapse cell cakes ($s \to 1$) into impermeable gels.

## 4. Worked Example: Bench $V_{\max}$ Extraction and Plant Area Sizing

Suppose a $0.0020\text{ m}^2$ ($20\text{ cm}^2$) synthetic depth-filter capsule tested at constant $\Delta P$ delivers $V_1 = 0.250\text{ L}$ at $t_1 = 10.0\text{ min}$ and $V_2 = 0.600\text{ L}$ at $t_2 = 40.0\text{ min}$:

1. **Linear $t/V$ vs. $t$ regression:** $(t_1/V_1) = 40.00\text{ min/L}$ and $(t_2/V_2) = 66.67\text{ min/L}$. Slope $\frac{1}{V_{\max}} = \frac{66.67 - 40.00}{40.0 - 10.0} = 0.8889\text{ L}^{-1}$, so $V_{\max} = 1.125\text{ L}$ and $v_{\max} = \frac{1.125}{0.0020} = 562.5\text{ L/m}^2$.
2. **Initial flux $J_0$ and instantaneous decay check:** Intercept $\frac{1}{Q_0} = 40.00 - 0.8889(10.0) = 31.11\text{ min/L}$, so $Q_0 = 0.03214\text{ L/min} = 1.929\text{ L/h}$ and $J_0 = \frac{1.929}{0.0020} = 964.3\text{ L}/(\text{m}^2\cdot\text{h})$ ($\tau_c = 562.5/964.3 = 0.583\text{ h} = 35.0\text{ min}$). At $t_2 = 40.0\text{ min}$, $V_2/V_{\max} = 0.5333$, so instantaneous flux has decayed to $J(40\text{ min}) = 964.3 / (1 + 40.0/35.0)^2 = 210.0\text{ L}/(\text{m}^2\cdot\text{h})$ ($21.8\%$ of $J_0$).
3. **Plant sizing:** To process $V_{\text{batch}} = 1800\text{ L}$ in $t_b = 2.0\text{ h}$ with $SF = 1.25$:
   $$A_{\text{design}} = 1.25\left(\frac{1800}{562.5} + \frac{1800}{964.3 \times 2.0}\right) = 1.25(3.200 + 0.9333) = 5.17\text{ m}^2.$$

## 5. Quantitative Scaling & Regime Comparison Table

| Hermia Fouling Regime | Index $n$ | Linear Diagnostic Plot | Flux Decay Law $J(t)/J_0$ | Throughput Behavior |
| --- | :---: | --- | --- | --- |
| Complete pore blocking | $2$ | $Q$ vs. $V$ (or $\ln Q$ vs. $t$) | $e^{-k_b t}$ | Hard upper bound $V_{\infty} = Q_0/k_b$ |
| Standard pore constriction ($V_{\max}$) | $3/2$ | $t/V$ vs. $t$ | $(1 + J_0 t / v_{\max})^{-2}$ | Bounded capacity $v_{\max}$; rapid late decay |
| Intermediate blocking | $1$ | $1/Q$ vs. $t$ | $(1 + k_i Q_0 t)^{-1}$ | Slow logarithmic growth $V \propto \ln(1 + k_i Q_0 t)$ |
| Incompressible cake (Ruth) | $0$ | $t/V$ vs. $V$ | $(1 + 2 K_c J_0^2 t)^{-1/2}$ | Unbounded $V \propto t^{1/2}$ at long times |
| Compressible bio-cake | $0$ ($s > 0$) | $t/V$ vs. $V$ at multiple $\Delta P$ | Scales as $\Delta P^{1 - s}$ | Flux saturates as $\Delta P$ rises ($s \to 1$) |
| Constant-flux ($P_{\max}$) operation | Dual | $\Delta P(t)$ vs. $V/A$ | Fixed $J_{\text{set}}$ until $\Delta P_{\max}$ | Preferred at plant scale to prevent initial cake compaction |

## 6. Model Breakdown & Process Confounders

Constant-pressure Hermia and $V_{\max}$ correlations break down under four practical depth-filtration confounders:
1. **Constant-pressure ($V_{\max}$) vs. constant-flux ($P_{\max}$) compaction mismatch:** Bench $V_{\max}$ trials impose full $\Delta P$ at $t = 0$, driving high initial flux that slams deformable cell debris into pores and compresses cakes early; plant trains normally run constant-flux pumps ($P_{\max}$ testing), often achieving $20\text{–}40\%$ higher throughput before hitting the terminal differential-pressure ceiling.
2. **Electrostatic charge breakthrough of DNA and HCP:** Depth filters bind negatively charged genomic DNA and acidic HCP via cationic resin binders; even when differential pressure remains low ($\Delta P \ll \Delta P_{\max}$), electrostatic binding capacity can saturate first, causing steep impurity breakthrough in the filtrate.
3. **Multi-stage dual-layer transitions and extractables flush:** Commercial depth capsules stack coarse upstream and tight downstream grades in series, causing $t/V$ vs. $t$ curves to exhibit concave-to-convex slope inflections as fouling transitions from internal constriction to surface cake; moreover, pre-use WFI/buffer flush volume and post-use recovery chase add non-trivial holdup penalties.
4. **Non-operational scope boundaries:** All $V_{\max}$, flux, and area calculations are synthetic teaching models; no filter integrity validation, sterile leachables certification, or commercial GMP batch-record criteria are provided.
