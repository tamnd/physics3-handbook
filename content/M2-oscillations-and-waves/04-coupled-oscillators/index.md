---
title: Two coupled oscillators
---

::: figure fig:cpl-opening {fig=m2-04-opening width=1}
Two equal pendulums hang from one slack string between two chairs. Pendulum 1 starts with a swing, and pendulum 2 starts at rest. Under each pendulum its swing is drawn with time going down, as a trail of sand from a leaking bob on a moving floor would show it, for one beat period. Compare the widths of the two trails at the same time.
:::

Tie a string loosely between two chairs, and hang two bottles of water from it on threads of the same length. Pull one bottle aside and let it go. At first it swings and the other bottle hangs still. Then the second bottle starts to swing, a little more on each swing, while the swing of the first bottle becomes smaller. After about a minute the first bottle stands almost still and the second one swings fully. Then the motion goes back. The energy passes from one bottle to the other and back, again and again, until friction stops both.

Nothing in the string decides when the energy goes back. Each bottle obeys Newton's second law at each instant, and the string only pulls on each bottle a little. So the question of the chapter is this: why does energy pass back and forth between two pendulums tied by a string?

The answer has two parts. First, the two bottles have two special motions, the normal modes, in which both bottles swing with one frequency and nothing changes from swing to swing. Second, every other motion is a sum of the two modes. The modes have slightly different frequencies, so they go in and out of step, and the energy moves with them. The same idea gives the stretch frequencies of a molecule and the slow beats that a musician hears when two strings are almost in tune. It is also the method of the next chapters, where the number of masses grows and the modes become waves. Volume M3 Analytical Mechanics treats small oscillations in many dimensions from the energies of a system. This chapter needs only Newton's law and matrices of size $2 \times 2$.

## Goals

After this chapter you can:

- write the equations of two coupled oscillators, and find the normal modes by symmetry, by a change of coordinates and as an eigenvalue problem;
- write any motion as a sum of the two modes, and explain beats and the transfer of energy;
- compute the beat period from the two mode frequencies, and the strength of the coupling from the beat period;
- recognise coupled oscillators in molecules, in tuned circuits and in the strings of a guitar;
- measure the beat period of two coupled pendulums against the coupling.

## Are you ready?

::: check chk:cpl-ready
1. A mass of \qty{0.20}{kg} hangs on a spring with $k = \qty{20}{N/m}$. Find its angular frequency and its period. M1 Chapter 4 gives @eq:oscillator-omega.
2. Find the angular frequency of a pendulum of length \qty{0.50}{m} for small angles. M1 Chapter 6 gives the method.
3. Find the eigenvalues and the eigenvectors of the matrix with the rows $(3, 1)$ and $(1, 3)$.
4. Write $\cos\alpha + \cos\beta$ as a product of two cosines.
:::

The answers are in the solutions at the end of the chapter.

## Predict

::: figure fig:cpl-predict {fig=m2-04-predict width=0.8}
Two equal bottles on equal threads hang from one slack string. Bottle 1 is pulled aside, and bottle 2 hangs at rest.
:::

In @fig:cpl-predict you let bottle 1 go. Write down your answers before you read on. (a) What does bottle 2 do in the next minute? (b) Does bottle 1 swing with one period all the time? (c) You stop the bottles, pull both aside by the same distance to the same side, and let them go together. What happens now? @sec:cpl-beats answers these questions in @ex:cpl-predict.
