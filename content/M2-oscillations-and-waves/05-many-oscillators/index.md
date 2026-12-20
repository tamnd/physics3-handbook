---
title: Many coupled oscillators
---

::: figure fig:chn-opening {fig=m2-05-opening width=1}
Five nuts tied at equal spacing on a stretched elastic cord, in a long exposure while the cord shakes in its third mode. Each nut draws a vertical blur, and the blurs follow a sine curve that crosses the cord at two points between the ends. The nuts 2 and 4 stay almost at rest.
:::

Tie five nuts on an elastic cord, a hand width apart, and stretch the cord between two chairs. Shake one end gently up and down, and slowly raise the frequency. At most frequencies the nuts move a little and in no clear pattern. At five frequencies the cord takes a steady shape and the nuts swing widely. First all the nuts move together in one arch, then the cord swings in two halves, then in three parts, as in @fig:chn-opening, and so on up to five. Above the fifth frequency the cord hardly moves, however hard you shake it.

Chapter 4 found two modes for two coupled oscillators. Five nuts give five modes, and a chain of $N$ masses gives $N$ modes. So the question of the chapter is this: what are the modes of a chain of $N$ masses?

The answer is short. The shape of each mode is a sine curve read at the masses, and the frequencies lie on one curve, the dispersion relation of the chain. This curve has a highest frequency, which is why the cord stops moving when you shake it too fast. Any motion of the chain is a sum of its modes. The same chain describes the atoms of a crystal, a row of coupled pendulums, and a string, which is a chain whose masses are too close to see. Chapter 6 takes that last step (@sec:weq-continuum). This chapter treats only chains in one line. M3 Analytical Mechanics treats small oscillations of any system in many dimensions.

## Goals

After this chapter you can:

- write the equations of a chain of $N$ masses with the stiffness matrix, and find its modes with a computer;
- guess the modes of a chain with fixed ends as sine vectors, prove the guess, and derive the normal frequencies $\omega_n$;
- read the dispersion relation of the chain, its cut-off frequency and the meaning of the wave number;
- write any motion of the chain as a sum of modes, with the orthogonality of the sine vectors;
- measure the modes of a beaded string and compare them with the prediction.

## Are you ready?

::: check chk:chn-ready
1. Two blocks of mass $m$ are joined to each other and to two walls by three springs of constant $k$. Find the two normal frequencies with @eq:cpl-mode-1 and @eq:cpl-mode-2.
2. Find the eigenvalues of the matrix with the rows $(2, -1)$ and $(-1, 2)$, and an eigenvector of each.
3. Write $\sin(\alpha + \beta) + \sin(\alpha - \beta)$ as a product.
4. A string with the tension \qty{6.0}{N} makes the small angle \qty{0.050}{rad} with the horizontal at one point. Find the vertical part of its pull there.
:::

The answers are in the solutions at the end of the chapter.

## Predict

::: figure fig:chn-predict {fig=m2-05-predict width=0.8}
Three equal beads on a stretched string between two fixed posts, with equal spacing. In (a) all three beads are pulled to the same side, with the middle bead furthest out. In (b) the outer beads are pulled to opposite sides and the middle bead stays on the line. In (c) the outer beads are pulled to one side and the middle bead to the other.
:::

The chain of @fig:chn-predict has three beads. Write down your answers before you read on. (a) How many modes does it have? (b) Which of the three starts (a), (b) and (c) are modes, if the sizes are right? (c) Put the three shapes in the order of their frequencies, lowest first. (d) Can a fourth shape, with the beads all on one side and equal, be a mode? @sec:chn-matrix answers these questions in @ex:chn-three.
