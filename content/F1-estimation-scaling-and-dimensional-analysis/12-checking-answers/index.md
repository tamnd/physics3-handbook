---
title: Checking answers
---

::: figure fig:san-opening {fig=f1-12-opening width=1 interactive=san-mco-path}
The height of the lowest point of the path of the Mars Climate Orbiter above Mars, as the navigators predicted it and as the board of inquiry found it afterward. The bar of the prediction of one week before gives its range. Below the dashed line at 80 km the orbiter could not survive. From the report of the board [@mcomib1999].
:::

On 23 September 1999 the Mars Climate Orbiter fired its engine to go into orbit around Mars. It passed behind the planet and was never heard from again. Two weeks before, the navigators had planned its path to pass 226 km above the surface at its lowest point. The orbiter could survive down to 80 km. In the last week the predictions fell, to between 150 and 170 km and then, one hour before the burn, to 110 km, as @fig:san-opening shows. After the loss, the board of inquiry found that the orbiter had passed only 57 km above Mars. The cause was a file of the ground software. It gave the impulse of the small thruster firings in pound-force seconds, and the program that read it took the numbers as newton seconds [@mcomib1999]. Each impulse was too small by the factor 4.45.

The software had run for months, and its numbers looked reasonable. No step of the calculation was wrong by itself. The error sat between two steps, where a number lost its unit. A second story of 2011 went the other way. An experiment found neutrinos that arrived faster than light, and the error was in the hardware, not in the units. In both stories the result could have been caught by a check. How do you catch a wrong result before it costs a spacecraft or a claim?

This chapter gathers the checks that the volume has used and makes them a habit. The unit check comes from Chapter 3, the order of magnitude from Chapter 2, and the estimates from Chapters 1 and 11. The limits of a formula come from Math 3.0, in math3:N1.

## Goals

After this chapter you can:

- carry units through every step, convert at the start, and check the unit of every result;
- check a formula by its limiting and special cases, its symmetry and its sign;
- check the size of a result against an estimate, and say how surprised to be when they differ;
- use the neutrinos of SN 1987A to bound the speed of neutrinos, and compare the bound with the claim of 2011.

## Are you ready?

This chapter uses units and their conversion, the dimensions of a formula and the order of magnitude of a number. Try the questions. If an answer is wrong, read @sec:dim-si and @sec:oom-powers-of-ten again.

::: check chk:san-ready
1. A pound is 0.4536 kg. Find the mass in kilograms of 150 lb.
2. Find the dimension of $v^{2}/g$, where $v$ is a speed and $g$ an acceleration.
3. Light goes 730 km. Find the time it takes, to two figures.
:::

## Predict

A projectile leaves the ground at the speed $v$ and the angle $\theta$ above the level. A student finds the range $R = v^{2}\sin\theta/g$. Without any algebra, can you tell that the formula is wrong? @sec:san-limits gives the answer.
