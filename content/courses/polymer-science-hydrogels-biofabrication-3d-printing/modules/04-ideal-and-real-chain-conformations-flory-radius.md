# Ideal & Real Chain Conformations: Freely Jointed, Kuhn Length, Persistence Length & Flory Radius

## Learning aims

Why does a single polymer chain dissolved in water behave simultaneously as a soft thermal spring, a viscosity-amplifying hydrodynamic sponge, and—once crosslinked into a network—the microscopic origin of rubber elasticity and hydrogel swelling? Every one of those macroscopic behaviors stems from **chain conformational statistics**: how bond angles, rotational torsion barriers, backbone bending rigidity, and monomer-solvent excluded volume govern the spatial size $R$ of a chain containing $N$ statistical segments. Flexible synthetic biofabrication backbones such as PEG or poly(vinyl alcohol) coil tightly with sub-nanometer Kuhn lengths, whereas semiflexible extracellular-matrix biopolymers such as double-stranded DNA crosslinkers ($l_p \approx 50\ \mathrm{nm}$), collagen, and F-actin resist bending over tens to thousands of nanometers!

This module derives the random-walk statistics of the **freely jointed chain (FJC)**, maps real chemically bonded backbones onto equivalent Kuhn segments using characteristic ratio $C_\infty$, derives the **Kratky–Porod worm-like chain (WLC)** equation connecting persistence length $l_p$ to Kuhn length $b = 2 l_p$, balances conformational entropy against binary excluded volume to derive **Flory's good-solvent scaling** $R_F \approx b N^{3/5}$, calculates the dilute-to-semidilute **overlap concentration** $c^*$, and introduces entropic Gaussian elasticity and Flory screening in concentrated melts. All chain dimensions and scattering replicates are `synthetic-original` computational teaching models from an AI-assisted hobby/learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-GMP.

## Random walks, Kuhn segments, and the entropic Gaussian spring

Model an idealized polymer backbone as a 3D random walk of $N$ rigid vectors $\mathbf{r}_1, \mathbf{r}_2, \dots, \mathbf{r}_N$, each of fixed length $b$ and completely uncorrelated direction ($\langle \mathbf{r}_i \cdot \mathbf{r}_j \rangle = b^2 \delta_{ij}$). The end-to-end vector is $\mathbf{R} = \sum_{i=1}^N \mathbf{r}_i$. By symmetry $\langle \mathbf{R} \rangle = \mathbf{0}$, while the mean-square end-to-end distance evaluates cleanly to:

$$
\langle R^2 \rangle = \sum_{i=1}^N \sum_{j=1}^N \langle \mathbf{r}_i \cdot \mathbf{r}_j \rangle = N b^2 \implies R_{\mathrm{rms}} = \sqrt{\langle R^2 \rangle} = b \sqrt{N}.
$$

Because real chains lack easily labeled ends (especially in branched or cyclic polymers), light and neutron scattering instead measure the **radius of gyration** $R_g$, the root-mean-square distance of monomers from the chain center of mass. By the Debye identity for an ideal linear Gaussian coil:

$$
R_g^2 = \frac{\langle R^2 \rangle}{6} = \frac{N b^2}{6} \implies R_g = \frac{R_{\mathrm{rms}}}{\sqrt{6}}.
$$

For large $N$, the central limit theorem guarantees that the probability density $P(\mathbf{R})$ of finding end-to-end vector $\mathbf{R}$ is a 3D isotropic Gaussian:

$$
P(\mathbf{R}) = \left(\frac{3}{2\pi N b^2}\right)^{3/2} \exp\!\left(-\frac{3 R^2}{2 N b^2}\right).
$$

Taking Boltzmann's conformational entropy $S(\mathbf{R}) = k_B \ln \Omega(\mathbf{R}) = S_0 - \frac{3 k_B R^2}{2 N b^2}$ gives the Helmholtz free energy $F(\mathbf{R}) = U_0 - T S(\mathbf{R}) = F_0 + \frac{3 k_B T R^2}{2 N b^2}$. Differentiating with respect to extension $R$ proves that an ideal polymer chain acts as a linear **entropic Hookean spring**:

$$
f = \frac{\partial F}{\partial R} = \left(\frac{3 k_B T}{N b^2}\right) R.
$$

Unlike a metallic crystal spring (which softens on heating as interatomic potentials flatten), an ideal polymer spring **stiffens linearly with absolute temperature $T$** because thermal agitation fights alignment and pulls stretched chains back toward higher-entropy coiled states!

## Derivation: Characteristic ratio, Kratky–Porod WLC, Flory radius & overlap concentration $c^*$

### 1. Mapping real chains to Kuhn segments and worm-like persistence length

Real carbon-carbon or peptide backbones carry fixed bond lengths $l$, valence angles $\theta$, and hindered torsional potentials ($\mathrm{trans}$ / $\mathrm{gauche}^\pm$), inflating unperturbed coil dimensions by **Flory's characteristic ratio** $C_\infty = \lim_{n \to \infty} \langle R^2 \rangle_0 / (n l^2)$ ($C_\infty \approx 4$ for flexible PEG, $6.7$ for polyethylene, $\sim 10$ for polystyrene). Any long real chain can be coarse-grained onto an equivalent FJC of $N$ **Kuhn segments** of length $b$ that simultaneously preserves both maximum contour length $L = N b$ and unperturbed mean-square size $\langle R^2 \rangle_0 = N b^2$:

$$
b = \frac{\langle R^2 \rangle_0}{L}, \qquad N = \frac{L^2}{\langle R^2 \rangle_0}.
$$

For semiflexible biopolymers (double-stranded DNA, collagen, alginate G-blocks, actin) whose stiffness arises from continuous bending rigidity $\kappa_b$ rather than discrete torsional wells, the **Kratky–Porod worm-like chain (WLC)** tracks tangent unit vector $\mathbf{u}(s)$ along arc length $s \in [0, L]$. Exponential orientational memory $\langle \mathbf{u}(s) \cdot \mathbf{u}(s') \rangle = \exp(-|s - s'| / l_p)$ defines the **persistence length** $l_p = \kappa_b / (k_B T)$. Integrating $\langle R^2 \rangle = \int_0^L \int_0^L \langle \mathbf{u}(s) \cdot \mathbf{u}(s') \rangle\,ds\,ds'$ yields the exact Kratky–Porod formula:

$$
\langle R^2 \rangle = 2 l_p L - 2 l_p^2\!\left(1 - e^{-L/l_p}\right).
$$

Check its two physical asymptotes: for short stiff rods ($L \ll l_p$), Taylor expanding $e^{-L/l_p}$ gives $\langle R^2 \rangle \approx L^2$ ($R_{\mathrm{rms}} \approx L$); for long flexible chains ($L \gg l_p$), $\langle R^2 \rangle \approx 2 l_p L = b L$, proving the universal identity **$b = 2 l_p$**!

### 2. Flory real-chain excluded-volume balance and solvent regimes

Real monomers cannot occupy the same volume simultaneously. In a **good solvent**, monomers repel each other with effective excluded volume $v > 0$, swelling the chain from its ideal size $R_0 = b N^{1/2}$ to a larger radius $R$. Flory's celebrated mean-field argument minimizes the sum of binary repulsive energy ($\sim k_B T v N^2 / R^3$, proportional to pairwise monomer contacts inside volume $R^3$) and Gaussian entropic elastic penalty ($\sim k_B T R^2 / (N b^2)$):

$$
\frac{F_{\mathrm{Flory}}(R)}{k_B T} \approx v \frac{N^2}{R^3} + \frac{R^2}{N b^2}.
$$

Setting $\partial F_{\mathrm{Flory}} / \partial R = 0$ gives $-3 v N^2 / R^4 + 2 R / (N b^2) = 0 \implies R^5 \propto v b^2 N^3$, producing the **Flory scaling exponent $\nu = 3/5$**:

$$
R_F \approx b N^{3/5} \quad (\text{good solvent; exact renormalization-group value } \nu \approx 0.588).
$$

Varying solvent quality sweeps across three universal conformational regimes:
- **Good solvent ($v > 0$, $\chi < 1/2$):** Swollen self-avoiding walk, $R \propto N^{3/5}$.
- **Theta ($\Theta$) solvent ($v = 0$, $\chi = 1/2$):** Two-body attraction cancels steric repulsion, restoring ideal random-walk scaling $R \propto N^{1/2}$.
- **Poor solvent ($v < 0$, $\chi > 1/2$):** Attractive monomer contacts collapse the chain into a space-filling globule, $R \propto N^{1/3}$.

### 3. Overlap concentration $c^*$ and semidilute screening

As solution concentration $c$ increases, isolated coils eventually touch when bulk solution concentration equals the internal monomer density inside a single coil's pervaded sphere of volume $\frac{4}{3}\pi R_g^3$:

$$
c^* = \frac{M / N_A}{\frac{4}{3}\pi R_g^3} = \frac{3 M}{4\pi N_A R_g^3}.
$$

Above $c^*$ (the **semidilute** regime), coils interpenetrate into a transient mesh of correlation blob size $\xi_{\mathrm{corr}} \propto c^{-3/4}$. Beyond $\xi_{\mathrm{corr}}$ (and throughout concentrated polymer melts), a monomer feels equal steric pressure from neighboring chains in every direction—**Flory's screening theorem**—canceling long-range excluded volume and restoring ideal Gaussian $R \propto N^{1/2}$ statistics!

## Fully worked example

Evaluate five synthetic polymer conformation benchmarks:

1. **Ideal FJC $R_{\mathrm{rms}}$ and $R_g$ ($b = 0.800\ \mathrm{nm}$, $N = 900$ vs. $N = 2{,}500$):**
   At $N = 900$:
   $$
   R_{\mathrm{rms}} = (0.800\ \mathrm{nm})\sqrt{900} = (0.800)(30.0) = 24.00\ \mathrm{nm}, \qquad R_g = \frac{24.00}{\sqrt{6}} = 9.798\ \mathrm{nm}.
   $$
   At $N = 2{,}500$, $R_{\mathrm{rms}} = (0.800)(50.0) = 40.00\ \mathrm{nm}$.

2. **Kratky–Porod worm-like chain ($l_p = 50.0\ \mathrm{nm}$, $L = 200.0\ \mathrm{nm}$, so $L/l_p = 4.00$):**
   $$
   \langle R^2 \rangle = 2(50.0)(200.0) - 2(50.0)^2\!\left(1 - e^{-4.00}\right) = 20{,}000 - 5{,}000(1 - 0.018316) = 15{,}092\ \mathrm{nm^2},
   $$
   $$
   R_{\mathrm{rms}} = \sqrt{15{,}092} = 122.85\ \mathrm{nm},
   $$
   intermediate between the rigid-rod limit ($200.0\ \mathrm{nm}$) and the long-chain Gaussian asymptote $\sqrt{2 l_p L} = 141.4\ \mathrm{nm}$.

3. **Good-solvent Flory scaling ($R_F = 0.500\,N^{3/5}$ at $N = 32, 243, 1{,}024$):**
   Noting $32 = 2^5$, $243 = 3^5$, and $1{,}024 = 4^5$, their $3/5$-powers are exact integers $2^3 = 8$, $3^3 = 27$, and $4^3 = 64$:
   $$
   R_F(32) = 0.500(8) = 4.00\ \mathrm{nm}, \qquad R_F(243) = 0.500(27) = 13.50\ \mathrm{nm}, \qquad R_F(1{,}024) = 0.500(64) = 32.00\ \mathrm{nm}.
   $$
   At $N = 1{,}024$, excluded volume doubles coil size compared to an ideal theta chain ($R_0 = 0.500 \times 32 = 16.00\ \mathrm{nm}$).

4. **Overlap concentration $c^*$ ($M = 100{,}000\ \mathrm{g/mol}$, $R_g = 10.0\ \mathrm{nm} = 1.00 \times 10^{-8}\ \mathrm{m}$):**
   Pervaded sphere volume $V_{\mathrm{coil}} = \frac{4}{3}\pi(1.00 \times 10^{-8}\ \mathrm{m})^3 = 4.1888 \times 10^{-24}\ \mathrm{m^3} = 4.1888 \times 10^{-21}\ \mathrm{L}$, and single-chain mass $m_{\mathrm{chain}} = 100{,}000 / (6.02214 \times 10^{23}) = 1.6605 \times 10^{-19}\ \mathrm{g}$:
   $$
   c^* = \frac{1.6605 \times 10^{-19}\ \mathrm{g}}{4.1888 \times 10^{-21}\ \mathrm{L}} = 39.64\ \mathrm{g/L}.
   $$

## Regimes and model breakdown

Ideal and Flory chain-scaling models face concrete boundaries in aqueous bioinks:

- **Finite extensibility of short crosslink strands:** The Gaussian entropic spring $f = (3 k_B T / (N b^2)) R$ breaks down once extension exceeds $R / L \gtrsim 0.4$; real strands follow the inverse Langevin law (FJC) or Marko–Siggia force-extension law (WLC), diverging sharply as $R \to L$.
- **Electrostatic persistence length in polyelectrolytes:** For charged biofabrication polysaccharides (alginate, hyaluronic acid), backbone electrostatic repulsion adds a salt-dependent Odijk–Skolnick–Fixman electrostatic persistence length $l_{p,\mathrm{el}} \propto \kappa_D^{-2} \propto I_{\mathrm{salt}}^{-1}$, causing coils to shrink drastically when transferred from deionized water into $150\ \mathrm{mM}$ physiological PBS.
- **Cancellations in Flory's mean-field derivation:** Flory's $\nu = 3/5 = 0.600$ overestimates both the excluded-volume repulsion and the Gaussian stretching energy, which largely cancel to match renormalization-group $\nu \approx 0.588$ in 3D, but fails for the exact free-energy prefactors and correlation functions.
- **Physical association and helix formation:** Gelatin (denatured collagen) forms reversible triple-helical physical junctions below $\sim 25\text{–}30^\circ\mathrm{C}$, replacing simple neutral random-coil scaling with thermo-reversible associative gelation.

All chain conformations, persistence lengths, and overlap concentrations above are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical or regulatory claims.
