# Plasma Protein Binding, Tissue Partitioning & Unbound Exposure Invariants

## Learning aims

Inside circulating blood and extravascular tissues, lipophilic small molecules rarely exist purely as free dissolved solutes. Most bind reversibly to abundant plasma proteins—albumin (principally binding acidic and neutral compounds) and $\alpha_1$-acid glycoprotein (principally binding basic compounds)—as well as tissue phospholipids, structural proteins, and intracellular membranes. Yet across passive membranes, enzyme active sites, transporters, and pharmacological receptors, only the **unbound (free) concentration** $C_u = f_u C_{\mathrm{tot}}$ sets thermodynamic chemical activity. Failing to distinguish total from unbound exposure triggers one of the most expensive misconceptions in drug-discovery modeling: chasing tighter plasma protein binding ($f_u \downarrow$) to raise total plasma concentration while leaving active unbound exposure completely unchanged!

This module develops plasma protein binding from equilibrium mass action (Scatchard linear and saturable regimes), derives the Gillette two-space distribution volume equation $V_d = V_p + V_t (f_u / f_{u,t})$, contrasts total tissue-to-plasma partition coefficient $K_p$ against the thermodynamically diagnostic **unbound partition coefficient** $K_{p,uu}$, proves steady-state **unbound exposure invariance** $C_{u,ss} = R_0 / CL_{\mathrm{int}}$ under protein displacement in low-extraction systems, and isolates the exact physiological regimes where binding changes genuinely shift unbound exposure (high-extraction IV administration and active transporter asymmetry).

All compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`), protein concentrations, binding affinities, and partition coefficients are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero clinical therapeutic-drug-monitoring adjustments, zero hypoalbuminemia clinical dosing protocols, zero medical advice, and zero academic credentialing claims.

## Reversible protein binding and the free-drug hypothesis

Consider a single homogeneous class of reversible plasma binding sites at total molar concentration $P_{\mathrm{tot}}$ (for example, nominal albumin binding sites near $570\text{–}650\ \mu\mathrm{M}$) interacting with unbound compound $C_u$ at equilibrium dissociation constant $K_d$:

$$
C_u + P \rightleftharpoons C\!P, \qquad C_{\mathrm{bound}} = \frac{P_{\mathrm{tot}}\,C_u}{K_d + C_u}.
$$

Total plasma concentration is $C_{\mathrm{tot}} = C_u + C_{\mathrm{bound}}$, so the **unbound plasma fraction** $f_u \equiv C_u / C_{\mathrm{tot}}$ obeys:

$$
f_u(C_u) = \frac{C_u}{C_u + \frac{P_{\mathrm{tot}} C_u}{K_d + C_u}} = \frac{1}{1 + \frac{P_{\mathrm{tot}}}{K_d + C_u}}.
$$

When unbound concentration lies far below site dissociation affinity ($C_u \ll K_d$, the linear binding regime typical of sub-micromolar synthetic leads against abundant albumin), $f_u$ simplifies to a concentration-independent constant:

$$
f_u = \frac{1}{1 + P_{\mathrm{tot}} / K_d}.
$$

The **free-drug hypothesis** makes two foundational assertions for a passively equilibrating system at steady state: (1) free concentration in tissue interstitial/intracellular water equals free concentration in plasma water ($C_{u,\mathrm{tissue}} = C_{u,\mathrm{plasma}}$), and (2) unbound concentration at the target site—not total bound-plus-unbound plasma concentration—drives both enzymatic clearance and pharmacological target occupancy.

## Derivation: Gillette volume scaling, $K_p$ vs. $K_{p,uu}$ & unbound exposure invariance

### 1. Gillette two-space apparent distribution volume

Partition the body into an intravascular plasma volume $V_p$ (nominal teaching value $3.00\ \mathrm{L}$) with unbound fraction $f_u$ and an extravascular tissue space $V_t$ (nominal $39.0\ \mathrm{L}$) with tissue unbound fraction $f_{u,t}$. Under passive unbound equilibrium ($C_{u,t} = C_{u,p}$), total tissue concentration equals:

$$
C_t = \frac{C_{u,t}}{f_{u,t}} = \frac{f_u\,C_p}{f_{u,t}}.
$$

Total mass in the body is $A_{\mathrm{body}} = V_p C_p + V_t C_t = \left[V_p + V_t (f_u / f_{u,t})\right] C_p$. Dividing by total plasma concentration $C_p$ yields the **Gillette distribution volume equation**:

$$
V_d = V_p + V_t \left(\frac{f_u}{f_{u,t}}\right).
$$

Observe two sharp physical insights. First, apparent volume $V_d$ scales directly with the ratio of plasma unbound fraction to tissue unbound fraction ($f_u / f_{u,t}$): displacing a compound from plasma protein (doubling $f_u$ at fixed $f_{u,t}$) drives more compound out of plasma into tissue, nearly doubling $V_d$ whenever $V_t (f_u / f_{u,t}) \gg V_p$. Second, tightening tissue binding ($f_{u,t} \ll f_u$) produces enormous apparent volumes ($V_d \gg V_p + V_t$) without requiring any literal expansion of anatomical water!

### 2. Total partition $K_p$ versus unbound partition $K_{p,uu}$

For any individual organ (such as brain, liver, or muscle), the **total tissue-to-plasma partition coefficient** is $K_p \equiv C_t / C_p$. Under purely passive equilibrium ($C_{u,t} = C_{u,p}$), $K_p$ equals simply $f_u / f_{u,t}$—meaning $K_p$ can reach $10$ or $50$ purely because a lipophilic compound binds nonspecifically to tissue lipids rather than plasma proteins!

To isolate true membrane transport asymmetry (active uptake versus active efflux, or lysosomal pH trapping) from passive nonspecific binding, define the **unbound tissue-to-plasma partition coefficient** $K_{p,uu}$:

$$
K_{p,uu} \equiv \frac{C_{u,t}}{C_{u,p}} = \frac{f_{u,t}\,C_t}{f_u\,C_p} = K_p \left(\frac{f_{u,t}}{f_u}\right).
$$

- $K_{p,uu} \approx 1$: Passive transcellular diffusion dominates; unbound tissue exposure matches unbound plasma exposure.
- $K_{p,uu} < 1$: Net **active efflux** (for example, P-gp or BCRP at the blood–brain barrier) or rapid local tissue metabolism depletes unbound tissue levels below plasma. Notice that a brain-penetrant probe can easily display $K_p > 1$ (high total brain concentration from myelin lipid binding) while simultaneously suffering severe active efflux with $K_{p,uu} = 0.30$!
- $K_{p,uu} > 1$: Net **active uptake** (for example, hepatic OATP transporters) or acidic lysosomal trapping concentrates unbound compound inside the tissue above plasma levels.

### 3. Unbound exposure invariance under protein displacement

Suppose a low-extraction synthetic compound ($CL_H \approx f_u CL_{\mathrm{int}}$, $E_H \ll 1$) receives a constant input rate $R_0$. Steady-state total plasma concentration equals $C_{ss,\mathrm{tot}} = R_0 / (f_u CL_{\mathrm{int}})$. Multiplying by $f_u$ yields the steady-state **unbound concentration**:

$$
C_{u,ss} = f_u\,C_{ss,\mathrm{tot}} = f_u \left(\frac{R_0}{f_u\,CL_{\mathrm{int}}}\right) = \frac{R_0}{CL_{\mathrm{int}}}.
$$

Now imagine a competitive displacer doubles $f_u$ (holding $CL_{\mathrm{int}}$ constant). Total clearance $CL_H \approx f_u CL_{\mathrm{int}}$ immediately doubles, cutting total plasma concentration $C_{ss,\mathrm{tot}}$ exactly in half—leaving pharmacologically active unbound concentration $C_{u,ss} = R_0 / CL_{\mathrm{int}}$ **strictly invariant**! Likewise, for an orally administered well-stirred liver drug at any extraction ratio ($f_a = F_G = 1$), $\mathrm{AUC}_{u,\mathrm{PO}} = D / CL_{\mathrm{int}}$ is strictly invariant to $f_u$!

When **does** an abrupt doubling of $f_u$ truly double unbound exposure? Precisely for a **high-extraction IV compound** ($CL_H \approx Q_H$): because total blood clearance is already pinned at hepatic blood flow $Q_H$, doubling $f_u$ cannot increase $CL_H$, so total $\mathrm{AUC}_{\mathrm{IV}} = D / Q_H$ stays fixed while unbound exposure $\mathrm{AUC}_{u,\mathrm{IV}} = f_u D / Q_H$ doubles!

## Fully worked example

Evaluate five synthetic binding, partitioning, and displacement benchmarks across `Compound X-14`, `Probe L-08`, and `Analogue K-22`:

1. **Gillette apparent distribution volume for `Compound X-14` ($V_p = 3.00\ \mathrm{L}$, $V_t = 39.0\ \mathrm{L}$, $f_{u,t} = 0.0500$) at $f_u = 0.100$ vs. displaced $f_u = 0.200$:**
   At baseline $f_u = 0.100$:
   $$
   V_d = 3.00 + 39.0 \left(\frac{0.100}{0.0500}\right) = 3.00 + 78.0 = 81.00\ \mathrm{L}.
   $$
   Doubling $f_u$ to $0.200$ expands apparent volume nearly twofold to:
   $$
   V_d = 3.00 + 39.0 \left(\frac{0.200}{0.0500}\right) = 3.00 + 156.0 = 159.0\ \mathrm{L}.
   $$

2. **Linear Scatchard unbound fraction for `Probe L-08` ($P_{\mathrm{tot}} = 570.0\ \mu\mathrm{M}$, $K_d = 30.0\ \mu\mathrm{M}$, $C_u \ll K_d$):**
   The binding capacity ratio is $P_{\mathrm{tot}} / K_d = 570.0 / 30.0 = 19.0$, yielding:
   $$
   f_u = \frac{100\%}{1 + 19.0} = 5.000\%.
   $$

3. **Passive tissue partition coefficient for `Analogue K-22` ($K_{p,uu} = 1.00$, $f_u = 0.0800$, $f_{u,t} = 0.0200$):**
   $$
   K_p = \frac{f_u}{f_{u,t}} = \frac{0.0800}{0.0200} = 4.000.
   $$

4. **Diagnosing active barrier efflux via $K_{p,uu}$ for `Probe L-08` ($K_p = 1.20$, $f_u = 0.100$, $f_{u,\mathrm{br}} = 0.0250$):**
   Despite total brain concentration exceeding plasma ($K_p = 1.20 > 1$), computing the unbound ratio reveals:
   $$
   K_{p,uu} = 1.20 \left(\frac{0.0250}{0.100}\right) = 0.3000 < 1,
   $$
   unambiguously diagnosing net active efflux across the barrier.

5. **Steady-state unbound invariance during protein displacement for low-extraction `Compound X-14` ($R_0 = 50.0\ \mathrm{mg/h}$, $CL_{\mathrm{int}} = 250.0\ \mathrm{L/h}$, $f_u = 0.0500 \to 0.100$):**
   Initially $CL_H \approx (0.0500)(250.0) = 12.5\ \mathrm{L/h}$ and $C_{ss,\mathrm{tot}} = 50.0 / 12.5 = 4.00\ \mathrm{mg/L}$, giving $C_{u,ss} = (0.0500)(4.00) = 0.200\ \mathrm{mg/L}$. After displacement doubles $f_u$ to $0.100$, $CL_H$ doubles to $25.0\ \mathrm{L/h}$, halving $C_{ss,\mathrm{tot}}$ to $2.00\ \mathrm{mg/L}$ while keeping active unbound concentration strictly unchanged:
   $$
   C_{u,ss} = \frac{50.0\ \mathrm{mg/h}}{250.0\ \mathrm{L/h}} = 0.200\ \mathrm{mg/L}.
   $$

## Regimes and model breakdown

Classical equilibrium protein-binding theory fails in four critical settings:

- **Transient pre-steady-state displacement spikes:** Although steady-state $C_{u,ss}$ is invariant at low extraction, an abrupt bolus of a competing displacer temporarily spikes $C_u(t)$ immediately before elevated $CL_H$ clears total plasma levels down to the new lower $C_{ss,\mathrm{tot}}$—a transient spike that matters if the displacer is dosed intermittently on a fast timescale.
- **Saturable protein binding ($C_u \sim K_d$):** High-dose compounds binding saturably to low-abundance $\alpha_1$-acid glycoprotein ($P_{\mathrm{tot}} \approx 15\text{–}25\ \mu\mathrm{M}$) display concentration-dependent $f_u(C_u)$ that rises sharply with dose, creating sub-proportional total plasma $\mathrm{AUC}$ even when unbound $\mathrm{AUC}_u$ scales cleanly linearly.
- **Ultra-low $f_u$ bioanalytical uncertainty:** Measuring $f_u < 0.001$ via rapid equilibrium dialysis suffers severe nonspecific plastic adsorption and slow equilibration artifacts, propagating massive percentage error into IVIVE clearance predictions (Module 15).
- **Lysosomal ion trapping of lipophilic bases:** Basic compounds ($\mathrm{p}K_a > 7$) accumulate inside acidic lysosomes ($\mathrm{pH} \approx 4.8$) at $50\text{–}100\times$ cytosolic concentrations, driving apparent $K_{p,uu} \gg 1$ in tissue homogenates without raising free cytosolic receptor-site concentration!

All compounds, binding constants, and displacement examples in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, therapeutic drug monitoring, medical advice, regulatory, or credentialing claims.
