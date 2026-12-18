---
title: Work and energy
---

::: figure fig:coaster-opening {fig=m1-06-opening-coaster-v-vs-h width=1}
The top speed of large roller coasters against the height of their first drop. Each point is one coaster with a chain or cable lift [@rcdb2026]. The square of the speed grows in proportion to the height, and the points lie close to the line $v^2 = 2gh$, a little below it. The error bars, from the rounding of the published values, are smaller than the dots. This chapter derives the line and explains the gap.
:::

A chain pulls the car of a roller coaster to the top of the first hill. Then the chain lets go, and no engine pushes the car again. The car drops, climbs, turns over in a loop and runs through the hills that follow, and it comes back to the station with speed to spare. Where does the car keep its speed while it climbs? Why can a later hill never be higher than the first one?

@fig:coaster-opening gives a clue. For each large roller coaster it shows the height $h$ of the first drop and the top speed $v$ at the bottom of that drop. The coasters come from many makers and many countries, and the cars have many masses. Yet the points lie close to one straight line, $v^2 = 2gh$, and the mass of the car does not enter. The points lie a little below the line, never above it.

This chapter explains the line with one new quantity, energy. A force that pushes a body along its path does work on it, and the work changes a quantity of the body's motion, its kinetic energy. For some forces, such as gravity and the force of a spring, the work depends only on where the body starts and ends. Such a force stores the work as potential energy, and gives it back. The sum of the two kinds of energy then stays constant, and the height of the car fixes its speed. The gap below the line is the work of friction and of the air. It takes mechanical energy away and leaves it as internal energy of the track, the wheels and the air.

## Goals

After this chapter you can:

- compute the work of a constant force and of a force that changes along a path, as a line integral and as the area under a force-distance graph;
- derive the work-energy theorem from Newton's second law, and use it to find a speed or a braking distance;
- decide whether a force is conservative, find its potential energy, and get the force back from the potential energy;
- use the conservation of mechanical energy, and the energy balance $\Delta E = W_\text{nc}$ when friction acts, to predict a speed to within the uncertainty of its inputs;
- read the motion of a body from an energy diagram: the turning points, the equilibria, their stability and the frequency of small oscillations;
- compute the power of a force, and the power that a cyclist needs at a given speed.

## Are you ready?

This chapter uses the dot product, the chain rule and the line integral of Math 3.0, the forces of Chapter 4 and the systems of Chapter 5. Try the questions. If an answer is wrong, read again the place named after the question.

::: check chk:work-ready
1. Compute the dot product of $\mathbf{a} = (3, 4)$ and $\mathbf{b} = (2, -1)$, and the cosine of the angle between them. (math3:S23, Chapter 3)
2. The speed $v(t)$ of a body changes with time. Write the derivative of $v^2$ with respect to time. (math3:N1, Chapter 7, the chain rule)
3. A path $C$ goes from $(0, 0)$ to $(1, 1)$ along the line $y = x$. Compute $\int_C (y\,\mathrm{d}x + x\,\mathrm{d}y)$. (math3:N2, Chapter 12)
4. A block of mass \qty{2.0}{kg} slides on a floor with $\mu_k = 0.25$. What is the size of the friction force on it? (Chapter 4, kinetic friction)
5. A ball falls from rest through \qty{5.0}{m}. At school you found its speed at the end from the energy. What is it, with $g = \qty{9.81}{m/s^2}$? (S15, Chapter 3)
:::

## Predict

Two small blocks start at A with the same speed. One slides down a straight slope. The other slides down a curved track that dips lower and then comes back up to the same end point B, as @fig:predict-two-tracks shows. Neglect friction and the air.

::: figure fig:predict-two-tracks {fig=m1-06-predict-two-tracks width=0.8}
Two tracks from A to B. The upper one is straight; the lower one dips below it and climbs back to B.
:::

Before you read on, write down your answers. Which block reaches B first? Which block is faster at B? @sec:conservation-of-energy answers the second question in one line, and the first one in a paragraph.
