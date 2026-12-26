# Low-Cost Open-Hardware Halbach Low-Field MRI, Desktop Micro-CT & Open Ultrasound Synthetic Phantom BOM Economics

## Learning aims

Commercial clinical MRI ($1.5\text{–}3.0\ \mathrm{T}$ liquid-helium superconducting magnets) and multi-row helical CT systems cost millions of dollars and sit inside heavily shielded hospital suites completely inaccessible to hobbyist builders, undergraduate physics courses, or resource-limited teaching labs. Over the past decade, an extraordinary open-hardware movement has demonstrated that students and researchers can build tabletop **synthetic-phantom teaching imagers**—using cryogen-free **Halbach permanent-magnet rings** ($50\text{–}260\ \mathrm{mT}$), compact cone-beam **desktop micro-CT** geometries, and software-defined **open ultrasound** transmit/receive boards—for a tiny fraction of commercial costs. Yet lower hardware cost never repeals physics: permanent magnet mass grows quadratically while Halbach field grows only logarithmically, finite X-ray focal spots cap usable micro-CT geometric magnification, and building custom hardware makes economic sense only when annual phantom scan volume clears capital break-even against shared core facilities! This lesson derives finite-corrected Halbach dipole field and mass scaling, cone-beam micro-CT geometric magnification and focal-spot penumbral blur, and synthetic unitless-currency (CU) capital BOM amortization and break-even economics while upholding an airtight non-clinical regulatory boundary.

Every magnet geometry, focal-spot budget, and unitless currency (`CU`) BOM comparison in this module is strictly a `synthetic-original` teaching model from an AI-assisted personal hobby and learning open-source STEM project. It is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic: open-hardware schematics and educational calculations provide **zero** human imaging authorization, zero patient radiological exposure or unshielded X-ray tube safety approval, and zero FDA 510(k) medical-device clearance.

## Cryogen-free Halbach low-field MRI magnet physics and mass trade-offs

Superconducting MRI magnets maintain multi-tesla fields only via costly niobium-titanium wire cooled to $4.2\ \mathrm{K}$ in liquid helium with quench-venting infrastructure. Open-hardware tabletop phantom MRI benches bypass cryogens entirely by assembling hundreds of inexpensive sintered neodymium-iron-boron ($\mathrm{NdFeB}$, remanence $B_r \approx 1.20\text{–}1.32\ \mathrm{T}$) magnet cubes into a circular **Halbach dipole cylinder** ($k = 2$). Rotating the local magnetization angle $\theta_M = 2\phi$ twice as fast as azimuthal position $\phi$ around the ring concentrates magnetic flux uniformly across the hollow central bore while nearly canceling stray fringe field outside the outer radius $R_o$!

For an infinitely long ideal continuous Halbach dipole cylinder with inner bore radius $R_i$ and outer radius $R_o$, integrating Biot–Savart / surface-current equivalents gives the exact central magnetic flux density $B_{0,\infty} = B_r \ln(R_o / R_i)$. Real tabletop rings have finite axial length $L$ and discrete cubic magnet packing gaps, reducing central field by a dimensionless **finite-length and packing correction factor** $\eta_L \in (0, 1)$ (typically $0.70\text{–}0.85$):

$$
B_0 = \eta_L\,B_r\,\ln\!\left(\frac{R_o}{R_i}\right).
$$

Now compare central field $B_0$ against magnet mass $M_{\mathrm{mag}}$ for a fixed bore radius $R_i$ and axial length $L$ (magnet mass density $\rho_{\mathrm{NdFeB}} \approx 7500\ \mathrm{kg/m^3}$):

$$
M_{\mathrm{mag}} = \pi\,\rho_{\mathrm{NdFeB}}\,L\,\left(R_o^2 - R_i^2\right) = \pi\,\rho_{\mathrm{NdFeB}}\,L\,R_i^2\left[\exp\!\left(\frac{2\,B_0}{\eta_L\,B_r}\right) - 1\right].
$$

Look at that exponential mass wall! Because $B_0$ grows only **logarithmically** with $R_o / R_i$ while cross-sectional area grows **quadratically** as $R_o^2 - R_i^2$, trying to double $B_0$ from $0.25\ \mathrm{T}$ to $0.50\ \mathrm{T}$ inside a fixed bore multiplies magnet weight roughly threefold—turning a benchtop unit into a several-hundred-kilogram crane load! Furthermore, manufacturing tolerances ($\pm 1\text{–}2\%$ variation in individual $\mathrm{NdFeB}$ block remanence) and finite axial length leave parts-per-thousand static field inhomogeneity ($\Delta B_0 / B_0 \sim 10^{-3}$) across the bore. Educational Halbach phantom scanners must therefore pair passive shim-magnet rings with measured 3D field maps $B_0(x, y, z)$ and spin-echo refocusing (Module 5) to tame rapid $T_2^*$ dephasing and geometric warp!

## Derivation: cone-beam micro-CT magnification, focal-spot penumbra & BOM break-even economics

Desktop micro-CT phantom benches achieve tens-of-micrometers resolution without requiring micron-pitch flat-panel detectors by exploiting **cone-beam geometric magnification**. Place a small acrylic or polymer phantom at source-to-object distance $\mathrm{SOD}$ from a micro-focus X-ray tube (focal spot width $d_f$) and a flat-panel detector (pixel pitch $\Delta x_{\mathrm{det}}$) at source-to-detector distance $\mathrm{SDD} > \mathrm{SOD}$. By similar triangles, geometric magnification is:

$$
M = \frac{\mathrm{SDD}}{\mathrm{SOD}} \ge 1.
$$

Magnifying the phantom onto the detector shrinks the effective detector pixel size projected back to the object plane as $\Delta x_{\mathrm{obj,det}} = \Delta x_{\mathrm{det}} / M$. Simultaneously, however, finite focal spot width $d_f$ casts a blurred **geometric penumbra** across the detector of width $u_{\mathrm{det}} = d_f (M - 1)$, which projects back onto the phantom object plane (dividing by $M$) as:

$$
u_{\mathrm{obj}} = \frac{u_{\mathrm{det}}}{M} = d_f\,\frac{M - 1}{M} = d_f\left(1 - \frac{1}{M}\right).
$$

Assuming uncorrelated Gaussian blur distributions for pixel aperture and focal spot, total object-plane resolution combines in quadrature:

$$
\sigma_{\mathrm{tot}}(M) = \sqrt{\left(\frac{\Delta x_{\mathrm{det}}}{M}\right)^2 + \left(d_f\,\frac{M - 1}{M}\right)^2}.
$$

Differentiating $\sigma_{\mathrm{tot}}^2(M)$ with respect to $1/M$ exposes a clean interior **optimal magnification** $M_{\mathrm{opt}} = 1 + (\Delta x_{\mathrm{det}} / d_f)^2$: pushing $M$ arbitrarily high drives detector blur toward zero yet causes focal-spot penumbra $u_{\mathrm{obj}}$ to climb asymptotically toward $d_f$, degrading net sharpness while shrinking usable phantom field of view!

Next build a transparent **engineering economics make-versus-buy model** comparing a dedicated open-hardware synthetic phantom bench (fixed capital bill-of-materials $C_{\mathrm{cap}}$ in synthetic unitless currency $\mathrm{CU}$, variable consumables, coupling gel, agar refills, and maintenance $c_{\mathrm{var}}$ in $\mathrm{CU/scan}$) against renting beamtime on a shared university/core phantom facility at fee $p_{\mathrm{core}}$ ($\mathrm{CU/scan}$, with $p_{\mathrm{core}} > c_{\mathrm{var}}$). Over $N$ phantom scans per amortization period, the average unit cost per scan and **break-even scan volume $N_{\mathrm{BE}}$** satisfy:

$$
C_{\mathrm{scan}}(N) = \frac{C_{\mathrm{cap}}}{N} + c_{\mathrm{var}}, \qquad C_{\mathrm{scan}}(N_{\mathrm{BE}}) = p_{\mathrm{core}} \implies N_{\mathrm{BE}} = \frac{C_{\mathrm{cap}}}{p_{\mathrm{core}} - c_{\mathrm{var}}}.
$$

Whenever an educational lab runs fewer than $N_{\mathrm{BE}}$ scans over its budget horizon ($N < N_{\mathrm{BE}}$), booking shared core equipment stays strictly more economical ($C_{\mathrm{scan}} > p_{\mathrm{core}}$); building and maintaining dedicated open hardware pays off economically only once utilization exceeds $N_{\mathrm{BE}}$ (or when hands-on hardware-pedagogy learning value explicitly justifies the capital outlay).

## Fully worked example

Evaluate four quantitative open-hardware magnet, micro-CT, and BOM economics benchmarks:

1. **Desktop Halbach dipole central field ($B_r = 1.25\ \mathrm{T}$, $\eta_L = 0.80$, $R_i = 0.100\ \mathrm{m}$, $R_o = 0.130\ \mathrm{m}$):**
   With radius ratio $R_o / R_i = 1.300$ and $\ln(1.300) = 0.262364$:
   $$
   B_0 = (0.80)(1.25\ \mathrm{T})\ln(1.300) = 0.26236\ \mathrm{T} = 262.4\ \mathrm{mT}.
   $$
   A lighter ring with $B_r = 1.20\ \mathrm{T}$, $\eta_L = 0.75$, and $R_o / R_i = 1.200$ ($R_i = 0.120\ \mathrm{m}$, $R_o = 0.144\ \mathrm{m}$) yields $B_0 = (0.75)(1.20)\ln(1.200) = 164.1\ \mathrm{mT}$.

2. **Cone-beam micro-CT focal-spot penumbra ($\mathrm{SOD} = 120.0\ \mathrm{mm}$, $\mathrm{SDD} = 480.0\ \mathrm{mm}$, $d_f = 40.0\ \mu\mathrm{m}$):**
   Geometric magnification is $M = 480.0 / 120.0 = 4.00$, giving object-plane focal-spot blur:
   $$
   u_{\mathrm{obj}} = (40.0\ \mu\mathrm{m})\,\frac{4.00 - 1}{4.00} = 40.0(0.750) = 30.0\ \mu\mathrm{m}.
   $$
   Paired with a $100\ \mu\mathrm{m}$ flat-panel pixel ($\Delta x_{\mathrm{det}} / M = 25.0\ \mu\mathrm{m}$), combined quadrature blur sits nicely near $\sqrt{25^2 + 30^2} = 39.1\ \mu\mathrm{m}$.

3. **Open-hardware ultrasound/phantom bench break-even ($C_{\mathrm{cap}} = 12{,}000\ \mathrm{CU}$, $c_{\mathrm{var}} = 15.0\ \mathrm{CU/scan}$, $p_{\mathrm{core}} = 75.0\ \mathrm{CU/scan}$):**
   Net savings per scan over shared core rental equal $75.0 - 15.0 = 60.0\ \mathrm{CU/scan}$, setting break-even at:
   $$
   N_{\mathrm{BE}} = \frac{12{,}000\ \mathrm{CU}}{60.0\ \mathrm{CU/scan}} = 200.0\ \text{scans}.
   $$

4. **Low-utilization vs. high-utilization 1-year amortization:**
   At $N = 50$ annual scans, amortized cost soars to $12{,}000 / 50 + 15.0 = 255.0\ \mathrm{CU/scan}$ ($3.4\times$ pricier than the $75.0\ \mathrm{CU/scan}$ core bench!). At $N = 300$ annual scans (Capstone baseline `R_IMG_1`), amortized cost falls comfortably to $12{,}000 / 300 + 15.0 = 55.0\ \mathrm{CU/scan}$—beating the core benchmark by $20.0\ \mathrm{CU/scan}$.

## Regimes and model breakdown

Three practical constraints govern real open-hardware phantom engineering beyond bare BOM arithmetic:

- **Hidden labor, calibration, and shielding overhead:** Bare parts BOMs omit engineering assembly hours, temperature stabilization (critical because $\mathrm{NdFeB}$ remanence drifts roughly $-0.12\%/\mathrm{K}$, shifting Halbach Larmor frequency by $-2.5\ \mathrm{kHz/K}$ at $50\ \mathrm{mT}$!), and mandatory lead-interlocked enclosures for any physical X-ray source.
- **Physical safety hazards of strong magnets and X-rays:** Even a tabletop $260\ \mathrm{mT}$ Halbach assembly exerts fierce magnetic pinch forces on ferromagnetic tools during assembly, and even a tiny $50\ \mathrm{kV}$ X-ray tube requires formal radiation-safety shielding and institutional oversight—never build unshielded ionizing emitters!
- **Absolute non-clinical regulatory separation:** Open-source educational hardware schematics, synthetic CU BOM models, and phantom benchmarks carry **zero** clinical diagnostic utility, zero human imaging approval, zero patient radiological exposure authorization, and zero FDA 510(k) or CE-MDR medical-device clearance.

All magnet designs, micro-CT geometries, and BOM budgets here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic.
