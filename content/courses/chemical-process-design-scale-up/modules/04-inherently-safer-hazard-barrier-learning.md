**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Inherently safer design, hazard evidence and barrier learning

## Learning objectives

- Apply inherently safer design (ISD) principles and the hierarchy of controls to a fictional PFD before proposing add-on protective barriers.
- Construct provenance-linked what-if, FMEA, HAZOP and bow-tie records while explicitly testing human factors and common-cause barrier independence.
- Derive and recompute bounded RPN, independent-barrier, common-cause $\beta$-factor and LOPA arithmetic while enforcing strict prohibitions on SIL assignment, tolerable-risk approval, IPL qualification and operational claims.

## 1. Reduce the hazard first, never decorate it with layers

Inherently safer design asks whether a synthetic route can eliminate or sharply reduce hazard potential before engineering add-on safeguards. Its four canonical strategies—**minimization** (reducing active hazardous holdup), **substitution** (replacing hazardous routes or media with milder categories), **moderation** (shifting toward less extreme temperature, pressure or physical states) and **simplification** (removing unnecessary connections, recycles and error-prone operations)—are design directions rather than safety certificates. Reducing inventory in a single reactor can inadvertently increase recycle complexity, utility demand or downstream intermediate storage, so ISD options require whole-system trade-off evaluation. Within the hierarchy of controls, inherent elimination precedes passive engineered features, active engineered protection, procedural/administrative controls and personal protective equipment, yet every selected architecture still demands explicit hazard evidence and qualified review.

The fictional paper PFD in this module contains feed buffer `B-01`, generic reactor `R-01`, separator `S-01`, recycle connection `RC-01` and utility interface `U-01`. These tags exist solely on paper. No real chemical identifier, recipe, concentration, startup/shutdown sequence, bypass/isolation method, emergency response or waste-transport instruction is provided. Real hazard properties, flammability or reactivity limits and dispersion consequences must originate from current authoritative sources and laboratory calorimetry outside this course; missing evidence keeps the hazard review unresolved and locks G4 on **HOLD**.

## 2. Hazard provenance and structured PHA methods

Every hazard statement requires explicit provenance metadata: evidence category (thermophysical database, adiabatic calorimetry, incident history, mechanistic model, expert judgment or working assumption), revision date, applicability envelope and named owner. A working assumption cannot masquerade as verified compatibility or thermal stability data, and a legacy HAZOP conducted on an earlier PFD revision cannot verify a modified flowsheet without formal revalidation. OSHA 29 CFR 1910.119 is linked strictly as a public regulatory reference for process safety information, process hazard analysis (PHA), mechanical integrity, management of change (MOC), pre-startup safety review (PSSR) and incident investigation; facility applicability is a legal and qualified-review determination outside this package. The existing laboratory-safety OSHA record serves solely as a prerequisite link.

Three complementary PHA methods examine the same fictional PFD from orthogonal angles:

- **What-if analysis** interrogates concise failure prompts (loss of utility at `U-01`, blocked outlet on `S-01`, reversed transfer at `RC-01`, sensor drift, wrong revision or delayed human action), linking each prompt to initiating condition, consequence hypothesis, existing evidence, action and owner.
- **Failure Mode and Effects Analysis (FMEA)** works bottom-up from component functions (for example, drift of synthetic sensor `SE-01` inducing erroneous control action). Ordinal rankings for Severity ($S$), Occurrence ($O$) and Detection ($D$) combine into the Risk Priority Number:

$$\text{RPN} = S \times O \times D.$$

  For synthetic rankings $S = 6$, $O = 4$ and $D = 3$, $\text{RPN} = 6 \times 4 \times 3 = 72$. Because ordinal scales are neither linear nor commensurable, RPN is strictly local sorting bookkeeping—never a failure probability—and identical products (e.g., $9 \times 2 \times 4 = 72$ vs $3 \times 6 \times 4 = 72$) conceal vastly different catastrophic severity profiles.
- **HAZOP** applies systematic guide words ("more", "less", "no", "reverse", "other than") to node parameters at `R-01` or `S-01` while recording causes, consequences, safeguards, independence checks, recommendations and provenance in distinct columns. Multidisciplinary attendance and qualified facilitation are themselves evidence requirements; an automated worksheet never replaces a qualified PHA team.

## 3. First-principles barrier probability, common-cause $\beta$-factor and LOPA arithmetic

### 3.1 Independent-barrier complement versus common-cause $\beta$-factor coupling

A bow-tie diagram anchors a defined loss-of-containment or runaway top event between preventive barriers (left side) and mitigating barriers (right side). Each barrier requires a clear safety function, named owner, verification test basis and degradation mode. Under a strictly **stipulated independent** two-barrier model with demand failure probabilities $p_1$ and $p_2$, the probability that both succeed is $(1 - p_1)(1 - p_2)$, so the probability that **at least one barrier fails** is:

$$P(\text{at least one fails}) = 1 - (1 - p_1)(1 - p_2) = p_1 + p_2 - p_1 p_2,$$

whereas the probability that **both fail simultaneously** under independence is $P_{\text{ind}}(\text{both fail}) = p_1 p_2$. For synthetic inputs $p_1 = 0.10$ and $p_2 = 0.20$, $P(\text{at least one fails}) = 1 - (0.90)(0.80) = 0.28$.

In real process plants, nominally redundant barriers frequently share an impulse line, power rail, utility header, programmable logic chassis, software library, calibration procedure or overworked operator. To quantify common-cause coupling, reliability engineering decomposes each identical barrier's total failure-on-demand probability $p$ into a shared common-cause component $p_{\text{CCF}} = \beta p$ and a residual independent component $p_{\text{ind}} = (1 - \beta) p$, where $\beta \in [0, 1]$ is the **common-cause $\beta$-factor** (fraction of single-barrier failures attributable to shared root causes). Because the redundant pair fails if *either* the shared cause strikes *or* both independent channels fail simultaneously (mutually small overlap neglected in the standard linear $\beta$-factor approximation):

$$P_{\text{both fail}}(\beta) = \beta\, p + \big[(1 - \beta)\,p\big]^2.$$

Inspect the dramatic mathematical consequence on a synthetic pair with $p = 0.05$ and modest $\beta = 0.10$:

$$P_{\text{ind}} = (0.05)^2 = 0.0025, \qquad P_{\text{both}}(0.10) = (0.10)(0.05) + (0.90 \times 0.05)^2 = 0.005 + 0.002025 = 0.007025.$$

Even a $10\%$ common-cause fraction nearly **triples** joint failure probability ($2.81\times$ higher than the naive independent product), and as $p$ becomes smaller ($p \ll \beta$), the linear floor $\beta p$ completely overwhelms the quadratic independent term! This algebra demonstrates mathematically why barrier audits must hunt relentlessly for shared sensors, utilities, maintenance tasks and human actions before taking credit for redundancy.

### 3.2 LOPA multiplicative structure and strict non-approval boundaries

Layer of Protection Analysis (LOPA) organizes a single scenario's initiating event frequency $f_{\text{IE}}$ (events/yr), enabling condition probability $P_{\text{en}}$, conditional modifiers $P_{\text{cm}}$, and claimed independent protection layer probabilities of failure on demand $\text{PFD}_j$:

$$f_{\text{mitigated}} = f_{\text{IE}} \cdot P_{\text{en}} \cdot P_{\text{cm}} \cdot \prod_{j=1}^{k} \text{PFD}_j.$$

With synthetic inputs $f_{\text{IE}} = 0.20\text{ yr}^{-1}$, $P_{\text{en}} = P_{\text{cm}} = 1$, $\text{PFD}_1 = 0.10$ and $\text{PFD}_2 = 0.05$, the mitigated arithmetic frequency is $0.20 \times 0.10 \times 0.05 = 0.001\text{ yr}^{-1}$. **Hard governance boundary:** LOPA arithmetic cannot assign SIL, establish tolerable risk, prove initiating-frequency provenance, verify barrier independence or approve any IPL. Relief, containment and isolation fulfill separate functional roles—pressure limitation within containment, physical capture of releases, and inventory segmentation—and none can be assumed effective without scenario-specific engineering outside this package. No relief sizing, dispersion modeling or explosion design is supplied; missing relief, containment or isolation evidence forces **HOLD**.

## 4. Quantitative comparison: hazard tools, barrier coupling and safety limits

| Method / Model | Governing Expression | Fictional Example Output | Mathematical / Structural Blind Spot | Governance Boundary |
| --- | --- | --- | --- | --- |
| FMEA RPN | $S \times O \times D$ | $6 \times 4 \times 3 = 72$ | Non-probabilistic ordinal product; hides high-$S$ low-$O$ outliers | Local sorting aid only; never risk quantification |
| Independent complement | $1 - (1 - p_1)(1 - p_2)$ | $0.28$ ($p_1=0.10, p_2=0.20$) | Breaks whenever sensors, power, utilities or humans overlap | Stipulated algebra; does not qualify any IPL |
| Common-cause $\beta$-factor | $\beta p + [(1-\beta)p]^2$ | $0.007025$ vs $0.0025$ independent ($p=0.05, \beta=0.10$) | $\beta$ itself is uncertain; linear floor $\beta p$ caps redundancy gain | Exposes shared-cause optimism; not SIL proof |
| LOPA product | $f_{\text{IE}} \prod \text{PFD}_j$ | $0.001\text{ yr}^{-1}$ ($0.20 \times 0.10 \times 0.05$) | Double-counting BPCS as both initiating cause and IPL; unverified PFD | Cannot assign SIL, tolerable risk or IPL approval |
| Relief / Containment / Isolation | Scenario-specific mass-energy & mechanical codes | Qualitative role mapping only | Two-phase venting, blocked-outlet, backpressure & human delay omitted | Missing evidence $\to$ **HOLD**; no sizing supplied |

## 5. Human factors, MOC, PSSR and incident learning

Human-factors audits evaluate display salience, alarm load, diagnosis time under stress, procedure usability, maintenance access and organizational incentives. An administrative procedure demanding rapid diagnosis during an alarm flood degrades under fatigue, staffing pressure and normalization of deviance; written instructions without verified rehearsal are weak barriers.

Management of change (MOC) tracks downstream safety impacts of every proposed change—including minor seal substitutions, sensor range edits, logic changes or altered acceptance criteria. Pre-startup safety review (PSSR) verifies closed equipment, procedure, training, PHA and MOC evidence before hazardous introduction; synthetic checklists here flag gaps but grant no PSSR authorization. Incident learning treats near misses and weak signals as early barrier-degradation evidence, rejects "human error" as a terminal root cause and reopens prior reviews when systemic modes recur.

Four failure modes undermine safety reviews: (1) adding active layers before inherent hazard reduction; (2) misreading RPN as probability or LOPA products as SIL/tolerable-risk approval; (3) crediting shared-component or shared-operator barriers as independent ($\beta = 0$); and (4) closing MOC, PSSR or incident actions without verified effectiveness. Missing hazard, compatibility, inspection, safety or acceptance evidence is always unresolved, never zero or pass, and holds G4 open.

## Scope and sources

OSHA 1910.119 and the existing lab-safety source are official link-only references. MIT 10.490 Fall 2006 and 10.491 Spring 2006 provide link-only design/safety/project comparators. No regulation text, HAZOP worksheet, incident detail, standard table or procedure is imported. The PFD, frequencies, probabilities and rankings are synthetic and fictional; arithmetic does not demonstrate safety or authorize operation.
