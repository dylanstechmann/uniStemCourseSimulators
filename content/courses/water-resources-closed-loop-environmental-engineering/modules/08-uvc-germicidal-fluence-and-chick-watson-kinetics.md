# UV-C Germicidal Fluence, Reactor Transmittance & Chick-Watson Log-Inactivation Kinetics

## Learning aims

Chemical chlorination inactivates many waterborne bacteria and viruses effectively, yet generates halogenated disinfection byproducts (trihalomethanes, haloacetic acids), fails against chlorine-resistant protozoan oocysts such as *Cryptosporidium*, and chemically destroys polyamide reverse-osmosis membranes and ion-exchange resins. **Ultraviolet-C (UV-C) germicidal irradiation** near $\lambda = 254\ \mathrm{nm}$ (low-pressure mercury vapor lamps) or $265\text{ to }275\ \mathrm{nm}$ (UV-C LEDs) provides a zero-chemical physical disinfection barrier directly aligned with the absorption peak of microbial nucleic acids (DNA/RNA), forming thymine dimers that block cellular replication without altering water chemistry or adding residual oxidants. Designing a UV-C disinfection reactor requires coupling three quantitative domains: optical attenuation via Beer-Lambert UV transmittance ($\mathrm{UVT}_{1\mathrm{cm}}$), hydraulic residence time and delivered fluence ($F$, in $\mathrm{J/m^2}$), and Chick-Watson log-inactivation kinetics including severe hydraulic short-circuiting penalties between plug-flow and completely-mixed reactors.

## Optical attenuation and Beer-Lambert UV transmittance

Water containing dissolved humic organics, iron, nitrate, or suspended turbidity absorbs and scatters $254\ \mathrm{nm}$ photons strongly. Analytical instruments report optical clarity as **1-cm UV Transmittance ($\mathrm{UVT}_{1\mathrm{cm}}$)**, the fraction (or percentage) of collimated $254\ \mathrm{nm}$ light passing through a $\ell = 1.00\ \mathrm{cm}$ quartz cuvette. By the Beer-Lambert law, $\mathrm{UVT}_{1\mathrm{cm}}$ links directly to the **decadic absorbance coefficient** $a_{254}$ ($\mathrm{cm^{-1}}$) and the **Napierian (base-$e$) attenuation coefficient** $\alpha_e$ ($\mathrm{cm^{-1}}$):

$$
\mathrm{UVT}_{1\mathrm{cm}} = 10^{-a_{254}\ell} = e^{-\alpha_e \ell}, \qquad a_{254} = -\frac{\log_{10}(\mathrm{UVT}_{1\mathrm{cm}})}{\ell}, \qquad \alpha_e = a_{254}\,\ln 10.
$$

Typical purified RO permeate exhibits $\mathrm{UVT}_{1\mathrm{cm}} \approx 95\%$ to $99\%$ ($a_{254} \approx 0.004\text{ to }0.022\ \mathrm{cm^{-1}}$), filtered municipal water runs $85\%$ to $94\%$, and secondary treated wastewater effluent runs $55\%$ to $75\%$ ($a_{254} \approx 0.125\text{ to }0.260\ \mathrm{cm^{-1}}$). Small drops in $\mathrm{UVT}$ reduce internal reactor fluence nonlinearly across thick annular water layers!

## Derivation: depth-averaged fluence rate, Chick-Watson log inactivation, and PFR vs. CSTR hydraulics

### 1. Mean irradiance across an absorbing water layer

Consider a simplified planar (or narrow-annulus) UV-C reactor water channel of optical thickness $b$ ($\mathrm{cm}$) illuminated across its quartz sleeve face at incident fluence rate (irradiance) $E_0$ ($\mathrm{W/m^2}$). At penetration depth $x \in [0, b]$, local irradiance decays exponentially as $E(x) = E_0 e^{-\alpha_e x} = E_0 10^{-a_{254} x}$. Averaging $E(x)$ over the full fluid thickness $b$ gives the **water-factor attenuated mean fluence rate** $E_{\mathrm{avg}}$ ($\mathrm{W/m^2}$):

$$
E_{\mathrm{avg}} = \frac{1}{b}\int_0^b E_0\,e^{-\alpha_e x}\,dx = E_0\,\frac{1 - e^{-\alpha_e b}}{\alpha_e\,b} = E_0\,\frac{1 - 10^{-a_{254} b}}{a_{254}\,b\,\ln 10}.
$$

Check the two physical limits cleanly: as water approaches optical transparency ($\alpha_e b \to 0$), Taylor expansion $1 - e^{-u} \approx u - u^2/2$ yields $E_{\mathrm{avg}} \to E_0$ (zero attenuation). Conversely, when turbid water drives $\alpha_e b \gg 1$, $E_{\mathrm{avg}} \approx E_0 / (\alpha_e b)$—nearly all photons are absorbed within millimeters of the quartz sleeve, starving the outer wall of germicidal energy!

### 2. Delivered germicidal fluence and Chick-Watson inactivation kinetics

For water flowing in ideal plug flow at volumetric rate $Q$ ($\mathrm{m^3/s}$) through a reactor chamber of irradiated volume $V_{\mathrm{UV}}$ ($\mathrm{m^3}$), mean hydraulic residence time is $\tau_{\mathrm{hyd}} = V_{\mathrm{UV}} / Q$ ($\mathrm{s}$). Multiplying mean irradiance $E_{\mathrm{avg}}$ ($\mathrm{W/m^2} = \mathrm{J/(m^2\cdot s)}$) by exposure time $\tau_{\mathrm{hyd}}$ yields the **delivered germicidal fluence (UV dose)** $F$ ($\mathrm{J/m^2}$):

$$
F = E_{\mathrm{avg}}\,\tau_{\mathrm{hyd}}.
$$

Keep SI versus legacy CGS fluence units straight at all times: $1\ \mathrm{mJ/cm^2} = 10^{-3}\ \mathrm{J} / (10^{-4}\ \mathrm{m^2}) = 10.0\ \mathrm{J/m^2}$, so the classic $40\ \mathrm{mJ/cm^2}$ UV benchmark equals exactly $400\ \mathrm{J/m^2}$!

Under first-order **Chick-Watson disinfection kinetics**, viable microbial concentration $N$ declines exponentially with delivered fluence $F$:

$$
\frac{dN}{dF} = -k_e\,N \implies \frac{N}{N_0} = e^{-k_e F} = 10^{-k_{\mathrm{UV}} F},
$$

where $k_{\mathrm{UV}} = k_e / \ln 10$ ($\mathrm{m^2/J}$) is the base-10 inactivation rate constant (equivalently $D_{10} = 1 / k_{\mathrm{UV}}$ is the fluence required per $1.0\text{-log}$ reduction!). Taking $-\log_{10}(N / N_0)$ defines the **Log Reduction Value ($\mathrm{LRV}$)** and corresponding **fractional percent inactivation** $\eta_{\mathrm{inact}}$:

$$
\mathrm{LRV} = \log_{10}\!\left(\frac{N_0}{N}\right) = k_{\mathrm{UV}}\,F, \qquad \eta_{\mathrm{inact}}\ (\%) = 100\,\left(1 - 10^{-\mathrm{LRV}}\right).
$$

Notice that plotting $\mathrm{LRV}$ versus delivered fluence $F$ under ideal single-population Chick-Watson kinetics yields a straight line through the origin with slope $k_{\mathrm{UV}}$! In practice, different organism classes span an order of magnitude in UV sensitivity: vegetative bacteria such as *E. coli* typically exhibit $D_{10} \approx 20\text{ to }50\ \mathrm{J/m^2}$, MS2 bacteriophage surrogates sit near $180\text{ to }220\ \mathrm{J/m^2}$, and double-stranded DNA adenoviruses require roughly $400\text{ to }450\ \mathrm{J/m^2}$ per log reduction.

### 3. Hydraulic short-circuiting: PFR versus CSTR reactor penalty

Real UV-C reactors rarely achieve perfect plug flow; dead zones and axial dispersion create a residence time distribution (RTD) where a small fraction of water rockets past the lamps in a fraction of $\tau_{\mathrm{hyd}}$. To appreciate the devastating effect of short-circuiting on high-log disinfection, compare an ideal **Plug-Flow Reactor (PFR)** against a single **Completely-Mixed Stirred Tank Reactor (CSTR)** sharing the exact same volume, flow rate, and mean fluence $F$. Integrating first-order survival $e^{-k_e E_{\mathrm{avg}} t}$ over the exponential CSTR residence-time distribution $E(t) = (1/\tau) e^{-t/\tau}$ gives

$$
\left(\frac{N}{N_0}\right)_{\mathrm{CSTR}} = \int_0^\infty \frac{1}{\tau}\,e^{-t/\tau}\,e^{-k_e E_{\mathrm{avg}} t}\,dt = \frac{1}{1 + k_e\,F}, \qquad \mathrm{LRV}_{\mathrm{CSTR}} = \log_{10}(1 + k_e\,F).
$$

Compare the two at $k_e F = 9.210$ ($\mathrm{LRV}_{\mathrm{PFR}} = 4.00$, $99.99\%$ inactivation): a single CSTR achieves only $N/N_0 = 1 / 10.210 = 0.09794$, or $\mathrm{LRV}_{\mathrm{CSTR}} = 1.009$ (barely $90.2\%$ inactivation)! Even $1\%$ direct hydraulic bypass around a $4\text{-log}$ UV chamber caps total system inactivation strictly below $2.00\text{-log}$ ($N/N_0 \ge 0.01$)! Therefore hydraulic baffling, inlet flow straighteners, and turbulent radial mixing perpendicular to flow (without axial dispersion!) are just as critical as lamp electrical wattage.

## Fully worked example

Evaluate a synthetic UV-C polishing reactor treating clarified water ($\mathrm{UVT}_{1\mathrm{cm}} = 90.0\% = 0.900$, optical annulus depth $b = 3.00\ \mathrm{cm}$, lamp sleeve incident irradiance $E_0 = 120.0\ \mathrm{W/m^2}$, hydraulic residence time $\tau_{\mathrm{hyd}} = 4.00\ \mathrm{s}$) targeting a synthetic microbial surrogate with $k_{\mathrm{UV}} = 0.0100\ \mathrm{m^2/J}$ ($D_{10} = 100\ \mathrm{J/m^2}$).

1. **Decadic and Napierian attenuation coefficients:**
   $$
   a_{254} = -\log_{10}(0.900) = 0.04576\ \mathrm{cm^{-1}}, \qquad \alpha_e = 0.04576 \times \ln 10 = 0.10536\ \mathrm{cm^{-1}}.
   $$
   Optical depth across the $3.00\ \mathrm{cm}$ annulus is $\alpha_e b = 0.10536 \times 3.00 = 0.3161$.

2. **Depth-averaged fluence rate and delivered fluence:**
   $$
   E_{\mathrm{avg}} = 120.0 \times \frac{1 - e^{-0.3161}}{0.3161} = 120.0 \times \frac{0.2710}{0.3161} = 102.88\ \mathrm{W/m^2}.
   $$
   Delivered ideal plug-flow fluence:
   $$
   F = E_{\mathrm{avg}}\,\tau_{\mathrm{hyd}} = 102.88 \times 4.00 = 411.5\ \mathrm{J/m^2} \quad (41.15\ \mathrm{mJ/cm^2}).
   $$

3. **Chick-Watson log inactivation and percent inactivation:**
   $$
   \mathrm{LRV} = k_{\mathrm{UV}}\,F = 0.0100 \times 411.54 = 4.115\text{-log}, \qquad \eta_{\mathrm{inact}} = 100\,(1 - 10^{-4.115}) = 99.9923\%.
   $$
   If a $2.30\text{-log}$ design benchmark is evaluated ($F = 230\ \mathrm{J/m^2}$), percent inactivation is $100\,(1 - 10^{-2.30}) = 99.499\%$.

4. **Impact of $\mathrm{UVT}_{1\mathrm{cm}}$ drop and CSTR short-circuiting:**
   - Suppose an upstream clarifier upset drops $\mathrm{UVT}_{1\mathrm{cm}}$ from $0.900$ to $0.700$ ($a_{254} = 0.1549\ \mathrm{cm^{-1}}$, $\alpha_e b = 1.070$). Then $E_{\mathrm{avg}}$ plunges to $120.0(1 - e^{-1.070})/1.070 = 73.70\ \mathrm{W/m^2}$, cutting fluence to $294.8\ \mathrm{J/m^2}$ and $\mathrm{LRV}$ down to $2.95\text{-log}$—failing a $4.0\text{-log}$ teaching target by more than one full order of magnitude!
   - At $F = 400\ \mathrm{J/m^2}$ ($k_e F = 4.00 \ln 10 = 9.210$), comparing ideal PFR ($\mathrm{LRV} = 4.00$) against an unbaffled single CSTR gives $\mathrm{LRV}_{\mathrm{CSTR}} = \log_{10}(1 + 9.210) = 1.009$—confirming why UV reactors must approximate plug flow closely.

## Regimes, assumptions, and non-operational scope boundaries

The planar Beer-Lambert average and linear Chick-Watson model omit four real-world phenomena: (i) **radial cylindrical divergence** ($1/r$ geometric spreading away from a cylindrical quartz lamp sleeve), which compounds Beer-Lambert absorption in wide annuli; (ii) **particle-shielded tailing**, where microbes embedded inside suspended solids ($> 10\ \mu\mathrm{m}$) are physically shaded from photons, creating a flat LRV plateau (investigated in Virtual Lab Module 13); (iii) **lamp aging and quartz-sleeve mineral fouling** (calcium/iron deposits baked onto hot sleeves), which reduce $E_0$ continuously unless tracked by calibrated UV intensity sensors and mechanical wipers; and (iv) **dark repair and photoreactivation** of pyrimidine dimers in certain bacteria exposed to visible light after low-dose UV. Regulatory drinking-water UV validation relies on biodosimetry protocols (such as the U.S. EPA UV Disinfection Guidance Manual) rather than algebraic fluence formulas. All calculations in this personal hobby and learning open-source STEM module are AI-assisted original synthetic teaching models conferring **no potable-water regulatory certification, municipal permit approval, Professional Engineer (PE) stamp, clinical/pharmaceutical WFI release, academic credit, or HR credentialing**.
