---
title: Maxwell relations
---

::: figure fig:mxr-opening {fig=t1-11-opening width=1}
A wide rubber band, drawn. (a) At rest, at the temperature of the room. (b) Stretched fast to four times its length, with the colours of a thermal camera. The model of @sec:mxr-rubber puts the band about \qty{1.6}{K} above the room.
:::

Take a wide rubber band, stretch it fast and touch it to your lips. It is warm. Hold it stretched for half a minute, let it go back fast and touch it again. Now it is cool (@fig:mxr-opening). Nothing rubbed against the band, so friction did not warm it. Where did the warmth come from, and where did it go?

The answer comes from an unexpected place: the rules of partial derivatives. A function of two variables has two slopes, and the slope of one along the other variable equals the slope of the other along the first. Applied to the energies of Chapter 10, this simple fact gives four equations, the Maxwell relations. Each ties a change of entropy to a change of pressure, volume or temperature. The entropy cannot be read on any meter, while the others can. So the relations find the entropy from measurements on a bench.

The chapter starts with the partial derivatives themselves, and with the question of what is held fixed. Then it derives the four relations and puts them to work on water and on copper. Last comes the rubber band, whose tension is mostly a matter of entropy, and a lab in which you feel and measure it.

The chapter uses the fundamental equation @eq:ent-fundamental, the entropy of an ideal gas from @sec:ent-changes and the two heat capacities of @sec:cal-cp-cv. It also uses the Helmholtz and the Gibbs energies of @sec:fre-helmholtz and @sec:fre-gibbs, with their changes and their square.

## Goals

After this chapter you can:

- read a partial derivative of thermodynamics with the variable that it holds, and use the reciprocal and the cyclic rules;
- derive the four Maxwell relations from the equality of mixed second derivatives, and recall them with the square;
- find the change of entropy with pressure from the expansion of a body, and $C_p - C_V$ from its expansion and its compressibility;
- explain why a rubber band warms when stretched and pulls harder when warm;
- measure the warming of a band and its shortening when heated.

## Are you ready?

Try these questions first. If an answer is wrong, read @sec:ent-changes, @sec:cal-cp-cv, @sec:fre-helmholtz or @sec:fre-gibbs again.

::: check chk:mxr-ready
1. For $z = x^2y^3$, find the slope of $z$ along $x$ at a fixed $y$, and along $y$ at a fixed $x$.
2. Write the change $\mathrm{d}U$ of a gas in terms of $\mathrm{d}S$ and $\mathrm{d}V$.
3. One mole of an ideal gas doubles its volume at a fixed temperature. Find the change of its entropy.
4. Find $C_p - C_V$ for two moles of an ideal gas.
5. Write the changes $\mathrm{d}F$ and $\mathrm{d}G$, and say which two variables belong to each.
:::

## Predict

Before you read on, look at @fig:mxr-predict. A wide rubber band hangs from a hook and holds a bottle of water of \qty{1}{kg}. You blow hot air from a hair dryer on the band. Will the bottle sink, stay where it is or rise? Write down your guess and a reason. @sec:mxr-rubber gives the answer.

::: figure fig:mxr-predict {fig=t1-11-predict width=0.7}
A rubber band hangs from a hook and holds a bottle of water of \qty{1}{kg}. A hair dryer blows warm air on the band. A ruler stands beside the bottle.
:::
