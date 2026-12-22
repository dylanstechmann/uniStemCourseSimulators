# Membrane potential: the Nernst potential, the Goldman–Hodgkin–Katz equation and why extracellular potassium matters

Every living cell maintains different ion concentrations inside and outside, and its membrane lets some ions cross much more easily than others. The result is a transmembrane voltage—the membrane potential—that underlies nerve signalling, muscle contraction, and many transport and signalling processes. This lesson derives the equilibrium voltage set by a single permeant ion, combines multiple ions into the resting potential, and uses the model to predict how a change in extracellular potassium shifts membrane voltage. All concentrations and permeabilities are synthetic and round.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the Nernst equilibrium potential of an ion from its concentrations on either side of the membrane.
2. Compute a resting membrane potential from relative permeabilities with the Goldman–Hodgkin–Katz equation, and as a conductance-weighted average of reversal potentials.
3. Predict how a change in extracellular potassium shifts the resting potential, and explain why it changes less than the potassium equilibrium potential does.

## The Nernst potential

If a membrane is permeable to a single ion species $i$ of valence $z$, diffusive flux down the concentration gradient continues until the transmembrane electrical potential $V_m = V_{\mathrm{in}} - V_{\mathrm{out}}$ produces an equal and opposite electrical force, setting the electrochemical potential difference $\Delta\tilde{\mu}_i$ to zero:

$$
\begin{aligned}
\Delta\tilde{\mu}_i &= RT\ln\!\left(\frac{[\mathrm{ion}]_{\mathrm{in}}}{[\mathrm{ion}]_{\mathrm{out}}}\right) + zF E_{\mathrm{ion}} = 0, \\
E_{\mathrm{ion}} &= \frac{RT}{zF}\ln\!\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right) = \frac{2.303\,RT}{zF}\log_{10}\!\left(\frac{[\mathrm{ion}]_{\mathrm{out}}}{[\mathrm{ion}]_{\mathrm{in}}}\right).
\end{aligned}
$$

This is the **Nernst (equilibrium) potential**. At body temperature $T = 310.15\;\mathrm{K}$ ($37\;{^\circ\mathrm{C}}$), $RT/F = 26.73\;\mathrm{mV}$, and multiplying by $\ln 10 \approx 2.303$ yields $61.5\;\mathrm{mV}$ per tenfold concentration ratio for a monovalent ion ($|z| = 1$; divide by $z$ for divalent ions or anions). The sign convention is inside relative to outside.

**Synthetic concentrations ($\mathrm{mM}$).** Taking $[\mathrm{K}^+]_{\mathrm{out}} = 5\;\mathrm{mM}$, $[\mathrm{K}^+]_{\mathrm{in}} = 140\;\mathrm{mM}$, $[\mathrm{Na}^+]_{\mathrm{out}} = 145\;\mathrm{mM}$, and $[\mathrm{Na}^+]_{\mathrm{in}} = 12\;\mathrm{mM}$:

$$
\begin{aligned}
E_{\mathrm{K}} &= 61.5\log_{10}\!\left(\frac{5}{140}\right) = -89.1\;\mathrm{mV}, \\
E_{\mathrm{Na}} &= 61.5\log_{10}\!\left(\frac{145}{12}\right) = +66.6\;\mathrm{mV}.
\end{aligned}
$$

The two reversal potentials sit far apart: a membrane permeable solely to potassium would rest near $-89\;\mathrm{mV}$, whereas one permeable solely to sodium would sit near $+67\;\mathrm{mV}$.

## From currents to the resting potential

For ohmic ionic pathways $I_i = g_i(V_m - E_i)$, steady state with zero net current ($\sum_i I_i = 0$) determines the resting voltage as the conductance-weighted average (**chord-conductance equation**):

$$
\sum_i g_i(V_m - E_i) = 0 \implies V_m = \frac{\sum_i g_i E_i}{\sum_i g_i}.
$$

Evaluating synthetic resting conductances ($g_{\mathrm{K}} = 1.0$, $g_{\mathrm{Na}} = 0.15$) versus a high-sodium depolarization ($g_{\mathrm{Na}} = 20\,g_{\mathrm{K}}$):

$$
\begin{aligned}
\text{Rest:}&\quad V_m = \frac{(1.0)(-89.1) + (0.15)(66.6)}{1.0 + 0.15} = -68.8\;\mathrm{mV}, \\
\text{High }g_{\mathrm{Na}}:&\quad V_m = \frac{(1)(-89.1) + (20)(66.6)}{1 + 20} = +59\;\mathrm{mV}.
\end{aligned}
$$

At rest, $V_m$ sits close to $E_{\mathrm{K}}$ because potassium dominates membrane conductance. During an action potential, voltage-gated sodium channels open and $g_{\mathrm{Na}}$ surges; the true peak still falls short of $E_{\mathrm{Na}}$ because sodium channels inactivate and potassium channels open within a millisecond or two.

The **Goldman–Hodgkin–Katz (GHK) voltage equation** derives the zero-net-current steady state under a constant-field assumption directly from ion concentrations and relative membrane permeabilities $P_i$:

$$
V_m = \frac{RT}{F}\ln\!\left(\frac{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{in}}}{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{in}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{in}} + P_{\mathrm{Cl}}[\mathrm{Cl}^-]_{\mathrm{out}}}\right).
$$

Notice that negatively charged chloride ($z = -1$) enters inverted: $[\mathrm{Cl}^-]_{\mathrm{in}}$ in the numerator and $[\mathrm{Cl}^-]_{\mathrm{out}}$ in the denominator, pulling $V_m$ toward $E_{\mathrm{Cl}}$. For monovalent cations alone at $37\;{^\circ\mathrm{C}}$ with relative permeabilities $P_{\mathrm{K}} : P_{\mathrm{Na}} = 1 : 0.04$:

$$
V_m = 61.5\log_{10}\!\left(\frac{(1)(5) + (0.04)(145)}{(1)(140) + (0.04)(12)}\right) = 61.5\log_{10}\!\left(\frac{10.8}{140.48}\right) = -68.6\;\mathrm{mV}.
$$

## Why extracellular potassium matters

Raise extracellular potassium from $5$ to $8\;\mathrm{mM}$ while keeping all other concentrations and permeabilities unchanged. Comparing the Nernst shift $\Delta E_{\mathrm{K}}$ with the GHK shift $\Delta V_m$:

$$
\begin{aligned}
E_{\mathrm{K}}' &= 61.5\log_{10}\!\left(\frac{8}{140}\right) = -76.5\;\mathrm{mV} \implies \Delta E_{\mathrm{K}} = -76.5 - (-89.1) = +12.6\;\mathrm{mV}, \\
V_m' &= 61.5\log_{10}\!\left(\frac{8 + (0.04)(145)}{140 + (0.04)(12)}\right) = -62.0\;\mathrm{mV} \implies \Delta V_m = -62.0 - (-68.6) = +6.6\;\mathrm{mV}.
\end{aligned}
$$

The cell depolarizes less than $E_{\mathrm{K}}$ ($+6.6\;\mathrm{mV}$ versus $+12.6\;\mathrm{mV}$) because the additive sodium term $P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}}$ in the GHK numerator damps the fractional sensitivity of the ratio:

$$
\frac{\partial V_m}{\partial [\mathrm{K}^+]_{\mathrm{out}}} = \frac{RT}{F}\,\frac{P_{\mathrm{K}}}{P_{\mathrm{K}}[\mathrm{K}^+]_{\mathrm{out}} + P_{\mathrm{Na}}[\mathrm{Na}^+]_{\mathrm{out}}} < \frac{RT}{F}\,\frac{1}{[\mathrm{K}^+]_{\mathrm{out}}} = \frac{\partial E_{\mathrm{K}}}{\partial [\mathrm{K}^+]_{\mathrm{out}}}.
$$

A depolarization of $+6.6\;\mathrm{mV}$ brings $V_m$ closer to threshold, yet it does not simply make the cell "more excitable": sustained depolarization also drives steady-state inactivation of voltage-gated sodium channels, reducing channel availability. The net excitability outcome depends on the size and duration of the shift, which is why extracellular potassium disturbances are studied in physiology and managed by clinicians; this lesson explains the arithmetic only and gives no medical advice.

## Common mistakes

- Flipping the concentration ratio $[\mathrm{ion}]_{\mathrm{out}}/[\mathrm{ion}]_{\mathrm{in}}$, which reverses the sign of the Nernst potential.
- Using $61.5\;\mathrm{mV}$ per decade without adjusting for valence $z$ or temperature $T \neq 37\;{^\circ\mathrm{C}}$.
- Treating the resting potential as equal to $E_{\mathrm{K}}$, ignoring the depolarizing pull of sodium permeability.
- Expecting resting $V_m$ to track $\Delta E_{\mathrm{K}}$ one-for-one when $[\mathrm{K}^+]_{\mathrm{out}}$ changes.
- Equating conductance $g_i$ with permeability $P_i$: conductance depends on ion concentrations as well as channel permeability.
- Assuming depolarization always increases excitability, neglecting sodium-channel inactivation.

## Worked example

**Problem.** In a second synthetic cell, $[\mathrm{K}^+]_{\mathrm{out}} = 4\;\mathrm{mM}$, $[\mathrm{K}^+]_{\mathrm{in}} = 150\;\mathrm{mM}$, $[\mathrm{Na}^+]_{\mathrm{out}} = 140\;\mathrm{mM}$, and $[\mathrm{Na}^+]_{\mathrm{in}} = 10\;\mathrm{mM}$, with $P_{\mathrm{K}} : P_{\mathrm{Na}} = 1 : 0.05$. Find $E_{\mathrm{K}}$ and the GHK resting potential at $37\;{^\circ\mathrm{C}}$.

**Step 1–3: Nernst, GHK, and sodium pull.**

$$
\begin{aligned}
E_{\mathrm{K}} &= 61.5\log_{10}\!\left(\frac{4}{150}\right) = -96.9\;\mathrm{mV}, \\
V_m &= 61.5\log_{10}\!\left(\frac{4 + (0.05)(140)}{150 + (0.05)(10)}\right) = 61.5\log_{10}\!\left(\frac{11.0}{150.5}\right) = -69.9\;\mathrm{mV}, \\
V_m - E_{\mathrm{K}} &= -69.9 - (-96.9) \approx +26.9\;\mathrm{mV}.
\end{aligned}
$$

The resting membrane potential sits $26.9\;\mathrm{mV}$ positive to $E_{\mathrm{K}}$ because of the $5\%$ relative sodium permeability.

## Limits of this lesson

The values are synthetic. The GHK equation assumes a constant transmembrane electric field and independent ion permeation; real channels exhibit voltage- and time-dependent gating, electrogenic pumps (such as the $\mathrm{Na}^+/\mathrm{K}^+$-ATPase) contribute a small direct current, and cell volume and ion concentrations evolve over time. Excitability depends on channel kinetics and cable properties, developed in separate lessons.
