# Point Kinetics & Inhour Load-Following Ledger

A load-following ledger asks how a synthetic core responds to a declared reactivity step, how long the resulting stable period lasts, and how temperature feedback changes the accounting. This reading develops a one-group point-kinetics screen, the prompt-jump relation, the one-group inhour relation, a feedback-sign ledger and a bounded maneuver budget. Every value is a synthetic teaching input. The reading does not provide a reactor operating procedure, a setpoint list, a safety determination or a licensing basis.

## Point-kinetics ledger

A one-group point-kinetics model collapses the core to a single neutron population $n(t)$ and one effective delayed-precursor group $C(t)$. With effective delayed-neutron fraction $\beta_{\text{eff}}$, prompt neutron lifetime $\Lambda$ and one-group precursor decay constant $\lambda$, the screening equations are

$$\frac{dn}{dt}=\frac{\rho-\beta_{\text{eff}}}{\Lambda}n+\lambda C,$$

$$\frac{dC}{dt}=\frac{\beta_{\text{eff}}}{\Lambda}n-\lambda C.$$

Here $\rho$ is reactivity relative to critical, and $\beta_{\text{eff}}$ is the fraction of fissions whose neutrons appear after a delay. The delayed fraction is the reason a small positive reactivity step does not change power instantaneously in the same way as a prompt-only model would. Immediately after a constant step $\rho$ applied from a near-equilibrium state, with precursor concentration treated as unchanged during the prompt jump, the power ratio is

$$\frac{n(0^+)}{n(0^-)}=\frac{\beta_{\text{eff}}}{\beta_{\text{eff}}-\rho}.$$

The formula is an algebraic screening result, not a transient code. For positive $\rho$ below $\beta_{\text{eff}}$ the ratio is greater than one; the percentage increase is $100\rho/(\beta_{\text{eff}}-\rho)$. If $\rho$ approaches or exceeds $\beta_{\text{eff}}$, the prompt-jump formula predicts very large or singular behavior, which lies outside the bounded synthetic examples used here. The prompt jump depends on the applied step before feedback. Temperature feedback at later times changes the net reactivity for the period and power evolution, not the instantaneous precursor state.

## Stable period and the inhour relation

A stable reactor period $T$ is the time constant in $n(t)\propto \exp(t/T)$. Substituting the same exponential form for $C(t)$ into the one-group equations gives the one-group inhour relation

$$\rho=\frac{\Lambda}{T}+\frac{\beta_{\text{eff}}}{1+\lambda T}.$$

The relation is often written in dollars by dividing by $\beta_{\text{eff}}$:

$$\frac{\rho}{\beta_{\text{eff}}}=\frac{\Lambda}{\beta_{\text{eff}}T}+\frac{1}{1+\lambda T}.$$

For a given $\rho$ and positive constants, the positive root $T>0$ can be obtained from the quadratic form

$$\rho\lambda T^2+(\rho-\beta_{\text{eff}}-\Lambda\lambda)T-\Lambda=0.$$

The prompt term $\Lambda/T$ is small for a thermal core with a short prompt lifetime, so the delayed term usually sets the period scale. A larger positive reactivity shortens the stable period; negative reactivity gives a negative period or a decaying state. Reporting a period without the assumed $\Lambda$, $\beta_{\text{eff}}$ and $\lambda$ is incomplete because the arithmetic depends on all three.

## Feedback sign and bounded maneuver accounting

Temperature feedback couples the kinetics screen to the thermal ledger. For a declared linear coefficient $\alpha_T$ and temperature change $\Delta T$, the feedback reactivity is

$$\rho_{\text{feedback}}=\alpha_T\Delta T.$$

A negative $\alpha_T$ with a positive temperature rise produces negative feedback reactivity. The net reactivity after feedback is the signed sum of the commanded step and feedback:

$$\rho_{\text{net}}=\rho_{\text{command}}+\rho_{\text{feedback}}.$$

A bounded maneuver ledger reports both the signed net value and a gross absolute movement that is compared with a declared budget:

$$B_{\text{used}}=|\rho_{\text{command}}|+|\rho_{\text{feedback}}|,\qquad M_B=B_{\text{limit}}-B_{\text{used}}.$$

The two quantities answer different questions. The signed net reactivity controls the post-feedback period direction and magnitude in the model. The gross absolute charge shows how much reactivity movement the maneuver consumes against an arbitrary teaching budget. A positive gross margin does not certify a real maneuver; it only shows that the synthetic accounting fits the declared budget. Feedback signs must be carried explicitly because a sign error can reverse the reported period direction even when the absolute arithmetic is unchanged.

## Derivation

Start from the two one-group point-kinetics equations and seek a constant-period solution $n(t)=n_0e^{t/T}$ and $C(t)=C_0e^{t/T}$. The second equation gives $C_0=\beta_{\text{eff}}n_0/[\Lambda(1+\lambda T)]$. Substituting into the first equation and cancelling $n_0$ yields $\rho=\Lambda/T+\beta_{\text{eff}}/(1+\lambda T)$, which rearranges to the quadratic in $T$. For the prompt jump, set $\rho$ constant, ignore precursor changes and feedback over the prompt timescale, and compare the prompt source terms immediately before and after the step; the ratio of prompt multiplication factors is $\beta_{\text{eff}}/(\beta_{\text{eff}}-\rho)$. The feedback ledger follows from adding signed reactivity contributions and from defining the gross budget charge as the sum of absolute contributions. The derivation is algebraic throughout and assumes a single delayed group and constant coefficients.

## Fully worked example

Take synthetic constants $\beta_{\text{eff}}=0.0065$, $\lambda=0.08\ \text{s}^{-1}$ and $\Lambda=0.0001\ \text{s}$. A step inserts $\rho_{\text{step}}=+250.5$ pcm, which is $0.002505$. Solving the inhour relation for a 20 s period gives

$$\rho=\frac{0.0001}{20}+\frac{0.0065}{1+0.08\times20}=0.000005+0.0025=0.002505.$$

This is 250.5 pcm, so $T=20$ s is the stable period of the unopposed step. The prompt-jump ratio for that applied step is

$$\frac{0.0065}{0.0065-0.002505}=1.6270,$$

an immediate prompt increase of about 62.70% from the pre-step power, before the slower delayed evolution.

Now apply a negative fuel-temperature coefficient of $\alpha_T=-2.5$ pcm/K with a 40 K rise. The feedback contribution is $-2.5\times40=-100$ pcm. The net reactivity after feedback is

$$\rho_{\text{net}}=250.5-100.0=150.5\ \text{pcm}.$$

Solving the same inhour relation with $\rho=0.001505$ gives a longer stable period of about 41.57 s. Notice that the immediate prompt jump is still evaluated with the applied 250.5 pcm step; feedback develops after the prompt transient and reduces the net reactivity that governs the later period.

The declared gross absolute maneuver budget is 400 pcm. The gross charge is

$$B_{\text{used}}=250.5+100.0=350.5\ \text{pcm},$$

leaving a synthetic budget margin of

$$M_B=400.0-350.5=49.5\ \text{pcm}.$$

The ledger shows a positive net reactivity of 150.5 pcm, a positive gross budget margin of 49.5 pcm and a longer period than the unopposed step. These are synthetic teaching results. They do not establish that a real core would follow a load, that a procedural limit is satisfied, or that the point-kinetics assumptions hold for a real transient.

## Limits and review questions

The model is spatially collapsed, uses one effective delayed group, and assumes constant coefficients over the step. The prompt-jump relation ignores precursor evolution and feedback during the prompt timescale. It does not resolve spatial flux shape, rod shadowing, xenon transients, two-phase feedback, or nonlinear temperature dependence. The inhour relation is a screening equation, not an operational reactivity computer, and the gross budget is an arbitrary teaching bound.

A reviewer should ask whether $\beta_{\text{eff}}$, $\Lambda$ and $\lambda$ are declared with their evidence class, whether the applied step is separated from post-feedback net reactivity, whether the feedback sign is consistent with the declared coefficient, and whether the report avoids operational, safety or licensing claims. The capstone uses this reading to build an auditable load-following ledger, not to authorize a reactor maneuver.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-doe-reactor-theory-v2` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 2, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL2.pdf
- `nsic-mit-ocw-22-02` — MIT OCW 22.02 — Introduction to Applied Nuclear Physics, Massachusetts Institute of Technology OpenCourseWare. https://ocw.mit.edu/courses/22-02-introduction-to-applied-nuclear-physics-spring-2012/
- `nsic-doe-nuclear-physics-v1` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf
