# Traction forces from micropillars: force from deflection, and what the substrate really is

Cells pull on what they attach to, and the size and pattern of those forces tell how they sense stiffness. A microfabricated array of flexible pillars turns the measurement into one of geometry: each pillar bends like a cantilever, and its tip deflection, which a microscope can resolve, gives the force on it through Hooke's law. This lesson derives the stiffness of a pillar from beam theory, converts deflections into forces and stresses, shows how strongly the stiffness depends on the pillar's diameter and height, and states what an array of pillars is and is not as a model of a substrate. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the bending stiffness of a cylindrical pillar and the force and traction stress from a measured deflection.
2. Use the scaling of the stiffness with the pillar's diameter and height to design an array.
3. Evaluate the limits of the beam model and of pillars as a model of a continuous substrate.

## The pillar as a cantilever

Consider a slender cylindrical pillar of Young's modulus $E$, diameter $d$, and height $L$, rigidly clamped at its base ($z = 0$) and subjected to a lateral traction force $F$ at its free tip ($z = L$). In small-deflection Euler–Bernoulli beam theory, the bending moment $M(z) = F(L - z)$ governs the transverse deflection $w(z)$:

$$
EI\,\frac{d^2 w}{dz^2} = F(L - z), \qquad w(0) = 0, \qquad w'(0) = 0.
$$

Integrating twice with respect to $z$ gives the elastic curve $w(z)$ and tip deflection $x = w(L)$:

$$
w(z) = \frac{F}{EI}\left(\frac{L z^2}{2} - \frac{z^3}{6}\right) \implies x = w(L) = \frac{F L^3}{3 E I}.
$$

For a solid circular cross-section, the second moment of area is $I = \pi d^4 / 64$. Inverting $F = k x$ yields the lateral bending stiffness $k$ and stored elastic bending energy $U_i$ of pillar $i$:

$$
k = \frac{3 E I}{L^3} = \frac{3\pi E d^4}{64 L^3}, \qquad F = k x, \qquad U_i = \frac{1}{2}k x_i^2 = \frac{F_i^2}{2k}.
$$

**Synthetic values:** a PDMS-like pillar with $E = 2.0\;\mathrm{MPa} = 2.0 \times 10^6\;\mathrm{Pa}$, $d = 2\;\mu\mathrm{m} = 2 \times 10^{-6}\;\mathrm{m}$, and $L = 6\;\mu\mathrm{m} = 6 \times 10^{-6}\;\mathrm{m}$ has stiffness

$$
k = \frac{3\pi (2.0 \times 10^6\;\mathrm{Pa})(2 \times 10^{-6}\;\mathrm{m})^4}{64\,(6 \times 10^{-6}\;\mathrm{m})^3} = 0.0218\;\mathrm{N/m} = 21.8\;\mathrm{nN}/\mu\mathrm{m}.
$$

A tip deflection of $x = 0.2\;\mu\mathrm{m}$ therefore corresponds to a force of $F = 21.8 \times 0.2 = \mathbf{4.36\;\mathrm{nN}}$. Spread over the pillar's top area $A_{\mathrm{top}} = \pi d^2 / 4 = 3.14\;\mu\mathrm{m}^2$, this gives an average traction stress of

$$
\bar{T} = \frac{F}{A_{\mathrm{top}}} = \frac{4.36\;\mathrm{nN}}{3.14\;\mu\mathrm{m}^2} = 1.389\;\mathrm{nN}/\mu\mathrm{m}^2 = 1389\;\mathrm{Pa}
$$

(using $1\;\mathrm{nN}/\mu\mathrm{m}^2 = 1\;\mathrm{kPa}$; the local stress is higher if the focal adhesion covers only a fraction of the pillar top). A cell that deflects $40$ pillars by $0.1\;\mu\mathrm{m}$ on average applies a summed traction magnitude of $F_{\mathrm{tot}} = 40 \times 21.8 \times 0.1 = \mathbf{87\;\mathrm{nN}}$.

## Designing an array: the powers of $d$ and $L$

Because $k \propto d^4 / L^3$, the stiffness ratio between two pillars made of the same elastomer depends steeply on diameter and height:

$$
\frac{k_2}{k_1} = \left(\frac{d_2}{d_1}\right)^4 \left(\frac{L_1}{L_2}\right)^3.
$$

Doubling the diameter makes the pillar $2^4 = \mathbf{16\text{ times}}$ stiffer, and halving the height makes it $2^3 = \mathbf{8\text{ times}}$ stiffer. A thinner, taller pillar with $d = 1.5\;\mu\mathrm{m}$ and $L = 8\;\mu\mathrm{m}$ has $k = 21.8 \times (1.5/2)^4 \times (6/8)^3 = 2.91\;\mathrm{nN}/\mu\mathrm{m}$, about $7$ times softer than the pillar above. Microfabrication thus tunes substrate stiffness over orders of magnitude using geometry alone, keeping surface chemistry and polymer modulus $E$ fixed.

The slender-beam formula assumes small deflections ($x / L \lesssim 0.10$, here $0.6\;\mu\mathrm{m}$), uniform modulus, rigid base clamping, and non-interacting pillars. For stubby pillars ($L/d \lesssim 3$), shear deformation and elastic base warping soften the response; a Timoshenko shear correction modifies the compliance additively ($k_{\mathrm{eff}}^{-1} = k_{\mathrm{bend}}^{-1} + k_{\mathrm{shear}}^{-1}$):

$$
k_{\mathrm{eff}} = \frac{3\pi E d^4}{64 L^3}\left[1 + \frac{7 + 6\nu}{6(1 + \nu)}\left(\frac{d}{L}\right)^2\right]^{-1}.
$$

At larger deflections, geometric nonlinearity also breaks proportionality between $F$ and $x$, requiring a calibrated nonlinear beam or finite-element correction.

## Pillars are not a continuous substrate

An array of pillars assigns each focal adhesion an independent spring of known stiffness $k$, avoiding the ill-posed inverse convolution of continuous-gel TFM. Yet the cell meets a mechanically distinct geometry: forces can act only at discrete pillar tops, the cell bridges and sags between pillars, and the apparent rigidity felt by the cell depends on both pillar spacing and the fraction of adhesive area on pillar tops. Mapping a discrete pillar stiffness $k$ to an effective continuum modulus $E_{\mathrm{eff}} \sim k / d$ is therefore model-dependent, so comparisons against hydrogels must specify the mapping. Finally, deflection is measured relative to an unloaded lattice reference position; a tip localization uncertainty $\delta x_{\mathrm{loc}}$ directly sets the force noise floor:

$$
\delta F_{\min} = k\,\delta x_{\mathrm{loc}} = (21.8\;\mathrm{nN}/\mu\mathrm{m})(0.020\;\mu\mathrm{m}) \approx 0.44\;\mathrm{nN}
$$

for a localization error of $20\;\mathrm{nm}$.

## Common mistakes

- Using diameter $d$ or height $L$ to the first power instead of $d^4 / L^3$.
- Mixing nanometers, micrometers, and meters in the stiffness formula.
- Dividing force by the whole cell area rather than the pillar contact or adhesion area when computing stress.
- Using the linear Euler–Bernoulli formula for large deflections ($x \gtrsim 0.1 L$) or very stubby pillars.
- Treating a discrete pillar stiffness $k$ (in $\mathrm{nN}/\mu\mathrm{m}$) as interchangeable with a continuous gel modulus $E$ (in $\mathrm{Pa}$).
- Forgetting that uncertainty in the unloaded reference lattice propagates directly into $\delta F_{\min} = k\,\delta x_{\mathrm{loc}}$.

## Worked example

**Problem.** A synthetic pillar has $E = 1.5\;\mathrm{MPa}$, $d = 1\;\mu\mathrm{m}$, and $L = 4\;\mu\mathrm{m}$. Find $k$, the force at a deflection of $x = 0.05\;\mu\mathrm{m}$, the stress over the top area, and the total force across $25$ such pillars.

**Step 1: stiffness.**

$$
k = \frac{3\pi (1.5 \times 10^6\;\mathrm{Pa})(1 \times 10^{-6}\;\mathrm{m})^4}{64\,(4 \times 10^{-6}\;\mathrm{m})^3} = 0.00345\;\mathrm{N/m} \approx 0.0035\;\mathrm{N/m} = 3.45\;\mathrm{nN}/\mu\mathrm{m}.
$$

**Step 2: force.**

$$
F = k x = (3.45\;\mathrm{nN}/\mu\mathrm{m})(0.05\;\mu\mathrm{m}) \approx 0.17\;\mathrm{nN}.
$$

**Step 3: stress.** The top area is $A_{\mathrm{top}} = \pi (1\;\mu\mathrm{m})^2 / 4 = 0.785\;\mu\mathrm{m}^2$, so

$$
\bar{T} = \frac{0.1725\;\mathrm{nN}}{0.785\;\mu\mathrm{m}^2} \approx 0.220\;\mathrm{kPa} = 220\;\mathrm{Pa}.
$$

**Step 4: total force.** Across $25$ pillars, $F_{\mathrm{tot}} = 25 \times 0.17\;\mathrm{nN} \approx 4\;\mathrm{nN}$ ($4.3\;\mathrm{nN}$ before intermediate rounding).

## Limits of this lesson

All numbers are synthetic. The cantilever formula assumes a uniform pillar of circular section and small deflections; real pillars taper, their modulus varies with processing, and the force of a cell is not applied at the tip. Nothing here is a measurement of any real cell or array.
