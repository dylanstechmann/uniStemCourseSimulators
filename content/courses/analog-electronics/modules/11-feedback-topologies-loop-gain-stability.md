# Feedback Topologies, Blackman Impedance Formula, and Phase Margin Compensation

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; loop-transmission stability criteria apply strictly to linearized LTI small-signal models.

## 1. Four Negative-Feedback Topologies and Ideal Closed-Loop Scaling

Negative feedback samples an output variable (voltage in shunt, current in series) and sums a feedback fraction $f$ against the input signal (voltage in series, current in shunt). Given open-loop forward gain $a(s)$ and feedback factor $f$ with loop transmission $T(s) = a(s) f(s)$, the closed-loop gain and sensitivity reduction are:

$$A_{CL}(s) = \frac{a(s)}{1 + T(s)} \approx \frac{1}{f} \quad (|T| \gg 1), \qquad \frac{dA_{CL}/A_{CL}}{da/a} = \frac{1}{1 + T(0)}.$$

Impedance scaling follows directly from the port connection: **series** mixing multiplies input impedance by $(1 + T(0))$, while **shunt** mixing divides input impedance by $(1 + T(0))$; **shunt** (voltage) sampling divides output impedance by $(1 + T(0))$, while **series** (current) sampling multiplies output impedance by $(1 + T(0))$. More generally, Blackman's impedance theorem gives exact closed-loop port impedance:

$$Z_{\text{port}} = Z_{\text{port}}(k = 0)\,\frac{1 + T_{\text{SC}}}{1 + T_{\text{OC}}},$$

where $T_{\text{SC}}$ and $T_{\text{OC}}$ are loop gains measured with the target port shorted and open-circuited, respectively.

## 2. Bode Stability, Phase Margin, and Dominant-Pole Miller Compensation

By the Nyquist stability criterion for minimum-phase open-loop poles, a negative-feedback loop remains stable if $|T(j\omega)| < 1$ when $\angle T(j\omega) = -180^\circ$. Defining the unity-gain crossover frequency $\omega_u$ where $|T(j\omega_u)| = 1$, the **phase margin** (PM) quantifies damping reserve against oscillation:

$$\text{PM} = 180^\circ + \angle T(j\omega_u) \quad (\text{in degrees}).$$

In a two-pole loop $T(s) = \frac{T_0}{(1 + s/\omega_{p1})(1 + s/\omega_{p2})}$ with $\omega_{p1} \ll \omega_u$, unity crossover sits near $\omega_u \approx T_0 \omega_{p1}$ (when $T_0 \gg 1$), yielding $\text{PM} \approx 90^\circ - \arctan(\omega_u / \omega_{p2})$. Achieving $\text{PM} \ge 60^\circ$ requires pushing the second pole to $\omega_{p2} \ge \sqrt{3}\,\omega_u \approx 1.732\,\omega_u$, whereas $\text{PM} \ge 45^\circ$ requires $\omega_{p2} \ge \omega_u$.

Miller dominant-pole compensation connects capacitor $C_c$ across a high-gain second stage (with transconductance $g_{m2}$ and output load $C_L$). Through pole splitting, the dominant pole drops to $\omega_{p1} \approx \frac{1}{g_{m2} R_1 R_2 C_c}$ while the non-dominant output pole rises to $\omega_{p2} \approx \frac{g_{m2}}{C_L}$ (for $C_c \gg C_1$), simultaneously placing the unity-gain frequency at $\omega_u \approx f \cdot \frac{g_{m1}}{C_c}$.

## 3. Worked Example: Two-Pole Loop Phase Margin and Miller Compensation

Consider a synthetic two-pole feedback amplifier with DC loop gain $T_0 = 1000$ ($60.0\text{ dB}$), non-dominant pole $f_{p2} = 1.20\text{ MHz}$, and feedback factor $f = 0.250$ ($A_{CL,0} \approx 4.00$):

1. **Required dominant pole for $\text{PM} = 60.0^\circ$:** Requiring $90^\circ - \arctan(f_u / f_{p2}) = 60.0^\circ$ gives $f_u = f_{p2} \tan(30^\circ) = \frac{1.20\text{ MHz}}{\sqrt{3}} = 692.8\text{ kHz}$.
2. **Exact dominant-pole placement:** At $f_u = 692.8\text{ kHz}$, $|1 + j(f_u/f_{p2})| = \frac{1}{\cos 30^\circ} = \frac{2}{\sqrt{3}} = 1.1547$. Setting $|T(jf_u)| = \frac{1000}{\sqrt{1 + (f_u/f_{p1})^2} \cdot 1.1547} = 1$ yields $f_{p1} = \frac{692.8\text{ kHz}}{\sqrt{(1000/1.1547)^2 - 1}} = 800.0\text{ Hz}$ (matching the high-gain approximation $f_u / T_0$ within $15\%$).
3. **Closed-loop bandwidth check:** If $g_{m1} = 1.60\text{ mS}$ and $f = 0.250$, Miller capacitance $C_c = \frac{f g_{m1}}{2\pi f_u} = \frac{0.250 \times 1.60\text{ mS}}{2\pi(692.8\text{ kHz})} = 91.9\text{ pF}$.

## 4. Model Assumptions and Scope Boundaries

The two-pole phase-margin formula assumes unilateral feedback (negligible forward transmission through the feedback network) and cancellation of the Miller RHP zero $\omega_z = g_{m2}/C_c$ via a series nulling resistor $R_z = 1/g_{m2}$. Nonlinear large-signal slewing instability and conditional Nyquist stability are excluded from this linear Bode criterion.
