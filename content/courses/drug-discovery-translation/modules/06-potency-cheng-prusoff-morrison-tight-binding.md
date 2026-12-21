# Potency, Cheng–Prusoff Relationships, and Tight-Binding Morrison Kinetics

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Assay-Dependent $\text{IC}_{50}$ vs. Intrinsic $K_i$

Half-maximal inhibitory concentration ($\text{IC}_{50}$) is an empirical, assay-specific observable whose numerical value shifts with substrate concentration $[S]$, enzyme concentration $[E]_T$, and inhibition modality. Comparing raw $\text{IC}_{50}$ values across two laboratories—or across biochemical versus cellular assays operating at different endogenous substrate concentrations (for instance, biochemical kinase screening at $[S] = K_m = 10\text{ }\mu\text{M}$ ATP versus intracellular ATP near $1\text{–}5\text{ mM}$)—creates severe ranking distortions unless $\text{IC}_{50}$ is deconvolved into an intrinsic thermodynamic dissociation constant $K_i$.

Because potency spans many orders of magnitude during medicinal chemistry optimization, SAR tracking converts molar $\text{IC}_{50}$, $\text{EC}_{50}$, or $K_i$ onto a logarithmic scale:

$$p\text{IC}_{50} = -\log_{10}\!\left(\frac{\text{IC}_{50}}{1\text{ M}}\right) = 9 - \log_{10}(\text{IC}_{50,\text{nM}}), \qquad pK_i = 9 - \log_{10}(K_{i,\text{nM}}).$$

Every $+1.0$ unit increase in $pK_i$ represents a $10$-fold increase in intrinsic affinity ($-5.708\text{ kJ/mol}$ or $-1.364\text{ kcal/mol}$ in $\Delta G^\circ$ at $298.15\text{ K}$).

## 2. First-Principles Derivation: Generalized Cheng–Prusoff, Morrison Tight-Binding Floor, and Receptor-Reserve Schild Analysis

### 2.1 Generalized Cheng–Prusoff Derivation Across Inhibition Modalities

Consider an enzyme $E$ obeying rapid-equilibrium Michaelis–Menten kinetics with substrate $S$ (dissociation/Michaelis constant $K_m$, catalytic turnover $k_{\text{cat}}$) in the presence of a reversible mixed inhibitor $I$ that binds free enzyme $E$ with dissociation constant $K_i = [E][I]/[EI]$ and binds the Michaelis complex $ES$ with dissociation constant $K_i' = [ES][I]/[ESI]$. Under the free-ligand regime ($[E]_T \ll K_i, K_i'$, so $[I]_{\text{free}} \approx [I]_T = [I]$), total enzyme mass balance is

$$[E]_T = [E] + [ES] + [EI] + [ESI] = [E]\left(1 + \frac{[I]}{K_i}\right) + [ES]\left(1 + \frac{[I]}{K_i'}\right).$$

Substituting $[E] = \frac{K_m}{[S]}[ES]$ yields the catalytically active fraction $[ES]/[E]_T$ and inhibited reaction velocity $v_i = k_{\text{cat}}[ES]$:

$$v_i = \frac{V_{\max}\,[S]}{K_m\left(1 + \dfrac{[I]}{K_i}\right) + [S]\left(1 + \dfrac{[I]}{K_i'}\right)}, \qquad v_0 = \frac{V_{\max}\,[S]}{K_m + [S]}.$$

Taking the fractional velocity ratio $v_i / v_0$ and setting $v_i / v_0 = 1/2$ at $[I] = \text{IC}_{50}$ gives

$$\frac{1}{2} = \frac{K_m + [S]}{K_m + [S] + \text{IC}_{50}\left(\dfrac{K_m}{K_i} + \dfrac{[S]}{K_i'}\right)} \implies \text{IC}_{50}\left(\frac{K_m}{K_i} + \frac{[S]}{K_i'}\right) = K_m + [S].$$

Solving for $\text{IC}_{50}$ produces the exact **generalized Cheng–Prusoff equation**:

$$\text{IC}_{50} = \frac{K_m + [S]}{\dfrac{K_m}{K_i} + \dfrac{[S]}{K_i'}} = \frac{1 + [S]/K_m}{\dfrac{1}{K_i} + \dfrac{[S]/K_m}{K_i'}}.$$

Three canonical limiting modalities emerge immediately:
1. **Pure competitive inhibition ($K_i' \to \infty$, binds free $E$ only):**
   $$\text{IC}_{50} = K_i\!\left(1 + \frac{[S]}{K_m}\right), \qquad K_i = \frac{\text{IC}_{50}}{1 + [S]/K_m}.$$
   Screening at $[S] = K_m$ gives $\text{IC}_{50} = 2 K_i$, whereas raising $[S] = 10 K_m$ shifts $\text{IC}_{50} = 11 K_i$.
2. **Pure uncompetitive inhibition ($K_i \to \infty$, binds $ES$ only):**
   $$\text{IC}_{50} = K_i'\!\left(1 + \frac{K_m}{[S]}\right).$$
   Notice the inverted $[S]$-dependence: raising substrate concentration makes uncompetitive inhibitors *more* potent (lower $\text{IC}_{50}$), whereas competitive inhibitors become *less* potent!
3. **Pure noncompetitive inhibition ($K_i' = K_i$, equal affinity for $E$ and $ES$):**
   $$\text{IC}_{50} = K_i,$$
   strictly invariant to $[S]/K_m$. Profiling $\text{IC}_{50}$ across $0.2\,K_m \le [S] \le 10\,K_m$ cleanly diagnoses the inhibition mechanism.

### 2.2 Exact Mass-Balance Derivation of the Morrison Tight-Binding Equation and Assay Floor

When lead optimization drives apparent affinity $K_i^{\text{app}}$ down toward or below total active enzyme concentration $[E]_T$ ($[E]_T / K_i^{\text{app}} \gtrsim 0.1$), enzyme-bound inhibitor $[EI]_{\text{tot}}$ depletes free inhibitor significantly, violating $[I]_{\text{free}} \approx [I]_T$. Define the apparent inhibition constant combining substrate competition—for competitive inhibition, $K_i^{\text{app}} = K_i(1 + [S]/K_m)$—and let $X = [EI]_{\text{tot}}$ denote total inhibited enzyme concentration. Mass conservation requires

$$[E]_{\text{active}} = [E]_T - X, \qquad [I]_{\text{free}} = [I]_T - X, \qquad K_i^{\text{app}} = \frac{([E]_T - X)([I]_T - X)}{X}.$$

Expanding into standard quadratic form gives $X^2 - ([E]_T + [I]_T + K_i^{\text{app}})\,X + [E]_T\,[I]_T = 0$. Selecting the physical root satisfying $0 \le X \le \min([E]_T, [I]_T)$ and setting $v_i / v_0 = 1 - X / [E]_T$ yields the exact **Morrison tight-binding equation**:

$$\frac{v_i}{v_0} = 1 - \frac{([E]_T + [I]_T + K_i^{\text{app}}) - \sqrt{([E]_T + [I]_T + K_i^{\text{app}})^2 - 4\,[E]_T\,[I]_T}}{2\,[E]_T}.$$

Remarkably, we do not even need the quadratic root to evaluate $\text{IC}_{50}$! At exactly $50\%$ inhibition ($v_i / v_0 = 1/2$), half of the active enzyme sites are bound ($X = [E]_T / 2$) and half remain free ($[E]_{\text{active}} = [E]_T / 2$). Plugging these straight into $K_i^{\text{app}} = ([E]_{\text{active}} / X)\,[I]_{\text{free}}$ yields $[I]_{\text{free}} = K_i^{\text{app}}$ exactly, and ligand conservation $[I]_T = [I]_{\text{free}} + X$ gives the universal tight-binding midpoint identity:

$$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2}.$$

Two profound consequences follow directly:
- **Inescapable potency wall:** No reversible inhibitor can display $\text{IC}_{50} < [E]_T / 2$, because stoichiometrically occupying half of the enzyme sites consumes $[E]_T / 2$ of inhibitor even when $K_i^{\text{app}} \to 0$. If an assay uses $[E]_T = 40\text{ nM}$, a $100\text{ pM}$ lead and a $1\text{ nM}$ lead both cluster right against $20\text{ nM}$, making SAR appear "flat"!
- **Apparent Hill-slope steepening:** Evaluating $C_{80}$ ($X = 0.80\,[E]_T$, $[I]_{\text{free}} = 4 K_i^{\text{app}}$) and $C_{20}$ ($X = 0.20\,[E]_T$, $[I]_{\text{free}} = 0.25 K_i^{\text{app}}$) directly from mass balance yields
  $$\frac{C_{80}}{C_{20}} = \frac{4 K_i^{\text{app}} + 0.80\,[E]_T}{0.25 K_i^{\text{app}} + 0.20\,[E]_T} = \frac{4 + 0.80\,([E]_T / K_i^{\text{app}})}{0.25 + 0.20\,([E]_T / K_i^{\text{app}})}.$$
  As $[E]_T / K_i^{\text{app}} \to 0$, $C_{80}/C_{20} \to 16$ ($n_H = 1.0$). As $[E]_T / K_i^{\text{app}} \to \infty$, $C_{80}/C_{20} \to 0.80 / 0.20 = 4.0$, compressing apparent $n_H = \ln(16)/\ln(4) \to 2.0$ purely from stoichiometric enzyme depletion—a crucial non-aggregating confounder of Module 3's Hill-slope diagnostic!

### 2.3 Receptor-Reserve $E_{\max}$ Transduction and Derivation of the Schild Equation

In cellular receptor pharmacology, an agonist $A$ (dissociation constant $K_A$) binds a receptor pool to produce fractional occupancy $\theta_A = \frac{[A]}{[A] + K_A}$, which drives a downstream functional response through an arbitrary monotonic transduction function $E = f(\theta_A)$ (for example, the Black–Leff operational model $E = \frac{E_{\max}\,\tau_{\text{op}}\,\theta_A}{1 + \tau_{\text{op}}\,\theta_A}$, where receptor reserve $\tau_{\text{op}} \gg 1$ shifts agonist $\text{EC}_{50} = \frac{K_A}{1 + \tau_{\text{op}}} \ll K_A$). Now add a reversible competitive antagonist $B$ (dissociation constant $K_B$) at fixed concentration $[B]$. Competitive receptor occupancy becomes

$$\theta_A' = \frac{[A]'}{[A]' + K_A\left(1 + \dfrac{[B]}{K_B}\right)}.$$

To achieve an *equal biological response* $E$ in the presence and absence of $B$—for instance, $50\%$ maximal effect—requires identical agonist occupancy $\theta_A' = \theta_A$, regardless of the nonlinear shape of $f(\theta_A)$ or the magnitude of receptor reserve $\tau_{\text{op}}$! Equating $\theta_A' = \theta_A$ cancels $K_A$ and $\tau_{\text{op}}$ identically:

$$\frac{[A]'}{[A]' + K_A(1 + [B]/K_B)} = \frac{[A]}{[A] + K_A} \implies DR \equiv \frac{[A]'}{[A]} = \frac{\text{EC}_{50}'}{\text{EC}_{50}} = 1 + \frac{[B]}{K_B}.$$

Subtracting $1$ and taking base-10 logarithms yields the exact **Schild equation**:

$$\log_{10}(DR - 1) = \log_{10}[B] - \log_{10} K_B = \log_{10}[B] + pA_2, \qquad K_B = \frac{[B]}{DR - 1}.$$

Linear regression of $\log_{10}(DR - 1)$ against $\log_{10}[B]$ yields an exact slope of $1.0$ and $x$-intercept $-pA_2 = \log_{10} K_B$ for simple reversible competitive antagonism, cleanly neutralizing receptor-reserve distortion.

## 3. Quantitative Scaling and Regime Comparison

The table below compares potency conversion across depletion and inhibition regimes at fixed $[S]/K_m = 4.00$ (so competitive factor $1 + [S]/K_m = 5.00$) and $[E]_T = 40.0\text{ nM}$.

| Potency / inhibition regime | True $K_i$ ($\text{nM}$) | $K_i^{\text{app}}$ ($\text{nM}$) | Depletion ratio $[E]_T / K_i^{\text{app}}$ | Observed $\text{IC}_{50}$ ($\text{nM}$) | Naive $K_i = \text{IC}_{50}/5$ ($\text{nM}$) | Naive error factor | Apparent $C_{80}/C_{20}$ ($n_{H,\text{app}}$) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| Deep free-ligand competitive | $200$ | $1{,}000$ | $0.04$ | $1{,}020$ | $204$ | $1.02\times$ | $15.6\times$ ($1.01$) |
| Borderline depletion (Compound A) | $56.0$ | $280$ | $0.14$ | $300$ | $60.0$ | $1.07\times$ | $14.8\times$ ($1.03$) |
| Tight-binding (Compound B) | $2.00$ | $10.0$ | $4.00$ | $30.0$ | $6.00$ | $3.00\times$ | $6.86\times$ ($1.44$) |
| Stoichiometric titration wall | $0.200$ | $1.00$ | $40.0$ | $21.0$ | $4.20$ | $21.0\times$ | $4.36\times$ ($1.88$) |
| Uncompetitive ($K_i' = 20\text{ nM}$, free) | $K_i' = 20$ | $25.0$ | $\ll 1$ | $25.0$ | N/A | Decreases with $[S]$ | $16.0\times$ ($1.00$) |
| Pure noncompetitive ($K_i = K_i' = 20$) | $20.0$ | $20.0$ | $\ll 1$ | $20.0$ | N/A | Invariant to $[S]$ | $16.0\times$ ($1.00$) |

## 4. Worked Example: Synthetic Tight-Binding and Cheng–Prusoff Deconvolution

Suppose a synthetic kinase assay runs at active enzyme concentration $[E]_T = 40.0\text{ nM}$, $[S] = 200\text{ }\mu\text{M}$, and $K_m = 50.0\text{ }\mu\text{M}$ ($[S]/K_m = 4.00$):
1. **Competitive compound A** exhibits $\text{IC}_{50} = 300\text{ nM}$. Under the free-ligand Cheng–Prusoff approximation ($[E]_T \ll \text{IC}_{50}$):
   $$K_{i,\text{CP}} = \frac{300}{1 + 4.00} = 60.0\text{ nM}, \qquad pK_{i,\text{CP}} = 9 - \log_{10}(60.0) = 7.2218.$$
   *Reconciliation note:* Because $[E]_T / 2 = 20.0\text{ nM}$ is $6.7\%$ of $300\text{ nM}$, subtracting the exact Morrison enzyme floor gives $K_i^{\text{app}} = 300 - 20.0 = 280\text{ nM}$ and true $K_i = 280 / 5.00 = 56.0\text{ nM}$ ($pK_i = 7.2518$), illustrating why even moderate $[E]_T / \text{IC}_{50} \approx 0.13$ leaves a small positive bias in uncorrected Cheng–Prusoff fits.
2. **Tight-binding compound B** has true $K_i = 2.00\text{ nM}$. Its apparent constant is $K_i^{\text{app}} = 2.00\,(1 + 4.00) = 10.0\text{ nM}$, so the observed Morrison $\text{IC}_{50}$ is
   $$\text{IC}_{50} = K_i^{\text{app}} + \frac{[E]_T}{2} = 10.0 + \frac{40.0}{2} = 30.0\text{ nM}.$$
   Two-thirds of the observed $30.0\text{ nM}$ $\text{IC}_{50}$ arises purely from the stoichiometric enzyme floor $[E]_T / 2 = 20.0\text{ nM}$! Applying naive Cheng–Prusoff without subtracting $[E]_T / 2$ overestimates $K_i$ as $30.0 / 5.00 = 6.00\text{ nM}$ (a $3.00\times$ potency error).
3. **Schild shift check:** A competitive receptor antagonist at $[B] = 100\text{ nM}$ shifts agonist $\text{EC}_{50}$ from $5.00\text{ nM}$ to $55.0\text{ nM}$ ($DR = 11.0$), yielding $K_B = [B] / (DR - 1) = 100 / 10.0 = 10.0\text{ nM}$ ($pA_2 = 8.00$), independent of downstream receptor reserve.

## 5. Model Breakdown and Experimental Confounders

1. **Slow-onset and irreversible covalent inhibition:** Both Cheng–Prusoff and Morrison assume rapid equilibrium relative to assay incubation time $t_{\text{inc}}$. For slow-binding inhibitors ($k_{\text{on}}[I] + k_{\text{off}} \lesssim 1/t_{\text{inc}}$) or covalent modifiers ($E + I \rightleftharpoons EI \xrightarrow{k_{\text{inact}}} E\text{--}I$), apparent $\text{IC}_{50}$ decreases monotonically with pre-incubation time; potency must instead be parameterized by second-order inactivation efficiency $k_{\text{inact}} / K_I$ from progress curves.
2. **Nominal protein mass vs. active-site concentration:** Bradford or $A_{280}$ assays measure total protein mass (including misfolded, unphosphorylated, or aggregated enzyme), whereas the Morrison floor depends strictly on catalytically *active* $[E]_T$. Active-site titration with an irreversible or ultra-tight reference probe (measuring the linear $x$-intercept of velocity versus $[I]_T$ at $[E]_T \gg K_i^{\text{app}}$) is mandatory before fitting tight-binding $K_i$.
3. **Non-unit Schild slopes:** A Schild slope significantly $< 1.0$ flags heterogeneous receptor subtypes or saturable agonist uptake/degradation; a slope $> 1.0$ flags incomplete antagonist equilibration or receptor depletion of antagonist ($[R]_T \gtrsim K_B$).
4. **Substrate depletion during the assay read:** If $>10\%$ of substrate $[S]$ is consumed during the kinetic read window, the effective $[S]/K_m$ ratio drifts downward over time, distorting competitive $K_i$ estimates.

## 6. Model Assumptions and Scope Boundaries

Cheng–Prusoff, Morrison, and Schild derivations assume rapid reversible binding equilibrium, negligible substrate depletion ($<10\%$), verified active-site concentration $[E]_T$, and homogeneous single-site catalysis or receptor populations. All examples are synthetic preclinical biochemical baselines and strictly exclude human clinical trials, regulatory submissions, prescribing, medical advice, commercialization, and human dosing calculations.
