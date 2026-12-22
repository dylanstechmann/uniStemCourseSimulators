# The cardiac cycle and the ECG: valve logic, filling time, conduction and the cardiac dipole

The heart is both an electrical conductor and a mechanical pump, and the two are timed against each other. Valves open and close passively in response to pressure gradients, so the sequence of mechanical phases follows directly from pressure inequalities. The time available for diastolic filling constrains how much volume the ventricle can eject, while an electrical activation wave crosses cardiac tissues at widely different velocities, generating surface potentials recorded by the electrocardiogram (ECG). This lesson works these ideas through with synthetic numbers. It extends the [pressure–volume loop and pump work](10-hemodynamics-pressure-flow-resistance-compliance.md) of the hemodynamics lesson by adding cycle timing, and the [length-constant and conduction ideas](15-passive-membrane-and-cable-properties.md) of the cable lesson by applying them to a tissue with a deliberate conduction delay.

## Learning objectives

By the end of this lesson, you should be able to:

1. Assign the phase of the cardiac cycle from chamber and aortic pressures using valve logic, and compute stroke volume and ejection fraction from end-diastolic and end-systolic volumes.
2. Use a stipulated filling model to show how heart rate shortens diastole more than systole, why cardiac output can peak and then fall as rate rises, and how a stiffer ventricle changes the result.
3. Compute conduction delays from distance and velocity and a pacemaker rate from the slope of diastolic depolarization.
4. Project a cardiac vector onto the limb-lead axes, apply Einthoven's law, recover the vector's size and angle from two leads, and state what the dipole model leaves out.

## Valve logic and the four phases

Heart valves contain no muscle of their own: an ideal valve is open whenever upstream pressure exceeds downstream pressure and closed otherwise. For the left ventricle ($\mathrm{LV}$), the mitral valve sits between left atrium ($\mathrm{LA}$) and $\mathrm{LV}$, and the aortic valve sits between $\mathrm{LV}$ and aorta ($\mathrm{Ao}$):

$$
\text{Mitral open} \iff P_{\mathrm{LA}} > P_{\mathrm{LV}}, \qquad \text{Aortic open} \iff P_{\mathrm{LV}} > P_{\mathrm{Ao}}.
$$

| Phase | Mitral valve | Aortic valve | LV volume |
| --- | --- | --- | --- |
| Filling | open ($P_{\mathrm{LA}} > P_{\mathrm{LV}}$) | closed | rises |
| Isovolumic contraction | closed | closed ($P_{\mathrm{Ao}} > P_{\mathrm{LV}}$) | constant |
| Ejection | closed | open ($P_{\mathrm{LV}} > P_{\mathrm{Ao}}$) | falls |
| Isovolumic relaxation | closed | closed | constant |

Take three synthetic instants (pressures in $\mathrm{mmHg}$). At $P_{\mathrm{LV}} = 5$, $P_{\mathrm{LA}} = 8$, $P_{\mathrm{Ao}} = 80$, the mitral valve is open and the aortic valve is closed, so the ventricle is filling. At $P_{\mathrm{LV}} = 60$, $P_{\mathrm{LA}} = 8$, $P_{\mathrm{Ao}} = 100$, both valves are closed, so volume cannot change; because the ventricle has just ejected and pressure is falling ($dP_{\mathrm{LV}}/dt < 0$), this is isovolumic relaxation. At $P_{\mathrm{LV}} = 118$, $P_{\mathrm{Ao}} = 116$, the aortic valve is open and the ventricle is ejecting. Pressure magnitudes alone cannot separate isovolumic contraction from isovolumic relaxation because both valves are closed in each phase; the sign of $dP_{\mathrm{LV}}/dt$ (or position in the cycle) distinguishes them.

From end-diastolic volume ($\mathrm{EDV} = 120\;\mathrm{mL}$) and end-systolic volume ($\mathrm{ESV} = 50\;\mathrm{mL}$), **stroke volume** ($\mathrm{SV}$) and **ejection fraction** ($\mathrm{EF}$) are

$$
\mathrm{SV} = \mathrm{EDV} - \mathrm{ESV} = 120 - 50 = 70\;\mathrm{mL}, \qquad \mathrm{EF} = \frac{\mathrm{SV}}{\mathrm{EDV}} = \frac{70}{120} = 0.583.
$$

## How heart rate trades filling time

Cycle duration is $T = 60/\mathrm{HR}$ seconds. As heart rate rises, $T$ shrinks, but systole shortens far less than diastole. In a stipulated teaching model:

$$
\begin{aligned}
T &= \frac{60}{\mathrm{HR}}, \qquad t_{\mathrm{sys}} = 0.15 + 0.2\,T, \qquad t_{\mathrm{dia}} = T - t_{\mathrm{sys}} = 0.8\,T - 0.15, \\
\mathrm{HR} = 60\;\mathrm{min}^{-1}:&\quad T = 1.00\;\mathrm{s}, \quad t_{\mathrm{sys}} = 0.35\;\mathrm{s}, \quad t_{\mathrm{dia}} = 0.65\;\mathrm{s}, \\
\mathrm{HR} = 120\;\mathrm{min}^{-1}:&\quad T = 0.50\;\mathrm{s}, \quad t_{\mathrm{sys}} = 0.25\;\mathrm{s}\;(-29\%), \quad t_{\mathrm{dia}} = 0.25\;\mathrm{s}\;(-62\%).
\end{aligned}
$$

Doubling the heart rate cut systole by $29\%$ and diastole by $62\%$.

Passive diastolic filling approaches a ceiling volume $V_\infty = 130\;\mathrm{mL}$ from $\mathrm{ESV} = 50\;\mathrm{mL}$ with lumped filling time constant $\tau = 0.25\;\mathrm{s}$, satisfying the first-order filling ODE and closed-form cardiac output:

$$
\begin{aligned}
\frac{dV}{dt} &= \frac{V_\infty - V}{\tau}, \qquad V(0) = \mathrm{ESV}, \\
\mathrm{EDV} &= V_\infty - (V_\infty - \mathrm{ESV})\,e^{-t_{\mathrm{dia}}/\tau}, \qquad \mathrm{SV} = \mathrm{EDV} - \mathrm{ESV}, \qquad \mathrm{CO} = \mathrm{HR}\times\mathrm{SV}.
\end{aligned}
$$

| Heart rate | $t_{\mathrm{dia}}$ ($\mathrm{s}$) | $\mathrm{EDV}$ ($\mathrm{mL}$) | $\mathrm{SV}$ ($\mathrm{mL}$) | $\mathrm{CO}$ ($\mathrm{L/min}$) |
| --- | --- | --- | --- | --- |
| 60 | 0.650 | 124.1 | 74.1 | 4.44 |
| 75 | 0.490 | 118.7 | 68.7 | 5.15 |
| 120 | 0.250 | 100.6 | 50.6 | 6.07 |
| 150 | 0.170 | 89.5 | 39.5 | 5.92 |
| 180 | 0.117 | 79.8 | 29.8 | 5.37 |

Stroke volume falls monotonically as rate rises because filling time shrinks, while cardiac output first increases (rate grows faster than $\mathrm{SV}$ falls), peaks near $126\;\mathrm{beats/min}$ at about $6.08\;\mathrm{L/min}$, and then declines at excessive tachycardia. That peak belongs strictly to these invented parameters; it illustrates a finite filling-time mechanism, not a clinical measurement.

**A stiffer ventricle.** Raising the filling time constant to $\tau = 0.40\;\mathrm{s}$ slows relaxation and extracts a steeper penalty at higher rates:

$$
\begin{aligned}
\mathrm{HR} = 75\;\mathrm{min}^{-1}:&\quad \mathrm{SV} = 56.5\;\mathrm{mL}\;(\text{vs. }68.7), \qquad \mathrm{CO} = 4.24\;\mathrm{L/min}\;(\text{vs. }5.15), \\
\mathrm{HR} = 120\;\mathrm{min}^{-1}:&\quad \mathrm{CO} = 4.46\;\mathrm{L/min}\;(\text{vs. }6.07).
\end{aligned}
$$

Slower filling costs disproportionately more when diastole is brief, consuming cardiac reserve exactly when demand rises—the logic of [compensation and reserve](14-compensation-and-reserve.md). General textbook statements that ventricular filling slows on average with age belong in that discussion; no age-related figure is cited or used here.

## Pacemaker rate and conduction delays

Sinoatrial pacemaker cells lack a flat resting potential: after each action potential they depolarize spontaneously (phase 4) from maximum diastolic potential $V_{\mathrm{MDP}} = -60\;\mathrm{mV}$ to threshold $V_{\mathrm{th}} = -40\;\mathrm{mV}$ ($\Delta V = 20\;\mathrm{mV}$) at slope $s = dV/dt$:

$$
\begin{aligned}
T_{\mathrm{pace}} &= \frac{V_{\mathrm{th}} - V_{\mathrm{MDP}}}{s}, \qquad \mathrm{HR} = \frac{60}{T_{\mathrm{pace}}}, \\
s = 25\;\mathrm{mV/s}:&\quad T_{\mathrm{pace}} = \frac{20}{25} = 0.80\;\mathrm{s} \implies \mathrm{HR} = 75\;\mathrm{min}^{-1}, \\
s = 30\;\mathrm{mV/s}:&\quad T_{\mathrm{pace}} = \frac{20}{30} = 0.667\;\mathrm{s} \implies \mathrm{HR} = 90\;\mathrm{min}^{-1}, \\
\mathrm{HR} = 100\;\mathrm{min}^{-1}:&\quad s = \frac{20}{0.60} = 33.3\;\mathrm{mV/s}.
\end{aligned}
$$

A less negative threshold or a gentler diastolic slope slows firing rate. This model neglects action-potential duration itself, which is small beside phase 4.

Once initiated, the activation wavefront traverses three serial pathways of lengths $d_k$ and velocities $v_k$:

$$
\begin{aligned}
t_{\mathrm{tot}} &= \sum_k \frac{d_k}{v_k} = \frac{0.05\;\mathrm{m}}{1.0\;\mathrm{m/s}} + \frac{0.005\;\mathrm{m}}{0.05\;\mathrm{m/s}} + \frac{0.04\;\mathrm{m}}{3.0\;\mathrm{m/s}} = 0.050 + 0.100 + 0.013 = 0.163\;\mathrm{s}, \\
v_{\mathrm{AV}}' = 0.04\;\mathrm{m/s}:&\quad t_{\mathrm{AV}}' = \frac{0.005}{0.04} = 0.125\;\mathrm{s} \implies t_{\mathrm{tot}}' = 0.050 + 0.125 + 0.013 = 0.188\;\mathrm{s}.
\end{aligned}
$$

Although the atrioventricular (AV) node is the shortest path ($5\;\mathrm{mm}$), it generates most of the delay ($0.100\;\mathrm{s}$), allowing atrial contraction to finish filling the ventricles before ventricular systole begins. Slow nodal velocity reflects small cells with weak gap-junction coupling—high axial resistance and short length constant in the cable framework.

## The ECG as a dipole projection

During cardiac depolarization, the moving boundary between active and resting myocardium creates an equivalent net current dipole vector $\mathbf{p}$ (see the [dipole lesson](../../physics-em/modules/24-electric-dipoles-fields-torque-energy-and-force.md) in Physics II). Each surface lead records the orthogonal scalar projection of $\mathbf{p}$ onto its unit lead axis (as in the [orthogonality and projections lesson](../../linear-algebra/modules/08-orthogonality-projections-and-qr.md) of linear algebra).

The three standard frontal-plane limb leads take potential differences among right arm ($\mathrm{RA}$), left arm ($\mathrm{LA}$), and left leg ($\mathrm{LL}$) along unit axes at $0^\circ$, $+60^\circ$, and $+120^\circ$:

$$
\begin{aligned}
\mathrm{I} &= V_{\mathrm{LA}} - V_{\mathrm{RA}} = p\cos\theta, \\
\mathrm{II} &= V_{\mathrm{LL}} - V_{\mathrm{RA}} = p\cos(\theta - 60^\circ), \\
\mathrm{III} &= V_{\mathrm{LL}} - V_{\mathrm{LA}} = p\cos(\theta - 120^\circ), \\
\mathrm{II} &= (V_{\mathrm{LL}} - V_{\mathrm{LA}}) + (V_{\mathrm{LA}} - V_{\mathrm{RA}}) = \mathrm{I} + \mathrm{III} \qquad (\text{Einthoven's law}).
\end{aligned}
$$

Notice that Einthoven's law ($\mathrm{II} = \mathrm{I} + \mathrm{III}$) holds identically both by Kirchhoff's potential-loop sum and by the trigonometric identity $\cos(\theta - 60^\circ) = \cos\theta + \cos(\theta - 120^\circ)$.

*Forward examples.* A dipole of magnitude $p = 1.2\;\mathrm{mV}$ at $\theta = 60^\circ$ gives $\mathrm{I} = 0.6\;\mathrm{mV}$, $\mathrm{II} = 1.2\;\mathrm{mV}$, and $\mathrm{III} = 0.6\;\mathrm{mV}$ ($1.2 = 0.6 + 0.6$). A vertical dipole at $\theta = 90^\circ$ is orthogonal to lead $\mathrm{I}$, giving $\mathrm{I} = 0$ while $\mathrm{II} = \mathrm{III} = p\cos 30^\circ = 0.866\,p$.

*Inverse vector recovery.* Expanding $\mathrm{II} = p(\frac{1}{2}\cos\theta + \frac{\sqrt{3}}{2}\sin\theta) = \frac{1}{2}\mathrm{I} + \frac{\sqrt{3}}{2}p\sin\theta$ lets any two leads uniquely reconstruct $\mathbf{p}$ and $\theta$. For $\mathrm{I} = 0.8\;\mathrm{mV}$ and $\mathrm{II} = 1.0\;\mathrm{mV}$:

$$
\begin{aligned}
p\cos\theta &= \mathrm{I} = 0.800\;\mathrm{mV}, \qquad p\sin\theta = \frac{2\,\mathrm{II} - \mathrm{I}}{\sqrt{3}} = \frac{2(1.0) - 0.8}{\sqrt{3}} = 0.693\;\mathrm{mV}, \\
\theta &= \operatorname{atan2}(0.693,\; 0.800) = 40.9^\circ, \qquad p = \sqrt{0.800^2 + 0.693^2} = 1.06\;\mathrm{mV}, \\
\mathrm{III} &= \mathrm{II} - \mathrm{I} = 0.2\;\mathrm{mV} = 1.06\cos(-79.1^\circ) = 0.200\;\mathrm{mV}.
\end{aligned}
$$

Surface ECG waveforms directly mirror the activation timeline: the P wave represents atrial depolarization, the PR interval spans the AV-nodal delay, the QRS complex represents ventricular depolarization, and the T wave represents ventricular repolarization. Heart rate equals $60 / (\text{R--R interval})$, so $\text{R--R} = 0.75\;\mathrm{s}$ corresponds to $60/0.75 = 80\;\mathrm{beats/min}$.

## Common mistakes

- Reading chamber pressures alone as sufficient to distinguish isovolumic contraction from isovolumic relaxation.
- Expecting cardiac output to increase indefinitely with heart rate despite shrinking diastolic filling time.
- Forgetting that diastole, not systole, absorbs most of the shortening when heart rate rises.
- Attributing AV-nodal delay to a long anatomical path rather than a very slow velocity across a short path.
- Treating standard limb leads $\mathrm{I}$, $\mathrm{II}$, and $\mathrm{III}$ as three independent measurements when $\mathrm{II} = \mathrm{I} + \mathrm{III}$.
- Reading a single lead's amplitude as the dipole magnitude $p$ without accounting for the projection angle $\cos(\theta - \theta_{\mathrm{lead}})$.

## Worked example

**Problem.** In the stipulated filling model ($V_\infty = 130\;\mathrm{mL}$, $\mathrm{ESV} = 50\;\mathrm{mL}$, baseline $\tau = 0.25\;\mathrm{s}$), calculate diastolic time $t_{\mathrm{dia}}$, $\mathrm{EDV}$, $\mathrm{SV}$, and $\mathrm{CO}$ at $\mathrm{HR} = 90\;\mathrm{beats/min}$, and determine the output loss if a stiffer ventricle raises $\tau$ to $0.40\;\mathrm{s}$.

**Step 1–4: cycle timing, baseline filling, cardiac output, and stiff-ventricle loss.**

$$
\begin{aligned}
T &= \frac{60}{90} = 0.667\;\mathrm{s}, \qquad t_{\mathrm{sys}} = 0.15 + 0.2(0.667) = 0.283\;\mathrm{s}, \qquad t_{\mathrm{dia}} = 0.383\;\mathrm{s}, \\
\tau = 0.25\;\mathrm{s}:&\quad \mathrm{EDV} = 130 - 80\,e^{-0.383/0.25} = 130 - 80(0.216) = 112.7\;\mathrm{mL}, \\
&\quad \mathrm{SV} = 62.7\;\mathrm{mL}, \qquad \mathrm{CO} = 90 \times 62.7 = 5.65\;\mathrm{L/min}, \\
\tau = 0.40\;\mathrm{s}:&\quad e^{-0.383/0.40} = 0.384 \implies \mathrm{EDV} = 130 - 80(0.384) = 99.3\;\mathrm{mL}, \\
&\quad \mathrm{SV} = 49.3\;\mathrm{mL}, \qquad \mathrm{CO} = 4.44\;\mathrm{L/min} \quad (-21\%).
\end{aligned}
$$

At the exact same heart rate ($90\;\mathrm{beats/min}$), slower relaxation reduces cardiac output by about $21\%$ because the filling time constant $\tau$ lengthened while filling window $t_{\mathrm{dia}}$ stayed fixed.

## Limits of this lesson

All values are synthetic and round. Valves are treated as ideal instantaneous switches without inertia, the filling model uses one lumped time constant and omits atrial contraction and the ventricular pressure–volume curve, and systole duration is stipulated rather than derived. Conduction velocities are invented round values of plausible order rather than measurements. The dipole model collapses a three-dimensional, time-varying distributed current source inside an inhomogeneous torso into a single frontal-plane vector on equilateral axes, describing recording geometry rather than interpretation of any person's ECG. The lesson gives no medical advice.
