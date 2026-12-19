# Cumulative Quantitative Synthesis: Coupled AC Power, Transformer, Filter, and Harmonic Limits

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. End-to-End Conservation and Asymptotic Consistency Checks

Analyzing an integrated AC engineering chain requires linking phasor power balances, transformer reflection, Laplace/Bode transfer functions, resonance bandwidth, two-port cascades, and Fourier harmonic superposition without unit or convention mismatches. Across any chain of models, four universal physical and mathematical checks catch hidden algebra errors before hardware or simulation:

1. **Dimensional and Asymptotic Limit Checks:**
   - **DC ($\omega \to 0$) and High-Frequency ($\omega \to \infty$) limits:** Inductors short ($Z_L \to 0$) and capacitors open ($Z_C \to \infty$) at DC, whereas capacitors short and inductors open as $\omega \to \infty$. Every proper passive $RLC$ transfer function $H(s)$ must reduce cleanly to its resistive voltage divider at $\omega = 0$ and roll off as $\omega^{-(n-m)}$ at high frequency.
   - **Coupled-coil and ideal-transformer limits:** Setting $k \to 0$ decouples $M \to 0$ and eliminates reflected impedance $\mathbf{Z}_{\text{ref}} \to 0$; setting $k \to 1$ with $L_1, L_2 \to \infty$ yields $\mathbf{Z}_{\text{in}} \to \mathbf{Z}_L / n^2$ with zero phase shift for real $n$.
2. **Power Conservation and Passivity:** For any purely passive two-port or three-phase load, total real power absorbed $P = \operatorname{Re}\{\mathbf{V}_{\text{in}}\mathbf{I}_{\text{in}}^*\}$ must remain strictly non-negative and equal the sum of all $I^2 R$ branch dissipations across every Fourier harmonic independently.
3. **State Continuity and Causality:** Switching transients must preserve $i_L(0^+)=i_L(0^-)$ and $v_C(0^+)=v_C(0^-)$ (verified rapidly via the Laplace Initial Value Theorem), and all poles of a passive dissipative network must remain strictly inside the open left-half $s$-plane so that the Final Value Theorem applies cleanly to step excitations.
4. **Reciprocity and Port Validity:** Passive $RLCM$ two-ports always satisfy $z_{12} = z_{21}$, $y_{12} = y_{21}$, and $AD - BC = 1$, whereas active op-amp networks (such as Sallen-Key stages) break reciprocity ($z_{21} \neq z_{12}$) and can cross into RHP instability if loop gain exceeds critical thresholds ($K \ge 3$ in equal-component Sallen-Key).

## 2. Worked Example: Four-Domain Coupled AC Subsystem Audit

Consider a synthetic four-stage system combining: (a) a balanced $208\text{ V}_{\text{rms}}$ Y-source driving $\mathbf{Z}_Y = 16.0 + j12.0\ \Omega$; (b) an ideal transformer ($n = 0.400$) coupling source $R_{\text{src}} = 5.00\ \Omega$ to load $R_L = 2.00\ \Omega$; (c) a normalized second-order filter with $f_0 = 2000\text{ Hz}$ and $Q = 1.00$ probed at $f = 6000\text{ Hz}$; and (d) a zero-DC periodic current with $I_1 = 10.0\text{ A}$, $I_3 = 1.50\text{ A}$, and $I_5 = 0.80\text{ A}$.

1. **Three-phase power:** $P_{3\phi} = \frac{208^2 \times 16.0}{16.0^2 + 12.0^2} = 1730.56\text{ W}$ and $Q_{3\phi} = 1297.92\text{ var}$ ($\text{pf} = 0.800$ lagging).
2. **Transformer efficiency:** $R_{\text{ref}} = 2.00 / 0.400^2 = 12.50\ \Omega$, giving $\eta_{\text{tx}} = \frac{12.50}{5.00 + 12.50} = 0.7143$.
3. **Filter stopband attenuation at $u = 6000/2000 = 3.00$:**
   $$|H_{\text{norm}}(j3f_0)| = \frac{1}{\sqrt{(1 - 9)^2 + (3/1)^2}} = \frac{1}{\sqrt{73}} = 0.11704 \quad (-18.63\text{ dB}).$$
4. **Harmonic THD:** $\text{THD}_I = \frac{\sqrt{1.50^2 + 0.80^2}}{10.0} = \frac{1.700}{10.0} = 0.1700 = 17.0\%$.

## 3. Model Assumptions and Scope Boundaries

Chaining lumped linear equations ignores thermal resistance drift, op-amp slew-rate limiting under large-signal steps, transformer core saturation at high flux density, and distributed transmission-line delays. All multi-domain metrics remain bounded educational models with no grid interconnection or medical device certification authority.
