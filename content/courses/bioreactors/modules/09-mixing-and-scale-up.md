# Mixing and scale-up: power, tip speed and what cannot be kept constant

A process that works in a $2\ \mathrm{L}$ vessel has to be run in $2{,}000\ \mathrm{L}$, and the cells should feel the same environment. They will not, and the reason is geometry. When all linear dimensions are multiplied by $10$, the volume grows by $1{,}000$ but the surface, the impeller tip and the time it takes to circulate the liquid grow at different rates, so no single choice of stirrer speed keeps oxygen supply, shear and mixing the same. Scale-up is therefore a choice of what to keep constant, informed by what the cells are sensitive to. This lesson computes power input, Reynolds number, tip speed and mixing time for a stirred vessel, scales them under three common criteria and shows which quantity changes in each case. All values are synthetic and the correlations are textbook-level approximations.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the power input, power per volume, Reynolds number and tip speed of a stirred vessel.
2. Apply the scaling laws for geometrically similar vessels under constant power per volume, constant tip speed and constant speed.
3. Evaluate the trade-offs between criteria and explain why scale-down models are used.

## Power, Reynolds number and tip speed

For fully turbulent flow ($\mathrm{Re} \gtrsim 10^4$) in a stirred vessel, the mechanical power input of an impeller of diameter $D$ turning at speed $N$ ($\mathrm{rev\,s^{-1}}$), together with specific power $P/V$, impeller Reynolds number $\mathrm{Re}$, impeller tip speed $u_{\mathrm{tip}}$, and turbulent blending time $t_{\mathrm{mix}}$, are given by

$$
\begin{aligned}
P &= N_p\,\rho N^3 D^5, &
\frac{P}{V} &= \frac{N_p\,\rho N^3 D^5}{V}, \\[6pt]
\mathrm{Re} &= \frac{\rho N D^2}{\mu}, &
u_{\mathrm{tip}} &= \pi N D, &
t_{\mathrm{mix}} &= \frac{N t_{\mathrm{mix}}}{N},
\end{aligned}
$$

where $N_p$ is the turbulent power number (a geometry-dependent constant, about $1.5$ for the pitched-blade impeller assumed here), $\rho$ is fluid density, $\mu$ is dynamic viscosity, and $N t_{\mathrm{mix}}$ is the dimensionless mixing number (taken as $20$ for illustration).

**Synthetic lab vessel:** $V = 2\ \mathrm{L} = 2.0 \times 10^{-3}\ \mathrm{m^3}$, $D = 6\ \mathrm{cm} = 0.060\ \mathrm{m}$, $N = 200\ \mathrm{rpm} = 200/60 \approx 3.333\ \mathrm{rev\,s^{-1}}$, $\rho = 1000\ \mathrm{kg/m^3}$, and $\mu = 0.70\ \mathrm{mPa\cdot s} = 0.70 \times 10^{-3}\ \mathrm{Pa\cdot s}$. Evaluating all five baseline quantities:

$$
\begin{aligned}
P &= 1.5 \times 1000 \times \left(\frac{200}{60}\right)^3 \times (0.060)^5
   \approx 0.0432\ \mathrm{W}, \\[4pt]
\frac{P}{V} &= \frac{0.0432\ \mathrm{W}}{2.0 \times 10^{-3}\ \mathrm{m^3}}
             = 21.6\ \mathrm{W/m^3}, \\[4pt]
\mathrm{Re} &= \frac{1000 \times (200/60) \times (0.060)^2}{0.70 \times 10^{-3}}
             \approx 17{,}143, \\[4pt]
u_{\mathrm{tip}} &= \pi \left(\frac{200}{60}\right)(0.060)
                  \approx 0.63\ \mathrm{m/s}, \qquad
t_{\mathrm{mix}} = \frac{20}{200/60} = 6.0\ \mathrm{s}.
\end{aligned}
$$

## Scaling by 10 in linear dimension

Keeping geometric similarity across scale factor $\lambda = D_2/D_1 = (V_2/V_1)^{1/3}$, $D$ grows by $\lambda = 10$ and $V \propto D^3$ grows by $\lambda^3 = 1{,}000$. With constant $N_p$, $\rho$, $\mu$, and $N t_{\mathrm{mix}}$, the four transport ratios depend on the speed ratio $N_2/N_1$ and $\lambda$ as

$$
\begin{aligned}
\frac{(P/V)_2}{(P/V)_1} &= \left(\frac{N_2}{N_1}\right)^3 \lambda^2, &
\frac{u_{\mathrm{tip},2}}{u_{\mathrm{tip},1}} &= \left(\frac{N_2}{N_1}\right)\lambda, \\[6pt]
\frac{\mathrm{Re}_2}{\mathrm{Re}_1} &= \left(\frac{N_2}{N_1}\right)\lambda^2, &
\frac{t_{\mathrm{mix},2}}{t_{\mathrm{mix},1}} &= \left(\frac{N_2}{N_1}\right)^{-1}.
\end{aligned}
$$

Enforcing each scale-up rule determines a distinct speed law and distinct downstream scaling exponents:

$$
\begin{aligned}
\text{Constant } P/V\text{:}\quad
  \frac{N_2}{N_1} &= \lambda^{-2/3} = 10^{-2/3} \approx 0.215, \quad
  \frac{u_{\mathrm{tip},2}}{u_{\mathrm{tip},1}} = \lambda^{1/3} \approx 2.15, \quad
  \frac{\mathrm{Re}_2}{\mathrm{Re}_1} = \lambda^{4/3} \approx 21.5, \quad
  \frac{t_{\mathrm{mix},2}}{t_{\mathrm{mix},1}} = \lambda^{2/3} \approx 4.64, \\[6pt]
\text{Constant } u_{\mathrm{tip}}\text{:}\quad
  \frac{N_2}{N_1} &= \lambda^{-1} = 0.100, \quad
  \frac{(P/V)_2}{(P/V)_1} = \lambda^{-1} = 0.10, \quad
  \frac{\mathrm{Re}_2}{\mathrm{Re}_1} = \lambda = 10, \quad
  \frac{t_{\mathrm{mix},2}}{t_{\mathrm{mix},1}} = \lambda = 10, \\[6pt]
\text{Constant } N\text{ (mixing time):}\quad
  \frac{N_2}{N_1} &= 1, \quad
  \frac{(P/V)_2}{(P/V)_1} = \lambda^{2} = 100, \quad
  \frac{u_{\mathrm{tip},2}}{u_{\mathrm{tip},1}} = \lambda = 10, \quad
  \frac{\mathrm{Re}_2}{\mathrm{Re}_1} = \lambda^{2} = 100.
\end{aligned}
$$

Choosing which quantity to hold fixed gives the factors in the table (relative to the lab vessel):

| Kept constant | Speed N | P/V | Tip speed | Reynolds number | Mixing time |
|---|---:|---:|---:|---:|---:|
| Constant P/V | 0.215 | 1 | 2.15 | 21.5 | 4.64 |
| Constant tip speed | 0.100 | 0.10 | 1 | 10 | 10 |
| Constant speed (mixing time) | 1 | 100 | 10 | 100 | 1 |

Evaluating the $2{,}000\ \mathrm{L}$ vessel ($D_2 = 0.60\ \mathrm{m}$) under each criterion:

$$
\begin{aligned}
\text{Constant } P/V\text{:}\quad
  N_2 &= 200 \times 10^{-2/3} \approx 43.1\ \mathrm{rpm}, \quad
  u_{\mathrm{tip},2} \approx 1.35\ \mathrm{m/s}, \quad
  t_{\mathrm{mix},2} \approx 27.8\ \mathrm{s}, \\[4pt]
\text{Constant } u_{\mathrm{tip}}\text{:}\quad
  N_2 &= 20.0\ \mathrm{rpm}, \quad
  \left(\frac{P}{V}\right)_2 = 2.16\ \mathrm{W/m^3}, \quad
  t_{\mathrm{mix},2} = 60.0\ \mathrm{s}, \\[4pt]
\text{Constant } N\text{:}\quad
  N_2 &= 200\ \mathrm{rpm}, \quad
  \left(\frac{P}{V}\right)_2 = 2{,}160\ \mathrm{W/m^3}, \quad
  u_{\mathrm{tip},2} = 6.28\ \mathrm{m/s}.
\end{aligned}
$$

**Constant $P/V$** is the most common choice, since power per volume controls oxygen transfer and the turbulence that suspends cells and microcarriers. It lowers the speed to $N = 43.1\ \mathrm{rpm}$, but tip speed rises to $1.35\ \mathrm{m/s}$, Reynolds number rises $21.5$ times, and mixing time grows from $6.0\ \mathrm{s}$ to $27.8\ \mathrm{s}$. **Constant tip speed** protects against tip-velocity-driven effects but drops $P/V$ to $2.16\ \mathrm{W/m^3}$, so the vessel is stirred ten times less per volume and mixing takes $60\ \mathrm{s}$. **Constant speed** keeps mixing time at $6.0\ \mathrm{s}$ but multiplies $P/V$ by $100$ to $2{,}160\ \mathrm{W/m^3}$ and tip speed by $10$ to $6.28\ \mathrm{m/s}$, which is not feasible for most cells.

## What to hold constant

No answer is right in general. Geometric scale-up also reduces the surface-area-to-volume ratio as $A/V \propto \lambda^{-1}$: for $\lambda = 10$, jacket cooling area and headspace gas-transfer area per unit liquid volume fall by a factor of $10$, tightening thermal removal ($\dot{Q}_{\mathrm{jacket}} = U A \Delta T_{\mathrm{lm}}$) alongside mixing and oxygen supply:

$$
\frac{(A/V)_2}{(A/V)_1} = \frac{\lambda^2}{\lambda^3} = \lambda^{-1},
\qquad
\frac{\dot{Q}_{\mathrm{jacket}}}{V} = U\,\frac{A}{V}\,\Delta T_{\mathrm{lm}} \propto \lambda^{-1}.
$$

The quantity to keep is the one the cells are most sensitive to and the one the process can least afford to lose: oxygen transfer (the $k_L a$ of the lesson on oxygen supply, which rises with $P/V$ and with gas flow), shear damage (tip speed and the eddy sizes of the lesson on shear), or mixing time (for feeds and for pH control). The usual compromise holds $P/V$ or $k_L a$ constant, accepts a longer mixing time, and checks tip speed and jacket heat removal. The consequence is that the large vessel has **concentration gradients** that the small vessel did not: where base is added the pH is locally high, and where cells consume oxygen far from the sparger the dissolved oxygen is locally low. Scale-down models, small vessels operated to reproduce the mixing time and gradients of the large one, are used to expose cells to the large-scale environment before committing to it.

## Common mistakes

- Choosing one criterion and assuming that all the others scale with it.
- Using the stirrer speed in $\mathrm{rpm}$ in $P = N_p \rho N^3 D^5$, which requires revolutions per second ($\mathrm{s^{-1}}$).
- Expecting constant $P/V$ to keep tip speed or mixing time constant.
- Forgetting that the mixing time rises on scale-up at constant $P/V$.
- Using the turbulent power number at a low Reynolds number.
- Assuming the large vessel is well mixed because the small one was.

## Worked example

**Problem.** A synthetic vessel has $D_1 = 5\ \mathrm{cm} = 0.05\ \mathrm{m}$, $V_1 = 1\ \mathrm{L} = 1.0 \times 10^{-3}\ \mathrm{m^3}$, and $N_1 = 240\ \mathrm{rpm} = 4.0\ \mathrm{rev\,s^{-1}}$. It is scaled by $\lambda = 5$ in linear dimension ($D_2 = 0.25\ \mathrm{m}$, $V_2 = 125\ \mathrm{L}$) at constant $P/V$. Find the starting $P/V$, the new speed, and the change in tip speed and mixing time.

$$
\begin{aligned}
\text{Step 1 (starting } P/V\text{):}\quad
  P_1 &= 1.5 \times 1000 \times (4.0)^3 \times (0.05)^5 = 0.030\ \mathrm{W}, \\[4pt]
  \left(\frac{P}{V}\right)_1 &= \frac{0.030\ \mathrm{W}}{1.0 \times 10^{-3}\ \mathrm{m^3}} = 30.0\ \mathrm{W/m^3}, \\[6pt]
\text{Step 2 (new speed):}\quad
  N_2 &= N_1\,\lambda^{-2/3} = 4.0 \times 5^{-2/3} \approx 1.37\ \mathrm{rev\,s^{-1}} \approx 82.1\ \mathrm{rpm}, \\[6pt]
\text{Step 3 (tip speed):}\quad
  u_{\mathrm{tip},1} &= \pi(4.0)(0.05) \approx 0.63\ \mathrm{m/s}, \qquad
  u_{\mathrm{tip},2} = \pi(1.37)(0.25) \approx 1.07\ \mathrm{m/s}
  \quad (\text{factor } \lambda^{1/3} = 5^{1/3} \approx 1.71), \\[6pt]
\text{Step 4 (mixing time):}\quad
  t_{\mathrm{mix},1} &= \frac{20}{4.0} = 5.0\ \mathrm{s}, \qquad
  t_{\mathrm{mix},2} = \frac{20}{1.37} \approx 14.6\ \mathrm{s}
  \quad (\text{factor } \lambda^{2/3} = 5^{2/3} \approx 2.92).
\end{aligned}
$$

## Limits of this lesson

All numbers are synthetic. The scaling laws assume geometric similarity, turbulent flow with a constant power number, and a constant dimensionless mixing time; real vessels have baffles, gas sparging (which lowers the power drawn), multiple impellers and non-ideal flow. Nothing here is a design for any real vessel.
