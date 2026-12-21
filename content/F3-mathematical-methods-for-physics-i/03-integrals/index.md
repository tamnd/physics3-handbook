---
title: Integrals
---

::: figure fig:itg-opening {fig=f3-03-opening width=1}
(a) A rubber band hangs from a hook, and a bottle of water stretches it by $x$. (b) The force on the band against its stretch, measured with bottles of known mass. The force grows as the band stretches, and the shaded area under the curve is the work done on the band.
:::

Hang a rubber band from a hook and pull its lower end down. At first the band stretches with little effort. Then the pull that you need grows, and near the end of the stretch each extra centimetre takes a large force. How much work did you do on the band? School physics gives the work as force times distance. But which force? The force at the start is zero, the force at the end is the largest, and neither one times the stretch gives the work.

Cut the stretch into many small steps instead, as in @fig:itg-opening b. Over one small step the force hardly changes, so the work of that step is the force times the step, to a good approximation. Add the works of all the steps, and you have the total. Make the steps smaller, and the sum tends to one number: the area under the curve of the force against the stretch. This number is the integral of the force over the stretch. For the band of the figure it is about \qty{1.7}{J}, and the lab of this chapter, @lab:itg-rubber-band, measures it.

The same idea gives many totals of physics. The mass of a rod whose density changes along it is a sum of small masses. The charge on a wire, the work to lift a payload out of the field of the Earth, the chance that a measurement falls far from its mean and the mass of the air above your head are all integrals. The chapter shows how to cut each total into small pieces, how to write one piece, the element of the integral, and how to compute the sum. It then gives the methods that turn an integral into a formula: substitution, integration by parts and a table. Some integrals run to infinity, and some have no formula at all. For these the chapter gives the Gaussian integral, which a whole branch of statistics rests on, and three rules that a computer uses on any integral, including one of measured data.

Math 3.0 gives the proofs. The integral as a limit of sums is in math3:N1, Chapter 10, the fundamental theorem in Chapter 11, the methods in Chapter 12 and the rules of numerical integration in Chapter 13. The normal distribution is in math3:P1. Here each integral starts from a physical total and ends with a number that you can check. In the lab, you hang bottles of water on a rubber band, measure the stretch on the way up and on the way down, and find the work in and the work out from your readings, with no formula for the force.

## Goals

After this chapter you can:

- write a physical total, as a work, a mass, a charge or a probability, as the limit of a sum of small pieces, and set up its integral with the element and the limits;
- use substitution, integration by parts and a table of integrals, and check each result by its derivative and by its units;
- compute an improper integral and say when it is finite, as for the work to escape the Earth and the field of a long charged wire;
- use the Gaussian integral for the normal distribution and for the speeds of the molecules of a gas;
- integrate a table of numbers by the trapezoid rule and by Simpson's rule, and estimate the error from the step;
- measure the force-stretch curve of a rubber band and compute its work by the trapezoid rule, with an uncertainty.

## Are you ready?

This chapter uses the derivatives of the elementary functions, from Chapter 2 and from school calculus, and the ideas of work, density and the spring from school physics (S15). Try the questions. If an answer is wrong, read the part of Chapter 2 or of S15 that the question names.

::: check chk:itg-ready
1. Find the derivatives of $x^3$, $\sin 2x$, $e^{-3x}$ and $\ln x$. (Chapter 2, derivatives)
2. A triangle has a base of \qty{0.10}{m} and a height of \qty{20}{N}. Find its area, and give the unit of the area. (school geometry)
3. A force of \qty{12}{N} pushes a box \qty{0.50}{m} along its direction of motion. Find the work done on the box. (S15, work)
4. A spring with $k = \qty{200}{N/m}$ is stretched by \qty{5.0}{cm}. Find the force of the spring. (S15, the spring)
5. A uniform rod of length \qty{0.50}{m} has a mass of \qty{2.0}{kg}. Find its mass per unit length, and the position of its centre of mass. (S15, the centre of mass)
:::

## Predict

::: figure fig:itg-predict {fig=f3-03-predict width=0.8}
Three force laws stretch three bands by \qty{0.10}{m}. Each force starts at zero and ends at \qty{20}{N}: (A) the force grows fast at first, (B) the force grows in proportion to the stretch, (C) the force grows slowly at first.
:::

Before you read on, write down your answers to these questions about @fig:itg-predict. Which of the three stretches takes the most work, and which the least? A student says that each stretch takes $(\qty{20}{N})(\qty{0.10}{m}) = \qty{2.0}{J}$, because the force reaches \qty{20}{N}. Is the student right for any of the three? @sec:itg-sums gives the answers, and @exr:itg-predict-check asks you to compute them.
