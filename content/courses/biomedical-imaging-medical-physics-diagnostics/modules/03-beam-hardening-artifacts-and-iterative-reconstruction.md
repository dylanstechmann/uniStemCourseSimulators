# Beam Hardening, Scatter, Partial-Volume Artifacts & Iterative Algebraic Reconstruction (ART/SART)

## Learning aims

Analytical filtered back-projection (FBP) is mathematically exact only when measured projection values equal noiseless, strictly linear monochromatic line integrals of the phantom's attenuation field. Real X-ray phantom benches violate that linear ideal in three major physical ways: polychromatic spectra harden selectively along thick paths to scoop out uniform water cylinders (**beam-hardening cupping**), wide-angle Compton scatter injects positive stray flux onto detectors to depress apparent attenuation (**scatter bias**), and finite detector and slice apertures average across sharp material boundaries (**linear and nonlinear partial-volume artifacts**). Moreover, whenever an open-hardware micro-CT bench collects sparse angular views or low photon counts, FBP's continuous-sampling assumption breaks down into severe radial streaks. This lesson quantifies cupping HU drop, polynomial water-path beam-hardening linearization, scatter-to-primary ratio (SPR) attenuation bias, linear versus Jensen-inequality nonlinear partial-volume errors, and discrete iterative algebraic reconstruction using Kaczmarz ART and simultaneous ART (SART).

Every phantom geometry, artifact coefficient, and algebraic system matrix analyzed here is strictly a `synthetic-original` teaching construction from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, making zero human imaging, patient radiological exposure, or FDA 510(k) medical-device claims.

## Physical origins of CT phantom artifacts

Every systematic CT artifact arises because raw detector readings depart from the linear Radon forward model $p_\theta(s) = \int \mu\,d\ell$:

1. **Polychromatic beam-hardening cupping and dark bands:** As shown in Module 1, softer low-energy photons attenuate far faster than harder high-energy photons. Across a uniform cylindrical distilled-water phantom, rays passing through the central diameter travel much farther than peripheral tangent rays, hardening more strongly and yielding a lower effective attenuation coefficient $\mu_{\mathrm{eff}}(L) < \mu_{\mathrm{eff}}(0)$. When FBP reconstructs those depressed central line integrals as if the beam were monochromatic, the uniform water cylinder artificially dips in the center—creating a bowl-shaped **cupping artifact**. Between two dense PTFE or aluminum inserts, rays traversing both rods harden even more severely, painting dark connecting **beam-hardening streaks**. Notice a critical operational test: increasing tube current ($\mathrm{mA}$) reduces random quantum noise yet leaves spectrum shape unchanged—so raising $\mathrm{mA}$ never removes beam-hardening cupping!
2. **Compton scatter bias:** In wide-cone benchtop phantom scanners lacking tight anti-scatter collimation, photons undergoing Compton scattering inside the phantom deflect onto neighboring detector pixels. Letting $I_p$ denote true unscattered primary intensity and $I_s$ denote smooth additive scatter intensity defines the **scatter-to-primary ratio** $\mathrm{SPR} = I_s / I_p$. Because detectors measure $I_{\mathrm{meas}} = I_p + I_s > I_p$, taking the negative logarithm always biases measured attenuation **downward**, washing out low-contrast phantom inserts and mimicking beam-hardening cupping.
3. **Linear and nonlinear partial-volume artifacts:** When a finite CT voxel straddles a clean boundary between two phantom plastics (say PTFE and water), linear voxel averaging produces an intermediate HU weighted by fractional volumes. More subtly, across a finite detector ray width containing both a dense wire and surrounding water, the detector sums transmitted intensities **before** logarithmic conversion, triggering Jensen's inequality nonlinearity and view-dependent dark streaks!

## Derivation: artifact bias equations, polynomial linearization & ART/SART updates

Begin with **cupping HU quantification** on a uniform water cylinder whose peripheral reference voxels reconstruct at $\mu_{\mathrm{edge}} = \mu_w$ ($0\ \mathrm{HU}$) while central voxels depress to $\mu_{\mathrm{center}} < \mu_w$. By the Hounsfield Unit definition, the central cupping drop magnitude is:

$$
|\Delta\mathrm{HU}| = 1000\,\frac{|\mu_{\mathrm{center}} - \mu_{\mathrm{edge}}|}{\mu_{\mathrm{edge}}}.
$$

For a single-material water-equivalent phantom, measured polychromatic line integral $p_{\mathrm{meas}}(L)$ is a smooth concave function of true monochromatic equivalent thickness $p_{\mathrm{true}} = \mu_w L$. Inverting that monotonic curve empirically using water slabs of known thickness yields a **water beam-hardening polynomial linearization correction**:

$$
p_{\mathrm{corr}} = p_{\mathrm{meas}} + c_2\,p_{\mathrm{meas}}^2 + c_3\,p_{\mathrm{meas}}^3 + \cdots,
$$

with $c_2 > 0$ boosting depressed long-path projections back onto a linear slope prior to FBP! (Two-material phantoms containing high-$Z$ bone-mimicking or aluminum rods require dual-energy decomposition or iterative post-reconstruction bone-hardening correction.)

Next derive the exact **scatter line-integral bias**. With true primary transmission $T_p = I_p / I_0 = e^{-p_{\mathrm{true}}}$ and additive scatter $I_s = \mathrm{SPR}\cdot I_p$, total measured transmission becomes $T_{\mathrm{meas}} = (I_p + I_s)/I_0 = T_p(1 + \mathrm{SPR})$, so the negatively biased apparent line integral equals:

$$
p_{\mathrm{meas}} = -\ln\!\bigl(T_p\,(1 + \mathrm{SPR})\bigr) = p_{\mathrm{true}} - \ln(1 + \mathrm{SPR}).
$$

Observe that even a modest $\mathrm{SPR} = 0.25$ subtracts $\ln(1.25) = 0.2231$ directly from the line integral—comparable to removing more than $1.1\ \mathrm{cm}$ of water!

Now distinguish **linear** versus **nonlinear partial-volume averaging**. Inside a single reconstructed voxel with volume fractions $f_1 + f_2 = 1$, linear attenuation averages as $\mu_{\mathrm{vox}} = f_1\mu_1 + f_2\mu_2$, which maps directly onto HU:

$$
\mathrm{HU}_{\mathrm{vox}} = f_1\,\mathrm{HU}_1 + f_2\,\mathrm{HU}_2.
$$

Across a ray sub-beam split into fractions $f_1, f_2$ traversing line integrals $p_1, p_2$, however, the detector sums exponentials prior to the logarithm. Because $g(p) = e^{-p}$ is strictly convex, **Jensen's inequality** enforces:

$$
f_1 e^{-p_1} + f_2 e^{-p_2} > \exp\!\bigl(-(f_1 p_1 + f_2 p_2)\bigr) \implies p_{\mathrm{meas}} = -\ln\!\bigl(f_1 e^{-p_1} + f_2 e^{-p_2}\bigr) < f_1 p_1 + f_2 p_2.
$$

Whenever $|p_1 - p_2|$ is large (for example, a sharp metal pin partially intercepting a thick CT slice), this exponential deficit varies strongly with projection angle and radiates dark streaks across the image.

Finally, formulate **discrete iterative algebraic reconstruction**. Discretize the 2D phantom into $N$ unknown pixel attenuations $\mathbf{x} \in \mathbb{R}^N$ and model all $M$ measured X-ray rays via system matrix $\mathbf{A} \in \mathbb{R}^{M \times N}$ (where entry $a_{ij}$ equals the intersection length of ray $i$ through pixel $j$):

$$
\mathbf{A}\mathbf{x} = \mathbf{b}, \qquad \sum_{j=1}^{N} a_{ij}\,x_j = b_i \quad (i = 1, \dots, M).
$$

Each equation $\mathbf{a}_i \cdot \mathbf{x} = b_i$ defines a hyperplane in $\mathbb{R}^N$. The **Algebraic Reconstruction Technique (ART)**—Kaczmarz's sequential row projection method—projects current estimate $\mathbf{x}^{(k)}$ orthogonally toward hyperplane $i$ with relaxation parameter $\lambda \in (0, 2)$:

$$
\mathbf{x}^{(k+1)} = \mathbf{x}^{(k)} + \lambda\,\frac{b_i - \mathbf{a}_i \cdot \mathbf{x}^{(k)}}{\|\mathbf{a}_i\|_2^2}\,\mathbf{a}_i.
$$

In noiseless consistent systems, $\mathbf{x}^{(k)}$ converges monotonically toward the minimum-norm solution; in noisy phantom scans, however, sequential single-ray ART chases individual ray noise, producing salt-and-pepper graininess. **Simultaneous ART (SART)** cures that instability by accumulating weighted corrections simultaneously across all rays belonging to one view angle $\theta$ (normalizing by row sums $a_{i+} = \sum_j a_{ij}$ and column sums $a_{+j} = \sum_i a_{ij}$) before updating $x_j$:

$$
x_j^{(k+1)} = x_j^{(k)} + \frac{\lambda}{a_{+j}} \sum_{i \in \text{view }\theta} \frac{b_i - \mathbf{a}_i \cdot \mathbf{x}^{(k)}}{a_{i+}}\,a_{ij}.
$$

Adding non-negativity ($x_j \ge 0$) and edge-preserving regularization (such as total variation or Huber penalties in model-based iterative reconstruction, MBIR) allows iterative solvers to beat FBP dramatically under sparse angular sampling, missing-angle wedges, and low-flux Poisson noise.

## Fully worked example

Carry out five numerical artifact and iterative-reconstruction calculations on our synthetic water-and-PTFE CT phantom bench:

1. **Central cupping drop ($\mu_{\mathrm{edge}} = 0.1950\ \mathrm{cm}^{-1}$ vs. $\mu_{\mathrm{center}} = 0.1872\ \mathrm{cm}^{-1}$):**
   $$
   |\Delta\mathrm{HU}| = 1000\,\frac{|0.1872 - 0.1950|}{0.1950} = 1000\,\frac{0.0078}{0.1950} = 40.0\ \mathrm{HU}.
   $$
   In a wider water cylinder where central attenuation depresses further to $0.1833\ \mathrm{cm}^{-1}$, cupping deepens to $1000(0.0117 / 0.1950) = 60.0\ \mathrm{HU}$.

2. **Second-order polynomial beam-hardening linearization ($c_2 = 0.0450$, $p_{\mathrm{meas}} = 2.00$):**
   $$
   p_{\mathrm{corr}} = 2.00 + 0.0450(2.00)^2 = 2.00 + 0.180 = 2.180.
   $$

3. **Compton scatter bias ($T_p = 0.100$, $\mathrm{SPR} = 0.250$):**
   True line integral is $p_{\mathrm{true}} = -\ln(0.100) = 2.3026$. Unrejected scatter elevates measured transmission to $T_{\mathrm{meas}} = 0.100(1 + 0.250) = 0.125$, biasing the apparent integral downward to:
   $$
   p_{\mathrm{meas}} = -\ln(0.125) = 2.0794 \qquad (\text{bias} = -0.2231 = -\ln 1.25).
   $$

4. **Linear partial-volume HU ($35\%$ PTFE at $+900\ \mathrm{HU}$, $65\%$ water at $0\ \mathrm{HU}$):**
   $$
   \mathrm{HU}_{\mathrm{vox}} = 0.35(900) + 0.65(0) = +315.0\ \mathrm{HU}.
   $$

5. **Single relaxed Kaczmarz ART update ($\mathbf{a} = [1.0, 2.0]\ \mathrm{cm}$, $b = 1.00$, $\mathbf{x}^{(0)} = [0.10, 0.10]\ \mathrm{cm}^{-1}$, $\lambda = 0.80$):**
   Forward projection gives $\mathbf{a}\cdot\mathbf{x}^{(0)} = (1.0)(0.10) + (2.0)(0.10) = 0.30$, leaving residual $b - \mathbf{a}\cdot\mathbf{x}^{(0)} = 0.70$, with squared norm $\|\mathbf{a}\|_2^2 = 1.0^2 + 2.0^2 = 5.0\ \mathrm{cm}^2$. Updating both voxels yields:
   $$
   x_1^{(1)} = 0.10 + 0.80\left(\frac{0.70}{5.0}\right)(1.0) = 0.212\ \mathrm{cm}^{-1}, \qquad x_2^{(1)} = 0.10 + 0.80\left(\frac{0.70}{5.0}\right)(2.0) = 0.324\ \mathrm{cm}^{-1}.
   $$
   Check the updated forward projection: $1.0(0.212) + 2.0(0.324) = 0.860$, reducing the initial $0.70$ residual by exactly $80\%$ (the relaxation factor $\lambda = 0.80$) in one step!

## Regimes and model breakdown

Recognize three limitations when deploying artifact corrections and iterative solvers:

- **Water-polynomial failure on high-$Z$ inserts:** A single-material polynomial $p + c_2 p^2$ calibrated solely on water under-corrects dense aluminum or iodine inserts whose photoelectric K-edge hardening differs sharply from water's Compton-dominated curve.
- **Semi-convergence in noisy ART/SART:** Without explicit statistical noise weighting or early stopping / regularization, iterating ART/SART indefinitely begins fitting high-frequency detector noise—degrading phantom SNR after an optimal intermediate iteration count.
- **Non-stationary resolution in regularized MBIR:** Nonlinear edge-preserving penalties make local PSF and MTF depend on object contrast and background noise, complicating linear-systems quality metrics (Module 12).

All artifact derivations and algebraic updates here are `synthetic-original` water-and-polymer phantom constructions from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging, patient radiological exposure, or FDA 510(k) device claims.
