# Module 11: Preclinical Compartmental Delivery Kinetics & Mass Balance (Non-Clinical)

**Scope notice:** This module uses synthetic non-clinical two-compartment bookkeeping models strictly for quantitative mass-balance education. It explicitly excludes human dosing, clinical trial design, allometric human scaling, therapeutic efficacy claims, GMP specifications, and regulatory pharmacokinetics.

## Learning objectives

1. Formulate linear two-compartment mass-balance differential equations and derive their distribution ($\alpha$) and elimination ($\beta$) eigenvalues.
2. Derive exact biexponential area under the curve ($\text{AUC}_{0\to\infty}$), systemic clearance ($\text{CL} = D_0 / \text{AUC}$), and cumulative target delivery efficiency ($\eta_{\text{target}}$) from mass conservation.
3. Connect whole-body compartmental delivery efficiency to multiplicative serial delivery bottlenecks while maintaining strict non-clinical scope boundaries.

## Two-compartment synthetic mass balance

To audit where an injected nanocarrier dose actually travels over time, model an idealized synthetic bolus of total payload mass $D_0 \equiv M_0$ introduced at $t = 0$ into a central vascular compartment (payload mass $A_1(t)$, apparent volume $V_1$, plasma concentration $C_1(t) = A_1(t)/V_1$). Reversible first-order exchange transfers carriers into and back out of a peripheral target-tissue compartment (mass $A_2(t)$, rate constants $k_{12}$ and $k_{21}$), while irreversible systemic clearance (renal plus MPS sinks) removes mass from compartment $1$ at rate $k_{10}$ and irreversible target cellular uptake/retention removes mass from compartment $2$ at rate $k_{20}$:

$$\frac{dA_1}{dt} = -(k_{10} + k_{12}) A_1 + k_{21} A_2, \qquad \frac{dA_2}{dt} = k_{12} A_1 - (k_{21} + k_{20}) A_2,$$

with initial conditions $A_1(0) = M_0$ and $A_2(0) = 0$. At every instant $t \ge 0$, strict mass conservation across compartments and cumulative irreversible sinks requires:

$$M_0 = A_1(t) + A_2(t) + \underbrace{k_{10}\int_0^t A_1(s)\,ds}_{M_{\text{elim}}(t)} + \underbrace{k_{20}\int_0^t A_2(s)\,ds}_{M_{\text{retained}}(t)}.$$

## First-Principles Derivation

### Eigenvalue decomposition ($\alpha, \beta$) of the linear two-compartment matrix

Write the coupled linear system in matrix form $\frac{d\mathbf{A}}{dt} = \mathbf{M}\mathbf{A}$ with state vector $\mathbf{A} = [A_1,\,A_2]^T$:

$$\mathbf{M} = \begin{pmatrix} -(k_{10} + k_{12}) & k_{21} \\ k_{12} & -(k_{21} + k_{20}) \end{pmatrix}.$$

Seeking exponential modes $e^{-\lambda t}$ (so $-\lambda$ is an eigenvalue of $\mathbf{M}$) yields the characteristic quadratic equation $\det(\mathbf{M} + \lambda \mathbf{I}) = 0$:

$$\lambda^2 - \underbrace{\left(k_{10} + k_{12} + k_{21} + k_{20}\right)}_{\alpha + \beta}\,\lambda + \underbrace{\left[k_{10}(k_{21} + k_{20}) + k_{12} k_{20}\right]}_{\alpha\beta} = 0.$$

Because the trace-negated sum $S = k_{10} + k_{12} + k_{21} + k_{20} > 0$, determinant $\Delta = k_{10}(k_{21} + k_{20}) + k_{12} k_{20} > 0$, and discriminant $S^2 - 4\Delta = \left[(k_{10} + k_{12}) - (k_{21} + k_{20})\right]^2 + 4 k_{12} k_{21} > 0$ strictly, the two hybrid macro-rate constants are always real, positive, and distinct ($\alpha > \beta > 0$):

$$\alpha, \beta = \frac{S \pm \sqrt{S^2 - 4\Delta}}{2}.$$

Consequently, central plasma concentration decays biexponentially:

$$C_1(t) = A e^{-\alpha t} + B e^{-\beta t}, \qquad C_1(0) = A + B = \frac{M_0}{V_1},$$

where $\alpha$ governs the fast initial vascular-to-tissue distribution phase and $\beta$ governs the slow terminal elimination phase. Notice an essential caveat: $\alpha$ and $\beta$ are **hybrid** combinations of all four micro-constants—neither equals $k_{10}$ alone unless $k_{12} = 0$.

### Exact $\text{AUC}_{0\to\infty}$, clearance ($\text{CL} = D_0 / \text{AUC}$), and target delivery efficiency ($\eta_{\text{target}}$)

Integrating $C_1(t)$ analytically from $t = 0$ to $\infty$ yields the total plasma exposure **area under the curve**:

$$\text{AUC}_{0\to\infty} = \int_0^\infty \left(A e^{-\alpha t} + B e^{-\beta t}\right) dt = \frac{A}{\alpha} + \frac{B}{\beta}.$$

How does $\text{AUC}_{0\to\infty}$ relate directly to micro-constants and dose $D_0 \equiv M_0$? Integrate both compartment ODEs from $t = 0$ to $\infty$ using boundary conditions $A_1(0) = M_0$, $A_2(0) = 0$, and $A_1(\infty) = A_2(\infty) = 0$:

$$-M_0 = -(k_{10} + k_{12}) I_1 + k_{21} I_2, \qquad 0 = k_{12} I_1 - (k_{21} + k_{20}) I_2,$$

where $I_1 \equiv \int_0^\infty A_1(t)\,dt = V_1\,\text{AUC}_{0\to\infty}$ and $I_2 \equiv \int_0^\infty A_2(t)\,dt$. From the second integrated identity:

$$I_2 = \frac{k_{12}}{k_{21} + k_{20}}\,I_1.$$

Substituting $I_2$ into the first identity solves immediately for $I_1$ and total systemic clearance $\text{CL} \equiv D_0 / \text{AUC}_{0\to\infty}$:

$$M_0 = \left(k_{10} + \frac{k_{12} k_{20}}{k_{21} + k_{20}}\right) I_1 \implies \text{CL} \equiv \frac{M_0}{\text{AUC}_{0\to\infty}} = V_1 \left(k_{10} + \frac{k_{12} k_{20}}{k_{21} + k_{20}}\right) = V_1\,\frac{\Delta}{k_{21} + k_{20}}.$$

Notice that $\text{CL} = V_1 k_{10}$ holds only when $k_{20} = 0$; when target uptake is irreversible ($k_{20} > 0$), clearance equals the sum of central elimination clearance ($V_1 k_{10}$) plus net target extraction clearance.

Now derive the cumulative **target delivery efficiency** $\eta_{\text{target}} = M_{\text{retained},\infty} / M_0$:

$$\eta_{\text{target}} = \frac{k_{20} I_2}{M_0} = \frac{k_{12} k_{20}}{k_{21} + k_{20}}\,\frac{V_1\,\text{AUC}_{0\to\infty}}{M_0} = \left(\frac{k_{12} k_{20}}{k_{21} + k_{20}}\right)\frac{V_1}{\text{CL}} = \frac{k_{12} k_{20}}{k_{10}(k_{21} + k_{20}) + k_{12} k_{20}}.$$

A complementary temporal summary is the **mean residence time** ($\text{MRT}$) of intact carriers in the central plasma pool, obtained from the ratio of the first moment ($\text{AUMC}_{0\to\infty} = \int_0^\infty t\,C_1(t)\,dt$) to the zeroth moment ($\text{AUC}_{0\to\infty}$):

$$\text{AUMC}_{0\to\infty} = \frac{A}{\alpha^2} + \frac{B}{\beta^2}, \qquad \text{MRT} = \frac{\text{AUMC}_{0\to\infty}}{\text{AUC}_{0\to\infty}} = \frac{A/\alpha^2 + B/\beta^2}{A/\alpha + B/\beta}.$$

Comparing $\text{MRT}$ against the target retention ratio $\frac{k_{20}}{k_{21} + k_{20}}$ clarifies why prolonging systemic circulation alone produces diminishing returns unless tissue extravasation ($k_{12}$) and cellular trapping ($k_{20}$) remain active.

Inspect the closed-form efficiency $\eta_{\text{target}}$ carefully! Even before accounting for burst loss $(1 - f_{\text{burst}})$, corona ligand masking ($f_{\text{exposed}}$), or intracellular endosomal escape ($Y_{\text{esc}}$), whole-organ delivery efficiency $\eta_{\text{target}}$ acts as a **multiplicative bottleneck** with serial delivery stages:

$$Y_{\text{cytosolic,total}} = (1 - f_{\text{burst}})\,\eta_{\text{target}}\,Y_{\text{esc}}.$$

If systemic MPS clearance $k_{10}$ vastly exceeds effective target capture $\frac{k_{12} k_{20}}{k_{21} + k_{20}}$, then $\eta_{\text{target}}$ sits near $1\text{–}3\%$—and multiplying by a $5\%$ endosomal escape yield leaves less than $0.15\%$ of total injected mass reaching the target cytosol.

## Worked numerical check

Consider a synthetic non-clinical bolus $M_0 = 100\text{ }\mu\text{g}$ in $V_1 = 2.0\text{ mL}$ following $C_1(t) = 32.0\,e^{-1.60 t} + 18.0\,e^{-0.15 t}\text{ }\mu\text{g/mL}$ ($t$ in hours):
- **Initial consistency:** $C_1(0) = 32.0 + 18.0 = 50.0\text{ }\mu\text{g/mL} = 100\text{ }\mu\text{g} / 2.0\text{ mL}$.
- **Exposure and clearance:** $\text{AUC}_{0\to\infty} = \frac{32.0}{1.60} + \frac{18.0}{0.15} = 20.0 + 120.0 = 140.0\text{ }\mu\text{g}\cdot\text{h/mL}$, so $\text{CL} = \frac{100}{140.0} = 0.7143\text{ mL/h}$. Notice that the terminal phase contributes $120.0 / 140.0 = 85.7\%$ of total exposure even though $B = 18.0 < A = 32.0$.
- **Target efficiency:** With $k_{12} = 0.040\text{ h}^{-1}$, $k_{21} = 0.080\text{ h}^{-1}$, and $k_{20} = 0.020\text{ h}^{-1}$:

$$\eta_{\text{target}} = \left(\frac{0.040 \times 0.020}{0.080 + 0.020}\right)\left(\frac{2.0}{0.7143}\right) = (0.0080)(2.80) = 2.24\%.$$

## Quantitative Scaling & Design Trade-Off Table

Sensitivity of eigenvalues, exposure, clearance, and target delivery efficiency across four synthetic micro-rate perturbations ($M_0 = 100\text{ }\mu\text{g}$, $V_1 = 2.0\text{ mL}$).

| Synthetic Parameter Regime ($k_{10}, k_{12}, k_{21}, k_{20}$ in $\text{h}^{-1}$) | Fast $\alpha$ ($\text{h}^{-1}$) | Slow $\beta$ ($\text{h}^{-1}$) | $\text{AUC}_{0\to\infty}$ ($\mu\text{g}\cdot\text{h/mL}$) | $\text{CL}$ ($\text{mL/h}$) | Target Efficiency $\eta_{\text{target}}$ (%) | Compartmental Bottleneck Diagnosis |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Fast MPS clearance ($1.20, 0.04, 0.08, 0.02$) | 1.243 | 0.0972 | 41.4 | 2.416 | 0.66 | High $k_{10}$ drains plasma before extravasation; $<1\%$ reaches target |
| Baseline stealth ($0.40, 0.04, 0.08, 0.02$) | 0.449 | 0.0908 | 122.5 | 0.816 | 1.96 | $3\times$ lower $k_{10}$ triples $\text{AUC}$ and $\eta_{\text{target}}$, yet washout $k_{21}$ limits yield |
| Enhanced extravasation ($0.40, 0.12, 0.08, 0.02$) | 0.542 | 0.0783 | 117.9 | 0.848 | 5.66 | Tripling $k_{12}$ nearly triples $\eta_{\text{target}}$ while barely shifting plasma $\text{AUC}$ |
| Enhanced uptake/retention ($0.40, 0.04, 0.08, 0.08$) | 0.451 | 0.1490 | 119.0 | 0.840 | 4.76 | Raising $k_{20}$ shifts target capture ratio $\frac{k_{20}}{k_{21}+k_{20}}$ from $20\%$ to $50\%$ |

## Common mistakes

- Computing biexponential exposure as $(A + B)/(\alpha + \beta)$ instead of integrating each exponential separately as $A/\alpha + B/\beta$.
- Confusing concentration metrics (such as $\%$ injected mass per gram of tissue) with the dimensionless cumulative mass fraction $\eta_{\text{target}}$.
- Equating a long plasma half-life (low $k_{10}$, high $\text{AUC}$) with high target delivery when washout ($k_{21}$) vastly exceeds irreversible retention ($k_{20}$).
- Extrapolating synthetic preclinical compartmental curves to human dosing, clinical trial protocols, or regulatory equivalence—all strictly outside the scope of this package.

## Comparator link

Compare compartmental engineering systems analysis with [MIT OCW 20.380J](https://ocw.mit.edu/courses/20-380j-biological-engineering-design-spring-2010/pages/syllabus/).
