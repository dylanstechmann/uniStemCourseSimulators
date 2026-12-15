# Viral Vector Entry Kinetics, Receptor Binding, and Multiplicity of Infection (MOI)

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Receptor Binding Equilibrium and Endocytic Entry Rate

Gene-delivery vectors enter target cells through specific surface-receptor attachment followed by internalization. Let $[V]$ denote the free vector particle concentration in the well or synthetic compartment (in $\text{nM}$ or particles/mL) and $R_{\text{tot}}$ denote total cell-surface receptor density. Under rapid reversible binding with equilibrium dissociation constant $K_D = k_{\text{off}}/k_{\text{on}}$, fractional receptor occupancy $\theta$ follows the Langmuir isotherm:

$$\theta = \frac{[V]}{[V] + K_D}.$$

When internalization proceeds as a first-order endocytic step with rate constant $k_{\text{int}}$ proportional to receptor-bound vector complexes ($k_{\text{int}}\,R_{\text{tot}}\,\theta$), the steady-state cellular uptake flux per cell is:

$$J_{\text{entry}} = k_{\text{int}}\,R_{\text{tot}}\,\frac{[V]}{[V] + K_D}.$$

Notice two limiting regimes. In the receptor-limited linear regime ($[V] \ll K_D$), $J_{\text{entry}} \approx (k_{\text{int}} R_{\text{tot}}/K_D)[V]$, so increasing vector concentration scales entry proportionally. In the receptor-saturated regime ($[V] \gg K_D$), $\theta \to 1$ and $J_{\text{entry}} \to k_{\text{int}} R_{\text{tot}}$, meaning further increases in vector titer cannot accelerate receptor-mediated entry unless receptor recycling replenishes $R_{\text{tot}}$.

## 2. Multiplicity of Infection (MOI) and Effective Transduction Rate

In quantitative virology, the nominal multiplicity of infection ($\text{MOI}$) is defined as the ratio of input vector particles (or viral genomes, $\text{vg}$) to target cells $N_{\text{cells}}$:

$$\text{MOI} = \frac{N_{\text{vector,input}}}{N_{\text{cells}}}.$$

However, only a fraction $\eta_{\text{trans}} \in (0, 1]$ of input particles successfully bind, internalize, escape endosomes, uncoat, and reach nuclear transcription. Defining the effective transduction parameter $\lambda = \text{MOI}\cdot\eta_{\text{trans}}$ (mean productive transduction events per cell) under independent rare entry events yields the Poisson distribution for the number of productive vector copies $k$ per cell:

$$P(K = k) = \frac{e^{-\lambda}\,\lambda^k}{k!}, \qquad k = 0, 1, 2, \dots$$

From this single distribution follow three fundamental quantities:
1. **Untransduced cell fraction:** $P(K = 0) = e^{-\lambda}$.
2. **Transduced cell fraction ($k \ge 1$):** $F_{\text{trans}} = 1 - e^{-\lambda}$.
3. **Conditional mean vector copy number among transduced cells:**
   $$\text{VCN}_{\text{pos}} = \mathbb{E}[K \mid K \ge 1] = \frac{\sum_{k=1}^\infty k P(K=k)}{1 - P(K=0)} = \frac{\lambda}{1 - e^{-\lambda}}.$$

Note that $\text{VCN}_{\text{pos}} > 1$ whenever $\lambda > 0$: as $\lambda \to 0$, $\text{VCN}_{\text{pos}} \to 1 + \lambda/2$, whereas at $\lambda = 2.0$, $F_{\text{trans}} = 86.47\%$ and transduced cells already carry $\text{VCN}_{\text{pos}} = 2.313$ copies on average.

## 3. Diffusion-Limited Collision Bounds in Static Culture

In a static synthetic monolayer of cell surface area $A_{\text{well}}$ and fluid height $h$, vector particles of diffusivity $D$ settle or diffuse toward the cell plane over characteristic timescale $\tau_{\text{diff}} = h^2 / (2 D)$. For a $30\text{ nm}$ icosahedral capsid ($D \approx 1.5 \times 10^{-7}\text{ cm}^2/\text{s}$) in $h = 0.30\text{ cm}$ of medium, $\tau_{\text{diff}} = (0.30)^2 / (3.0 \times 10^{-7}) = 3.0 \times 10^5\text{ s} \approx 83.3\text{ h}$, showing why only the fluid boundary layer near cells participates during short incubations unless convective mixing or centrifugation is applied.

## 4. Worked Example: Synthetic Receptor Binding and MOI Partitioning

Suppose a synthetic AAV-like vector binds a model glycan receptor with $K_D = 12.0\text{ nM}$ at concentration $[V] = 8.0\text{ nM}$, while in a separate transduction model $N_{\text{cells}} = 5.0 \times 10^5$ cells receive $6.0 \times 10^7$ vector particles ($\text{MOI} = 120$) with effective productivity $\eta_{\text{trans}} = 0.0125$.

1. **Receptor occupancy:**
   $$\theta = \frac{8.0}{8.0 + 12.0} = 0.400\quad (40.0\%).$$
2. **Effective Poisson parameter:**
   $$\lambda = \text{MOI}\cdot\eta_{\text{trans}} = 120 \times 0.0125 = 1.500\text{ productive events/cell}.$$
3. **Transduced fraction and conditional VCN:**
   $$F_{\text{trans}} = 1 - e^{-1.500} = 1 - 0.22313 = 0.77687\quad (77.69\%),$$
   $$\text{VCN}_{\text{pos}} = \frac{1.500}{0.77687} = 1.9308\text{ copies/transduced cell}.$$
4. **Fraction of all cells receiving two or more productive copies:**
   $$P(K \ge 2) = 1 - e^{-1.500}(1 + 1.500) = 1 - 2.500 \times 0.22313 = 0.44217\quad (44.22\%).$$

## 5. Model Assumptions and Scope Boundaries

The Langmuir isotherm assumes uniform, non-cooperative receptors without ligand depletion ($[V]_{\text{free}} \approx [V]_{\text{total}}$), and the Poisson MOI model assumes homogeneous cellular susceptibility across the population. Cell-cycle heterogeneity, receptor down-regulation, and serum-protein shielding are neglected here. All quantities are synthetic pedagogical calculations; clinical vector administration, patient dosing, and wet-lab viral production protocols are excluded.
