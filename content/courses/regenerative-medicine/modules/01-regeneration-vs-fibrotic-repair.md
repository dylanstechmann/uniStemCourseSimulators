# Regenerative Competence vs. Fibrotic Repair Dynamics

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Two Divergent Responses to Tissue Loss

When multicellular tissues experience parenchymal loss, two competing macroscopic trajectories can restore structural continuity: **epimorphic or compensatory regeneration**, which restores functional specialized parenchyma ($P$), and **fibrotic repair**, which deposits dense collagenous scar ($S$) to restore mechanical integrity without specialized metabolic or contractile function. In regenerative medicine modeling, the central analytical question is not merely which transcription factors are expressed, but how coupled feedback loops shift the steady-state partition between functional tissue fraction $f_P = P / (P + S)$ and scar fraction $f_S = 1 - f_P$.

Across vertebrates, regenerative competence varies starkly by organ and developmental stage. Compensatory hyperplasia (exemplified by mammalian hepatocyte proliferation after partial tissue loss) restores total organ mass via division of existing differentiated parenchymal cells without forming an undifferentiated blastema. By contrast, epimorphic regeneration forms a proliferative, dedifferentiated mesenchymal blastema beneath a wound epidermis that patterns distal structures de novo. Fibrotic repair dominates when persistent inflammatory cytokines—most notably transforming growth factor-beta 1 (TGF-$\beta_1$) acting through Smad2/3 phosphorylation—drive quiescent fibroblasts and pericytes into contractile, matrix-secreting myofibroblasts ($M$) faster than parenchymal progenitors can repopulate the defect.

## 2. Minimal Coupled ODE Model of Parenchymal vs. Fibrotic Partitioning

Consider a normalized defect volume with dimensionless functional parenchyma $P(t)$, myofibroblast density $M(t)$, and collagenous scar matrix $S(t)$ (each scaled to a unit carrying capacity $K = 1$). Assume parenchyma regenerates logistically with intrinsic rate $r_P$ while being inhibited or crowded out by scar matrix with competition weight $\alpha_{PS}$, whereas active myofibroblasts expand under a dimensionless TGF-$\beta$ signal $\phi_T \ge 0$ and decay at clearance rate $\delta_M$:

$$\frac{dP}{dt} = r_P P \left(1 - P - \alpha_{PS} S\right),$$

$$\frac{dM}{dt} = k_M \phi_T (1 - P - S) - \delta_M M,$$

$$\frac{dS}{dt} = k_S M - \delta_S S,$$

where $k_M$ is the myofibroblast recruitment rate constant, $k_S$ is matrix deposition rate per myofibroblast, and $\delta_S$ is matrix remodeling (MMP-mediated) turnover rate.

Notice what this coupled dynamical system reveals at steady state ($dM/dt = 0$, $dS/dt = 0$):

$$M^* = \frac{k_M \phi_T}{\delta_M} (1 - P^* - S^*), \qquad S^* = \frac{k_S}{\delta_S} M^* = \Lambda_F (1 - P^* - S^*),$$

where the **dimensionless fibrotic gain** $\Lambda_F$ collects all scar-amplification ratios:

$$\Lambda_F = \frac{k_M k_S \phi_T}{\delta_M \delta_S}.$$

Solving $S^* = \Lambda_F (1 - P^* - S^*)$ explicitly for $S^*$ gives:

$$S^* = \frac{\Lambda_F}{1 + \Lambda_F} (1 - P^*).$$

Now substitute $S^*$ into the parenchymal nullcline $1 - P^* - \alpha_{PS} S^* = 0$ (assuming $P^* > 0$):

$$1 - P^* - \alpha_{PS} \frac{\Lambda_F}{1 + \Lambda_F} (1 - P^*) = (1 - P^*) \left(1 - \frac{\alpha_{PS} \Lambda_F}{1 + \Lambda_F}\right) = 0.$$

Wait—look closely at that algebraic factor! If $\alpha_{PS} \Lambda_F / (1 + \Lambda_F) < 1$ (equivalently $(\alpha_{PS} - 1) \Lambda_F < 1$), then the only positive parenchymal steady state requires $P^* = 1$ and $S^* = 0$ (complete regeneration). Conversely, if myofibroblast matrix crowding exceeds unity ($\alpha_{PS} > 1$) AND the fibrotic gain crosses the bifurcation threshold:

$$\Lambda_F > \Lambda_{\text{crit}} = \frac{1}{\alpha_{PS} - 1},$$

then even a small initial scar or persistent TGF-$\beta$ signal suppresses $dP/dt < 0$ whenever $P$ starts small, driving the system toward a scar-dominated state ($P^* \to 0$, $S^* = \Lambda_F / (1 + \Lambda_F)$). Two regimes thus emerge cleanly: **low-$\Lambda_F$ or high-$\delta_S$ matrix clearance** permits parenchymal restoration, whereas **high-$\phi_T$, sluggish MMP clearance $\delta_S$, and strong steric inhibition $\alpha_{PS} > 1$** lock the tissue into fibrotic encapsulation.

## 3. Blastema vs. Compensatory Hyperplasia Scaling

Why do epimorphic blastemas regenerate patterned multi-tissue architectures while compensatory hyperplasia restores only total organ mass? In compensatory hyperplasia, each remaining functional cell doubles at rate $r_P$, so organ mass grows as $M(t) = M_0 e^{r_P t}$ until reaching the homeostatic set-point $M_{\text{target}}$, yielding a logarithmic recovery time:

$$t_{\text{rec}} = \frac{1}{r_P} \ln\!\left(\frac{M_{\text{target}}}{M_0}\right).$$

If $70\%$ of synthetic parenchymal mass is removed ($M_0 / M_{\text{target}} = 0.30$), only $\ln(1/0.30) / \ln(2) \approx 1.74$ net population doublings are required. In epimorphic blastema models, by contrast, an initial dedifferentiation lag $\tau_{\text{lag}}$ precedes spatial morphogen re-patterning; growth is limited by the boundary flux of proliferating blastemal progenitors of thickness $h_{\text{bl}}$, scaling linearly in radius or length rather than exponentially across the whole remnant volume.

## 4. Worked Example: Fibrotic Gain Threshold and Recovery Timescales

Suppose a synthetic tissue-repair model has myofibroblast recruitment $k_M = 0.60\text{ d}^{-1}$, TGF-$\beta$ signal $\phi_T = 1.50$, myofibroblast clearance $\delta_M = 0.30\text{ d}^{-1}$, collagen deposition $k_S = 0.40\text{ d}^{-1}$, scar turnover $\delta_S = 0.20\text{ d}^{-1}$, and crowding coefficient $\alpha_{PS} = 1.40$.

1. **Fibrotic gain:**
   $$\Lambda_F = \frac{0.60 \times 0.40 \times 1.50}{0.30 \times 0.20} = \frac{0.36}{0.060} = 6.00.$$
2. **Critical threshold:**
   $$\Lambda_{\text{crit}} = \frac{1}{\alpha_{PS} - 1} = \frac{1}{1.40 - 1} = 2.50.$$
   Because $\Lambda_F = 6.00 > 2.50$, the scarring trajectory dominates; if $P^* \to 0$, the asymptotic scar fraction reaches $S^* = 6.00 / (1 + 6.00) = 0.8571$.
3. **Shift to regenerative competence:** Halving TGF-$\beta$ signaling ($\phi_T = 0.75$) and doubling MMP matrix turnover ($\delta_S = 0.40\text{ d}^{-1}$) drops $\Lambda_F$ to $\frac{0.60 \times 0.40 \times 0.75}{0.30 \times 0.40} = 1.50 < 2.50$, restoring the parenchymal regeneration basin.
4. **Compensatory doubling count:** In a separate compensatory hyperplasia model starting at $M_0 = 0.25 M_{\text{target}}$ with effective growth rate $r_P = 0.462\text{ d}^{-1}$, recovery takes $t_{\text{rec}} = \ln(4.0) / 0.462 = 1.3863 / 0.462 = 3.00\text{ d}$.

## 5. Model Boundaries and Non-Clinical Scope

These ODEs collapse spatial gradients, immune-cell subtypes, and vascular perfusion into lumped constants $\Lambda_F$ and $\alpha_{PS}$. Real tissues exhibit nonlinear Smad nuclear shuttling, mechanical stiffness feedback (YAP/TAZ), and heterogeneous matrix crosslinking that cannot be captured by three scalar variables. All parameters and scenarios above are synthetic educational constructs; this reading makes no claims about human therapy, dosing, clinical wound outcomes, or surgical practice.
