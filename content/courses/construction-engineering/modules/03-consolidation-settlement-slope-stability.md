# Geotechnical Foundations II: 1D Primary Consolidation Settlement and Infinite-Slope Stability

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, geotechnical site design, or excavation safety authority.

## 1. 1D Primary Consolidation Settlement Magnitude and Drainage Time

Satisfying ultimate bearing capacity does not guarantee serviceability: saturated compressible clays undergo time-dependent compression as excess pore water drains under sustained load. In Terzaghi's 1D model (zero lateral strain), void ratio $e$ varies linearly with $\log_{10}\sigma'_v$. For a clay layer of thickness $H_0$, initial void ratio $e_0$, initial effective stress $\sigma'_{v0}$, preconsolidation pressure $\sigma'_p$ ($\text{OCR} = \sigma'_p / \sigma'_{v0}$), and applied increment $\Delta\sigma'_v$, three stress-path cases arise:
1. **Normally consolidated ($\text{OCR} = 1$):** $S_c = \frac{C_c H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_{v0}}\right)$.
2. **Overconsolidated staying below $\sigma'_p$:** replace $C_c$ with the stiffer recompression index $C_r \ll C_c$.
3. **Overconsolidated crossing $\sigma'_p$ ($\sigma'_{v0} + \Delta\sigma'_v > \sigma'_p$):**
   $$S_c = \frac{C_r H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_p}{\sigma'_{v0}}\right) + \frac{C_c H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_p}\right).$$

Confusing $C_c$ with $C_r$ in lightly loaded overconsolidated clays overpredicts settlement $5\text{–}10\times$, whereas missing virgin breakthrough above $\sigma'_p$ severely underpredicts it. Consolidation speed scales via the dimensionless **time factor**:

$$T_v = \frac{c_v t}{H_{\text{dr}}^2},$$

where $c_v$ is the coefficient of consolidation and $H_{\text{dr}}$ is the longest drainage path ($H_0 / 2$ doubly drained vs. $H_0$ singly drained). Standard benchmarks are $T_v = 0.197$ ($U = 50\%$) and $T_v = 0.848$ ($U = 90\%$); blocking one drainage face doubles $H_{\text{dr}}$ and quadruples drainage time.

## 2. Infinite-Slope Mohr–Coulomb Stability and Seepage

Translational stability of a shallow planar cut or fill slope at angle $\beta$ and failure depth $z$ obeys Mohr–Coulomb strength $\tau_f = c' + (\sigma_n - u)\tan\phi'$:

$$\text{FS}_{\text{slope}} = \frac{c' + (\gamma z \cos^2\beta - u)\tan\phi'}{\gamma z \sin\beta \cos\beta}.$$

In dry cohesionless soil ($c' = 0, u = 0$), $\text{FS}_{\text{dry}} = \tan\phi' / \tan\beta$ is independent of $z$. Under steady parallel seepage at the ground surface ($u = \gamma_w z \cos^2\beta$), buoyancy cuts effective normal stress by $\gamma' / \gamma_{\text{sat}} \approx 0.5$, roughly halving stability to $\text{FS}_{\text{seep}} = (\gamma'/\gamma_{\text{sat}})(\tan\phi'/\tan\beta)$.

## 3. First-Principles Derivation: Terzaghi 1D Consolidation PDE, Fourier Solution, Logarithmic Settlement, and Infinite-Slope $r_u$ Equilibrium

### 3.1 Derivation of the Terzaghi 1D Consolidation PDE and $c_v$

Consider a saturated 1D soil slice of unit plan area and thickness $dz$ with incompressible grains and incompressible pore water:
1. **Darcy's law for excess head $h_e = u_e / \gamma_w$:** $q_z = -k \frac{\partial h_e}{\partial z} = -\frac{k}{\gamma_w}\frac{\partial u_e}{\partial z}$.
2. **Fluid continuity:** net outflow divergence equals skeleton volumetric compression rate:
   $$\frac{\partial \varepsilon_v}{\partial t} = -\frac{\partial q_z}{\partial z} = \frac{k}{\gamma_w}\frac{\partial^2 u_e}{\partial z^2}.$$
3. **Skeleton compressibility at constant total load ($\partial \sigma'_v / \partial t = -\partial u_e / \partial t$):** using coefficient of volume compressibility $m_v = -\frac{1}{1+e_0}\frac{de}{d\sigma'_v} = \frac{a_v}{1+e_0}$, $\frac{\partial \varepsilon_v}{\partial t} = m_v \frac{\partial \sigma'_v}{\partial t} = -m_v \frac{\partial u_e}{\partial t}$.

Equating both rates gives Terzaghi's diffusion PDE and consolidation diffusivity:

$$\frac{\partial u_e}{\partial t} = c_v \frac{\partial^2 u_e}{\partial z^2}, \qquad c_v = \frac{k}{m_v \gamma_w} = \frac{k(1 + e_0)}{a_v \gamma_w}.$$

### 3.2 Fourier Separation of Variables and Time-Factor Asymptotics

On doubly drained depth $0 \le z \le 2 H_{\text{dr}}$ with uniform initial pore pressure $u_e(z, 0) = u_0$ and free-draining faces $u_e(0, t) = u_e(2 H_{\text{dr}}, t) = 0$, introducing $Z = z / H_{\text{dr}}$ and $T_v = c_v t / H_{\text{dr}}^2$ yields separable modes $\sin(M_m Z) e^{-M_m^2 T_v}$ with odd eigenvalues $M_m = \frac{\pi}{2}(2m + 1)$ ($m = 0, 1, 2, \dots$). Projecting $u_0$ onto this orthogonal sine basis gives:

$$u_e(z, t) = \sum_{m=0}^{\infty} \frac{2 u_0}{M_m} \sin\!\left(\frac{M_m z}{H_{\text{dr}}}\right) e^{-M_m^2 T_v}, \qquad U(T_v) = 1 - \sum_{m=0}^{\infty} \frac{2}{M_m^2} e^{-M_m^2 T_v}.$$

Two clean asymptotic regimes follow:
- **Early drainage ($U < 0.60$):** half-space error-function diffusion yields $T_v \approx \frac{\pi}{4} U^2 \implies U \approx \sqrt{4 T_v / \pi}$ (giving $T_v \approx 0.1963 \approx 0.197$ at $U = 0.50$).
- **Late drainage ($U > 0.60$):** higher modes ($m \ge 1$) decay rapidly, leaving the fundamental mode $U(T_v) \approx 1 - \frac{8}{\pi^2} e^{-\pi^2 T_v / 4}$, which inverts to $T_v \approx -0.9332 \log_{10}(1 - U) - 0.0851$ (giving $T_v = 0.848$ at $U = 0.90$).

### 3.3 Solid-Volume Conservation and Logarithmic Settlement Proof

Mineral solid height $H_s = H_0 / (1 + e_0)$ stays constant during 1D compression, so void-ratio contraction $\Delta e < 0$ yields $S_c = -\Delta H = \frac{-\Delta e}{1 + e_0} H_0$. Integrating $de = -C_r\,d\log_{10}\sigma'_v$ below $\sigma'_p$ and $de = -C_c\,d\log_{10}\sigma'_v$ above $\sigma'_p$ proves the single- and two-branch settlement laws.

### 3.4 Infinite-Slope Slice Balance with Pore-Pressure Ratio $r_u$

For a vertical slice of width $b$ and depth $z$ above a slip plane inclined at $\beta$ (base length $\ell = b / \cos\beta$), symmetry cancels interslice forces identically. Projecting weight $W = \gamma b z$ onto the base area $\ell \cdot 1$ gives $\sigma_n = \gamma z \cos^2\beta$ and driving shear $\tau_d = \gamma z \sin\beta \cos\beta$. Defining the **Bishop–Morgenstern pore-pressure ratio** $r_u = u / (\gamma z)$ and substituting $u = r_u \gamma z$ into $\text{FS} = [c' + (\sigma_n - u)\tan\phi']/\tau_d$ proves:

$$\text{FS} = \frac{c'}{\gamma z \sin\beta \cos\beta} + \left(1 - \frac{r_u}{\cos^2\beta}\right)\frac{\tan\phi'}{\tan\beta}.$$

Because pore pressure acts isotropically while normal gravity stress shrinks by $\cos^2\beta$, $r_u$ is amplified by $1/\cos^2\beta$. For steady parallel surface seepage, $u = \gamma_w z \cos^2\beta \implies r_u = (\gamma_w / \gamma_{\text{sat}})\cos^2\beta$, so $1 - r_u/\cos^2\beta = \gamma'/\gamma_{\text{sat}}$, recovering the buoyant seepage limit exactly.

## 4. Worked Example: Overconsolidated Clay and Saturated Cut Slope

Evaluate a synthetic $H_0 = 4.00\text{ m}$ ($4000\text{ mm}$) doubly drained clay stratum ($H_{\text{dr}} = 2.00\text{ m}$, $e_0 = 0.90$, $C_r = 0.045$, $C_c = 0.36$, $\sigma'_{v0} = 90.0\text{ kPa}$, $\sigma'_p = 135.0\text{ kPa}$, $c_v = 2.40\text{ m}^2/\text{yr}$) under $\Delta\sigma'_v = 90.0\text{ kPa}$ (final stress $180.0\text{ kPa} > \sigma'_p$).

1. **Two-branch settlement:** Recompression ($90 \to 135\text{ kPa}$) gives $S_1 = \frac{0.045(4000)}{1.90}\log_{10}(1.50) = 16.68\text{ mm}$; virgin compression ($135 \to 180\text{ kPa}$) gives $S_2 = \frac{0.36(4000)}{1.90}\log_{10}(180/135) = 94.69\text{ mm}$; total $S_c = 111.4\text{ mm}$.
2. **Drainage time ($T_v = 0.848$):** $t_{90} = \frac{0.848(2.00^2)}{2.40} = 1.413\text{ yr}$ (jumping fourfold to $5.653\text{ yr}$ if bottom drainage is blocked, $H_{\text{dr}} = 4.00\text{ m}$).
3. **Cut-slope check:** A $22.0^\circ$ cohesionless slope ($\phi' = 32.0^\circ$, $\gamma_{\text{sat}} = 19.62\text{ kN/m}^3$, $\gamma' = 9.81\text{ kN/m}^3$) drops from $\text{FS}_{\text{dry}} = \tan 32^\circ / \tan 22^\circ = 1.547$ to $\text{FS}_{\text{seep}} = 0.500(1.547) = 0.7734 < 1.0$ under parallel seepage.

## 5. Quantitative Scaling & Regime Comparison Table

| Consolidation / Slope Regime | Governing Criterion | Scaling Relationship | Engineering Consequence |
| --- | --- | --- | --- |
| Recompression clay | $\sigma'_{v0} + \Delta\sigma'_v \le \sigma'_p$ | $S_c \propto C_r \log_{10}(1 + \Delta\sigma'_v/\sigma'_{v0})$ | Small stiff settlements ($C_r \approx 0.1\text{–}0.2\,C_c$) |
| Virgin breakthrough | $\sigma'_{v0} + \Delta\sigma'_v > \sigma'_p$ | $S_c = S_{\text{recomp}} + S_{\text{virgin}}$ | Sharp compressibility knee at $\sigma'_p$; settlement jumps $5\text{–}10\times$ |
| Early vs. late consolidation | $U < 0.60$ vs. $U > 0.60$ | $U \approx \sqrt{4 T_v/\pi}$ vs. $1 - \frac{8}{\pi^2}e^{-\pi^2 T_v/4}$ | Time scales as $H_{\text{dr}}^2$; double drainage cuts time $4\times$ |
| Cohesionless slope with $r_u$ | $c' = 0$, $r_u = u/(\gamma z)$ | $\text{FS} = (1 - r_u/\cos^2\beta)\tan\phi'/\tan\beta$ | Fails when $r_u \ge \cos^2\beta\,(1 - \tan\beta/\tan\phi')$ |
| Cohesive-frictional slope | $c' > 0$, finite depth $z$ | $\text{FS}_{\text{coh}} = c'/(\gamma z \sin\beta\cos\beta)$ | Cohesive reserve shrinks as $1/z$ in deeper cuts |

## 6. Model Breakdown & Field Confounders

1D Terzaghi consolidation and infinite-slope slices break down under four field confounders:
1. **3D radial drainage and silt lenses:** Finite footings dissipate pore water radially as well as vertically, while thin sand/silt seams shorten $H_{\text{dr}}$ sharply—causing lab oedometer $c_v$ to underpredict field drainage speed by $3\text{–}10\times$.
2. **Secondary creep and stress-dependent $c_v$:** Organic clays creep logarithmically via $C_\alpha$ after $u_e \to 0$, and both $k$ and $m_v$ decline with void ratio rather than staying constant.
3. **Rotational slip surfaces and transient wetting fronts:** Cohesive excavations fail along circular/non-circular arcs (requiring Bishop or Morgenstern–Price slice methods), while storm infiltration spikes $r_u$ locally before steady seepage forms.
4. **Non-operational boundaries:** All soil and slope parameters are synthetic teaching models; no geotechnical certification, shoring permit, or excavation safety plan is provided.
