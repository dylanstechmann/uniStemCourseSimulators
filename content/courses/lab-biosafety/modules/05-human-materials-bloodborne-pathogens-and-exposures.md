# Human cells and tissues, bloodborne pathogens and exposure response

Stem-cell, regenerative-medicine and aging laboratories work with human blood, tissue and cell lines every day. These materials can carry pathogens nobody has tested for. This lesson combines two US federal sources, adapted with attribution. Appendix H of BMBL, 6th edition (CDC and NIH, 2020) sets out how to assess the risk of human and other primate cells. The OSHA Bloodborne Pathogens Standard, 29 CFR 1910.1030, states what employers must provide when workers are exposed to human blood and other potentially infectious materials. The lesson ends with what to do in the first minutes after an exposure.

## Learning objectives

By the end of this lesson, you should be able to:

1. Assess the relative risk of human, non-human primate and other mammalian cell material from its source, cell type and culture type, and state the minimum containment for human and primate cells.
2. Explain universal precautions and identify materials covered by the Bloodborne Pathogens Standard.
3. List what the standard requires of employers: the exposure control plan, engineering and work-practice controls, PPE, hepatitis B vaccination, training and records, with their timing.
4. Carry out the immediate response to a needlestick, splash or cut, and explain why reporting it at once matters.

## Risk from human and primate material

BMBL Appendix H says work with eukaryotic cell cultures is generally low-risk, but that risk rises with human and other primate cells and with primary cells. A risk assessment considers three things.

- **Source.** The closer the species is to humans, the higher the risk, because pathogens are often species-specific. Old World primate material, such as macaque tissue, may carry Macacine herpesvirus 1 (herpes B), which is usually mild in macaques but can be fatal in humans, so it is always treated as potentially infected.
- **Cell or tissue type.** Hematopoietic and lymphoid cells can have tumorigenic potential and carry more risk. Epithelial cells and fibroblasts carry the least.
- **Culture type.** Primary cells, taken straight from tissue, have the highest chance of carrying undetected pathogens. Continuous lines can be better characterized, but lines immortalized with viral agents such as EBV or SV40 carry viral genetic material, and permissive lines can support viral contamination. BMBL notes a reported case of tumour development after an accidental needlestick.

Recombinant material expressed by a line, pathogens added on purpose, and agents picked up by passage through animals all change the assessment. BMBL's minimum is clear: **human and other primate cells are treated as potentially infectious and handled with BSL-2 practices, engineering controls and facilities**, with culturing done in a biological safety cabinet. Waste culture material is decontaminated before disposal. Staff working with these cells should be in an occupational medicine program for bloodborne pathogens.

## Universal precautions and what the standard covers

The OSHA standard applies to occupational exposure to blood and **other potentially infectious materials (OPIM)**. BMBL notes that OPIM includes body fluids, tissues and primary cell lines. Its central rule, paragraph (d)(1), is **universal precautions**: all such materials are handled as if infectious, and where body fluid types are hard to tell apart, all body fluids are treated as potentially infectious. Nobody decides that a sample "looks safe".

## What the employer must provide

| Requirement | What 29 CFR 1910.1030 says (paraphrased) |
| --- | --- |
| Exposure Control Plan, (c)(1) | A written plan to eliminate or minimize exposure, accessible to employees, reviewed and updated at least annually and when tasks change, documenting consideration of safer devices |
| Engineering and work-practice controls, (d)(2) | Hand washing at once after removing gloves and after skin contact; contaminated needles and sharps not bent, recapped or removed unless there is no feasible alternative, and never sheared or broken; no eating, drinking, cosmetics or contact-lens handling where exposure is likely; no mouth pipetting |
| Sharps disposal, (d)(4)(iii)(A) | Contaminated sharps discarded at once in containers that are closable, puncture-resistant, leak-proof on the sides and bottom, and labelled or colour-coded |
| Personal protective equipment, (d)(3) | Provided, cleaned, repaired and replaced at no cost to the employee; garments penetrated by blood removed at once |
| Decontamination, (d)(4)(ii)(A) | Work surfaces decontaminated after procedures and immediately after overt contamination or spills |
| Hepatitis B vaccination, (f) | Made available after training and within 10 working days of initial assignment to all occupationally exposed employees |
| Post-exposure evaluation, (f)(3) | After a reported exposure incident, a confidential medical evaluation and follow-up made available immediately |
| Training, (g)(2) | At initial assignment and at least annually thereafter |
| Records, (h) | Medical records kept for the duration of employment plus 30 years; training records for 3 years |

Research laboratories and production facilities working with HIV and HBV have additional requirements in paragraph (e), including a biosafety manual reviewed at least annually and BSCs certified when installed, when moved and at least annually.

## The first minutes after an exposure

Exposures are emergencies with a short window for action. The standard requires employees to wash skin with soap and water, or flush mucous membranes with water, immediately or as soon as feasible after contact. A typical laboratory sequence:

1. **Stop and decontaminate.** Needlestick or cut: wash the wound with soap and water. Eye splash: flush at the eyewash for the time set by your institution's procedure. Mouth or nose: rinse with water. Follow your occupational health service's instructions for anything beyond this first wash.
2. **Make the work safe.** Cap or contain the material if you can do so quickly, then leave the work area.
3. **Report immediately** to your supervisor and the occupational health service, following your laboratory's exposure procedure. The standard makes a confidential medical evaluation available immediately after a reported exposure, including post-exposure prophylaxis when medically indicated as recommended by the U.S. Public Health Service. That care is time-sensitive, which is why reporting cannot wait until the end of the day.
4. **Record** what happened: the material, the agent if known, the procedure and the route.
5. **Follow up** with the medical evaluation, and help review the incident so the risk assessment can be updated.

The [exposure-response simulation](#/bench/exposure-incident-first-response) rehearses these steps for a needlestick, a cut or an eye splash, chosen at random.

## First-principles derivation

Occupational exposure standards and universal precautions reflect two quantitative realities: short high-intensity exposures can dominate a shift-long average, and tiny per-procedure accident probabilities compound inexorably over repeated laboratory tasks. Both equations below are educational exposure models only—never clinical risk estimates or medical guidance.

### 1. Cumulative occupational exposure and time-weighted average (TWA)

When an occupational airborne or dermal stressor varies in concentration $C(t)$ across a reference work shift of duration $T$ (commonly $T = 8\text{ h}$ in occupational hygiene frameworks), the cumulative integrated dose is $\int_0^T C(t)\,dt$ and the **time-weighted average (TWA)** is the time-normalized mean:

$$
\text{TWA} = \frac{1}{T}\int_0^T C(t)\,dt = \frac{1}{T}\sum_{i=1}^{m} C_i\,t_i
$$

where $C_i$ is the average concentration during task interval $t_i$ and $\sum_{i=1}^m t_i = T$. Suppose a laboratory worker performs a $1.0\text{ h}$ high-exposure task at $C_1 = 24\text{ units}$ and spends the remaining $7.0\text{ h}$ at $C_2 = 0.5\text{ units}$; the $8\text{ h}$ TWA is $(24 \times 1.0 + 0.5 \times 7.0)/8.0 = 3.44\text{ units}$, dominated almost entirely ($87\%$) by the single hour of high exposure. Because a low $8\text{ h}$ TWA can still hide an acutely hazardous $15\text{ min}$ peak—and because a *single* percutaneous bloodborne inoculation has no "safe" time-averaged threshold—occupational programs pair TWA monitoring with short-term/ceiling limits for chemicals and zero-tolerance sharps engineering controls for bloodborne pathogens.

### 2. Repeated-exposure cumulative incident probability

Suppose a single handling step (such as capping a needle manually or aspirating primary blood without a containment barrier) carries a small, independent per-procedure accident probability $p$. The probability of avoiding an incident on one manipulation is $1 - p$, and across $n$ independent manipulations the probability of experiencing *zero* incidents is $(1 - p)^n$. Therefore, the cumulative probability $P_{\text{cum}}(n)$ of suffering **at least one** exposure incident across $n$ procedures is

$$
P_{\text{cum}}(n) = 1 - (1 - p)^n
$$

Using the identity $(1 - p)^n = \exp\!\left(n\ln(1 - p)\right)$ and the first-order expansion $\ln(1 - p) \approx -p$ for $p \ll 1$ gives the Poisson rare-event approximation:

$$
P_{\text{cum}}(n) \approx 1 - e^{-n p}
$$

This equation exposes a dangerous bench illusion. A per-task sharps error probability of $p = 0.002$ ($0.2\%$, or $1$ in $500$) sounds reassuring on any single afternoon, yet repeated $n = 250$ times over a year yields $P_{\text{cum}} = 1 - (0.998)^{250} = 39.4\%$—nearly a two-in-five chance of at least one exposure. Replacing glass and conventional needles with needleless transfers or safety-engineered sharps that cut $p$ tenfold (to $p = 0.0002$) slashes annual $P_{\text{cum}}$ to $4.9\%$, proving quantitatively why 29 CFR 1910.1030 mandates evaluating safer engineering devices every year rather than relying on individual vigilance alone.

## Quantitative scaling and regime comparison

The table below shows how cumulative incident probability $P_{\text{cum}}(n) = 1 - (1 - p)^n$ scales with per-procedure risk $p$ and annual procedure count $n$ (synthetic teaching numbers):

| Per-procedure probability $p$ | $n = 10$ procedures | $n = 50$ procedures | $n = 250$ procedures | Typical bench control comparison |
| --- | --- | --- | --- | --- |
| $0.010$ ($1.0\%$) | $9.56\%$ | $39.5\%$ | $91.9\%$ | Unsafe habit (e.g., manual two-handed recapping) |
| $0.0020$ ($0.20\%$) | $1.98\%$ | $9.53\%$ | $39.4\%$ | Unshielded sharps used with caution alone |
| $0.0010$ ($0.10\%$) | $1.00\%$ | $4.88\%$ | $22.1\%$ | Administrative SOP without engineered sharps |
| $0.00010$ ($0.01\%$) | $0.10\%$ | $0.50\%$ | $2.47\%$ | Engineered safety sharps + BSC + plasticware substitution |

## Model breakdown and operational confounders

- **Non-independence from fatigue, rushing, and clustering.** The binomial derivation assumes identical, independent probability $p$ on every trial. In real laboratories, end-of-day fatigue, unfamiliar equipment, or hurrying before a centrifuge deadline increases $p$ sharply in bursts, causing exposures to cluster rather than occur uniformly.
- **Exposure incident versus seroconversion probability.** $P_{\text{cum}}$ models only the probability of a physical exposure event (such as a needlestick or splash), *not* the conditional probability of infection given an exposure—which depends on agent, viral load, inoculation depth, hollow-bore versus solid sharp, vaccination status (such as HBV immunity), and prompt post-exposure medical evaluation.
- **Unrecognized sub-visible splashes and micro-abrasions.** Universal precautions cover intact gloves and eye protection because tiny mucous-membrane droplets or torn glove tips often go unnoticed at the bench, meaning self-reported incident counts systematically underestimate true exposure frequency.
- **Educational scope boundary.** Nothing in these mathematical models constitutes clinical risk counseling, medical advice, employer compliance certification, or a substitute for immediate occupational-health evaluation after any real exposure.

## Common mistakes

- Treating a "screened" or commercially sourced human cell line as free of risk.
- Culturing primary human cells on an open bench.
- Recapping a needle by hand after drawing blood.
- Finishing the experiment before reporting a needlestick.
- Assuming the hepatitis B vaccine is optional for the employer to offer to exposed staff.

## Worked example

**Problem.** A researcher starts a project deriving induced pluripotent stem cells from donor blood. List the risk factors and the controls required.

**Step 1: risk factors.** Human source; primary blood cells, which BMBL notes are hematopoietic with possible tumorigenic potential; donors whose infection status may be unknown; reprogramming vectors that may be viral.

**Step 2: containment.** BSL-2 practices and facilities at a minimum, with all open handling in a Class II cabinet. Viral vectors add to the risk assessment and need Institutional Biosafety Committee review.

**Step 3: OSHA program.** The researcher is covered by the exposure control plan, trained before starting and annually, offered hepatitis B vaccination within 10 working days of assignment, and given sharps containers at the point of use.

**Step 4: exposure readiness.** The researcher knows where the eyewash is, the exposure procedure and whom to call, and reports any incident at once.

## Limits of this lesson

The OSHA requirements are paraphrased for teaching. The regulation's text, your employer's exposure control plan and your occupational health service govern real obligations. Post-exposure medical care is not described beyond the first steps, and nothing here is medical advice. Requirements outside the United States differ.
