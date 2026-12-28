---
title: Green's functions
---

Stretch an elastic cord between two posts and hang a small bag of coins on it. The cord does not bend into a curve. It bends into two straight lines that meet at the bag, a tent turned upside down. Hang a second bag, and the cord takes a new shape with a corner under each bag. That shape is the sum of the two tents, each drawn as if its bag were the only one (@fig:grn-opening). Why should one shape, the tent, hold the answer for two bags, or ten, or a load spread along the whole cord?

::: figure fig:grn-opening {fig=f4-11-opening width=1}
An elastic cord \qty{1.20}{m} long, stretched with the tension \qty{6.0}{N}, under bags of \qty{50}{g}, with the dips drawn ten times deeper than they are. (a) One bag at \qty{30}{cm}, a quarter of the way along: two straight pieces that meet at the bag, \qty{18.4}{mm} down. (b) Bags at \qty{30}{cm} and \qty{80}{cm} (accent): \qty{26.6}{mm} and \qty{30.0}{mm} down. The tent of each bag on its own (dashed) adds up to that shape at every point.
:::

The answer is that the cord is linear. For small dips the shape under two loads is the sum of the shapes under each, so the shape under any load is a sum of tents. The tent for a unit load at one point is the Green's function of the cord. The same idea gives the potential of any charge as a sum of $1/r$ terms, the swing of an oscillator under any force as a sum of rings, and, in the second half of the chapter, the spread of heat and the travel of a flash.

The chapter first finds the tent from the forces at the bag, and builds the shape under any load from it (@sec:grn-string). It then builds the Green's function of any linear equation of second order from two of its solutions and a jump, and shows that the response at one point to a load at another does not change when the two points swap (@sec:grn-construction). For an oscillator the same recipe, with both conditions set at the start, gives a response that never comes before its push (@sec:grn-oscillator). In space the Green's function of the Poisson equation is $1/(4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert)$, and near a grounded plane it needs an image (@sec:grn-poisson). A touch of heat spreads as the kernel of Chapter 6, switched on at the touch, while the sound of a pop stays on the edge of its light cone (@sec:grn-heat-wave). The modes of the cord give the tent again as a sum, and resonance as a pole of that sum (@sec:grn-modes). In the lab you find the tension of a cord from one dip, and test the tents, their sum and reciprocity against it (@sec:grn-cord-lab). The chapter ends with the common mistakes (@sec:grn-misconceptions).

Math 3.0 gives the proofs. Green's functions of ordinary equations are in math3:N4 and those of partial differential equations in math3:N9; the delta they rest on is in math3:N7. Here each Green's function ends in a dip, a temperature, a time or a force that you can measure.

## Goals

After this chapter you can:

- find the shape of a cord or a string under a point load, and build its shape under any load by superposition;
- construct the Green's function of a linear equation of second order with conditions at two ends, from two of its solutions and the jump in the slope, and use its symmetry as reciprocity;
- use the causal Green's function of the damped oscillator for a force of any shape;
- use $1/(4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert)$ for the Poisson equation, and an image charge for a grounded plane;
- write the heat kernel and the retarded Green's function of the wave equation, and say why a signal travels at the speed $c$;
- expand a Green's function in modes, and measure a cord under one load and two.

## Are you ready?

This chapter builds on five earlier tools. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:grn-ready
1. Find $\int_{-\infty}^{\infty}(x^2 + 1)\,\delta(x - 2)\,\mathrm{d}x$ and $\int_0^1 x\,\delta(x - 2)\,\mathrm{d}x$. (Chapter 4, Rules of the delta)
2. A mass of \qty{0.50}{kg} on a spring, with $\omega_0 = \qty{20}{rad/s}$ and no damping, gets the kick \qty{0.10}{N s} at rest. Find its motion after the kick and its largest swing. (Chapter 4, Impulse response)
3. Show that $\nabla^2(1/r) = 0$ for $r \ne 0$. What does @eq:dlt-laplacian add at $r = 0$? (Chapter 4, Point sources)
4. A string obeys the wave equation @eq:pde-wave. What equation does a shape that does not change in time obey? Which shapes solve it? (Chapter 6, Waves)
5. Put $u'' - m^2u = 0$ into the form @eq:stl-form, and name $p$ and $q$. Show that $\sinh mx$ and $\sinh m(L - x)$ both solve it. (Chapter 8, One form for many problems)
:::

## Predict

Before you read on, write down your answer to this question about @fig:grn-predict. One bag hangs on the cord at A, a quarter of the way along, and a ruler shows how far the middle B goes down. Now the bag moves to B, and the ruler is moved to A. Does A go down more than B did, less, or the same? @exr:grn-predict-check answers it with numbers.

::: figure fig:grn-predict {fig=f4-11-predict width=0.8}
The cord of @fig:grn-opening with the point A at a quarter of its length and the point B at its middle. (a) The bag hangs at A, and the dip at B is read. (b) The bag hangs at B, and the dip at A is read.
:::
