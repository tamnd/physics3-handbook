---
title: "Lab: a pulley block by virtual work"
---

@ex:cns-pulley-block found the pull on a pulley block from one virtual displacement: $F = mg/n$ for $n$ strands. It took the pulleys to be smooth, so that the cord is an ideal constraint. Real pulleys turn on axles with friction, and the cord bends round them. In this lab you lift a bottle of water with one, two and four strands, read the pull on a luggage scale and measure how far your hand and the bottle move. Then you see how close a real block comes to the ideal, and how to read the ideal from it. @fig:cns-lab-setup shows the set-up.

::: figure fig:cns-lab-setup {fig=m3-01-lab-setup width=1}
The set-up with $n = 1$, 2 and 4 strands. The upper pulley hangs from a hook, and the cord runs from it to a luggage scale in your hand. The bottle hangs from the lower pulley, or from the cord when $n = 1$. A tape measure beside the cord gives the distances that the hand and the bottle move.
:::

## Why up and down

When you lift, friction in each pulley acts against the motion, and you must pull harder than $mg/n$. When you lower the bottle slowly, friction again acts against the motion, and now it helps you hold the bottle. So the pull is larger than the ideal on the way up and smaller on the way down. If the friction is the same both ways, the mean of the two pulls is close to $mg/n$. At a slow, even speed the bottle hardly accelerates, so each reading is a balance, the case of @eq:cns-virtual-work.

::: lab lab:cns-pulley-block (A pulley block by virtual work) {kind=home kit=extras}
*Goal.* Measure the pull that lifts and lowers a bottle with one, two and four strands, and the distances that the hand and the bottle move. Compare the mean pull with $mg/n$, and the ratio of the distances with $n$.

*Kit.* A luggage scale that reads to \qty{10}{g}. Two small double pulleys, of the kind sold for blinds or for washing lines. About \qty{4}{m} of smooth cord. A bottle of \qty{1.5}{L} filled with water, in a bag with a handle. A tape measure and a strip of tape. A strong hook or a bar above a doorway, about \qty{2}{m} above the floor. A soft mat or a cushion.

*Steps.*

1. Weigh the bottle in its bag on the luggage scale, held still. Call the reading $m$.
2. For $n = 1$, hang one pulley from the hook. Tie the bag to the cord, pass the cord over the pulley and hook the scale to the free end. Rest the bottle on the mat.
3. Pull down slowly and evenly, so that the bottle rises at a steady speed. Read the scale while the bottle moves. Repeat three times and take the mean.
4. Lower the bottle the same way, and read the scale while it moves down. Repeat three times.
5. Mark the cord at the scale with tape. Pull the mark down by \qty{40}{cm}, and measure how far the bottle rises.
6. For $n = 2$, hang the bag from the second pulley. Tie the cord to the upper pulley, lead it down round the lower pulley, up over the upper one and down to the scale. Repeat steps 3 to 5.
7. For $n = 4$, lead the cord round both sheaves of each pulley, so that four strands hold the lower one. Repeat steps 3 to 5.

::: safety
Check that the hook holds more than twice the weight of the bottle before the first run. Keep the bottle over the mat and never more than \qty{0.5}{m} above it. Keep your feet and face out from under it. Tie the cord with knots that hold, and check them before each run.
:::
:::

## The readings

*Simulated readings.* The numbers in the table are simulated readings, not a measurement. They come from a model in which each pulley passes on 95 percent of the tension when the cord moves, rounded to the \qty{10}{g} of the scale. Make your own run and use your own numbers.

The bottle in its bag has $m = \qty{1.55}{kg}$. The scale shows the pull as a mass, so the ideal reading is $m/n$.

| $n$ | up (kg) | down (kg) | mean (kg) | ideal $m/n$ (kg) | bottle rises (cm) |
| --- | --- | --- | --- | --- | --- |
| 1 | 1.63 | 1.47 | 1.55 | 1.55 | 40 |
| 2 | 0.84 | 0.72 | 0.78 | 0.775 | 20 |
| 4 | 0.44 | 0.34 | 0.39 | 0.3875 | 10 |

For a pull of \qty{40}{cm} the bottle rises by 40, 20 and \qty{10}{cm}, so it rises by $1/n$ of the distance of the hand. That is the virtual displacement of @ex:cns-pulley-block, now real. The mean pull agrees with $m/n$ to within \qty{10}{g}, the resolution of the scale. @fig:cns-lab-readings plots the readings.

::: figure fig:cns-lab-readings {fig=m3-01-lab-readings width=0.75}
Simulated readings, not a measurement. The reading of the scale against the number of strands, while lifting (up) and while lowering (down), with the ideal $m/n$ as a curve. The mean of the two readings lies on the curve. The gap between them, as a fraction of the ideal, grows with the number of strands.
:::

## A model of the friction

A simple model gives the size of the friction. Say that each pulley passes on the fraction $\eta$ of the tension when the cord moves over it. On the way up, the tension falls by the factor $\eta$ at each pulley from the hand to the fixed end, and the $n$ strands that hold the bottle carry $\eta F, \eta^2 F, \ldots, \eta^n F$. On the way down it rises by $1/\eta$ instead. The balance of the lower block gives

$$
F_\uparrow = \frac{mg}{\eta + \eta^2 + \cdots + \eta^n} , \qquad F_\downarrow = \frac{mg}{\eta^{-1} + \eta^{-2} + \cdots + \eta^{-n}} .
$$ {#eq:cns-block-pull}

With $\eta = 1$ both are $mg/n$. The [efficiency]{.idx} of the block on the way up is the work done on the bottle over the work done by the hand, $(mg\,\delta s/n)/(F_\uparrow\,\delta s)$. For $n = 4$ the readings give $0.3875/0.44 = 0.88$. The hand does \qty{1.73}{J} in a pull of \qty{40}{cm}, and the bottle gains \qty{1.52}{J}; the rest warms the axles.

The friction forces of the axles are not ideal constraints. Their virtual work is not zero, so they enter @eq:cns-virtual-work as applied forces, and @eq:cns-block-pull is the result. The mean of the two pulls removes them, to first order in $1 - \eta$.

## The uncertainty

The scale reads to \qty{10}{g}, and the reading shakes as the cord moves, by about \qty{20}{g} on a cheap scale. The mean of three runs brings this down to about \qty{10}{g}. For $n = 4$ that is 3 percent of the pull, so the four-strand test is the hardest. The speed matters too. A jerk accelerates the bottle and adds $ma/n$ to the reading, so pull as slowly and evenly as you can. The distances are good to about \qty{0.5}{cm} in \qty{40}{cm}.

::: check chk:cns-lab
1. With $n = 4$ the scale reads \qty{0.44}{kg} going up and \qty{0.34}{kg} going down. Why is the mean a better estimate of $m/n$ than either reading?
2. For $n = 2$, find $\eta$ from the reading going up with @eq:cns-block-pull.
3. A friend lowers the bottle fast and reads \qty{0.30}{kg} with $n = 4$. What went wrong?
:::
