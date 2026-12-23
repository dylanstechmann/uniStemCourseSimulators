# Ionization, Proportional & Geiger-Müller Counters

## Gas-filled detector regions

A gas-filled detector consists of an active gas volume between electrodes held at a potential difference. Radiation ionizes gas molecules, producing electron-ion pairs. Depending on the applied voltage and gas composition, the detector operates in one of several regimes. In the ionization chamber region, the electric field collects all primary pairs without secondary multiplication, so pulse charge is proportional to deposited energy. In the proportional region, electrons gain enough energy to create secondary ionization, producing gas gain $M \sim 10^2$–$10^5$ while preserving proportionality to the initial charge. In the Geiger-Müller region, avalanches propagate along the entire anode and the pulse saturates: every event above threshold gives essentially the same large pulse, so energy information is lost.

The collected charge from an ionization event is

$$Q = \frac{E}{W} \, e \, M,$$

where $E$ is deposited energy, $W$ is the average energy per ion pair (about 30 eV in gases; 26 eV in argon), $e = 1.602 \times 10^{-19}$ C and $M$ is gas gain. A 1.0 MeV electron depositing all its energy in argon creates $10^6/26 \approx 3.8 \times 10^4$ pairs; at $M = 2 \times 10^4$ the collected charge is about 0.12 pC. Shaping and preamplifier gain convert this small charge into a usable voltage pulse.

## Operating characteristics

Ionization chambers are used for high-intensity radiation and dose-rate proxies because they have no gas gain, stable response and low dead time. They require sensitive electrometers and are limited by leakage currents and humidity. Proportional counters provide internal gain and energy discrimination, making them suitable for alpha spectroscopy, X-ray counting and neutron counters using $^3$He or $^{10}$BF$_3$. Their gain is sensitive to voltage, gas pressure and temperature, so a stable power supply and gas flow system are essential.

Geiger-Müller (GM) tubes operate at high voltage in the Geiger plateau. A single event triggers a large saturated pulse, so the tube is extremely sensitive to beta/gamma radiation and inexpensive, but it cannot distinguish energies. Dead time is typically tens to hundreds of microseconds, and the tube can be paralyzed by intense fields. Quenching—by an organic gas or halogen additive—is needed to absorb avalanche photons and stop repeated discharge. Failure of quenching leads to continuous discharge and rapid aging.

## Plateau and efficiency

The GM plateau is the voltage range over which the count rate for a fixed source changes slowly with voltage. A plateau curve is measured with a check source; operation in the middle of the plateau avoids both insufficient avalanche and continuous discharge. Efficiency depends on window thickness, gas filling and radiation energy. Thin end-window GM tubes detect alpha particles only when the source is close and the window is thin enough; beta efficiency depends strongly on backscatter and geometry. Gamma efficiency is low (often 1–2% for common geometries) because the gas is thin and low density, so GM tubes are survey instruments, not precise gamma spectrometers.

## Limitations and safety boundary

Gas-filled detectors exhibit dead time, temperature and voltage drifts, and aging. Their plateau and efficiency must be checked periodically. None of the synthetic parameters in this package should be used to set voltage, gas mixtures or operating procedures for real equipment; radiation safety, high-voltage safety and source handling require qualified supervision and applicable licenses that this course does not provide.

## Derivation: gas gain and pulse height

The primary charge produced by an energy deposit $E$ is $Q_0=(E/W)e$. In the proportional region, an avalanche near the anode multiplies this charge by the gas gain $M(V,p,\text{gas})$, so the collected charge is $Q=MQ_0$. The voltage pulse at the preamplifier is $V_p=Q/C_f$ for a feedback capacitor $C_f$, before shaping. The gain is exponentially sensitive to the reduced electric field $E/p$, which is why a small high-voltage change can produce a large pulse-height change. A proportional counter therefore needs a stable bias supply and a gas mixture whose composition and pressure do not drift.

The avalanche is localized near the anode wire. The positive ions created in the avalanche move much more slowly than electrons and can leave a residual space-charge field that reduces the local gain for subsequent events. This is the space-charge effect. At high count rates, the gain can sag, the plateau can shift, and the pulse-height spectrum can distort. A GM tube avoids gain stability concerns by saturating every avalanche, but that saturation is also why it cannot measure energy.

The plateau slope is defined as the fractional change in count rate per 100 V:

$$\text{slope}=\frac{1}{m}\frac{dm}{dV}\times100\%\ \text{per 100 V}.$$

A good GM plateau might have a slope of a few percent per 100 V. A steep or short plateau indicates quenching problems, gas contamination or an unsuitable anode load. The operating point is chosen near the middle of the plateau, not at the knee, because the knee is sensitive to temperature and aging.

## Fully worked example

A synthetic proportional counter is filled with argon at $W=26$ eV. A 5.9 keV X-ray deposits all its energy, creating $5.9\times10^3/26=227$ primary ion pairs. The primary charge is $227\times1.602\times10^{-19}=3.64\times10^{-17}$ C. With gas gain $2.0\times10^4$, the collected charge is $7.27\times10^{-13}$ C, or 0.727 pC. Across a 2 pF feedback capacitor the preamplifier step is $0.36$ V, which is easily shaped and digitized. If the gas gain drifts by 10%, the pulse height drifts by 10%, shifting the peak centroid and changing the window efficiency. That is why a proportional counter used for spectroscopy is gain-stabilized or repeatedly calibrated.

For a GM tube with a 100 $\mu$s dead time observing 600 cps, $m\tau=0.06$ and the non-paralyzable correction gives $n=600/(1-0.06)=638$ cps. At 6000 cps the product is 0.6 and the corrected rate is 15,000 cps, but the model is nearing breakdown and the tube may be paralyzed. A survey meter reading should not be trusted as a quantitative rate without a dead-time specification and a calibrated source check.

## Regimes and model breakdown

Ionization chambers are linear over a wide range but require sensitive current measurement. Proportional counters preserve energy information only while the gain is stable and space charge is small. GM tubes are robust event counters but lose energy and linearity, especially at high rate. All three are sensitive to humidity, gas purity, window damage and temperature. The synthetic practice items separate charge production (`gas-charge-window`), dead-time correction (`gm-deadtime-correction`), efficiency (`gm-window-efficiency`) and conceptual selection (`gas-select`). None of the values should be used to set a real detector voltage or gas fill.
