# Complement Cascade Kinetics, C3 Amplification, and MAC Lysis Thresholds

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Convergence of Classical, Lectin, and Alternative Pathways on C3

The complement system is an extracellular proteolytic network in which sequential zymogen cleavages amplify small surface triggers into opsonization, chemotactic anaphylatoxin release (C3a, C5a), and membrane attack complex (MAC, C5b-9) assembly. Three initiation routes converge at the cleavage of central component C3 into C3a and covalently reactive C3b:
- **Classical pathway:** C1q binds clustered antibody Fc regions (requiring closely spaced IgG hexamers or single surface-bound IgM) to activate C1r/C1s, cleaving C4 and C2 into the classical C3 convertase C4b2a.
- **Lectin pathway:** Mannose-binding lectin (MBL) or ficolins recognize repetitive microbial carbohydrate arrays, activating MASP-1/MASP-2 to likewise assemble C4b2a.
- **Alternative pathway:** Spontaneous hydrolysis ("tick-over") of the internal C3 thioester forms $\text{C3(H}_2\text{O)}$, generating fluid-phase and nascent surface-deposited C3b that binds Factor B; Factor D cleaves Factor B to form the alternative C3 convertase C3bBb.

Because every C3b molecule deposited on a permissive surface can seed a new C3bBb convertase, the alternative pathway operates as an autocatalytic positive-feedback amplifier. On host cells, sialic acid and glycosaminoglycan surfaces recruit Factor H, accelerating C3bBb decay and serving as a cofactor for Factor I cleavage of C3b into inactive iC3b, alongside membrane regulators DAF (CD55), MCP (CD46), and CD59.

## 2. Michaelis-Menten Cleavage Flux and Exponential Amplification Thresholds

When an active convertase population $[E_{\text{conv}}]$ processes abundant plasma C3 (concentration $[\text{C3}]$) with catalytic turnover $k_{\text{cat}}$ and Michaelis constant $K_M$, the instantaneous C3 cleavage flux $v$ is:

$$v = \frac{k_{\text{cat}} [E_{\text{conv}}] [\text{C3}]}{K_M + [\text{C3}]}.$$

Only a small fraction $f_{\text{dep}}$ of cleaved C3b attaches covalently via its short-lived thioester before water hydrolysis inactivates it (hydrolysis half-life in the tens of microseconds). Coupling surface deposition rate $k_{\text{amp}}$ (driven by Factor B/D recruitment and properdin stabilization) against regulator-mediated decay rate $k_{\text{decay}}$ yields a linear growth ODE for active surface C3b density $B(t)$ prior to surface saturation:

$$\frac{dB}{dt} = (k_{\text{amp}} - k_{\text{decay}}) B(t) \implies B(t) = B_0 \exp\!\left[(k_{\text{amp}} - k_{\text{decay}}) t\right].$$

This simple inequality defines a kinetic self-versus-non-self threshold: on host surfaces where Factor H boosts $k_{\text{decay}} > k_{\text{amp}}$, initial tick-over C3b decays exponentially; on unprotected microbial surfaces where $k_{\text{amp}} > k_{\text{decay}}$, surface C3b amplifies explosively with doubling time $t_{\text{double}} = \ln(2) / (k_{\text{amp}} - k_{\text{decay}})$, driving the shift from C3 convertase to C5 convertase (C3bBbC3b or C4b2aC3b).

## 3. Poisson Statistics of MAC Pore Formation and Lysis

Once C5 convertase cleaves C5 into C5a and C5b, sequential non-enzymatic assembly of C6, C7, C8, and multiple C9 subunits constructs a transmembrane $\beta$-barrel MAC pore. Because MAC insertion across individual target cells occurs as discrete rare events with mean functional pores per cell $\lambda_{\text{MAC}}$, pore counts follow a Poisson distribution:

$$P(j\text{ pores}) = \frac{\lambda_{\text{MAC}}^j e^{-\lambda_{\text{MAC}}}}{j!}.$$

Under the classic single-hit lysis model (one functional MAC pore suffices to collapse osmotic and ionic gradients in an unarmored synthetic vesicle or bacterium), the survival fraction is $P(0) = e^{-\lambda_{\text{MAC}}}$ and the lysed fraction is:

$$P_{\text{lysis},1} = 1 - e^{-\lambda_{\text{MAC}}}.$$

If host CD59 or thick cell-wall repair requires at least $k$ simultaneous pores ($k \ge 2$) to overcome repair flux, the multi-hit lysis probability decreases sharply to:

$$P_{\text{lysis},k} = 1 - \sum_{j=0}^{k-1} \frac{\lambda_{\text{MAC}}^j e^{-\lambda_{\text{MAC}}}}{j!}.$$

## 4. Worked Example: Synthetic Complement Surface `SynthComp-2`

Suppose an unprotected synthetic target surface `SynthComp-2` starts with $B_0 = 200$ active C3b sites/cell, amplification rate $k_{\text{amp}} = 0.180\text{ min}^{-1}$, and decay rate $k_{\text{decay}} = 0.060\text{ min}^{-1}$. Separately, terminal assembly deposits a mean of $\lambda_{\text{MAC}} = 2.40$ pores/cell.

1. **Net amplification rate and doubling time:**
   $$k_{\text{net}} = 0.180 - 0.060 = 0.120\text{ min}^{-1}, \qquad t_{\text{double}} = \frac{\ln(2)}{0.120} = 5.776\text{ min}.$$
2. **Surface C3b density after $t = 20.0\text{ min}$ (pre-saturation):**
   $$B(20) = 200 \exp(0.120 \times 20.0) = 200 \exp(2.40) = 200 \times 11.023 = 2205\text{ sites/cell}.$$
3. **Single-hit vs. two-hit MAC lysis:** Under single-hit lysis ($k = 1$), survival is $e^{-2.40} = 0.09072$ and lysis is $1 - 0.09072 = 0.9093$ (90.9%). If a synthetic CD59 analogue shifts the threshold to $k = 2$ pores, survival becomes $(1 + 2.40)e^{-2.40} = 3.40 \times 0.09072 = 0.3084$, dropping lysis to $1 - 0.3084 = 0.6916$ (69.2%).
4. **C3 convertase cleavage flux:** For $[E_{\text{conv}}] = 10.0\text{ nM}$, $k_{\text{cat}} = 2.0\text{ s}^{-1}$, $K_M = 4.0\ \mu\text{M}$, and $[\text{C3}] = 6.0\ \mu\text{M}$,
   $$v = \frac{2.0 \times 10.0\text{ nM} \times 6.0}{4.0 + 6.0} = 12.0\text{ nM/s}.$$

## 5. Model Assumptions and Non-Operational Boundaries

Exponential C3b growth holds only while surface acceptor hydroxyl/amine sites and plasma Factor B remain un-depleted; Poisson MAC statistics assume independent pore insertion across homogeneous cells without sublytic membrane blebbing. All numbers and constructs (`SynthComp-2`) are synthetic models; no clinical complement-inhibition dosing, diagnostic hemolytic assay calibration, or wet-lab serum handling protocol is included.
