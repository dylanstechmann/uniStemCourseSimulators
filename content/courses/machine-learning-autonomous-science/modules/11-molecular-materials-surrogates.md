# Molecular & Materials Property Surrogate Modeling

## Learning aims

Applying machine learning to chemistry and materials science requires bridging discrete physical objects—molecules, polymers, crystal lattices—and continuous numerical representations that obey physical symmetries. Naively indexing atoms in arbitrary file order produces models that predict different formation energies for the exact same molecule when its SMILES string or atom list is permuted! This module develops permutation- and Euclidean-invariant descriptors, Morgan/ECFP binary fingerprints and Tanimoto similarity kernels, message-passing graph neural network (MPNN) update equations, scaffold-grouped cross-validation versus random splitting, and applicability-domain distance checks.

## Physical symmetries and molecular representations

A physical scalar property—such as formation enthalpy, bandgap energy $E_g$ (eV), aqueous solubility, or binding affinity—is invariant to:
1. **Atom index permutation:** relabeling atoms $1, \dots, N$ leaves the molecule unchanged.
2. **Rigid Euclidean motions ($\mathrm{E}(3)$):** translating or rotating a 3D conformer in empty space leaves scalar energies unchanged (while vector properties like dipole moments or atomic forces must transform **equivariantly** with the rotation matrix $\mathbf{R} \in \mathrm{SO}(3)$).

Three representation families honor these symmetries at different fidelity-cost trade-offs:

1. **Physicochemical & compositional descriptors:** Aggregated scalar summaries (molecular weight, topological polar surface area, electronegativity mean/variance across stoichiometric fractions $c_k$: $\bar{\chi} = \sum_k c_k \chi_k$, $\sigma_\chi^2 = \sum_k c_k (\chi_k - \bar{\chi})^2$). Fast and effective for small tabular datasets ($n < 500$), though blind to subtle stereoisomerism or local coordination environments.
2. **Circular binary fingerprints (Morgan/ECFP) and Tanimoto similarity:** Each atom's neighborhood up to radius $r$ bonds is hashed into a fixed-length binary bit vector $\mathbf{b} \in \{0, 1\}^M$ (commonly $M = 1024$ or $2048$). For two binary fingerprints $\mathbf{a}, \mathbf{b} \in \{0, 1\}^M$ with $N_a = \|\mathbf{a}\|_1$, $N_b = \|\mathbf{b}\|_1$, and shared on-bits $N_{ab} = \mathbf{a}^\top \mathbf{b}$, the **Tanimoto (Jaccard) similarity kernel** is

$$k_{\mathrm{Tanimoto}}(\mathbf{a}, \mathbf{b}) = \frac{\mathbf{a}^\top \mathbf{b}}{\|\mathbf{a}\|_1 + \|\mathbf{b}\|_1 - \mathbf{a}^\top \mathbf{b}} = \frac{N_{ab}}{N_a + N_b - N_{ab}} \in [0, 1].$$

Remarkably, $k_{\mathrm{Tanimoto}}$ is a strictly valid positive-semidefinite kernel on nonnegative vectors, allowing exact Gaussian process surrogates directly on discrete molecular fingerprints!
3. **Message-Passing Neural Networks (MPNNs):** Treat a molecule or crystal unit cell as a graph $G = (V, E)$ with initial node features $\mathbf{h}_v^{(0)}$ (atomic number, hybridization, valence) and edge features $\mathbf{e}_{uv}$ (bond order or interatomic distance $r_{uv}$).

## Derivation: permutation-invariant MPNNs, Tanimoto GP uncertainty, and applicability domain

In each message-passing layer $t = 0, \dots, T - 1$, every atom $v$ aggregates messages from its graph neighbors $\mathcal{N}(v)$ using a **symmetric (permutation-invariant)** operator (such as sum or mean):

$$\begin{aligned}
\mathbf{m}_v^{(t+1)} &= \sum_{u \in \mathcal{N}(v)} M_t\!\left(\mathbf{h}_v^{(t)},\, \mathbf{h}_u^{(t)},\, \mathbf{e}_{uv}\right), \\
\mathbf{h}_v^{(t+1)} &= U_t\!\left(\mathbf{h}_v^{(t)},\, \mathbf{m}_v^{(t+1)}\right).
\end{aligned}$$

After $T$ rounds, each node embedding $\mathbf{h}_v^{(T)}$ encodes a $T$-hop local chemical environment. To produce a whole-molecule scalar prediction $\hat{y}$, a readout function pools all atom embeddings symmetrically:

$$\hat{y} = R\!\left(\sum_{v \in V} \mathbf{h}_v^{(T)}\right) \quad \text{or} \quad \hat{y} = R\!\left(\frac{1}{|V|} \sum_{v \in V} \mathbf{h}_v^{(T)}\right).$$

Sum pooling naturally matches **extensive** physical properties (total electronic energy, molecular mass, enthalpy of formation, which scale linearly with atom count), whereas mean pooling naturally matches **intensive** properties (energy per atom, bandgap, density). Permuting vertex indices merely reorders terms inside the sums $\sum_{u \in \mathcal{N}(v)}$ and $\sum_{v \in V}$, proving exact permutation invariance.

Now examine how **Tanimoto distance** $d_{\mathrm{Tan}}(\mathbf{a}, \mathbf{b}) = 1 - k_{\mathrm{Tanimoto}}(\mathbf{a}, \mathbf{b})$ governs GP surrogate uncertainty and applicability domain! Suppose a single known reference compound $\mathbf{a}$ has been assayed with prior signal variance $\sigma_f^2$ and observation noise $\sigma_n^2$, and we query a novel candidate $\mathbf{b}$ with Tanimoto similarity $s = k_{\mathrm{Tanimoto}}(\mathbf{a}, \mathbf{b})$. Since $k(\mathbf{a}, \mathbf{a}) = k(\mathbf{b}, \mathbf{b}) = \sigma_f^2$ and $k(\mathbf{a}, \mathbf{b}) = \sigma_f^2 s$, the exact GP posterior variance at $\mathbf{b}$ is

$$\sigma_*^2(\mathbf{b}) = \sigma_f^2 - \frac{\sigma_f^4 s^2}{\sigma_f^2 + \sigma_n^2} = \sigma_f^2\!\left(1 - \frac{s^2}{1 + \sigma_n^2 / \sigma_f^2}\right).$$

When a candidate shares the same chemical core ($s = 0.85$), posterior variance shrinks strongly; when a candidate belongs to an unseen scaffold ($s = 0.15$), $s^2 = 0.0225$ provides virtually zero variance reduction, keeping $\sigma_* \approx \sigma_f$ and alerting the researcher that the candidate lies **outside the surrogate's applicability domain**.

For continuous descriptor spaces $\mathbf{x} \in \mathbb{R}^d$, distance to the training distribution is measured via the **Mahalanobis distance** using the training mean $\bar{\mathbf{x}}$ and regularized covariance $\boldsymbol{\Sigma}$:

$$D_M(\mathbf{x}_*) = \sqrt{(\mathbf{x}_* - \bar{\mathbf{x}})^\top \boldsymbol{\Sigma}^{-1} (\mathbf{x}_* - \bar{\mathbf{x}})}.$$

Unlike raw Euclidean distance, $D_M$ accounts for feature scales and inter-descriptor correlations, flagging synthetic candidates that violate physical descriptor correlations present in training libraries.

## Fully worked example

Two synthetic organic semiconductor candidates have binary fingerprint bit counts $N_a = 48$ and $N_b = 40$, sharing $N_{ab} = 24$ common substructural bits. Compute their Tanimoto similarity $s$ and Tanimoto distance $d_{\mathrm{Tan}}$. Then compute the GP posterior latent standard deviation $\sigma_*$ for predicting bandgap $E_g$ (in eV) of candidate $\mathbf{b}$ given one assayed observation of candidate $\mathbf{a}$ under a scaled Tanimoto kernel with $\sigma_f^2 = 0.64\ \mathrm{eV}^2$ and measurement noise $\sigma_n^2 = 0.04\ \mathrm{eV}^2$. Finally, compute the stoichiometric mean and standard deviation of Pauling electronegativity for a synthetic binary compound $\mathrm{A}_{0.25}\mathrm{B}_{0.75}$ where $\chi_A = 1.20$ and $\chi_B = 3.20$.

1. **Tanimoto similarity and distance:**

$$s = \frac{24}{48 + 40 - 24} = \frac{24}{64} = 0.3750, \qquad d_{\mathrm{Tan}} = 1 - 0.3750 = 0.6250.$$

2. **Tanimoto GP posterior variance and std:**

$$\begin{aligned}
\sigma_*^2 &= 0.64 - \frac{0.64^2 \times 0.3750^2}{0.64 + 0.04} = 0.64 - \frac{0.4096 \times 0.140625}{0.68} \\
&= 0.64 - \frac{0.0576}{0.68} = 0.64 - 0.08471 = 0.55529\ \mathrm{eV}^2, \\
\sigma_* &= \sqrt{0.55529} = 0.7452\ \mathrm{eV}.
\end{aligned}$$

Because $s = 0.375$ is fairly low (different chemical series), observing compound $\mathbf{a}$ cuts prior variance by only $13.2\%$, preserving wide epistemic uncertainty ($\pm 0.75$ eV).
3. **Compositional electronegativity descriptors:**

$$\begin{aligned}
\bar{\chi} &= 0.25(1.20) + 0.75(3.20) = 0.30 + 2.40 = 2.70, \\
\sigma_\chi^2 &= 0.25(1.20 - 2.70)^2 + 0.75(3.20 - 2.70)^2 = 0.25(2.25) + 0.75(0.25) = 0.75, \\
\sigma_\chi &= \sqrt{0.75} = 0.8660.
\end{aligned}$$

## Regimes and model breakdown

Molecular and materials surrogates face **activity cliffs**: pairs of molecules with Tanimoto similarity $s > 0.85$ whose binding affinity or catalytic turnover differs by $2$–$3$ orders of magnitude due to a single steric clash or protonation change. Smooth kernels and standard MPNNs smooth across activity cliffs unless given 3D conformer geometry or localized cliff-aware priors. Moreover, random train/test splits of chemical libraries place close analogs of the same Murcko scaffold in both train and test sets, vastly inflating $R^2$ compared with **scaffold splitting** (which measures genuine generalization to novel chemical series). Equally important, synthetic bandgap or affinity surrogates never establish chemical safety, toxicity, synthesizability, or therapeutic efficacy—all tasks in this package are strictly synthetic and formative only.
