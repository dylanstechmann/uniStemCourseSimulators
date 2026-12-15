# Geotechnical Foundations II: 1D Primary Consolidation Settlement and Infinite-Slope Stability

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, geotechnical site design, or excavation safety authority.

## 1. 1D Primary Consolidation Settlement Magnitude

Satisfying ultimate bearing capacity does not guarantee serviceability: saturated compressible clays undergo time-dependent volumetric compression as excess pore water drains under sustained structural loading. In Terzaghi's one-dimensional consolidation model, lateral strain is zero and void ratio $e$ decreases linearly with the base-10 logarithm of vertical effective stress $\sigma'_v$.

Let a compressible clay stratum of thickness $H_0$ and initial void ratio $e_0$ sit at initial mid-layer effective overburden stress $\sigma'_{v0}$ and receive a structural vertical stress increment $\Delta\sigma'_v$. Two stress-history regimes arise relative to the preconsolidation pressure $\sigma'_p$ (overconsolidation ratio $\text{OCR} = \sigma'_p / \sigma'_{v0}$):

1. **Normally consolidated clay ($\sigma'_{v0} = \sigma'_p$, $\text{OCR} = 1$):** all stress increase follows the virgin compression index $C_c$:
   $$S_c = \frac{C_c H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_{v0}}\right).$$
2. **Overconsolidated clay ($\sigma'_{v0} < \sigma'_p$, $\text{OCR} > 1$):**
   - If $\sigma'_{v0} + \Delta\sigma'_v \le \sigma'_p$, compression remains entirely on the stiffer recompression slope $C_r$ ($C_r \ll C_c$):
     $$S_c = \frac{C_r H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_{v0}}\right).$$
   - If $\sigma'_{v0} + \Delta\sigma'_v > \sigma'_p$, settlement splits into recompression from $\sigma'_{v0}$ to $\sigma'_p$ plus virgin compression from $\sigma'_p$ to $\sigma'_{v0} + \Delta\sigma'_v$:
     $$S_c = \frac{C_r H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_p}{\sigma'_{v0}}\right) + \frac{C_c H_0}{1 + e_0} \log_{10}\!\left(\frac{\sigma'_{v0} + \Delta\sigma'_v}{\sigma'_p}\right).$$

Confusing $C_c$ with $C_r$ in lightly loaded overconsolidated clays can overpredict settlement by a factor of $5\text{–}10$, while overlooking virgin breakthrough above $\sigma'_p$ underpredicts settlement severely.

## 2. Rate of Consolidation and Drainage Path Length

Immediately upon loading, low-permeability clay transfers $\Delta\sigma$ into excess pore water pressure $u_e$. Dissipation is governed by the 1D diffusion PDE $\frac{\partial u_e}{\partial t} = c_v \frac{\partial^2 u_e}{\partial z^2}$, where $c_v$ is the coefficient of consolidation ($\text{m}^2/\text{yr}$ or $\text{m}^2/\text{s}$). Solutions depend on the dimensionless **time factor** $T_v$:

$$T_v = \frac{c_v t}{H_{\text{dr}}^2},$$

where $H_{\text{dr}}$ is the longest vertical drainage path: $H_{\text{dr}} = H_0 / 2$ for a doubly drained clay layer sandwiched between two sand strata, and $H_{\text{dr}} = H_0$ for a singly drained clay over impermeable bedrock. Standard average degree of consolidation benchmarks are $T_v = 0.197$ at $U = 50\%$ and $T_v = 0.848$ at $U = 90\%$. Because $t \propto H_{\text{dr}}^2$, doubling clay thickness or blocking one drainage boundary quadruples consolidation time.

## 3. Infinite-Slope Mohr–Coulomb Stability and Seepage Effects

Site grading cuts and fills create inclined soil slopes whose translational stability along a shallow failure plane at vertical depth $z$ and slope angle $\beta$ is modeled by an infinite-slope slice. Resolving gravity weight $W = \gamma b z \cos\beta$ into normal and downslope shear components per unit slope area yields normal total stress $\sigma_n = \gamma z \cos^2\beta$ and driving shear stress $\tau_d = \gamma z \sin\beta \cos\beta$.

Under Mohr–Coulomb shear strength $\tau_f = c' + (\sigma_n - u)\tan\phi'$, the slope factor of safety is:

$$\text{FS}_{\text{slope}} = \frac{c' + (\gamma z \cos^2\beta - u)\tan\phi'}{\gamma z \sin\beta \cos\beta}.$$

Two clean limiting cases highlight pore-pressure sensitivity in cohesionless slopes ($c' = 0$):
- **Dry slope ($u = 0$):** $\text{FS}_{\text{dry}} = \frac{\tan\phi'}{\tan\beta}$, independent of depth $z$.
- **Steady seepage parallel to slope at ground surface ($u = \gamma_w z \cos^2\beta$):** effective normal stress drops by $\gamma' / \gamma_{\text{sat}}$, yielding:

$$\text{FS}_{\text{seep}} = \frac{\gamma'}{\gamma_{\text{sat}}} \frac{\tan\phi'}{\tan\beta}.$$

Because $\gamma' / \gamma_{\text{sat}} \approx 0.5$, saturating a slope with parallel seepage roughly halves the safety factor of an uncohesive hillside.

## 4. Worked Example: Overconsolidated Clay Settlement and Saturated Slope Check

Consider a synthetic $H_0 = 4.00\text{ m}$ ($4000\text{ mm}$) doubly drained clay layer ($H_{\text{dr}} = 2.00\text{ m}$) with $e_0 = 0.90$, $C_r = 0.045$, $C_c = 0.36$, $\sigma'_{v0} = 90.0\text{ kPa}$, $\sigma'_p = 135.0\text{ kPa}$ ($\text{OCR} = 1.50$), and $c_v = 2.40\text{ m}^2/\text{yr}$. A modular slab applies $\Delta\sigma'_v = 90.0\text{ kPa}$, raising final effective stress to $180.0\text{ kPa} > \sigma'_p$.

1. **Two-branch settlement:**
   - Recompression branch ($90 \to 135\text{ kPa}$):
     $$S_1 = \frac{0.045 \times 4000}{1.90}\log_{10}\!\left(\frac{135.0}{90.0}\right) = 94.74 \times 0.17609 = 16.68\text{ mm}.$$
   - Virgin branch ($135 \to 180\text{ kPa}$):
     $$S_2 = \frac{0.36 \times 4000}{1.90}\log_{10}\!\left(\frac{180.0}{135.0}\right) = 757.89 \times 0.12494 = 94.69\text{ mm}.$$
   - Total primary consolidation settlement: $S_c = 16.68 + 94.69 = 111.4\text{ mm}$.
2. **Time to $90\%$ consolidation ($T_v = 0.848$):**
   $$t_{90} = \frac{0.848 H_{\text{dr}}^2}{c_v} = \frac{0.848 \times 2.00^2}{2.40} = 1.413\text{ yr}.$$
   If the bottom boundary were impermeable rock ($H_{\text{dr}} = 4.00\text{ m}$), $t_{90}$ would jump fourfold to $5.653\text{ yr}$.
3. **Adjacent cut-slope check:** A $22.0^\circ$ infinite slope in soil with $\phi' = 32.0^\circ$, $c' = 0$, $\gamma_{\text{sat}} = 19.62\text{ kN/m}^3$ ($\gamma' = 9.81\text{ kN/m}^3$) has dry stability $\text{FS}_{\text{dry}} = \tan 32^\circ / \tan 22^\circ = 0.6249 / 0.4040 = 1.547$, but drops under full parallel seepage to $\text{FS}_{\text{seep}} = (9.81 / 19.62) \times 1.547 = 0.7734 < 1.0$, indicating instability without subsurface drainage.

## 5. Model Assumptions and Non-Operational Boundaries

1D consolidation neglects lateral drainage, secondary creep compression, and spatial variation of $\Delta\sigma'_v$ with depth (Boussinesq stress attenuation). Infinite-slope equations ignore three-dimensional end effects and deep rotational slip circles in cohesive strata. All values are synthetic teaching models; no geotechnical certification, shoring permit, or excavation safety plan is provided.
