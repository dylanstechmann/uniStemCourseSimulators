# Case Analysis: Model Discrimination and Parameter Identifiability

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Scalar Degeneracy in Drift-Flux, Void Swelling, and Fuel Conduction

Matching a single scalar observation rarely identifies underlying mechanistic parameters uniquely:
- **Drift-flux $(C_0, V_{gj})$ degeneracy:** At one fixed total volumetric flux $j$, the Zuber–Findlay relation $\langle \alpha \rangle = \langle j_g \rangle / (C_0 j + V_{gj})$ constrains only the linear combination $C_0 j + V_{gj}$. An elevated distribution factor $C_0$ paired with small drift $V_{gj}$ can predict the exact same $\langle \alpha \rangle$ as a lower $C_0$ paired with large $V_{gj}$ at a single flow condition.
- **Void swelling $(S_0, \text{dpa}_0)$ degeneracy:** Observing one cumulative swelling value $\Delta V / V_0$ at a single dose $\text{dpa}_1 > \text{dpa}_0$ fixes only the product $S_0(\text{dpa}_1 - \text{dpa}_0)$, leaving incubation threshold $\text{dpa}_0$ and steady-state slope $S_0$ confounded.
- **Fuel conductivity $(f_p, h_g)$ degeneracy:** At a single linear heat rate $q'$, centerline temperature $T_{cl}$ depends on both gap conductance $h_g$ (which sets pellet surface $T_s$) and fuel porosity factor $f_p$ (which amplifies the exponential conductivity integral).

## 2. Orthogonal Perturbations That Break Degeneracy

To separate confounded parameter pairs mathematically:
1. **Sweep total superficial velocity $j$** across low and high flow rates: plotting $\langle j_g \rangle / \langle \alpha \rangle$ versus $j$ yields slope $C_0$ and intercept $V_{gj}$.
2. **Sample swelling at multiple cumulative doses** $(\text{dpa}_1, \text{dpa}_2)$ above incubation: slope $(\Delta S / \Delta \text{dpa})$ isolates $S_0$ and horizontal intercept yields $\text{dpa}_0$.
3. **Vary linear heat rate $q'$ and coolant temperature** independently, or inspect pellet microstructure radii to separate linear gap drop $q'/(2\pi R_f h_g)$ from exponential fuel integral scaling.

## 3. Worked Example: Synthetic Drift-Flux Model Discrimination (`DF1` vs. `DF2`)

Consider two competing Zuber–Findlay models at fixed superficial vapor fraction $j_g / j = 0.720$:
- Model `DF1`: $C_0 = 1.05$, $V_{gj} = 0.45\text{ m/s}$.
- Model `DF2`: $C_0 = 1.25$, $V_{gj} = 0.10\text{ m/s}$.

At low mixture flux $j = 1.75\text{ m/s}$ ($j_g = 1.260\text{ m/s}$), **both** models satisfy $C_0 j + V_{gj} = 2.2875\text{ m/s}$ and predict identical void fraction $\langle \alpha \rangle = 1.260 / 2.2875 = 0.55082$! However, raising total flux to $j = 4.00\text{ m/s}$ ($j_g = 2.880\text{ m/s}$):
- `DF1`: $C_0 j + V_{gj} = 4.650\text{ m/s} \implies \alpha_1 = 2.880 / 4.650 = 0.61935$.
- `DF2`: $C_0 j + V_{gj} = 5.100\text{ m/s} \implies \alpha_2 = 2.880 / 5.100 = 0.56471$.
The two models separate cleanly by $|\alpha_1 - \alpha_2| = 0.05465$ ($5.47$ percentage points in void fraction).

## 4. Assumptions and Boundaries

Mathematical parameter identifiability across synthetic curves is strictly an analytical modeling diagnostic; it does not establish physical facility calibration, NRC regulatory qualification, operational scram procedures, or human radiation protection limits.


## 5. Deriving the Drift-Flux Identification Problem

The Zuber–Findlay relation can be written as

$$\langle\alpha\rangle=\frac{\langle j_g\rangle}{C_0\langle j\rangle+V_{gj}}.$$

For a fixed total volumetric flux $j$ and a fixed vapor fraction $j_g/j$, the denominator is the only unknown combination. Define $y=j_g/\alpha$. Then $y=C_0j+V_{gj}$, which is linear in $j$ with slope $C_0$ and intercept $V_{gj}$. One flow condition gives one point and therefore one equation in two unknowns. The pair is not identifiable from that point, no matter how precisely the void fraction is measured. This is a structural degeneracy, not a statistical accident.

Two flow conditions give two equations. Subtracting them eliminates the intercept:

$$C_0=\frac{y_2-y_1}{j_2-j_1},\qquad V_{gj}=y_1-C_0j_1.$$

For the synthetic example, $j_1=1.75\ \mathrm{m/s}$, $j_{g1}=1.260\ \mathrm{m/s}$, and $\alpha_1=0.55082$, so $y_1=2.2875\ \mathrm{m/s}$. At $j_2=4.00\ \mathrm{m/s}$ and $j_{g2}=2.880\ \mathrm{m/s}$, model DF1 gives $\alpha_2=0.61935$ and $y_2=4.650\ \mathrm{m/s}$. The recovered slope is $(4.650-2.2875)/(4.00-1.75)=1.05$ and the intercept is $2.2875-1.05(1.75)=0.45\ \mathrm{m/s}$, exactly the DF1 parameters. Model DF2 gives $y_2=5.100\ \mathrm{m/s}$, slope $1.25$ and intercept $0.10\ \mathrm{m/s}$. The two models separate because their slopes differ, not because either point is more precise.

The conditioning of this inverse problem depends on the spacing of the flow points. If $j_2$ is only 2% above $j_1$, the denominator is small and a small error in either void fraction produces a large error in $C_0$. A useful measurement design maximizes the leverage in $j$ while staying within the validity of the drift-flux model. It also measures $j_g$ independently, because the ratio $j_g/j$ is itself an input and an error in quality propagates directly into $y$.

## 6. Swelling and Fuel-Conduction Degeneracy

The swelling model is piecewise linear:

$$\frac{\Delta V}{V_0}=S_0\max(0,\mathrm{dpa}-\mathrm{dpa}_0).$$

A single measurement above the incubation dose gives the product $S_0(\mathrm{dpa}_1-\mathrm{dpa}_0)$. A second dose gives a second product. The slope between the two points is $S_0$, and the horizontal intercept is $\mathrm{dpa}_0$. If both measurements are below the incubation dose, the model predicts zero for both and the parameters are unidentified. If both are far above the threshold, the intercept is extrapolated and its uncertainty is dominated by the leverage of the dose range. This is the same identifiability logic as the drift-flux pair, applied to a different model.

The fuel-conduction model has a similar structure. At a single linear heat rate, the centerline temperature depends on the surface temperature, the gap conductance, the porosity factor, and the conductivity coefficients. A measurement of $T_{cl}$ and $T_s$ at one power gives a combined resistance, not separate gap and fuel properties. Varying $q'$ tests the exponential form, but it does not separate $h_g$ from $f_p$ if both are allowed to vary. Varying pellet radius changes the gap term as $1/R_f$ while leaving the uniform-generation fuel term independent of $R_f$; that is an orthogonal geometric probe. Varying coolant flow changes the film term without changing the fuel integral. A well-designed experiment chooses perturbations that move one term much more than the others.

## 7. Model Discrimination Versus Parameter Estimation

There is a difference between choosing among competing model forms and estimating parameters within one form. The drift-flux example is a model-discrimination problem: both models can fit one point exactly, but their slopes differ at a second point. The swelling example is a parameter-estimation problem within a declared piecewise model: the data determine a slope and an intercept only if the dose range spans the threshold. The fuel example mixes both: a second power level can reject a constant-conductivity model, while a radius sweep can estimate the gap term within an accepted model.

A reviewer should ask which question is being answered. If the goal is prediction at a new flow condition, the model form matters and a single calibrated point is not enough. If the goal is to report a parameter with an uncertainty, the experimental design must make the parameter identifiable and the uncertainty must include the correlation between fitted terms. A table of nominal values without that information can look precise while being non-identifiable.

## 8. Worked Cross-Check and Limits

A useful cross-check is to substitute the recovered parameters back into the original equations at both flow points. For DF1, $C_0j_1+V_{gj}=1.05(1.75)+0.45=2.2875$ and $C_0j_2+V_{gj}=1.05(4.00)+0.45=4.650$, reproducing both void fractions. For DF2, the same substitution gives 2.2875 and 5.100. The residuals are zero by construction because the synthetic data were generated from the models. With real data, the residuals would reveal whether the linear form is adequate and whether the two points are consistent with a single pair of parameters.

The limits are important. The drift-flux model assumes a fully developed, one-dimensional flow with a single slip relation; it does not resolve local recirculation, entrance effects, or flow-regime transitions. The swelling model assumes a linear post-incubation regime and no annealing. The conduction model assumes constant properties and a fixed porosity factor. None of these models establishes a facility calibration, a regulatory qualification, an operational limit, or a human radiation-protection criterion. The value of the exercise is the discipline of asking which parameters a measurement can and cannot identify.
