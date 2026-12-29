# Electromagnetic Interference (EMI), Shielding Effectiveness, PCB Return Paths & Ground-Loop Mitigation

## Learning aims

You can design a flawless matched LNA, pristine WR-284 waveguide, and low-phase-noise superheterodyne receiver—and still watch your prototype drown in digital clock hash or fail pre-compliance radiated emissions by $30\ \mathrm{dB}$ because of a single $10\ \mathrm{mm}$ lid seam gap, a ground-plane moat routed under an RF trace, or $100\ \mu\mathrm{A}$ of stray common-mode RF current leaking onto an unshielded USB cable! **Electromagnetic Compatibility (EMC)** applies Maxwell's equations directly to real mechanical enclosures, PCB layer stackups, and cable shields to keep sensitive instrumentation immune to external interference while preventing unwanted emissions. This module derives **Schelkunoff solid-wall shielding** (reflection $R$, skin-depth absorption $A = e^{t/\delta_s}$, and re-reflection $B$), proves why **aperture slot leakage** ($S_{\mathrm{slot}} = \lambda / (2\ell_{\mathrm{slot}})$) governs nearly all GHz enclosures while low-frequency magnetic fields defeat thin aluminum, analyzes **high-frequency PCB return-current inductance** and **split-plane ground-loop penalties**, computes **Faraday induced loop EMF** ($V_{\mathrm{loop}}$), and quantifies **common-mode cable radiation** via Hertzian dipole fields.

## Schelkunoff solid-wall shielding versus aperture slot leakage

Define linear **Shielding Effectiveness ($S_E$)** as the ratio of unshielded ambient electric field $E_0$ to leaked internal field $E_t$ ($S_E = E_0 / E_t$, or $\mathrm{SE}_{\mathrm{dB}} = 20\log_{10}(S_E)$). Sergei Schelkunoff decomposed solid conducting barrier attenuation into three multiplicative field mechanisms (additive in dB: $\mathrm{SE}_{\mathrm{solid,dB}} = R_{\mathrm{dB}} + A_{\mathrm{dB}} + B_{\mathrm{dB}}$):
1. **Reflection loss ($R$):** Impedance mismatch between incident wave impedance $Z_w$ and metallic barrier impedance $Z_m = (1 + j) R_s \ll \eta_0$. Reflection is huge for high-impedance electric fields ($Z_w \gg \eta_0$) and plane waves ($Z_w = \eta_0 = 376.7\ \Omega$), yet collapses drastically for **low-frequency near-field magnetic sources** ($Z_w \ll \eta_0$)!
2. **Absorption loss ($A$):** Exponential eddy-current skin-depth attenuation through wall thickness $t$:

$$
S_{\mathrm{abs}} = \exp\!\left(\frac{t}{\delta_s}\right), \qquad A_{\mathrm{dB}} = 20\log_{10}(e)\,\frac{t}{\delta_s} = 8.686\,\frac{t}{\delta_s}.
$$

Every single skin depth of metal thickness adds **$8.686\ \mathrm{dB}$** of absorption! Now evaluate a thin aluminum box ($t = 1.50\ \mathrm{mm}$, $\sigma = 35 \times 10^6\ \mathrm{S/m}$) at two extremes:
- At **$1.0\ \mathrm{kHz}$** (near-field power-transformer magnetic interference), aluminum skin depth is $\delta_s \approx 2.7\ \mathrm{mm} > t$ while magnetic reflection loss is tiny—leaving a thin non-magnetic aluminum box almost **transparent** to $1\ \mathrm{kHz}$ magnetic fields (requiring high-$\mu_r$ ferromagnetic steel or mu-metal flux shunting!).
- At **$3.00\ \mathrm{GHz}$** ($\delta_s = 1.55\ \mu\mathrm{m}$), $t / \delta_s \approx 966$, giving $> 8{,}000\ \mathrm{dB}$ of solid-wall absorption! So why do real $3\ \mathrm{GHz}$ aluminum boxes rarely exceed $30$–$60\ \mathrm{dB}$ shielding? **Seams, ventilation slots, display cutouts, and un-gasketed lid gaps!**

## Derivation: half-wave slot leakage, PCB return-current inductance, Faraday loop EMF, and common-mode cable radiation

### 1. Half-wave aperture slot shielding ($S_{\mathrm{slot}} = \lambda / (2\ell_{\mathrm{slot}})$)

By **Babinet's principle**, a narrow gap or seam slot of longest linear length $\ell_{\mathrm{slot}}$ cut into a conducting chassis acts as a complementary dipole **slot antenna** that resonates completely ($0\ \mathrm{dB}$ shielding, $S_{\mathrm{slot}} = 1$) whenever $\ell_{\mathrm{slot}} \ge \lambda / 2$! For electrically short slots ($\ell_{\mathrm{slot}} < \lambda / 2$), worst-case electric-field aperture shielding scales inversely with the longest unbroken linear slot dimension:

$$
S_{\mathrm{slot}} = \frac{\lambda}{2\,\ell_{\mathrm{slot}}} \qquad (\ell_{\mathrm{slot}} < \lambda/2), \qquad \mathrm{SE}_{\mathrm{slot,dB}} = 20\log_{10}\!\left(\frac{\lambda}{2\,\ell_{\mathrm{slot}}}\right).
$$

Examine the immediate practical design consequence: **maximum linear slot length—NOT total open area—controls microwave leakage!** Replacing a single $20\ \mathrm{mm}$ ventilation slit with ten circular $2\ \mathrm{mm}$ holes improves microwave shielding by **$+20\ \mathrm{dB}$ ($10\times$ field reduction)** at identical airflow, and adding a honeycomb waveguide-below-cutoff vent stack (Module 7 evanescent attenuation $\alpha_{\mathrm{ev}}$!) restores $> 80\ \mathrm{dB}$ shielding! Overall chassis shielding is bounded by its weakest path: $S_{\mathrm{eff}} = \min(S_{\mathrm{abs}}, S_{\mathrm{slot}})$.

### 2. High-frequency PCB return paths and Faraday ground-loop EMF

At DC, return current spreads broadly across a PCB ground plane along the path of lowest resistance. Above roughly $1\ \mathrm{MHz}$, inductive reactance $\omega L$ completely overwhelms copper resistance $R$, so **return current concentrates tightly directly beneath the signal trace** to minimize enclosed magnetic flux (path of **least loop inductance**)!

What happens if a designer cuts a "ground moat" or split plane directly beneath a high-speed RF or clock trace (a notorious legacy misconception intended to separate "analog" and "digital" grounds)? The return current is forced to detour all the way around the ends of the slot, inflating enclosed loop area $A_{\mathrm{loop}}$ by $5\times$–$20\times$! Inside an enclosure experiencing leaked plane-wave interference field $E_{\mathrm{int}}$ ($B_{\mathrm{int}} = E_{\mathrm{int}} / c$), **Faraday's law** predicts the peak unwanted interference voltage induced across loop area $A_{\mathrm{loop}}$:

$$
V_{\mathrm{loop}} = \omega\,B_{\mathrm{int}}\,A_{\mathrm{loop}} = \left(\frac{2\pi\,f}{c}\right)\,E_{\mathrm{int}}\,A_{\mathrm{loop}} = \left(\frac{2\pi}{\lambda}\right)\,E_{\mathrm{int}}\,A_{\mathrm{loop}}.
$$

Expanding PCB return-loop area $8\times$ (from $0.50\ \mathrm{cm^2}$ to $4.00\ \mathrm{cm^2}$) multiplies induced noise EMF AND differential loop radiation directly by **$8\times$ ($+18.1\ \mathrm{dB}$)**! Instead of cutting moats under traces, keep one continuous low-inductance solid ground plane, partition noisy digital and sensitive RF circuitry spatially on opposite board regions, and surround sensitive RF cavities with stitched ground-via fences spaced $\le \lambda_g / 10$.

### 3. Common-mode cable radiation ($E_{\mathrm{cm}}$)

On external shielded or unshielded I/O, power, or coaxial cables exiting an instrument chassis, desired **differential-mode** currents ($+I$ out, $-I$ back in closely spaced wires) cancel each other's far-field radiation tightly. By contrast, tiny stray **common-mode currents** $I_{\mathrm{cm}}$ flowing in the *same* direction along all conductors (or along the outside skin of a coax braid!) turn the entire external cable of length $L$ into an efficient radiating Hertzian dipole/monopole! Evaluating the peak far-field electric field of a short uniform-current dipole ($L \ll \lambda$) at distance $r$ gives:

$$
E_{\mathrm{cm}} = \frac{\eta_0\,k_0\,L\,I_{\mathrm{cm}}}{4\pi\,r} = \frac{\mu_0\,\omega\,L\,I_{\mathrm{cm}}}{4\pi\,r} = \frac{(2\pi \times 10^{-7})\,f\,L\,I_{\mathrm{cm}}}{r} \quad (\mathrm{V/m}).
$$

Even **$100\ \mu\mathrm{A}$** of stray $100\ \mathrm{MHz}$ common-mode current on a $0.5\ \mathrm{m}$ cable radiates over $1\ \mathrm{mV/m}$ at $3\ \mathrm{m}$—easily breaching typical commercial radiated emissions thresholds—which is why $360^\circ$ coaxial bulkhead bonding (never pigtail shield wires!) and snap-on ferrite **common-mode chokes** are indispensable on RF benches!

## Fully worked example

Evaluate slot shielding, copper-foil absorption, Faraday loop pickup, split-plane penalties, and common-mode cable radiation ($c = 2.99792458 \times 10^8\ \mathrm{m/s}$, $\mu_0 = 4\pi \times 10^{-7}\ \Omega\cdot\mathrm{s/m}$, $\sigma_{\mathrm{Cu}} = 5.80 \times 10^7\ \mathrm{S/m}$).

1. **Enclosure seam slot shielding at $f = 3{,}000{,}000\ \mathrm{kHz}$ ($\lambda = 99.931\ \mathrm{mm}$):**
   - For a tight $\ell_{\mathrm{slot}} = 2.00\ \mathrm{mm}$ seam gap:

$$
S_{\mathrm{slot}} = \frac{99.931\ \mathrm{mm}}{2\,(2.00\ \mathrm{mm})} = 24.98 \qquad (27.95\ \mathrm{dB}).
$$

   - *(Relaxing fastener spacing to $\ell_{\mathrm{slot}} = 5.00\ \mathrm{mm}$ slashes $S_{\mathrm{slot}} = 99.931 / 10.0 = 9.993$, costing $8.0\ \mathrm{dB}$ of shielding!)*

2. **Thin copper foil solid-wall absorption ($t = 30.0\ \mu\mathrm{m}$ at $f = 10{,}000\ \mathrm{kHz}$):**
   - Copper skin depth at $10.0\ \mathrm{MHz}$: $\delta_s = 1/\sqrt{\pi(10^7)(4\pi \times 10^{-7})(5.80 \times 10^7)} = 20.90\ \mu\mathrm{m}$.
   - Absorption field attenuation factor:

$$
S_{\mathrm{abs}} = \exp\!\left(\frac{30.0}{20.90}\right) = \exp(1.4354) = 4.201 \qquad (12.47\ \mathrm{dB}).
$$

3. **Faraday ground-loop induced voltage and split-plane detour penalty ($f = 3{,}000{,}000\ \mathrm{kHz}$, $E_{\mathrm{int}} = 0.500\ \mathrm{V/m}$, $A_{\mathrm{loop}} = 2.00\ \mathrm{cm^2}$):**

$$
V_{\mathrm{loop}} = 10^3\,\left(\frac{2\pi}{0.099931\ \mathrm{m}}\right)\,(0.500\ \mathrm{V/m})\,(2.00 \times 10^{-4}\ \mathrm{m^2}) = 6.288\ \mathrm{mV}.
$$

   Crossing a ground-plane split that expands loop area from $0.50\ \mathrm{cm^2}$ to $4.00\ \mathrm{cm^2}$ multiplies $V_{\mathrm{loop}}$ by $4.00 / 0.50 = 8.00\times$ ($+18.1\ \mathrm{dB}$)!

4. **Common-mode radiated field from a $0.500\ \mathrm{m}$ I/O cable ($I_{\mathrm{cm}} = 100\ \mu\mathrm{A}$, $f = 100{,}000\ \mathrm{kHz}$, $r = 3.00\ \mathrm{m}$):**

$$
E_{\mathrm{cm}} = \frac{(2\pi \times 10^{-7})\,(1.00 \times 10^8)\,(0.500)\,(1.00 \times 10^{-4})}{3.00} = 1.047 \times 10^{-3}\ \mathrm{V/m} = 1.047\ \mathrm{mV/m}.
$$

## Regimes, assumptions, and non-regulatory scope boundaries

The slot shielding equation $\lambda/(2\ell_{\mathrm{slot}})$ neglects internal box cavity resonances (which can momentarily worsen shielding at discrete $\mathrm{TE}_{mnp}$ box modes, Module 8), and the short-dipole cable model assumes $L \ll \lambda$ (near $L \approx \lambda / 2$, cable resonance boosts radiation further). Formal commercial EMC compliance requires calibrated semi-anechoic chambers, LISN conducted-emissions networks, and accredited **CISPR / FCC Part 15 / CE / MIL-STD-461** testing—never self-certified by bench calculations! All EMI and shielding calculations in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no CISPR, CE, UL, FCC, or MIL-STD-461 regulatory EMC compliance certification, FCC/ITU RF authorization, medical-MRI SAR clearance, PE design stamp, university academic credit, or HR credentialing**.
