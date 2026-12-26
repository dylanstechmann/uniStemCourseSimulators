# Scope Crosswalk

## Included quantitative scope

- Switched-mode inductor volt-second balance, capacitor amp-second charge balance, CCM/DCM boundary load current $I_{\mathrm{crit}} = \Delta I_L / 2$, asynchronous DCM voltage rise, capacitive versus ESR ripple scaling, and inductor-DCR boost gain collapse.
- Isolated DC–DC topologies: flyback coupled-inductor energy storage ($P = \frac{1}{2} L_m I_{\mathrm{pk}}^2 f_{\mathrm{sw}}$, $V_{DS,\mathrm{off}} = V_{\mathrm{in}} + n V_{\mathrm{out}}$), forward converter tertiary reset limits ($D_{\max} = 1 / (1 + N_r / N_p)$), and phase-shifted full-bridge (PSFB) bipolar core utilization and ZVS transfer.
- Soft-switching LLC resonant converters: series and magnetizing resonant frequencies ($f_r, f_m$), First-Harmonic Approximation (FHA) equivalent AC load resistance $R_{\mathrm{ac}} = \frac{8}{\pi^2} n^2 R_{\mathrm{load}}$, loaded quality factor $Q$, inductance ratio $L_n$, primary ZVS dead-time magnetizing current, secondary ZCS, and capacitive-region reverse-recovery hazards.
- Magnetic core design: Faraday's law bipolar transformer turns, inductor peak flux density $B_{\mathrm{pk}} = L I_{\mathrm{pk}} / (N A_e)$, air-gap reluctance sizing $l_g \approx \mu_0 N^2 A_e / L$, air-gap magnetic energy storage, Steinmetz ferrite core loss $P_v = k f^\alpha \hat{B}^\beta$ and iGSE PWM waveform limits, hot-$B_{\mathrm{sat}}$ derating, and area product $A_p = W_a A_e$.
- High-frequency winding loss: copper skin depth $\delta = \sqrt{\rho_{\mathrm{Cu}} / (\pi \mu_0 f)}$, Dowell multi-layer proximity factor $F_R \approx 1 + \frac{5 m^2 - 1}{45} \Delta^4$, Litz wire strand sizing versus DC fill-factor penalties, primary–secondary interleaving, and flyback RCD leakage clamp power dissipation.
- Power semiconductors (Si MOSFET, SiC MOSFET, GaN HEMT): positive-TC $R_{DS(\mathrm{on})}(T_J)$ conduction loss, hard-switched triangular overlap loss, gate-drive charge power $Q_g V_{gs} f_{\mathrm{sw}}$, silicon body-diode $Q_{rr}$ loss versus lateral GaN 2DEG reverse conduction, and $R_{DS(\mathrm{on})} \times Q_g$ figure of merit.
- Gate-drive engineering: Miller plateau duration $t_{\mathrm{Miller}}$, common-source inductance $L_{cs}$ feedback and Kelvin source returns, $dv/dt$ parasitic false turn-on and Active Miller Clamps, dead-time shoot-through margins and reverse-conduction losses, and high-side bootstrap capacitor droop and refresh limits.
- Thermal circuits and Safe Operating Area (SOA): series $R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$ thermal stacks, maximum heatsink sizing, single-pulse Foster transient thermal impedance $Z_\theta(t_p)$ versus physical Cauer ladders, case-temperature power derating, and Spirito linear-mode hot-spot thermal instability.
- Converter dynamics and control: state-space averaging validity ($f \ll f_{\mathrm{sw}} / 2$), buck LC double pole and ESR zero, CCM boost/flyback right-half-plane (RHP) zero bandwidth limit, Type-II/III compensation, peak current-mode control (CMC) subharmonic oscillation ($D > 0.5$) and artificial slope compensation ($S_e \ge S_f / 2$), negative incremental input resistance $-V_{\mathrm{in}}^2 / P_{\mathrm{in}}$, and Middlebrook input-filter stability ($|Z_o| \ll |Z_{\mathrm{in}}|$).
- Motor drives and conducted EMI: surface-mounted and interior PMSM electromechanical torque (magnet plus reluctance), amplitude-invariant Clarke–Park Field-Oriented Control (FOC), Space-Vector PWM (SVPWM) $+15.47\%$ bus utilization and field weakening, pole-zero-cancelled PI current loops, stepper microstepping choppers, regenerative braking bus surges and chopper clamping, common-mode $C_{\mathrm{cm}} dv/dt$ displacement current, and conducted DM/CM EMI filtering with Y-capacitor touch-current ceilings.
- Synthetic three-table virtual-lab reconciliation (preserving blank observations and gating DCM, core-saturation, and coupled motor-saturation/thermal-runaway rows), open-hardware lab DC power-supply and robotic actuator drive BOM economics, five-link power-drive integration capstone audit, cumulative coupled sensitivity synthesis, and switching-versus-core-loss / EMI loop-inductance identifiability case analysis.

## Non-overlap boundary with sibling courses

- **Above `power-systems-lab-energy` (Modules 6–7):** Rather than repeating introductory average DC–DC conversion or utility microgrid three-phase droop inverters, this course operates deep inside the power stage: discontinuous-mode nonlinearities, isolated magnetics and LLC resonant tanks, core gap/Steinmetz/Dowell/Litz magnetics design, Si/SiC/GaN switching and gate-drive parasitics, Foster/Cauer thermal SOA, RHP-zero Type-III compensation, CMC slope stability, and Middlebrook input-filter interactions.
- **Above `robotics-mechatronics` (Module 7):** Rather than repeating introductory brushed DC / BLDC reflected inertia and gear-ratio sizing, this course derives full Clarke–Park dq PMSM/IPMSM torque and field weakening, SVPWM modulation limits, inner PI current-loop bandwidths, microstepping choppers, regenerative bus-voltage clamping, conducted EMI filtering, and open-hardware actuator drive BOM economics.

## Explicitly excluded or deferred scope

- UL/IEC electrical safety certification (including UL 62368-1, IEC 61800-5-1, reinforced mains creepage/clearance testing, and NRTL product listing).
- Grid-tie and utility interconnection sign-off (including IEEE 1547, UL 1741, anti-islanding compliance, and live utility feeder tie-in).
- High-voltage bench authorization, energized AC-mains probing, lockout-tagout/arc-flash protocols, and live spinning-machinery laboratory commissioning.
- CISPR/FCC accredited EMI chamber testing, 3D finite-element electromagnetic magnetics simulation, and PCB layout parasitic extraction sign-off.
- Summative graded examinations, protected assessment keys, academic university credit, HR credentialing, and qualified human subject-matter review.

## Comparator read-status honesty

All seven link-only comparators and references in `content/sources/registry.json` (`pemd-mit-6-334`, `pemd-mit-6-334-cal`, `pemd-mit-6-061`, `pemd-mit-6-007`, `pemd-mit-2-004`, `pemd-openstax-inductance`, and `pemd-nist-electromag`) were URL-checked on 2026-12-25 (`url-checked-not-imported`). No external prose, syllabus excerpts, problem sets, figures, or hardware datasets were imported or treated as course-equivalent.

## Prerequisite alignment

Builds directly on Electrical Circuits II (`circuits-2`), Analog Electronics (`analog-electronics`), and Feedback Control Systems (`feedback-control`), with Electrical Power, Microgrids & Facility Energy Systems (`power-systems-lab-energy`), Semiconductor Devices, Photodetectors, MEMS & Cleanroom Microfabrication (`semiconductor-devices-photonics-microfabrication`), and Robotics and Mechatronics (`robotics-mechatronics`) recommended for broader system, device-physics, and robotics context. This package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance; all materials remain strictly original, unreviewed, formative-only, and strictly non-operational.
