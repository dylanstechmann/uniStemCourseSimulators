# Controlling dissolved oxygen: the required kLa, the capacity limit and the control cascade

The lesson on sizing oxygen supply computed the largest cell density a vessel can support at a given $k_L a$. A real culture does not sit at one density. It grows, its oxygen demand rises along with it, and the vessel's capacity stays fixed, so a controller that holds the dissolved oxygen at a setpoint has to raise the supply steadily until it runs out of ways to do so. This lesson computes how much $k_L a$ the culture requires over time, when a vessel reaches its limit, what each way of extending the limit costs, and how fast the dissolved oxygen can respond, which decides whether a probe and a controller can follow it. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the oxygen uptake rate and the $k_L a$ required to hold a dissolved-oxygen setpoint as a culture grows.
2. Find the time at which a vessel reaches its capacity and compare the options for extending it.
3. Evaluate a dissolved-oxygen control cascade, the oxygen time constant and the role of sensor lag.

## Demand rises as the culture grows

The volumetric oxygen uptake rate is $\mathrm{OUR}(t) = q X(t)$, with $q$ the specific uptake per cell and $X(t)$ the viable cell density. If the culture grows exponentially at constant specific rate $\mu$ ($X(t) = X_0 e^{\mu t}$), holding dissolved oxygen at a setpoint $C_{\mathrm{set}}$ ($\mathrm{d}C/\mathrm{d}t = 0$) requires $\mathrm{OTR} = \mathrm{OUR}$, so the required volumetric mass-transfer coefficient grows exponentially as well:

$$
\begin{aligned}
\mathrm{OUR}(t) &= q X_0 e^{\mu t} = \mathrm{OUR}_0\,e^{\mu t}, \\[6pt]
k_L a_{\mathrm{req}}(t)\,(C^* - C_{\mathrm{set}}) &= \mathrm{OUR}(t)
  \implies k_L a_{\mathrm{req}}(t)
          = \frac{\mathrm{OUR}(t)}{C^* - C_{\mathrm{set}}}
          = k_L a_{\mathrm{req},0}\,e^{\mu t}.
\end{aligned}
$$

**Synthetic values:** $q = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$, starting density $X_0 = 5.0 \times 10^5\ \mathrm{cells/mL} = 5.0 \times 10^8\ \mathrm{cells/L}$, $\mu = 0.03\ \mathrm{h^{-1}}$, air-saturated equilibrium $C^* = 0.2\ \mathrm{mmol/L}$ (at $37\ ^\circ\mathrm{C}$, rounded), and setpoint $C_{\mathrm{set}} = 0.1\ \mathrm{mmol/L}$ (half of air saturation, giving driving force $C^* - C_{\mathrm{set}} = 0.10\ \mathrm{mmol/L}$):

$$
\begin{aligned}
\mathrm{OUR}_0 &= (2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)})(5.0 \times 10^8\ \mathrm{cells/L})
                = 0.100\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
k_L a_{\mathrm{req},0} &= \frac{\mathrm{OUR}_0}{C^* - C_{\mathrm{set}}}
                        = \frac{0.100\ \mathrm{mmol/(L\cdot h)}}{0.20 - 0.10\ \mathrm{mmol/L}}
                        = 1.0\ \mathrm{h^{-1}}.
\end{aligned}
$$

## Reaching the limit

A vessel has a practical ceiling $k_L a_{\max}$ above which agitation and sparging cause unacceptable shear, bubble damage, or foaming; take $k_L a_{\max} = 5.0\ \mathrm{h^{-1}}$. Solving $k_L a_{\mathrm{req}}(t_{\max}) = k_L a_{\max}$ gives the time and cell density at which the controller saturates:

$$
\begin{aligned}
\frac{k_L a_{\max}}{k_L a_{\mathrm{req},0}} &= e^{\mu t_{\max}}
  \implies t_{\max} = \frac{1}{\mu}\ln\!\left(\frac{k_L a_{\max}}{k_L a_{\mathrm{req},0}}\right)
                    = \frac{1}{\mu}\ln\!\left(\frac{k_L a_{\max}(C^* - C_{\mathrm{set}})}{\mathrm{OUR}_0}\right), \\[6pt]
t_{\max} &= \frac{\ln(5.0 / 1.0)}{0.03\ \mathrm{h^{-1}}}
          = \frac{\ln 5}{0.03} \approx 53.6\ \mathrm{h}, \\[4pt]
X(t_{\max}) &= X_0 \times \frac{k_L a_{\max}}{k_L a_{\mathrm{req},0}}
             = (5.0 \times 10^5) \times 5
             = 2.5 \times 10^6\ \mathrm{cells/mL}.
\end{aligned}
$$

After $53.6\ \mathrm{h}$ ($2.5 \times 10^6\ \mathrm{cells/mL}$), the dissolved oxygen falls below the setpoint regardless of how the controller acts.

## Extending the limit

Comparing three operating levers quantitatively at $k_L a_{\max} = 5.0\ \mathrm{h^{-1}}$:

$$
\begin{aligned}
\text{Enriched gas }(C^* = 0.5,\ C_{\mathrm{set}} = 0.1)\text{:}\quad
  \mathrm{OTR}_{\max} &= 5.0(0.5 - 0.1) = 2.0\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
  X_{\max} &= \frac{2.0}{2.0 \times 10^{-10}}\ \mathrm{cells/L} = 10.0 \times 10^6\ \mathrm{cells/mL}, \qquad
  t_{\max} = \frac{\ln(2.0 / 0.100)}{0.03} = \frac{\ln 20}{0.03} \approx 99.9\ \mathrm{h}, \\[6pt]
\text{Lower setpoint }(C^* = 0.2,\ C_{\mathrm{set}} = 0.05)\text{:}\quad
  \mathrm{OTR}_{\max} &= 5.0(0.2 - 0.05) = 0.75\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
  X_{\max} &= \frac{0.75}{2.0 \times 10^{-10}}\ \mathrm{cells/L} = 3.75 \times 10^9\ \mathrm{cells/L} = 3.75 \times 10^6\ \mathrm{cells/mL}.
\end{aligned}
$$

- **Oxygen-enriched gas** raises $C^*$ (here to $0.5\ \mathrm{mmol/L}$, giving a $0.40\ \mathrm{mmol/L}$ driving force, $10.0 \times 10^6\ \mathrm{cells/mL}$ supportable density, and $t_{\max} = 99.9\ \mathrm{h}$). Pure oxygen costs gas, and high local oxygen levels can themselves stress cells.
- **A lower setpoint** raises the driving force (lowering $C_{\mathrm{set}}$ to $0.05\ \mathrm{mmol/L}$, a quarter of air saturation, supports $3.75 \times 10^6\ \mathrm{cells/mL}$, half again as much), but leaves less margin above the level at which respiration is limited.
- **A higher $k_L a$** needs more power or gas flow, which costs shear and foam (see the lessons on scale-up and on shear).

Each option moves the limit but also moves a hazard.

## The control cascade

A typical dissolved-oxygen controller works as a split-range cascade driven by a PID error signal $e(t) = C_{\mathrm{set}} - C_m(t)$:

$$
u_{\mathrm{PID}}(t)
  = u_0 + K_p\,e(t) + K_i \int_0^t e(\tau)\,\mathrm{d}\tau + K_d\,\frac{\mathrm{d}e}{\mathrm{d}t},
\qquad
\text{cascade stages: } N\ (\text{agitation}) \longrightarrow Q_{\mathrm{gas}}\ (\text{sparge flow}) \longrightarrow y_{\mathrm{O}_2}\ (\mathrm{O}_2\text{ fraction}).
$$

When the measured value falls below the setpoint, the controller first raises agitation (the cheapest actuator) up to its shear limit, then gas flow up to its foaming limit, then the oxygen fraction in the sparge gas; when dissolved oxygen rises, it reverses the sequence. Unlike an on/off controller—which drives a persistent limit cycle around the setpoint—a tuned PID cascade tracks growing demand smoothly while placing the least harmful actuator first.

## Time constant and sensor lag

In a lumped, constant-uptake oxygen balance, dissolved oxygen relaxes exponentially toward its steady value $C_{\mathrm{ss}}$ with process time constant $\tau_{\mathrm{O}_2} = 1/(k_L a)$:

$$
\begin{aligned}
\tau_{\mathrm{O}_2}\,\frac{\mathrm{d}C}{\mathrm{d}t} + C &= C_{\mathrm{ss}}, \qquad
  \tau_{\mathrm{O}_2} = \frac{1}{k_L a}, \qquad
  C_{\mathrm{ss}} = C^* - \frac{\mathrm{OUR}}{k_L a}, \\[6pt]
\text{Dimensionless lag ratio:}\quad
  \frac{\tau_p}{\tau_{\mathrm{O}_2}} &= k_L a\,\tau_p.
\end{aligned}
$$

Evaluating at $k_L a = 5.0\ \mathrm{h^{-1}}$ and a typical probe response time $\tau_p = 30\ \mathrm{s}$:

$$
\begin{aligned}
\tau_{\mathrm{O}_2} &= \frac{1}{5.0\ \mathrm{h^{-1}}} = 0.20\ \mathrm{h} = 12\ \mathrm{min}, \\[4pt]
k_L a\,\tau_p &= 5.0\ \mathrm{h^{-1}} \times \frac{30\ \mathrm{s}}{3600\ \mathrm{s/h}} \approx 0.042 \ll 1, \\[4pt]
C_{\mathrm{ss}}(\mathrm{OUR} = 0.60) &= 0.20 - \frac{0.60}{5.0} = 0.08\ \mathrm{mmol/L}, \qquad
C_{\mathrm{ss}}(\mathrm{OUR} = 0.75) = 0.20 - \frac{0.75}{5.0} = 0.05\ \mathrm{mmol/L}.
\end{aligned}
$$

Because $k_L a\,\tau_p = 0.042$ is small, the probe tracks the lumped liquid state closely at this $k_L a$. At $\mathrm{OUR} = 0.60\ \mathrm{mmol/(L\cdot h)}$ the steady concentration is $0.08\ \mathrm{mmol/L}$, and at $\mathrm{OUR} = 0.75\ \mathrm{mmol/(L\cdot h)}$ it drops to $0.05\ \mathrm{mmol/L}$ (the critical level), explaining why the controller can no longer hold $C_{\mathrm{set}} = 0.10\ \mathrm{mmol/L}$.

## Common mistakes

- Treating the vessel's capacity as a constant to be compared with a single demand.
- Using the saturation concentration $C^*$ where the driving force $C^* - C_{\mathrm{set}}$ is needed.
- Expecting oxygen enrichment to be free of hazards.
- Setting the setpoint at the critical level and leaving no margin.
- Ignoring probe lag when $k_L a$ is large (i.e., when $k_L a\,\tau_p$ is not small).
- Forgetting that the required $k_L a$ grows exponentially when the culture does.

## Worked example

**Problem.** A synthetic culture has $q = 1.5 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$, $X_0 = 4.0 \times 10^5\ \mathrm{cells/mL}$ ($4.0 \times 10^8\ \mathrm{cells/L}$), $\mu = 0.025\ \mathrm{h^{-1}}$, $C^* = 0.20\ \mathrm{mmol/L}$, $C_{\mathrm{set}} = 0.12\ \mathrm{mmol/L}$, and a vessel ceiling $k_L a_{\max} = 4.0\ \mathrm{h^{-1}}$. Find the starting requirement, the time to the ceiling, the cell density then, and the oxygen time constant.

$$
\begin{aligned}
\text{Step 1 (demand and } k_L a_{\mathrm{req}}\text{):}\quad
  \mathrm{OUR}_0 &= (1.5 \times 10^{-10})(4.0 \times 10^8) = 0.060\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
  k_L a_{\mathrm{req},0} &= \frac{0.060}{0.20 - 0.12} = 0.75\ \mathrm{h^{-1}}, \\[6pt]
\text{Step 2 (time to ceiling):}\quad
  \text{fold} &= \frac{4.0}{0.75} = \frac{16}{3} \approx 5.33, \qquad
  t_{\max} = \frac{\ln(16/3)}{0.025} \approx 67.0\ \mathrm{h}, \\[6pt]
\text{Step 3 (cell density):}\quad
  X(t_{\max}) &= (4.0 \times 10^5) \times \frac{16}{3} \approx 2.13 \times 10^6\ \mathrm{cells/mL}, \\[6pt]
\text{Step 4 (time constant):}\quad
  \tau_{\mathrm{O}_2} &= \frac{1}{k_L a_{\max}} = \frac{60\ \mathrm{min}}{4} = 15\ \mathrm{min}.
\end{aligned}
$$

## Limits of this lesson

All numbers are synthetic. The model assumes exponential growth, a constant specific uptake, a perfectly mixed liquid and a single first-order oxygen balance; real cultures change their uptake with the state of the cells, gradients appear in large vessels (see the capstone), and the controller's tuning matters. The lesson is not a control design.
