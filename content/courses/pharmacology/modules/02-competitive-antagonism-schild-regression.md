# Competitive Antagonism, Gaddum Balance, and Schild $pA_2$ Regression

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Mutual Exclusivity and the Gaddum Equation

When an agonist $A$ (equilibrium dissociation constant $K_A$) and a reversible competitive antagonist $B$ (equilibrium dissociation constant $K_B$) compete for the exact same orthosteric binding pocket, a receptor molecule can occupy only one of three mutually exclusive thermodynamic states: unbound $R$, agonist-bound $RA$, or antagonist-bound $RB$. No ternary complex $ARB$ forms. Applying equilibrium mass action yields the Gaddum competitive occupancy equation:

$$\theta_A = \frac{[RA]}{[R]_T} = \frac{[A]/K_A}{1 + [A]/K_A + [B]/K_B} = \frac{[A]}{[A] + K_A\left(1 + [B]/K_B\right)}.$$

This algebraic structure encodes the two defining hallmarks of pure equilibrium competitive antagonism:
1. **Effective affinity scaling:** The antagonist multiplies the apparent agonist dissociation constant $K_A$ by the dimensionless factor $(1 + [B]/K_B)$, shifting logarithmic concentration-occupancy curves rigidly to the right in parallel.
2. **Full surmountability:** Taking $[A] \to \infty$ at any fixed finite $[B]$ still yields $\theta_A \to 1$, so sufficiently high agonist concentration always displaces the competitive antagonist and recovers maximal achievable occupancy.

## 2. First-Principles Derivation: Gaddum Equilibrium, Schild Null Method, and Breakdown Diagnostics

### 2.1 Deriving Gaddum Competitive Occupancy from Three-State Conservation

At thermodynamic equilibrium, the two reversible binding reactions $R + A \rightleftharpoons RA$ and $R + B \rightleftharpoons RB$ satisfy:

$$[RA] = [R]\,\frac{[A]}{K_A}, \qquad [RB] = [R]\,\frac{[B]}{K_B}.$$

Enforcing receptor site conservation $[R]_T = [R] + [RA] + [RB]$ expresses the total receptor concentration in terms of the free receptor pool $[R]$:

$$[R]_T = [R]\!\left(1 + \frac{[A]}{K_A} + \frac{[B]}{K_B}\right).$$

Dividing $[RA]$ by $[R]_T$ cancels $[R]$ identically, leaving the exact Gaddum fractional occupancy expressions for both agonist and antagonist:

$$\theta_A = \frac{[A]/K_A}{1 + [A]/K_A + [B]/K_B}, \qquad \theta_B = \frac{[B]/K_B}{1 + [A]/K_A + [B]/K_B}.$$

Notice that in the presence of fixed $[B]$, $\theta_A$ reaches $0.50$ precisely when $[A]/K_A = 1 + [B]/K_B$, i.e., at $[A]_{50}' = K_A(1 + [B]/K_B)$.

### 2.2 Null-Method Proof of the Schild Dose-Ratio Equation

A profound strength of Arunlakshana–Schild analysis is that it determines an antagonist's intrinsic equilibrium constant $K_B$ from *functional* concentration-response curves without knowing either agonist affinity $K_A$ or the downstream signaling function. Suppose cellular response $E = f(\theta_A)$ is any strictly monotonic, single-valued function of agonist receptor occupancy $\theta_A$ (whether linear, hyperbolic Black–Leff, or steeply cooperative Hill). Let $[A]_0$ denote the agonist concentration producing a chosen reference response $E^*$ in the absence of antagonist, and let $[A]'$ denote the higher agonist concentration producing the *exact same* response $E^*$ in the presence of antagonist $[B]$.

Because $f$ is strictly monotonic, equal responses force equal agonist occupancies:

$$f\!\left(\theta_A([A]', [B])\right) = f\!\left(\theta_A([A]_0, 0)\right) \implies \frac{[A]'/K_A}{1 + [A]'/K_A + [B]/K_B} = \frac{[A]_0/K_A}{1 + [A]_0/K_A}.$$

Taking the reciprocal of both sides and subtracting $1$ from each side eliminates $[A]/K_A$ from the numerator cleanly:

$$\frac{K_A}{[A]'}\left(1 + \frac{[B]}{K_B}\right) = \frac{K_A}{[A]_0}.$$

Canceling $K_A$ and solving for the dimensionless **dose ratio** $\text{DR} = [A]'/[A]_0$ yields the exact Gaddum–Schild law:

$$\text{DR} = \frac{[A]'}{[A]_0} = 1 + \frac{[B]}{K_B}.$$

Subtracting unity and taking base-$10$ logarithms transforms this relation into the linear **Schild regression**:

$$\log_{10}(\text{DR} - 1) = \log_{10}[B] - \log_{10} K_B = \log_{10}[B] + pA_2,$$

where $pA_2 = -\log_{10} K_B$ (with $K_B$ expressed in molar units $\text{M}$) is the negative base-$10$ logarithm of the antagonist concentration that doubles the agonist concentration required for an equivalent response ($\text{DR} = 2 \implies \log_{10}(\text{DR} - 1) = 0$). Because $K_A$ and the entire signal-transduction function $f(\theta_A)$ canceled out identically, a pure competitive antagonist must yield the exact same $pA_2$ regardless of whether it is assayed against a high-efficacy full agonist or a low-efficacy partial agonist at the same receptor!

### 2.3 Deriving the Cheng–Prusoff Radioligand Displacement Identity

In a radioligand competition assay, a fixed concentration $[L]$ of labeled probe (dissociation constant $K_d$) is incubated with varying concentrations $[I]$ of unlabeled competitive inhibitor (dissociation constant $K_i$). By Gaddum conservation, probe occupancy is $\theta_L([L], [I]) = \frac{[L]/K_d}{1 + [L]/K_d + [I]/K_i}$. The half-maximal inhibitory concentration $\text{IC}_{50}$ is defined by cutting baseline specific binding in half:

$$\theta_L([L], \text{IC}_{50}) = \frac{1}{2}\,\theta_L([L], 0) \implies \frac{[L]/K_d}{1 + [L]/K_d + \text{IC}_{50}/K_i} = \frac{1}{2}\frac{[L]/K_d}{1 + [L]/K_d}.$$

Canceling $[L]/K_d$ and inverting yields $1 + [L]/K_d + \text{IC}_{50}/K_i = 2(1 + [L]/K_d)$, which rearranges to the Cheng–Prusoff relation:

$$\text{IC}_{50} = K_i\!\left(1 + \frac{[L]}{K_d}\right) \implies K_i = \frac{\text{IC}_{50}}{1 + [L]/K_d}.$$

Only in the trace-probe limit ($[L] \ll K_d$) does $\text{IC}_{50}$ approximate $K_i$; at $[L] = 3 K_d$, $\text{IC}_{50}$ overstates $K_i$ four-fold.

### 2.4 Unit-Slope Breakdown Diagnostics: Hemi-Equilibrium and Non-Competitive Depletion

True equilibrium competitive antagonism predicts a Schild plot with strict **unit slope** ($m = d\log_{10}(\text{DR} - 1)/d\log_{10}[B] = 1.0$) and invariant maximal response across all $[B]$. Departures from unit slope or surmountability diagnose specific mechanistic failures:

1. **Hemi-equilibrium (slow antagonist offset):** Suppose antagonist $B$ pre-equilibrates with receptor to initial occupancy $\theta_{B,0} = [B]/(K_B + [B])$, but dissociates slowly ($k_{\text{off},B} t_{\text{assay}} \ll 1$) during a brief agonist readout window $t_{\text{assay}}$. Only the fraction $(1 - e^{-k_{\text{off},B} t_{\text{assay}}})$ of bound antagonist can re-equilibrate during agonist exposure; the remaining fraction $\rho = e^{-k_{\text{off},B} t_{\text{assay}}}$ behaves transiently as an **insurmountable pseudo-irreversible blockade**, leaving effective available receptor fraction $q_{\text{eff}} = 1 - \rho \theta_{B,0}$. In low-reserve tissues, this depresses maximal agonist response $E_{\max}$ at high $[B]$; in high-reserve tissues, $E_{\max}$ initially holds while the Schild slope steepens above $1.0$ before $E_{\max}$ collapses.
2. **Non-competitive receptor depletion / covalent blockade:** An irreversible or non-competitive blocker reduces functional receptor pool $R_T \to q R_T$ without competing at $[A]$'s equilibrium constant. In a low-reserve preparation ($\tau \lesssim 1$), maximal response falls immediately without a parallel rightward shift; even in a high-reserve preparation where initial shifts look parallel, $\log_{10}(\text{DR} - 1)$ bends steeply upward ($m > 1$) as reserve exhausts.
3. **Heterogeneous receptor populations or saturable agonist removal:** If agonist response is mediated by two distinct receptor subtypes with different antagonist affinities ($K_{B,1} \ll K_{B,2}$), the higher-affinity subtype shifts first while the lower-affinity subtype resists blockade, producing a flattened Schild slope ($m < 1$) or a biphasic plateau. Similarly, saturable agonist uptake or degradation causes low $[A]_0$ to be disproportionately cleared relative to high $[A]'$, yielding apparent Schild slopes below unity ($m < 1$).

## 3. Quantitative Scaling & Regime Comparison

| Mechanism / Assay Regime | Maximal Response $E_{\max}'$ | Schild Slope $m$ | Limiting Behavior as $[B] \to \infty$ | Primary Diagnostic Signature |
| --- | --- | --- | --- | --- |
| Pure equilibrium competitive | Invariant ($E_{\max}' = E_{\max}$) | $m = 1.0$ exact | $\text{DR} \to \infty$ linearly with $[B]/K_B$ | Parallel shifts; $pA_2$ independent of agonist choice |
| Hemi-equilibrium (slow $k_{\text{off},B}$) | Depressed at high $[B]$ | $m > 1$ or undefined | $q_{\text{eff}} \to 1 - e^{-k_{\text{off},B} t_{\text{assay}}}$ | Extending agonist exposure time restores surmountability |
| Non-competitive / irreversible | Depressed (after reserve drops) | Curved, $m > 1$ | $E_{\max}' \to 0$ | Washout fails to reverse inhibition; Furchgott pattern |
| Two receptor subtypes ($K_{B,1} \neq K_{B,2}$) | Invariant | $m < 1.0$ (biphasic) | Shifts track lower-affinity $K_{B,2}$ | Concave/stepped Schild curve across $[B]$ decades |
| Negative allosteric modulator ($\alpha < 1$) | Invariant (if $\beta = 1$) | $m < 1$ at high $[B]$ | Saturates at finite ceiling $\text{DR}_{\max} = 1/\alpha$ | Schild plot bends horizontally toward $\log_{10}(1/\alpha - 1)$ |
| Antagonist depletion ($[R]_T \gtrsim K_B$) | Invariant | $m > 1.0$ at low $[B]$ | Approaches $m = 1$ at $[B]_T \gg [R]_T$ | Apparent $pA_2$ drops when receptor density increases |

## 4. Worked Example: Schild $pA_2$, Cheng–Prusoff Reconciliation, and Hemi-Equilibrium Audit

Suppose an in-vitro synthetic agonist preparation exhibits baseline $\text{EC}_{50} = 15.0\text{ nM}$. Adding $60.0\text{ nM}$ of a reversible orthosteric antagonist produces a parallel rightward shift to $\text{EC}_{50}' = 105.0\text{ nM}$ with unchanged maximal response.

1. **Schild $K_B$ and $pA_2$:** The dose ratio is $\text{DR} = 105.0 / 15.0 = 7.0$, so $\text{DR} - 1 = 6.0$ and:

$$K_B = \frac{[B]}{\text{DR} - 1} = \frac{60.0\text{ nM}}{6.0} = 10.0\text{ nM}, \qquad pA_2 = -\log_{10}\!\left(1.0 \times 10^{-8}\text{ M}\right) = 8.00.$$

2. **Cross-assay Cheng–Prusoff verification:** In a companion radioligand displacement assay using $[L] = 8.0\text{ nM}$ of a probe with $K_d = 4.0\text{ nM}$, the same competitor yields $\text{IC}_{50} = 30.0\text{ nM}$. Removing probe competition recovers:

$$K_i = \frac{30.0\text{ nM}}{1 + 8.0/4.0} = \frac{30.0\text{ nM}}{3.0} = 10.0\text{ nM},$$

confirming quantitative agreement between functional Schild regression and direct binding displacement.
3. **Hemi-equilibrium check:** Suppose instead a slow-dissociating analogue ($K_B = 10.0\text{ nM}$, $k_{\text{off},B} = 0.010\text{ min}^{-1}$) is pre-equilibrated at $[B] = 40.0\text{ nM}$ ($\theta_{B,0} = 40/50 = 0.80$) and challenged with a $5.0\text{ min}$ agonist pulse. Because $\rho = e^{-0.010 \times 5.0} = 0.951$, $95.1\%$ of occupied receptors remain trapped during the brief pulse, cutting immediately accessible receptors to $q_{\text{eff}} = 1 - 0.951(0.80) = 0.239$ and collapsing maximal response in any non-spare preparation despite the ligand being strictly orthosteric.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Constraining Schild slope without testing it:** Reporting a single-concentration $pK_B = \log_{10}(\text{DR} - 1) - \log_{10}[B]$ assumes unit slope without verifying it; at least three antagonist concentrations spanning $1.5\text{–}2$ log units are required to detect non-unit slope ($m \neq 1$).
- **Ligand depletion of high-affinity antagonists:** When $[R]_T$ approaches $K_B$, free $[B]$ falls below total $[B]_T$, producing artificially steep Schild slopes ($m > 1$) at low $[B]_T$ and underestimating true $pA_2$.
- **Agonist-induced desensitization during cumulative curves:** If sequential agonist additions desensitize receptors over time, later curves at higher $[B]$ lose amplitude, mimicking insurmountable non-competitive antagonism even for a rapid reversible competitor.
- **Unrecognized allosteric ceiling:** Testing an allosteric NAM only in the low-concentration regime $[B] \ll K_B/\alpha$ produces an apparently linear Schild segment that masks eventual ceiling saturation at $\text{DR}_{\max} = 1/\alpha$.

Schild and Cheng–Prusoff analyses apply exclusively to synthetic receptor-ligand equilibrium models and establish no therapeutic selectivity, drug-safety margins, or clinical dosing guidance.
