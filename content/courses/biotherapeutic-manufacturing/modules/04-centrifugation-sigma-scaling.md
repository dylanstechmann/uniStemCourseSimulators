# Primary Harvest I: Disc-Stack Centrifugation and Sigma-Factor ($\Sigma$) Clarification Scaling

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or mechanical pressure-vessel design claims.

## 1. Stokes Settling and Centrifugal Acceleration

Primary harvest separates suspended whole cells and sub-micron debris from extracellular product broth. Under gravitational acceleration $g$, a rigid sphere of diameter $d_p$ and density difference $\Delta\rho = \rho_p - \rho_f$ in a Newtonian fluid of viscosity $\mu$ reaches terminal Stokes settling velocity:

$$v_g = \frac{\Delta\rho\,d_p^2\,g}{18\,\mu}.$$

Because mammalian cells ($d_p \approx 12\text{–}18\,\mu\text{m}$, $\Delta\rho \approx 40\text{–}70\text{ kg/m}^3$) settle slowly under $1g$, industrial continuous disc-stack centrifuges amplify acceleration by $\omega^2 r / g$ (thousands of $g$) while reducing settling distance to the narrow spacing between stacked conical discs.

## 2. Ambler Sigma Factor ($\Sigma$) and Grade-Efficiency Cutoff

In Ambler's equivalent-settling-area theory, a centrifuge operating at angular speed $\omega = 2\pi N_{\text{rpm}}/60$ with $N_{\text{disc}}$ conical discs of cone half-angle $\theta$ (measured from the rotation axis), inner radius $r_1$, and outer radius $r_2$ achieves the same clarification performance as a gravity settling tank of horizontal area $\Sigma$:

$$\Sigma = \frac{2\pi\,N_{\text{disc}}\,\omega^2\,(r_2^3 - r_1^3)}{3\,g\,\tan\theta} \quad [\text{m}^2].$$

Assuming uniform laminar plug flow between discs, a particle that enters at the midpoint of the channel reaches the upper disc wall and is captured with $50\%$ probability when its gravitational Stokes velocity satisfies the Ambler $50\%$-cut condition:

$$v_{g,50} = \frac{Q}{2\,\Sigma} \implies d_{50} = \sqrt{\frac{18\,\mu\,(Q / 2\Sigma)}{\Delta\rho\,g}},$$

where $Q$ is volumetric feed flow rate [$\text{m}^3/\text{s}$]. Notice that $Q / \Sigma$ carries dimensions of velocity [$\text{m/s}$, often reported in $\text{L}/(\text{m}^2\cdot\text{h})$] and acts as the fundamental dimensionless-equivalent clarification load parameter.

## 3. Scale-Up Similarity and Shear-Induced Lysis Trade-Offs

To preserve identical particle cutoff $d_{50}$ when transferring from a pilot centrifuge $(\Sigma_1, Q_1)$ to a production centrifuge $\Sigma_2$ operating on the same harvest fluid, flow rate scales proportionally to $\Sigma$:

$$\frac{Q_2}{\Sigma_2} = \frac{Q_1}{\Sigma_1} \implies Q_2 = Q_1\,\frac{\Sigma_2}{\Sigma_1}.$$

However, practical clarification faces an upper speed and shear constraint. Increasing $\omega$ raises $\Sigma \propto \omega^2$ and shrinks $d_{50}$, yet high rotational tip speeds in unhermetic feed zones generate intense hydrodynamic shear that ruptures fragile cells, releasing intracellular host cell proteins (HCP), genomic DNA, and sub-micron debris ($< 1\,\mu\text{m}$) that overwhelm downstream depth filters.

## 4. Worked Example: Synthetic Disc-Stack $\Sigma$ and Cutoff Diameter

Consider a synthetic disc-stack bowl with $N_{\text{disc}} = 60$ discs, bowl speed $5000\text{ rpm}$ ($\omega = 523.60\text{ rad/s}$), $r_1 = 0.070\text{ m}$, $r_2 = 0.180\text{ m}$, and cone half-angle $\theta = 38^\circ$ ($g = 9.80665\text{ m/s}^2$):

1. **Sigma factor:**
   $$\Sigma = \frac{2\pi (60) (523.60)^2 (0.180^3 - 0.070^3)}{3 (9.80665) \tan(38^\circ)} = \frac{1.0335 \times 10^8 \times 5.489 \times 10^{-3}}{22.986} = 24{,}680\text{ m}^2.$$
2. **Scaled feed rate:** If pilot clarification ($\Sigma_1 = 1500\text{ m}^2$) runs at $Q_1 = 150\text{ L/h}$ ($Q_1/\Sigma_1 = 0.100\text{ L}/(\text{m}^2\cdot\text{h})$), this bowl scales to $Q_2 = 150 \times (24{,}680 / 1500) = 2468\text{ L/h}$.
3. **50% cutoff diameter:** At $Q = 1200\text{ L/h} = 3.333 \times 10^{-4}\text{ m}^3/\text{s}$ with $\Delta\rho = 55\text{ kg/m}^3$ and $\mu = 1.20 \times 10^{-3}\text{ Pa}\cdot\text{s}$, $v_{g,50} = 6.753 \times 10^{-9}\text{ m/s}$ and $d_{50} = 0.520\,\mu\text{m}$.

## 5. Model Assumptions and Scope Boundaries

Ambler's formula assumes dilute unhindered Stokes settling ($\text{Re}_p \ll 1$), zero inter-disc flow maldistribution, and non-flocculating rigid spheres; concentrated high-solid broths require hindered-settling corrections and empirical efficiency factors. All values above are synthetic calculations.
