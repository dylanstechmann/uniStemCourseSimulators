# Current Mirrors, Active Loads, and High-Compliance Mirror Topologies

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; device matching parameters are synthetic educational models rather than foundry Monte Carlo PDK statistics.

## 1. Simple BJT and MOS Current Mirrors and Systematic Errors

Integrated analog amplifiers replace bulky passive bias resistors with current mirrors that replicate a reference current $I_{\text{ref}}$ across matched transistors sharing a common $V_{BE}$ or $V_{GS}$. In a simple two-transistor BJT mirror with identical emitter areas ($I_{S1} = I_{S2}$) and finite common-emitter gain $\beta_F$ (neglecting Early voltage), the reference branch supplies both $I_{C1}$ and the two base currents:

$$I_{\text{ref}} = I_{C1} + I_{B1} + I_{B2} = I_{C2}\left(1 + \frac{2}{\beta_F}\right) \implies I_{\text{out}} = I_{C2} = \frac{I_{\text{ref}}}{1 + 2 / \beta_F}.$$

Adding a third emitter-follower beta-helper transistor drops base loading error from $2/\beta_F$ down to $2/[\beta_F(\beta_F + 1)]$, whereas a Wilson three-transistor mirror simultaneously shrinks $\beta_F$ error and boosts output resistance to $\sim \frac{\beta_F r_{o2}}{2}$.

In a simple NMOS mirror with aspect ratios $(W/L)_1$ and $(W/L)_2$ operating in saturation ($V_{DS2} \ge V_{ov}$), gate DC current is zero, so $\beta_F$ error disappears; however, channel-length modulation causes output current to track $V_{DS2} \neq V_{DS1} = V_{GS1}$:

$$I_{\text{out}} = I_{\text{ref}}\,\frac{(W/L)_2}{(W/L)_1}\,\frac{1 + \lambda V_{DS2}}{1 + \lambda V_{GS1}}.$$

## 2. Widlar Current Sources and Cascode Current Mirrors

When microampere bias currents are needed without megohm on-chip resistors, the Widlar source inserts a small degeneration resistor $R_2$ in the output emitter (or source) to create a logarithmic reduction in BJT current:

$$V_T \ln\!\left(\frac{I_{\text{ref}}}{I_{\text{out}}}\right) = I_{\text{out}} R_2 \quad (\text{neglecting } I_B\text{ and } V_A).$$

To suppress output-conductance current variation in CMOS mirrors, a cascode current mirror shields $M_2$'s drain near $V_{GS1} - V_{th}$ using a stacked cascode transistor, elevating output resistance from $r_{o2}$ to $R_{\text{out}} \approx g_{m,\text{cas}} r_{o,\text{cas}} r_{o2}$. Using a wide-swing (low-voltage) cascode bias reduces minimum output compliance from $V_{th} + 2V_{ov}$ down to $2V_{ov}$.

## 3. Active-Loaded Common-Source and Common-Emitter Gain

Using a high-impedance current mirror as the drain load of an amplifier transistor converts small-signal current $g_{m1} v_{\text{in}}$ into voltage across the parallel drain resistances without consuming large DC resistor voltage drop:

$$A_{v0} = -g_{m1}\left(r_{o1} \parallel r_{o2}\right) = -\frac{g_{m1}}{g_{ds1} + g_{ds2}}, \qquad r_{o1} = \frac{1}{\lambda_1 I_D}, \quad r_{o2} = \frac{1}{\lambda_2 I_D}.$$

## 4. Worked Example: Active-Loaded CMOS Gain and BJT Mirror Error

Consider two synthetic calculations:
1. **Simple BJT mirror error:** With $I_{\text{ref}} = 1.200\text{ mA}$, matched devices ($1:1$), and $\beta_F = 40$ (low lateral PNP gain, neglecting $V_A$), $I_{\text{out}} = \frac{1.200}{1 + 2/40} = \frac{1.200}{1.050} = 1.1429\text{ mA}$ (a $-4.76\%$ systematic deficit).
2. **Active-loaded NMOS amplifier with PMOS current-source load:** Biased at $I_D = 0.400\text{ mA}$ with $g_{m1} = 3.20\text{ mS}$, $\lambda_n = 0.040\text{ V}^{-1}$, and $\lambda_p = 0.060\text{ V}^{-1}$:
   $$r_{on} = \frac{1}{0.040 \times 0.400\text{ mA}} = 62.50\text{ k}\Omega, \qquad r_{op} = \frac{1}{0.060 \times 0.400\text{ mA}} = 41.67\text{ k}\Omega.$$
   The parallel load resistance is $62.50 \parallel 41.67 = 25.00\text{ k}\Omega$, giving open-circuit gain $A_{v0} = -3.20\text{ mS} \times 25.00\text{ k}\Omega = -80.0$.

## 5. Model Assumptions and Scope Boundaries

The Widlar and BJT mirror formulas above assume identical emitter saturation currents and isothermal matching across the pair; thermal gradients of even $1\text{ K}$ create roughly $3.3\%$ collector-current mismatch via $V_{BE}(T)$. Random dopant fluctuation and lithographic $W/L$ mismatch are deferred to Week 8's differential offset analysis.
