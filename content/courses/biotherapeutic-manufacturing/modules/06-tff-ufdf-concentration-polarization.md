# Ultrafiltration / Diafiltration (UF/DF) Tangential-Flow Filtration and Concentration Polarization

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or formulation release claims.

## 1. Transmembrane Pressure and Concentration Polarization Film Theory

Tangential-flow filtration (TFF) concentrates macromolecular biologics (ultrafiltration, UF) and exchanges buffer salts or excipients (diafiltration, DF). Sweeping retentate tangentially across the membrane suppresses cake buildup, while permeate flux $J$ [$\text{L}/(\text{m}^2\cdot\text{h})$] is driven by transmembrane pressure:

$$\text{TMP} = \frac{P_f + P_r}{2} - P_p,$$

where $P_f$, $P_r$, and $P_p$ are feed, retentate, and permeate pressures. At low TMP, flux rises linearly with $\text{TMP}/(\mu R_m)$. Once macromolecular solute accumulates at the membrane surface up to a boundary-layer gel/solubility limit $C_w$, further TMP increases merely thicken the polarized layer, locking permeate flux in the pressure-independent concentration-polarization regime described by film theory:

$$J = k_m\,\ln\left(\frac{C_w}{C_b}\right),$$

where $k_m = D / \delta$ is the boundary-layer mass-transfer coefficient and $C_b$ is bulk retentate product concentration.

## 2. Constant-Volume Diafiltration (CVDF) Washout and Yield Loss

During constant-volume diafiltration, fresh exchange buffer enters the retentate vessel at the exact rate permeate leaves, maintaining constant retentate volume $V_0$ and bulk concentration $C_b$. Let $N_D = V_D / V_0$ denote the number of diavolumes of buffer added. For a solute with membrane rejection coefficient $\sigma \in [0, 1]$ (transmission $S = 1 - \sigma$), the mass balance $V_0\,dC = -C(1 - \sigma)\,dV_D$ integrates to:

$$\frac{C(N_D)}{C_0} = \exp\left(-N_D\,(1 - \sigma)\right).$$

For small buffer salts ($\sigma \approx 0$), $N_D = 6.91$ achieves $99.9\%$ ($1000\times$) salt removal; however, if slight charge interaction or Donnan exclusion raises $\sigma$ to $0.10$, achieving $99.9\%$ removal requires $N_D = 7.68$. Conversely, for retained protein ($\sigma_p \approx 0.995\text{–}0.999$), diafiltration yield is $Y_{\text{DF}} = \exp(-N_D(1 - \sigma_p))$.

## 3. Optimal Pre-Diafiltration Concentration ($C_b^* = C_w/e$)

Should diafiltration precede or follow ultrafiltration? Total diafiltration membrane-area-time $A\cdot t_{\text{DF}} = \frac{N_D V_0}{J}$ scales inversely with $C_b\,J = k_m\,C_b\ln(C_w/C_b)$ because product mass $M_p = C_b V_0$ is fixed. Differentiating $C_b\ln(C_w/C_b)$ with respect to $C_b$ gives:

$$\frac{d}{dC_b}\left[C_b\ln\left(\frac{C_w}{C_b}\right)\right] = \ln\left(\frac{C_w}{C_b}\right) - 1 = 0 \implies C_b^* = \frac{C_w}{e} \approx 0.3679\,C_w.$$

Thus, an optimal UF1–DF–UF2 sequence concentrates product first to $C_w/e$ (minimizing both diafiltration buffer volume and required membrane area), executes DF at $C_b^*$, and finishes with UF2 to the final pool target.

## 4. Worked Example: Synthetic UF/DF Polarization and Buffer Sizing

Suppose a synthetic UF/DF step holds $V_0 = 100.0\text{ L}$ of protein at $C_b = 75.0\text{ g/L}$ with wall limit $C_w = 250.0\text{ g/L}$, $k_m = 24.0\text{ L}/(\text{m}^2\cdot\text{h})$, $P_f = 0.240\text{ MPa}$, $P_r = 0.080\text{ MPa}$, and $P_p = 0.010\text{ MPa}$:

1. **TMP and flux:** $\text{TMP} = \frac{0.240 + 0.080}{2} - 0.010 = 0.150\text{ MPa}$, and $J = 24.0\ln(250.0/75.0) = 28.90\text{ L}/(\text{m}^2\cdot\text{h})$.
2. **Optimal DF concentration:** $C_b^* = 250.0 / e = 91.97\text{ g/L}$.
3. **Diafiltration buffer for $99.5\%$ salt washout ($\sigma_s = 0.05$):** $N_D = -\frac{\ln(0.005)}{1 - 0.05} = 5.577$, so $V_D = 557.7\text{ L}$; with $\sigma_p = 0.996$, protein retention is $e^{-5.577(0.004)} = 97.79\%$.

## 5. Model Assumptions and Scope Boundaries

Film theory neglects osmotic back-pressure, viscosity-dependent $k_m(C_b)$ variation, and Donnan macroion charge-exclusion shifts across pH/ionic strength transitions. All parameters are synthetic teaching models with no product stability or clinical formulation claims.
