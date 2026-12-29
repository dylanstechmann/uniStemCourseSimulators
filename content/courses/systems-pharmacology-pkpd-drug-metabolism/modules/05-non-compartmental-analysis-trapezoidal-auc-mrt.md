# Non-Compartmental Analysis: Trapezoidal AUC, AUMC, MRT & CL

## Learning aims

Compartmental models require choosing a specific number of exponential phases and an explicit network topology before fitting parameters. Yet real concentration-time curves often exhibit irregular absorption bumps, sparse sampling, or ambiguous secondary phases where forcing a one- or two-compartment structure introduces model-misspecification bias. **Non-Compartmental Analysis (NCA)** resolves this tension by treating a linear pharmacokinetic system through **statistical moment theory**, extracting total exposure ($\mathrm{AUC}_{0\to\infty}$), first moment ($\mathrm{AUMC}_{0\to\infty}$), Mean Residence Time ($\mathrm{MRT}$), systemic clearance ($CL$), and steady-state volume ($V_{ss}$) directly from numerical integration and terminal-slope tail extrapolation without specifying compartment count.

This module develops linear and log-linear trapezoidal integration from first principles, proves why linear trapezoids systematically overestimate convex exponential decay whereas log-linear trapezoids integrate mono-exponential segments exactly, derives exponential tail extrapolations for both $\mathrm{AUC}$ and $\mathrm{AUMC}$, establishes the model-independent identity $V_{ss} = CL \cdot \mathrm{MRT}_{\mathrm{IV}}$ for any central-elimination linear mammillary network, separates oral mean absorption time ($\mathrm{MAT}$) from systemic $\mathrm{MRT}_{\mathrm{IV}}$, and demonstrates replicate CSV quality reconciliation using `data/nca-plasma-replicates-synthetic.csv`.

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`), replicate plasma tables, and exposure integrals are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it provides zero clinical bioequivalence acceptance protocols, zero patient pharmacokinetic analyses, zero FDA/EMA regulatory submissions, and zero academic credentialing claims.

## Statistical moment theory in linear pharmacokinetics

Interpret the normalized plasma concentration-time profile following an IV bolus as a probability density function $f(t) = C(t) / \mathrm{AUC}_{0\to\infty}$ describing the distribution of individual molecule residence times inside the system. The zeroth and first statistical moments of the concentration-time curve are:

$$
\mathrm{AUC}_{0\to\infty} = \int_0^\infty C(t)\,dt, \qquad \mathrm{AUMC}_{0\to\infty} = \int_0^\infty t\,C(t)\,dt.
$$

Dividing the first moment by the zeroth moment yields the **Mean Residence Time** ($\mathrm{MRT}_{\mathrm{IV}}$, units $\mathrm{h}$)—the average time a single injected molecule spends in the body before elimination:

$$
\mathrm{MRT}_{\mathrm{IV}} = \frac{\mathrm{AUMC}_{0\to\infty}}{\mathrm{AUC}_{0\to\infty}}.
$$

Notice how cleanly statistical moments generalize compartmental metrics. For a one-compartment IV bolus $C(t) = C_0 e^{-k_e t}$, integrating by parts gives $\mathrm{AUC} = C_0 / k_e$ and $\mathrm{AUMC} = C_0 / k_e^2$, so $\mathrm{MRT}_{\mathrm{IV}} = 1 / k_e = t_{1/2} / \ln 2 \approx 1.443\,t_{1/2}$. More remarkably, for **any** linear mammillary network (two, three, or $N$ peripheral compartments) in which elimination occurs solely from the sampled central compartment, multiplying clearance by mean residence time yields exact steady-state volume of distribution:

$$
V_{ss} = CL \cdot \mathrm{MRT}_{\mathrm{IV}} = \frac{D \cdot \mathrm{AUMC}_{0\to\infty}}{\left(\mathrm{AUC}_{0\to\infty}\right)^2}.
$$

This theorem requires zero assumptions about how many peripheral tissues exist or how fast they exchange!

## Derivation: trapezoidal integration rules, tail extrapolation & oral MAT additivity

### 1. Linear versus log-linear trapezoidal integration

Between two consecutive sampling times $(t_i, C_i)$ and $(t_{i+1}, C_{i+1})$ separated by $\Delta t_i = t_{i+1} - t_i$, the **linear trapezoidal rule** approximates $C(t)$ with a straight chord:

$$
\mathrm{AUC}_{i,\mathrm{lin}} = \frac{C_i + C_{i+1}}{2}\,\Delta t_i.
$$

Because an exponential decay $C(t) = C_i e^{-\lambda (t - t_i)}$ is strictly **convex** ($d^2 C / dt^2 = \lambda^2 C > 0$), any straight chord sits strictly above the true curve, causing the linear trapezoidal rule to overestimate area systematically on every descending interval! Replacing the chord with an exact exponential interpolation across positive concentrations $C_i > C_{i+1} > 0$ yields the **log-linear trapezoidal rule**:

$$
\mathrm{AUC}_{i,\mathrm{log}} = \int_{t_i}^{t_{i+1}} C_i \exp\!\left(-\frac{\ln(C_i / C_{i+1})}{\Delta t_i}(t - t_i)\right) dt = \frac{(C_i - C_{i+1})\,\Delta t_i}{\ln(C_i / C_{i+1})}.
$$

Because $\mathrm{AUC}_{i,\mathrm{log}}$ requires $C_i > 0$, $C_{i+1} > 0$, and $C_i \neq C_{i+1}$ (blowing up or undefined at $C_1 = 0$ on an oral rise), standard NCA uses the **linear-up / log-down** hybrid algorithm: apply the linear trapezoid whenever $C_{i+1} \ge C_i$ (ascending absorption phases and flat plateaus) and apply the log-linear trapezoid whenever $C_{i+1} < C_i > 0$ (descending elimination phases).

### 2. Exponential tail extrapolations for $\mathrm{AUC}$ and $\mathrm{AUMC}$

Experimental sampling terminates at a finite last measurable time $t_{\mathrm{last}}$ with concentration $C_{\mathrm{last}}$. Estimating the terminal log-linear elimination rate constant $\lambda_z > 0$ via semi-log regression on the final terminal points allows exact analytical integration of the unobserved tail $C(t) = C_{\mathrm{last}} e^{-\lambda_z (t - t_{\mathrm{last}})}$ for $t \ge t_{\mathrm{last}}$:

$$
\mathrm{AUC}_{\mathrm{tail}} = \int_{t_{\mathrm{last}}}^\infty C_{\mathrm{last}} e^{-\lambda_z (t - t_{\mathrm{last}})}\,dt = \frac{C_{\mathrm{last}}}{\lambda_z}.
$$

Integrating $t\,C(t)$ by parts over the same tail gives the first-moment tail extrapolation:

$$
\mathrm{AUMC}_{\mathrm{tail}} = \int_{t_{\mathrm{last}}}^\infty t\,C_{\mathrm{last}} e^{-\lambda_z (t - t_{\mathrm{last}})}\,dt = \frac{t_{\mathrm{last}}\,C_{\mathrm{last}}}{\lambda_z} + \frac{C_{\mathrm{last}}}{\lambda_z^2}.
$$

Notice that $\mathrm{AUMC}_{\mathrm{tail}}$ depends inversely on $\lambda_z^2$, making $\mathrm{AUMC}$ and $\mathrm{MRT}$ far more sensitive to terminal slope noise than $\mathrm{AUC}$! Consequently, standard NCA quality audits flag any profile where the extrapolated tail fraction $\mathrm{AUC}_{\mathrm{tail}} / \mathrm{AUC}_{0\to\infty}$ exceeds $20\%$.

### 3. Oral Mean Residence Time and Mean Absorption Time ($\mathrm{MAT}$)

When a synthetic compound enters via an extravascular route (such as oral administration), each molecule spends an average time $\mathrm{MAT}$ in the absorption depot before reaching the systemic circulation, plus an average systemic time $\mathrm{MRT}_{\mathrm{IV}}$ thereafter. By linearity of expectations for independent serial residence times:

$$
\mathrm{MRT}_{\mathrm{PO}} = \mathrm{MRT}_{\mathrm{IV}} + \mathrm{MAT}.
$$

For first-order oral absorption rate constant $k_a$, mean absorption time equals $\mathrm{MAT} = 1 / k_a$. Multiplying apparent oral clearance $CL/F$ directly by $\mathrm{MRT}_{\mathrm{PO}}$ without subtracting $\mathrm{MAT}$ therefore yields $(CL/F)(\mathrm{MRT}_{\mathrm{IV}} + \mathrm{MAT}) = V_{ss}/F + (CL/F)/k_a$, which systematically overestimates $V_{ss}/F$ whenever absorption is non-instantaneous!

## Fully worked example

Reconcile five NCA calculations across synthetic `Compound X-14`, `Probe L-08`, and `Analogue K-22`, plus the replicate dataset `data/nca-plasma-replicates-synthetic.csv`:

1. **Linear trapezoidal $\mathrm{AUC}_{0\to 8}$ for `Compound X-14` at $(0.0\ \mathrm{h}, 20.0\ \mathrm{mg/L})$, $(4.0\ \mathrm{h}, 10.0\ \mathrm{mg/L})$, and $(8.0\ \mathrm{h}, 5.00\ \mathrm{mg/L})$ (and $1.5\times$ scaled variant $30.0, 15.0, 7.50\ \mathrm{mg/L}$):**
   Summing the two linear trapezoids at baseline gives:
   $$
   \mathrm{AUC}_{0\to 8,\mathrm{lin}} = \frac{20.0 + 10.0}{2}(4.0) + \frac{10.0 + 5.00}{2}(4.0) = 60.0 + 30.0 = 90.00\ \mathrm{mg\cdot h/L}.
   $$
   For the $1.5\times$ higher profile ($30.0, 15.0, 7.50\ \mathrm{mg/L}$):
   $$
   \mathrm{AUC}_{0\to 8,\mathrm{lin}} = \frac{30.0 + 15.0}{2}(4.0) + \frac{15.0 + 7.50}{2}(4.0) = 90.0 + 45.0 = 135.0\ \mathrm{mg\cdot h/L}.
   $$

2. **Exact log-linear trapezoidal $\mathrm{AUC}_{0\to 4}$ vs. linear bias on the $0\text{–}4\ \mathrm{h}$ declining segment ($20.0 \to 10.0\ \mathrm{mg/L}$):**
   $$
   \mathrm{AUC}_{0\to 4,\mathrm{log}} = \frac{(20.0 - 10.0)(4.0)}{\ln(20.0 / 10.0)} = \frac{40.0}{0.693147} = 57.71\ \mathrm{mg\cdot h/L}.
   $$
   The linear trapezoid ($60.0\ \mathrm{mg\cdot h/L}$) overestimated this single half-life interval by $+3.97\%$!

3. **Exponential tail extrapolations for `Probe L-08` ($\mathrm{AUC}_{0\to\mathrm{last}} = 84.0\ \mathrm{mg\cdot h/L}$, $t_{\mathrm{last}} = 12.0\ \mathrm{h}$, $C_{\mathrm{last}} = 4.00\ \mathrm{mg/L}$, $\lambda_z = 0.250\ \mathrm{h}^{-1}$):**
   $$
   \mathrm{AUC}_{\mathrm{tail}} = \frac{4.00}{0.250} = 16.00\ \mathrm{mg\cdot h/L} \implies \mathrm{AUC}_{0\to\infty} = 84.0 + 16.00 = 100.0\ \mathrm{mg\cdot h/L}.
   $$
   Here the extrapolated fraction is $16.0\%$ (safely below the $20\%$ warning ceiling). Evaluating the first-moment tail for the same terminal parameters gives:
   $$
   \mathrm{AUMC}_{\mathrm{tail}} = \frac{(12.0)(4.00)}{0.250} + \frac{4.00}{(0.250)^2} = 192.0 + 64.0 = 256.0\ \mathrm{mg\cdot h^2/L}.
   $$

4. **Model-independent $CL$, $\mathrm{MRT}_{\mathrm{IV}}$, and $V_{ss}$ for `Analogue K-22` ($D = 250.0\ \mathrm{mg}$, $\mathrm{AUC}_{0\to\infty} = 50.0\ \mathrm{mg\cdot h/L}$, $\mathrm{AUMC}_{0\to\infty} = 300.0\ \mathrm{mg\cdot h^2/L}$):**
   $$
   CL = \frac{250.0}{50.0} = 5.00\ \mathrm{L/h}, \qquad \mathrm{MRT}_{\mathrm{IV}} = \frac{300.0}{50.0} = 6.00\ \mathrm{h}, \qquad V_{ss} = (5.00)(6.00) = 30.00\ \mathrm{L}.
   $$

5. **Reconciling `data/nca-plasma-replicates-synthetic.csv`:**
   For `compound_x14`, the $3$ replicates at $1.0\ \mathrm{h}$ ($17.7, 18.0, 18.3\ \mathrm{mg/L}$) average to $18.00\ \mathrm{mg/L}$ and the $3$ replicates at $8.0\ \mathrm{h}$ ($5.8, 6.0, 6.2\ \mathrm{mg/L}$) average to $6.00\ \mathrm{mg/L}$. For faster-clearing `probe_l08`, the $3$ replicates at $1.0\ \mathrm{h}$ ($11.6, 12.0, 12.4\ \mathrm{mg/L}$) average to $12.00\ \mathrm{mg/L}$ and at $8.0\ \mathrm{h}$ ($2.9, 3.0, 3.1\ \mathrm{mg/L}$) average to $3.00\ \mathrm{mg/L}$.

## Regimes and model breakdown

Although NCA is called "non-compartmental," it is **not** assumption-free:

- **Strict linearity requirement:** The identities $CL = D / \mathrm{AUC}_{0\to\infty}$ and $V_{ss} = CL \cdot \mathrm{MRT}_{\mathrm{IV}}$ require linear, time-invariant clearance. Applying NCA to saturable Michaelis–Menten elimination (Module 6) produces dose-dependent apparent $CL$ and biased $V_{ss}$.
- **Central-elimination requirement for $V_{ss}$:** If substantial clearance occurs in a slow peripheral compartment rather than the sampled central plasma pool, $CL \cdot \mathrm{MRT}_{\mathrm{IV}}$ underestimates true thermodynamic $V_{ss}$.
- **Subjective $\lambda_z$ window selection:** Including early distribution points inside the terminal regression biases $\lambda_z$ high (underestimating tail area), whereas relying on noisy points near LLOQ inflates variance in both $\mathrm{AUC}_{\mathrm{tail}}$ and $\mathrm{AUMC}_{\mathrm{tail}}$.
- **Sparse sampling bias:** Even log-linear trapezoids cannot recover sharp unobserved $C_{\max}$ peaks missed between coarse sampling timestamps; sparse schedules systematically under-report true $C_{\max}$ and distort oral $\mathrm{AUC}$.

All compounds, replicate CSV tables, and NCA calculations in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, bioequivalence regulatory filing, medical advice, or credentialing claims.
