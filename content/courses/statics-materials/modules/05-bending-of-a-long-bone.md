# Bending of a long bone: second moment of area, combined stresses and why bones are hollow

Long bones carry body weight and muscle forces, and much of that load is bending, not pure compression. The same beam theory used for building frames explains why limb bones are hollow tubes, how much stress a given moment produces, and why a stiff metal implant can leave the surrounding bone under-loaded. This lesson computes bending and axial stress in an idealized bone cross-section, combines them, compares a hollow tube with a solid rod of the same material, and states a safety factor with its failure criterion.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the second moment of area of a hollow circular section and the maximum bending stress from a moment.
2. Combine axial and bending stresses at a point and calculate a safety factor against a stated failure criterion.
3. Explain, using I and section area, why a hollow section is more efficient in bending than a solid one of equal area, and evaluate the limits of applying beam theory to bone and implants.

## Bending stress

For a straight beam with a symmetric section under bending moment $M$, the normal stress varies linearly with signed distance $y$ from the neutral axis:

$$\sigma_b(y) = \frac{M y}{I}, \qquad \sigma_{b,\max} = \frac{M r_o}{I}.$$

The largest magnitude occurs at the outer surface, $y = r_o$. For a hollow circular annulus with outer radius $r_o$ and inner radius $r_i$, integrating $y^2 = (r\sin\theta)^2$ over the annulus in polar coordinates gives the second moment of area $I$:

$$I = \int_{r_i}^{r_o}\int_0^{2\pi} (r\sin\theta)^2\,r\,d\theta\,dr = \pi \left[\frac{r^4}{4}\right]_{r_i}^{r_o} = \frac{\pi}{4}\left(r_o^4 - r_i^4\right).$$

**Synthetic cross-section:** $r_o = 13\text{ mm}$ and $r_i = 7\text{ mm}$, roughly the proportions of an adult long-bone shaft. Then $I = (\pi/4)(13^4 - 7^4) = 20{,}546\text{ mm}^4$. Under a bending moment of $100\;\mathrm{N\cdot m} = 10^5\;\mathrm{N\cdot mm}$, the peak bending stress is

$$\sigma_b = \frac{10^5\;\mathrm{N\cdot mm} \times 13\;\mathrm{mm}}{20{,}546\;\mathrm{mm}^4} = 63.3\;\mathrm{MPa},$$

tensile on one side and compressive on the other.

## Adding an axial load

The same bone also carries an axial compressive force $P$. By linear elastic superposition, the uniform axial stress $\sigma_a = P/A$ adds algebraically to the bending stress across the cross-section (with $A = \pi(r_o^2 - r_i^2)$):

$$\sigma_{\text{comp}} = \sigma_b + \sigma_a = \frac{M r_o}{I} + \frac{P}{A}, \qquad \sigma_{\text{tens}} = \sigma_b - \sigma_a = \frac{M r_o}{I} - \frac{P}{A}.$$

With $P = 2000\text{ N}$ on $A = \pi(13^2 - 7^2) = 377\text{ mm}^2$, the axial stress is $\sigma_a = P/A = 5.31\text{ MPa}$. On the compressive side of the bend, the total compressive stress is $63.3 + 5.31 = 68.6\text{ MPa}$; on the tensile side it is $63.3 - 5.31 = 58.0\text{ MPa}$ in tension. Bending dominates: the axial load contributes less than a tenth of the peak stress.

## Safety factor with a stated criterion

A safety factor compares a strength with a stress, and it means nothing without saying which strength and which stress. Using a synthetic compressive strength of $150\text{ MPa}$ and the maximum-normal-stress criterion, $\mathrm{SF} = 150 / 68.6 = 2.19$. Cortical bone is weaker in tension than in compression and weaker still under repeated loading, so the governing case may be the tensile side or a fatigue limit, not this static number.

## Why hollow?

Set the cross-sectional area of a solid circular rod equal to that of the hollow tube, $\pi r_s^2 = \pi(r_o^2 - r_i^2) = A$, so $r_s = \sqrt{r_o^2 - r_i^2}$. Comparing their second moments of area and peak bending stresses at equal mass per unit length yields the exact geometric efficiency ratios:

$$\frac{I_{\text{hollow}}}{I_{\text{solid}}} = \frac{r_o^4 - r_i^4}{\left(r_o^2 - r_i^2\right)^2} = \frac{r_o^2 + r_i^2}{r_o^2 - r_i^2} > 1, \qquad \frac{\sigma_{\text{solid}}}{\sigma_{\text{hollow}}} = \frac{r_o^2 + r_i^2}{r_o\sqrt{r_o^2 - r_i^2}}.$$

For $A = 377\text{ mm}^2$, the solid radius is $r_s = \sqrt{A/\pi} = 10.95\text{ mm}$ and $I_{\text{solid}} = (\pi/4)r_s^4 = 11{,}310\text{ mm}^4$. Under the same $100\;\mathrm{N\cdot m}$ moment its peak stress is $96.9\text{ MPa}$, which is $1.53$ times the hollow bone's stress. Material far from the neutral axis contributes to $I$ in proportion to the fourth power of radius, so moving it outward buys bending stiffness and strength without adding mass. The marrow cavity has its own functions; the mechanical point is that a tube is an efficient way to resist bending for a given weight.

## Implants and stress shielding

A metal plate or stem bonded in parallel with bone shares the same bending curvature $\kappa = M_{\text{bone}}/(EI)_{\text{bone}} = M_{\text{implant}}/(EI)_{\text{implant}}$, so the total bending moment $M_{\text{total}} = M_{\text{bone}} + M_{\text{implant}}$ splits in proportion to flexural rigidity $EI$:

$$\frac{M_{\text{bone}}}{M_{\text{total}}} = \frac{(EI)_{\text{bone}}}{(EI)_{\text{bone}} + (EI)_{\text{implant}}}.$$

A much stiffer implant carries a larger share of the load, leaving the surrounding bone under-loaded. Bone adapts to its mechanical environment, and under-loaded bone can lose mass. This "stress shielding" is a reason implant design pays attention to stiffness, not only to strength.

## Common mistakes

- Using diameters in place of radii in I = (π/4)r⁴, which inflates I sixteenfold.
- Mixing N·m and N·mm, giving stresses off by a factor of 1,000.
- Quoting a safety factor without naming the failure criterion or the load case.
- Treating bone as isotropic and homogeneous; it is neither.

## Worked example

**Problem.** Ageing-related bone loss in this synthetic model enlarges the inner radius from 7 to 9 mm while the outer radius stays 13 mm. What happens to the peak bending stress under the same moment?

**Step 1.** I = (π/4)(13⁴ − 9⁴) = 17279 mm⁴.

**Step 2.** σ_b = 10⁵ × 13 / 17279 = 75.2 MPa, a 19% rise.

**Step 3.** Endosteal loss removes material near the axis, which matters less for I than outer material would, so the stress rises moderately; if the material itself also weakens, the safety factor falls on both counts. This is a geometric argument with synthetic numbers, not an estimate of fracture risk for any person.

## Limits of this lesson

All dimensions, loads and strengths are synthetic. Real bones are curved, tapered, anisotropic and viscoelastic, and fracture depends on fatigue, rate and local defects that beam theory does not capture.
