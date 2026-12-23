---
title: The equations of physics
---

Put a drop of food colouring into a glass of set gelatine and look at it after an hour, a day and three days (@fig:pde-opening). The blue cloud grows, but it does not grow at a steady speed. Its width after a day is about \qty{8.4}{mm}, and after three days only \qty{14.4}{mm}, not three times as much. The square of the width grows in proportion to the time. Why does the colour spread like this, when a pluck on a guitar string runs away at a fixed speed? And why do heat, ink, a string and the potential of a charge obey only three kinds of equation?

::: figure fig:pde-opening {fig=f4-06-opening width=1}
A drop of food colouring in set gelatine, which stops the flow of the liquid. (a) to (c) The drop in a glass \qty{70}{mm} wide after an hour, a day and three days, drawn to one scale. The shading is darker where there is more dye, each drop measured against its own centre, and the circle marks the width $\sigma$. (d) The square of the width against the time. The points lie on the line $\sigma^2 = \sigma_0^2 + 2Dt$, with $\sigma_0 = \qty{1.0}{mm}$ and $D = \qty{4.0e-10}{m^2/s}$, so the width grows as the square root of the time.
:::

Why care about one drop? The same rule spreads heat in a pan, sugar in tea and oxygen into a cell. It carries the cold of winter into the ground. In each case something is conserved, and it flows from where there is more of it to where there is less. These two facts give one equation, the diffusion equation. It has a first derivative in time and a second derivative in space, and its solutions spread and smooth out.

A string, a column of air and a drum skin obey a second rule. Their equation has a second derivative in time, because Newton's law gives an acceleration. Its solutions travel at a fixed speed and keep their shape. When nothing changes in time any more, both rules leave a third equation, Laplace's equation. It holds for the steady temperature of a wall, the potential of charges and the flow of water through sand. Three equations thus cover most of classical physics, and each one needs its own extra data, starts and edges, to pick out one answer.

The chapter first derives the diffusion equation from conservation and a flux law, and finds the square root in the opening (@sec:pde-diffusion). Newton's law on a piece of string gives the wave equation, whose solutions are two shapes that move apart (@sec:pde-wave). The steady states of both are solutions of Laplace's and Poisson's equations (@sec:pde-laplace). Each equation needs starting values, edge values or both, and an energy argument shows when they give one answer (@sec:pde-conditions). Any start then spreads as a sum of Gaussians, and the yearly wave of heat goes down into the ground, as five depths in Nebraska show (@sec:pde-spreading). On a grid each derivative becomes a difference, and the heat equation gets a largest stable time step (@sec:pde-grids). In the lab you photograph the drop of the opening for three days and fit its diffusivity (@sec:pde-dye-lab). The chapter ends with the common mistakes (@sec:pde-misconceptions).

Math 3.0 gives the proofs. The heat, wave and Laplace equations, the problems with one answer and finite differences are in math3:N9. Here each equation comes from a law of physics, and each solution ends with a number that you can check.

## Goals

After this chapter you can:

- derive the diffusion equation from conservation and a flux law, and the wave equation from Newton's law on a string;
- write the Laplace and Poisson equations of steady heat and of the potential;
- say which starting values and boundary conditions each equation needs, and use the energy argument to show that they give one answer;
- use the spreading Gaussian, the square root law of spreading and the thermal wave in the ground;
- put the equations on a grid, and find the stable time step of the explicit method;
- measure the spread of colour in gelatine and fit the diffusivity.

## Are you ready?

This chapter builds on five earlier tools. Partial derivatives come from F3, Chapter 5, and the divergence from F3, Chapter 6. The equation of continuity comes from F3, Chapter 8, and the flow of heat through a slab from T1, Chapter 5. The speed of a wave on a string comes from M2, Chapter 6. Try the questions. If an answer is wrong, read the part that the question names.

::: check chk:pde-ready
1. For $f(x, t) = x^2 e^{-3t}$, find $\partial f/\partial t$ and $\partial^2 f/\partial x^2$. (F3, Chapter 5, Scalar fields)
2. Find the divergence of $\mathbf{F} = (x^2, xy, 0)$ at the point $(1, 2, 0)$. (F3, Chapter 6, Sources and sinks)
3. In a wire the current density is $\mathbf{J} = (kx, 0, 0)$, with $k = \qty{3}{A/m^3}$. How fast does the density of charge change? (F3, Chapter 8, The equation of continuity)
4. A window of glass \qty{4.0}{mm} thick and \qty{1.0}{m^2} in area has \qty{20}{°C} on one face and \qty{10}{°C} on the other. Glass conducts \qty{0.80}{W/(m.K)}. What heat flow rate goes through it? (T1, Chapter 5, Conduction)
5. A rope with the mass per length \qty{0.25}{kg/m} is pulled with the tension \qty{100}{N}. How fast does a pulse run along it? (M2, Chapter 6, The wave equation of a string)
:::

## Predict

::: figure fig:pde-predict {fig=f4-06-predict width=1}
(a) A smooth bump at rest at the start. (b) Four shapes a little later, drawn in a shuffled order as 1 to 4. In 1 the bump has moved to the right. In 2 it has split into two halves that move apart. In 3 it is wider and lower in the same place, and in 4 it is narrower and taller.
:::

Before you read on, write down your answer to this question about @fig:pde-predict. The bump is first a hot spot on a long copper rod, and then a bump held still on a long string and released. Which later shape belongs to the rod, and which to the string? Does each of them keep the area under the bump? @exr:pde-predict-check answers both questions.
