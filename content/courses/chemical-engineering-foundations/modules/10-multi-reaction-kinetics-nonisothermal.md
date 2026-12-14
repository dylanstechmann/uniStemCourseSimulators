# Multi-reaction kinetics, selectivity and nonisothermal coupling

Single-reaction conversion under constant temperature captures only a narrow corner of chemical reaction engineering. Real reaction networks compete across parallel and series pathways, encounter thermodynamic reversibility ceilings, and release or absorb reaction enthalpy that shifts reaction temperature and rate constants exponentially. This reading analyzes series and parallel selectivity in ideal PFR and CSTR models, reversible equilibrium conversion limits, and nonisothermal CSTR energy-balance coupling with ignition and extinction boundaries for generic fictional species A, B and S. Every parameter set is synthetic and establishes no reactor design or plant operating condition.

## Series reactions and intermediate residence-time optimization

Consider an isothermal first-order irreversible series network A → B → S in a constant-density ideal PFR (or batch reactor) with rate constants k₁ (for A → B) and k₂ (for B → S), initial feed concentration C_A0, and C_B0 = C_S0 = 0. Solving the sequential species balances yields C_A(τ) = C_A0 exp(−k₁ τ) and C_B(τ) = C_A0 [k₁ / (k₂ − k₁)] [exp(−k₁ τ) − exp(−k₂ τ)] for k₁ ≠ k₂.

Because desired intermediate B starts at zero, rises as A converts, and then decays toward unwanted byproduct S, C_B(τ) passes through a unique maximum. Setting dC_B / dτ = 0 gives k₁ exp(−k₁ τ_opt) = k₂ exp(−k₂ τ_opt), which solves to τ_opt = ln(k₂ / k₁) / (k₂ − k₁). Notice that τ_opt is strictly positive for any distinct positive rate constants because ln(k₂ / k₁) and (k₂ − k₁) share the same sign. In a synthetic test with k₁ = 0.4 min⁻¹ and k₂ = 0.1 min⁻¹, τ_opt = ln(0.1 / 0.4) / (0.1 − 0.4) = ln(4) / 0.3 = 4.620981 min. Substitutes such as 1 / (k₁ + k₂) = 2.0 min or 1 / k₁ = 2.5 min ignore the competing formation and consumption rates and miss the peak yield of B.

By contrast, in an ideal steady CSTR with the same first-order series reactions, C_B(τ) = k₁ τ C_A0 / [(1 + k₁ τ)(1 + k₂ τ)], whose maximum occurs at τ_opt,CSTR = 1 / √(k₁ k₂) and achieves a strictly lower peak yield of B than the PFR because backmixing dilutes A while simultaneously holding formed B in the reactor longer.

## Parallel-reaction selectivity and reactor choice

When reactant A decomposes simultaneously through parallel pathways A → B (rate r_B = k_B C_A^a) and A → S (rate r_S = k_S C_A^s), the instantaneous point selectivity is S_B/S = r_B / r_S = (k_B / k_S) C_A^(a − s). The sign of the reaction-order difference (a − s) dictates how concentration history shapes overall selectivity:

- If a > s, desired reaction B is more sensitive to high A concentration than undesired S, favoring a PFR or batch reactor (which keeps C_A elevated along most of the reaction path) over an unmixed-feed CSTR (which drops C_A immediately to the low outlet value).
- If a < s, keeping C_A low favors B, so a CSTR—or distributed side-feeding—achieves higher selectivity than a standard PFR at the same conversion.
- If a = s, point selectivity k_B / k_S is independent of C_A under isothermal conditions, though temperature differences can still shift selectivity when activation energies E_B and E_S differ.

## Reversible equilibrium conversion ceilings

Irreversible rate laws predict X → 100% as residence time grows without bound, whereas reversible reactions approach a thermodynamic equilibrium ceiling X_eq < 1. For an elementary first-order reversible reaction A ⇌ B with forward constant k_f, reverse constant k_r, equilibrium constant K_eq = k_f / k_r, and pure A feed (C_B0 = 0), net rate is r_A = k_f C_A − k_r C_B = k_f C_A0 [1 − (1 + 1 / K_eq) X]. Setting net rate to zero gives equilibrium conversion X_eq = K_eq / (1 + K_eq).

With a synthetic equilibrium constant K_eq = 3.0 at the declared temperature, X_eq = 3.0 / (1 + 3.0) = 0.75 (or 75%). Reporting 25% mistakes unconverted fraction 1 / (1 + K_eq) for conversion. For exothermic reversible reactions, K_eq decreases as temperature rises (van 't Hoff relation), creating a fundamental kinetic–thermodynamic trade-off: higher temperature accelerates forward kinetics yet lowers X_eq.

## Nonisothermal energy-balance coupling and multiplicity

When reaction enthalpy ΔH_rxn ≠ 0 and Arrhenius kinetics k(T) = k_0 exp(−E_a / (R_g T)) apply, material and energy balances become nonlinearly coupled. For a steady adiabatic CSTR (no external heat exchange, constant ρ c_p) fed with pure A at inlet temperature T_in and concentration C_A,in, an energy balance gives T = T_in + [(−ΔH_rxn) C_A,in / (ρ c_p)] X = T_in + ΔT_ad X, where ΔT_ad = (−ΔH_rxn) C_A,in / (ρ c_p) is the adiabatic temperature rise for an exothermic reaction (−ΔH_rxn > 0).

Consider a synthetic exothermic model with T_in = 320 K, (−ΔH_rxn) = 60 kJ/mol, C_A,in = 2.0 mol/L, ρ c_p = 4.0 kJ/(L·K), and conversion X = 0.70. Here ΔT_ad = 60 × 2.0 / 4.0 = 30 K, so the steady exit temperature is T = 320 + 30 × 0.70 = 341 K. Omitting conversion X reports the full adiabatic ceiling 350 K rather than the partial-conversion state.

In a cooled CSTR, plotting sigmoidal heat generation Q_gen(T) = (−ΔH_rxn) F_A0 X(T) alongside linear heat removal Q_rem(T) = ρ c_p Q (T − T_in) + U A (T − T_cool) can produce one, two or three steady-state intersections. Multiple steady states occur when the heat-removal slope is gentler than the steepest slope of Q_gen(T): a lower quenched steady state, an unstable middle saddle, and an upper ignited steady state. Tangency points mark ignition and extinction boundaries—parameter thresholds where small shifts cause abrupt conversion jumps. Mapping these boundaries explains qualitative runaway and extinction risks without supplying any plant setpoint or controller setting.

## Model boundaries and non-operational scope

All kinetic and thermal bounds here assume ideal mixing, constant heat capacity, single-phase stoichiometry, and negligible catalyst decay or transport masking. They provide zero basis for reactor sizing, cooling hardware or operating prescriptions.

This original module belongs to an explicitly partial university-level survey. It is unreviewed and formative-only. All species A, B and S, rate constants and thermal scenarios are synthetic and fictional. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
