# Two-State Protein Folding Thermodynamics: Gibbs-Helmholtz Stability, T_m & van 't Hoff Analysis

## Learning aims

Small single-domain globular proteins frequently fold and unfold in a cooperative, all-or-none transition between a uniquely structured native state ($N$) and a broad disordered unfolded ensemble ($U$), with negligible equilibrium population of partially folded intermediates. Quantifying this stability equilibrium is central to protein engineering: a marginal thermodynamic stability of $20$ to $40\ \mathrm{kJ/mol}$—barely equivalent to a handful of hydrogen bonds—separates a well-behaved soluble research enzyme from a misfolded aggregate. In this module we derive the two-state Boltzmann population curve, formulate the modified Gibbs-Helmholtz stability curve incorporating the positive unfolding heat-capacity change ($\Delta C_p > 0$), compute the temperature of maximal stability ($T_S$) and explain cold denaturation, apply Pace's linear chemical denaturant extrapolation ($C_m$ and $m$-values), and compare van 't Hoff versus calorimetric unfolding enthalpies to audit whether a real transition is genuinely two-state.

## Sign conventions and cooperative two-state equilibria

Before writing any thermodynamic stability formula, protein engineers must state their sign convention unambiguously because both conventions appear in the literature:
- **Unfolding free energy ($\Delta G_u = G_U - G_N$):** positive ($\Delta G_u > 0$) when the native folded state $N$ is more stable than the unfolded state $U$. Increasing $\Delta G_u$ means *higher* stability.
- **Folding free energy ($\Delta G_{\mathrm{fold}} = G_N - G_U = -\Delta G_u$):** negative ($\Delta G_{\mathrm{fold}} < 0$) when the native state is favored.

Throughout this module we work explicitly with the unfolding free energy $\Delta G_u = G_U - G_N$ for thermal stability curves and chemical denaturation, and note the exact negative sign relation to $\Delta G_{\mathrm{fold}}$ wherever both appear. For the reversible two-state equilibrium $N \rightleftharpoons U$, the unfolding equilibrium constant $K_u = [U]/[N]$ and the native folded fraction $f_N = [N]/([N] + [U])$ follow directly from the Boltzmann distribution:

$$\begin{aligned}
K_u(T) &= \frac{[U]}{[N]} = \exp\!\left(-\frac{\Delta G_u(T)}{R T}\right), \\
f_N(T) &= \frac{1}{1 + K_u(T)} = \frac{1}{1 + \exp\!\left(-\Delta G_u(T) / (R T)\right)}, \\
f_U(T) &= 1 - f_N(T) = \frac{K_u(T)}{1 + K_u(T)}.
\end{aligned}$$

At the thermal melting midpoint temperature $T_m$, folded and unfolded populations are exactly equal ($f_N(T_m) = f_U(T_m) = 0.50$, $K_u(T_m) = 1$, and $\Delta G_u(T_m) = 0$). Because $\Delta G_u(T_m) = \Delta H_m - T_m \Delta S_m = 0$, the unfolding entropy at the melting temperature is fixed identically by $\Delta S_m = \Delta H_m / T_m$.

## Derivation: Modified Gibbs-Helmholtz equation, cold denaturation, and van 't Hoff cooperativity

### 1. Temperature dependence of stability with constant $\Delta C_p > 0$

When a globular protein unfolds, buried nonpolar hydrophobic side chains become exposed to liquid water. Organizing hydration shells around exposed nonpolar surfaces absorbs substantial thermal energy as temperature rises, making the molar heat capacity of the unfolded state strictly larger than that of the native state: $\Delta C_p = C_{p,U} - C_{p,N} > 0$ (typically $0.04$ to $0.06\ \mathrm{kJ/(mol \cdot K)}$ per residue, or roughly $4$ to $10\ \mathrm{kJ/(mol \cdot K)}$ for a $100$- to $200$-residue domain).

Assuming $\Delta C_p$ is approximately constant across the physiological-to-melting temperature range, integrating Kirchhoff's relations $d(\Delta H_u)/dT = \Delta C_p$ and $d(\Delta S_u)/dT = \Delta C_p / T$ from the reference temperature $T_m$ to an arbitrary temperature $T$ gives:

$$\begin{aligned}
\Delta H_u(T) &= \Delta H_m + \Delta C_p\,(T - T_m), \\
\Delta S_u(T) &= \Delta S_m + \Delta C_p \ln\!\left(\frac{T}{T_m}\right) = \frac{\Delta H_m}{T_m} + \Delta C_p \ln\!\left(\frac{T}{T_m}\right).
\end{aligned}$$

Substituting $\Delta H_u(T)$ and $\Delta S_u(T)$ into $\Delta G_u(T) = \Delta H_u(T) - T \Delta S_u(T)$ yields the **modified Gibbs-Helmholtz stability equation**:

$$\begin{aligned}
\Delta G_u(T) &= \Delta H_m\!\left(1 - \frac{T}{T_m}\right) - \Delta C_p\!\left[(T_m - T) - T \ln\!\left(\frac{T_m}{T}\right)\right].
\end{aligned}$$

Notice the geometric shape of $\Delta G_u(T)$! Differentiating with respect to temperature yields:

$$\begin{aligned}
\frac{d(\Delta G_u)}{dT} &= -\Delta S_u(T), \\
\frac{d^2(\Delta G_u)}{dT^2} &= -\frac{\Delta C_p}{T} < 0.
\end{aligned}$$

Because the second derivative is strictly negative whenever $\Delta C_p > 0$, the stability curve $\Delta G_u(T)$ is an **inverted parabola-like dome**! It reaches a unique global maximum at the **temperature of maximal stability $T_S$**, where $\Delta S_u(T_S) = 0$:

$$\begin{aligned}
\frac{\Delta H_m}{T_m} + \Delta C_p \ln\!\left(\frac{T_S}{T_m}\right) &= 0 \implies T_S = T_m \exp\!\left(-\frac{\Delta H_m}{T_m \Delta C_p}\right).
\end{aligned}$$

Below $T_S$, $\Delta S_u(T)$ becomes negative and $\Delta H_u(T)$ eventually turns negative as well, causing $\Delta G_u(T)$ to curve back downward and cross zero at a second, lower **cold denaturation temperature $T_c < T_S$**! Thus $\Delta C_p > 0$ mathematically predicts cold denaturation: proteins unfold not only upon heating (driven by chain entropy) but also upon deep cooling (when hydrophobic hydration of nonpolar side chains becomes enthalpically favorable enough to outweigh native packing). Furthermore, the Gibbs-Helmholtz equation warns protein engineers against a frequent mistake: a mutation that raises $T_m$ by lowering $\Delta C_p$ flattens the stability dome, whereas a mutation that increases $\Delta H_m$ raises $T_m$ *and* lifts stability at ambient temperatures!

### 2. Linear chemical denaturant extrapolation

Because many thermostable proteins aggregate irreversibly before reaching $T_m$, stability at room temperature ($298.15\ \mathrm{K}$) is often measured isothermally using chemical denaturants such as urea or guanidinium chloride (GdmCl) at molar concentration $[D]$. Empirically (Pace linear extrapolation model), unfolding free energy decreases linearly with $[D]$:

$$\begin{aligned}
\Delta G_u([D]) &= \Delta G_u(\mathrm{H_2O}) - m\,[D], \\
C_m &= \frac{\Delta G_u(\mathrm{H_2O})}{m},
\end{aligned}$$

where the slope $m > 0$ ($\mathrm{kJ/(mol \cdot M)}$) is approximately proportional to the change in solvent-accessible surface area ($\Delta\mathrm{SASA}$) exposed upon unfolding, and $C_m$ is the midpoint denaturant concentration where $f_N = 0.50$.

### 3. van 't Hoff enthalpy and the two-state calorimetric audit

From the van 't Hoff identity $\frac{d \ln K_u}{dT} = \frac{\Delta H_{\mathrm{vH}}}{R T^2}$ and the logistic identity $f_N = (1 + K_u)^{-1}$, differentiating $f_N(T)$ with respect to $T$ and evaluating at $T = T_m$ (where $K_u = 1$ and $f_N = 1/2$) gives an exact slope formula for extracting the **van 't Hoff enthalpy** $\Delta H_{\mathrm{vH}}$ directly from an optical melting trace (such as circular dichroism or intrinsic fluorescence):

$$\begin{aligned}
\frac{df_N}{dT} &= -\frac{K_u}{(1 + K_u)^2}\,\frac{d\ln K_u}{dT} = -f_N(1 - f_N)\frac{\Delta H_{\mathrm{vH}}}{R T^2}, \\
\left.\frac{df_N}{dT}\right|_{T_m} &= -\frac{\Delta H_{\mathrm{vH}}}{4 R T_m^2} \implies \Delta H_{\mathrm{vH}} = -4 R T_m^2 \left.\frac{df_N}{dT}\right|_{T_m}.
\end{aligned}$$

In differential scanning calorimetry (DSC), integrating the excess heat-capacity peak yields the model-independent **calorimetric enthalpy** $\Delta H_{\mathrm{cal}}$. Comparing the ratio $\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}}$ provides the gold-standard cooperativity audit:
- $\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}} \approx 1.0$: supports a genuine two-state cooperative transition.
- $\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}} < 1.0$: proves the transition is broader than a single cooperative unit, diagnosing **significantly populated equilibrium unfolding intermediates** or independently unfolding domains!
- $\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}} > 1.0$: indicates cooperative **oligomeric association** (e.g., a homodimer unfolding as a coupled unit).

## Fully worked example

Evaluate the benign synthetic fluorescent reporter scaffold `SynGFP-WT` characterized by melting temperature $T_m = 340.0\ \mathrm{K}$, unfolding enthalpy $\Delta H_m = 280.0\ \mathrm{kJ/mol}$, and heat-capacity change $\Delta C_p = 4.50\ \mathrm{kJ/(mol \cdot K)}$ at room temperature $T = 298.15\ \mathrm{K}$ ($R = 8.3145 \times 10^{-3}\ \mathrm{kJ/(mol \cdot K)}$, $R T = 2.47897\ \mathrm{kJ/mol}$):

1. **Gibbs-Helmholtz unfolding stability $\Delta G_u(298.15\ \mathrm{K})$:**

$$\begin{aligned}
1 - \frac{T}{T_m} &= 1 - \frac{298.15}{340.0} = 1 - 0.87691 = 0.12309, \\
\Delta H_m\!\left(1 - \frac{T}{T_m}\right) &= 280.0 \times 0.12309 = 34.465\ \mathrm{kJ/mol}, \\
(T_m - T) - T \ln\!\left(\frac{T_m}{T}\right) &= 41.85 - 298.15 \ln(1.14037) = 41.85 - 298.15(0.13135) = 2.688\ \mathrm{K}, \\
\Delta G_u(298.15\ \mathrm{K}) &= 34.465 - 4.50 \times 2.688 = 34.465 - 12.098 = 22.37\ \mathrm{kJ/mol}.
\end{aligned}$$

   Notice how neglecting $\Delta C_p$ would overestimate stability by over $54\%$ ($34.47$ vs. $22.37\ \mathrm{kJ/mol}$)! If an engineered thermostable variant raises $T_m = 350.0\ \mathrm{K}$, $\Delta H_m = 300.0\ \mathrm{kJ/mol}$, and lowers $\Delta C_p = 4.00\ \mathrm{kJ/(mol \cdot K)}$, repeating the calculation gives $\Delta G_u(298.15\ \mathrm{K}) = 44.44 - 4.00(4.046) = 28.26\ \mathrm{kJ/mol}$.

2. **Temperature of maximal stability $T_S$:**

$$\begin{aligned}
T_S &= 340.0 \exp\!\left(-\frac{280.0}{340.0 \times 4.50}\right) = 340.0 \exp(-0.18301) = 340.0 \times 0.83276 = 283.14\ \mathrm{K}.
\end{aligned}$$

   Thus `SynGFP-WT` reaches peak thermodynamic stability near $10^\circ\mathrm{C}$ ($283.14\ \mathrm{K}$) and loses stability upon cooling further toward cold denaturation.

3. **Native folded fraction at modest stability ($\Delta G_u = 6.20\ \mathrm{kJ/mol}$ at $298.15\ \mathrm{K}$):**

$$\begin{aligned}
K_u &= \exp\!\left(-\frac{6.20}{2.47897}\right) = \exp(-2.50104) = 0.08200, \\
f_N &= \frac{1}{1 + 0.08200} = 0.92421 \quad (92.42\%).
\end{aligned}$$

   Even $6.20\ \mathrm{kJ/mol}$ leaves $7.58\%$ of the protein unfolded at equilibrium—plenty to nucleate irreversible aggregation in concentrated solutions!

4. **Chemical denaturant midpoint $C_m$ and van 't Hoff audit:**
   With $\Delta G_u(\mathrm{H_2O}) = 24.0\ \mathrm{kJ/mol}$ and $m = 6.40\ \mathrm{kJ/(mol \cdot M)}$, midpoint denaturation occurs at $C_m = 24.0 / 6.40 = 3.75\ \mathrm{M}$. Separately, for an optical melt at $T_m = 330.0\ \mathrm{K}$ with midpoint slope $(df_N/dT)_{T_m} = -0.0650\ \mathrm{K}^{-1}$:

$$\begin{aligned}
\Delta H_{\mathrm{vH}} &= -4 \times (8.3145 \times 10^{-3}) \times (330.0)^2 \times (-0.0650) = 235.4\ \mathrm{kJ/mol}.
\end{aligned}$$

   If DSC on the same sample measures $\Delta H_{\mathrm{cal}} = 362.0\ \mathrm{kJ/mol}$, the ratio $\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}} = 0.65 < 1.0$ immediately refutes a two-state model and reveals a populated folding intermediate.

## Regimes, model breakdown and biosafety/non-clinical scope

Equilibrium two-state thermodynamics holds cleanly for small ($< 120$ residue), monomeric, rapidly and reversibly refolding domains at low protein concentration. It breaks down decisively in four practical protein-engineering regimes:
- **Irreversible thermal aggregation:** Most multi-domain research enzymes aggregate kinetically once partially unfolded above $50$–$70^\circ\mathrm{C}$, making apparent $T_m$ dependent on scan rate and invalidating equilibrium Gibbs-Helmholtz extraction of $\Delta G_u$!
- **Equilibrium folding intermediates ($\Delta H_{\mathrm{vH}} / \Delta H_{\mathrm{cal}} < 1$):** Large multi-domain scaffolds frequently unfold sequentially domain-by-domain, requiring three-state or multi-state partition functions.
- **Kinetic trapping and hysteresis:** Some ultra-stable proteins (such as kinetically trapped $\beta$-barrels) unfold with high activation barriers $\Delta G^\ddagger_u$ so slowly that equilibrium is never established on the assay timescale.
- **Temperature-dependent $\Delta C_p(T)$ and buffer ionization:** Over very wide temperature extrapolations ($> 60\ \mathrm{K}$), $\Delta C_p$ drifts modestly with temperature, and proton uptake/release coupled to buffer ionization enthalpy ($\Delta H_{\mathrm{ion}}$) contaminates measured $\Delta H_{\mathrm{cal}}$ unless tested across multiple buffers.

All reporter parameters, melting curves, and thermodynamic quantities in this module are strictly benign `synthetic-original` teaching models. This package is an unreviewed, formative-only, personal hobby/learning STEM project built with substantial AI assistance; it contains zero wet-lab protocols, zero clinical or misfolding-disease therapeutic claims, and zero GMP qualification claims.
