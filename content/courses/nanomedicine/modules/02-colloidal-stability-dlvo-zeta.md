# Module 2: Colloidal Stability & Surface Charge — DLVO Potential & Zeta Potential

**Scope notice:** All ionic strengths, Hamaker constants, and surface potentials in this module are synthetic teaching values. Nothing here provides laboratory assay instructions, formulation approvals, human dosing claims, GMP release specifications, or clinical guidance.

## Learning objectives

1. Calculate the Debye screening length $\lambda_D$ as a function of ionic strength and explain how physiological salt compresses the electrical double layer.
2. Evaluate total Derjaguin–Landau–Verwey–Overbeek (DLVO) interaction energy $V_{\text{tot}}(h)$ by combining van der Waals attraction and screened electrostatic repulsion.
3. Interpret zeta potential $\zeta$ from electrophoretic mobility via Henry's equation and explain why high $|\zeta|$ in deionized water does not guarantee stability in high-salt biological media.

## Electrical double layer and Debye screening

A charged nanoparticle suspended in an aqueous electrolyte recruits a diffuse cloud of counter-ions and depletes co-ions, creating an electrical double layer (EDL). Balancing electrostatic drift against thermal diffusion via the linearized Poisson–Boltzmann equation ($\nabla^2 \psi = \kappa^2 \psi$, valid for $|z e \psi| \ll k_B T$) defines the inverse Debye screening length $\kappa$ and the Debye length $\lambda_D = \kappa^{-1}$:

$$\kappa^{-1} = \lambda_D = \sqrt{\frac{\varepsilon_0 \varepsilon_r k_B T}{2 N_A e^2 I}}, \qquad I = \frac{1}{2}\sum_i c_i z_i^2,$$

where $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ is vacuum permittivity, $\varepsilon_r \approx 78.5$ is the relative permittivity of water at $298\text{ K}$ ($\varepsilon_0 \varepsilon_r = 6.95 \times 10^{-10}\text{ F/m}$), $k_B = 1.3806 \times 10^{-23}\text{ J/K}$, $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$, $e = 1.602 \times 10^{-19}\text{ C}$, and $I$ is molar ionic strength in $\text{mol/m}^3$ (note that $1\text{ mM}$ of a $1:1$ electrolyte gives $I = 1\text{ mol/m}^3$). Substituting standard constants for aqueous electrolyte at $298\text{ K}$ yields the widely used scaling law:

$$\lambda_D\ (\text{nm}) \approx \frac{0.304}{\sqrt{I_M}},$$

where $I_M$ is ionic strength in $\text{mol/L}$ ($\text{M}$). Because $z_i^2$ weights multivalent ions heavily, $10\text{ mM}$ $\text{CaCl}_2$ ($c_{\text{Ca}^{2+}} = 10\text{ mM}, z = +2$; $c_{\text{Cl}^-} = 20\text{ mM}, z = -1$) has $I_M = \frac{1}{2}(0.010 \times 4 + 0.020 \times 1) = 0.030\text{ M}$—three times its salt molarity. Moving from low-salt $1\text{ mM}$ $\text{NaCl}$ ($\lambda_D = 9.61\text{ nm}$) to physiological $150\text{ mM}$ ionic strength ($\lambda_D = 0.785\text{ nm}$) compresses the repulsive electrostatic atmosphere by more than a factor of $12$, collapsing electrostatic reach below one nanometer.

## Total DLVO interaction energy and kinetic stability

Classical DLVO theory models the net pair potential $V_{\text{tot}}(h)$ between two identical smooth spheres of radius $R$ separated by surface-to-surface gap $h$ (in the thin-gap regime $h \ll R$ and thin double-layer regime $\kappa R \gg 1$) as the superposition of non-retarded London–van der Waals attraction and screened electrostatic double-layer repulsion:

$$V_{\text{vdW}}(h) = -\frac{A_H R}{12 h}, \qquad V_{\text{elec}}(h) = 2\pi \varepsilon_0 \varepsilon_r R \psi_0^2 e^{-\kappa h}, \qquad V_{\text{tot}}(h) = V_{\text{vdW}}(h) + V_{\text{elec}}(h),$$

where $A_H$ is the effective Hamaker constant across water (typically $10^{-21}\text{ to }10^{-20}\text{ J}$ for organic polymers and lipids) and $\psi_0$ is the effective surface or Stern potential (in volts). Because $V_{\text{vdW}}$ diverges algebraically as $-1/h$ while $V_{\text{elec}}$ remains bounded at $h \to 0$, bare electrostatic colloids are never thermodynamically stable; they rely on a kinetic energy barrier $\Delta V_{\max}$ at intermediate separation ($h \sim 1\text{–}5\text{ nm}$) to prevent Brownian collisions from dropping into the irreversible primary minimum.

The **Fuchs stability ratio** $W$ compares rapid diffusion-limited Smoluchowski coagulation ($W = 1$) to barrier-hindered coagulation:

$$W = 2 R \int_0^\infty \frac{\exp\!\left(V_{\text{tot}}(h) / k_B T\right)}{(2R + h)^2}\,dh \approx \frac{1}{2\kappa R}\exp\!\left(\frac{\Delta V_{\max}}{k_B T}\right),$$

where $k_B T = 4.11 \times 10^{-21}\text{ J}$ at $298\text{ K}$ ($4.28 \times 10^{-21}\text{ J}$ at $310\text{ K}$). A barrier of $\Delta V_{\max} \ge 20\,k_B T$ produces $W \sim 10^7\text{–}10^8$, maintaining dispersion for months or years; if added salt depresses $\Delta V_{\max}$ below $\sim 5\,k_B T$, thermal fluctuations drive rapid aggregation.

## First-Principles Derivation

### Derjaguin approximation, critical coagulation ($\kappa h_{\max} = 1$), and Schulze–Hardy $\text{CCC} \propto z^{-6}$

How do planar interaction laws map onto curved spheres? The **Derjaguin approximation** treats two opposing spheres of radius $R$ separated by closest surface distance $h \ll R$ as concentric annular rings of radius $r$ and local gap $z(r) \approx h + r^2/R$ (so $2\pi r\,dr = \pi R\,dz$). Integrating the planar interaction energy per unit area $w_{\text{flat}}(z)$ over all rings converts flat-plate potentials into sphere–sphere potentials:

$$V_{\text{sphere}}(h) = \int_0^\infty w_{\text{flat}}\!\left(h + \frac{r^2}{R}\right) 2\pi r\,dr = \pi R \int_h^\infty w_{\text{flat}}(z)\,dz.$$

Substituting the non-retarded flat-plate van der Waals energy $w_{\text{vdW}}(z) = -\frac{A_H}{12\pi z^2}$ and the linearized flat-plate double-layer repulsion $w_{\text{elec}}(z) = 2 \varepsilon_0 \varepsilon_r \kappa \psi_0^2 e^{-\kappa z}$ immediately reproduces both classical DLVO sphere terms:

$$V_{\text{vdW}}(h) = \pi R \int_h^\infty \left(-\frac{A_H}{12\pi z^2}\right) dz = -\frac{A_H R}{12 h}, \qquad V_{\text{elec}}(h) = \pi R \int_h^\infty 2\varepsilon_0 \varepsilon_r \kappa \psi_0^2 e^{-\kappa z}\,dz = 2\pi \varepsilon_0 \varepsilon_r R \psi_0^2 e^{-\kappa h}.$$

Now derive the **critical coagulation concentration (CCC)** where the electrostatic energy barrier just disappears. At the exact threshold of rapid aggregation, the total potential curve is tangent to zero at its barrier peak $h_{\max}$, requiring two simultaneous conditions:

$$V_{\text{tot}}(h_{\max}) = 0 \qquad \text{and} \qquad \left.\frac{dV_{\text{tot}}}{dh}\right|_{h = h_{\max}} = 0.$$

Writing $B = 2\pi \varepsilon_0 \varepsilon_r \psi_0^2$ (or, for arbitrary nonlinear Gouy–Chapman surface potentials in a symmetric $z:z$ electrolyte, $B_{\text{GC}} = \frac{64\pi \varepsilon_0 \varepsilon_r (k_B T)^2 \gamma_0^2}{z^2 e^2}$ with $\gamma_0 = \tanh\!\left(\frac{z e \psi_0}{4 k_B T}\right)$), the two conditions read:

$$-\frac{A_H R}{12 h_{\max}} + B R e^{-\kappa h_{\max}} = 0, \qquad \frac{A_H R}{12 h_{\max}^2} - \kappa B R e^{-\kappa h_{\max}} = 0.$$

Rearranging both equations gives $\frac{A_H}{12 h_{\max}} = B e^{-\kappa h_{\max}}$ and $\frac{A_H}{12 h_{\max}^2} = \kappa B e^{-\kappa h_{\max}}$. Dividing the second identity by the first cancels $A_H$, $B$, and $e^{-\kappa h_{\max}}$, yielding the universal geometric condition at critical coagulation:

$$\frac{1}{h_{\max}} = \kappa \implies \kappa h_{\max} = 1 \quad (h_{\max} = \lambda_D).$$

Notice that the sphere radius $R$ cancels completely from the CCC threshold! Substituting $\kappa h_{\max} = 1$ back into $V_{\text{tot}}(h_{\max}) = 0$ solves for the critical inverse Debye length $\kappa_{\text{crit}}$:

$$\frac{A_H \kappa_{\text{crit}}}{12} = B e^{-1} \implies \kappa_{\text{crit}} = \frac{12 B}{e A_H} = \frac{24\pi \varepsilon_0 \varepsilon_r \psi_0^2}{e A_H} \quad (\text{low-potential limit}).$$

In the nonlinear high-potential Gouy–Chapman limit where $\gamma_0 = \tanh\!\left(\frac{z e \psi_0}{4 k_B T}\right) \to 1$, the repulsion prefactor scales as $B_{\text{GC}} \propto z^{-2}$, so $\kappa_{\text{crit}} \propto B_{\text{GC}} / A_H \propto z^{-2}$. Because $\kappa^2 \propto I = z^2 c_{\text{salt}}$ for a symmetric $z:z$ electrolyte, squaring $\kappa_{\text{crit}}$ gives:

$$z^2 \cdot \text{CCC} \propto \kappa_{\text{crit}}^2 \propto z^{-4} \implies \text{CCC} \propto \frac{1}{z^6 A_H^2}.$$

This is the celebrated **Schulze–Hardy rule**: increasing counter-ion valence from $z = 1$ ($\text{Na}^+$) to $z = 2$ ($\text{Ca}^{2+}$) or $z = 3$ ($\text{Al}^{3+}$) collapses the critical coagulation concentration by factors of $2^6 = 64$ and $3^6 = 729$, respectively, even when $\gamma_0 \to 1$.

### Henry's electrophoretic mobility and the Hückel–Smoluchowski crossover

Because Stern potential $\psi_0$ is not directly measurable, instruments infer the **zeta potential** $\zeta$ at the hydrodynamic slipping plane from electrophoretic drift velocity $v_{\text{drift}} = \mu_e E$ via **Henry's equation**:

$$\mu_e = \frac{2 \varepsilon_0 \varepsilon_r \zeta}{3\eta}\,f(\kappa R),$$

where $\eta$ is dynamic solvent viscosity and Henry's function $f(\kappa R)$ captures how the applied electric field lines distort around the non-conducting sphere relative to the thickness of the double layer:
- **Hückel limit ($\kappa R \ll 1$, thick double layer):** The particle approximates a point charge inside a broad ion cloud; balancing electrical force $Q E = 4\pi \varepsilon_0 \varepsilon_r R \zeta E$ against Stokes drag $6\pi\eta R v_{\text{drift}}$ gives $\mu_e = \frac{2\varepsilon_0\varepsilon_r\zeta}{3\eta}$, so $f(\kappa R) \to 1.0$.
- **Smoluchowski limit ($\kappa R \gg 1$, thin double layer):** The curved surface acts locally like a flat plate with electro-osmotic slip velocity $v = \frac{\varepsilon_0\varepsilon_r\zeta E}{\eta}$, so $f(\kappa R) \to 1.5$.

Applying Smoluchowski ($f = 1.5$) to a $5\text{ nm}$ nanoparticle in $1\text{ mM}$ salt ($\kappa R = 5 / 9.61 = 0.520$, where $f \approx 1.03$) systematically underestimates $|\zeta|$ by roughly $30\%$.

## Worked calculation

Two synthetic spheres of radius $R = 50\text{ nm}$ have $A_H = 6.0 \times 10^{-21}\text{ J}$ and $\psi_0 = -0.030\text{ V}$ in aqueous buffer at $298\text{ K}$ ($\varepsilon_0 \varepsilon_r = 6.95 \times 10^{-10}\text{ F/m}$, $k_B T = 4.11 \times 10^{-21}\text{ J}$). At surface gap $h = 2.0\text{ nm}$:

$$V_{\text{vdW}}(2.0\text{ nm}) = -\frac{(6.0 \times 10^{-21}\text{ J})(50 \times 10^{-9}\text{ m})}{12(2.0 \times 10^{-9}\text{ m})} = -1.25 \times 10^{-20}\text{ J} = -3.04\,k_B T.$$

- **Low salt ($I_M = 0.005\text{ M}$):** $\lambda_D = 0.304 / \sqrt{0.005} = 4.30\text{ nm}$ ($\kappa = 0.2326\text{ nm}^{-1}$), so $\kappa h = 0.4651$ and $e^{-\kappa h} = 0.6281$. Thus $V_{\text{elec}} = 2\pi (6.95 \times 10^{-10})(50 \times 10^{-9})(0.030)^2(0.6281) = +30.0\,k_B T$, giving $V_{\text{tot}}(2.0\text{ nm}) = +27.0\,k_B T$ (kinetically stable).
- **Physiological salt ($I_M = 0.150\text{ M}$):** $\lambda_D = 0.785\text{ nm}$ ($\kappa = 1.274\text{ nm}^{-1}$), so $\kappa h = 2.548$ and $e^{-\kappa h} = 0.0782$. Now $V_{\text{elec}}$ collapses to $+3.74\,k_B T$, reducing $V_{\text{tot}}(2.0\text{ nm})$ to $+0.70\,k_B T$. Even though the bare continuum formula mathematically peaks at $h = 0.41\text{ nm}$, that gap is smaller than two hydrated ion layers where continuum theory breaks down—explaining why bare electrostatic stabilization fails in physiological saline without steric polymer brushes (Module 4).

## Quantitative Scaling & Design Trade-Off Table

Values below evaluate the $R = 50\text{ nm}$ synthetic sphere pair ($A_H = 6.0 \times 10^{-21}\text{ J}$, $\psi_0 = -30\text{ mV}$, $298\text{ K}$) across four electrolyte conditions.

| Medium (Ionic Strength $I_M$) | Debye Length $\lambda_D$ (nm) | Dimensionless $\kappa R$ | Henry Regime $f(\kappa R)$ | $V_{\text{tot}}$ at $h = 2.0\text{ nm}$ ($k_B T$) | Continuum Peak $h_{\max}$ (nm) | Colloidal Stability Diagnostic |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| $1\text{ mM}$ $\text{NaCl}$ ($0.001\text{ M}$) | 9.61 | 5.2 | Intermediate ($\approx 1.18$) | $+35.8$ | 1.18 | Long-range electrostatic barrier; artificial deionized-water optimism |
| $5\text{ mM}$ $\text{NaCl}$ ($0.005\text{ M}$) | 4.30 | 11.6 | Approaching Smoluchowski | $+27.0$ | 0.81 | Strong kinetic stability ($\Delta V_{\max} > 20\,k_B T$) in low-salt buffer |
| $10\text{ mM}$ $\text{CaCl}_2$ ($0.030\text{ M}$) | 1.76 | 28.5 | Smoluchowski ($\approx 1.5$) | $+12.3$ | 0.55 | Divalent screening ($z^2$ weight) sharply compresses barrier; high Schulze–Hardy risk |
| $150\text{ mM}$ $\text{NaCl}$ ($0.150\text{ M}$) | 0.785 | 63.7 | Smoluchowski ($1.5$) | $+0.70$ | 0.41 | Double layer thinner than $1\text{ nm}$; electrostatic stabilization fails—steric brush required |

## Common mistakes

- Substituting salt molarity instead of ionic strength $I = \frac{1}{2}\sum c_i z_i^2$ for divalent salts (e.g., $10\text{ mM}$ $\text{CaCl}_2$ has $I = 30\text{ mM}$, not $10\text{ mM}$).
- Applying the Smoluchowski limit ($f = 1.5$) to sub-$10\text{ nm}$ particles in low-salt water where $\kappa R < 1$ requires Hückel or intermediate Henry scaling.
- Claiming that $|\zeta| > 30\text{ mV}$ measured in deionized water ensures colloidal stability in physiological saline ($150\text{ mM}$) or divalent-cation biological fluids without evaluating $\lambda_D$ and steric repulsion.

## Comparator link

Compare with continuum colloidal and interfacial interactions in [MIT OCW 3.052](https://ocw.mit.edu/courses/3-052-nanomechanics-of-materials-and-biomaterials-spring-2007/pages/syllabus/).
