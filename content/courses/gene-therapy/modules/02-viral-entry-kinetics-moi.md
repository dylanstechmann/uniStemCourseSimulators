# Viral Vector Entry Kinetics, Receptor Binding, and Multiplicity of Infection (MOI)

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Receptor Binding Equilibrium and Endocytic Entry Rate

Gene-delivery vectors enter target cells through specific surface-receptor attachment followed by receptor-mediated endocytosis, endosomal escape, intracellular transport, and nuclear import. Let $[V]$ denote the free vector particle concentration in a synthetic compartment (in $\text{nM}$ or particles/mL) and $R_{\text{tot}}$ denote total cell-surface receptor density per cell. Under rapid reversible binding ($K_D = k_{\text{off}}/k_{\text{on}}$), receptor occupancy $\theta$ and first-order endocytic uptake flux $J_{\text{entry}}$ obey:

$$\theta = \frac{[V]}{[V] + K_D}, \qquad J_{\text{entry}} = k_{\text{int}}\,R_{\text{tot}}\,\frac{[V]}{[V] + K_D}.$$

In the **receptor-limited linear regime** ($[V] \ll K_D$), $J_{\text{entry}} \approx (k_{\text{int}} R_{\text{tot}} / K_D)[V]$ scales linearly with vector concentration; in the **saturated regime** ($[V] \gg K_D$), $\theta \to 1$ and $J_{\text{entry}} \to k_{\text{int}} R_{\text{tot}}$, capping entry unless receptor recycling expands $R_{\text{tot}}$.

## 2. Multiplicity of Infection (MOI) and Effective Transduction Rate

In quantitative virology, the nominal multiplicity of infection ($\text{MOI}$) is the ratio of input vector particles (or viral genomes, $\text{vg}$) to target cells $N_{\text{cells}}$:

$$\text{MOI} = \frac{N_{\text{vector,input}}}{N_{\text{cells}}}.$$

However, only a small fraction $\eta_{\text{trans}} \in (0, 1]$ of input particles successfully traverse the entire extracellular-to-nuclear trafficking cascade and establish transcriptionally active genomes. Defining the effective transduction parameter $\lambda = \text{MOI}\cdot\eta_{\text{trans}}$ (mean productive transduction events per cell) under independent rare entry events yields the Poisson distribution for the number of productive vector copies $K$ per cell:

$$P(K = k) = \frac{e^{-\lambda}\,\lambda^k}{k!}, \qquad k = 0, 1, 2, \dots$$

Three core population observables follow immediately:
1. **Untransduced cell fraction:** $P(K = 0) = e^{-\lambda}$.
2. **Transduced cell fraction ($k \ge 1$):** $F_{\text{trans}} = 1 - e^{-\lambda}$.
3. **Conditional mean vector copy number among transduced cells:**
   $$\text{VCN}_{\text{pos}} = \mathbb{E}[K \mid K \ge 1] = \frac{\sum_{k=1}^\infty k\,P(K=k)}{1 - P(K=0)} = \frac{\lambda}{1 - e^{-\lambda}}.$$

Notice that $\text{VCN}_{\text{pos}} > 1$ for every $\lambda > 0$: as $\lambda \to 0$, Taylor expansion yields $\text{VCN}_{\text{pos}} = 1 + \frac{\lambda}{2} + \frac{\lambda^2}{12} + \mathcal{O}(\lambda^3)$, whereas at $\lambda = 2.0$, $F_{\text{trans}} = 86.47\%$ and transduced cells already harbor $\text{VCN}_{\text{pos}} = 2.313$ productive copies on average.

## 3. Diffusion-Limited Collision Bounds in Static Culture

In a static synthetic monolayer of area $A_{\text{well}}$ beneath fluid column height $h$, vector particles of Brownian diffusivity $D = k_B T / (6\pi\eta r_p)$ settle toward the cell surface over characteristic diffusive timescale $\tau_{\text{diff}} = h^2 / (2 D)$. For a $30\text{ nm}$ icosahedral capsid ($r_p = 15\text{ nm}$, $D \approx 1.5 \times 10^{-7}\text{ cm}^2/\text{s}$ in aqueous medium) beneath $h = 0.30\text{ cm}$ of liquid, $\tau_{\text{diff}} = (0.30)^2 / (3.0 \times 10^{-7}) = 3.0 \times 10^5\text{ s} \approx 83.3\text{ h}$. During a brief $2\text{ h}$ incubation, only particles within a thin boundary layer of thickness $\delta \approx \sqrt{2 D t} \approx 0.046\text{ cm}$ (~$15\%$ of the well height) can reach the monolayer by pure diffusion, explaining why volume reduction (smaller $h$) raises effective transduction efficiency even at fixed nominal MOI.

## 4. First-Principles Derivation: Multi-Step Entry ODE Chain, Physical-to-Infectious Ratio, and MOI Saturation

### 4.1 Coupled Receptor-Binding, Internalization, and Nuclear-Import Kinetic Chain ODEs

Consider a single target cell with conserved total surface receptors $R_{\text{tot}} = R_{\text{free}}(t) + B(t)$, where $B(t)$ is the number of surface-bound vector–receptor complexes, $E(t)$ is the number of endosomal vector particles, and $N(t)$ is the number of transcriptionally competent nuclear genomes. Mass-action kinetics across the serial trafficking bottlenecks obey the linear-coupled ODE chain:

$$\frac{dB}{dt} = k_{\text{on}}[V]\left(R_{\text{tot}} - B\right) - \left(k_{\text{off}} + k_{\text{int}}\right)B,$$

$$\frac{dE}{dt} = k_{\text{int}}\,B - \left(k_{\text{esc}} + k_{\text{deg,end}}\right)E,$$

$$\frac{dN}{dt} = p_{\text{nuc}}\,k_{\text{esc}}\,E - k_{\text{deg,nuc}}\,N,$$

where $k_{\text{esc}}$ is endosomal escape rate, $k_{\text{deg,end}}$ is lysosomal degradation rate, $p_{\text{nuc}} \in (0, 1]$ is the conditional probability that an escaped cytosolic particle imports through the nuclear pore and uncoats intact, and $k_{\text{deg,nuc}}$ is nuclear genome loss rate.

Under the Briggs–Haldane quasi-steady-state condition $dB/dt \approx 0$ (valid whenever surface relaxation $(k_{\text{on}}[V] + k_{\text{off}} + k_{\text{int}})^{-1}$ is much faster than incubation duration $T_{\text{inc}}$), solving for $B^*$ yields:

$$B^* = R_{\text{tot}}\,\frac{[V]}{[V] + K_M}, \qquad K_M = \frac{k_{\text{off}} + k_{\text{int}}}{k_{\text{on}}} = K_D + \frac{k_{\text{int}}}{k_{\text{on}}}.$$

Observe how internalization shifts the half-saturation concentration upward from thermodynamic $K_D$ to kinetic $K_M$: the Langmuir isotherm holds strictly only in the **rapid-equilibrium limit** $k_{\text{int}} \ll k_{\text{off}}$. Substituting $B^*$ into the endosomal equation under $dE/dt \approx 0$ gives steady endosomal load $E^* = \frac{k_{\text{int}}}{k_{\text{esc}} + k_{\text{deg,end}}} B^*$, and therefore the steady nuclear-delivery flux per cell:

$$J_{\text{nuc}} = p_{\text{nuc}}\,k_{\text{esc}}\,E^* = \left(\frac{k_{\text{esc}}}{k_{\text{esc}} + k_{\text{deg,end}}}\,p_{\text{nuc}}\right) k_{\text{int}}\,R_{\text{tot}}\,\frac{[V]}{[V] + K_M}.$$

### 4.2 First-Principles Physical-to-Infectious Particle Ratio ($P/I$)

Follow a single input particle through four sequential branch points: (1) transport and surface binding ($p_{\text{bind}}$); (2) internalization versus dissociation ($p_{\text{int}} = \frac{k_{\text{int}}}{k_{\text{off}} + k_{\text{int}}}$); (3) endosomal escape versus lysosomal degradation ($p_{\text{esc}} = \frac{k_{\text{esc}}}{k_{\text{esc}} + k_{\text{deg,end}}}$); and (4) cytosolic transit, nuclear import, and uncoating ($p_{\text{nuc}}$). Multiplying independent conditional efficiencies yields net transduction efficiency $\eta_{\text{trans}}$ and physical-to-infectious particle ratio ($P/I$):

$$\eta_{\text{trans}} = p_{\text{bind}}\left(\frac{k_{\text{int}}}{k_{\text{off}} + k_{\text{int}}}\right)\left(\frac{k_{\text{esc}}}{k_{\text{esc}} + k_{\text{deg,end}}}\right)p_{\text{nuc}}, \qquad \frac{P}{I} = \frac{1}{\eta_{\text{trans}}}.$$

Even moderate step efficiencies ($20\%\text{–}45\%$) compound to $\eta_{\text{trans}} \sim 10^{-3}\text{–}10^{-2}$ ($P/I \sim 100\text{–}1000$), and empty capsids degrade genome-based $P/I$ further by $1/f_{\text{full}}$.

### 4.3 MOI Saturation Kinetics and Boundary-Layer Transport Scaling

Linking intracellular nuclear delivery flux $J_{\text{nuc}}$ to exposure duration $T_{\text{inc}}$ when $k_{\text{deg,nuc}} T_{\text{inc}} \ll 1$ gives effective Poisson mean copies per cell:

$$\lambda([V], T_{\text{inc}}) = J_{\text{nuc}}\,T_{\text{inc}} = \lambda_{\max}(T_{\text{inc}})\,\frac{[V]}{[V] + K_M}, \qquad \lambda_{\max}(T_{\text{inc}}) = \eta_{\text{post}}\,k_{\text{int}}\,R_{\text{tot}}\,T_{\text{inc}},$$

where $\eta_{\text{post}} = p_{\text{esc}}\,p_{\text{nuc}}$. Substituting $\lambda([V], T_{\text{inc}})$ into $F_{\text{trans}} = 1 - e^{-\lambda}$ reveals **double saturation** of transduced fraction with increasing input MOI:

$$F_{\text{trans}}([V]) = 1 - \exp\!\left(-\lambda_{\max}\,\frac{[V]}{[V] + K_M}\right).$$

Even as nominal $[V] \to \infty$, transduced fraction cannot exceed the kinetic ceiling $F_{\text{trans,max}} = 1 - \exp(-\lambda_{\max})$! When $\lambda_{\max}$ is small (short incubation or low receptor copy number $R_{\text{tot}}$), $F_{\text{trans}}$ plateaus strictly below $100\%$ regardless of how high nominal MOI is pushed.

Conversely, in a receptor-excess, diffusion-limited static well with absorbing cell floor ($c(0, t) = 0$) and initial uniform concentration $c(z, 0) = c_0$ across fluid depth $h$, solving the 1D Fick diffusion equation $\partial c / \partial t = D\,\partial^2 c / \partial z^2$ for short times $T_{\text{inc}} \ll \tau_{\text{diff}}$ gives cumulative flux per unit area $\int_0^{T_{\text{inc}}} D\,(\partial c/\partial z)|_{z=0}\,dt = 2 c_0 \sqrt{D T_{\text{inc}} / \pi}$. Dividing by total particles per unit area $c_0 h$ yields the exact short-time diffusive capture fraction:

$$p_{\text{bind,diff}}(T_{\text{inc}}) = \frac{2}{h}\sqrt{\frac{D\,T_{\text{inc}}}{\pi}} = \sqrt{\frac{2}{\pi}\,\frac{T_{\text{inc}}}{\tau_{\text{diff}}}},$$

proving square-root time scaling ($T_{\text{inc}}^{1/2}$) and inverse-height scaling ($h^{-1}$) in unstirred cultures.

## 5. Worked Example: Synthetic Receptor Binding, Entry Chain $P/I$, and MOI Partitioning

Suppose a synthetic AAV-like vector binds a model glycan receptor with $K_D = 12.0\text{ nM}$ at $[V] = 8.0\text{ nM}$, while in a transduction assay $N_{\text{cells}} = 5.0 \times 10^5$ cells receive $6.0 \times 10^7$ vector particles ($\text{MOI} = 120$) with effective productivity $\eta_{\text{trans}} = 0.0125$.

1. **Langmuir occupancy:**
   $$\theta = \frac{8.0}{8.0 + 12.0} = 0.400\quad (40.0\%).$$
2. **Effective Poisson parameter, transduced fraction, and conditional VCN:**
   $$\lambda = \text{MOI}\cdot\eta_{\text{trans}} = 120 \times 0.0125 = 1.500\text{ productive events/cell},$$
   $$F_{\text{trans}} = 1 - e^{-1.500} = 1 - 0.22313 = 0.77687\quad (77.69\%),$$
   $$\text{VCN}_{\text{pos}} = \frac{1.500}{0.77687} = 1.9308\text{ copies/transduced cell},$$
   $$P(K \ge 2) = 1 - e^{-1.500}(1 + 1.500) = 1 - 2.500 \times 0.22313 = 0.44217\quad (44.22\%).$$
3. **Serial bottleneck decomposition ($P/I$ ratio):** Suppose a parallel synthetic vector chain has $p_{\text{bind}} = 0.45$, $k_{\text{off}} = 0.42\text{ min}^{-1}$, $k_{\text{int}} = 0.18\text{ min}^{-1}$, $k_{\text{esc}} = 0.036\text{ min}^{-1}$, $k_{\text{deg,end}} = 0.144\text{ min}^{-1}$, and $p_{\text{nuc}} = 0.28$. Then:
   $$p_{\text{int}} = \frac{0.18}{0.42 + 0.18} = 0.300, \qquad p_{\text{esc}} = \frac{0.036}{0.036 + 0.144} = 0.200,$$
   $$\eta_{\text{trans}} = 0.45 \times 0.300 \times 0.200 \times 0.28 = 0.00756 \implies \frac{P}{I} = \frac{1}{0.00756} = 132.3.$$
   Over $132$ physical particles must be supplied per productive nuclear transduction event even though every individual kinetic barrier passes at least $20\%$ of particles.

## 6. Quantitative Scaling & Regime Comparison Table

| Entry & Transport Regime | Controlling Criterion | Governing Scaling Law | Observable Transduction Behavior |
| --- | --- | --- | --- |
| Linear receptor-limited | $[V] \ll K_M$, well-mixed | $J_{\text{entry}} \approx (k_{\text{int}} R_{\text{tot}}/K_M)[V]$ | $\lambda$ scales linearly with nominal MOI; $F_{\text{trans}} \approx \lambda$ at small $\lambda$ |
| Receptor-saturated plateau | $[V] \gg K_M$, finite $T_{\text{inc}}$ | $F_{\text{trans}} \to 1 - \exp(-\eta_{\text{post}} k_{\text{int}} R_{\text{tot}} T_{\text{inc}})$ | Sub-100% plateau insensitive to further MOI increases |
| Rapid-equilibrium Langmuir | $k_{\text{int}} \ll k_{\text{off}}$ | $K_M \approx K_D = k_{\text{off}}/k_{\text{on}}$ | Binding affinity directly sets half-maximal entry concentration |
| Internalization-shifted (B–H) | $k_{\text{int}} \gtrsim k_{\text{off}}$ | $K_M = K_D + k_{\text{int}}/k_{\text{on}} > K_D$ | Apparent half-saturation exceeds equilibrium $K_D$ |
| Diffusion-limited static well | $T_{\text{inc}} \ll \tau_{\text{diff}} = h^2/(2D)$ | $p_{\text{bind}} = \frac{2}{h}\sqrt{D T_{\text{inc}}/\pi}$ | Halving liquid height $h$ doubles capture rate at fixed MOI |
| Multi-step trafficking bottleneck | Four serial exit probabilities | $P/I = [p_{\text{bind}}\,p_{\text{int}}\,p_{\text{esc}}\,p_{\text{nuc}}]^{-1}$ | Multiplicative losses routinely yield $P/I \sim 10^2\text{–}10^3$ |

## 7. Model Breakdown & Experimental Confounders

Simple Langmuir–Poisson entry models break down under four prominent experimental confounders:

1. **Multivalent avidity and co-receptor handoff:** Icosahedral capsids carry $60$ identical surface motifs that can engage primary glycans (e.g., heparan sulfate or sialic acid) reversibly before handing off to high-affinity proteinaceous entry receptors (such as AAVR), creating cooperative two-step attachment that departs from single-site $K_D$ isotherms.
2. **Ligand depletion and receptor down-regulation:** At dense cell seeding or high $R_{\text{tot}}$, bulk vector concentration $[V]$ depletes significantly during incubation, while rapid endocytosis without equivalent recycling lowers $R_{\text{tot}}(t)$ dynamically and reduces late-time uptake flux.
3. **Convective flows and particle aggregation:** Thermal convection in incubator plates reduces effective boundary-layer thickness below purely diffusive $\sqrt{2 D t}$, whereas capsid aggregation lowers effective diffusivity $D$ while clustering multiple genomes into single entry packets (driving overdispersion in Module 3).
4. **Strict non-operational scope boundaries:** All binding constants, MOI values, and $P/I$ ratios are synthetic pedagogical abstractions; clinical vector administration, patient dosing, in vivo biodistribution, and wet-lab transduction or viral production protocols are strictly excluded.
