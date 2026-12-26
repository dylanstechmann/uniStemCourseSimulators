# Observable Weisz–Prater Criterion, Apparent Activation Energy Halving & Falsified Selectivity

## Learning aims

Calculating the Thiele modulus $\phi = R_p \sqrt{k_v / D_e}$ directly requires knowing the true intrinsic rate constant $k_v$—yet in real catalyst testing, $k_v$ is the very parameter you are trying to measure! Worse still, strong intraparticle pore diffusion does not merely lower overall activity; it systematically **falsifies** every kinetic signature an experimentalist extracts from reactor outlet data: halving the apparent Arrhenius activation energy, shifting apparent reaction orders toward unity, and eroding desired intermediate selectivity in consecutive catalytic networks. This module derives the observable **Weisz–Prater criterion ($C_{\mathrm{WP}} = \eta\phi^2$)** requiring only measured reaction rates, evaluates internal pellet non-isothermality via the **Prater temperature number ($\beta_P$)**, proves the exact **apparent activation energy halving** and **apparent order shift** laws under strong pore diffusion, and derives Wheeler's analytical consecutive selectivity erosion equation for $A \to B \to C$ catalytic networks.

## Eliminating unobservable kinetics: the Weisz–Prater diagnostic

Weisz and Prater (1954) noticed that multiplying the squared Thiele modulus $\phi^2 = R_p^2 k_v / D_e$ by the effectiveness factor $\eta = (-r_{v,\mathrm{obs}}) / (k_v C_{As})$ cancels the unknown intrinsic rate constant $k_v$ completely:

$$
C_{\mathrm{WP}} = \eta\,\phi^2 = \frac{(-r_{v,\mathrm{obs}})\,R_p^2}{D_e\,C_{As}} = \frac{(-r_{\mathrm{obs}})\,\rho_p\,R_p^2}{D_e\,C_{As}}.
$$

Every single quantity on the right-hand side—observed mass-specific rate $(-r_{\mathrm{obs}})$, pellet density $\rho_p$, pellet radius $R_p$, effective pore diffusivity $D_e$, and surface concentration $C_{As}$—is either directly measurable or estimable without prior knowledge of intrinsic kinetics! Substituting $\eta(\phi)$ reveals a monotonic one-to-one mapping between $C_{\mathrm{WP}}$ and transport limitation:
- **$C_{\mathrm{WP}} \ll 1$ (specifically $C_{\mathrm{WP}} \le 0.3$ for first-order spherical pellets, where $\phi \approx 0.56$ and $\eta > 0.98$):** Intraparticle concentration gradients are negligible; the measured rate reflects true intrinsic kinetics within $2\%$.
- **$C_{\mathrm{WP}} \approx 1$ to $6$:** Intermediate transition regime where both pore diffusion and surface reaction influence observed behavior.
- **$C_{\mathrm{WP}} \gg 1$ (specifically $C_{\mathrm{WP}} \ge 6$):** Strong intraparticle pore-diffusion limitation ($\eta \to 3/\phi = 9/C_{\mathrm{WP}}$ for large $C_{\mathrm{WP}}$); measured kinetics are heavily disguised!

Notice the practical leverage of pellet radius: because $C_{\mathrm{WP}} \propto R_p^2$, grinding $2.0\ \mathrm{mm}$ pellets down to $0.25\ \mathrm{mm}$ ($8\times$ smaller radius) slashes $C_{\mathrm{WP}}$ by $64\times$, moving a severely diffusion-disguised catalyst cleanly into the intrinsic kinetic regime!

## Derivation: Prater internal heating, falsified Arrhenius kinetics, and Wheeler selectivity erosion

### 1. Intraparticle thermal coupling and the Prater number $\beta_P$

Inside a porous pellet of effective thermal conductivity $\lambda_e$, steady-state molar diffusion and Fourier heat conduction share identical spherical divergence operators driven by the same local reaction rate $(-r_v)$:

$$
D_e \nabla^2 C_A = (-r_v), \qquad -\lambda_e \nabla^2 T = (-\Delta H_{\mathrm{rxn}})\,(-r_v).
$$

Eliminating $(-r_v)$ gives $\nabla^2 [\lambda_e T + (-\Delta H_{\mathrm{rxn}}) D_e C_A] = 0$. Because both $C_A$ and $T$ satisfy zero-flux symmetry at $r = 0$ and uniform Dirichlet boundary values $(C_{As}, T_s)$ at $r = R_p$, the harmonic invariant holds identically at *every* interior point—regardless of reaction order, LHHW non-linearity, or pellet shape! This is **Prater's exact theorem**:

$$
T(r) - T_s = \frac{(-\Delta H_{\mathrm{rxn}})\,D_e}{\lambda_e}\,\left[C_{As} - C_A(r)\right].
$$

Setting $C_A(0) \to 0$ bounds the maximum possible intraparticle core temperature rise $\Delta T_{\max}$ and defines the dimensionless **Prater number** $\beta_P$:

$$
\Delta T_{\max} = \frac{(-\Delta H_{\mathrm{rxn}})\,D_e\,C_{As}}{\lambda_e}, \qquad \beta_P = \frac{\Delta T_{\max}}{T_s} = \frac{(-\Delta H_{\mathrm{rxn}})\,D_e\,C_{As}}{\lambda_e\,T_s}.
$$

Paired with the dimensionless Arrhenius number $\gamma_A = E_a / (R_g T_s)$, the product $\gamma_A \beta_P$ governs non-isothermal effectiveness: for exothermic reactions ($\beta_P > 0$) with large $\gamma_A \beta_P$, hot pellet cores can accelerate local rates faster than reactant depletion slows them, producing **super-unity effectiveness factors ($\eta > 1$)** and even **multiple steady states within a single catalyst pellet**! Conversely, endothermic reactions ($\beta_P < 0$) cool the pellet core and depress $\eta$ below the isothermal curve.

### 2. Falsified apparent activation energy and apparent reaction order

Consider an $n$-th order irreversible reaction ($-r_v = k_v C_A^n$) in the strong isothermal intraparticle diffusion limit ($\phi_n \gg 1$), where Aris and Bischoff showed the exact generalized effectiveness factor approaches:

$$
\eta \approx \frac{3}{\phi_n}, \qquad \phi_n = R_p \sqrt{\frac{n + 1}{2}\,\frac{k_v\,C_{As}^{n-1}}{D_e}}.
$$

Substituting $\eta$ into the observed volumetric reaction rate $r_{\mathrm{obs}} = \eta\,k_v\,C_{As}^n$ yields:

$$
r_{\mathrm{obs}} = \frac{3}{R_p}\sqrt{\frac{2}{n + 1}\,k_v\,D_e}\,C_{As}^{(n+1)/2}.
$$

Read off both kinetic falsifications directly by inspection!
1. **Falsified apparent reaction order:**
   $$
   n_{\mathrm{app}} = \frac{n + 1}{2}.
   $$
   A true second-order reaction ($n = 2$) masquerades as $1.5$-order; a true zero-order reaction ($n = 0$) masquerades as $0.5$-order; only a first-order reaction ($n = 1$) preserves $n_{\mathrm{app}} = 1$.
2. **Falsified apparent activation energy:** Writing $k_v \propto \exp(-E_{\mathrm{true}}/(R_g T))$ and weak pore-diffusivity temperature dependence $D_e \propto \exp(-E_D/(R_g T))$ (where $E_D \approx 2$ to $8\ \mathrm{kJ/mol}$), the square root $\sqrt{k_v D_e}$ halves the exponential barrier:
   $$
   E_{\mathrm{app}} = -R_g \frac{d\ln r_{\mathrm{obs}}}{d(1/T)} = \frac{E_{\mathrm{true}} + E_D}{2} \approx \frac{E_{\mathrm{true}}}{2}.
   $$

Therefore, plotting $\ln(r_{\mathrm{obs}})$ versus $1/T$ across increasing temperatures produces a classic **concave-down Arrhenius bend**: steep slope $-E_{\mathrm{true}}/R_g$ at low temperature (intrinsic kinetics), bending cleanly to half-slope $-E_{\mathrm{true}}/(2 R_g)$ at intermediate temperature (strong intraparticle diffusion), and flattening further near zero slope at high temperature (external gas-film mass transfer)! Mistaking that downward bend for a reversible mechanism change is one of the most frequent errors in catalytic kinetics.

### 3. Wheeler selectivity erosion in consecutive networks ($A \xrightarrow{k_1} B \xrightarrow{k_2} C$)

Why does pore diffusion hurt desired intermediate selectivity so badly in consecutive reactions $A \xrightarrow{k_1} B \xrightarrow{k_2} C$ (with intrinsic selectivity parameter $s = k_1 / k_2 > 1$)? Because intermediate product $B$ formed deep inside a pore cannot escape instantly into the bulk fluid—it must diffuse back outward through active catalyst walls, giving step 2 ($B \to C$) extra residence time to over-react $B$ into undesired byproduct $C$!

- **Intrinsic kinetics-controlled peak yield of $B$ (plug flow, zero $C_{B0}$):** Integrating $dC_B/dC_A = -1 + C_B/(s C_A)$ gives $C_B/C_{A0} = \frac{s}{s - 1}(x^{1/s} - x)$ where $x = C_A / C_{A0}$, peaking at
  $$
  Y_{B,\max}^{\mathrm{int}} = s^{1/(1 - s)}.
  $$
- **Strong intraparticle diffusion limit (Wheeler, 1951; equal $D_{e,A} = D_{e,B}$ and $\phi_1, \phi_2 \gg 1$):** Solving the coupled spherical diffusion equations for $A$ and $B$ collapses the net boundary flux selectivity to
  $$
  -\frac{dC_B}{dC_A} = \frac{\sqrt{s}}{1 + \sqrt{s}} - \frac{1}{\sqrt{s}}\,\frac{C_B}{C_A}.
  $$
  Notice TWO simultaneous penalties: even at zero conversion ($C_B = 0$), initial instantaneous selectivity falls from $100\%$ to $\frac{\sqrt{s}}{1 + \sqrt{s}}$ (some $B$ degrades to $C$ before ever leaving its first pore!), AND the destruction ratio worsens from $1/s$ to $1/\sqrt{s}$! Integrating yields the exact diffusion-limited maximum yield of $B$:
  $$
  Y_{B,\max}^{\mathrm{diff}} = \frac{\sqrt{s}}{1 + \sqrt{s}}\,\left(\sqrt{s}\right)^{1/(1 - \sqrt{s})}.
  $$

## Fully worked example

Evaluate intraparticle transport disguise on a synthetic benign porous catalyst pellet ($\rho_p = 1400\ \mathrm{kg/m^3}$, $R_p = 2.00\ \mathrm{mm} = 0.00200\ \mathrm{m}$, $D_e = 5.00 \times 10^{-7}\ \mathrm{m^2/s}$, $\lambda_e = 0.240\ \mathrm{W/(m\cdot K)}$) operating at $C_{As} = 10.0\ \mathrm{mol/m^3}$ with observed rate $(-r_{\mathrm{obs}}) = 0.0250\ \mathrm{mol/(kg_{cat}\cdot s)}$.

1. **Observable Weisz–Prater diagnostic (whole vs. crushed pellets):**
   - For $2.00\ \mathrm{mm}$ whole pellets:
     $$
     C_{\mathrm{WP}} = \frac{(-r_{\mathrm{obs}})\,\rho_p\,R_p^2}{D_e\,C_{As}} = \frac{0.0250 \times 1400 \times (0.00200)^2}{(5.00 \times 10^{-7}) \times 10.0} = \frac{1.40 \times 10^{-4}}{5.00 \times 10^{-6}} = 28.00 \gg 1.
     $$
     The whole pellets sit deep in strong intraparticle pore-diffusion control!
   - Grinding to $R_p = 0.250\ \mathrm{mm}$ ($2.50 \times 10^{-4}\ \mathrm{m}$, $8\times$ smaller radius) at comparable rate scales $C_{\mathrm{WP}}$ by $(1/8)^2 = 1/64$:
     $$
     C_{\mathrm{WP,crushed}} = \frac{28.00}{64} = 0.4375 < 1,
     $$
     bringing the catalyst close to intrinsic kinetic control (and verifying via an additional crush test whether $(-r_{\mathrm{obs}})$ stops rising!).

2. **Falsified activation energy and Arrhenius bend:**
   Suppose the true intrinsic surface activation barrier is $E_{\mathrm{true}} = 110.0\ \mathrm{kJ/mol}$ and effective pore diffusivity carries temperature activation $E_D = 6.0\ \mathrm{kJ/mol}$. Under strong diffusion ($C_{\mathrm{WP}} = 28.0$), the measured Arrhenius slope collapses to
   $$
   E_{\mathrm{app}} = \frac{110.0 + 6.0}{2} = 58.0\ \mathrm{kJ/mol}.
   $$
   Similarly, if an experimentalist records $E_{\mathrm{app}} = 104.0\ \mathrm{kJ/mol}$ at low temperature and $54.0\ \mathrm{kJ/mol}$ at high temperature (ratio $54.0 / 104.0 = 0.519$), that near-halving immediately flags the onset of intraparticle pore diffusion rather than a new surface mechanism.

3. **Maximum intraparticle core temperature rise via Prater's theorem:**
   For a moderately exothermic benign catalytic reaction with $(-\Delta H_{\mathrm{rxn}}) = 80.0\ \mathrm{kJ/mol}$, $D_e = 6.00 \times 10^{-7}\ \mathrm{m^2/s}$, $C_{As} = 15.0\ \mathrm{mol/m^3}$, and pellet thermal conductivity $\lambda_e = 0.240\ \mathrm{W/(m\cdot K)}$:
   $$
   \Delta T_{\max} = \frac{(-\Delta H_{\mathrm{rxn}})\,D_e\,C_{As}}{\lambda_e} = \frac{80{,}000 \times (6.00 \times 10^{-7}) \times 15.0}{0.240} = \frac{0.720}{0.240} = 3.00\ \mathrm{K}.
   $$
   Here the pellet interior remains nearly isothermal ($\Delta T_{\max} = 3.0\ \mathrm{K}$)—confirming the classic catalysis rule of thumb that external gas-film heating ($\Delta T_{\mathrm{ext}}$, Module 3) usually exceeds intraparticle solid conduction gradients ($\Delta T_{\max}$) because porous ceramic solids conduct heat far better than stagnant gas films!

4. **Wheeler consecutive selectivity loss ($s = k_1 / k_2 = 16.0$):**
   - Intrinsic kinetics-controlled maximum yield of intermediate $B$:
     $$
     Y_{B,\max}^{\mathrm{int}} = 16.0^{-1/15} = 0.8312\ (83.12\%).
     $$
   - Under strong intraparticle diffusion ($\sqrt{s} = 4.00$):
     $$
     Y_{B,\max}^{\mathrm{diff}} = \frac{4.00}{5.00} \times 4.00^{-1/3} = 0.8000 \times 0.6300 = 0.5040\ (50.40\%).
     $$
   Pore diffusion slashes achievable intermediate yield by $32.7$ percentage points—motivating thin **eggshell catalysts** (depositing active metal strictly within the outer $100$–$300\ \mathrm{\mu m}$ rim of millimeter pellets!) to preserve both low Ergun pressure drop and high intermediate selectivity!

## Regimes, assumptions, and non-operational scope boundaries

Applying $C_{\mathrm{WP}}$ strictly requires an accurate estimate of $D_e$; overestimating tortuosity or ignoring Knudsen restriction in narrow mesopores can hide diffusion disguise by a factor of $3$ to $5$. Therefore, definitive experimental proof of transport-free kinetics pairs Weisz–Prater calculations with the **Madon–Boudart / Koros–Nowak test** (varying active-site concentration at fixed pellet size and verifying that observed rate scales strictly linearly with site loading rather than as its square root—examined in depth in Module 17!). Furthermore, Wheeler's consecutive yield equation assumes equal effective diffusivities for $A$ and $B$ and isothermal pores; in shape-selective zeolites where bulky byproducts diffuse much more slowly than linear products ($D_{e,B} \gg D_{e,C}$), *product shape selectivity* can actually reverse Wheeler's penalty and boost selectivity dramatically. All synthetic kinetics and diagnostics in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational tools (`unreviewed`, `formative-only`) conferring **no industrial catalyst certification, chemical manufacturing recipe, plant operating approval, PE stamp, academic credit, or HR credentialing**.
