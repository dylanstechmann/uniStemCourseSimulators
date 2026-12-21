# Plane-Stress Transformation, Principal Stresses, Absolute Maximum Shear, and Mohr's Circle

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Plane-Stress Transformation Equations and Tensor Invariants

At a traction-free exterior surface ($\sigma_z = \tau_{xz} = \tau_{yz} = 0$), the complete two-dimensional stress state is defined by the three components $(\sigma_x, \sigma_y, \tau_{xy})$. Rotating the coordinate frame counterclockwise by physical angle $\theta$ transforms the stress components onto the primed axes $(x', y')$ as:

$$\sigma_{x'} = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta,$$

$$\sigma_{y'} = \frac{\sigma_x + \sigma_y}{2} - \frac{\sigma_x - \sigma_y}{2}\cos 2\theta - \tau_{xy}\sin 2\theta,$$

$$\tau_{x'y'} = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta.$$

Summing the first two expressions demonstrates rotational invariance of the first stress invariant (trace), $I_1 = \sigma_{x'} + \sigma_{y'} = \sigma_x + \sigma_y$. Likewise, the 2D determinant $\sigma_{x'}\sigma_{y'} - \tau_{x'y'}^2 = \sigma_x\sigma_y - \tau_{xy}^2$ remains unchanged across all axis orientations.

## 2. Principal Stresses, Principal Planes, and Mohr's Circle

Orientations where normal stress reaches stationary extrema coincide strictly with zero-shear **principal planes** ($\tau_{x'y'} = 0$):

$$\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}, \qquad \sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sigma_{\text{avg}} \pm R.$$

Plotting $(\sigma_{x'}, \tau_{x'y'})$ traces **Mohr's circle**, centered on the normal-stress axis at $(\sigma_{\text{avg}}, 0)$ with radius $R$. A physical counterclockwise element rotation $\theta$ corresponds to a $2\theta$ angular sweep around the circle. Planes inclined at $\theta_s = \theta_p \pm 45^\circ$ experience equal normal stress $\sigma_{\text{avg}}$ on both faces and peak in-plane shear magnitude $|\tau_{\max,\text{in-plane}}| = R = (\sigma_1 - \sigma_2)/2$.

## 3. Three-Dimensional Absolute Maximum Shear Stress

Even though $\sigma_z = 0$ on a free surface, rotating out of the $(x, y)$ plane around the principal $1$- and $2$-axes generates two additional Mohr circles spanning $(\sigma_1, 0)$ and $(\sigma_2, 0)$. Ordering all three principal stresses $\sigma_{\max} \ge \sigma_{\text{int}} \ge \sigma_{\min}$ from $\{\sigma_1, \sigma_2, 0\}$ establishes the true **3D absolute maximum shear stress**:

$$\tau_{\text{abs},\max} = \frac{\sigma_{\max} - \sigma_{\min}}{2} = \frac{1}{2}\max\left(|\sigma_1 - \sigma_2|,\;|\sigma_1|,\;|\sigma_2|\right).$$

Whenever $\sigma_1$ and $\sigma_2$ share the **same sign** (for instance, biaxial tension in a pressurized vessel where $\sigma_1 = pr/t > 0$ and $\sigma_2 = pr/(2t) > 0$), $\sigma_3 = 0$ becomes the extreme minimum stress, so $\tau_{\text{abs},\max} = \sigma_1/2$ acts on a $45^\circ$ out-of-plane bevel and strictly exceeds in-plane $R = (\sigma_1 - \sigma_2)/2$.

## 4. First-Principles Derivation

### A. Cauchy Wedge Force Equilibrium and Transformation Proof

Consider a differential triangular prism of unit out-of-plane thickness ($dz = 1$) whose inclined hypotenuse face has outward unit normal $\mathbf{n} = (\cos\theta, \sin\theta)$ (pointing along $+x'$, rotated counterclockwise by $\theta$ from $+x$) and length $ds$ (area $dA = ds \cdot 1$). Geometry of the right triangle dictates that the vertical $-x$ cut face has area $dA_x = dA\cos\theta$ and the horizontal $-y$ cut face has area $dA_y = dA\sin\theta$.

On the $-x$ face, stress components exert forces $-\sigma_x dA\cos\theta$ along $x$ and $-\tau_{xy} dA\cos\theta$ along $y$. On the $-y$ face, stress components exert forces $-\tau_{yx} dA\sin\theta$ along $x$ and $-\sigma_y dA\sin\theta$ along $y$ (with $\tau_{yx} = \tau_{xy}$ by Cauchy symmetry). On the inclined $+x'$ face, transformed stresses exert forces $+\sigma_{x'} dA$ along $+x'$ and $+\tau_{x'y'} dA$ along $+y'$.

Projecting static force equilibrium onto the $x'$ unit vector $(\cos\theta, \sin\theta)$ gives:

$$\sum F_{x'} = \sigma_{x'} dA - (\sigma_x dA\cos\theta)\cos\theta - (\tau_{xy} dA\cos\theta)\sin\theta - (\tau_{xy} dA\sin\theta)\cos\theta - (\sigma_y dA\sin\theta)\sin\theta = 0.$$

Dividing by $dA$ yields:

$$\sigma_{x'} = \sigma_x\cos^2\theta + \sigma_y\sin^2\theta + 2\tau_{xy}\sin\theta\cos\theta.$$

Projecting force equilibrium onto the orthogonal $y'$ unit vector $(-\sin\theta, \cos\theta)$ gives:

$$\sum F_{y'} = \tau_{x'y'} dA + (\sigma_x dA\cos\theta)\sin\theta - (\tau_{xy} dA\cos\theta)\cos\theta + (\tau_{xy} dA\sin\theta)\sin\theta - (\sigma_y dA\sin\theta)\cos\theta = 0,$$

which rearranges cleanly to:

$$\tau_{x'y'} = -(\sigma_x - \sigma_y)\sin\theta\cos\theta + \tau_{xy}\left(\cos^2\theta - \sin^2\theta\right).$$

Substituting the exact double-angle identities $\cos^2\theta = \frac{1 + \cos 2\theta}{2}$, $\sin^2\theta = \frac{1 - \cos 2\theta}{2}$, $2\sin\theta\cos\theta = \sin 2\theta$, and $\cos^2\theta - \sin^2\theta = \cos 2\theta$ proves the canonical plane-stress transformation equations. Replacing $\theta \to \theta + \pi/2$ reverses $\cos 2\theta$ and $\sin 2\theta$, recovering $\sigma_{y'}$ immediately. Because this derivation invokes **only Newton's static equilibrium**, stress transformation holds universally for linear elastic, plastic, viscoelastic, and anisotropic materials alike!

### B. Mohr's Circle Invariance and Principal-Plane Extremality Proof

Isolate the trigonometric terms by shifting $\sigma_{x'}$ relative to $\sigma_{\text{avg}} = \frac{\sigma_x + \sigma_y}{2}$:

$$\sigma_{x'} - \sigma_{\text{avg}} = \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta, \qquad \tau_{x'y'} = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta.$$

Squaring both equations and adding them eliminates $2\theta$ identically via $\cos^2 2\theta + \sin^2 2\theta = 1$ while cross terms cancel:

$$\left(\sigma_{x'} - \sigma_{\text{avg}}\right)^2 + \tau_{x'y'}^2 = \left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2 \equiv R^2.$$

This proves that as $\theta$ sweeps $0 \to \pi$, every transformed plane stress state $(\sigma_{x'}, \tau_{x'y'})$ lies strictly on Mohr's circle of center $(\sigma_{\text{avg}}, 0)$ and radius $R$. Furthermore, both the center and radius are exact rotational invariants:

$$I_1 = 2\sigma_{\text{avg}} = \sigma_1 + \sigma_2, \qquad R^2 = \sigma_{\text{avg}}^2 - (\sigma_x\sigma_y - \tau_{xy}^2) = \left(\frac{\sigma_1 - \sigma_2}{2}\right)^2.$$

Differentiating $\sigma_{x'}(\theta)$ directly with respect to $\theta$ uncovers a striking identity:

$$\frac{d\sigma_{x'}}{d\theta} = -(\sigma_x - \sigma_y)\sin 2\theta + 2\tau_{xy}\cos 2\theta = 2\,\tau_{x'y'}(\theta).$$

Thus stationary normal stresses ($d\sigma_{x'}/d\theta = 0$) occur **if and only if** $\tau_{x'y'} = 0$, proving principal planes are strictly shear-free. Differentiating $\tau_{x'y'}(\theta)$ yields $\frac{d\tau_{x'y'}}{d\theta} = -(\sigma_x - \sigma_y)\cos 2\theta - 2\tau_{xy}\sin 2\theta = -2(\sigma_{x'} - \sigma_{\text{avg}})$, proving peak in-plane shear occurs precisely where $\sigma_{x'} = \sigma_{y'} = \sigma_{\text{avg}}$, rotated $90^\circ$ on Mohr's circle ($45^\circ$ physically) from the principal planes. Because $\tan 2\theta_p$ has two roots separated by $180^\circ$ in $2\theta$ ($90^\circ$ in $\theta$), always substitute one root $\theta_p$ back into $\sigma_{x'}(\theta_p)$ to confirm whether it yields $\sigma_1$ or $\sigma_2$.

### C. Three-Dimensional Mohr's Circle Bounds and Absolute Maximum Shear Proof

In the 3D principal coordinate frame $(1, 2, 3)$ ordered as $\sigma_{\max} \ge \sigma_{\text{int}} \ge \sigma_{\min}$ (for plane stress, ordering $\{\sigma_1, \sigma_2, 0\}$), consider an arbitrary oblique plane with unit normal $\mathbf{n} = (n_1, n_2, n_3)$. Cauchy's law gives traction vector $\mathbf{t} = (\sigma_{\max} n_1, \sigma_{\text{int}} n_2, \sigma_{\min} n_3)$, whose normal stress $\sigma_n = \mathbf{t}\cdot\mathbf{n}$ and resultant shear stress $\tau_n$ satisfy three linear equations in the nonnegative squared direction cosines $(n_1^2, n_2^2, n_3^2)$:

$$n_1^2 + n_2^2 + n_3^2 = 1, \qquad \sigma_{\max} n_1^2 + \sigma_{\text{int}} n_2^2 + \sigma_{\min} n_3^2 = \sigma_n, \qquad \sigma_{\max}^2 n_1^2 + \sigma_{\text{int}}^2 n_2^2 + \sigma_{\min}^2 n_3^2 = \sigma_n^2 + \tau_n^2.$$

Solving this $3 \times 3$ Vandermonde system for $n_2^2 \ge 0$ gives:

$$n_2^2 = \frac{(\sigma_n - \sigma_{\max})(\sigma_n - \sigma_{\min}) + \tau_n^2}{(\sigma_{\text{int}} - \sigma_{\max})(\sigma_{\text{int}} - \sigma_{\min})} \ge 0.$$

Because the denominator is strictly non-positive ($\sigma_{\text{int}} - \sigma_{\max} \le 0$ and $\sigma_{\text{int}} - \sigma_{\min} \ge 0$), the numerator must satisfy $(\sigma_n - \sigma_{\max})(\sigma_n - \sigma_{\min}) + \tau_n^2 \le 0$. Completing the square proves:

$$\left(\sigma_n - \frac{\sigma_{\max} + \sigma_{\min}}{2}\right)^2 + \tau_n^2 \le \left(\frac{\sigma_{\max} - \sigma_{\min}}{2}\right)^2.$$

Analogous conditions $n_1^2 \ge 0$ and $n_3^2 \ge 0$ place $(\sigma_n, \tau_n)$ outside the two smaller principal circles. Hence every 3D plane stress point lies strictly inside the outer circle of radius $\frac{\sigma_{\max} - \sigma_{\min}}{2}$, proving unconditionally that $\tau_{\text{abs},\max} = (\sigma_{\max} - \sigma_{\min})/2$ occurs at $n_1 = \pm 1/\sqrt{2}$, $n_2 = 0$, $n_3 = \pm 1/\sqrt{2}$.

## 5. Quantitative Scaling & Regime Comparison

| Plane-Stress State ($\sigma_z = 0$) | Principal Ordering | In-Plane $\tau_{\max} = R$ | True 3D $\tau_{\text{abs},\max}$ | Ratio $\tau_{\text{abs},\max} / R$ |
| --- | --- | --- | --- | --- |
| Uniaxial tension ($\sigma_x = \sigma_0$, $\sigma_y = \tau_{xy} = 0$) | $\sigma_0 > 0 = 0$ | $\sigma_0 / 2$ | $\sigma_0 / 2$ | $1.00$ |
| Pure shear ($\sigma_x = \sigma_y = 0$, $\tau_{xy} = \tau_0$) | $+\tau_0 > 0 > -\tau_0$ | $\tau_0$ | $\tau_0$ | $1.00$ |
| Opposite-sign biaxial ($\sigma_1 > 0 > \sigma_2$) | $\sigma_1 > 0 > \sigma_2$ | $(\sigma_1 - \sigma_2)/2$ | $(\sigma_1 - \sigma_2)/2$ | $1.00$ |
| Cylindrical pressure vessel ($\sigma_1 = 2\sigma_2 > 0$) | $\sigma_1 > \sigma_2 > 0$ | $\sigma_1 / 4$ | $\sigma_1 / 2$ | $2.00$ (2D check misses by $2\times$!) |
| Equal biaxial tension / sphere ($\sigma_1 = \sigma_2 = \sigma_0 > 0$) | $\sigma_0 = \sigma_0 > 0$ | $0$ (in-plane circle collapses to a point) | $\sigma_0 / 2$ | $\infty$ (purely out-of-plane shear!) |

## 6. Worked Example: Same-Sign Plane Stress and 3D Shear Check

Consider a synthetic free-surface element with $\sigma_x = +110.0\text{ MPa}$, $\sigma_y = +50.0\text{ MPa}$, and $\tau_{xy} = +40.0\text{ MPa}$ ($\sigma_z = 0$):

1. **Mohr's circle center and radius:**
   $$\sigma_{\text{avg}} = \frac{110.0 + 50.0}{2} = 80.0\text{ MPa}, \qquad R = \sqrt{\left(\frac{110.0 - 50.0}{2}\right)^2 + 40.0^2} = \sqrt{30^2 + 40^2} = 50.0\text{ MPa}.$$
2. **Principal stresses and orientation:** $\sigma_1 = 80.0 + 50.0 = +130.0\text{ MPa}$ and $\sigma_2 = 80.0 - 50.0 = +30.0\text{ MPa}$. From $\tan 2\theta_p = \frac{2(40.0)}{110.0 - 50.0} = \frac{4}{3}$, $2\theta_{p1} = 53.13^\circ \implies \theta_{p1} = +26.57^\circ$. Checking $\sigma_{x'}(26.57^\circ) = 80 + 30(0.6) + 40(0.8) = +130.0\text{ MPa}$ confirms $\theta_{p1}$ aligns with $\sigma_1$.
3. **In-plane vs. 3D absolute maximum shear:** In-plane peak shear is $R = 50.0\text{ MPa}$, yet because $\sigma_1 > \sigma_2 > \sigma_3 = 0$, the true 3D absolute maximum shear is $\tau_{\text{abs},\max} = \frac{130.0 - 0}{2} = 65.0\text{ MPa}$ ($30\%$ higher, occurring on $45^\circ$ planes bisecting the $1$- and $z$-axes).

## 7. Model Breakdown & Experimental Confounders

1. **Violation of plane stress ($\sigma_z \neq 0$) at interiors and pressurized bores:** Near thick-plate notch roots (plane-strain constraint), bolted clamp interfaces, Hertzian rolling contacts, or the inner wall of pressurized cylinders ($\sigma_r = -p$), the out-of-plane normal stress is non-zero and shifts the third Mohr circle away from the origin.
2. **Sign-convention errors in Mohr's circle rotation:** Plotting $+\tau_{xy}$ upward versus downward reverses whether counterclockwise physical rotation $\theta$ maps to clockwise or counterclockwise $2\theta$ rotation on the circle; verifying one transformed point algebraically eliminates $90^\circ$ principal-axis swaps.
3. **Shear-plane orientation vs. brittle/ductile fracture planes:** Ductile metals slip along maximum-shear planes ($45^\circ$ cup-cone necking or helical Lüders bands in tension, transverse flat shear in torsion), whereas brittle materials cleave normal to $\sigma_1$ ($45^\circ$ helical fracture in pure torsion)—misidentifying principal vs. max-shear planes reverses failure diagnosis.
4. **Principal stress vs. principal strain misalignment in anisotropic solids:** In fiber-reinforced composites or rolled anisotropic sheet, principal stress directions do **not** generally coincide with principal strain directions because elastic compliance couples normal stresses and shear strains.

All stress tensors and Mohr constructions here are synthetic instructional models and imply no ASME/AISC structural code certification or licensed design approval.
