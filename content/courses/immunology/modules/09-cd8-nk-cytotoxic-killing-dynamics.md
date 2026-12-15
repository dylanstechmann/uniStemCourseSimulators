# CD8+ Cytotoxic T-Cell and NK-Cell Effector Killing Dynamics

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Cytotoxic Effector Architecture: CD8+ CTLs vs. Natural Killer (NK) Cells

Eliminating intracellular pathogens and stressed or transformed cells relies on two complementary cytotoxic lymphocyte lineages:
- **CD8+ cytotoxic T lymphocytes (CTLs):** Recognize specific foreign or altered peptides presented on MHC Class I via clonally rearranged $\alpha\beta$ TCRs.
- **Natural killer (NK) cells:** Innate lymphoid effectors that integrate germline-encoded **activating receptors** (e.g., NKG2D recognizing stress-induced ligands) against **inhibitory receptors** (e.g., KIRs and CD94/NKG2A recognizing intact host MHC Class I). Under the **missing-self hypothesis**, target cells that downregulate MHC Class I to evade CD8+ CTLs lose inhibitory signaling and become susceptible to NK lysis.

If an NK cell integrates fractional activating receptor occupancy $\theta_{\text{act}}$ (weight $w_{\text{act}}$) against inhibitory MHC-I occupancy $\theta_{\text{MHC-I}}$ (weight $w_{\text{inh}}$), the net activation index is:

$$A_{\text{NK}} = w_{\text{act}} \theta_{\text{act}} - w_{\text{inh}} \theta_{\text{MHC-I}}.$$

Lysis triggers when $A_{\text{NK}} > A_{\text{thresh}}$, defining the critical MHC-I loss threshold $\theta_{\text{MHC-I}}^* = (w_{\text{act}} \theta_{\text{act}} - A_{\text{thresh}}) / w_{\text{inh}}$.

## 2. Perforin/Granzyme Hit Kinetics and Target Clearance ODEs

Upon forming an immunological synapse, CTLs and NK cells exocytose cytotoxic granules containing **perforin** (forming pores in target membranes and endosomes) and **granzymes** (serine proteases such as granzyme B that cleave Bid and pro-caspase-3 to initiate apoptosis), supplemented by FasL-Fas death-receptor engagement.

At the cellular population level, consider $E$ cytotoxic effectors interacting with $T(t)$ target cells in a well-mixed synthetic compartment:
1. **Mass-action (effector-unsaturated) regime ($T \ll K_M$):** Every effector readily locates targets without conjugation bottlenecks, giving first-order exponential decay:
   $$\frac{dT}{dt} = -k_{\text{eff}} E T \implies T(t) = T_0 \exp(-k_{\text{eff}} E t).$$
   Notice that increasing the effector-to-target ($E:T$) ratio by adding more effectors increases the exponential rate proportionally; the surviving target fraction at time $t$ depends on the product $E \cdot t$.
2. **Serial-killing (target-saturated) Michaelis-Menten regime:** Because a single CTL requires a finite cycle time $\tau_{\text{cycle}} = \tau_{\text{search}} + \tau_{\text{conjugate}} + \tau_{\text{detach}}$ to kill one target and detach, per-effector killing velocity saturates at $v_{\max} = 1 / \tau_{\text{conjugate+detach}}$ when targets are abundant ($T \gg K_M$):
   $$\frac{dT}{dt} = -\frac{v_{\max} E T}{K_M + T} \quad \text{or} \quad -\frac{k_{\text{kill}} E T}{K_E + E + T}.$$
3. **Subcellular Poisson perforin-granzyme hit model:** If a synapse delivers a mean number of lethal granule hits $\lambda_{\text{hit}}$ over contact duration $\tau_c$, single-hit vs. multi-hit survival follows $P_{\text{surv}} = e^{-\lambda_{\text{hit}}}$ (for 1-hit lysis) or $\sum_{j=0}^{k-1} e^{-\lambda_{\text{hit}}} \lambda_{\text{hit}}^j / j!$ (for $k$-hit synergy).

## 3. Kinetic Trade-Offs: E:T Ratios and Serial Killing Limits

In short-duration killing assays, naive comparison of two CTL populations at a single high target density $T_0 \gg K_M$ can mask massive differences in intrinsic $k_{\text{eff}}$ because both operate near the saturation ceiling $v_{\max} E$. Separating search/binding rate from conjugate-processing time requires varying both $T_0$ and $E:T$ ratio across multiple timepoints.

## 4. Worked Example: Synthetic CTL and NK Model `SynthKill-9`

Consider a synthetic CD8+ effector population at $E = 2.0 \times 10^4\text{ cells/mL}$ clearing $T_0 = 1.0 \times 10^4\text{ targets/mL}$ in the mass-action regime with killing constant $k_{\text{eff}} = 1.50 \times 10^{-5}\text{ mL/(cell}\cdot\text{h)}$ over $t = 4.0\text{ h}$. Separately, evaluate an NK cell with $w_{\text{act}} = 1.00$, $\theta_{\text{act}} = 0.70$, $w_{\text{inh}} = 1.20$, and threshold $A_{\text{thresh}} = 0.10$.

1. **Mass-action clearance rate and surviving fraction:**
   $$k_{\text{eff}} E = (1.50 \times 10^{-5})(2.0 \times 10^4) = 0.300\text{ h}^{-1}.$$
   After $t = 4.0\text{ h}$, surviving target fraction is $\exp(-0.300 \times 4.0) = e^{-1.20} = 0.3012$ (69.9% lysed).
2. **Serial-killing ceiling:** If a CTL spends $\tau_{\text{conj}} = 12.0\text{ min}$ in synapse and $\tau_{\text{detach}} = 8.0\text{ min}$ detaching ($\tau_{\text{min}} = 20.0\text{ min} = 1/3\text{ h}$), its maximum serial killing rate at saturation is $v_{\max} = 3.00\text{ targets/(effector}\cdot\text{h)}$.
3. **NK missing-self threshold:** Triggering $A_{\text{NK}} > 0.10$ requires:
   $$1.00(0.70) - 1.20\,\theta_{\text{MHC-I}} > 0.10 \implies \theta_{\text{MHC-I}} < \frac{0.60}{1.20} = 0.500.$$
   When target MHC-I occupancy drops from healthy $\theta_{\text{MHC-I}} = 0.80$ ($A_{\text{NK}} = -0.26$) down to $\theta_{\text{MHC-I}} = 0.30$ ($A_{\text{NK}} = +0.34 > 0.10$), NK killing switches on.

## 5. Model Assumptions and Non-Operational Boundaries

Well-mixed mass-action and Michaelis-Menten killing equations ignore 3D tissue migration barriers, effector exhaustion, fratricide, and target-cell proliferation during the observation window. All constants (`SynthKill-9`) are synthetic teaching values; no CAR-T or NK cellular therapy manufacturing, clinical dosing, or wet-lab cytotoxicity protocols are provided.
