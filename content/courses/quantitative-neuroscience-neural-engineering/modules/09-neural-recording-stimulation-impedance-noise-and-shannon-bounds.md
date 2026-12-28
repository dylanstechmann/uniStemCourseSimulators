# Neural Recording & Stimulation Biophysics: Double-Layer Impedance, Johnson–Nyquist Noise & Shannon Bounds

## Learning aims

Interfacing electronic amplifiers or current stimulators with living neural tissue requires bridging two completely different charge-carrying worlds: electrons moving through metal wires and hydrated ions ($\mathrm{Na}^+, \mathrm{K}^+, \mathrm{Cl}^-$) moving through conductive brain electrolyte. The sub-nanometer boundary where those two media meet—the **electrode–electrolyte electrical double layer**—governs every practical constraint in neural engineering. Shrink a recording microelectrode down to cellular dimensions ($r_e \approx 10\ \mu\mathrm{m}$) to isolate single neurons, and its impedance skyrockets into the hundreds of kilohms to megohms, raising **Johnson–Nyquist thermal voltage noise** and risking **voltage-divider attenuation** against amplifier input capacitance. Drive excessive electrical charge through that same microelectrode during stimulation, and the interface swings past water's electrochemical window—triggering irreversible Faradaic hydrolysis, local $\mathrm{pH}$ shifts, electrode corrosion, and tissue injury!

This module develops the quantitative electrochemistry and circuit biophysics of neural recording and stimulation interfaces: **Newman spreading resistance** $R_s = \rho_e / (4 r_e)$ for planar circular microelectrodes, simplified **Randles double-layer impedance** $|Z(\omega)|$, **Johnson–Nyquist thermal voltage noise** $v_{n,\mathrm{rms}} = \sqrt{4 k_B T R \Delta f}$, voltage-divider signal transfer into a finite-input-impedance amplifier, high-surface-area nanostructured coatings (PEDOT:PSS, IrOx, Pt black), charge-balanced biphasic stimulation pulses, and **Shannon's empirical tissue-damage boundary** $\log_{10}(D) = k - \log_{10}(Q)$.

Every electrode geometry, impedance value, and stimulation benchmark in this module is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides **zero** human neural-implant specifications, zero deep-brain-stimulation (DBS) or cochlear/cortical prosthesis design approvals, zero biocompatibility or sterilization protocols, and zero FDA/IDE/IRB regulatory claims.

## The electrode–electrolyte double layer and Randles equivalent circuit

When a noble metal electrode (such as platinum, iridium, or gold) is immersed in physiological saline, redistribution of electrons in the metal and hydrated counter-ions in the electrolyte forms an ultra-thin **Helmholtz–Gouy–Chapman electrical double layer** (effective separation $\sim 0.5\text{–}1\ \mathrm{nm}$), producing a remarkably high specific interfacial capacitance $c_{dl} \approx 20\text{–}40\ \mu\mathrm{F/cm^2}$ (for smooth metal) and up to $1{,}000\text{–}5{,}000\ \mu\mathrm{F/cm^2}$ for porous conductive polymers like PEDOT:PSS or hydrous iridium oxide!

Electrically, the interface is modeled by the **Randles equivalent circuit**: bulk tissue **spreading resistance** $R_s$ in series with the parallel combination of double-layer capacitance $C_{dl} = c_{dl} A$ (carrying purely reversible non-Faradaic displacement current) and Faradaic **charge-transfer resistance** $R_{ct}$ (representing redox electron-transfer reactions across the interface). Under small-signal recording voltages ($\ll 1\ \mathrm{mV}$), $R_{ct}$ is extremely large, so interface impedance simplifies cleanly to $R_s$ in series with capacitive reactance $X_C(\omega) = 1 / (\omega C_{dl})$:

$$
Z(\omega) = R_s - j\,X_C(\omega) = R_s - \frac{j}{2\pi f\,C_{dl}}, \qquad |Z(f)| = \sqrt{R_s^2 + X_C(f)^2}.
$$

At high frequencies ($f \gg 1/(2\pi R_s C_{dl})$), $X_C \to 0$ and impedance bottoms out at the pure geometric tissue spreading resistance $R_s$; at low frequencies (such as $1\text{–}100\ \mathrm{Hz}$ local field potentials and EEG), $X_C \propto 1/f$ dominates!

## Derivation: Newman spreading resistance, Johnson–Nyquist noise, divider transfer & Shannon bounds

### 1. Planar circular disk spreading resistance (Newman formula)

Consider an inlaid circular disk microelectrode of radius $r_e$ resting flush on an insulating plane facing a semi-infinite homogeneous brain electrolyte of bulk resistivity $\rho_e = 1/\sigma_e$ ($\approx 3.0\ \Omega\cdot\mathrm{m}$ in cortex). Solving Laplace's equation $\nabla^2 \phi = 0$ in oblate spheroidal coordinates for a constant-potential disk yields **Newman's exact spreading resistance**:

$$
R_s = \frac{\rho_e}{4\,r_e} = \frac{1}{4\,\sigma_e\,r_e}.
$$

Notice a vital geometric scaling contrast! Spreading resistance scales inversely with **radius** ($R_s \propto r_e^{-1}$), whereas double-layer capacitive reactance scales inversely with **area** ($X_C \propto A^{-1} \propto r_e^{-2}$)! Consequently, shrinking an electrode from a $100\ \mu\mathrm{m}$ macro-contact down to a $10\ \mu\mathrm{m}$ single-unit site increases $R_s$ tenfold while increasing $X_C$ a hundredfold—explaining why **rough high-surface-area coatings** (which multiply microscopic electrochemical surface area $A_{\mathrm{eff}}$ without enlarging geometric footprint $r_e$!) slash low-frequency impedance dramatically while keeping tight single-unit spatial selectivity!

### 2. Johnson–Nyquist thermal voltage noise

By the fluctuation–dissipation theorem of statistical mechanics, the real resistive component $\mathrm{Re}[Z(f)] = R(f)$ of any passive electrode at absolute temperature $T$ generates white Gaussian **Johnson–Nyquist thermal voltage noise** across recording bandwidth $\Delta f$:

$$
v_{n,\mathrm{rms}} = \sqrt{4\,k_B\,T\,R\,\Delta f},
$$

where $k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$. Only the **real** dissipative resistance $R = \mathrm{Re}[Z]$ generates thermal noise; a lossless ideal capacitor generates zero thermal noise of its own! Notice the square-root scaling with both $R$ and $\Delta f$: quadrupling electrode resistance doubles thermal noise voltage, and widening bandwidth from LFP ($300\ \mathrm{Hz}$) to action-potential spike recording ($6000\ \mathrm{Hz}$) raises thermal noise $\sqrt{20} = 4.47$-fold!

### 3. Voltage-divider signal transfer to the amplifier

When a recording electrode of impedance magnitude $|Z_e|$ connects to an amplifier front-end of input impedance magnitude $|Z_{\mathrm{in}}|$ (incorporating both resistive input impedance and stray cable/shunt capacitance), they form a voltage divider transmitting only a fraction of the true extracellular potential $V_{\mathrm{ext}}$:

$$
\frac{V_{\mathrm{amp}}}{V_{\mathrm{ext}}} = \frac{|Z_{\mathrm{in}}|}{|Z_e| + |Z_{\mathrm{in}}|}.
$$

To guarantee $\ge 97.5\%$ signal fidelity (and prevent differential electrode-impedance mismatches from destroying Common-Mode Rejection Ratio in Module 14!), neural headstages routinely demand $|Z_{\mathrm{in}}| \ge 20\text{–}100\times |Z_e|$!

### 4. Charge-balanced biphasic stimulation & Shannon's electrochemical boundary

During electrical stimulation, a monophasic current pulse injects net DC charge continuously into the double layer, ratcheting electrode potential inexorably past water's electrochemical oxidation/reduction limits ($\approx -0.6\ \mathrm{V}$ to $+0.8\ \mathrm{V}$ vs. Ag/AgCl for platinum) and driving irreversible Faradaic water hydrolysis ($\mathrm{H}_2/\mathrm{O}_2$ gas bubbles), extreme local $\mathrm{pH}$ excursions, and metal dissolution! Practical stimulation therefore enforces **charge-balanced biphasic pulses** (a cathodic stimulating phase followed immediately by an equal-charge anodic reversal phase, $Q = I\,t_{\mathrm{pw}}$, often paired with a DC-blocking capacitor or passive discharge resistor) so double-layer charge returns promptly to baseline.

Even with charge-balanced biphasic pulses, both **total charge per phase $Q$** (in $\mu\mathrm{C}$) and **charge density per phase $D = Q / A$** (in $\mu\mathrm{C/cm^2}$, where $A$ is geometric electrode area in $\mathrm{cm}^2$) co-determine electrochemical and neural-hyperactivity injury thresholds. Synthesizing macroelectrode animal-model histology data, Robert Shannon (1992) formulated the empirical **Shannon boundary**:

$$
\log_{10}(D) = k - \log_{10}(Q) \iff k = \log_{10}(D \cdot Q),
$$

where $k = 1.5\text{–}1.85$ marks the classical macroelectrode computational teaching envelope ($k > 1.85$ flags high damage risk; $k \le 1.5$ sits comfortably inside the conservative envelope, though microelectrodes require additional current-density scrutiny below!).

## Fully worked example

Evaluate five synthetic neural-interface biophysics benchmarks at physiological temperature $T = 310.15\ \mathrm{K}$ ($4 k_B T = 1.7128 \times 10^{-20}\ \mathrm{J}$):

1. **Johnson–Nyquist thermal noise ($T = 310.15\ \mathrm{K}$, $\Delta f = 6000\ \mathrm{Hz}$) at $R = 500{,}000\ \Omega$ vs. $2{,}000{,}000\ \Omega$:**
   At $R = 500{,}000\ \Omega$:
   $$
   v_{n,\mathrm{rms}} = \sqrt{(1.7128 \times 10^{-20}\ \mathrm{J})(500{,}000\ \Omega)(6000\ \mathrm{Hz})} = \sqrt{5.1385 \times 10^{-11}\ \mathrm{V}^2} = 7.168 \times 10^{-6}\ \mathrm{V} = 0.007168\ \mathrm{mV}.
   $$
   Quadrupling resistance to $R = 2{,}000{,}000\ \Omega$ doubles thermal noise cleanly to $0.01434\ \mathrm{mV}$ ($14.34\ \mu\mathrm{V}$).

2. **Newman planar circular disk spreading resistance ($r_e = 10.0\ \mu\mathrm{m} = 1.00 \times 10^{-5}\ \mathrm{m}$, $\rho_e = 3.00\ \Omega\cdot\mathrm{m}$):**
   $$
   R_s = \frac{3.00\ \Omega\cdot\mathrm{m}}{4(1.00 \times 10^{-5}\ \mathrm{m})} = 75{,}000\ \Omega \quad (75.0\ \mathrm{k\Omega}).
   $$

3. **Simplified Randles impedance magnitude at $1.00\ \mathrm{kHz}$ ($R_s = 60{,}000\ \Omega$, $X_C = 80{,}000\ \Omega$):**
   $$
   |Z| = \sqrt{(60{,}000)^2 + (80{,}000)^2} = 100{,}000\ \Omega \quad (100\ \mathrm{k\Omega}).
   $$

4. **Shannon charge-injection index ($I = 1.00\ \mathrm{mA}$, $t_{\mathrm{pw}} = 0.200\ \mathrm{ms}$, $A = 0.0100\ \mathrm{cm}^2$):**
   Charge per phase equals $Q = (1.00\ \mathrm{mA})(0.200\ \mathrm{ms}) = 0.200\ \mu\mathrm{C}$, and charge density equals $D = 0.200 / 0.0100 = 20.0\ \mu\mathrm{C/cm^2}$, giving:
   $$
   k = \log_{10}\bigl((20.0)(0.200)\bigr) = \log_{10}(4.00) = 0.6021 \quad (\ll 1.85\ \text{boundary!}).
   $$

5. **Amplifier voltage-divider transfer audit ($|Z_e| = 500{,}000\ \Omega$, $|Z_{\mathrm{in}}| = 19{,}500{,}000\ \Omega$):**
   $$
   \frac{V_{\mathrm{amp}}}{V_{\mathrm{ext}}} = 100\,\frac{19.50}{0.500 + 19.50} = 100\,\frac{19.50}{20.00} = 97.50\%.
   $$

## Regimes and model breakdown

Four crucial electrochemical and chronic-interface phenomena go beyond ideal Randles and Shannon equations:

- **Constant Phase Element (CPE) non-ideal capacitance:** Rough porous electrode surfaces do not follow ideal $-90^\circ$ capacitive phase; their impedance scales as $Z_{\mathrm{CPE}} = 1 / (Q_0 (j\omega)^\alpha)$ with $\alpha \approx 0.75\text{–}0.90$, contributing an extra real resistive component at low frequencies that boosts Johnson–Nyquist noise above pure $R_s$.
- **Shannon microelectrode breakdown ($A < 10^{-4}\ \mathrm{cm}^2$):** Shannon's curve was fit to macroelectrodes ($1\text{–}50\ \mathrm{mm}^2$). On micron-scale intracortical tips, extreme local current crowding at disk edges can exceed the material's **charge-injection capacity** (water-window limit) even when $k < 1.5$—so microelectrode computational audits must check *both* $D \le \mathrm{CIC}_{\mathrm{mat}}$ AND Shannon $k$!
- **Chronic foreign-body glial encapsulation:** Over weeks post-implantation, reactive microglia and astrocytes wrap stiff probes in a dense cellular sheath—simultaneously elevating local resistance $R_e$ and pushing live somata tens of micrometers away (the exact coupled degradation quantified in Module 15!).
- **Strict non-clinical / non-implant disclaimer:** All electrode impedances, noise floors, and Shannon indices in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human implant, surgical, or FDA/IDE/IRB regulatory validity.
