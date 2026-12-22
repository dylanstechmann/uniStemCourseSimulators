# Adhesion, cytoskeleton, and force transmission

Cells couple their mechanical environment to internal structures through a chain of molecular attachments. Extracellular-matrix (ECM) ligands bind integrins; integrins cluster and connect through adhesion proteins to actin filaments; actomyosin tension loads the cytoskeleton; and cytoskeletal structures communicate with the nucleus. The links are dynamic and biochemical, not a rigid cable. Force transmission depends on whether the attachments form, how they are organized, and how quickly they turn over.

## Follow the load path

Integrins span the plasma membrane. Their extracellular domains engage matrix ligands, while their intracellular tails associate with adaptor proteins such as talin, kindlin, paxillin, and vinculin. These proteins connect and organize the actin cytoskeleton and can change recruitment or conformation under load. Actin and myosin generate and resist tension; the resulting load can be transmitted through cytoskeletal networks toward the nucleus, including through LINC-complex connections at the nuclear envelope. Signaling can also remodel the cytoskeleton and adhesion assembly, creating feedback between the cell's internal state and its mechanical environment.

In quasi-static equilibrium at a single focal adhesion of area $A_{\mathrm{FA}}$ containing $N$ engaged integrin–adaptor links carrying individual forces $\mathbf{f}_k$, the total actomyosin load balanced across the interface equals the integrated surface traction $\mathbf{T}(\mathbf{x})$:

$$
\mathbf{F}_{\mathrm{FA}} = \sum_{k=1}^{N} \mathbf{f}_k = \iint_{A_{\mathrm{FA}}} \mathbf{T}(\mathbf{x})\,dA, \qquad \bar{f}_{\mathrm{bond}} = \frac{\|\mathbf{F}_{\mathrm{FA}}\|}{N} = \frac{\bar{T}}{\rho_{\mathrm{bond}}},
$$

where $\bar{T} = \|\mathbf{F}_{\mathrm{FA}}\|/A_{\mathrm{FA}}$ is the mean traction magnitude and $\rho_{\mathrm{bond}} = N / A_{\mathrm{FA}}$ is the engaged bond density. Force at one adhesion is therefore not determined by total adhesive area alone. A large patch and many smaller separated contacts can present the same area $A_{\mathrm{tot}}$ while differing in edge length, spacing, local load distribution, and access for adhesion proteins. For $N_p$ identical square patches of side $a$ with fixed total area $A_{\mathrm{tot}} = N_p a^2$, the individual patch area and total perimeter scale as

$$
A_{\mathrm{patch}} = \frac{A_{\mathrm{tot}}}{N_p}, \qquad P_{\mathrm{tot}} = 4 N_p a = 4\sqrt{N_p A_{\mathrm{tot}}}, \qquad \frac{P_{\mathrm{tot}}}{A_{\mathrm{tot}}} = 4\sqrt{\frac{N_p}{A_{\mathrm{tot}}}}.
$$

Splitting a single contact into $N_p$ equal squares multiplies the perimeter-to-area ratio by $\sqrt{N_p}$. Cells may therefore organize distinct local signals even when a bulk measurement says the total amount of ligand is equal. Geometry motivates a prediction; it does not prove that one layout will produce a particular cell fate or response.

**Synthetic geometry comparison.** A total adhesive area of $A_{\mathrm{tot}} = 100\;\mu\mathrm{m}^2$ can be presented as one $10\;\mu\mathrm{m} \times 10\;\mu\mathrm{m}$ patch ($N_p = 1$) or as sixteen $2.5\;\mu\mathrm{m} \times 2.5\;\mu\mathrm{m}$ patches ($N_p = 16$):

$$
\begin{aligned}
N_p = 1:\quad & A_{\mathrm{patch}} = 100\;\mu\mathrm{m}^2, \qquad P_{\mathrm{tot}} = 40\;\mu\mathrm{m}, \qquad \frac{P_{\mathrm{tot}}}{A_{\mathrm{tot}}} = 0.40\;\mu\mathrm{m}^{-1}, \\
N_p = 16:\quad & A_{\mathrm{patch}} = 6.25\;\mu\mathrm{m}^2, \qquad P_{\mathrm{tot}} = 160\;\mu\mathrm{m}, \qquad \frac{P_{\mathrm{tot}}}{A_{\mathrm{tot}}} = 1.60\;\mu\mathrm{m}^{-1}.
\end{aligned}
$$

Both layouts sum to $100\;\mu\mathrm{m}^2$, yet the sixteen-patch layout carries four times the boundary length and distinct inter-patch spacing. Without measuring force, adhesion-protein recruitment, or a downstream response, the area calculation alone cannot say which arrangement transmits more force or produces stronger signaling.

## Separate mechanical and biochemical cues

Substrate stiffness, ligand identity, ligand density, tether mobility, topography, and cell geometry are distinct variables. They can interact biologically: a stiffer substrate can alter traction only when cells can engage and remodel their adhesions, and changing ligand availability can alter that engagement. An experiment that changes stiffness and ligand density together cannot assign an observed difference to one factor without additional design or evidence. Keep each factor and its measurement explicit, and avoid treating stiffness alone as a cell-fate instruction.

The cell also reshapes its own contacts. Spreading changes the number and arrangement of adhesions; contractility changes load; and the resulting signaling can alter adhesion maturation. A snapshot of adhesion area or a single traction summary captures only part of this dynamic process. The time of observation, cell state, ligand presentation, and mechanical history matter when comparing measurements.

## What traction-force microscopy measures

Traction-force microscopy (TFM) observes deformation of a compliant substrate, often by tracking embedded fluorescent markers before and during cell loading. The observed **displacement field** $\mathbf{u}(\mathbf{x})$ is not itself a force field. For a linear, isotropic, elastic half-space of Young's modulus $E$ and Poisson's ratio $\nu$, surface displacement is linked to the surface traction field $\mathbf{T}(\mathbf{x}')$ by a convolution with the Boussinesq–Green tensor $\mathbf{G}(\mathbf{r})$:

$$
\mathbf{u}(\mathbf{x}) = \iint_{\mathbb{R}^2} \mathbf{G}(\mathbf{x} - \mathbf{x}')\,\mathbf{T}(\mathbf{x}')\,d^2\mathbf{x}', \qquad G_{ij}(\mathbf{r}) = \frac{1 + \nu}{\pi E r}\left[(1 - \nu)\,\delta_{ij} + \nu\,\frac{r_i r_j}{r^2}\right],
$$

where $r = \|\mathbf{r}\| = \|\mathbf{x} - \mathbf{x}'\|$ and indices $i, j \in \{x, y\}$ denote in-plane coordinates on the surface $z = 0$. To infer traction from measured bead motion, an analysis needs a calibrated substrate mechanical model ($E, \nu$, and finite thickness if relevant), the boundary conditions and geometry, and an **inverse solution** that maps deformation back to surface stresses.

Because a localized force produces a spatially decaying displacement halo ($\|\mathbf{G}(\mathbf{r})\| \propto 1/r$), the forward convolution smooths fine spatial features: in Fourier space, $\|\tilde{\mathbf{G}}(\mathbf{k})\| \propto (E\|\mathbf{k}\|)^{-1}$ decays at high spatial wavenumber $\|\mathbf{k}\|$. Naive inversion therefore amplifies high-frequency measurement noise in $\mathbf{u}_{\mathrm{obs}}$. **Regularization** (commonly Tikhonov / $L^2$ regularization) stabilizes the estimate by minimizing a penalized residual:

$$
\hat{\mathbf{T}}_\lambda = \arg\min_{\mathbf{T}} \left\{ \|\mathcal{G}\mathbf{T} - \mathbf{u}_{\mathrm{obs}}\|_2^2 + \lambda^2 \|\mathbf{T}\|_2^2 \right\},
$$

where $\mathcal{G}$ is the discrete forward operator and $\lambda > 0$ is the regularization parameter. Regularization suppresses noise by preferring smoother or lower-norm traction fields, but that preference is an assumption and can attenuate real fine-scale peaks at individual adhesions. Moreover, because $\mathcal{G} \propto 1/E$, any fractional error in the substrate modulus $E$ scales inferred tractions proportionally even if marker tracking is exact. Report the measured displacement separately from the inferred traction and identify the calibration and regularization assumptions.

From an inferred traction field and observed displacement field, one can also compute global mechanical equilibrium checks (for a free cell with negligible fluid drag) and the elastic strain energy stored in the substrate:

$$
\iint_{\Omega} \mathbf{T}(\mathbf{x})\,d^2\mathbf{x} = \mathbf{0}, \qquad \iint_{\Omega} \mathbf{x} \times \mathbf{T}(\mathbf{x})\,d^2\mathbf{x} = \mathbf{0}, \qquad U_{\mathrm{TFM}} = \frac{1}{2}\iint_{\Omega} \mathbf{T}(\mathbf{x}) \cdot \mathbf{u}(\mathbf{x})\,d^2\mathbf{x}.
$$

TFM estimates forces exerted at the cell–substrate interface under the assumed substrate model. It does not directly measure tension in every actin filament, force at each integrin, or stress in the nucleus. Complementary observations of adhesion organization, cytoskeletal state, and downstream response test different links in the proposed path. A correlation between traction and a signaling marker alone does not establish which link caused the other.

## Interpret a mechanistic comparison carefully

When two adhesive layouts have equal total ligand area, a difference in local adhesion recruitment or signaling is consistent with a geometry-dependent mechanism, provided other features are adequately controlled. A null difference under one spacing, cell state, and time point does not show that geometry is irrelevant in all contexts. Measurements should distinguish the patterned cue, the cell's mechanical response, and the downstream readout, with independent experimental units and measurement uncertainty made clear.

All values in this reading are synthetic teaching examples. The load path is a framework for forming and testing hypotheses, not a protocol for preparing a substrate or manipulating cells and not a prediction about any real cell type.

## Common mistakes

- Treating integrin-to-nucleus force transmission as a single rigid molecular chain.
- Assuming equal total ligand area means equal local adhesion geometry or signaling.
- Changing stiffness, ligand density, and tether mobility together, then assigning the outcome to stiffness alone.
- Calling substrate displacement a direct measurement of traction force without a calibrated inverse model.
- Treating a regularized traction map as uniquely determined by the observed marker motion.
