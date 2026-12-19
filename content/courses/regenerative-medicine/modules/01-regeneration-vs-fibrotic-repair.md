# Regenerative Competence vs. Fibrotic Repair Dynamics

**Course:** Regenerative Medicine (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Two Divergent Responses to Tissue Loss

When multicellular tissues lose parenchyma, two competing trajectories restore structural continuity: **epimorphic or compensatory regeneration**, which restores specialized parenchyma ($P$), and **fibrotic repair**, which deposits dense collagenous scar ($S$) without specialized metabolic or contractile function. In regenerative medicine modeling, the central analytical question is how coupled feedback loops shift the steady-state partition between functional tissue fraction $f_P = P / (P + S)$ and scar fraction $f_S = 1 - f_P$.

Compensatory hyperplasia (exemplified by mammalian hepatocyte proliferation) restores organ mass through division of differentiated parenchymal cells without forming a blastema. Epimorphic regeneration forms a dedifferentiated mesenchymal blastema beneath a wound epidermis that patterns distal structures de novo. Fibrotic repair dominates when persistent inflammatory cytokines—notably transforming growth factor-beta 1 (TGF-$\beta_1$) via Smad2/3 phosphorylation—convert fibroblasts and pericytes into contractile, collagen-secreting myofibroblasts ($M$) faster than parenchymal progenitors repopulate the defect.

## 2. Minimal Coupled ODE Model of Parenchymal vs. Fibrotic Partitioning

Consider a normalized defect volume with dimensionless parenchyma $P(t)$, myofibroblast density $M(t)$, and collagenous scar matrix $S(t)$ (scaled to carrying capacity $K = 1$). Parenchyma grows logistically at rate $r_P$ under scar crowding weight $\alpha_{PS}$, while myofibroblasts expand under dimensionless TGF-$\beta$ signal $\phi_T \ge 0$ and clear at rate $\delta_M$:

$$\frac{dP}{dt} = r_P P \left(1 - P - \alpha_{PS} S\right), \qquad \frac{dM}{dt} = k_M \phi_T (1 - P - S) - \delta_M M, \qquad \frac{dS}{dt} = k_S M - \delta_S S,$$

where $k_M$ is myofibroblast recruitment rate, $k_S$ is matrix deposition rate per myofibroblast, and $\delta_S$ is MMP-mediated matrix turnover rate. Setting $dM/dt = 0$ and $dS/dt = 0$ defines the **dimensionless fibrotic gain** $\Lambda_F$:

$$M^* = \frac{k_M \phi_T}{\delta_M} (1 - P^* - S^*), \qquad S^* = \frac{k_S}{\delta_S} M^* = \Lambda_F (1 - P^* - S^*), \qquad \Lambda_F = \frac{k_M k_S \phi_T}{\delta_M \delta_S},$$

yielding $S^* = \frac{\Lambda_F}{1 + \Lambda_F} (1 - P^*)$. Low $\Lambda_F$ or elevated MMP turnover $\delta_S$ favors parenchymal recovery, whereas high $\phi_T$, sluggish $\delta_S$, and strong steric exclusion $\alpha_{PS} > 1$ lock in fibrotic encapsulation.

## First-Principles Derivation

### A. Single-Pool ECM Deposition vs. Enzymatic Turnover ODE

Consider fibrillar collagen mass density $M(t)$ ($\mu\text{g/mm}^3$) synthesized at zero-order rate $k_{\text{syn}}$ and cleared by matrix metalloproteinases (MMPs) at first-order rate $k_{\text{deg}}$ ($\text{d}^{-1}$):

$$\frac{dM}{dt} = k_{\text{syn}} - k_{\text{deg}} M, \qquad M(0) = M_0.$$

Multiplying $\frac{dM}{dt} + k_{\text{deg}} M = k_{\text{syn}}$ by the integrating factor $e^{k_{\text{deg}} t}$ yields $\frac{d}{dt}\!\left(M e^{k_{\text{deg}} t}\right) = k_{\text{syn}} e^{k_{\text{deg}} t}$. Integrating from $0$ to $t$ gives:

$$M(t) = M_{\text{ss}} + \left(M_0 - M_{\text{ss}}\right) e^{-k_{\text{deg}} t}, \qquad M_{\text{ss}} = \frac{k_{\text{syn}}}{k_{\text{deg}}}, \qquad \tau_{\text{ECM}} = \frac{1}{k_{\text{deg}}}.$$

Even if synthesis $k_{\text{syn}}$ drops to zero, established scar clears only on timescale $1/k_{\text{deg}}$; doubling enzymatic turnover $k_{\text{deg}}$ simultaneously halves steady-state matrix burden $M_{\text{ss}}$ and halves resolution time.

### B. Steady-State Scar vs. Regenerative Attractor Stability

In the coupled $(P, M, S)$ system, substituting $S^* = \frac{\Lambda_F}{1 + \Lambda_F}(1 - P^*)$ into $r_P P^*(1 - P^* - \alpha_{PS} S^*) = 0$ yields $P^*(1 - P^*)\left(1 - \frac{\alpha_{PS} \Lambda_F}{1 + \Lambda_F}\right) = 0$, giving two boundary attractors:
1. **Regenerative attractor:** $\mathbf{x}_{\text{reg}} = (1, 0, 0)$.
2. **Scar attractor:** $\mathbf{x}_{\text{scar}} = \left(0, \frac{k_M \phi_T}{\delta_M (1 + \Lambda_F)}, \frac{\Lambda_F}{1 + \Lambda_F}\right)$.

Linearizing about $\mathbf{x}_{\text{scar}}$ yields the $3 \times 3$ Jacobian:

$$\mathbf{J}(\mathbf{x}_{\text{scar}}) = \begin{pmatrix} r_P(1 - \alpha_{PS} S^*) & 0 & 0 \\ -k_M \phi_T & -\delta_M & -k_M \phi_T \\ 0 & k_S & -\delta_S \end{pmatrix}.$$

The lower-right $(M, S)$ block has negative trace $-(\delta_M + \delta_S) < 0$ and positive determinant $\delta_M \delta_S (1 + \Lambda_F) > 0$, so both matrix eigenvalues have strictly negative real parts. Stability of $\mathbf{x}_{\text{scar}}$ is governed solely by the parenchymal invasion eigenvalue:

$$\lambda_P = r_P \left(1 - \alpha_{PS} S^*\right) = r_P \left(1 - \frac{\alpha_{PS} \Lambda_F}{1 + \Lambda_F}\right).$$

Setting $\lambda_P = 0$ yields the exact **transcritical bifurcation threshold**:

$$\Lambda_F > \Lambda_{\text{crit}} = \frac{1}{\alpha_{PS} - 1} \qquad (\text{for } \alpha_{PS} > 1).$$

When $\alpha_{PS} \le 1$, $\lambda_P > 0$ for all finite $\Lambda_F$ and parenchyma always re-invades. When $\alpha_{PS} > 1$ and $\Lambda_F > \Lambda_{\text{crit}}$, $\lambda_P < 0$ stabilizes the scar attractor against small parenchymal seeds.

### C. Myofibroblast Positive-Feedback Bifurcation Criterion

Stiff collagen scars mechanically release active TGF-$\beta_1$ from latent ECM complexes and activate YAP/TAZ mechanotransduction, creating positive feedback $\phi_T(S) = \phi_{T,0} + \frac{\phi_{\text{fb}} S^2}{K_S^2 + S^2}$. In the quasi-steady myofibroblast limit ($P \approx 0$), scar evolution reduces to:

$$\frac{dS}{dt} = \delta_S \left[\Lambda_0 (1 - S) + \Lambda_{\text{fb}} \frac{S^2}{K_S^2 + S^2}(1 - S) - S\right],$$

where $\Lambda_0 = k_M k_S \phi_{T,0} / (\delta_M \delta_S)$ and $\Lambda_{\text{fb}} = k_M k_S \phi_{\text{fb}} / (\delta_M \delta_S)$. Even after exogenous inflammation resolves ($\Lambda_0 \to 0$), non-zero self-sustaining fibrotic fixed points satisfy $(1 + \Lambda_{\text{fb}}) S^2 - \Lambda_{\text{fb}} S + K_S^2 = 0$. Real positive roots emerge via a **saddle-node bifurcation** when the discriminant becomes non-negative:

$$\Lambda_{\text{fb}}^2 - 4 K_S^2 (1 + \Lambda_{\text{fb}}) \ge 0 \implies \Lambda_{\text{fb}} \ge \Lambda_{\text{fb,crit}} = 2 K_S^2 + 2 K_S \sqrt{K_S^2 + 1}.$$

Above $\Lambda_{\text{fb,crit}}$, low-scar and high-scar attractors coexist across an unstable tipping point $S_{\text{tip}}$; once $S > S_{\text{tip}}$, withdrawing exogenous cytokines fails to reverse fibrosis unless $\delta_S$ rises or mechanochemical feedback $\phi_{\text{fb}}$ is disrupted.

## 3. Blastema vs. Compensatory Hyperplasia Scaling

In compensatory hyperplasia, remaining functional cells divide at net rate $r_P$, growing mass as $M_{\text{org}}(t) = M_0 e^{r_P t}$ to homeostatic target $M_{\text{target}}$ in logarithmic recovery time:

$$t_{\text{rec}} = \frac{1}{r_P} \ln\!\left(\frac{M_{\text{target}}}{M_0}\right).$$

Removing $70\%$ of parenchymal mass ($M_0 / M_{\text{target}} = 0.30$) requires only $\ln(1/0.30)/\ln(2) \approx 1.74$ net doublings. Epimorphic blastemas instead incur a dedifferentiation lag $\tau_{\text{lag}}$ before boundary-flux growth across a proliferative zone $h_{\text{bl}}$, advancing linearly in length rather than exponentially across remnant volume.

## Quantitative Scaling & Regime Comparison

| Repair Regime | Governing Group | Critical Criterion / Scaling Law | Attractor & Kinetic Signature | Control Lever |
| --- | --- | --- | --- | --- |
| Compensatory hyperplasia | $M_0 / M_{\text{target}}$, $r_P$ | $t_{\text{rec}} = \frac{1}{r_P} \ln(M_{\text{target}} / M_0)$ | Rapid volumetric mass recovery | Preserve perfusion and cell-cycle entry |
| Epimorphic blastema | $\tau_{\text{lag}}$, zone $h_{\text{bl}}$ | $L(t) \sim v_{\text{bl}}(t - \tau_{\text{lag}})$ | De novo distal pattern formation | Sustain morphogen cues and soft ECM |
| Single-pool ECM balance | $\tau_{\text{ECM}} = 1/k_{\text{deg}}$ | $M_{\text{ss}} = k_{\text{syn}} / k_{\text{deg}}$ | Exponential relaxation $e^{-k_{\text{deg}} t}$ | Raise MMP $k_{\text{deg}}$ or cut $k_{\text{syn}}$ |
| Exogenous fibrotic exclusion | $\Lambda_F = \frac{k_M k_S \phi_T}{\delta_M \delta_S}$ | $\alpha_{PS} > 1$, $\Lambda_F > \frac{1}{\alpha_{PS} - 1}$ | $\lambda_P < 0$; scar $S^* = \frac{\Lambda_F}{1+\Lambda_F}$ | Cut $\phi_T$, raise $\delta_M$ or $\delta_S$ |
| Autonomous locked fibrosis | $\Lambda_{\text{fb}}$, threshold $K_S$ | $\Lambda_{\text{fb}} \ge 2 K_S^2 + 2 K_S \sqrt{K_S^2 + 1}$ | Bistable hysteresis even at $\Lambda_0 = 0$ | Disrupt stiffness feedback below $S_{\text{tip}}$ |

## 4. Worked Example: Fibrotic Gain Threshold and Recovery Timescales

Suppose a synthetic tissue-repair model has $k_M = 0.60\text{ d}^{-1}$, $\phi_T = 1.50$, $\delta_M = 0.30\text{ d}^{-1}$, $k_S = 0.40\text{ d}^{-1}$, $\delta_S = 0.20\text{ d}^{-1}$, and $\alpha_{PS} = 1.40$.

1. **Fibrotic gain and threshold:** $\Lambda_F = \frac{0.60 \times 0.40 \times 1.50}{0.30 \times 0.20} = 6.00 > \Lambda_{\text{crit}} = \frac{1}{1.40 - 1} = 2.50$. Thus $\lambda_P < 0$ and scarring dominates with asymptotic fraction $S^* = 6.00 / 7.00 = 0.8571$.
2. **Restoring regenerative competence:** Halving TGF-$\beta$ ($\phi_T = 0.75$) and doubling MMP turnover ($\delta_S = 0.40\text{ d}^{-1}$) drops $\Lambda_F$ to $1.50 < 2.50$, flipping $\lambda_P > 0$.
3. **Hyperplasia recovery:** Starting at $M_0 = 0.25 M_{\text{target}}$ with $r_P = 0.462\text{ d}^{-1}$ yields $t_{\text{rec}} = \ln(4.0) / 0.462 = 3.00\text{ d}$.

## Model Breakdown & Experimental Confounders

1. **Crosslink-dependent enzymatic resistance:** Lysyl oxidase (LOX) crosslinks progressively reduce collagenase accessibility, causing $k_{\text{deg}}(t)$ to decay with scar age so early turnover estimates overpredict scar reversibility.
2. **Spatial segregation and wound-edge hypoxia:** Three-dimensional defects concentrate myofibroblasts at high-tension margins while starving core cells; bulk tissue lysates average both zones and hide local regions exceeding $S_{\text{tip}}$.
3. **Senescence and TIMP coupling:** Senescent cells secrete SASP cytokines and TIMPs simultaneously, coupling $\phi_T$ upward while suppressing $\delta_S$ rather than allowing independent modulation.
4. **Collagen mass vs. functional architecture:** Hydroxyproline assays cannot separate aligned native ECM bundles from disorganized fibrotic scar $S$, inflating apparent matrix restoration.
5. **Non-clinical scope boundary:** All rates, bifurcations, and trajectories are synthetic educational constructs with no claims regarding human therapy, dosing, surgery, or clinical wound outcomes.
