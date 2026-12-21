# Monod Substrate-Limited Growth, Maintenance Energy, and Chemostat Washout

**Course:** Microbiology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Monod Saturation Kinetics and Pirt Maintenance Partitioning

When a single essential dissolved nutrient of concentration $S$ ($\text{g/L}$) limits microbial growth while all other substrates, electron acceptors, and physicochemical conditions remain in excess, Monod's empirical hyperbolic model relates specific growth rate $\mu$ to $S$:

$$\mu(S) = \mu_{\max}\,\frac{S}{K_s + S},$$

where $\mu_{\max}$ ($\text{h}^{-1}$) is the asymptotic maximum specific growth rate at saturating substrate ($S \gg K_s$) and $K_s$ ($\text{g/L}$) is the half-saturation substrate concentration at which $\mu(K_s) = \mu_{\max}/2$. Although algebraically isomorphic to Michaelis-Menten single-enzyme kinetics, $K_s$ is a whole-cell phenomenological constant integrating outer-membrane permeability, active transport affinity, intracellular metabolic bottlenecks, and global ribosome allocation rather than a single enzyme dissociation constant.

Incoming carbon and energy flux must pay for two distinct physiological sinks: net synthesis of new biomass and continuous **non-growth maintenance** (maintaining transmembrane proton gradients against leak, osmoregulation, macromolecular repair, and futile cycling). Pirt's linear maintenance equation partitions specific substrate consumption rate $q_S$ ($\text{g substrate}/(\text{g biomass}\cdot\text{h})$) into growth-associated and maintenance terms:

$$q_S = \frac{\mu}{Y_{X/S}^{\text{true}}} + m_S,$$

where $Y_{X/S}^{\text{true}}$ ($\text{g biomass / g substrate}$) is the true biosynthetic yield in the limit of negligible maintenance and $m_S$ ($\text{g substrate}/(\text{g biomass}\cdot\text{h})$) is the specific maintenance coefficient. Because observed biomass yield is $Y_{X/S}^{\text{obs}} \equiv \mu / q_S$, dividing both sides by $\mu$ gives the classic reciprocal Pirt linearization:

$$\frac{1}{Y_{X/S}^{\text{obs}}} = \frac{1}{Y_{X/S}^{\text{true}}} + \frac{m_S}{\mu} \quad \Longrightarrow \quad Y_{X/S}^{\text{obs}}(\mu) = \frac{\mu\,Y_{X/S}^{\text{true}}}{\mu + m_S\,Y_{X/S}^{\text{true}}}.$$

Consequently, $Y_{X/S}^{\text{obs}}$ approaches $Y_{X/S}^{\text{true}}$ only at high growth rates ($\mu \gg m_S Y_{X/S}^{\text{true}}$) and collapses toward zero as $\mu \to 0$, where virtually all consumed substrate goes to staying alive rather than dividing.

## 2. Continuous Chemostat Mass Balances and Steady-State Solution

In an ideally mixed continuous stirred-tank chemostat of constant liquid working volume $V$ fed sterile medium ($X_{\text{in}} = 0$) at volumetric flow rate $F$ containing limiting substrate concentration $S_{\text{in}}$, define the **dilution rate** $D = F / V$ ($\text{h}^{-1}$, the inverse mean hydraulic residence time $\tau = V/F$). Neglecting cell death, transient mass balances on biomass $X(t)$ and limiting substrate $S(t)$ read:

$$\frac{dX}{dt} = \bigl(\mu(S) - D\bigr)\,X, \qquad \frac{dS}{dt} = D\,(S_{\text{in}} - S) - q_S\,X = D\,(S_{\text{in}} - S) - \left(\frac{\mu(S)}{Y_{X/S}^{\text{true}}} + m_S\right)X.$$

At any non-trivial steady state ($X^* > 0$, $dX/dt = 0$, $dS/dt = 0$), the biomass balance forces specific growth rate to lock automatically onto the operator-selected hydraulic dilution rate:

$$\mu(S^*) = D.$$

Inverting the Monod relation $\frac{\mu_{\max} S^*}{K_s + S^*} = D$ solves directly for steady-state effluent substrate $S^*$:

$$S^*(D) = \frac{K_s\,D}{\mu_{\max} - D} \qquad (0 < D < D_c).$$

Notice a foundational principle of continuous culture: below washout, effluent substrate concentration $S^*$ depends **only** on $(K_s, \mu_{\max}, D)$ and is completely independent of inlet feed concentration $S_{\text{in}}$! Increasing $S_{\text{in}}$ does not raise effluent $S^*$; instead, the microbial population grows denser until it draws $S^*$ back down to the exact value where $\mu(S^*) = D$.

Substituting $\mu(S^*) = D$ into the substrate balance $D(S_{\text{in}} - S^*) = (D / Y_{X/S}^{\text{true}} + m_S)X^*$ yields the exact maintenance-corrected steady-state biomass $X^*$ and volumetric biomass productivity $P_X = D X^*$:

$$X^*(D) = \frac{D\,Y_{X/S}^{\text{true}}}{D + m_S\,Y_{X/S}^{\text{true}}}\,\bigl(S_{\text{in}} - S^*(D)\bigr) = Y_{X/S}^{\text{obs}}(D)\,\bigl(S_{\text{in}} - S^*(D)\bigr), \qquad P_X(D) = D\,X^*(D).$$

In the maintenance-free limit ($m_S = 0$), this simplifies to $X^* = Y_{X/S}(S_{\text{in}} - S^*)$.

## 3. First-Principles Derivation: Washout Bifurcation, Optimal Productivity $D_{\text{opt}}$, and Stability

### 3.1 Critical Washout Dilution Rate $D_c$ and Stability

As dilution rate $D$ increases, $S^*(D)$ climbs hyperbolically toward $S_{\text{in}}$ and steady-state biomass $X^*(D)$ shrinks. Washout occurs when $S^*(D_c) = S_{\text{in}}$ (equivalently $D_c = \mu(S_{\text{in}})$):

$$D_c = \mu_{\max}\,\frac{S_{\text{in}}}{K_s + S_{\text{in}}} < \mu_{\max}.$$

For any $D \ge D_c$, even at maximum possible inlet nutrient concentration $S_{\text{in}}$, cells divide slower than hydraulic flushing ($\mu(S) \le \mu(S_{\text{in}}) \le D$), so $dX/dt < 0$ everywhere and the washout equilibrium $(X^* = 0, S^* = S_{\text{in}})$ becomes globally attracting.

Why is the non-trivial steady state $(X^* > 0, S^*)$ stable for $0 < D < D_c$? Linearizing the maintenance-free ODE system around $(X^*, S^*)$ yields the $2 \times 2$ Jacobian matrix:

$$J = \begin{pmatrix} \mu(S^*) - D & \mu'(S^*)\,X^* \\ -\dfrac{D}{Y_{X/S}} & -D - \dfrac{\mu'(S^*)\,X^*}{Y_{X/S}} \end{pmatrix} = \begin{pmatrix} 0 & \mu'(S^*)\,X^* \\ -\dfrac{D}{Y_{X/S}} & -D - \dfrac{\mu'(S^*)\,X^*}{Y_{X/S}} \end{pmatrix}.$$

Because $\mu'(S^*) = \frac{\mu_{\max} K_s}{(K_s + S^*)^2} > 0$, the Jacobian trace is strictly negative ($\text{Tr}(J) = -D - \mu'(S^*) X^*/Y_{X/S} < 0$) and its determinant is strictly positive ($\det(J) = D\,\mu'(S^*) X^*/Y_{X/S} > 0$). Both eigenvalues therefore have strictly negative real parts (in fact, factoring the characteristic polynomial gives real negative roots $\lambda_1 = -D$ and $\lambda_2 = -\mu'(S^*) X^*/Y_{X/S}$), proving monotonic asymptotic stability without intrinsic oscillations across all $0 < D < D_c$, with a transcritical exchange of stability exactly at $D = D_c$.

### 3.2 Exact Closed-Form Derivation of Optimal Productivity $D_{\text{opt}}$

Volumetric biomass productivity $P_X(D) = D\,X^*(D)$ vanishes both at $D = 0$ (no outflow) and at $D = D_c$ (washout, $X^* = 0$), so by Rolle's theorem it must attain a unique interior maximum at $D_{\text{opt}} \in (0, D_c)$. In the maintenance-free regime ($m_S = 0$):

$$P_X(D) = Y_{X/S}\,D\left(S_{\text{in}} - \frac{K_s\,D}{\mu_{\max} - D}\right).$$

Differentiate with respect to $D$ and set $\frac{dP_X}{dD} = 0$:

$$\frac{1}{Y_{X/S}}\frac{dP_X}{dD} = S_{\text{in}} - K_s\,\frac{2D(\mu_{\max} - D) + D^2}{(\mu_{\max} - D)^2} = S_{\text{in}} - K_s\,\frac{2\mu_{\max} D - D^2}{(\mu_{\max} - D)^2} = 0.$$

Rewrite the numerator by completing the square: $2\mu_{\max} D - D^2 = \mu_{\max}^2 - (\mu_{\max} - D)^2$. Substituting gives a remarkably clean algebraic cancellation:

$$S_{\text{in}} = K_s\left(\frac{\mu_{\max}^2}{(\mu_{\max} - D)^2} - 1\right) \quad \Longrightarrow \quad \frac{\mu_{\max}^2}{(\mu_{\max} - D_{\text{opt}})^2} = \frac{K_s + S_{\text{in}}}{K_s}.$$

Taking the positive square root (since $D_{\text{opt}} < \mu_{\max}$) and solving for $D_{\text{opt}}$ yields the exact optimal dilution rate and peak productivity:

$$D_{\text{opt}} = \mu_{\max}\!\left(1 - \sqrt{\frac{K_s}{K_s + S_{\text{in}}}}\right), \qquad P_{X,\max} = \mu_{\max}\,Y_{X/S}\!\left(\sqrt{K_s + S_{\text{in}}} - \sqrt{K_s}\right)^2.$$

Look at the scaling geometry of $D_{\text{opt}}$ when $K_s \ll S_{\text{in}}$ (typical of glucose chemostats, where $K_s / S_{\text{in}} \sim 10^{-2}$): $D_c / \mu_{\max} \approx 1 - K_s/S_{\text{in}} \approx 0.99$, whereas $D_{\text{opt}} / \mu_{\max} \approx 1 - \sqrt{K_s/S_{\text{in}}} \approx 0.90$. Thus the productivity peak sits steeply skewed toward washout: productivity climbs almost linearly up to $D_{\text{opt}}$, then plunges precipitously over the narrow remaining interval $(D_{\text{opt}}, D_c)$. Furthermore, differentiating $S^*(D)$ shows local sensitivity $\frac{dS^*}{dD} = \frac{\mu_{\max} K_s}{(\mu_{\max} - D)^2}$, which diverges as $D \to \mu_{\max}$, making operation too close to $D_{\text{opt}}$ fragile against pump drift or temperature fluctuations.

## 4. Quantitative Scaling and Regime Comparison

The table evaluates a synthetic chemostat ($\mu_{\max} = 0.800\text{ h}^{-1}$, $K_s = 0.100\text{ g/L}$, $S_{\text{in}} = 10.0\text{ g/L}$, $Y_{X/S}^{\text{true}} = 0.500\text{ g/g}$, $m_S = 0.040\text{ g/(g}\cdot\text{h)}$) across five hydraulic operating regimes:

| Operating Regime | $D$ ($\text{h}^{-1}$) | $S^*$ ($\text{g/L}$) | $Y_{X/S}^{\text{obs}}$ ($\text{g/g}$) | $X^*$ ($\text{g/L}$) | $P_X$ ($\text{g/(L}\cdot\text{h)}$) | Operational Behavior |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Maintenance-dominated | $0.050$ | $0.0067$ | $0.357$ | $3.57$ | $0.178$ | High carbon conversion, severe maintenance penalty |
| Moderate balanced | $0.400$ | $0.1000$ | $0.476$ | $4.71$ | $1.886$ | Wide washout safety margin ($D/D_c = 0.505$) |
| Near-optimal ($m_S = 0$ $D_{\text{opt}}$) | $0.720$ | $0.9000$ | $0.486$ | $4.43$ | $3.187$ | Peak volumetric output; $9\%$ feed wasted in effluent |
| Fragile near-washout | $0.780$ | $3.9000$ | $0.488$ | $2.97$ | $2.320$ | Massive substrate loss; tiny pump spike triggers washout |
| Washout ($D \ge D_c = 0.792$) | $0.800$ | $10.00$ | — | $0.00$ | $0.000$ | Hydraulic flushing outruns maximal cellular division |

## 5. Worked Example: Chemostat Steady State, Washout Margin, and Optimal Dilution

Consider a synthetic maintenance-free chemostat with $\mu_{\max} = 0.800\text{ h}^{-1}$, $K_s = 0.100\text{ g/L}$, $S_{\text{in}} = 10.0\text{ g/L}$, and $Y_{X/S}^{\text{obs}} = 0.460\text{ g/g}$ operated at $D = 0.500\text{ h}^{-1}$:

1. **Effluent substrate:** $S^* = \frac{0.100 \times 0.500}{0.800 - 0.500} = \frac{0.050}{0.300} = 0.1667\text{ g/L}$.
2. **Biomass and productivity:** $X^* = 0.460 \times (10.0 - 0.1667) = 4.523\text{ g/L}$, and $P_X = 0.500 \times 4.523 = 2.262\text{ g/(L}\cdot\text{h)}$.
3. **Washout ceiling:** $D_c = 0.800 \times \frac{10.0}{10.10} = 0.7921\text{ h}^{-1}$, giving an operating washout ratio $D / D_c = 0.631$.
4. **Optimal dilution rate comparison:** Evaluating the closed-form optimum gives $D_{\text{opt}} = 0.800\bigl(1 - \sqrt{0.100 / 10.10}\bigr) = 0.800(1 - 0.09950) = 0.7204\text{ h}^{-1}$, where $S^*(D_{\text{opt}}) = 0.905\text{ g/L}$ and $P_{X,\max} = 0.800 \times 0.460 \times (\sqrt{10.10} - \sqrt{0.100})^2 = 3.014\text{ g/(L}\cdot\text{h)}$. Operating at $D = 0.500\text{ h}^{-1}$ sacrifices $25\%$ of theoretical peak productivity in exchange for cutting wasted effluent substrate by $5.4\times$ and widening the washout buffer nearly fourfold.

## 6. Model Breakdown and Experimental Confounders

Real continuous bioreactors deviate systematically from the ideal Monod–Pirt chemostat under five well-characterized mechanisms:

- **Wall growth and biofilm retention:** Cells adhering to glass vessel walls, impellers, or probes are not flushed out at rate $D$; they continuously shed progeny into the bulk liquid, enabling nonzero effluent biomass even above $D_c$ and masking true planktonic $K_s$ and $\mu_{\max}$ values.
- **Substrate inhibition (Haldane kinetics):** Toxic or osmotically stressful substrates (phenol, methanol, excess ammonium) inhibit growth at high $S$, following $\mu(S) = \mu_{\max} S / (K_s + S + S^2/K_i)$. Because $\mu(S)$ becomes non-monotonic, two steady states can coexist at the same $D$, making the reactor prone to catastrophic irreversible washout following transient feed pulses.
- **Secondary nutrient or oxygen-transfer limitation:** Raising $S_{\text{in}}$ cannot scale $X^*$ indefinitely because gas–liquid oxygen transfer $\text{OTR} = k_L a (C^*_{\text{O}_2} - C_{\text{O}_2})$ hits a physical ceiling; beyond that threshold, oxygen replaces carbon as the limiting substrate, triggering overflow fermentation and sharp drops in $Y_{X/S}^{\text{obs}}$.
- **Non-constant maintenance and cell death:** At ultra-low dilution rates ($D < 0.02\text{ h}^{-1}$), microbes activate stringent-response physiology (ppGpp) that lowers true maintenance $m_S$ while simultaneously suffering nonzero cell death/lysis rates $k_d$, curving $1/Y_{X/S}^{\text{obs}}$ vs. $1/D$ plots away from a straight line.
- **Adaptive evolution during prolonged chemostat runs:** Continuous substrate limitation imposes fierce selection for higher-affinity transporters (lower $K_s$) or elevated $\mu_{\max}$; over $50\text{–}100$ generations, spontaneous mutants sweep the reactor, causing apparent kinetic parameters to drift over time.

## 7. Scope Boundaries

All chemostat kinetic parameters, maintenance coefficients, and operating regimes above are synthetic educational models. Industrial biomanufacturing scale-up, GMP facility validation, regulatory process qualification, and physical continuous cultivation of biological agents are strictly excluded from this course.
