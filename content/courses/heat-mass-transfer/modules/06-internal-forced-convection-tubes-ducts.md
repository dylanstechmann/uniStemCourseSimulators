# Internal Forced Convection in Tubes and Noncircular Ducts

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hydraulic piping code or reactor subchannel licensing claims.

## 1. Confined Boundary Layers and Bulk Mean Temperature

Unlike external flows bounded by an unchanging free stream $T_\infty$, fluid inside a heated or cooled duct is radially confined: hydrodynamic shear layers merge at the centerline after the **hydrodynamic entry length** $x_{fd,h}$, and thermal layers merge after the **thermal entry length** $x_{fd,t}$. Because fluid temperature varies radially across the entire cross-section and changes axially along the duct, internal convection must be referenced to the **bulk (mixing-cup) mean temperature** $T_m(x)$ defined by enthalpy flux conservation:

$$T_m(x) = \frac{\int_{A_c} \rho u(r) c_p T(r, x)\,dA_c}{\dot{m} c_p}, \qquad q''_s(x) = h(x)\left[T_s(x) - T_m(x)\right],$$

where $\dot{m} = \rho u_m A_c$ is the mass flow rate. In laminar tube flow ($Re_D = 4\dot{m}/(\pi D \mu) < 2300$), $x_{fd,h}/D \approx 0.05\,Re_D$ and $x_{fd,t}/D \approx 0.05\,Re_D\,Pr$ (equivalently inverse Graetz number $Gz^{-1} = \frac{x/D}{Re_D Pr} \approx 0.05$), whereas in turbulent flow ($Re_D \gtrsim 10^4$), vigorous radial eddy mixing shortens both entry lengths to roughly $10\,D$ nearly independent of $Pr$.

## 2. First-Principles Derivation

### 2.1 Differential Axial Energy Balance: Uniform $q''_s$ vs. Uniform $T_s$

Apply First-Law energy conservation to an incompressible fluid slice $[x, x+dx]$ of heated perimeter $P$ (for a circular tube, $P = \pi D$):

$$\dot{m} c_p\,dT_m = q''_s(x)\,P\,dx \implies \frac{dT_m}{dx} = \frac{q''_s(x)\,P}{\dot{m} c_p}.$$

Integrating this exact differential balance distinguishes the two canonical internal thermal boundary conditions:
1. **Uniform surface heat flux ($q''_s = \text{const}$):** $dT_m / dx$ is constant, so $T_m(x)$ varies strictly linearly along $x$ regardless of whether flow is laminar, turbulent, or developing:
   $$T_m(x) = T_{m,i} + \frac{q''_s P}{\dot{m} c_p}x.$$
   Once thermally fully developed ($h = \text{const}$), wall temperature $T_s(x) = T_m(x) + q''_s/h$ rises linearly parallel to $T_m(x)$ with constant gap $T_s - T_m$.
2. **Uniform surface temperature ($T_s = \text{const}$):** Substituting $q''_s(x) = h(x)(T_s - T_m)$ and defining $\Delta T(x) = T_s - T_m(x)$ gives $d(\Delta T)/dx = -dT_m/dx = -\frac{h(x) P}{\dot{m} c_p}\Delta T$. Separating variables and integrating from $x = 0$ ($\Delta T_i = T_s - T_{m,i}$) to $x = L$ ($\Delta T_o = T_s - T_{m,o}$) yields exponential decay:
   $$\frac{T_s - T_{m,o}}{T_s - T_{m,i}} = \exp\left(-\frac{\bar{h} A_s}{\dot{m} c_p}\right), \qquad \bar{h} = \frac{1}{L}\int_0^L h(x)\,dx, \qquad A_s = P L.$$
   Solving the exponential relation for $\dot{m} c_p = -\bar{h} A_s / \ln(\Delta T_o / \Delta T_i)$ and inserting into total heat rate $q = \dot{m} c_p (\Delta T_i - \Delta T_o)$ recovers the exact log-mean form $q = \bar{h} A_s \Delta T_{\text{lm}}$.

### 2.2 Exact Analytical Derivation of Fully Developed Laminar $Nu_D = 4.364$ vs. $3.657$

In hydrodynamically and thermally fully developed laminar flow through a circular tube of radius $R = D/2$, Poiseuille's exact velocity profile is $u(r) = 2 u_m\left(1 - r^2/R^2\right)$. Thermally fully developed flow requires the dimensionless radial temperature shape to remain axially invariant:

$$\frac{\partial}{\partial x}\left[\frac{T_s(x) - T(r, x)}{T_s(x) - T_m(x)}\right] = 0.$$

Under **uniform surface heat flux ($q''_s = \text{const}$)**, $T_s(x) - T_m(x) = q''_s / h$ is constant, forcing the axial gradient to be uniform across the entire radius:

$$\frac{\partial T}{\partial x} = \frac{dT_s}{dx} = \frac{dT_m}{dx} = \frac{q''_s (2\pi R)}{\rho c_p u_m (\pi R^2)} = \frac{2 q''_s}{\rho c_p u_m R}.$$

Neglecting axial conduction (valid for $Pe_D = Re_D Pr \gtrsim 100$) and viscous dissipation, the axisymmetric steady energy PDE reduces to an exact radial ODE:

$$\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial T}{\partial r}\right) = \frac{u(r)}{\alpha}\frac{dT_m}{dx} = \frac{2 u_m}{\alpha}\frac{dT_m}{dx}\left(1 - \frac{r^2}{R^2}\right).$$

Integrating once and enforcing centerline symmetry ($\partial T/\partial r|_{r=0} = 0$) eliminates the logarithmic singularity:

$$\frac{\partial T}{\partial r} = \frac{2 u_m}{\alpha}\frac{dT_m}{dx}\left(\frac{r}{2} - \frac{r^3}{4 R^2}\right).$$

Integrating a second time with wall condition $T(R, x) = T_s(x)$ gives the exact quartic radial temperature distribution ($\xi = r / R$):

$$T_s(x) - T(r, x) = \frac{u_m R^2}{8 \alpha}\frac{dT_m}{dx}\left(3 - 4\xi^2 + \xi^4\right).$$

Now compute the mass-flow-weighted bulk temperature defect $T_s - T_m = \frac{2}{u_m R^2}\int_0^R u(r)\left[T_s - T(r)\right]r\,dr$:

$$T_s - T_m = 4\left(\frac{u_m R^2}{8\alpha}\frac{dT_m}{dx}\right)\int_0^1 (1 - \xi^2)(3 - 4\xi^2 + \xi^4)\,\xi\,d\xi.$$

Expanding the polynomial integrand $(3\xi - 7\xi^3 + 5\xi^5 - \xi^7)$ and integrating term by term gives $\frac{3}{2} - \frac{7}{4} + \frac{5}{6} - \frac{1}{8} = \frac{11}{24}$. Substituting $\frac{u_m R^2}{\alpha}\frac{dT_m}{dx} = \frac{2 R q''_s}{k_f} = \frac{D q''_s}{k_f}$ yields the exact closed-form laminar Nusselt number:

$$T_s - T_m = \frac{1}{2}\cdot\frac{11}{24}\cdot\frac{q''_s D}{k_f} = \frac{11}{48}\frac{q''_s D}{k_f} \implies Nu_D = \frac{q''_s D}{k_f (T_s - T_m)} = \frac{48}{11} \approx 4.364.$$

By contrast, under **uniform surface temperature ($T_s = \text{const}$)**, $\frac{\partial T}{\partial x} = \frac{T_s - T}{T_s - T_m}\frac{dT_m}{dx}$ retains radial dependence, converting the energy balance into the **Graetz Sturm–Liouville eigenvalue problem**:

$$\frac{1}{\xi}\frac{d}{d\xi}\left(\xi\frac{d\Theta}{d\xi}\right) + \lambda^2 (1 - \xi^2)\,\Theta = 0, \qquad \Theta'(0) = 0, \qquad \Theta(1) = 0.$$

Solving numerically for the fundamental eigenvalue $\lambda_0^2 = 7.3136$ gives $Nu_D = \lambda_0^2 / 2 = 3.657$—$16.2\%$ lower than uniform-$q''_s$ because isothermal walls suppress axial gradient near the wall relative to the centerline. Remarkably, in both laminar limits $h = Nu_D k_f / D$ is completely independent of flow velocity and viscosity!

### 2.3 Turbulent Eddy Diffusivity, Dittus–Boelter, Gnielinski, and Hydraulic Diameter

Above $Re_D \approx 2300$, turbulent momentum ($\varepsilon_M$) and thermal ($\varepsilon_H$) eddy diffusivities flatten the core temperature profile while confining almost the entire thermal resistance to the thin viscous sublayer. Power-law fitting of the smooth-tube turbulent boundary layer yields the classic **Dittus–Boelter correlation** ($Re_D \ge 10^4$, $0.6 \le Pr \le 160$, $L/D \ge 10$):

$$Nu_D = 0.023\,Re_D^{4/5}\,Pr^n, \qquad n = \begin{cases} 0.4 & (T_s > T_m,\text{ heating}), \\ 0.3 & (T_s < T_m,\text{ cooling}). \end{cases}$$

For higher accuracy ($\pm 10\%$ vs. $\pm 25\%$) and extension down into the transitional window ($3000 \le Re_D \le 5 \times 10^6$, $0.5 \le Pr \le 2000$), **Gnielinski's friction-coupled correlation** builds directly on the Petukhov analogy using Darcy friction factor $f$ (smooth-tube Petukhov fit $f = (0.790\ln Re_D - 1.64)^{-2}$):

$$Nu_D = \frac{(f/8)(Re_D - 1000)\,Pr}{1 + 12.7\,(f/8)^{1/2}\,(Pr^{2/3} - 1)}.$$

For noncircular ducts (rectangular channels, concentric annuli), turbulent correlations replace $D$ with the **hydraulic diameter** $D_h = 4 A_c / P_w$, because thin turbulent sublayers follow local wall perimeter uniformly; in laminar noncircular ducts, however, sharp corners trap stagnant fluid and $Nu_{D_h}$ depends strongly on cross-sectional aspect ratio (e.g., $3.61$ for a square vs. $8.23$ for parallel plates under uniform $q''_s$).

## 3. Quantitative Scaling and Regime Comparison

| Internal Duct Regime | Conditions / Range | $Nu_D$ Expression / Value | Scaling of $h$ with $\dot{m}, D$ | Dominant Physical Control |
| --- | --- | --- | --- | --- |
| Laminar developed ($q''_s = \text{const}$) | $Re_D < 2300$, $x > x_{fd,t}$ | $Nu_D = 48 / 11 \approx 4.364$ | $h \propto k_f / D$ (zero $\dot{m}$ scaling) | Pure radial molecular conduction across pipe |
| Laminar developed ($T_s = \text{const}$) | $Re_D < 2300$, $x > x_{fd,t}$ | $Nu_D = 3.657$ | $h \propto k_f / D$ (zero $\dot{m}$ scaling) | Fundamental Graetz eigenmode ($\lambda_0^2 / 2$) |
| Laminar thermal entry (Lévêque) | $Gz^{-1} = \frac{x/D}{Re_D Pr} < 0.01$ | $Nu_{D,x} \approx 1.077\,Gz^{1/3}$ ($T_s$) | $h_x \propto (\dot{m}/x)^{1/3}$ | Thin wall thermal layer in linear shear zone |
| Turbulent smooth (Dittus–Boelter) | $Re_D \ge 10^4$, $0.6 \le Pr \le 160$ | $0.023\,Re_D^{0.8}\,Pr^{0.4\text{ or }0.3}$ | $h \propto \dot{m}^{0.8} D^{-1.8}$ | Turbulent core mixing; thin viscous sublayer |
| Transitional–turbulent (Gnielinski) | $3000 \le Re_D \le 5 \times 10^6$ | $\frac{(f/8)(Re_D - 1000)Pr}{1 + 12.7(f/8)^{1/2}(Pr^{2/3}-1)}$ | Couples $h$ directly to wall roughness $f$ | Sublayer thermal resistance $(Pr^{2/3} - 1)$ |
| Turbulent liquid metal | $Pr \lesssim 0.05$, $Pe_D > 100$ | $Nu_D = 4.82 + 0.0185\,Pe_D^{0.827}$ ($q''_s$) | Weak $\mu$ dependence; molecular $k_f$ floor | Molecular conduction dominates even turbulent core |

## 4. Worked Example: Turbulent Isothermal-Wall Tube Heating

Consider fluid ($\dot{m} = 0.120\text{ kg/s}$, $c_p = 4180\text{ J}/(\text{kg}\cdot\text{K})$, $k_f = 0.620\text{ W}/(\text{m}\cdot\text{K})$, $\mu = 6.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Pr = 4.045$) entering a smooth circular tube ($D = 0.020\text{ m}$, $L = 3.00\text{ m}$, $L/D = 150 \gg 10$) at $T_{m,i} = 310.0\text{ K}$:
- Reynolds number: $Re_D = \frac{4\dot{m}}{\pi D \mu} = \frac{4(0.120)}{\pi(0.020)(6.00 \times 10^{-4})} = 12{,}732 > 10^4$ (fully turbulent).
- Under heating ($n = 0.4$), Dittus–Boelter yields $Nu_D = 0.023\,(12{,}732)^{0.8}\,(4.045)^{0.4} = 77.26$, giving $h = \frac{77.26 \times 0.620}{0.020} = 2395\text{ W}/(\text{m}^2\cdot\text{K})$. (Cross-checking with Gnielinski: $f = (0.790\ln 12{,}732 - 1.64)^{-2} = 0.02940$, giving $Nu_D = 81.94$—within $6\%$ of Dittus–Boelter.)
- For isothermal wall $T_s = 360.0\text{ K}$ ($A_s = \pi D L = 0.1885\text{ m}^2$), the dimensionless transfer exponent is $\frac{h A_s}{\dot{m} c_p} = \frac{2395 \times 0.1885}{0.120 \times 4180} = 0.9000$.
- Outlet bulk temperature: $T_{m,o} = 360.0 - 50.0\exp(-0.9000) = 339.67\text{ K}$, delivering total heat rate $q = 0.120(4180)(339.67 - 310.0) = 14{,}882\text{ W}$.

## 5. Model Breakdown and Experimental Confounders

- **Transitional intermittency ($2300 < Re_D < 10^4$):** Dittus–Boelter overpredicts heat transfer severely near $Re_D \approx 3000\text{–}6000$ because turbulent puffs are intermittent; Gnielinski's $(Re_D - 1000)$ factor is essential in this window, and experimental scatter still reaches $\pm 20\%$.
- **Radial viscosity distortion in liquids (Sieder–Tate effect):** Heating high-$Pr$ oils lowers wall viscosity $\mu_s \ll \mu_m$, thinning the viscous sublayer and skewing the parabolic profile; ignoring $(\mu_m / \mu_s)^{0.14}$ underpredicts heated-oil $h$ substantially.
- **Buoyancy-induced secondary swirls in horizontal laminar tubes:** At large $Gr_D / Re_D^2$, warm fluid rises along heated sidewalls and descends at the core, lifting measured laminar $Nu_D$ well above the ideal $4.364$ or $3.657$ asymptotes.
- **Axial wall conduction in short micro-tubes:** When thick high-$k$ metallic walls surround low-$Pe$ microchannel flows, heat conducts upstream through the pipe wall, smearing sharp thermal entry steps and violating prescribed $q''_s$ or $T_s$ conditions.
- **Wall roughness and fouling asymmetry:** Surface roughness $\epsilon/D$ raises friction $f$ in Gnielinski's numerator while also perturbing sublayer mixing; however, insulating scale deposits can raise pressure drop while simultaneously lowering overall wall-to-fluid conductance.

All tube geometries, fluid properties, and flow parameters above are synthetic pedagogical models without hydraulic piping code or reactor subchannel licensing claims.
