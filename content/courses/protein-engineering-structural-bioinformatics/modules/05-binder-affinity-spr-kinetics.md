# Receptor-Binder Affinity Thermodynamics & Surface Plasmon Resonance (SPR) Kinetics

## Learning aims

Engineering high-affinity molecular binders—such as benign synthetic monobodies, affibodies, nanobody-like teaching scaffolds, or biosensor capture proteins—requires mastering both **equilibrium affinity** ($K_D$ and $\Delta G^\circ_{\mathrm{bind}}$) and **binding kinetics** (association rate $k_{\mathrm{on}}$, dissociation rate $k_{\mathrm{off}}$, and complex residence time $\tau_{\mathrm{res}}$). Two binders sharing an identical nanomolar dissociation constant $K_D$ can display ten-fold different residence times and vastly different assay capture performance. In this module we derive the two-state fractional binding isotherm, connect $K_D$ to standard binding free energy, derive the exact 1:1 Langmuir association and dissociation equations measured by Surface Plasmon Resonance (SPR), diagnose tight-binding ligand depletion and surface mass-transport artifacts, and evaluate kinetic versus equilibrium trade-offs.

## Two-state reversible binding and standard free energy

Consider a monomeric immobilized receptor or engineered scaffold binder $R$ interacting reversibly with a monovalent soluble ligand or analyte $L$ in a 1:1 stoichiometry:

$$R + L \underset{k_{\mathrm{off}}}{\overset{k_{\mathrm{on}}}{\rightleftharpoons}} RL.$$

Here $k_{\mathrm{on}}$ is the second-order bimolecular association rate constant ($\mathrm{M^{-1}s^{-1}}$, typically $10^{4}$ to $10^{7}\ \mathrm{M^{-1}s^{-1}}$ for globular protein interactions, rising toward $10^{8}$ under favorable electrostatic steering) and $k_{\mathrm{off}}$ is the first-order unimolecular dissociation rate constant ($\mathrm{s}^{-1}$). At equilibrium, forward and reverse fluxes balance ($k_{\mathrm{on}} [R][L] = k_{\mathrm{off}} [RL]$), defining the equilibrium dissociation constant $K_D$ (units of molarity, e.g., $\mathrm{M}$ or $\mathrm{nM}$):

$$\begin{aligned}
K_D &= \frac{[R][L]}{[RL]} = \frac{k_{\mathrm{off}}}{k_{\mathrm{on}}}, \\
\Delta G^\circ_{\mathrm{bind}} &= R T \ln\!\left(\frac{K_D}{C^\circ}\right),
\end{aligned}$$

where $C^\circ = 1\ \mathrm{M}$ is the standard reference concentration! Because $K_D$ is typically sub-micromolar ($K_D \ll 1\ \mathrm{M}$), $\ln(K_D / C^\circ) < 0$ and $\Delta G^\circ_{\mathrm{bind}} < 0$ (favorable association). At $T = 298.15\ \mathrm{K}$ ($R T = 2.479\ \mathrm{kJ/mol}$), every $10$-fold tightening of $K_D$ corresponds to $-5.71\ \mathrm{kJ/mol}$ of additional binding free energy ($1\ \mu\mathrm{M} \leftrightarrow -34.25\ \mathrm{kJ/mol}$; $1\ \mathrm{nM} \leftrightarrow -51.37\ \mathrm{kJ/mol}$).

## Derivation: Binding isotherm, SPR Langmuir kinetics, and ligand-depletion pitfalls

### 1. Fractional occupancy isotherm $\theta([L])$

Enforcing receptor mass conservation $[R]_T = [R] + [RL]$ and substituting $[R] = K_D [RL] / [L]$ yields the rectangular hyperbolic two-state binding isotherm:

$$\begin{aligned}
[R]_T &= [RL]\left(1 + \frac{K_D}{[L]}\right) = [RL]\left(\frac{K_D + [L]}{[L]}\right), \\
\theta([L]) &= \frac{[RL]}{[R]_T} = \frac{[L]}{K_D + [L]}.
\end{aligned}$$

Check the three landmark reference points on $\theta([L])$:
- At $[L] = 0$: $\theta = 0$.
- At $[L] = K_D$: $\theta = 0.50$ ($50\%$ occupancy—defining $K_D$ operationally as the free ligand concentration giving half-maximal saturation!).
- At $[L] = 4 K_D$: $\theta = 0.80$ ($80\%$); at $[L] = 9 K_D$: $\theta = 0.90$ ($90\%$); spanning $10\%$ to $90\%$ occupancy requires an $81$-fold change in free ligand concentration ($[L]$ from $K_D / 9$ to $9 K_D$).

### 2. Surface Plasmon Resonance (SPR) 1:1 Langmuir sensorgram equations

In an SPR biosensor experiment, receptor $R$ is immobilized on a gold-film dextran surface while analyte $L$ flows continuously over the chip at a constant free concentration $[L]$, maintaining a pseudo-first-order regime with zero bulk ligand depletion. Optical refractive-index response $R(t)$ (measured in Response Units, $\mathrm{RU}$) is strictly proportional to complex density $[RL]\,(t)$, with maximal saturating capacity $R_{\max}$ proportional to $[R]_T$:

$$\frac{dR}{dt} = k_{\mathrm{on}}[L]\big(R_{\max} - R(t)\big) - k_{\mathrm{off}}\,R(t) = k_{\mathrm{on}}[L]\,R_{\max} - \big(k_{\mathrm{on}}[L] + k_{\mathrm{off}}\big) R(t).$$

Defining the **observed association rate constant** $k_{\mathrm{obs}} = k_{\mathrm{on}}[L] + k_{\mathrm{off}}$ and equilibrium steady-state response $R_{\mathrm{eq}} = R_{\max} \frac{[L]}{K_D + [L]}$, integrating from clean baseline $R(0) = 0$ during the association phase gives:

$$\begin{aligned}
k_{\mathrm{obs}}([L]) &= k_{\mathrm{on}}[L] + k_{\mathrm{off}}, \\
R(t) &= R_{\mathrm{eq}}\,\big(1 - \exp(-k_{\mathrm{obs}} t)\big).
\end{aligned}$$

Notice that plotting $k_{\mathrm{obs}}$ linearly against injected analyte concentration $[L]$ gives slope $k_{\mathrm{on}}$ and vertical intercept $k_{\mathrm{off}}$! Switching the flow to analyte-free buffer ($[L] = 0$) at time $t_d$ with bound signal $R_0 = R(t_d)$ initiates the **dissociation washout phase**:

$$\begin{aligned}
R(t) &= R_0\,\exp\!\big(-k_{\mathrm{off}}(t - t_d)\big), \\
\tau_{\mathrm{res}} &= \frac{1}{k_{\mathrm{off}}}, \qquad t_{1/2} = \frac{\ln 2}{k_{\mathrm{off}}} \approx \frac{0.6931}{k_{\mathrm{off}}}.
\end{aligned}$$

Global nonlinear fitting across a multi-concentration SPR injection series determines $k_{\mathrm{on}}$, $k_{\mathrm{off}}$, and $R_{\max}$ simultaneously, then checks internal consistency by verifying whether kinetic $K_D = k_{\mathrm{off}} / k_{\mathrm{on}}$ matches the steady-state isotherm $R_{\mathrm{eq}}([L])$!

### 3. Tight-binding ligand depletion and SPR mass-transport diagnostics

Two experimental traps routinely corrupt measured affinities and kinetic rates:
1. **Solution tight-binding (ligand depletion) error:** The simple formula $\theta = [L]_T / (K_D + [L]_T)$ assumes free ligand equals total added ligand ($[L]_{\mathrm{free}} \approx [L]_T$), which holds only when $[R]_T \ll K_D$. Whenever solution receptor concentration $[R]_T$ is comparable to or exceeds $K_D$ (for example, $[R]_T = 50\ \mathrm{nM}$ titrating a $K_D = 20\ \mathrm{nM}$ binder!), bound complex $[RL]$ significantly depletes free $[L]$, shifting the apparent half-saturation point upward to $[L]_T \approx K_D + \frac{1}{2}[R]_T$ and forcing use of the exact quadratic Morrison equation:

$$\theta([L]_T) = \frac{([R]_T + [L]_T + K_D) - \sqrt{([R]_T + [L]_T + K_D)^2 - 4 [R]_T [L]_T}}{2 [R]_T}.$$

2. **SPR mass-transport limitation (MTL):** If too much receptor is immobilized on the chip surface (excessive $R_{\max}$) or buffer flow rate is too slow, analyte diffusion across the unstirred boundary layer becomes slower than intrinsic binding ($k_t \lesssim k_{\mathrm{on}} R_{\max}$). During association, depleted boundary-layer concentration slows apparent $k_{\mathrm{on}}$; during dissociation, released analyte rebinds before diffusing away, artificially slowing apparent $k_{\mathrm{off}}$! The definitive experimental diagnostic is to **increase buffer flow rate** and **lower immobilized surface density $R_{\max}$**: genuinely intrinsic 1:1 kinetics remain invariant, whereas mass-transport-limited rates speed up toward their true values.

## Fully worked example

Characterize the benign synthetic scaffold binder `SynBind-1` interacting with a model target tag at $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$), with measured SPR rate constants $k_{\mathrm{on}} = 2.50 \times 10^{5}\ \mathrm{M^{-1}s^{-1}}$, $k_{\mathrm{off}} = 5.00 \times 10^{-3}\ \mathrm{s}^{-1}$, and chip capacity $R_{\max} = 100.0\ \mathrm{RU}$:

1. **Equilibrium dissociation constant $K_D$ and standard binding free energy $\Delta G^\circ_{\mathrm{bind}}$:**

$$\begin{aligned}
K_D &= \frac{k_{\mathrm{off}}}{k_{\mathrm{on}}} = \frac{5.00 \times 10^{-3}\ \mathrm{s}^{-1}}{2.50 \times 10^{5}\ \mathrm{M^{-1}s^{-1}}} = 2.00 \times 10^{-8}\ \mathrm{M} = 20.0\ \mathrm{nM}, \\
\Delta G^\circ_{\mathrm{bind}} &= 2.47897 \ln\!\left(\frac{2.00 \times 10^{-8}}{1.0}\right) = 2.47897 \times (-17.7275) = -43.95\ \mathrm{kJ/mol}.
\end{aligned}$$

   (For a tighter affinity variant with $k_{\mathrm{on}} = 4.00 \times 10^{5}\ \mathrm{M^{-1}s^{-1}}$ and $k_{\mathrm{off}} = 2.00 \times 10^{-3}\ \mathrm{s}^{-1}$, $K_D$ drops to $5.00\ \mathrm{nM}$.)

2. **SPR association rate $k_{\mathrm{obs}}$ at $[L] = 60.0\ \mathrm{nM}$ and dissociation half-life $t_{1/2}$:**

$$\begin{aligned}
k_{\mathrm{obs}}(60.0\ \mathrm{nM}) &= (2.50 \times 10^{5})(6.00 \times 10^{-8}) + 5.00 \times 10^{-3} \\
&= 0.0150 + 0.0050 = 0.0200\ \mathrm{s}^{-1}, \\
\tau_{\mathrm{res}} &= \frac{1}{5.00 \times 10^{-3}} = 200.0\ \mathrm{s}, \\
t_{1/2} &= \frac{\ln 2}{5.00 \times 10^{-3}} = \frac{0.69315}{5.00 \times 10^{-3}} = 138.6\ \mathrm{s}.
\end{aligned}$$

3. **Equilibrium binding isotherm coordinates across analyte concentrations:**
   Evaluating $\theta([L]) = [L] / (20.0 + [L])$ across $[L] = 5.0, 20.0, 80.0\ \mathrm{nM}$ gives:

$$\begin{aligned}
\theta(5.0\ \mathrm{nM}) &= \frac{5.0}{25.0} = 0.2000\ (20.0\%,\ R_{\mathrm{eq}} = 20.0\ \mathrm{RU}), \\
\theta(20.0\ \mathrm{nM}) &= \frac{20.0}{40.0} = 0.5000\ (50.0\%,\ R_{\mathrm{eq}} = 50.0\ \mathrm{RU}), \\
\theta(80.0\ \mathrm{nM}) &= \frac{80.0}{100.0} = 0.8000\ (80.0\%,\ R_{\mathrm{eq}} = 80.0\ \mathrm{RU}).
\end{aligned}$$

4. **Diagnosing solution ligand depletion:**
   If a solution fluorescence-polarization assay measures `SynBind-1` ($K_D = 20.0\ \mathrm{nM}$) using receptor concentration $[R]_T = 50.0\ \mathrm{nM}$ and naive total ligand $[L]_T$, half-maximal saturation shifts from $20.0\ \mathrm{nM}$ up to $K_D + \frac{1}{2}[R]_T = 45.0\ \mathrm{nM}$—overestimating $K_D$ by $2.25$-fold unless analyzed with the quadratic Morrison equation!

## Regimes, model breakdown and biosafety/non-clinical scope

The 1:1 Langmuir binding model assumes homogeneous monomeric binding sites, instantaneous conformational equilibration, and negligible rebinding or avidity. It breaks down systematically in four real characterization settings:
- **Bivalent avidity artifacts:** Flowing a dimeric analyte (such as an IgG or homodimeric tag) over an immobilized surface allows simultaneous two-arm tethering, depressing apparent $k_{\mathrm{off}}$ by orders of magnitude relative to monovalent intrinsic affinity; flipping the orientation (immobilizing the dimer and flowing monomeric analyte) restores true 1:1 kinetics.
- **Two-state conformational change (induced fit / conformational selection):** When initial encounter is followed by a slow structural rearrangement ($R + L \rightleftharpoons RL \rightleftharpoons RL^*$), association and dissociation curves display bi-exponential residuals and injection-time-dependent dissociation rates.
- **Surface heterogeneity and non-specific matrix sticking:** Random amine coupling creates mixed immobilization orientations with heterogeneous apparent $K_D$ distributions; site-specific affinity capture avoids this distortion.
- **Enthalpy–entropy compensation:** Measuring $K_D$ at a single temperature yields $\Delta G^\circ_{\mathrm{bind}}$ but cannot resolve $\Delta H^\circ_{\mathrm{bind}}$ from $-T\Delta S^\circ_{\mathrm{bind}}$, which requires isothermal titration calorimetry (ITC) or multi-temperature van 't Hoff analysis.

All binder affinities, SPR sensorgrams, and synthetic scaffold parameters (`SynBind-1`) in this module are strictly benign `synthetic-original` teaching abstractions. This content is unreviewed, formative-only, non-clinical, and non-GMP; it contains zero wet-lab biosensor protocols, zero clinical dosing or pharmacokinetic claims, and zero therapeutic efficacy claims.
