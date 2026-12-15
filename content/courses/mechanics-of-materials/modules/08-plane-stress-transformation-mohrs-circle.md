# Plane-Stress Transformation, Principal Stresses, Absolute Maximum Shear, and Mohr's Circle

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Plane-Stress Transformation Equations and Tensor Invariants

At a traction-free surface ($\sigma_z = \tau_{xz} = \tau_{yz} = 0$), the complete 2D stress state is described by $(\sigma_x, \sigma_y, \tau_{xy})$. Rotating the coordinate frame counterclockwise by angle $\theta$ and imposing wedge force equilibrium on an infinitesimal triangular element yields the plane-stress transformation equations:

$$\sigma_{x'} = \frac{\sigma_x + \sigma_y}{2} + \frac{\sigma_x - \sigma_y}{2}\cos 2\theta + \tau_{xy}\sin 2\theta,$$

$$\sigma_{y'} = \frac{\sigma_x + \sigma_y}{2} - \frac{\sigma_x - \sigma_y}{2}\cos 2\theta - \tau_{xy}\sin 2\theta,$$

$$\tau_{x'y'} = -\frac{\sigma_x - \sigma_y}{2}\sin 2\theta + \tau_{xy}\cos 2\theta.$$

Adding the first two equations confirms the first stress invariant: $\sigma_{x'} + \sigma_{y'} = \sigma_x + \sigma_y$ for every angle $\theta$. Similarly, the determinant $\sigma_{x'}\sigma_{y'} - \tau_{x'y'}^2 = \sigma_x\sigma_y - \tau_{xy}^2$ remains strictly invariant under axis rotation.

## 2. Principal Stresses, Principal Planes, and Mohr's Circle

Differentiating $\sigma_{x'}(\theta)$ with respect to $\theta$ identifies the **principal planes** where shear stress vanishes ($\tau_{x'y'} = 0$):

$$\tan 2\theta_p = \frac{2\tau_{xy}}{\sigma_x - \sigma_y}, \qquad \sigma_{1,2} = \frac{\sigma_x + \sigma_y}{2} \pm \sqrt{\left(\frac{\sigma_x - \sigma_y}{2}\right)^2 + \tau_{xy}^2} = \sigma_{\text{avg}} \pm R.$$

Eliminating $2\theta$ between $(\sigma_{x'} - \sigma_{\text{avg}})$ and $\tau_{x'y'}$ traces **Mohr's circle** of radius $R$ centered at $(\sigma_{\text{avg}}, 0)$: $(\sigma_{x'} - \sigma_{\text{avg}})^2 + \tau_{x'y'}^2 = R^2$. A physical counterclockwise rotation $\theta$ corresponds to a $2\theta$ angular sweep around Mohr's circle (with clockwise-shear-up convention plotting $X(\sigma_x, -\tau_{xy})$ and $Y(\sigma_y, +\tau_{xy})$ so physical rotation direction matches circle rotation direction, or downward positive $\tau$ matching counterclockwise rotation). On planes oriented at $\theta_s = \theta_p \pm 45^\circ$, normal stresses equalize at $\sigma_{\text{avg}}$ and in-plane shear stress peaks at $|\tau_{\max,\text{in-plane}}| = R = (\sigma_1 - \sigma_2)/2$.

## 3. Three-Dimensional Absolute Maximum Shear Stress

Although $\sigma_z = 0$ vanishes on a free surface, out-of-plane rotations into $(x', z)$ and $(y', z)$ planes generate two additional Mohr circles spanning $(\sigma_1, 0)$ and $(\sigma_2, 0)$. Ordering the three principal stresses $\sigma_{\max} \ge \sigma_{\text{int}} \ge \sigma_{\min}$ from $\{\sigma_1, \sigma_2, 0\}$ determines the true **absolute maximum shear stress** in 3D:

$$\tau_{\text{abs},\max} = \frac{\sigma_{\max} - \sigma_{\min}}{2} = \frac{1}{2}\max\left(|\sigma_1 - \sigma_2|,\;|\sigma_1|,\;|\sigma_2|\right).$$

Whenever $\sigma_1$ and $\sigma_2$ share the **same sign** (as in a pressurized cylinder where $\sigma_1 = pr/t > 0$ and $\sigma_2 = pr/(2t) > 0$), $\sigma_3 = 0$ is the minimum principal stress! Consequently, $\tau_{\text{abs},\max} = \sigma_1 / 2$ occurs on a $45^\circ$ out-of-plane bevel and strictly exceeds the in-plane maximum shear $(\sigma_1 - \sigma_2)/2 = \sigma_1 / 4$. Overlooking the third zero principal stress underestimates peak shear by a factor of two in biaxial tension or biaxial compression.

## 4. Worked Example: Same-Sign vs. Opposite-Sign Plane Stress

Consider a synthetic surface element with $\sigma_x = +110.0\text{ MPa}$, $\sigma_y = +50.0\text{ MPa}$, and $\tau_{xy} = +40.0\text{ MPa}$ ($\sigma_z = 0$):

1. **Circle center and radius:** $\sigma_{\text{avg}} = \frac{110 + 50}{2} = 80.0\text{ MPa}$, and $R = \sqrt{\left(\frac{110 - 50}{2}\right)^2 + 40.0^2} = \sqrt{30^2 + 40^2} = 50.0\text{ MPa}$.
2. **Principal stresses:** $\sigma_1 = 80.0 + 50.0 = +130.0\text{ MPa}$ and $\sigma_2 = 80.0 - 50.0 = +30.0\text{ MPa}$, with $2\theta_p = \arctan(80/60) = 53.13^\circ \implies \theta_{p1} = +26.57^\circ$.
3. **In-plane vs. 3D absolute maximum shear:** In-plane maximum shear is $R = 50.0\text{ MPa}$. However, because $\sigma_1 > \sigma_2 > \sigma_3 = 0$, the absolute maximum shear across all 3D planes is $\tau_{\text{abs},\max} = \frac{130.0 - 0}{2} = 65.0\text{ MPa}$, exceeding in-plane $R$ by $30\%$.

## 5. Model Boundaries

Stress transformation is an exact equilibrium consequence of Cauchy's tetrahedron theorem and requires no constitutive linearity; however, assuming $\sigma_z = 0$ breaks down near thick-plate constraint regions, bolted clamp zones, or inner pressurized bores where $\sigma_r = -p \neq 0$.
