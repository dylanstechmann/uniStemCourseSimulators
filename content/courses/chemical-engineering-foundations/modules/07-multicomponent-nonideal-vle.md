# Multicomponent and nonideal vapor–liquid equilibrium

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $C$ with synthetic Margules parameters and no real mixture property database or column design claims.

## 1. Beyond Constant-$K$ Flashes: Iso-Fugacity Equilibrium

Constant synthetic $K$ values illustrate material-balance closure in a single binary flash, yet real vapor–liquid mixtures exhibit strong composition, temperature, and pressure dependence—including nonideal volatility inversions, azeotropes, and liquid–liquid phase splitting. Phase equilibrium at uniform temperature $T$ and pressure $P$ requires equal component chemical potentials across coexisting vapor ($V$) and liquid ($L$) phases, expressed equivalently through **iso-fugacity**:

$$\hat{f}_i^{V}(T, P, \mathbf{y}) = \hat{f}_i^{L}(T, P, \mathbf{x}), \qquad i = 1, 2, \dots, C.$$

Writing vapor fugacity via the vapor fugacity coefficient $\hat{\phi}_i^V$ ($\hat{f}_i^V = y_i \hat{\phi}_i^V P$) and liquid fugacity via the Lewis–Randall activity coefficient $\gamma_i$ ($\hat{f}_i^L = x_i \gamma_i \phi_i^{\text{sat}} P_i^{\text{sat}}(T)\,\mathrm{Poy}_i$), where $\mathrm{Poy}_i = \exp\!\left[\int_{P_i^{\text{sat}}}^{P} \frac{v_i^L}{R_g T}\,\mathrm{d}P'\right]$ is the Poynting liquid-compression correction, produces the rigorous gamma–phi formulation:

$$y_i\,\hat{\phi}_i^{V}\,P = x_i\,\gamma_i\,\phi_i^{\text{sat}}\,P_i^{\text{sat}}(T)\,\mathrm{Poy}_i.$$

At low-to-moderate pressures where the vapor behaves nearly as an ideal gas ($\hat{\phi}_i^V \approx \phi_i^{\text{sat}} \approx 1$) and the Poynting factor stays close to unity ($\mathrm{Poy}_i \approx 1$), this reduces to **modified Raoult's law**:

$$y_i P = x_i\,\gamma_i\,P_i^{\text{sat}}(T), \qquad K_i = \frac{y_i}{x_i} = \frac{\gamma_i\,P_i^{\text{sat}}(T)}{P}.$$

Setting $\gamma_i = 1$ recovers ideal Raoult's law. Positive deviations ($\gamma_i > 1$) reflect unfavorable unlike-molecule interactions raising escaping tendency; negative deviations ($\gamma_i < 1$) reflect favorable unlike-molecule attraction depressing vapor pressure below ideality.

## 2. First-Principles Derivation

### A. Excess Gibbs Energy, Two-Suffix Margules, and Gibbs–Duhem Proof

Activity coefficients cannot be chosen independently as arbitrary functions of composition: they must derive from a single molar **excess Gibbs energy** function $g^E(T, P, \mathbf{x}) = R_g T \sum_i x_i \ln\gamma_i$ via partial molar differentiation:

$$\ln\gamma_i = \left[\frac{\partial\!\left(n\,g^E / R_g T\right)}{\partial n_i}\right]_{T, P, n_{j \ne i}}.$$

For a binary mixture of generic species $A$ and $B$ ($n = n_A + n_B$, $x_A = n_A/n$, $x_B = n_B/n$), the simplest symmetric excess-energy polynomial is the **two-suffix Margules (regular-solution) model**:

$$\frac{g^E}{R_g T} = A_{AB}\,x_A x_B \implies \frac{n\,g^E}{R_g T} = A_{AB}\,\frac{n_A n_B}{n_A + n_B},$$

where $A_{AB}(T)$ is a dimensionless interaction parameter. Differentiating with respect to $n_A$ at fixed $n_B$:

$$\ln\gamma_A = A_{AB}\,\frac{n_B(n_A + n_B) - n_A n_B}{(n_A + n_B)^2} = A_{AB}\left(\frac{n_B}{n_A + n_B}\right)^2 = A_{AB}\,x_B^2,$$

and by symmetry $\ln\gamma_B = A_{AB}\,x_A^2$. Two boundary identities follow immediately: as $x_A \to 1$ ($x_B \to 0$), $\gamma_A \to 1$ (Raoult pure-component reference); as $x_A \to 0$ ($x_B \to 1$), $\gamma_A \to \gamma_A^\infty = \exp(A_{AB})$ (infinite-dilution Henry limit). Swapping $x_B^2$ for $x_A^2$ inverts both physical limits.

Checking the isothermal–isobaric **Gibbs–Duhem consistency identity** confirms exact thermodynamic admissibility:

$$x_A\,\frac{\mathrm{d}\ln\gamma_A}{\mathrm{d}x_A} + x_B\,\frac{\mathrm{d}\ln\gamma_B}{\mathrm{d}x_A} = x_A\left(-2 A_{AB} x_B\right) + x_B\left(2 A_{AB} x_A\right) = 0.$$

### B. Bubble-Point, Dew-Point, and Two-Phase Envelope Bounds

At an isothermal **bubble point** (known liquid $\mathbf{x}$, first vapor bubble forming), enforcing $\sum_{i=1}^C y_i = 1$ in modified Raoult's law gives an explicit pressure sum:

$$P_{\text{bub}}(T, \mathbf{x}) = \sum_{i=1}^{C} x_i\,\gamma_i(\mathbf{x})\,P_i^{\text{sat}}(T), \qquad y_i = \frac{x_i\,\gamma_i\,P_i^{\text{sat}}(T)}{P_{\text{bub}}}.$$

At an isothermal **dew point** (known vapor $\mathbf{y}$, first liquid droplet forming), enforcing $\sum_{i=1}^C x_i = 1$ yields the weighted harmonic mean:

$$P_{\text{dew}}(T, \mathbf{y}) = \left[\sum_{i=1}^{C} \frac{y_i}{\gamma_i(\mathbf{x})\,P_i^{\text{sat}}(T)}\right]^{-1}.$$

Because $\gamma_i(\mathbf{x})$ depends on the unknown liquid droplet composition $\mathbf{x}$, a general nonideal dew-point calculation requires fixed-point iteration on $\mathbf{x}$ until $\sum x_i = 1$ converges; in the ideal-liquid limit ($\gamma_i = 1$), $P_{\text{dew}} = \left[\sum y_i / P_i^{\text{sat}}\right]^{-1}$ is closed-form. For any binary mixture at fixed $T$ without an azeotrope, the two-phase envelope sits strictly inside $P_{\text{dew}} < P < P_{\text{bub}}$: pressures above $P_{\text{bub}}$ are subcooled liquid and pressures below $P_{\text{dew}}$ are superheated vapor.

### C. Exact Margules Azeotrope Criterion and Liquid–Liquid Spinodal Instability

Relative volatility under modified Raoult's law is

$$\alpha_{AB} = \frac{K_A}{K_B} = \frac{\gamma_A\,P_A^{\text{sat}}(T)}{\gamma_B\,P_B^{\text{sat}}(T)}.$$

An **azeotrope** occurs at an interior composition $x_A^{\text{az}} \in (0, 1)$ where vapor and liquid compositions match ($y_A = x_A$, $y_B = x_B$), forcing $K_A = K_B = 1$ and $\alpha_{AB} = 1$. Taking the natural logarithm of $\alpha_{AB} = 1$ with symmetric two-suffix Margules ($\ln\gamma_A - \ln\gamma_B = A_{AB}(x_B^2 - x_A^2) = A_{AB}(1 - 2 x_A)$):

$$A_{AB}\,(1 - 2 x_A^{\text{az}}) + \ln\left(\frac{P_A^{\text{sat}}}{P_B^{\text{sat}}}\right) = 0 \implies x_A^{\text{az}} = \frac{1}{2}\left[1 + \frac{1}{A_{AB}}\ln\!\left(\frac{P_A^{\text{sat}}}{P_B^{\text{sat}}}\right)\right].$$

Demanding $0 < x_A^{\text{az}} < 1$ proves the exact **azeotrope existence threshold**:

$$|A_{AB}| > \left|\ln\!\left(\frac{P_A^{\text{sat}}}{P_B^{\text{sat}}}\right)\right|.$$

Positive $A_{AB}$ above this threshold produces a **maximum-pressure (minimum-boiling)** azeotrope ($P_{\text{az}} > \max(P_A^{\text{sat}}, P_B^{\text{sat}})$); negative $A_{AB}$ below $-\left|\ln(P_A^{\text{sat}}/P_B^{\text{sat}})\right|$ produces a **minimum-pressure (maximum-boiling)** azeotrope.

Finally, testing mechanical–diffusional liquid stability requires convexity of the total molar Gibbs energy of mixing $\Delta g_{\text{mix}}/(R_g T) = x_A\ln x_A + x_B\ln x_B + A_{AB} x_A x_B$:

$$\frac{\partial^2 (\Delta g_{\text{mix}} / R_g T)}{\partial x_A^2} = \frac{1}{x_A(1 - x_A)} - 2 A_{AB} \ge 0 \implies A_{AB} \le \frac{1}{2 x_A(1 - x_A)}.$$

Minimizing the right-hand side at equimolar $x_A = 0.5$ proves the exact **spinodal instability limit** $A_{AB,\text{crit}} = 2$: whenever $A_{AB} > 2$, a single homogeneous liquid phase becomes thermodynamically unstable and splits into two immiscible liquid phases (VLLE)!

## 3. Quantitative Scaling and Regime Comparison

| Nonideal VLE Regime | Dimensionless Parameter Criterion | Phase-Envelope Topology | Separation Implication | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Ideal Raoult mixture | $A_{AB} = 0$ ($\gamma_i = 1$) | Linear $P_{\text{bub}}(x_A)$; monotonic $\alpha_{AB} = P_A^{\text{sat}}/P_B^{\text{sat}}$ | No azeotrope; arbitrary purity possible in stages | Assuming $\gamma_i = 1$ for polar or dissimilar mixtures |
| Moderate nonideality (no azeotrope) | $0 < |A_{AB}| \le \left|\ln(P_A^{\text{sat}}/P_B^{\text{sat}})\right|$ | Curved $P_{\text{bub}}(x_A)$; $\alpha_{AB} \ne 1$ everywhere | Simple distillation remains feasible; $\alpha_{AB}$ varies with $x_A$ | Treating $\alpha_{AB}$ as constant across column ends |
| Single-liquid azeotrope | $\left|\ln(P_A^{\text{sat}}/P_B^{\text{sat}})\right| < A_{AB} < 2$ (or $A_{AB} < -\left|\ln(\dots)\right|$) | Extremum in $P_{\text{bub}}$ at $x_A^{\text{az}}$ where $\alpha_{AB} = 1$ | Simple distillation cannot cross $x_A^{\text{az}}$ | Designing simple column across $x_A^{\text{az}}$; sign error in $x_A^{\text{az}}$ |
| Liquid–liquid immiscibility (VLLE) | $A_{AB} > 2$ (symmetric Margules) | $\partial^2 g / \partial x_A^2 < 0$ inside spinodal; two liquid phases | Three-phase heteroazeotrope / decanting behavior | Running single-liquid VLE flash inside miscibility gap |
| High-pressure nonideal vapor | $P / P_c \gtrsim 0.1$ or association | $\hat{\phi}_i^V \ne 1$, $\mathrm{Poy}_i \ne 1$ | Requires cubic EOS ($\phi\text{–}\phi$) or full $\gamma\text{–}\phi$ | Applying low-pressure modified Raoult near critical point |

## 4. Worked Examples

### Example A: Margules Activity Coefficient, Bubble Pressure, and Dew Pressure

1. **Activity coefficient:** With $x_A = 0.40$ ($x_B = 0.60$) and symmetric $A_{AB} = 1.25$,
   $$\ln\gamma_A = 1.25 \times (0.60)^2 = 0.45 \implies \gamma_A = e^{0.45} \approx 1.568312.$$
2. **Nonideal bubble pressure:** With $x_A = 0.40$, $x_B = 0.60$, declared $\gamma_A = 1.50$, $\gamma_B = 1.20$, $P_A^{\text{sat}} = 120\text{ kPa}$, and $P_B^{\text{sat}} = 50\text{ kPa}$,
   $$P_{\text{bub}} = 0.40(1.50)(120) + 0.60(1.20)(50) = 72 + 36 = 108\text{ kPa}, \qquad y_A = \frac{72}{108} \approx 0.666667.$$
   Ideal Raoult would falsely report $0.40(120) + 0.60(50) = 78\text{ kPa}$ ($27.8\%$ too low).
3. **Ideal-liquid dew pressure:** With $y_A = 0.60$, $y_B = 0.40$, $P_A^{\text{sat}} = 150\text{ kPa}$, and $P_B^{\text{sat}} = 50\text{ kPa}$ ($\gamma_i = 1$),
   $$P_{\text{dew}} = \left(\frac{0.60}{150} + \frac{0.40}{50}\right)^{-1} = \left(0.004 + 0.008\right)^{-1} = \frac{1}{0.012} \approx 83.3333\text{ kPa}.$$

### Example B: Exact Margules Azeotrope Composition

Consider a synthetic binary system at fixed $T$ with $A_{AB} = 1.60$, $P_A^{\text{sat}} = 120\text{ kPa}$, and $P_B^{\text{sat}} = 80\text{ kPa}$. First verify both thermodynamic domain bounds: $\ln(120/80) = \ln(1.5) \approx 0.405465 < 1.60$ (so an interior azeotrope exists) and $A_{AB} = 1.60 < 2$ (so the liquid remains single-phase). Solving directly:

$$x_A^{\text{az}} = \frac{1}{2}\left[1 + \frac{\ln(120 / 80)}{1.60}\right] = \frac{1}{2}\left(1 + \frac{0.405465}{1.60}\right) = 0.50 \times 1.253416 \approx 0.626708.$$

Cross-checking confirms $\gamma_A = \exp(1.60 \times 0.373292^2) = 1.24976$ and $\gamma_B = \exp(1.60 \times 0.626708^2) = 1.87464$, giving $\gamma_A P_A^{\text{sat}} = 149.97\text{ kPa} = \gamma_B P_B^{\text{sat}}$ ($\alpha_{AB} = 1.0000$!). Flipping the sign inside the brackets yields $0.373292$, where $\alpha_{AB} = 2.25 \ne 1$.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Modified Raoult and two-suffix Margules models fail under five physical confounders:
1. **Asymmetric mixtures ($A_{AB} \ne A_{BA}$):** Molecules of different sizes or polarities produce skewed excess Gibbs curves that require asymmetric models (three-suffix Margules, Wilson, NRTL, or UNIQUAC).
2. **Temperature dependence of $A_{AB}(T)$:** Treating an isothermal $A_{AB}$ constant across a wide boiling-temperature column omits excess enthalpy $h^E = -R_g T^2 \frac{\partial(g^E / R_g T)}{\partial T}$ and mispredicts bubble temperatures.
3. **Unchecked liquid–liquid splitting ($A_{AB} > 2$):** Running a two-phase VLE flash without tangent-plane stability analysis produces an unstable single liquid instead of three-phase VLLE.
4. **High-pressure vapor nonideality and supercritical components:** Near critical pressures, vapor-phase fugacity coefficients $\hat{\phi}_i^V$ depart strongly from unity and supercritical species lack a finite $P_i^{\text{sat}}(T)$.
5. **Electrolytes and associating vapors:** Ionic dissociation and vapor-phase dimerization violate both ideal-gas vapor assumptions and simple neutral-species excess Gibbs polynomials.

This original reading is part of an explicitly partial university-level survey. It is unreviewed and formative-only. Every process, stream, property and observation is synthetic and fictional; generic labels A, B, C and S do not identify real chemicals. Worked precision supports reproducible arithmetic, not laboratory accuracy. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
