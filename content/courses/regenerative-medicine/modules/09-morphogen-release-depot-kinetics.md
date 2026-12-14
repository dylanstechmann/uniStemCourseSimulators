# Morphogen-Releasing Depot Kinetics: Fickian vs. Zero-Order Delivery & Receptor Occupancy

**Course:** Regenerative Medicine (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or experimental protocol claims.

## 1. Why Morphogen Kinetics Govern Construct Fate

Diffusible morphogens and growth factors (e.g., BMP-2, VEGF, FGF-2, Wnt3a modeled abstractly) act over narrow concentration windows and finite spatial ranges. Delivering a bolus leads to rapid receptor saturation followed by washout or off-target signaling, whereas slow release below the dissociation constant $K_d$ fails to trigger transcriptional thresholds. Quantitative depot modeling bridges **matrix release physics** (Fickian diffusion vs. erosion-controlled release) with **tissue-compartment clearance and receptor occupancy**.

## 2. Higuchi Matrix Diffusion vs. Korsmeyer–Peppas & Zero-Order Erosion

Consider a planar non-eroding polymer matrix of thickness $H$ initially loaded with uniform drug/morphogen concentration $C_{\text{load}}$ well above solubility $C_s$. Under pseudo-steady-state moving-boundary diffusion (Higuchi model for fractional release $M_t / M_\infty \lesssim 0.60$), cumulative fractional release scales with the **square root of time**:

$$\frac{M_t}{M_\infty} = k_H t^{1/2}, \qquad \text{release rate } \frac{d(M_t / M_\infty)}{dt} = \frac{k_H}{2 t^{1/2}},$$

where $k_H \propto \sqrt{D_{\text{eff}} C_s / (H^2 C_{\text{load}})}$. Notice the intrinsic limitation of Fickian matrix diffusion: the release rate decays continuously as $t^{-1/2}$, producing a sharp initial **burst** followed by a long sub-threshold tail.

More generally, the empirical **Korsmeyer–Peppas** power law classifies release mechanism via the exponent $n_{\text{KP}}$ (for $M_t / M_\infty \le 0.60$):
- Planar slab Fickian diffusion: $n_{\text{KP}} = 0.50$ (spherical particle: $n_{\text{KP}} \approx 0.43$).
- Anomalous (coupled diffusion + polymer relaxation): $0.50 < n_{\text{KP}} < 1.00$.
- **Case-II / surface-erosion zero-order release**: $n_{\text{KP}} = 1.00$ (planar slab), where $M_t / M_\infty = k_0 t$ provides constant release rate $R_0 = M_\infty k_0$ until exhaustion at $t = 1 / k_0$.

## 3. Tissue-Compartment Balance, Damköhler Clearance & Receptor Occupancy

Suppose a zero-order depot releases morphogen into a well-mixed synthetic interstitial compartment of volume $V_{\text{int}}$ at constant mass rate $R_0$ ($\text{nmol/h}$), while the morphogen clears via lymphatic drainage and cellular internalization at total first-order rate $k_{\text{clr}}$ ($\text{h}^{-1}$):

$$V_{\text{int}} \frac{dC}{dt} = R_0 - k_{\text{clr}} V_{\text{int}} C \implies C_{\text{ss}} = \frac{R_0}{k_{\text{clr}} V_{\text{int}}},$$

with characteristic approach time $\tau_{\text{ss}} = 1 / k_{\text{clr}}$. In spatially extended tissues, the competition between convective/diffusive spread and cellular uptake is governed by the **cellular Damköhler number** $\text{Da} = k_{\text{clr}} L^2 / D_{\text{eff}}$.

At steady local concentration $C_{\text{ss}}$, equilibrium **Langmuir receptor occupancy** $\theta$ on target cells (with dissociation constant $K_d$) is:

$$\theta = \frac{C_{\text{ss}}}{C_{\text{ss}} + K_d}.$$

Because occupancy is hyperbolic, raising $C_{\text{ss}}$ from $K_d$ ($\theta = 0.50$) to $9 K_d$ ($\theta = 0.90$) requires a $9$-fold increase in release rate, while exceeding $10 K_d$ yields diminishing marginal occupancy alongside higher off-target spillover.

## 4. Worked Example: Higuchi vs. Zero-Order Depot and Receptor Occupancy

Compare two synthetic depots loaded with $M_\infty = 120.0\text{ pmol}$ of a model morphogen entering a synthetic construct compartment of volume $V_{\text{int}} = 2.00\text{ mL}$ with clearance $k_{\text{clr}} = 0.250\text{ h}^{-1}$ and receptor $K_d = 8.00\text{ nM}$ ($8.00\text{ pmol/mL}$).

1. **Higuchi diffusive depot:** Suppose $k_H = 0.100\text{ h}^{-1/2}$. At $t = 4.00\text{ h}$, fractional release is $0.100 \sqrt{4.00} = 0.200$ ($20.0\%$, or $24.0\text{ pmol}$), and instantaneous release rate is $0.100 / (2 \times 2.00) = 0.0250\text{ h}^{-1}$ ($3.00\text{ pmol/h}$). By $t = 25.0\text{ h}$, fractional release reaches $0.500$, and the rate has fallen $2.5\times$ to $0.0100\text{ h}^{-1}$ ($1.20\text{ pmol/h}$).
2. **Zero-order erosion depot:** If steady release rate is $R_0 = 6.00\text{ pmol/h}$ ($k_0 = 0.050\text{ h}^{-1}$, duration $20.0\text{ h}$):
   $$C_{\text{ss}} = \frac{6.00\text{ pmol/h}}{0.250\text{ h}^{-1} \times 2.00\text{ mL}} = 12.0\text{ pmol/mL} = 12.0\text{ nM}.$$
3. **Receptor occupancy:**
   $$\theta = \frac{12.0}{12.0 + 8.00} = \frac{12.0}{20.0} = 0.600\text{ (60.0\% occupancy)}.$$

## 5. Model Boundaries

Higuchi equations assume sink boundary conditions, constant diffusivity, and $C_{\text{load}} \gg C_s$, failing beyond $60\%$ release or when matrix swelling changes $D_{\text{eff}}(t)$. Single-compartment $C_{\text{ss}}$ neglects receptor-mediated endocytosis depletion at high receptor density (target-mediated disposition) and ECM proteoglycan binding. All values are synthetic non-clinical teaching inputs; no human therapeutic dosing or pharmacokinetic validation is claimed.
