# Ultrafiltration / Diafiltration (UF/DF) Tangential-Flow Filtration and Concentration Polarization

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or formulation release claims.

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

## 4. First-Principles Derivation: Stagnant Film Polarization, Sherwood Crossflow Scaling, and Exact Diafiltration Optimization

### 4.1 Stagnant Film Theory and Osmotic-Pressure Transition

Let coordinate $y$ point perpendicular to the ultrafiltration membrane into the retentate channel, with $y = 0$ at the membrane wall ($C = C_w$) and $y = \delta$ at the outer edge of the concentration boundary layer ($C = C_b$). Permeate flow drags rejected protein toward the membrane at convective flux $-J\,C(y)$, while the resulting concentration gradient drives Brownian back-diffusion away from the wall at Fickian flux $-D\,\frac{dC}{dy}$ (note $dC/dy < 0$, so $-D\,dC/dy > 0$ points into the bulk). At steady state, net solute flux toward the membrane must equal solute transmitted into permeate, $-J\,C_p$:

$$-J\,C(y) - D\,\frac{dC}{dy} = -J\,C_p \implies \frac{dC}{C - C_p} = -\frac{J}{D}\,dy.$$

Integrating from $y = 0$ ($C = C_w$) to $y = \delta$ ($C = C_b$) with constant diffusivity $D$ and mass-transfer coefficient $k_m \equiv D / \delta$ yields the exact stagnant-film polarization equation:

$$\ln\left(\frac{C_b - C_p}{C_w - C_p}\right) = -\frac{J\,\delta}{D} = -\frac{J}{k_m} \implies J = k_m\,\ln\left(\frac{C_w - C_p}{C_b - C_p}\right).$$

For an ultrafiltration membrane with tight molecular-weight cutoff ($30\text{–}50\text{ kDa}$ retaining a $150\text{ kDa}$ antibody), $C_p \to 0$ and the relation simplifies to $J = k_m \ln(C_w/C_b)$. To capture the transition from low-TMP linearity to the high-TMP plateau, couple film theory with the osmotic-pressure Darcy law:

$$J = \frac{\text{TMP} - \Delta\Pi(C_w)}{\mu\,R_m}, \qquad \Delta\Pi(C_w) = A_1 C_w + A_2 C_w^2 + A_3 C_w^3.$$

Because protein osmotic virial terms ($A_2 C_w^2, A_3 C_w^3$) grow superlinearly as $C_w$ increases exponentially with $J/k_m$ ($C_w = C_b e^{J/k_m}$), any incremental jump in TMP raises $C_w$ slightly until $\Delta\Pi(C_w)$ absorbs nearly the entire pressure increment. Thus, $C_w$ pins near an apparent wall/gel plateau, making $J$ pressure-independent and wholly governed by boundary-layer mass transfer $k_m$.

### 4.2 Sherwood Mass-Transfer Scaling with Crossflow Velocity

Because gel-polarized flux scales linearly with $k_m$, increasing tangential crossflow velocity $u_{\text{cf}}$ thins the boundary layer $\delta$ and lifts flux. In narrow laminar TFF cassette channels ($\text{Re} = \rho u_{\text{cf}} d_h / \mu < 2100$) with high macromolecular Schmidt number ($\text{Sc} = \nu / D \sim 10^4\text{–}10^5$), the concentration boundary layer develops slowly along channel length $L$ inside a fully developed parabolic velocity profile (wall shear rate $\dot{\gamma}_w = 6 u_{\text{cf}}/h_{\text{ch}} \propto u_{\text{cf}}/d_h$). Solving the Graetz–Lévêque advection–diffusion boundary-layer PDE ($u(y)\partial_x C = D \partial_{yy} C$ with $u(y) \approx \dot{\gamma}_w y$) yields the length-averaged Lévêque Sherwood correlation:

$$\text{Sh} = \frac{k_m\,d_h}{D} = 1.85\left(\text{Re}\,\text{Sc}\,\frac{d_h}{L}\right)^{1/3} \implies k_m = 1.85\left(\frac{D^2\,u_{\text{cf}}}{d_h\,L}\right)^{1/3} \propto \left(\frac{u_{\text{cf}}}{L}\right)^{1/3}.$$

Notice the striking contrast between flow regimes and pumping costs:
- **Laminar slit/hollow-fiber Lévêque regime:** $k_m \propto u_{\text{cf}}^{1/3} L^{-1/3}$, whereas laminar axial pressure drop obeys Hagen–Poiseuille scaling $\Delta P_{\text{ax}} = P_f - P_r \propto \mu u_{\text{cf}} L / d_h^2$. Doubling crossflow velocity raises flux by only $2^{1/3} = 1.26\times$ while doubling axial pressure drop and pumping shear.
- **Turbulent or spacer-promoted regime ($\text{Re} > 4000$ or screen eddies):** Dittus–Boelter scaling gives $\text{Sh} = 0.023\,\text{Re}^{0.8}\,\text{Sc}^{0.33}$, so $k_m \propto u_{\text{cf}}^{0.8} d_h^{-0.2}$ independent of $L$, delivering much stronger flux leverage at the expense of $\Delta P_{\text{ax}} \propto u_{\text{cf}}^{1.75\text{–}2.0}$.

### 4.3 Exact Diafiltration Washout Law and Second-Derivative Optimality of $C_w/e$

During constant-volume diafiltration at fixed retentate volume $V_0$, exchange buffer containing zero initial salt enters at flow rate $Q_{\text{buf}} = Q_p = J A$. Defining intrinsic sieving coefficient $S = C_p / C_b = 1 - \sigma$ (where $\sigma$ is rejection), transient solute mass conservation in the well-mixed retentate tank reads:

$$V_0\,\frac{dC}{dt} = -Q_p\,C_p = -Q_p\,(1 - \sigma)\,C.$$

Changing variables from time $t$ to cumulative diavolumes $N_D(t) = \frac{1}{V_0}\int_0^t Q_p(\tau)\,d\tau = V_D / V_0$ removes any dependence on time-varying flux $Q_p(t)$:

$$\frac{dC}{dN_D} = -(1 - \sigma)\,C \implies \frac{C(N_D)}{C_0} = \exp\!\left[-N_D\,(1 - \sigma)\right] \implies N_D = \frac{-\ln(C / C_0)}{1 - \sigma}.$$

Now fix target product batch mass $M_p = C_b V_0$ and required diavolumes $N_D$. Total membrane area-time product $A \cdot t_{\text{DF}}$ needed to push $V_D = N_D V_0 = N_D M_p / C_b$ across the membrane at gel-polarized flux $J = k_m \ln(C_w/C_b)$ is:

$$A\cdot t_{\text{DF}} = \frac{N_D\,M_p}{k_m\,C_b\,\ln(C_w/C_b)}.$$

Minimizing $A\cdot t_{\text{DF}}$ is equivalent to maximizing the denominator $\Phi(C_b) = C_b \ln(C_w/C_b)$. Checking both first and second derivatives:

$$\Phi'(C_b) = \ln\left(\frac{C_w}{C_b}\right) - 1 = 0 \implies C_b^* = \frac{C_w}{e}, \qquad \Phi''(C_b) = -\frac{1}{C_b} < 0.$$

Because $\Phi''(C_b^*) = -e/C_w < 0$ strictly everywhere on $(0, C_w)$, $C_b^* = C_w/e$ is the unique global minimum of membrane area-time, achieving optimal flux $J^* = k_m \ln(e) = k_m$ and minimum membrane-area-time $(A\cdot t_{\text{DF}})_{\min} = \frac{e\,N_D\,M_p}{k_m\,C_w}$.

## 5. Worked Example: Synthetic UF/DF Polarization and Buffer Sizing

Suppose a synthetic UF/DF step holds $V_0 = 100.0\text{ L}$ of protein at $C_b = 75.0\text{ g/L}$ ($M_p = 7.50\text{ kg}$) with wall limit $C_w = 250.0\text{ g/L}$, $k_m = 24.0\text{ L}/(\text{m}^2\cdot\text{h})$, $P_f = 0.240\text{ MPa}$, $P_r = 0.080\text{ MPa}$, and $P_p = 0.010\text{ MPa}$:

1. **TMP and flux:** $\text{TMP} = \frac{0.240 + 0.080}{2} - 0.010 = 0.150\text{ MPa}$, and $J = 24.0\ln(250.0/75.0) = 28.90\text{ L}/(\text{m}^2\cdot\text{h})$.
2. **Optimal DF concentration and area-time savings:** $C_b^* = 250.0 / e = 91.97\text{ g/L}$, giving $J^* = k_m = 24.0\text{ L}/(\text{m}^2\cdot\text{h})$ and reduced retentate volume $V_0^* = 7500 / 91.97 = 81.55\text{ L}$ (saving $18.5\%$ exchange buffer).
3. **Diafiltration buffer for $99.5\%$ salt washout ($\sigma_s = 0.05$):** $N_D = -\frac{\ln(0.005)}{1 - 0.05} = 5.577$, so $V_D = 557.7\text{ L}$ at $V_0 = 100.0\text{ L}$ (membrane-area-time $19.30\text{ m}^2\cdot\text{h}$ vs. $18.95\text{ m}^2\cdot\text{h}$ at $C_b^*$). With $\sigma_p = 0.996$, protein retention is $e^{-5.577(0.004)} = 97.79\%$.

## 6. Quantitative Scaling & Regime Comparison Table

| TFF Operating Regime | Controlling Parameter / Criterion | Exact Scaling Law | Process Engineering Consequence |
| --- | --- | --- | --- |
| Pressure-controlled UF | Low $\text{TMP}$, $\Delta\Pi(C_w) \ll \text{TMP}$ | $J = \text{TMP}/(\mu R_m)$ | Flux scales linearly with TMP; minimal fouling |
| Gel / polarization plateau | High $\text{TMP}$, $C_w \to C_{\text{gel}}$ | $J = k_m \ln(C_w/C_b)$ | Increasing TMP fails to boost flux and worsens fouling |
| Laminar slit Lévêque | $\text{Re} < 2100$, open channel | $k_m \propto (D^2 u_{\text{cf}} / (d_h L))^{1/3}$ | Modest flux gain with crossflow; linear $\Delta P_{\text{ax}}$ rise |
| Turbulent / screen-spacer | High $\text{Re}$ or mesh eddies | $k_m \propto u_{\text{cf}}^{0.8} d_h^{-0.2}$ | High $k_m$ independent of $L$; steep pumping $\Delta P_{\text{ax}}$ |
| Ideal salt CVDF washout | $\sigma_s \approx 0$ | $C/C_0 = e^{-N_D}$ | $N_D = 6.91$ achieves $99.9\%$ buffer exchange |
| Optimal UF1–DF–UF2 point | Fixed $M_p$, constant $k_m$ | $C_b^* = C_w/e$, $J^* = k_m$ | Global minimum of diafiltration $A\cdot t_{\text{DF}}$ |

## 7. Model Breakdown & Process Confounders

Constant-$k_m$ film theory and constant-$\sigma$ diafiltration break down under four bioprocess confounders:
1. **Concentration-dependent viscosity explosion in high-concentration UF2:** At antibody concentrations $> 100\text{–}150\text{ g/L}$, solution viscosity $\mu(C_b)$ rises exponentially, simultaneously reducing protein diffusivity $D \propto \mu^{-1}$, inflating axial pressure drop $\Delta P_{\text{ax}} = P_f - P_r$, and collapsing $k_m(C_b)$ faster than $\ln(C_w/C_b)$ predicts—shifting true optimal $C_b^*$ well below $C_w/e$.
2. **Donnan macroion exclusion during low-ionic-strength diafiltration:** Charged proteins at high concentration carry net valence $z_p \neq 0$; electroneutrality excludes co-ions (such as buffer cations below $\text{pI}$) from the retentate while retaining counter-ions, causing effective excipient sieving $\sigma_s$ to vary dynamically with $C_b$ and shifting final formulated pH and excipient molarity away from feed buffer values.
3. **Retentate pump shear and air–liquid foaming:** High crossflow recirculation rates pass the protein pool through pumps and pinch valves dozens of times during UF/DF; entrainment of headspace air bubbles at low retentate tank volume induces interfacial denaturation and sub-visible particle aggregation.
4. **Non-operational scope boundaries:** All membrane fluxes, wall concentrations, and diafiltration budgets are synthetic pedagogical calculations; no formulation stability guarantees, clinical excipient specifications, or commercial GMP release claims are implied.
