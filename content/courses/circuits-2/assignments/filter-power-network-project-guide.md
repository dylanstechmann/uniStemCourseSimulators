# Coupled Three-Phase, Transformer, and Active-Filter Network Design Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Electrical Circuits II 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`circuits-2:project-m1-threephase` through `circuits-2:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [filter-power-network-rehearsal.csv](/api/v1/courses/circuits-2/resources/assignments/filter-power-network-rehearsal.csv) (`R_NET_1`, `R_NET_2`)
- Project candidate table: [filter-power-network-candidates.csv](/api/v1/courses/circuits-2/resources/assessment-specs/filter-power-network-candidates.csv) (`P_C1`, `P_C2`, `P_C3`, `P_C4`)

## 1. Purpose and Model Equations

Integrated electrical subsystems couple balanced AC power delivery, transformer impedance matching, active Sallen-Key anti-aliasing/low-pass filtering, and periodic harmonic attenuation. All configurations (`R_NET_1`, `R_NET_2`, `P_C1..P_C4`) are strictly synthetic mathematical models evaluated using the following five algebraic relations with shared test frequencies $f_1 = 2000\text{ Hz}$ (fundamental), $f_3 = 3 f_1 = 6000\text{ Hz}$ (third harmonic), and $f_{\text{stop}} = 10{,}000\text{ Hz}$ (stopband probe):

1. **Balanced three-phase Y-load active power:**
   $$P_{3\phi} = \frac{V_L^2 R_\phi}{R_\phi^2 + X_\phi^2} \quad [\text{W}].$$
2. **Ideal-transformer primary-referred power transfer efficiency** ($R_{\text{ref}} = R_L / n^2$):
   $$\eta_{\text{tx}} = \frac{R_{\text{ref}}}{R_{\text{src}} + R_{\text{ref}}}.$$
3. **Equal-component Sallen-Key active filter quality factor and corner frequency:**
   $$Q_{\text{SK}} = \frac{1}{3 - K}, \qquad f_0 = \frac{1}{2\pi R_{\text{SK}} C_{\text{SK}}} \quad [\text{Hz}].$$
4. **Normalized Sallen-Key stopband magnitude at $f_{\text{stop}} = 10.0\text{ kHz}$** ($u = f/f_0$):
   $$|H_{\text{norm}}(j f)| = \frac{1}{\sqrt{(1 - u^2)^2 + (u / Q_{\text{SK}})^2}}, \qquad G_{10\text{k}} = |H_{\text{norm}}(j\,10{,}000)|.$$
5. **Filtered third-harmonic distortion ratio** (fundamental $f_1 = 2.00\text{ kHz}$, third harmonic $f_3 = 6.00\text{ kHz}$, input ratio $h_{3,\text{in}}$):
   $$\text{THD}_3 = h_{3,\text{in}}\,\frac{|H_{\text{norm}}(j\,6000)|}{|H_{\text{norm}}(j\,2000)|}.$$

## 2. Project Screening Thresholds and Tasks (`P_C1..P_C4`)

For the four fictional network candidates `P_C1`, `P_C2`, `P_C3`, and `P_C4` in `filter-power-network-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Three-phase active power capacity: $P_{3\phi} \ge 2000\text{ W}$
- Transformer matching efficiency: $\eta_{\text{tx}} \ge 0.800$
- Active Sallen-Key stability and peaking bound: $0 < Q_{\text{SK}} \le 2.50$ (requires $K < 3.00$)
- Stopband rejection bound at $10.0\text{ kHz}$: $G_{10\text{k}} \le 0.0500$
- Filtered third-harmonic distortion bound: $\text{THD}_3 \le 0.0300$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $P_{3\phi}$ and reactive power $Q_{3\phi}$ for every candidate (`P_C1..P_C4`).
2. Compute reflected resistance $R_{\text{ref}} = R_L/n^2$ and transfer efficiency $\eta_{\text{tx}}$ for each candidate.
3. Compute $Q_{\text{SK}}$, corner frequency $f_0$, and $10.0\text{ kHz}$ stopband gain $G_{10\text{k}}$ for each candidate.
4. Compute filtered third-harmonic distortion $\text{THD}_3$ for each candidate.
5. Apply all five thresholds jointly to `P_C1..P_C4`, identify every passing candidate (`P_C1` and `P_C4`), and document the single-channel stopband failure of `P_C2` ($G_{10\text{k}} = 0.08064 > 0.0500$) and multi-channel failure of `P_C3`.
6. Identify at least two simplifying model idealizations (e.g., lossless balanced three-phase lines, ideal $k=1$ infinite-$L_m$ transformer, infinite op-amp GBW in Sallen-Key, or single-harmonic THD truncation) and propose an orthogonal analytical check for each.
7. Separate algebraic screening from utility-grid protection certification, NEC/IEEE electrical licensing, or clinical medical-device safety compliance.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_NET_1` and `R_NET_2` | **Practice gradebook**: Coupled AC-power & active-filter project rehearsal |
| M1 | 13 | Balanced three-phase power checks (Task 1) | Case studio: `circuits-2:project-m1-threephase` |
| M2 | 13 | Transformer reflection & transfer efficiency (Task 2) | Case studio: `circuits-2:project-m2-transformer` |
| M3 | 13 | Sallen-Key $Q_{\text{SK}}$, $f_0$, and stopband $G_{10\text{k}}$ (Task 3) | Case studio: `circuits-2:project-m3-resonance-filter` |
| M4 | 14 | Filtered $\text{THD}_3$ & joint selection (Tasks 4–5) | Case studio: `circuits-2:project-m4-twoport-harmonics` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `circuits-2:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_NET_1` and `R_NET_2`)

Before analyzing `P_C1..P_C4`, verify your calculation pipeline on [filter-power-network-rehearsal.csv](/api/v1/courses/circuits-2/resources/assignments/filter-power-network-rehearsal.csv) using the identical five thresholds. In this rehearsal pair, `R_NET_1` passes every check ($P_{3\phi} = 2307.4\text{ W}$, $\eta_{\text{tx}} = 0.8889$, $Q_{\text{SK}} = 0.7072$, $G_{10\text{k}} = 0.02532$, $\text{THD}_3 = 0.02624$), whereas `R_NET_2` fails all five criteria ($P_{3\phi} = 1055.2\text{ W}$, $\eta_{\text{tx}} = 0.6154$, $Q_{\text{SK}} = 4.000$, $G_{10\text{k}} = 0.1868$, $\text{THD}_3 = 0.1426$). Confirm your numbers in the scheduled **Coupled AC-power & active-filter project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_NET`

Consider a distinct fictional candidate `X_NET` with $V_L = 208.0\text{ V}$, $R_\phi = 11.0\ \Omega$, $X_\phi = 7.0\ \Omega$, $R_{\text{src}} = 1.20\ \Omega$, $n = 0.500$, $R_L = 3.60\ \Omega$, $R_{\text{SK}} = 11.0\text{ k}\Omega$, $C_{\text{SK}} = 10.0\text{ nF}$, $K = 1.600$, and $h_{3,\text{in}} = 0.200$:

1. **Three-phase power:** $P_{3\phi} = \frac{208^2 \times 11.0}{11.0^2 + 7.0^2} = 2799.4\text{ W} \ge 2000\text{ W}$.
2. **Transformer efficiency:** $R_{\text{ref}} = 3.60 / 0.25 = 14.4\ \Omega$, so $\eta_{\text{tx}} = \frac{14.4}{1.20 + 14.4} = 0.9231 \ge 0.800$.
3. **Sallen-Key $Q_{\text{SK}}$, $f_0$, and stopband $G_{10\text{k}}$:** $Q_{\text{SK}} = \frac{1}{3 - 1.600} = 0.7143 \le 2.50$, $f_0 = \frac{1}{2\pi(11{,}000)(10^{-8})} = 1446.9\text{ Hz}$, and at $u = 10{,}000/1446.9 = 6.9115$, $G_{10\text{k}} = 0.02094 \le 0.0500$.
4. **Filtered third-harmonic distortion:** $|H_{\text{norm}}(j2000)| = 0.5767$ and $|H_{\text{norm}}(j6000)| = 0.06010$, giving $\text{THD}_3 = 0.200 \times \frac{0.06010}{0.5767} = 0.02486 \le 0.0300$. Thus `X_NET` clears all five thresholds independently.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Clearing five algebraic inequalities does not establish utility grid compliance, industrial electrical certification, or clinical biomedical device safety (IEC 60601 / FDA). Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
