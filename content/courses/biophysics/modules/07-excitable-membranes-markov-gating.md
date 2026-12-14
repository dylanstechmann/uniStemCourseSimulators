# Excitable Membrane Energetics & Stochastic Single-Channel Markov Gating

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Membrane RC Dynamics, Cable Length Scale, and Energetic Cost of Excitation

A lipid bilayer acts electrically as a thin dielectric capacitor ($C_m \approx 1.0\ \mu\text{F/cm}^2 = 0.010\text{ F/m}^2$) in parallel with ion-channel conductances ($g_m = 1/R_m$). For a spatially uniform patch of membrane, current balance yields a first-order RC relaxation with membrane time constant $\tau_m = R_m C_m$ independent of patch area $A$ (since $R_m \propto 1/A$ and $C_m \propto A$). Along a cylindrical neurite of radius $a$, intracellular axial resistivity $R_i$ competes with specific membrane resistance $R_m^{\text{spec}}$ ($\Omega\cdot\text{m}^2$) to set the passive cable **length constant**:

$$\lambda_m = \sqrt{\frac{a\, R_m^{\text{spec}}}{2 R_i}}.$$

How many ions actually cross the membrane to swing $V_m$ by $\Delta V = 100\text{ mV}$ during an action potential? From capacitor charge $\Delta Q = C_m A \Delta V$:

$$\frac{\Delta N_{\text{ions}}}{A} = \frac{C_m \Delta V}{e} = \frac{(0.010\text{ F/m}^2)(0.10\text{ V})}{1.60218 \times 10^{-19}\text{ C}} \approx 6.24 \times 10^{15}\text{ ions/m}^2 = 6240\text{ ions/}\mu\text{m}^2.$$

In a cylindrical axon of radius $a = 1.0\ \mu\text{m}$ (volume-to-area ratio $a/2 = 0.5\ \mu\text{m}$), an internal $\text{Na}^+$ concentration of $15\text{ mM}$ equals $\sim 9.0 \times 10^6\text{ ions/}\mu\text{m}^3$, or $4.5 \times 10^6\text{ ions/}\mu\text{m}^2$ of surface area. Thus a single $100\text{ mV}$ voltage swing alters bulk intracellular concentration by less than $0.15\%$! Action potentials are energetically cheap in charge-transfer terms, though small unmyelinated fibers ($a \lesssim 0.1\ \mu\text{m}$) experience larger fractional shifts and higher $\text{Na}^+/\text{K}^+$-ATPase recovery costs ($\frac{1}{3}$ ATP per $\text{Na}^+$ extruded).

## 2. Two-State Markov Channel Gating and Dwell-Time Distributions

At the single-molecule level, an individual ion channel fluctuates stochastically between closed ($C$) and open ($O$) conformations according to a continuous-time Markov chain:

$$C \underset{k_c(V)}{\overset{k_o(V)}{\rightleftharpoons}} O.$$

Voltage dependence enters exponentially through gating charge $q_g$ moving across the membrane electric field: $k_o(V) = k_{o,0} \exp\!\left(\frac{\delta q_g V}{k_B T}\right)$, $k_c(V) = k_{c,0} \exp\!\left(-\frac{(1-\delta) q_g V}{k_B T}\right)$. At fixed voltage $V$, the steady-state open probability $P_O$ and macroscopic relaxation rate $\tau_{\text{gate}}^{-1}$ are:

$$P_O = \frac{k_o}{k_o + k_c} = \frac{1}{1 + \exp\!\left(\frac{\Delta G_0 - q_g V}{k_B T}\right)}, \qquad \tau_{\text{gate}} = \frac{1}{k_o + k_c}.$$

Because transitions are memoryless (hazard rate constant in time), the open dwell time $t_O$ and closed dwell time $t_C$ follow exponential probability density functions:

$$p_O(t) = k_c e^{-k_c t}, \qquad \langle \tau_O \rangle = \frac{1}{k_c}, \qquad p_C(t) = k_o e^{-k_o t}, \qquad \langle \tau_C \rangle = \frac{1}{k_o}.$$

Notice a classic diagnostic trap: mean open time depends *only* on the closing rate $k_c$, while mean closed time depends *only* on the opening rate $k_o$. Observing a single exponential dwell-time histogram supports a single kinetically distinct state, whereas multi-exponential dwell distributions prove the existence of multiple closed or open sub-states (such as $C_1 \rightleftharpoons C_2 \rightleftharpoons O$).

## 3. Ensemble Binomial Fluctuation (Non-Stationary Noise Analysis)

If a membrane patch contains $N$ identical independent two-state channels each passing unitary current $i$ when open, the mean current is $\langle I \rangle = N i P_O$ and the binomial variance is:

$$\sigma_I^2 = N i^2 P_O (1 - P_O) = i \langle I \rangle - \frac{\langle I \rangle^2}{N}.$$

Plotting variance $\sigma_I^2$ against mean current $\langle I \rangle$ traces a parabola whose initial slope equals the single-channel current $i$ and whose $x$-intercept equals maximal current $N i$, allowing channel count $N$ and unitary current $i$ to be estimated from macroscopic ensemble fluctuations—provided channels gate independently and recordings are stationary/detrended.

## 4. Worked Example: Synthetic Markov Channel Kinetics & Binomial Variance

Consider a synthetic voltage-gated channel `SynthChan-7` modeled as a two-state Markov pore at fixed depolarization $V_m = -20.0\text{ mV}$ with opening rate $k_o = 120.0\text{ s}^{-1}$, closing rate $k_c = 80.0\text{ s}^{-1}$, unitary current $i = 1.50\text{ pA}$, and patch size $N = 200$ independent channels.

1. **Steady-state open probability and macroscopic relaxation:**
   $$P_O = \frac{120.0}{120.0 + 80.0} = 0.600, \qquad \tau_{\text{gate}} = \frac{1}{200.0\text{ s}^{-1}} = 5.00\text{ ms}.$$
2. **Single-channel mean dwell times:** $\langle \tau_O \rangle = 1/k_c = 1/80.0 = 12.50\text{ ms}$, and $\langle \tau_C \rangle = 1/k_o = 1/120.0 = 8.33\text{ ms}$.
3. **Ensemble mean and standard deviation:**
   $$\langle I \rangle = 200 \times 1.50 \times 0.600 = 180.0\text{ pA}, \qquad \sigma_I^2 = 200 (1.50)^2 (0.600)(0.400) = 108.0\text{ pA}^2 \implies \sigma_I = 10.39\text{ pA}.$$

## 5. Model Assumptions and Boundaries

Two-state memoryless Markov gating neglects inactivated states, cooperative clustering between neighboring channels, and non-stationary rundown. Noise analysis assumes identical unitary conductances and zero series-resistance filtering distortion. All parameters are synthetic teaching numbers with no electrophysiological recording procedure or clinical interpretation.
