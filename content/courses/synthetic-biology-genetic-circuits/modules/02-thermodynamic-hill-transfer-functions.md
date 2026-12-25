# Thermodynamic & Hill Transcription Transfer Functions, Dynamic Range & Leakiness

## Learning aims

Digital and analog synthetic genetic circuits rely on transcriptional transfer functions that map an input transcription-factor concentration—an activator $[A]$ or repressor $[R]$—into a steady-state promoter output $y$ (typically reported in $\mathrm{RPU}$ or $\mathrm{nM}$). Building predictive multi-layer logic gates (such as NOT, NOR, and NAND inverters) requires deriving transfer curves from both statistical mechanics (Boltzmann promoter-state weights) and cooperative mass-action Hill kinetics, explicitly retaining basal transcriptional leakiness $y_{\min}$. In this module we derive the thermodynamic occupancy model and Hill transfer functions, quantify dynamic range, ultrasensitivity spans, and input-output impedance matching across cascaded transcriptional gates, and examine fundamental trade-offs between repression tightness, cooperativity, and repressor sequestration.

## Statistical mechanics of promoter occupancy and leakiness

Consider a regulated bacterial promoter whose operator site can exist in two simplified thermodynamic microstates: unbound (free to recruit RNA polymerase, contributing statistical weight $1$) or occupied by a repressor molecule $R$ (sterically blocking polymerase initiation, contributing weight $w_R$). Using the canonical ensemble with $R$ repressor copies partitioned across $N_{\mathrm{NS}}$ nonspecific chromosomal background sites (each with reference binding energy $0$) and a single specific operator site with binding energy difference $\Delta \varepsilon = \varepsilon_{\mathrm{op}} - \varepsilon_{\mathrm{NS}} < 0$ (in units of $k_B T$):

$$w_R = \frac{R}{N_{\mathrm{NS}}} \exp\!\left(-\frac{\Delta \varepsilon}{k_B T}\right) = \frac{R}{K_d}, \qquad K_d = N_{\mathrm{NS}} \exp\!\left(\frac{\Delta \varepsilon}{k_B T}\right).$$

In this thermodynamic view, tightening operator-repressor binding by just $2.30\,k_B T$ decreases the effective dissociation constant $K_d$ by a full factor of $10$, whereas increasing nonspecific genomic decoy sites $N_{\mathrm{NS}}$ raises $K_d$ linearly by pulling repressor molecules away from the operator!

When transcription occurs at maximal rate $y_{\max}$ in the unbound state and at non-zero **basal leakage rate** $y_{\min} > 0$ even when repressor occupies the operator (due to incomplete steric occlusion, transient breathing of the DNA-repressor complex, or upstream read-through), the steady-state promoter transfer curve is a convex combination of the two states.

## Derivation: Cooperative Hill transfer functions, ultrasensitivity, and impedance matching

### 1. Cooperative Hill repression and activation with basal leakiness

When $n$ transcription-factor monomers bind cooperatively (for instance, dimerization followed by operator binding or DNA looping between tandem operators), the quasi-steady-state binding reaction $P + n R \rightleftharpoons P R_n$ with overall dissociation constant $K^n = k_{\mathrm{off}} / k_{\mathrm{on}}$ yields the **repressed Hill transfer function**:

$$\begin{aligned}
y_{\mathrm{rep}}(R) &= y_{\min} + (y_{\max} - y_{\min}) \frac{K^n}{K^n + R^n} \\
&= y_{\min} + \frac{y_{\max} - y_{\min}}{1 + (R / K)^n}.
\end{aligned}$$

In the ideal zero-leak limit ($y_{\min} = 0$, $y_{\max} = V_{\max}$) with dimeric cooperativity ($n = 2$), this simplifies to the canonical rational transfer curve:

$$y_{\mathrm{ideal}}(R) = \frac{V_{\max} K^2}{K^2 + R^2}.$$

Conversely, for a cooperative **transcriptional activator** $A$ that elevates transcription from basal rate $y_{\min}$ toward maximal rate $y_{\max}$, the activating transfer function is:

$$y_{\mathrm{act}}(A) = y_{\min} + (y_{\max} - y_{\min}) \frac{A^n}{K^n + A^n}.$$

Notice two essential structural quantities defining circuit quality:
- **Dynamic range ($\mathrm{DR}$) and relative leakiness ($L_{\mathrm{rel}}$):**

$$\mathrm{DR} = \frac{y_{\max}}{y_{\min}}, \qquad L_{\mathrm{rel}} = \frac{y_{\min}}{y_{\max}} = \frac{1}{\mathrm{DR}}.$$

  A promoter with $y_{\max} = 100\ \mathrm{RPU}$ and $y_{\min} = 10\ \mathrm{RPU}$ delivers only a $10$-fold dynamic range ($10\%$ leakiness), whereas reducing basal leakage to $y_{\min} = 2\ \mathrm{RPU}$ raises $\mathrm{DR}$ to $50$-fold ($2\%$ leakiness).
- **Half-maximal midpoint ($R_{50}$):** At $R = K$, the fractional repression term equals $1/2$, so $y_{\mathrm{rep}}(K) = \frac{1}{2}(y_{\max} + y_{\min})$ regardless of Hill coefficient $n$.

### 2. Ultrasensitivity span and midpoint log-gain

How sharply does a Hill gate switch from ON to OFF? Define $R_{90}$ and $R_{10}$ as the repressor concentrations where the *modulatable* fraction $\theta_{\mathrm{rep}}(R) = K^n / (K^n + R^n)$ equals $0.90$ and $0.10$, respectively:

$$\begin{aligned}
\frac{K^n}{K^n + R_{90}^n} = 0.90 &\implies \left(\frac{R_{90}}{K}\right)^n = \frac{1}{9} \implies R_{90} = K \cdot 9^{-1/n}, \\
\frac{K^n}{K^n + R_{10}^n} = 0.10 &\implies \left(\frac{R_{10}}{K}\right)^n = 9 \implies R_{10} = K \cdot 9^{1/n}, \\
\frac{R_{10}}{R_{90}} &= 81^{1/n}.
\end{aligned}$$

For a non-cooperative monomer ($n = 1$), switching from $90\%$ ON to $10\%$ ON demands an **$81$-fold** swing in repressor concentration! Dimeric cooperativity ($n = 2$) collapses that input window to $81^{1/2} = 9$-fold, and tetrameric cooperativity ($n = 4$) narrows it to $81^{1/4} = 3$-fold.

Simultaneously, the maximum logarithmic slope (small-signal sensitivity) of an ideal zero-leak repressor at $R = K$ is:

$$\left.\frac{d \ln y_{\mathrm{ideal}}}{d \ln R}\right|_{R = K} = -\left.\frac{n R^n}{K^n + R^n}\right|_{R = K} = -\frac{n}{2}.$$

When basal leakiness $y_{\min} > 0$ is present, the actual logarithmic gain is strictly damped because the constant floor $y_{\min}$ dilutes the derivative:

$$\frac{d \ln y_{\mathrm{rep}}}{d \ln R} = -\frac{(y_{\max} - y_{\min})}{y_{\mathrm{rep}}(R)} \cdot \frac{n K^n R^n}{(K^n + R^n)^2}.$$

Leakiness therefore degrades *both* dynamic range and switching sharpness simultaneously!

### 3. Input-output impedance matching in cascaded inverters

Suppose Gate 1 (output range $[y_{\min,1}, y_{\max,1}]$) expresses repressor $R_1$ to drive Gate 2 (threshold $K_2$, Hill coefficient $n_2$, ideal output $[0, V_2]$). For Gate 2 to swing cleanly between digital HIGH and LOW states, Gate 1's output range must straddle $K_2$ symmetrically on a logarithmic axis:

$$y_{\min,1} \ll K_2 \ll y_{\max,1}, \qquad K_2^{(\mathrm{opt})} \approx \sqrt{y_{\min,1}\,y_{\max,1}}.$$

If $y_{\min,1} > K_2$, then Gate 1's basal leakage alone already keeps Gate 2 permanently repressed ("leaky-gate failure"), collapsing the cascade's downstream dynamic range regardless of how large $y_{\max,1}$ is! Conversely, if $y_{\max,1} < K_2$, Gate 1 never produces enough repressor to switch Gate 2 OFF ("under-driven failure"). Tuning RBS strength on $R_1$ shifts $y_{\min,1}$ and $y_{\max,1}$ proportionally, sliding the transfer window horizontally to match $K_2$.

## Fully worked example

Consider the synthetic inverter `INV_A` characterized in `labs/transfer-curve-rpu-synthetic.csv` with parameters $y_{\min} = 2.0\ \mathrm{RPU}$, $y_{\max} = 102.0\ \mathrm{RPU}$ (span $\Delta y = 100.0\ \mathrm{RPU}$), $K = 20.0\ \mathrm{nM}$, and Hill cooperativity $n = 2$.

1. **Dynamic range and relative leakiness:**

$$\begin{aligned}
\mathrm{DR} &= \frac{102.0}{2.0} = 51.0\text{-fold}, \\
L_{\mathrm{rel}} &= \frac{2.0}{102.0} = 0.01961\ (1.96\%).
\end{aligned}$$

2. **Evaluate the transfer curve at $R = 0, 10, 20, 40\ \mathrm{nM}$:**

$$\begin{aligned}
y(0) &= 2.0 + 100.0 \times \frac{400}{400 + 0} = 102.0\ \mathrm{RPU}, \\
y(10) &= 2.0 + 100.0 \times \frac{400}{400 + 100} = 2.0 + 80.0 = 82.0\ \mathrm{RPU}, \\
y(20) &= 2.0 + 100.0 \times \frac{400}{400 + 400} = 2.0 + 50.0 = 52.0\ \mathrm{RPU}, \\
y(40) &= 2.0 + 100.0 \times \frac{400}{400 + 1{,}600} = 2.0 + 20.0 = 22.0\ \mathrm{RPU}.
\end{aligned}$$

3. **Zero-leak reference curve ($V_{\max} = 100\ \mathrm{RPU}$, $K = 20\ \mathrm{nM}$, $n = 2$):**
   Evaluating $y_{\mathrm{ideal}}(R) = 100 \times 20^2 / (20^2 + R^2)$ gives $100.0\ \mathrm{RPU}$ at $R = 0$, $50.0\ \mathrm{RPU}$ at $R = 20\ \mathrm{nM}$, and $20.0\ \mathrm{RPU}$ at $R = 40\ \mathrm{nM}$, with $90\%$-to-$10\%$ switching concentrations $R_{90} = 20 / 3 = 6.67\ \mathrm{nM}$ and $R_{10} = 20 \times 3 = 60.0\ \mathrm{nM}$ (exact ratio $9.0$-fold).

4. **Impedance matching check for a two-gate cascade:**
   Suppose Gate 1 outputs repressor $R_1$ spanning $y_{\min,1} = 4.0\ \mathrm{nM}$ to $y_{\max,1} = 80.0\ \mathrm{nM}$, driving Gate 2 ($K_2 = 20.0\ \mathrm{nM}$, $n_2 = 2$, zero basal leak). The geometric-mean optimal threshold is $\sqrt{4.0 \times 80.0} = 17.89\ \mathrm{nM}$, close to $K_2 = 20.0\ \mathrm{nM}$. Gate 2's HIGH and LOW fractional outputs are:

$$\begin{aligned}
\theta_{\mathrm{HIGH}} &= \frac{20^2}{20^2 + 4^2} = \frac{400}{416} = 0.9615, \\
\theta_{\mathrm{LOW}} &= \frac{20^2}{20^2 + 80^2} = \frac{400}{6{,}800} = 0.0588, \\
\mathrm{DR}_{\mathrm{cascade}} &= \frac{0.9615}{0.0588} = 16.35\text{-fold}.
\end{aligned}$$

   If instead Gate 1 suffered poor repression with $y_{\min,1} = 20.0\ \mathrm{nM}$, then $\theta_{\mathrm{HIGH}}$ would collapse to $0.5000$, slashing the cascade swing nearly in half to $8.50$-fold!

## Regimes, model breakdown and biosafety/non-clinical scope

Hill and two-state thermodynamic transfer curves provide accurate steady-state summaries when repressor copy number vastly exceeds DNA operator copy number ($R_{\mathrm{total}} \gg N_{\mathrm{op}}$), repressor binding/unbinding equilibrates quickly compared to cell division, and host growth rate stays constant across the induction range. Four failure regimes commonly distort measured curves:

- **Operator titration (molecular sequestration):** On high-copy plasmids ($N_{\mathrm{op}} \sim 50$–$100$ sites per cell), free repressor $[R]_{\mathrm{free}}$ is depleted by binding to the operators themselves ($R_{\mathrm{free}} = R_{\mathrm{total}} - R_{\mathrm{bound}}$), creating an ultrasensitive threshold shift even at $n = 1$ while invalidating direct substitution of total $R$ into the Hill formula.
- **Growth-rate-induced curvature distortion:** If the expressed repressor or inducer slows host growth at high concentration, reduced dilution elevates both $R$ and reporter fluorescence, artificially inflating apparent Hill cooperativity $n$.
- **Detector saturation and autofluorescence floor:** Plate readers or flow cytometers that clip at high gain compress $y_{\max}$ (underestimating $\mathrm{DR}$), while unsubtracted cellular autofluorescence inflates apparent $y_{\min}$.
- **Cross-talk between non-orthogonal regulators:** Shared operator binding among homologous transcription factors couples unrelated branches of a logic circuit.

All promoter constants, repressor thresholds, and transfer-curve data in this module are strictly benign `synthetic-original` educational abstractions. This package is unreviewed, formative-only, non-clinical, and non-GMP, contains zero actionable wet-lab protocols, and confers no biosafety or regulatory authorization.
