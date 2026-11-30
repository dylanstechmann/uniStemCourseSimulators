# Recurring operating energy versus one-time construction energy

**Status:** Original lesson in partial version 0.5.0; unreviewed and formative-only. Every quantity below is synthetic. This is not an embodied-energy assessment, a construction plan, a sustainability assessment or a life-support design.

## Learning objectives

1. Distinguish recurring operating energy loads from one-time construction energy in a declared synthetic support cycle.
2. Compute campaign totals, construction break-even days and amortized daily construction shares from declared synthetic quantities.
3. Evaluate operating-versus-construction comparisons descriptively without claiming sustainability, embodied-energy certification or construction approval.

## Two different kinds of energy

A habitat or agricultural support system consumes energy in two distinct ways. **Recurring operating energy** is the load that keeps the system running: lighting, pumping, climate control, sensors and controls. It is usually quoted as a rate, such as kilowatt-hours per day, and it accumulates for as long as the system operates. **One-time construction energy** is the energy attributed to building the system in the first place: materials, fabrication, transport and assembly. It is quoted as a single total, not a daily rate.

The two kinds are not interchangeable. Adding a construction total to a daily load without declaring a horizon mixes unlike quantities. A construction total does not recur; a daily load does not stop after the build. Keeping them separate is the first reporting rule of this lesson.

## A declared synthetic support cycle

The exercise uses one synthetic support cycle, D01, described in this lesson rather than in a distributed file. D01 is a dry-yard agricultural support cycle with a declared recurring operating load of **2.4 kWh per day** and a declared one-time construction energy ledger of **36 kWh**. Both numbers are invented teaching quantities, not measurements from any real site or project.

The declared arithmetic is:

> campaign total = construction energy + operating days × daily operating load.

> break-even days = construction energy / daily operating load.

> amortized construction share = construction energy / declared review window in days.

## Worked example: campaign total and break-even

For a 15-day campaign, the total energy attributed to the cycle is 36 + 15 × 2.4 = **72 kWh**. Of that total, 36 kWh is one-time construction energy and 36 kWh is recurring operating energy.

Recurring operation alone equals the one-time construction energy after 36 / 2.4 = **15 days**. This is the break-even horizon of the declared ledger: before day 15, the construction total dominates; after day 15, recurring operating energy dominates. The horizon is a property of the declared numbers and the declared window, not a discovery about real construction or real operation.

Spreading the construction energy over a declared 30-day review window gives 36 / 30 = **1.2 kWh per day** as an amortized construction share. A different declared window gives a different share. The amortized share is an accounting convention for comparison; it is not a physical load, and it does not mean the construction energy recurs every day.

## Why the comparison can mislead

An amortized construction share depends entirely on the window chosen. Quoting 1.2 kWh per day without the 30-day window hides that choice. Quoting only the 36 kWh construction total hides the recurring load. Quoting only the 2.4 kWh daily load hides the one-time investment. Any of these alone is an incomplete summary.

The comparison also says nothing about where the energy comes from, what it costs, how long the system actually lasts, or whether the construction and operating estimates are correct. Real embodied-energy accounting would need material inventories, process energy data, transport distances, service-life assumptions and uncertainty bounds. None of that is supplied here, and the boundary matters more than the arithmetic.

## Reporting practices

Report recurring operating loads as rates with their time base, and one-time construction energy as a total with its scope. State the declared horizon whenever the two are compared. Do not pool construction energy into a daily rate without stating the window, and do not describe a break-even horizon as a sustainability or payback conclusion. Descriptive statements such as "the declared construction energy equals 15 days of declared operation" are appropriate; claims about real projects are not. Linked campaigns reuse the same arithmetic template and are not independent replicates; report each campaign descriptively.

## Link-only context

The owner's [open-construction-equipment](https://github.com/dylanstechmann/open-construction-equipment) repository is a personal hobby and learning project linked only for construction-system context. No code, calculation, drawing, parameter, work instruction or validation claim is imported or endorsed, and no number in this lesson comes from it. The [MIT OCW 1.040 Project Management, Spring 2004](https://ocw.mit.edu/courses/1-040-project-management-spring-2004/pages/syllabus/) comparator covers planning and control topics at a broader level and is likewise link-only.

## Cross-checks with the sustainability lesson

The [closed-loop sustainability and resource-reserve lesson](07-closed-loop-sustainability-and-resource-reserves.md) reports coupled reserves per scenario and explains why passing ledgers are not sustainability evidence ([agriculture-construction-habitats-10](#/course/agriculture-construction-habitats/lesson/agriculture-construction-habitats-10)). The same discipline applies here: the campaign total, break-even horizon and amortized share are declared bookkeeping quantities reported descriptively, not independent evidence about any real system.
