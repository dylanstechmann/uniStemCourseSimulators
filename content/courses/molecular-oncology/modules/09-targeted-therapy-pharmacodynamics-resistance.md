# Targeted Therapy, Pharmacodynamics & Resistance

## Learning aims

Targeted therapies inhibit a molecule that a tumor depends on. The initial response can be dramatic, but resistance is common. This module quantifies three linked ideas: fractional target inhibition as a function of drug exposure, the time for a resistant subclone to expand under a growth advantage, and the probability that one cell carries two independent resistance mechanisms. It then connects those calculations to therapeutic index and combination design.

## Occupancy, effect, and the therapeutic window

A drug must engage its target at a concentration that is achievable and tolerable. The Hill equation describes fractional occupancy or inhibition as a function of concentration:

$$
f = \frac{C^n}{K^n + C^n},
$$

where $C$ is the free drug concentration, $K$ is the half-maximal concentration, and $n$ is the Hill coefficient. The same form is used for receptor occupancy and for downstream effect, but occupancy and effect are not the same thing. A drug can occupy its target without producing cell death, and a cell can die without complete target inhibition.

The **therapeutic index** is the ratio of a toxic exposure to an effective exposure. A narrow index means that the concentrations producing benefit and toxicity overlap, leaving little room for error. The index is a population summary, not a guarantee for any individual, and it depends on dosing schedule, metabolism, and off-target effects.

Resistance can arise before treatment. A tumor of a billion cells can contain rare subclones with pre-existing resistance mechanisms, and therapy selects them. Resistance can also be acquired through new mutations, amplification of the target, activation of a bypass pathway, or changes in drug efflux or metabolism. The distinction matters because pre-existing resistance requires combination therapy from the start, whereas acquired resistance may be addressed by switching or adding an agent.

## Derivation: inhibition, outgrowth, and combination probability

For $C = 300$ nanomolar, $K = 100$ nanomolar, and $n = 2$, the inhibited fraction is

$$
f = \frac{300^2}{100^2 + 300^2} = \frac{90000}{10000 + 90000} = 0.90,
$$

or 90.0 percent. At $C = 200$ nanomolar the fraction is 80.0 percent, and at $C = 50$ nanomolar it is 20.0 percent. The steepness depends on $n$: a higher Hill coefficient produces a sharper transition between low and high inhibition.

For a resistant subclone with starting frequency $f_0$, target frequency $f_1$, and per-day growth advantage $s$, exponential growth gives

$$
f_1 = f_0 e^{s t} \quad\Longrightarrow\quad t = \frac{\ln(f_1/f_0)}{s}.
$$

With $f_0 = 0.001$, $f_1 = 0.10$, and $s = 0.05$ per day, the time is $\ln(100)/0.05 = 92.10$ days. The model assumes that the advantage is constant and that the sensitive population does not compete for the same resources; both assumptions can change the estimate.

If two independent resistance events each occur with probability $p$, the probability that one cell carries both is $p^2$. With $p = 0.001$, the joint probability is $0.001 \times 0.001 = 0.000001$. The independence assumption is strong: events in the same pathway may be redundant, and events in different pathways may be synergistic. The calculation is a design heuristic, not a clinical guarantee.

## Fully worked example

A synthetic inhibitor reaches 300 nanomolar with a half-maximal concentration of 100 nanomolar and a Hill coefficient of 2, giving 90.0 percent inhibition. If the achievable exposure is only 200 nanomolar, inhibition falls to 80.0 percent; if it is 50 nanomolar, inhibition falls to 20.0 percent. A tumor that needs more than 80 percent inhibition to arrest growth therefore has a narrow effective window.

A resistant subclone rises from 0.001 to 0.10 at a 0.05 per day advantage in 92.10 days. If the advantage is 0.10 per day, the time falls to 46.05 days; if it is 0.02 per day, the time rises to 230.3 days. The time scales inversely with the advantage, so a small change in fitness has a large effect on the observed time to relapse.

Two independent events at 0.001 each give a joint probability of 0.000001. If a combination of two drugs reduces each single-event probability to 0.0001, the joint probability falls to 0.00000001. The arithmetic is the rationale for independent combinations, but only if the mechanisms are truly independent and the drugs are tolerated together.

## Model limits and scope

The Hill model assumes a single binding site or a simple cooperative response and a constant free concentration. In reality, protein binding, metabolism, and efflux change the free concentration, and downstream signaling can saturate or adapt. The outgrowth model assumes a constant advantage and no density dependence. The combination probability assumes independence and ignores cross-resistance.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No drug regimen, dose, or clinical resistance test is included.
