---
title: Potential and energy
---

::: figure fig:pot-opening {fig=e1-04-opening width=1}
A tray of salt water with two metal electrodes, joined to the terminals of a 9 V battery. The dashed curves join the points of the water at the same voltage, in steps of 1 V. The solid lines show the direction of the electric field. They cross each dashed curve at a right angle.
:::

Look at a battery. The small cell in a remote control says "1.5 V", and the box-shaped one says "9 V". The number is not the charge in the battery, and it is not the energy of the battery: a large cell and a small cell of the same kind carry the same number. Put the two wires of a 9 V battery into a tray of salt water. A voltmeter with one lead on the negative wire then finds a value between 0 and 9 V at each point of the water. The points with the same value lie on smooth curves, as in @fig:pot-opening.

The question of this chapter is: what does the "1.5 V" on a battery measure?

The answer is an energy per charge. In @sec:pot-work we find that the electric force of charges at rest is a conservative force, like gravity, so it has a potential energy. In @sec:pot-potential we divide that energy by the charge and get the electric potential, measured in volts. Then the "1.5 V" has a plain meaning, and the electronvolt, the unit of energy of atoms and nuclei, follows from it. In @sec:pot-equipotentials we draw maps of the potential, like the map of @fig:pot-opening, and read the electric field from them as you read the slope of a hill from a contour map. In @sec:pot-continuous we add up the potentials of the pieces of a ring, a disc, a sphere and a line. In @sec:pot-energy we find the energy of a set of charges, of a charged sphere and of a uranium nucleus, and see that the energy can be counted in the field. In @sec:pot-laplace we turn Gauss's law into an equation for the potential itself and solve it on a grid by relaxation. This is how the map of @fig:pot-opening was computed, and it gives the field at a sharp point. In @sec:pot-tray-lab you measure such a map with a tray of salt water, and @sec:pot-misconceptions takes up six common wrong ideas about the potential.

## Goals

- Define the potential as work per charge, and compute it for point charges, a ring, a disc, a sphere and a line.
- Draw equipotentials and field lines together, and find $\mathbf{E} = -\nabla V$ from a map of $V$.
- Compute the energy of a set of charges and of a field, and the energy of a charged sphere.
- State the equations of Poisson and Laplace, and solve Laplace's equation on a grid by relaxation.
- Map the equipotentials of a salt-water tray or of graphite paper with a 9 V battery and a multimeter.

## Prerequisites

You need work, potential energy and conservative forces from M1 Mechanics, Chapter 6, and the gravitational potential of M1, Chapter 11. From this volume you need Coulomb's law (Chapter 1) and the electric field of point charges (Chapter 2). The mathematics is the gradient and the line integral of math3:N2, Chapters 4, 5 and 12.

## Are you ready?

::: check chk:pot-ready
1. You lift a ball of mass $m = \qty{2.0}{kg}$ by $h = \qty{3.0}{m}$ at a steady speed. Find the work that gravity does on the ball and the change of its gravitational potential energy. If you are not sure, read M1, Chapter 6, again.
2. Find the size of the field at $r = \qty{10}{cm}$ from a point charge $q = \qty{4.0}{nC}$ (Chapter 2).
3. Find $\int_{a}^{b} \mathrm{d}r/r^2$, and give its value for $a = 1$ and $b = 2$.
4. Find $\partial f/\partial x$ and $\partial f/\partial y$ for $f(x, y) = x^2 y$. math3:N2, Chapter 4, covers partial derivatives.
:::

The answers are in the solutions at the end of the chapter.

## Predict

Before you read on, write down your answers. You check them in the chapter.

1. You carry a small positive charge from one point to another near a fixed charge, once along a straight line and once along a long detour. Is the work of the electric force the same for both paths?
2. At a point between two equal and opposite charges, the potential is zero. Is the electric field at that point zero too?
3. An electron and a proton are each pushed through a potential difference of 100 V. Which one gains more kinetic energy? Which one ends faster?
