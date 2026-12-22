# Homeostasis and feedback

Homeostasis is the regulation of internal conditions within ranges compatible with function. It is dynamic: inputs and outputs continue while stored quantities and regulated variables change. A sensor detects information about a variable, a controller compares it with a reference or operating range, and effectors alter the processes that influence it. This sensor-controller-effector description is a model of organization, not a claim that every physiological system has one fixed setpoint or one central controller.

## Start with a balance

For an amount $A$ in a compartment, mass conservation states

$$
\begin{aligned}
\frac{dA}{dt} &= \text{rate in} - \text{rate out}, \\
\frac{dA}{dt} &= 0 \iff \text{rate in} = \text{rate out} \quad (\text{steady state}).
\end{aligned}
$$

At steady state, the two rates balance and the amount is constant. A steady state does not require zero flow; continuous input can be balanced by continuous removal. If the rates depend on the state, a perturbation creates a restoring change in the net balance. Units expose algebraic mistakes: a rate in $\mu\mathrm{mol/min}$ divided by a volume in $\mathrm{L}$ gives a concentration rate in $\mu\mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}$.

For a constructed well-mixed compartment of constant volume $V$, solute input rate $r$, and first-order clearance constant $k$, setting $A = VC$ gives the concentration ODE and steady-state equilibrium $C^*$:

$$
\begin{aligned}
V\frac{dC}{dt} &= r - kVC \implies \frac{dC}{dt} = \frac{r}{V} - kC, \\
0 &= \frac{r}{V} - kC^* \implies C^* = \frac{r}{kV}.
\end{aligned}
$$

With $r = 12\;\mu\mathrm{mol/min}$, $V = 2\;\mathrm{L}$, and $k = 0.3\;\mathrm{min}^{-1}$, the equilibrium is $C^* = 12 / (0.3 \times 2) = 20\;\mu\mathrm{mol/L}$. Evaluating the net balance above and below $C^*$ shows its restoring sign:

$$
\begin{aligned}
C = 30\;\mu\mathrm{mol/L}:&\quad \frac{dC}{dt} = \frac{12}{2} - (0.3)(30) = -3\;\mu\mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}, \\
C = 10\;\mu\mathrm{mol/L}:&\quad \frac{dC}{dt} = \frac{12}{2} - (0.3)(10) = +3\;\mu\mathrm{mol}\cdot\mathrm{L}^{-1}\cdot\mathrm{min}^{-1}.
\end{aligned}
$$

At $C = 30\;\mu\mathrm{mol/L}$, removal is $kVC=18$ µmol/min, greater than the $12\;\mu\mathrm{mol/min}$ input, so concentration falls. At $C = 10\;\mu\mathrm{mol/L}$, removal is $6\;\mu\mathrm{mol/min}$ and concentration rises. State-dependent removal opposes deviations around $C^*$.

## Feedback direction and response time

Negative feedback reduces a deviation: a rise in the regulated variable evokes a response that tends to lower it, or a fall evokes one that tends to raise it. Positive feedback amplifies a change; it can drive a process decisively, but requires a terminating event or constraint. Sign is defined by the response direction relative to the initial deviation, not by whether a hormone, nerve, or organ participates.

For this clearance model, define the deviation $\delta C(t) = C(t) - C^*$. Because $r/V = kC^*$, the constant terms cancel and $\delta C$ decays exponentially:

$$
\begin{aligned}
\frac{d(\delta C)}{dt} &= \frac{r}{V} - k(C^* + \delta C) = -k\,\delta C, \\
\delta C(t) &= \delta C(0)\,e^{-kt} = \delta C(0)\,e^{-t/\tau}.
\end{aligned}
$$

The first-order response time constant $\tau$ and remaining fraction after one $\tau$ are

$$
\tau = \frac{1}{k} = \frac{1}{0.3\;\mathrm{min}^{-1}} = 3.33\;\mathrm{min}, \qquad \frac{\delta C(\tau)}{\delta C(0)} = e^{-1} \approx 0.368.
$$

After one time constant, about 36.8% of the initial deviation remains. This is a property of this first-order model, not a universal physiological response time.

Homeostatic regulation can preserve a measured variable while changing control effort: increasing removal to offset a larger input keeps $C$ near its reference while the effector works harder. A normal value alone therefore does not reveal reserve or effort, and compensation can be incomplete, delayed, or capacity-limited. Later lessons separate steady-state balance, feedback gain, transport, and physiological reserve.

All values here are synthetic teaching examples. The one-compartment equation omits distribution, multiple pathways, saturable transport, and measurement uncertainty. It gives no medical advice and describes no real person's health.
