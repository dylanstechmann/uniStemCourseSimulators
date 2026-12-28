# Finite-Volume Conservation Laws, Control-Volume Flux Balance & Unstructured Mesh Quality

## Learning aims

While solid mechanics almost universally favors the Finite Element Method, industrial Computational Fluid Dynamics (CFD)—from OpenFOAM and SU2 to aerospace and thermal-hydraulics solvers—relies overwhelmingly on the **Finite Volume Method (FVM)**. Why? Because fluid flow is governed by hyperbolic and mixed elliptic–hyperbolic conservation laws (mass, momentum, energy, chemical species) where exact discrete conservation across every control volume and across shocks or abrupt density jumps is paramount! By integrating the PDE directly over discrete control volumes and applying the **Gauss divergence theorem**, FVM expresses every balance in terms of fluxes crossing cell faces. Whenever two neighboring cells share an interior face, the flux leaving cell $P$ equals the negative of the flux entering neighbor $N$ identically—guaranteeing **telescoping exact local and global conservation** even on highly unstructured polyhedral meshes!

Building directly on fluid mechanics (`fluid-mechanics`) and heat and mass transfer (`heat-mass-transfer`), this module formulates the integral finite-volume conservation law, proves telescoping discrete flux balance, derives **over-relaxed non-orthogonal diffusive flux decomposition** on skewed unstructured meshes, quantifies **equiangle cell skewness** and **boundary-layer prism inflation thickness**, and audits global discrete mass-conservation residuals.

## Integral conservation laws and telescoping discrete flux cancellation

Consider a generic conserved scalar property $\phi$ (mass per unit mass $1$, velocity component $u_i$, enthalpy $h$, or species mass fraction $Y_k$) transported by velocity field $\mathbf{u}$ with diffusivity $\Gamma$ and volumetric source $S_\phi$ inside a stationary control volume $V_P$ bounded by planar faces $f \in \partial V_P$ with outward area vectors $\mathbf{S}_f = A_f\,\mathbf{n}_f$:

$$
\frac{d}{dt}\int_{V_P} \rho\,\phi\,dV + \oint_{\partial V_P} \left(\rho\,\mathbf{u}\,\phi - \Gamma\,\nabla\phi\right)\cdot d\mathbf{S} = \int_{V_P} S_\phi\,dV.
$$

Replacing volume averages by cell-center values $\phi_P$ and surface integrals by sums over all faces $f$ of cell $P$ yields the discrete **semi-discrete finite-volume balance**:

$$
V_P\,\frac{d(\rho\phi)_P}{dt} + \sum_{f \in \partial V_P} \mathbf{F}_f \cdot \mathbf{S}_f = S_{\phi,P}\,V_P, \qquad \mathbf{F}_f = \rho_f\,\mathbf{u}_f\,\phi_f - \Gamma_f\,(\nabla\phi)_f.
$$

Now sum this discrete balance over ALL cells $P = 1, \dots, M$ in the computational domain. Every interior face $f$ separates exactly two cells—owner $P$ (with outward area $+\mathbf{S}_f$) and neighbor $N$ (with outward area $-\mathbf{S}_f$). Provided the solver computes one unique face flux $\mathbf{F}_f$ per interior face, the contributions $+\mathbf{F}_f\cdot\mathbf{S}_f$ and $-\mathbf{F}_f\cdot\mathbf{S}_f$ **cancel identically to machine precision**! Every internal face telescopes out of the sum, leaving ONLY external domain boundary fluxes balancing total domain storage and sources:

$$
\sum_{P=1}^{M} V_P\,\frac{d(\rho\phi)_P}{dt} + \sum_{f \in \partial\Omega_{\mathrm{ext}}} \mathbf{F}_f \cdot \mathbf{S}_f = \sum_{P=1}^{M} S_{\phi,P}\,V_P.
$$

This exact telescoping property explains why finite-volume CFD preserves mass, momentum, and energy cleanly on coarse and unstructured grids alike, whereas non-conservative finite differences can silently leak mass or predict wrong shock speeds!

## Derivation: non-orthogonal flux decomposition, mesh skewness, and inflation layers

### 1. Over-relaxed diffusive flux decomposition on non-orthogonal grids

On an orthogonal Cartesian mesh, the vector $\mathbf{d}_{PN} = \mathbf{x}_N - \mathbf{x}_P$ connecting adjacent cell centers runs strictly parallel to the face outward normal $\mathbf{n}_f$, so the diffusive flux is purely two-point: $-\Gamma_f (\nabla\phi)_f \cdot \mathbf{S}_f \approx -\Gamma_f (A_f / d_{PN})(\phi_N - \phi_P)$. On real unstructured tetrahedral, hexahedral, or polyhedral grids, $\mathbf{d}_{PN}$ tilts at a **non-orthogonality angle** $\theta_{\mathrm{no}}$ relative to $\mathbf{S}_f$! Decomposing the face area vector into an **orthogonal part** $\mathbf{E}_f$ parallel to $\mathbf{d}_{PN}$ and a **non-orthogonal cross-diffusion part** $\mathbf{T}_f = \mathbf{S}_f - \mathbf{E}_f$:

$$
\Gamma_f\,(\nabla\phi)_f \cdot \mathbf{S}_f = \underbrace{\Gamma_f\,\frac{|\mathbf{E}_f|}{|\mathbf{d}_{PN}|}\left(\phi_N - \phi_P\right)}_{\text{implicit orthogonal part}} + \underbrace{\Gamma_f\,(\nabla\phi)_f \cdot \mathbf{T}_f}_{\text{explicit deferred cross-diffusion}}.
$$

The standard OpenFOAM **over-relaxed decomposition** aligns $\mathbf{E}_f$ with $\mathbf{d}_{PN}$ such that $\mathbf{T}_f$ is strictly perpendicular to $\mathbf{S}_f$ ($\mathbf{T}_f \cdot \mathbf{S}_f = 0$), maximizing implicit diagonal dominance:

$$
\mathbf{E}_f = \frac{|\mathbf{S}_f|^2}{\mathbf{d}_{PN}\cdot\mathbf{S}_f}\,\mathbf{d}_{PN} \implies |\mathbf{E}_f| = \frac{A_f}{\cos\theta_{\mathrm{no}}}, \qquad |\mathbf{T}_f| = A_f\,\tan\theta_{\mathrm{no}}.
$$

Watch what happens as non-orthogonality grows! At $\theta_{\mathrm{no}} = 0^\circ$, $|\mathbf{E}_f| = A_f$ and $|\mathbf{T}_f| = 0$. At $\theta_{\mathrm{no}} = 60^\circ$, $|\mathbf{T}_f| = 1.73\,A_f$; by $\theta_{\mathrm{no}} > 70^\circ$–$80^\circ$, $\tan\theta_{\mathrm{no}}$ explodes, causing the explicit deferred correction to overwhelm diagonal dominance and destabilize pressure–velocity iterations unless non-orthogonal correctors and gradient limiters are enforced!

### 2. Unstructured mesh equiangle skewness and boundary-layer inflation

Cell distortion is monitored prior to launching any CFD run using **equiangle skewness** $S \in [0, 1)$, comparing maximum and minimum interior vertex angles ($\theta_{\max}, \theta_{\min}$) against the ideal equilateral angle $\theta_e$ ($60^\circ$ for triangles/tetrahedra, $90^\circ$ for quadrilaterals/hexahedra):

$$
S = \max\!\left(\frac{\theta_{\max} - \theta_e}{180^\circ - \theta_e},\ \frac{\theta_e - \theta_{\min}}{\theta_e}\right).
$$

Equilateral triangles and squares yield $S = 0$; sliver cells approaching collapse yield $S \to 1$. Practical CFD mesh-quality gates demand $S_{\max} \le 0.80$–$0.85$ (with mean skewness below $0.30$) and non-orthogonality below $70^\circ$.

To resolve steep near-wall velocity and thermal boundary layers efficiently without filling the bulk flow with tiny isotropic cells, mesh generators extrude $N$ anisotropic **prism/hexahedral inflation layers** off the wall starting from first-cell thickness $\Delta y_1$ with constant geometric growth ratio $g > 1$ (typically $g = 1.15$–$1.25$). The total thickness $H$ of the $N$-layer inflation stack follows the finite geometric series:

$$
H = \sum_{k=0}^{N-1} \Delta y_1\,g^k = \Delta y_1\,\frac{g^N - 1}{g - 1}.
$$

| Mesh Quality Metric | Healthy CFD Target | Warning Zone | Failure Risk |
|---|---|---|---|
| Equiangle skewness $S_{\max}$ | $\le 0.50$ (mean $< 0.25$) | $0.75$–$0.85$ | $> 0.90$: gradient blow-up, pressure oscillations |
| Non-orthogonality $\theta_{\mathrm{no}}$ | $\le 40^\circ$ | $60^\circ$–$70^\circ$ | $> 80^\circ$: explicit cross-diffusion divergence |
| Boundary-layer growth ratio $g$ | $1.10$–$1.20$ | $1.25$–$1.35$ | $> 1.50$: truncation error degrades to 1st order |
| Global mass residual imbalance | $< 0.01\%$–$0.1\%$ | $0.5\%$–$1.0\%$ | Unconverged continuity / erroneous drag & Nusselt |

## Fully worked example

Calculate steady finite-volume flux balance, over-relaxed non-orthogonal conductance, equiangle skewness, prism stack thickness, and global mass imbalance.

1. **Steady 1D finite-volume thermal conservation balance:**
   A single control volume of length $\Delta x = 0.050\ \mathrm{m}$ and cross-sectional area $A = 0.020\ \mathrm{m^2}$ (volume $V_P = 1.00 \times 10^{-3}\ \mathrm{m^3}$) receives left-face inward heat transfer $Q_w = 15.0\ \mathrm{W}$ while generating uniform volumetric heat $S = 40{,}000\ \mathrm{W/m^3}$. Steady integral conservation $Q_e - Q_w = S V_P$ yields outward right-face heat rate:

$$
Q_e = Q_w + S\,A\,\Delta x = 15.0 + (40{,}000)(0.020)(0.050) = 15.0 + 40.0 = 55.0\ \mathrm{W}.
$$

   *(Check variant: increasing volumetric generation by $50\%$ to $S = 60{,}000\ \mathrm{W/m^3}$ raises outward heat rate to $Q_e = 15.0 + 60.0 = 75.0\ \mathrm{W}$.)*

2. **Over-relaxed non-orthogonal diffusive conductance ($D_f$):**
   Two neighboring cells with thermal conductivity $k = 50.0\ \mathrm{W/(m\cdot K)}$ share a face of area $A_f = 0.040\ \mathrm{m^2}$ at center-to-center spacing $d_{PN} = 0.020\ \mathrm{m}$ and non-orthogonality angle $\theta_{\mathrm{no}} = 36.87^\circ$ ($\cos\theta_{\mathrm{no}} = 0.800$). The over-relaxed orthogonal area magnitude and implicit diffusive conductance are:

$$
|\mathbf{E}_f| = \frac{A_f}{\cos\theta_{\mathrm{no}}} = \frac{0.040}{0.800} = 0.050\ \mathrm{m^2}, \qquad D_f = \frac{k\,|\mathbf{E}_f|}{d_{PN}} = \frac{50.0\,(0.050)}{0.020} = 125.0\ \mathrm{W/K}.
$$

3. **Triangular cell equiangle skewness ($S$):**
   A stretched unstructured triangle has interior angles $120^\circ$, $40^\circ$, and $20^\circ$ ($\theta_e = 60^\circ$):

$$
S = \max\!\left(\frac{120^\circ - 60^\circ}{180^\circ - 60^\circ},\ \frac{60^\circ - 20^\circ}{60^\circ}\right) = \max(0.5000,\ 0.6667) = 0.6667.
$$

   Notice the sharp $20^\circ$ minimum angle governs skewness ($0.667$), not the $120^\circ$ obtuse angle ($0.500$)!

4. **Boundary-layer inflation stack height ($H$) and global mass-balance residual:**
   - Extruding $N = 10$ prism layers from $\Delta y_1 = 0.020\ \mathrm{mm}$ at growth ratio $g = 1.20$ builds total near-wall stack thickness:

$$
H = 0.020\,\frac{(1.20)^{10} - 1}{1.20 - 1} = 0.020\,\frac{6.19174 - 1}{0.20} = 0.5192\ \mathrm{mm}.
$$

   - If a steady CFD run reports inlet mass flow $\dot{m}_{\mathrm{in}} = 2.400\ \mathrm{kg/s}$ and two branch outlets $\dot{m}_{\mathrm{out},1} = 1.520\ \mathrm{kg/s}$ and $\dot{m}_{\mathrm{out},2} = 0.868\ \mathrm{kg/s}$ (sum $2.388\ \mathrm{kg/s}$), the relative global mass-conservation imbalance is $100 \times |2.400 - 2.388| / 2.400 = 0.500\%$—signaling incomplete iterative convergence even though the FVM formulation itself is strictly conservative!

## Regimes, assumptions, and non-operational scope boundaries

Cell-centered FVM assumes piecewise smooth variation across neighboring cell centers for Green–Gauss or least-squares gradient reconstruction; extreme skewness ($S > 0.90$), severe face-centroid offset (face skewness), or sudden $2:1$ hanging-node size jumps degrade spatial accuracy locally to first order or worse. All finite-volume balances, mesh metrics, and numerical checks in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) design stamp, no ASME BPVC or nuclear thermal-hydraulics qualification, no FAA/EASA aerodynamic certification, no university academic credit, and no HR credentialing**.
