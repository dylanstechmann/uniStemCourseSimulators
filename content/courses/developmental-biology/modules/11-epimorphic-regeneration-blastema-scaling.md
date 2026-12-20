# Epimorphic Regeneration, Blastema Proliferation Kinetics, and Positional Memory Scaling

**Course:** Developmental Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, therapeutic, dosing, or wet-lab claims.

## 1. Epimorphic Blastema Formation vs. Morphallaxis

Metazoan regeneration spans two foundational organizational strategies: **morphallaxis** (rescaling and repatterning pre-existing tissue without major net proliferation, classically exemplified by *Hydra* and early planarian fragments) and **epimorphic regeneration** (assembly of a proliferating mesenchymal **blastema** beneath a specialized **wound epidermis / apical epithelial cap (AEC)**, as in salamander limbs and zebrafish fins). Following amphibian limb amputation, epidermal cells migrate over the stump within hours without fibrotic scarring; nerve-derived and Schwann-cell-derived trophic signals (**nAG**, **FGF**, **BMP**) then trigger lineage-restricted dedifferentiation and progenitor expansion to rebuild **exclusively those structures distal to the amputation plane** (**rule of distal transformation**).

## 2. First-Principles Derivation: Proportional Gradient Rescaling, Intercalary Continuity, and Logistic Blastema Deceleration

### 2.1 Morphallactic vs. Epimorphic Proportional Gradient Rescaling ($\lambda \propto L$)

How does a $400\ \mu\text{m}$ excised planarian tissue slice regenerate a complete miniature worm with properly proportioned head, pharynx, and tail rather than a truncated tail? Consider a 1D tissue fragment of length $L$ patterned along its anteroposterior axis $x \in [0, L]$ by a posterior **Wnt / $\beta$-catenin** morphogen $W(x)$ governed by steady-state diffusion–clearance with zero-flux anterior boundary ($W(0) = W_0$ at posterior pole, $W'(L) = 0$):

$$D_W\,\frac{d^2 W}{dx^2} - k(E)\,W = 0 \implies W(x) = W_0\,\frac{\cosh\!\left(\frac{L - x}{\lambda}\right)}{\cosh(L/\lambda)}, \qquad \lambda = \sqrt{\frac{D_W}{k(E)}}.$$

Changing to fractional coordinate $\xi = x / L \in [0, 1]$ shows that $W(\xi) = W_0\,\frac{\cosh((1 - \xi) L/\lambda)}{\cosh(L/\lambda)}$ is **strictly scale-invariant** across arbitrary fragment lengths $L$ **if and only if** the ratio $\lambda / L = \alpha$ remains constant ($\lambda(L) = \alpha L$)!

To derive how a self-organizing **expander–repressor** network (such as anterior Notum / Wnt feedback, Werner et al., 2015) achieves $\lambda \propto L$ automatically, couple $W(x)$ to a fast-diffusing global expander $E$ ($D_E \gg D_W$, hence spatially uniform) that is produced at rate $\beta_E$ inside the anterior Wnt-repressed zone ($W < K_W$), degraded globally at rate $\gamma_E$, and inhibits Wnt clearance via $k(E) = k_0 / E^2$. Integrating $E$ conservation across $[0, L]$ at steady state yields:

$$\gamma_E\,E\,L = \beta_E\int_0^L \Theta\!\left(K_W - W(x)\right) dx = \beta_E\left(L - x_W\right) \implies E^* = \frac{\beta_E}{\gamma_E}\left(1 - \frac{x_W}{L}\right),$$

where $W(x_W) = K_W$. Because $\lambda(E^*) = \sqrt{D_W / k_0}\,E^*$, defining $x_W \approx \lambda(E^*)\ln(W_0/K_W)$ gives a self-consistent equation for $E^*$ whose solution scales linearly with $L$ whenever $L \gg \lambda_0$:

$$\lambda(L) = \alpha\,L \implies \frac{x_W}{L} = \alpha\,\ln\!\left(\frac{W_0}{K_W}\right) = \text{const}.$$

Contrast this **morphallactic rescaling** ($\lambda \propto L$, shrinking anatomical zones proportionally to fit current fragment length $L$) against **epimorphic salamander limb regeneration**, where proximal stump positional coordinates remain fixed ($\lambda_{\text{stump}}$ constant) and proliferative blastema outgrowth appends missing distal tissue until full original length $L_0$ is restored!

### 2.2 Intercalation Positional-Value Continuity Rule

When non-adjacent positional coordinates $u_A$ and $u_B$ are brought into contact—for example, by grafting a distal wrist blastema ($u_B$) directly onto a proximal upper-arm stump ($u_A$)—amphibian limbs undergo **intercalary regeneration**, proliferating intermediate forearm tissue until positional values vary smoothly from $u_A$ to $u_B$. Formalize positional memory (encoded by graded **Prod1 / Meis / HoxA** levels) as a continuous coordinate field $u(x, t)$ whose normal uninjured anatomical gradient has constant reference slope:

$$\gamma_{\text{norm}} = \left|\frac{\partial u}{\partial x}\right|_{\text{norm}} = \frac{|u_{\text{dist}} - u_{\text{prox}}|}{L_{\text{norm}}}.$$

In a 1D continuum intercalation model, local tissue strain rate (proliferation per unit length) activates whenever the local positional gradient exceeds the normal slope:

$$\frac{1}{\Delta x}\frac{d(\Delta x)}{dt} = \mu_p\,\max\!\left(0,\ \left|\frac{\partial u}{\partial x}\right| - \gamma_{\text{norm}}\right).$$

Integrating tissue expansion across the graft junction until discontinuity relaxes completely ($\left|\partial u / \partial x\right| \to \gamma_{\text{norm}}$ everywhere) preserves total coordinate span $\int |\partial_x u|\,dx = |u_B - u_A|$, predicting the exact length of newly intercalated intermediate tissue:

$$\Delta L_{\text{interc}} = \frac{|u_B - u_A|}{\gamma_{\text{norm}}},$$

while simultaneously enforcing **monotone coordinate interpolation**: grafting distal-onto-proximal inserts strictly intermediate coordinates $(u_A < u < u_B)$ without ever duplicating proximal structures beyond $u_A$.

### 2.3 Exact Integration and Inflection Kinetics of the Logistic Blastema ODE

During epimorphic outgrowth, blastema volume $V(t)$ starts from an initial dedifferentiated progenitor seed $V_0$ beneath the wound epidermis and expands toward the missing distal segment's target carrying capacity $K$, gated by nerve-derived trophic support $\eta \in [0, 1]$ above critical axonal threshold $\eta_c$:

$$\frac{dV}{dt} = r_{\text{eff}}\,V\left(1 - \frac{V}{K}\right), \qquad r_{\text{eff}} = r\,\frac{\max(0,\ \eta - \eta_c)}{1 - \eta_c}.$$

When $\eta \le \eta_c$ (complete denervation), $r_{\text{eff}} = 0$ and the system sits below a **transcritical trophic bifurcation**, arresting blastema growth entirely. For $\eta > \eta_c$ ($r_{\text{eff}} > 0$), separate variables and apply partial-fraction decomposition:

$$\frac{K}{V(K - V)}\,dV = \left(\frac{1}{V} + \frac{1}{K - V}\right) dV = r_{\text{eff}}\,dt.$$

Integrating from $(t = 0, V = V_0)$ to $(t, V(t))$ yields:

$$\ln\!\left(\frac{V(t)}{K - V(t)}\right) - \ln\!\left(\frac{V_0}{K - V_0}\right) = r_{\text{eff}}\,t \implies V(t) = \frac{K}{1 + \left(\frac{K - V_0}{V_0}\right) e^{-r_{\text{eff}} t}}.$$

Inverting for the time $t_f$ required to regenerate target volume fraction $f = V(t_f)/K \in (V_0/K, 1)$ gives:

$$t_f = \frac{1}{r_{\text{eff}}}\ln\!\left(\frac{f\,(K - V_0)}{(1 - f)\,V_0}\right).$$

Differentiating growth rate $\dot{V}(V) = r_{\text{eff}} V(1 - V/K)$ with respect to $V$ proves that volumetric proliferation peaks at the **half-volume inflection point** $V_{\text{inf}} = K / 2$, occurring at inflection time $t_{\text{inf}}$ with peak volumetric regrowth rate $\dot{V}_{\max}$:

$$t_{\text{inf}} = \frac{1}{r_{\text{eff}}}\ln\!\left(\frac{K - V_0}{V_0}\right), \qquad \left.\frac{dV}{dt}\right|_{\max} = \frac{r_{\text{eff}}\,K}{4}.$$

For $t > t_{\text{inf}}$, growth decelerates exponentially toward anatomical completion, with remaining volume deficit shrinking as $K - V(t) \sim K\left(\frac{K - V_0}{V_0}\right) e^{-r_{\text{eff}} t}$ as distal pattern boundaries close.

## 3. Quantitative Scaling & Regime Comparison Table

| Regeneration Mode / Phase | Control Parameter | Governing Analytical Law | Spatial / Temporal Signature | Perturbation Outcome |
| --- | --- | --- | --- | --- |
| Morphallactic rescaling (planarian) | Fragment length $L$, expander $E(L)$ | $\lambda(L) = \alpha L$, $W(x/L)$ invariant | Complete miniature proportions without large growth | Blocking Notum/expander yields two-tailed or headless worms |
| Epimorphic nerve-trophic threshold | Innervation index $\eta$ vs. $\eta_c$ | $r_{\text{eff}} = r\max(0, \eta - \eta_c)/(1 - \eta_c)$ | Linear rate drop above $\eta_c$; arrest for $\eta \le \eta_c$ | Partial denervation proportionally stretches $t_f$ |
| Logistic blastema deceleration | Seed ratio $K / V_0$, rate $r_{\text{eff}}$ | $t_{\text{inf}} = \frac{1}{r_{\text{eff}}}\ln\!\left(\frac{K - V_0}{V_0}\right)$, $\dot{V}_{\max} = \frac{r_{\text{eff}} K}{4}$ | Exponential early phase $\to$ peak at $K/2$ $\to$ saturation | Larger amputation ($K \uparrow$) raises $\dot{V}_{\max}$ and $t_{\text{inf}}$ |
| Intercalary coordinate restoration | Positional jump $|u_B - u_A|$, slope $\gamma_{\text{norm}}$ | $\Delta L_{\text{interc}} = |u_B - u_A| / \gamma_{\text{norm}}$ | Smooths discontinuous graft interfaces monotonically | Proximal-distal mismatch inserts missing zeugopod |

## 4. Worked Example: Synthetic Salamander Blastema Regrowth, Inflection Kinetics, and Rescaling

Consider synthetic epimorphic limb model `SynthRegen-11A` rebuilding a missing distal segment of carrying capacity $K = 40.0\text{ mm}^3$ from initial blastema seed $V_0 = 2.00\text{ mm}^3$, with maximal proliferation rate $r = 0.240\text{ d}^{-1}$, trophic threshold $\eta_c = 0.250$, and intact innervation $\eta = 1.00$:

1. **Effective rate under intact ($\eta = 1.00$) vs. partial ($\eta = 0.625$) innervation:**
   At $\eta = 1.00$, $r_{\text{eff}} = 0.240\text{ d}^{-1}$. Under partial denervation $\eta = 0.625$:
   $$r_{\text{eff}}' = 0.240 \times \frac{0.625 - 0.250}{1.000 - 0.250} = 0.240 \times 0.500 = 0.120\text{ d}^{-1}.$$
2. **Inflection time, peak volumetric regrowth rate, and $80\%$ milestone:**
   At full innervation ($r_{\text{eff}} = 0.240\text{ d}^{-1}$):
   $$t_{\text{inf}} = \frac{1}{0.240}\ln\!\left(\frac{40.0 - 2.00}{2.00}\right) = \frac{\ln(19.0)}{0.240} = 12.27\text{ d}, \qquad \left.\frac{dV}{dt}\right|_{\max} = \frac{0.240 \times 40.0}{4} = 2.40\text{ mm}^3/\text{d}.$$
   Reaching $f = 0.80$ ($V = 32.0\text{ mm}^3$) takes:
   $$t_{0.80} = \frac{1}{0.240}\ln\!\left(\frac{0.80 \times 38.0}{0.20 \times 2.00}\right) = \frac{\ln(76.0)}{0.240} = 18.04\text{ d},$$
   which doubles cleanly to $36.09\text{ d}$ under partial denervation ($r_{\text{eff}}' = 0.120\text{ d}^{-1}$).
3. **Planarian proportional rescaling vs. intercalation check:** If an intact $2000\ \mu\text{m}$ planarian has Wnt decay length $\lambda = 300.0\ \mu\text{m}$ ($\alpha = 0.150$), a $400.0\ \mu\text{m}$ excised fragment rescales its gradient proportionally to $\lambda' = 0.150 \times 400.0 = 60.0\ \mu\text{m}$. Conversely, juxtaposing limb coordinates $u_A = 20.0$ and $u_B = 80.0$ (normal anatomical slope $\gamma_{\text{norm}} = 5.00\text{ units/mm}$) triggers intercalation of $\Delta L_{\text{interc}} = (80.0 - 20.0)/5.00 = 12.0\text{ mm}$ of intermediate segment.

## 5. Model Breakdown & Experimental Confounders

1. **Lineage restriction and multicellular blastema heterogeneity:** Scalar volume ODEs treat the blastema as one homogeneous dividing pool, ignoring that salamander limb blastemas comprise distinct lineage-restricted compartments (connective tissue fibroblasts carrying positional memory vs. muscle/Schwann progenitors lacking positional identity).
2. **Macrophage-mediated immune clearance and fibrotic scarring:** Early macrophage recruitment is strictly required to clear debris and prevent fibrotic scar formation; depleting macrophages stalls regeneration even when axonal density $\eta > \eta_c$ remains intact, confounding purely nerve-trophic kinetic models.
3. **Discrete cellular minimum size in morphallaxis:** Expander–repressor $\lambda \propto L$ scaling breaks down in ultra-small tissue fragments below a few dozen cells, where finite cell diameter and stochastic stem-cell (neoblast) sampling prevent head/tail symmetry breaking.
4. **Strict scope boundary:** All blastema volumes, trophic rates, positional coordinates, and fragment lengths above are original synthetic mathematical teaching values; clinical regenerative medicine, human cell-therapy dosing, and animal surgery procedures are strictly excluded.
